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
# Winter-Herz-Abschnitt: Bilder aus dem Winter-Herz-Video (ganze Insel, dann Geschenk unterm Baum)
read WA WB < <(python3 -c "import json;d=json.load(open('werkzeug/winter.json'));print(round(d['a']*30),round(d['b']*30))")
  D1=$(python3 -c "print(round(($WB-$WA)*0.5/30,3))"); D2=$(python3 -c "print(round(($WB-$WA)/30-($WB-$WA)*0.5/30+0.1,3))")
  ffmpeg -y -loglevel error -ss 41.6 -t $D1 -i ../muscheltal-winter-herz/assets/bg.mp4 -ss 29.0 -t $D2 -i ../muscheltal-winter-herz/assets/bg.mp4 -filter_complex "[0:v]fps=30,setpts=PTS-STARTPTS[a];[1:v]fps=30,setpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=1[v]" -map "[v]" -frames:v $((WB-WA)) -q:v 2 -start_number $WA "$FR/f%05d.jpg"
echo "frames $(ls "$FR" | wc -l) / $N"
[ "$(ls "$FR" | wc -l)" -ge "$N" ] && bash werkzeug/fertig.sh "$DUR" "$FR"
