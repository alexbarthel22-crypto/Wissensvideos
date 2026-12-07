#!/usr/bin/env python3
"""Deutsche Sprachspur + Wort-Timings aus script.json.

Erzeugt <projekt>/assets/voice/narration.wav und <projekt>/assets/voice/timings.json.

Backends:
  elevenlabs – ElevenLabs (Priorität 1), Voice-ID per --voice
  coqui  – Thorsten VITS (22 kHz, natürlicher), braucht das coqui-venv
  piper  – Piper-Stimmen (16 kHz), schneller Fallback

Wort-Timings: Piper/Coqui liefern keine Wortzeiten. Jede Zeile wird einzeln
synthetisiert; Pausen in der Zeile werden per Energie erkannt und den
Satzzeichen zugeordnet, innerhalb eines Abschnitts wird nach Silben verteilt.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
import soundfile as sf

CACHE = Path(os.environ.get("TIKTOK_CACHE", Path.home() / ".cache" / "tiktok-tts"))
SR = 44100
GAP_LINE = 0.22      # Pause zwischen Zeilen derselben Szene
GAP_SCENE = 0.38     # Pause zwischen Szenen
LEAD_IN = 0.25       # Stille am Anfang
COLOR_RE = re.compile(r"^\*([yrpgbc]):")
PUNCT_RE = re.compile(r"[,.;:?!…]+[\"“”]?$")


def parse_tokens(text):
    """'*y:19.|neunzehnten' -> {display, spoken, color, group}."""
    words, group = [], 0
    for raw in text.split():
        if raw == "/":
            group += 1
            continue
        color = None
        m = COLOR_RE.match(raw)
        if m:
            color, raw = m.group(1), raw[m.end():]
        display, _, spoken = raw.partition("|")
        spoken = "" if spoken == "~" else (spoken or display)  # "|~" = nur Anzeige (z. B. zweite Hälfte eines umbrochenen Worts)
        words.append({
            "display": display if "|" in raw else display.replace("_", " "),  # bei display|gesprochen bleibt _ sichtbar (z. B. @lp_art18)
            "spoken": spoken[1:] if spoken.startswith("=") else spoken if raw.endswith("|~") else (spoken.replace("_", " ").replace("-", " ") if "|" in raw else spoken.replace("_", " ")),
            "color": color,
            "group": group,
        })
    return words


def syllables(word):
    w = re.sub(r"[^a-zäöüß]", "", word.lower())
    n = len(re.findall(r"[aeiouäöüy]+", w))
    return max(1, n) + len(w) * 0.04


def synth_piper(texts, voice_dir, scales, noise):
    from piper import PiperVoice
    from piper.config import SynthesisConfig
    model = next(Path(voice_dir).glob("*.onnx"))
    voice = PiperVoice.load(str(model))
    out = []
    for t, ls in zip(texts, scales):
        cfg = SynthesisConfig(length_scale=ls, noise_scale=noise, noise_w_scale=0.9)
        chunks = [c.audio_float_array for c in voice.synthesize(t, syn_config=cfg)]
        out.append((np.concatenate(chunks), voice.config.sample_rate))
    return out


def synth_coqui(texts, model_dir, python, scales, noise, noise_dp=0.8):
    """Läuft im separaten venv; schreibt WAVs in ein Temp-Verzeichnis."""
    tmp = Path(tempfile.mkdtemp())
    (tmp / "lines.json").write_text(json.dumps({"texts": texts, "scales": scales}, ensure_ascii=False))
    model = next(p for p in Path(model_dir).iterdir() if p.name.startswith("model_file"))
    code = f"""
import json
from TTS.api import TTS
job = json.load(open({str(tmp / 'lines.json')!r}))
tts = TTS(model_path={str(model)!r}, config_path={str(Path(model_dir) / 'config.json')!r})
m = tts.synthesizer.tts_model
m.inference_noise_scale = {noise}
m.inference_noise_scale_dp = {noise_dp}
kw = {{}}
if tts.is_multi_speaker and tts.speakers: kw["speaker"] = tts.speakers[0]
if tts.is_multi_lingual and tts.languages: kw["language"] = tts.languages[0]
for i, (t, ls) in enumerate(zip(job["texts"], job["scales"])):
    m.length_scale = ls
    # ganze Zeile in einem Durchgang: natürliche Satzmelodie, keine harten Satz-Schnitte
    tts.tts_to_file(text=t, file_path={str(tmp)!r} + f'/{{i:03d}}.wav', split_sentences=False, **kw)
