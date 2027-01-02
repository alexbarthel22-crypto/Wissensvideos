#!/bin/bash
# fertig.sh <python> <bilder> <musik.wav>: wartet auf alle Bilder, setzt zusammen, rendert, mischt ab
set -eo pipefail; cd "$(dirname "$0")/.."; PY=$1;FR=$2;N=muscheltal-tag12-3d;MU=$3
fehlt(){ $PY werkzeug/zwischen.py $FR warte; }
while [ "$(fehlt)" != 0 ]; do sleep 15; done; sleep 2; echo BILDER_DA
$PY werkzeug/zwischen.py $FR; KERNE=4 $PY werkzeug/nach.py $FR; $PY werkzeug/ton.py $MU; python3 werkzeug/szene.py > /dev/null; $PY ../../tools/build_video.py . | tail -1
mkdir -p renders; ../../tools/hf.sh render -f 24 -o renders/roh.mp4 2>&1 | tail -2
G=$(ffmpeg -i renders/roh.mp4 -af "acompressor=threshold=-18dB:ratio=2.2:attack=12:release=180,ebur128" -f null - 2>&1 | grep "I:" | tail -1 | awk '{print -12.8-$2}')
ffmpeg -y -loglevel error -i renders/roh.mp4 -af "acompressor=threshold=-18dB:ratio=2.2:attack=12:release=180,volume=${G}dB,aresample=192000,alimiter=limit=0.72:attack=2:release=60:level=false,aresample=48000" -ar 48000 -c:v libx264 -preset medium -b:v 10400k -maxrate 16500k -bufsize 26000k -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart renders/$N.mp4; rm renders/roh.mp4
ffmpeg -i renders/$N.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "Duration|I:|Peak:" | tail -3
python3 ../../tools/muscheltal_cover/cover.py cover/cover.json 2>&1 | tail -1; ls -la renders cover; echo ALLES_OK
