#!/bin/bash
# fertig.sh <python> <bilder> <musik.wav>: wartet auf alle Bilder, setzt zusammen, rendert, mischt ab
set -e; cd "$(dirname "$0")/.."; PY=$1;FR=$2;MU=$3;N=muscheltal-tag4-3d
fehlt(){ python3 -c "
import json,os
print(sum(not os.path.exists(f'$FR/{s}_{f:04d}.png') for s,o,n in json.load(open('werkzeug/schnitt.json'))['reihe'] if s not in('c1','j1','k1') for f in range(o,o+n)))"; }
while [ "$(fehlt)" != 0 ]; do sleep 15; done; sleep 2; echo BILDER_DA
KERNE=4 $PY werkzeug/nach.py $FR; python3 werkzeug/szene.py > /dev/null; $PY werkzeug/ton.py $MU; python3 ../../tools/build_video.py . | tail -1
mkdir -p renders; ../../tools/hf.sh render -f 24 -o renders/roh.mp4 2>&1 | tail -2
G=$(ffmpeg -i renders/roh.mp4 -af "acompressor=threshold=-18dB:ratio=2.2:attack=12:release=180,ebur128" -f null - 2>&1 | grep "I:" | tail -1 | awk '{print -12.8-$2}')
ffmpeg -y -loglevel error -i renders/roh.mp4 -af "acompressor=threshold=-18dB:ratio=2.2:attack=12:release=180,volume=${G}dB,alimiter=limit=0.84:level=false" -ar 48000 -c:v libx264 -preset medium -b:v 11000k -maxrate 17000k -bufsize 26000k -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart renders/$N.mp4; rm renders/roh.mp4
ffmpeg -i renders/$N.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "Duration|I:|Peak:" | tail -3
python3 ../../tools/muscheltal_cover/cover.py cover/cover.json 2>&1 | tail -1; ls -la renders cover; echo ALLES_OK
