#!/usr/bin/env python3
"""Baut aus werkzeug/sfx_plan.json (von der Aufnahme geschrieben) die Bau-Geräusche in script.json ein.
Teil-für-Teil-Aufbau: Klick-/Holz-/Plopp-Folge + Abschluss-Plopp mit Glitzern · Herunterfallen: Whoosh + Aufprall · Anflug: Whoosh · Wachsen: Zauber."""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent
plan = json.loads((P / 'werkzeug/sfx_plan.json').read_text())
sc = json.loads((P / 'script.json').read_text())
s = sc['scenes'][0]
s['sfx'] = [x for x in s.get('sfx', []) if not x.get('auto')]
out = []
def add(name, t, vol):
    if t >= 0:
        out.append({'name': name, 'at': f's01+{t:.2f}', 'volume': round(vol, 2), 'auto': True})
for p in sorted(plan, key=lambda p: p['t']):
    t, d = p['t'], p['d']
    if p['s'] == 'bau':
        n = max(3, min(9, int(d / .22)))
        for i in range(n):
            add(['click-soft', 'fs_plank', 'pop'][i % 3], t + i * d * .78 / n, .22 if i % 3 else .3)
        add('fs_pop', t + d * .95, .38)
        add('sparkle', t + d, .2)
    elif p['s'] == 'drop':
        add('whoosh-short', t, .28)
        add('impact-bass-2', t + d * .36, .32)
    elif p['s'] == 'fly':
        add('whoosh-cinematic', t, .3)
        add('bell', t + d * .7, .25)
    elif p['s'] == 'magic':
        add('fs_magic', t, .3)
    elif p['s'] == 'pop':
        add('fs_pop', t + .1, .3)
# zu dicht hintereinander? gleiche Geräusche unter 0,12 s Abstand weglassen
out.sort(key=lambda x: float(x['at'][4:]))
keep, last = [], {}
for x in out:
    tt = float(x['at'][4:])
    if tt - last.get(x['name'], -9) >= .12:
        keep.append(x)
        last[x['name']] = tt
s['sfx'] += keep
(P / 'script.json').write_text(json.dumps(sc, ensure_ascii=False, indent=1))
print('Bau-Geräusche:', len(keep))
