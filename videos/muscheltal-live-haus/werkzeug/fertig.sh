#!/bin/bash
# fertig.sh <python> <bilder> <cappy-bilder> <musik.wav> <ton-python>: wartet auf alle Bilder, setzt alles zusammen, rendert, mischt ab
set -e; cd "$(dirname "$0")/.."; PY=$1;FR=$2;CA=$3;MU=$4;TP=$5
fehlt(){ python3 - "$FR" "$CA" <<'P'
import sys,os,json;sys.path.insert(0,'werkzeug');from regie import *
F,A=sys.argv[1:];kl=lambda s,f:max(SJ['halt'][s][0],min(SJ['halt'][s][1],f)) if s in SJ['halt'] else f
x=sum(not os.path.exists(f"{F}/{'h1' if s=='h3' else s}_{106 if s=='h3' else kl(s,(o+f)*SJ['schritt'].get(s,1)):04d}.png") for s,o,n in SJ['reihe'] for f in range(n))
y=sum(1 for i in range(N) for k in[bild(i)] if k and not os.path.exists(A+'/'+name(k['P'])));print(x+y)
P
}
while [ "$(fehlt)" != 0 ]; do sleep 20; done; sleep 3; echo BILDER_DA
$PY werkzeug/nach.py $FR; $PY werkzeug/verbinden.py $CA
python3 werkzeug/szene.py > /dev/null; $TP werkzeug/ton.py $MU; python3 ../../tools/build_video.py . | tail -1
mkdir -p renders; ../../tools/hf.sh render -f 24 -o renders/roh.mp4 2>&1 | tail -2
G=$(ffmpeg -i renders/roh.mp4 -af "acompressor=threshold=-18dB:ratio=2.2:attack=12:release=180,ebur128" -f null - 2>&1 | grep "I:" | tail -1 | awk '{print -12.8-$2}')
ffmpeg -y -loglevel error -i renders/roh.mp4 -af "acompressor=threshold=-18dB:ratio=2.2:attack=12:release=180,volume=${G}dB,alimiter=limit=0.84:level=false" -ar 48000 -c:v libx264 -preset medium -b:v 14000k -maxrate 20000k -bufsize 28000k -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart renders/muscheltal-live-haus.mp4; rm renders/roh.mp4
ffmpeg -i renders/muscheltal-live-haus.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "Duration|I:|Peak:" | tail -3
python3 ../../tools/muscheltal_cover/cover.py cover/cover.json 2>&1 | tail -1; ls -la renders cover; echo ALLES_OK
