#!/usr/bin/env bash
# Regionen-Video komplett aufnehmen und rendern.
# Aufruf aus dem Projektordner: bash werkzeug/rendern_region.sh <dauer_s> <ausgabe_name> <frames_ordner>
# Voraussetzung: Server auf :8077 (videos/muscheltal-3d + muscheltal/site).
set -euo pipefail
DUR="$1"; OUT="$2"; FR="$3"
case "$FR" in
  /tmp/claude-0/*/scratchpad/fr_*) ;;
  *) echo "Frames-Ordner muss im Scratchpad liegen und mit fr_ beginnen: $FR" >&2; exit 1;;
esac
RAW="${FR%/*}/raw_${OUT}.mp4"
rm -rf -- "$FR"
for k in 0 1 2 3; do
  a=$(python3 -c "print(round($k*$DUR/4,2))"); b=$(python3 -c "print(round(($k+1)*$DUR/4+.05,2))")
  node werkzeug/aufnahme_region.cjs werkzeug/shots.json assets/voice/timings.json "$FR" "$DUR" "$a" "$b" &
done
wait
echo "frames $(ls "$FR" | wc -l)"
ffmpeg -y -loglevel error -framerate 30 -i "$FR/f%05d.jpg" -filter_complex "[0]eq=contrast=1.05:saturation=1.05,split[a][b];[b]gblur=sigma=24[g];[a][g]blend=all_mode=screen:all_opacity=0.14,vignette=angle=0.4,format=yuv420p" -c:v libx264 -crf 17 -preset medium -movflags +faststart assets/bg.mp4
rm -rf -- "$FR"
[ -f werkzeug/sfx_bau.py ] && python3 werkzeug/sfx_bau.py
python3 ../../tools/build_video.py . >/dev/null 2>&1
mkdir -p renders
bash ../../tools/hf.sh render . -o "$RAW" 2>&1 | tail -1
ffmpeg -y -loglevel error -threads 3 -i "$RAW" -c:v libx264 -crf 18 -preset slow -af "loudnorm=I=-11:TP=-1:LRA=8" -c:a aac -b:a 192k -ar 48000 -movflags +faststart "renders/${OUT}.mp4"
rm -f -- "$RAW"
ffprobe -v error -show_entries format=duration -of csv=p=0 "renders/${OUT}.mp4"