"""
    subprocess.run([python, "-c", code], check=True)
    out = []
    for i in range(len(texts)):
        a, sr = sf.read(tmp / f"{i:03d}.wav", dtype="float32")
        out.append((a, sr))
    return out


def synth_google(texts, voice, scales, prons=None):
    """Google Cloud TTS (Chirp 3 HD): echte, natürliche Stimmen. Schlüssel aus $GOOGLE_TTS_API_KEY.
    prons: {"Relaxo": "ʁeˈlakso"} – Aussprache in IPA für Namen, die die Stimme falsch liest."""
    import base64
    import io
    import urllib.request
    key = os.environ.get("GOOGLE_TTS_API_KEY")
    if not key:
        raise SystemExit("GOOGLE_TTS_API_KEY fehlt (in den Umgebungs-Einstellungen hinterlegen).")
    out = []
    for t, ls in zip(texts, scales):
        inp = {"text": t}
        used = [{"phrase": w, "phoneticEncoding": "PHONETIC_ENCODING_IPA", "pronunciation": ipa} for w, ipa in (prons or {}).items() if w in t]
        if used:
            inp["customPronunciations"] = {"pronunciations": used}
        body = {"input": inp, "voice": {"languageCode": "de-DE", "name": voice},
                "audioConfig": {"audioEncoding": "LINEAR16", "sampleRateHertz": 24000, "speakingRate": round(1 / ls, 3)}}
        req = urllib.request.Request(
            f"https://texttospeech.googleapis.com/v1/text:synthesize?key={key}",
            data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=60) as r:
            wav = base64.b64decode(json.loads(r.read())["audioContent"])
        a, sr = sf.read(io.BytesIO(wav), dtype="float32")
        out.append((a, sr))
    return out


EL_SET = {}  # 7.12.: optionale Stimm-Einstellungen für eleven_multilingual_v2 (--el-stability/--el-style)


def synth_eleven(texts, voice, scales, model, cache_dir=None, force=()):
    """ElevenLabs (Priorität 1). Schlüssel injiziert der Netzwerk-Proxy für api.elevenlabs.io (Header xi-api-key);
    $ELEVENLABS_API_KEY nur nötig, falls kein Proxy-Secret hinterlegt ist. voice = Voice-ID. Tempo über atempo."""
    import hashlib
    import time
    import urllib.error
    import urllib.request
    key = os.environ.get("ELEVENLABS_API_KEY", "proxy-injected")
    out = []
    for idx, (t, ls) in enumerate(zip(texts, scales)):
        h = hashlib.sha1(json.dumps([t, voice, model] + ([round(ls, 3)] if model.startswith("eleven_v3") and abs(ls - 1) > 0.01 else []) + ([sorted(EL_SET.items())] if EL_SET else [])).encode()).hexdigest()[:16]
        cpath = Path(cache_dir) / f"{h}.wav" if cache_dir else None
        if cpath and cpath.exists() and idx not in force:
            pcm, sr = sf.read(cpath, dtype="float32")
        else:
            body = {"text": t, "model_id": model, "language_code": "de",
                    "voice_settings": {"stability": EL_SET.get("stability", 0.45), "similarity_boost": 0.8, "style": EL_SET.get("style", 0.35), "use_speaker_boost": True}}
            if model.startswith("eleven_v3"):  # v3: Regie-Tags wie [shocked]; stability nur 0/0.5/1 (0 = emotional)
                body["voice_settings"] = {"stability": EL_SET.get("stability", 0.0), "similarity_boost": 0.8}
                if abs(ls - 1) > 0.01:  # Tempo direkt bei ElevenLabs (klingt natürlicher als atempo)
                    body["voice_settings"]["speed"] = round(min(1.2, max(0.7, 1 / ls)), 2)
            elif model.startswith("eleven_multilingual_v1"):
                body.pop("language_code")
            url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice}?output_format=pcm_24000"
            for att in range(5):
                try:
                    req = urllib.request.Request(url, data=json.dumps(body).encode(),
                                                 headers={"Content-Type": "application/json", "xi-api-key": key})
                    with urllib.request.urlopen(req, timeout=120) as r:
                        raw = r.read()
                    break
                except urllib.error.HTTPError as e:
                    msg = e.read().decode(errors="replace")[:300]
                    if e.code in (400, 401, 403, 404) or att == 4:
                        raise SystemExit(f"ElevenLabs-Fehler {e.code}: {msg}")
                    time.sleep(10 * (att + 1))
                except urllib.error.URLError:
                    if att == 4:
                        raise
                    time.sleep(10 * (att + 1))
            pcm, sr = np.frombuffer(raw, dtype="<i2").astype("float32") / 32768, 24000
            print(f"    elevenlabs: {t[:40]!r} {len(pcm) / sr:.2f} s")
            if cpath:
                cpath.parent.mkdir(parents=True, exist_ok=True)
                sf.write(cpath, pcm, sr)
        if abs(ls - 1) > 0.01 and not model.startswith("eleven_v3"):
            with tempfile.TemporaryDirectory() as d:
                src, dst = Path(d) / "a.wav", Path(d) / "b.wav"
                sf.write(src, pcm, sr)
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", f"atempo={1 / ls:.3f}", dst], check=True)
                pcm, sr = sf.read(dst, dtype="float32")
        out.append((pcm, sr))
    return out


def synth_gemini(texts, voice, scales, styles, model, cache_dir=None, force=()):
    """Gemini-TTS: Stimme mit Emotion per Regieanweisung (styles[i]). Schlüssel aus $GEMINI_API_KEY.
    Tempo über ffmpeg-atempo (Tonhöhe bleibt)."""
    import base64
    import time
    import urllib.error
    import urllib.request
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        raise SystemExit("GEMINI_API_KEY fehlt (in den Umgebungs-Einstellungen hinterlegen).")
    import hashlib
    out = []
    for idx, (t, ls, st) in enumerate(zip(texts, scales, styles)):
        key_h = hashlib.sha1(json.dumps([t, st, voice, model]).encode()).hexdigest()[:16]
        cpath = Path(cache_dir) / f"{key_h}.wav" if cache_dir else None
        n_words = len(t.split())
        if cpath and cpath.exists() and idx not in force:
            pcm, sr = sf.read(cpath, dtype="float32")
        else:
            pcm, sr = gemini_line(t, st, voice, model, key, n_words)
            if cpath:
                cpath.parent.mkdir(parents=True, exist_ok=True)
                sf.write(cpath, pcm, sr)
        if abs(ls - 1) > 0.01:
            with tempfile.TemporaryDirectory() as d:
                src, dst = Path(d) / "a.wav", Path(d) / "b.wav"
                sf.write(src, pcm, sr)
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", f"atempo={1 / ls:.3f}", dst], check=True)
                pcm, sr = sf.read(dst, dtype="float32")
        out.append((pcm, sr))
    return out


def gemini_line(t, st, voice, model, key, n_words, tries=5):
    """Eine Zeile erzeugen. Gemini dichtet manchmal Wörter/Laute dazu (Zeile wird zu lang) -> neu würfeln, kürzeste plausible nehmen."""
    import base64
    import time
    import urllib.error
    import urllib.request
    best = None
    for attempt in range(tries):
        prompt = f"### DIRECTOR'S NOTES\n{st}\n\n### TRANSCRIPT\n{t}" if st else t  # Notizen werden nicht mitgesprochen
        body = {"contents": [{"parts": [{"text": prompt}]}],
                "generationConfig": {"responseModalities": ["AUDIO"],
                                     "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={key}"
        for att in range(5):
            try:
                req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
                with urllib.request.urlopen(req, timeout=120) as r:
                    part = json.loads(r.read())["candidates"][0]["content"]["parts"][0]["inlineData"]
                break
            except (urllib.error.HTTPError, urllib.error.URLError, KeyError) as e:
                if att == 4:
                    raise
                time.sleep(30 * (att + 1))
        raw = base64.b64decode(part["data"])
        if raw[:4] in (b"RIFF", b"fLaC", b"OggS", b"ID3\x03") or raw[:2] == b"\xff\xfb":
            import io
            pcm, sr = sf.read(io.BytesIO(raw), dtype="float32")
            if pcm.ndim > 1:
                pcm = pcm.mean(axis=1)
        else:  # rohes PCM 16 bit, Rate aus dem mimeType (Standard 24 kHz)
            m = re.search(r"rate=(\d+)", part.get("mimeType", ""))
            sr = int(m.group(1)) if m else 24000
            pcm = np.frombuffer(raw, dtype="<i2").astype("float32") / 32768
        dur = len(trim(resample(pcm.astype("float32"), sr))) / SR if len(pcm) else 0
        syl = sum(syllables(w) for w in t.split())
        limit = syl / 5.0 + 0.6  # deutlich länger = vermutlich Wörter/Laute dazugedichtet
        print(f"    gemini: {t[:40]!r} {syl:.0f} Silben, {dur:.2f} s (max {limit:.2f}){'  -> neu' if dur > limit else ''}")
        if best is None or dur < best[2]:
            best = (pcm, sr, dur)
        if dur <= limit:
            break
        time.sleep(7)
    time.sleep(7)
    return best[0], best[1]


def resample(audio, sr):
    if sr == SR:
        return audio
    with tempfile.TemporaryDirectory() as d:
        src, dst = Path(d) / "a.wav", Path(d) / "b.wav"
        sf.write(src, audio, sr)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-ar", str(SR), "-ac", "1", dst], check=True)
        a, _ = sf.read(dst, dtype="float32")
    return a


# Sprachverständlichkeit: Rumpeln weg, Präsenz (2–4 kHz) und Luft anheben, gleichmäßige Lautstärke
CLARITY = ("highpass=f=70,equalizer=f=220:t=q:w=1:g=-1.5,equalizer=f=3200:t=q:w=1.4:g=2,"
           "deesser=i=0.4,acompressor=threshold=-18dB:ratio=2:attack=20:release=250")


def clarity(audio):
    with tempfile.TemporaryDirectory() as d:
        src, dst = Path(d) / "a.wav", Path(d) / "b.wav"
        sf.write(src, audio, SR)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", CLARITY, dst], check=True)
        a, _ = sf.read(dst, dtype="float32")
    return a


def voiced_frames(audio, thresh_db=-36, min_blip=4):
    """Pro 10-ms-Frame: Sprache ja/nein. Ausreißer kürzer als min_blip Frames (Knackser, Atem) zählen als Stille."""
    hop = int(0.01 * SR)
    n = len(audio) // hop
    rms = np.sqrt(np.mean(audio[: n * hop].reshape(n, hop) ** 2, axis=1) + 1e-12)
    v = 20 * np.log10(rms) > thresh_db
    i = 0
    while i < n:
        if v[i]:
            j = i
            while j < n and v[j]:
                j += 1
            if j - i < min_blip:
                v[i:j] = False
            i = j
        else:
            i += 1
    return v


def trim(audio):
    v = np.where(voiced_frames(audio))[0]
    if len(v) == 0:
        return audio
    hop = int(0.01 * SR)
    return audio[max(0, v[0] * hop - int(0.03 * SR)): min(len(audio), (v[-1] + 1) * hop + int(0.08 * SR))]


def pauses(audio, min_len=0.11):
    """Stille-Abschnitte innerhalb der Zeile: [(start, end), ...] in Sekunden."""
    v = voiced_frames(audio)
    res, start = [], None
    for i, voiced in enumerate(v):
        if not voiced and start is None:
            start = i
        elif voiced and start is not None:
            if (i - start) * 0.01 >= min_len and start > 3:
                res.append((start * 0.01, i * 0.01))
            start = None
    return res


def compress_pauses(audio, max_gap=0.3):
    """Kürzt Sprechpausen innerhalb einer Zeile auf max_gap (Coqui setzt ~0,5–1 s zwischen Sätze)."""
    out, last = [], 0
    for a, b in pauses(audio, min_len=max_gap):
        cut_a = int((a + max_gap / 2) * SR)
        cut_b = int((b - max_gap / 2) * SR)
        if cut_b > cut_a:
            out.append(audio[last:cut_a])
            last = cut_b
    out.append(audio[last:])
    return np.concatenate(out)


def word_times(words, duration, audio):
    """Verteilt die Wörter auf die Sprechabschnitte zwischen den Pausen."""
    chunks, cur = [], []
    for i, w in enumerate(words):
        cur.append(i)
        if (PUNCT_RE.search(w["display"]) or w["display"] in ("–", "—", "-")) and i < len(words) - 1:
            chunks.append(cur)
            cur = []
    chunks.append(cur)
    cand = sorted(pauses(audio))
    k = len(chunks) - 1
    if 0 < k <= len(cand) and len(cand) <= 16:
        # Pausen so wählen, dass die Abschnittslängen zu den Silben passen (lange Pausen bevorzugt)
        from itertools import combinations
        syl = [sum(syllables(words[i]["spoken"]) for i in c) for c in chunks]
        tot = sum(syl) or 1
        best, gaps = None, []
        for comb in combinations(cand, k):
            edges = [0.0] + [x for g in comb for x in g] + [duration]
            durs = [edges[2 * j + 1] - edges[2 * j] for j in range(k + 1)]
            if min(durs) <= 0:
                continue
            td = sum(durs)
            cost = sum((d / td - s_ / tot) ** 2 for d, s_ in zip(durs, syl)) - 0.02 * sum(g[1] - g[0] for g in comb)
            if best is None or cost < best:
                best, gaps = cost, list(comb)
    else:
        gaps = sorted(sorted(cand, key=lambda p: p[1] - p[0], reverse=True)[:k])
    if len(gaps) == len(chunks) - 1:
        bounds, t = [], 0.0
        for g in gaps:
            bounds.append((t, g[0]))
            t = g[1]
        bounds.append((t, duration))
    else:  # Fallback: ganze Zeile nach Silben
        chunks, bounds = [list(range(len(words)))], [(0.0, duration)]
    times = [None] * len(words)
    for chunk, (a, b) in zip(chunks, bounds):
        weights = [syllables(words[i]["spoken"]) for i in chunk]
        total, t = sum(weights), a
        for i, wt in zip(chunk, weights):
            d = (b - a) * wt / total
            times[i] = (round(t, 3), round(t + d, 3))
            t += d
    return times


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("--backend", choices=["elevenlabs", "gemini", "google", "coqui", "piper"], default="coqui")
    ap.add_argument("--model", default=None, help="TTS-Modell (Gemini: gemini-3.8-flash-tts, ElevenLabs: eleven_multilingual_v2)")
    ap.add_argument("--el-stability", type=float, help="ElevenLabs: Stabilität (v3: 0/0.5/1; niedriger = emotionaler)")
    ap.add_argument("--el-style", type=float, help="ElevenLabs v2: Stil-Stärke (höher = ausdrucksstärker)")
    ap.add_argument("--redo", help="Zeilen-IDs (L2,L8) neu erzeugen statt aus dem Cache")
    ap.add_argument("--voice-dir", help="Piper-Stimmenordner oder Coqui-Modellordner (Standard: aus tools/setup.sh)")
    ap.add_argument("--coqui-python", default=str(CACHE / "coqui" / "bin" / "python"))
    ap.add_argument("--speed", type=float, default=1.0, help="Grundtempo (>1 = schneller); pro Zeile mit 'speed' feinjustierbar")
    ap.add_argument("--voice", default="thorsten-vits", help="Stimme im Cache: css10 (weiblich, coqui), thorsten-vits (männlich, coqui), "
                    "voice-de-kerstin-low / voice-de-ramona-low (weiblich, piper), voice-de-thorsten-low")
    ap.add_argument("--noise-dp", type=float, default=0.8, help="Variation im Sprechrhythmus/Betonung (coqui), höher = lebendiger")
    ap.add_argument("--max-gap", type=float, default=0.55, help="längste Pause innerhalb einer Zeile in Sekunden")
    ap.add_argument("--noise", type=float, default=0.667, help="Ausdruck/Variation der Stimme (0.33 monoton … 0.9 lebhaft)")
    args = ap.parse_args()
    if args.el_stability is not None: EL_SET["stability"] = args.el_stability
    if args.el_style is not None: EL_SET["style"] = args.el_style
    if args.model is None:
        args.model = "eleven_multilingual_v2" if args.backend == "elevenlabs" else "gemini-3.8-flash-tts"

    if not args.voice_dir:
        args.voice_dir = "" if args.backend in ("google", "gemini", "elevenlabs") else str(CACHE / (args.voice if args.voice != "css10" else "css10-vits"))
    project = Path(args.project)
    script = json.loads((project / "script.json").read_text())
    lines = []
    for si, scene in enumerate(script["scenes"]):
        for li, line in enumerate(scene["lines"]):
            words = parse_tokens(line["text"])
            spoken = " ".join(w["spoken"] for w in words if w["spoken"])
            if line.get("tag") and (args.backend != "elevenlabs" or (args.model or "").startswith("eleven_v3")):  # nur gesprochen, z. B. "[shocked]" (eleven_v3-Regie)
                spoken = line["tag"] + " " + spoken
            lines.append({"scene": scene["id"], "id": line["id"], "words": words, "spoken": spoken,
                          "new_scene": li == 0 and si > 0, "pause": line.get("pause", 0.0),
                          "scale": round(1.0 / (args.speed * line.get("speed", 1.0)), 3),
                          "style": line.get("style", scene.get("style", script.get("style", "")))})

    texts = [l["spoken"] for l in lines]
    scales = [l["scale"] for l in lines]
    if args.backend == "elevenlabs":
        force = {i for i, l in enumerate(lines) if l["id"] in (args.redo or "").split(",")}
        raw = synth_eleven(texts, args.voice, scales, args.model, project / "assets" / "voice" / "eleven_cache", force)
    elif args.backend == "gemini":
        force = {i for i, l in enumerate(lines) if l["id"] in (args.redo or "").split(",")}
        raw = synth_gemini(texts, args.voice, scales, [l["style"] for l in lines], args.model,
                           project / "assets" / "voice" / "gemini_cache", force)
    elif args.backend == "google":
        raw = synth_google(texts, args.voice if args.voice.startswith("de-DE") else "de-DE-Chirp3-HD-Puck", scales,
                           script.get("pronunciations"))
    elif args.backend == "piper":
        raw = synth_piper(texts, args.voice_dir, scales, args.noise)
    else:
        raw = synth_coqui(texts, args.voice_dir, args.coqui_python, scales, args.noise, args.noise_dp)

    out_dir = project / "assets" / "voice"
    out_dir.mkdir(parents=True, exist_ok=True)
    lead = script.get("lead_in", LEAD_IN)
    pieces, t = [np.zeros(int(lead * SR), dtype="float32")], lead
    for line, (audio, sr) in zip(lines, raw):
        audio = resample(audio.astype("float32"), sr)
        if args.backend not in ("google", "gemini", "elevenlabs"):  # echte Stimme braucht keine Klang-Reparatur
            audio = clarity(audio)
        audio = compress_pauses(trim(audio), args.max_gap)
        if line["new_scene"]:
            gap = GAP_SCENE
        elif len(pieces) > 1:
            gap = GAP_LINE
        else:
            gap = 0
        gap += line["pause"]
        pieces.append(np.zeros(int(gap * SR), dtype="float32"))
        t += gap
        dur = len(audio) / SR
        for w, (a, b) in zip(line["words"], word_times(line["words"], dur, audio)):
            w["start"], w["end"] = round(t + a, 3), round(t + b, 3)
        line["start"], line["end"] = round(t, 3), round(t + dur, 3)
        pieces.append(audio)
        t += dur
    pieces.append(np.zeros(int(0.5 * SR), dtype="float32"))
    audio = np.concatenate(pieces)
    audio = audio / max(1e-6, np.max(np.abs(audio))) * 0.89  # ~ -1 dBFS Spitze
    raw_path = out_dir / "narration_raw.wav"
    sf.write(raw_path, audio, SR)
    # Lautheit für Social Media: -16 LUFS, True Peak -1.5 dB
    pitch = script.get("pitch", 0)  # Halbtöne (negativ = tiefer), Tempo und Wortzeiten bleiben gleich
    pre = f"rubberband=pitch={2 ** (pitch / 12):.4f}:transients=smooth," if pitch else ""
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw_path, "-af", pre + f"loudnorm=I={script.get('loudness', -16)}:TP=-1.0:LRA=11",
                    "-ar", str(SR), out_dir / "narration.wav"], check=True)
    raw_path.unlink()
    for l in lines:
        for k in ("new_scene", "pause", "scale", "style"):
            l.pop(k)
    (out_dir / "timings.json").write_text(json.dumps({"duration": round(len(audio) / SR, 3), "lines": lines},
                                                     ensure_ascii=False, indent=1))
    print(f"narration.wav: {len(audio) / SR:.2f} s, {len(lines)} Zeilen")


if __name__ == "__main__":
    main()
