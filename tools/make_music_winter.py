#!/usr/bin/env python3
"""Weihnachtliche Muschel-Tal-Musik (Winter-Herz) – gleiche Akkorde und Melodie wie die Südsee-Musik
(make_music_tropical.py), aber mit Glockenspiel, Streicher-Teppich, gezupftem Bass und Schlittenglöckchen.
Nahtlos loopbar (Ausklang wird an den Anfang gefaltet).

  python3 tools/make_music_winter.py <ausgabe.mp3> <takte> [--bpm 92] [--lufs -20]
"""
import argparse
import subprocess
import tempfile
from pathlib import Path

import numpy as np
import soundfile as sf

SR = 44100
NOTE = {n: i for i, n in enumerate(["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"])}


def hz(name):
    n, o = name[:-1], int(name[-1])
    return 440.0 * 2 ** ((NOTE[n] + 12 * (o + 1) - 69) / 12)


def glocke(f, dur=2.2):
    """Glockenspiel/Celesta: FM-Glocke mit hellem Anschlag."""
    t = np.arange(int(SR * dur)) / SR
    env = np.exp(-t * 2.6) * (1 - np.exp(-t * 600))
    mod = 1.6 * np.exp(-t * 6) * np.sin(2 * np.pi * f * 3.5 * t)
    s = np.sin(2 * np.pi * f * t + mod) + 0.25 * np.sin(2 * np.pi * f * 2 * t) * np.exp(-t * 4)
    return s * env


def pad(freqs, dur):
    """weicher Streicher-Teppich (leicht verstimmte Sägezähne, tiefpassgefiltert)."""
    t = np.arange(int(SR * dur)) / SR
    s = np.zeros_like(t)
    for f in freqs:
        for det in (-0.12, 0.0, 0.13):
            ph = 2 * np.pi * f * (1 + det / 100) * t
            s += np.sin(ph) + 0.3 * np.sin(2 * ph) + 0.12 * np.sin(3 * ph)
    k = 40
    s = np.convolve(s, np.ones(k) / k, "same")
    a = int(SR * 0.6)
    env = np.ones_like(t)
    env[:a] = np.linspace(0, 1, a)
    env[-a:] = np.linspace(1, 0, a)
    return s * env / (len(freqs) * 3)


def zupf(f, dur=0.9):
    t = np.arange(int(SR * dur)) / SR
    env = np.exp(-t * 5) * (1 - np.exp(-t * 300))
    return (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2 * f * t)) * env


def schelle(rnd, dur=0.18):
    """Schlittenglöckchen: kurze, hohe, metallische Rauschimpulse."""
    n = int(SR * dur)
    t = np.arange(n) / SR
    s = np.zeros(n)
    for f in (5200, 6900, 8400, 10300):
        s += np.sin(2 * np.pi * f * t + rnd.uniform(0, 6))
    s += rnd.normal(0, .6, n)
    return s * np.exp(-t * 28) * (1 - np.exp(-t * 900))


def add(buf, sig, t, gain=1.0):
    i = int(t * SR)
    if i >= len(buf):
        return
    e = min(len(buf), i + len(sig))
    buf[i:e] += sig[:e - i] * gain


def make(takte, bpm=92, seed=5):
    rnd = np.random.default_rng(seed)
    beat = 60 / bpm
    bar = beat * 4
    dur = takte * bar
    n = int(SR * (dur + 4))
    gl, pd, bs, sch = (np.zeros(n) for _ in range(4))
    chords = [["C4", "E4", "G4"], ["A3", "C4", "E4"], ["F3", "A3", "C4"], ["G3", "B3", "D4"]]  # C Am F G (wie Südsee)
    roots = ["C2", "A1", "F2", "G2"]
    motif = [  # gleiche Muschel-Tal-Melodie wie in der Südsee-Musik
        [(0, "E5"), (2, "G5"), (3, "A5"), (5, "G5"), (8, "E5"), (10, "D5"), (12, "C5")],
        [(0, "A5"), (2, "G5"), (4, "E5"), (6, "G5"), (8, "D5"), (11, "E5"), (12, "C5"), (14, "D5")],
    ]
    for b in range(takte):
        t0 = b * bar
        ch, ro = chords[b % 4], roots[b % 4]
        add(pd, pad([hz(x) for x in ch], bar + 0.6), t0, .55)
        add(bs, zupf(hz(ro)), t0, .5)
        add(bs, zupf(hz(ro) * 1.5), t0 + 2 * beat, .32)
        for e8 in range(8):  # Schlittenglöckchen auf den Vierteln, leise Achtel dazwischen
            add(sch, schelle(rnd), t0 + e8 * beat / 2 + rnd.uniform(-.004, .004), .09 if e8 % 2 == 0 else .045)
        if (b // 4) % 2 == 0 and b % 2 == 0:
            for e8, nm in motif[(b // 2) % 2]:
                add(gl, glocke(hz(nm)), t0 + e8 * beat / 2, .3)
        else:  # Zwischenteil: sanfte Glocken-Arpeggien der Akkorde eine Oktave höher
            for k, x in enumerate(ch + ch[1:2]):
                add(gl, glocke(hz(x) * 2, 1.6), t0 + k * beat, .12)
    L = gl * .95 + pd * .8 + bs * .85 + sch * .6
    R = gl * .85 + pd * .9 + bs * .85 + sch * .8
    st = np.stack([L, R], 1)
    for d, g in ((.11, .25), (.19, .16), (.31, .1)):  # etwas Hall
        k = int(d * SR)
        st[k:] += st[:-k] * g
    m = int(SR * dur)
    st[:n - m] += st[m:]  # Ausklang an den Anfang falten → nahtloser Loop
    st = st[:m]
    return st / np.max(np.abs(st)) * 0.89


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("takte", type=int)
    ap.add_argument("--bpm", type=float, default=92)
    ap.add_argument("--lufs", type=float, default=-24)
    a = ap.parse_args()
    with tempfile.TemporaryDirectory() as d:
        raw = Path(d) / "raw.wav"
        sf.write(raw, make(a.takte, a.bpm), SR)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", f"loudnorm=I={a.lufs}:TP=-3:LRA=11", "-ar", str(SR), "-b:a", "96k", a.out], check=True)
    print("Winter-Musik:", a.out)


if __name__ == "__main__":
    main()
