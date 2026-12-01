#!/usr/bin/env python3
"""Umgebungsgeräusche als eine Spur (assets/sfx/amb_bett.wav), passend zu den Szenen.
Jede Ebene: (Datei, Start, Ende, Lautstärke) – Start/Ende als Zeit in s oder 'L3' / 'L3:Wort'. Weiche Ein-/Ausblendung.
Aufruf aus dem Projektordner: python3 werkzeug/ambience.py <gesamtdauer>
"""
import json
import subprocess
import sys
from pathlib import Path

P = Path(__file__).resolve().parent.parent
T = json.loads((P / 'assets/voice/timings.json').read_text())
L = {l['id']: l for l in T['lines']}
DUR = float(sys.argv[1])


def ev(e):
    if isinstance(e, (int, float)):
        return float(e)
    if ':' in e:
        lid, w = e.split(':')
        for x in L[lid]['words']:
            if x['display'].lower().strip('.,:;!?–').startswith(w.lower()):
                return x['start']
        return L[lid]['start']
    return L[e]['start']


EB = [  # Datei, von, bis, Lautstärke
    ('amb_wellen', 0, DUR, .55),
    ('amb_moewen', 0, 'L2', .35),
    ('amb_markt', 'L2', 'L5', .45),
    ('amb_voegel', 'L5', 'L6', .45),
    ('amb_schritte', 'L6', 'L6:Kokos-Küste', .6),
    ('amb_feuer', 'L7', 'L8', .8),
    ('amb_markt', 'L8', 'L9', .3),
    ('amb_moewen', 'L9', 'L10', .35),
    ('amb_glocken', 'L10', 'L11', .3),
    ('amb_wind', 'L11', 'L12', .5),
    ('amb_markt', 'L12', DUR, .35),
]
inp, flt = [], []
for k, (f, a, b, vol) in enumerate(EB):
    a, b = ev(a), ev(b) if not isinstance(b, float) else b
    b = min(DUR, b + .4)
    d = max(.5, b - a)
    inp += ['-i', str(P / 'assets/sfx' / (f + '.mp3'))]
    fade = min(.6, d / 3)
    flt.append(f'[{k}:a]aformat=sample_rates=44100:channel_layouts=stereo,atrim=0:{d:.3f},asetpts=N/SR/TB,'
               f'afade=t=in:d={fade:.2f},afade=t=out:st={d - fade:.2f}:d={fade:.2f},volume={vol},adelay={int(a * 1000)}|{int(a * 1000)}[a{k}]')
mix = ''.join(f'[a{k}]' for k in range(len(EB)))
fc = ';'.join(flt) + f';{mix}amix=inputs={len(EB)}:normalize=0,atrim=0:{DUR:.3f}[o]'
out = P / 'assets/sfx/amb_bett.wav'
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', fc, '-map', '[o]', '-ar', '44100', str(out)], check=True)
print('Umgebung:', out)
