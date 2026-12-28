#!/bin/bash
# rendert Einstellungen, überspringt fertige Bilder: alles.sh <python> <ausgabe> "<shot[:von:bis]> …"
export PYTHONHASHSEED=0
cd "$(dirname "$0")"; for a in $3; do IFS=: read s f0 f1 st <<< "$a"; n=${PROBEN:-8}; "$1" -B film.py $s ${f0:-0} ${f1:-999} ${st:-1} "$2" ${PCT:-56} $n; done
