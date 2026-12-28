exec(open(HIER+'/vorspann7.py').read());exec(open(HIER+'/modelle8.py').read())
import json as _js
LI={l['id']:l for l in _js.load(open(PROJ+'/assets/voice/timings_roh.json'))['lines']}
