#!/usr/bin/env bash
# 3D-Aufnahme in 4 parallelen Teilen (nur fehlende Bilder werden neu aufgenommen), dann fertig.sh
# Aufruf aus dem Projektordner: bash werkzeug/aufnahme.sh <dauer> <frames_ordner>
set -euo pipefail
DUR="$1"; FR="$2"; mkdir -p "$FR"
N=$(python3 -c "print(round($DUR*30))")
python3 - "$FR" "$N" > "$FR.todo" <<'PY'
import os,sys
fr,n=sys.argv[1],int(sys.argv[2]);h=set(os.listdir(fr));m=[i for i in range(n) if 'f%05d.jpg'%i not in h]
r=[];
for x in m:
    if r and x==r[-1][1]+1:r[-1][1]=x
    else:r.append([x,x])
# in 4 etwa gleich große Teile schneiden
tot=len(m);parts=[];cur=[];c=0
for a,b in r:
    for x in range(a,b+1):cur.append(x)
for k in range(4):
    seg=cur[k*tot//4:(k+1)*tot//4]
    if seg:print(seg[0],seg[-1]+1)
PY
while read a b; do
  node werkzeug/aufnahme_region.cjs werkzeug/shots.json assets/voice/timings.json "$FR" "$DUR" "$(python3 -c "print($a/30)")" "$(python3 -c "print($b/30)")" > /dev/null 2>&1 &
done < "$FR.todo"
wait
echo "frames $(ls "$FR" | wc -l) / $N"
[ "$(ls "$FR" | wc -l)" -ge "$N" ] && bash werkzeug/fertig.sh "$DUR" "$FR"
