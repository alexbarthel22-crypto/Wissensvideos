#!/usr/bin/env bash
# Bilder -> assets/bg.mp4, dann HyperFrames-Render (Stimme, Musik, Geräusche, Einblendungen) und Lautheit.
# Aufruf aus dem Projektordner: bash werkzeug/fertig.sh <dauer> <frames_ordner>
set -euo pipefail
DUR="$1"; FR="$2"; RAW="${FR%/*}/raw_namen.mp4"
ffmpeg -y -loglevel error -framerate 30 -i "$FR/f%05d.jpg" -filter_complex "[0]eq=contrast=1.03:saturation=1.04,split[a][b];[b]gblur=sigma=22[g];[a][g]blend=all_mode=screen:all_opacity=0.12,format=yuv420p" -c:v libx264 -crf 20 -preset medium -movflags +faststart assets/bg.mp4
python3 werkzeug/szene.py
python3 ../../tools/build_video.py . >/dev/null 2>&1
mkdir -p renders
bash ../../tools/hf.sh render . -o "$RAW" 2>&1 | tail -1
ffmpeg -y -loglevel error -threads 3 -i "$RAW" -c:v libx264 -crf 18 -preset slow -af "acompressor=threshold=-20dB:ratio=3:attack=5:release=80:makeup=4,alimiter=limit=0.8,loudnorm=I=-9:TP=-1.5:LRA=11" -c:a aac -b:a 192k -ar 48000 -movflags +faststart renders/muscheltal-namen.mp4
rm -f -- "$RAW"
ffprobe -v error -show_entries format=duration -of csv=p=0 renders/muscheltal-namen.mp4
