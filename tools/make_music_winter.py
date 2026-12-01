#!/usr/bin/env python3
"""Lizenzfreie Winter-/Weihnachtsmusik, komplett im Code erzeugt (Glockenspiel-Melodie, Pizzicato, Schlittenglöckchen, Bass).
Eigene Melodie, kein bekanntes Lied.

  python3 tools/make_music_winter.py out.wav 44 --duck assets/voice/narration.wav --lufs -24
"""
import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
import soundfile as sf

sys.path.insert(0, str(Path(__file__).parent))
from make_music_tropical import SR, hz, pluck, bass, add  # noqa: E402


def glocke(f, dur=1.4):
    t = np.arange(int(SR * dur)) / SR
    env = np.exp(-t * 3.2) * (1 - np.exp(-t * 600))
    s = np.sin(2 * np.pi * f * t) + .42 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 6) + .2 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 12)
    return s * env


def schelle(rnd, dur=.16):
    n = int(SR * dur)
    t = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * t + rnd.uniform(0, 6)) for f in (5200, 6900, 8300, 9700)) / 4
    noise = np.diff(np.concatenate(([0], rnd.normal(0, 1, n)))) * .35
    return (s + noise) * np.exp(-t * 28) * (1 - np.exp(-t * 900))


def make(dur, bpm=118, seed=5):
    rnd = np.random.default_rng(seed)
    beat = 60 / bpm
    bar = beat * 4
    n = int(SR * (dur + 2))
    piz, mel, bas, bel = (np.zeros(n) for _ in range(4))
    chords = [["C4", "E4", "G4"], ["A3", "C4", "E4"], ["F3", "A3", "C4"], ["G3", "B3", "D4"]]
    roots = ["C2", "A1", "F2", "G2"]
    motif = [
        [(0, "G5"), (1, "E5"), (2, "G5"), (4, "C6"), (6, "B5"), (8, "A5"), (10, "G5"), (12, "E5")],
        [(0, "F5"), (2, "A5"), (4, "G5"), (6, "E5"), (8, "D5"), (10, "E5"), (12, "C5")],
    ]
    bars = int(dur / bar) + 2
    for b in range(bars):
        t0 = b * bar
        ch, ro = chords[b % 4], roots[b % 4]
        for e8 in range(8):  # Pizzicato-Arpeggio
            nm = ch[(e8 + (e8 // 3)) % 3]
            add(piz, pluck(hz(nm), 1.0, .55), t0 + e8 * beat / 2 + rnd.uniform(0, .004), .2 if e8 % 2 == 0 else .13)
        add(bas, bass(hz(ro), .6), t0, .5)
        add(bas, bass(hz(ro) * 1.5, .5), t0 + 2 * beat, .32)
        for e8 in range(8):  # Schlittenglöckchen auf den Achteln, betont auf 2 und 4
            add(bel, schelle(rnd), t0 + e8 * beat / 2 + rnd.uniform(-.004, .004), .22 if e8 in (2, 6) else .1)
        if b >= 1 and (b // 4) % 2 == 0:
            for e8, nm in motif[(b // 2) % 2] if b % 2 == 0 else []:
                add(mel, glocke(hz(nm)), t0 + e8 * beat / 2, .24)
    mix_l = piz * 1.0 + mel * .9 + bas * .9 + bel * .5
    mix_r = piz * .85 + mel * 1.0 + bas * .9 + bel * .7
    st = np.stack([mix_l, mix_r], 1)
    st = st[: int(SR * dur)]
    fade = int(SR * 1.5)
    st[-fade:] *= np.linspace(1, 0, fade)[:, None]
    st[: int(SR * .05)] *= np.linspace(0, 1, int(SR * .05))[:, None]
    return st / np.max(np.abs(st)) * 0.89


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("duration", type=float)
    ap.add_argument("--bpm", type=float, default=118)
    ap.add_argument("--seed", type=int, default=5)
    ap.add_argument("--duck")
    ap.add_argument("--lufs", type=float, default=-24)
    a = ap.parse_args()
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as d:
        raw = Path(d) / "raw.wav"
        sf.write(raw, make(a.duration, a.bpm, a.seed), SR)
        if a.duck:
            fc = ("[1:a]aformat=channel_layouts=stereo,aresample=44100,apad[sc];"
                  "[0:a][sc]sidechaincompress=threshold=0.02:ratio=10:attack=12:release=350:makeup=1[m];"
                  f"[m]loudnorm=I={a.lufs}:TP=-3:LRA=11[o]")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-i", a.duck, "-filter_complex", fc, "-map", "[o]", "-ar", str(SR), out], check=True)
        else:
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", f"loudnorm=I={a.lufs}:TP=-3:LRA=11", "-ar", str(SR), out], check=True)
    print(f"Musik: {out} ({a.duration:.1f} s)")


if __name__ == "__main__":
    main()
