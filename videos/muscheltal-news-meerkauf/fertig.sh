#!/bin/bash
# fertig.sh <capdir> <framedir> <ton.wav>: wartet auf Cappy, rendert, mischt
cd "$(dirname "$0")"; until [ "$(python3 -c "import json,os;print(sum(not os.path.exists(j['aus']) for j in json.load(open('$1/auftrag.json'))))")" = 0 ]; do sleep 5; done
N=$(python3 -c "import json;print(json.load(open('werkzeug/bilder.json'))['n'])"); mkdir -p $2; rm -f $2/*; T=$((N/3+1)); for q in 0 1 2; do E=$(((q+1)*T)); node render.cjs $1 $2 $((q*T)) $((E<N?E:N)) & done; wait
G=$(ffmpeg -i $3 -af "acompressor=threshold=-18dB:ratio=2.2:attack=12:release=180,ebur128" -f null - 2>&1 | grep "I:" | tail -1 | awk '{print -13-$2}')
ffmpeg -y -loglevel error -framerate 24 -i $2/n%04d.jpg -i $3 -af "acompressor=threshold=-18dB:ratio=2.2:attack=12:release=180,volume=${G}dB,alimiter=limit=0.84:level=false" -ar 48000 -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -movflags +faststart story.mp4
ffmpeg -i story.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "Duration|^    I:|Peak:  "; ls $2 | wc -l; ls -la story.mp4; echo FERTIG
