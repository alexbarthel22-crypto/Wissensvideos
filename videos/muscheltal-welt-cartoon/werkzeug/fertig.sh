#!/usr/bin/env bash
# Aus den aufgenommenen Bildern das fertige Video: Farbe, Musik (weihnachtlich), Umgebungsgeräusche.
# Aufruf aus dem Projektordner: bash werkzeug/fertig.sh <dauer> <frames_ordner>
set -euo pipefail
DUR="$1"; FR="$2"; A=assets/sfx
ffmpeg -y -loglevel error -framerate 30 -i "$FR/f%05d.jpg" -filter_complex "[0]eq=contrast=1.03:saturation=1.04,split[a][b];[b]gblur=sigma=22[g];[a][g]blend=all_mode=screen:all_opacity=0.12,format=yuv420p" -c:v libx264 -crf 19 -preset medium -movflags +faststart assets/bg.mp4
python3 ../../tools/make_music_tropical.py assets/music/suedsee-xmas.wav "$(python3 -c "print($DUR+1)")" --lufs -15 --xmas | tail -1
# Umgebung: Datei, von, bis, Lautstärke
python3 - "$DUR" <<'PY'
import subprocess,sys
D=float(sys.argv[1])
E=[('amb_wellen',0,D,.5),('amb_moewen',0,5.4,.4),('amb_markt',5.4,22.3,.4),('amb_voegel',2.8,22.3,.35),('amb_wellen',22.3,27,.5),('amb_schritte',24.6,27,.5),
   ('amb_wind',27,32.4,.35),('amb_moewen',27,32.4,.35),('amb_feuer',32.4,34.8,.8),('amb_voegel',34.8,46.8,.4),('amb_markt',37.2,46.8,.3),('amb_glocken',39.6,42,.25),('amb_wind',46.8,D,.4),('amb_moewen',46.8,D,.3)]
inp,flt=[],[]
for k,(f,a,b,v) in enumerate(E):
    d=b-a+.4;fd=min(.6,d/3);inp+=['-i',f'assets/sfx/{f}.mp3']
    flt.append(f'[{k}:a]aformat=sample_rates=44100:channel_layouts=stereo,atrim=0:{d:.3f},asetpts=N/SR/TB,afade=t=in:d={fd:.2f},afade=t=out:st={d-fd:.2f}:d={fd:.2f},volume={v},adelay={int(a*1000)}|{int(a*1000)}[a{k}]')
fc=';'.join(flt)+';'+''.join(f'[a{k}]' for k in range(len(E)))+f'amix=inputs={len(E)}:normalize=0,atrim=0:{D:.3f}[o]'
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc,'-map','[o]','-ar','44100','assets/sfx/amb_bett.wav'],check=True)
PY
mkdir -p renders
ffmpeg -y -loglevel error -i assets/bg.mp4 -i assets/music/suedsee-xmas.wav -i assets/sfx/amb_bett.wav -filter_complex "[1:a]volume=1,afade=t=out:st=$(python3 -c "print($DUR-1.8)"):d=1.8[m];[2:a]volume=0.55[s];[m][s]amix=inputs=2:normalize=0,atrim=0:$DUR,loudnorm=I=-12:TP=-1:LRA=9[o]" -map 0:v -map "[o]" -c:v copy -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart renders/muscheltal-welt-cartoon.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 renders/muscheltal-welt-cartoon.mp4
