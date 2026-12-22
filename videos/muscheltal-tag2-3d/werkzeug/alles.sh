#!/bin/bash
# rendert alle neuen Einstellungen, überspringt fertige Bilder: alles.sh <python mit bpy> <ausgabeordner>
# Nahaufnahmen mit Fell brauchen 12 Strahlen je Pixel, Weitwinkel kommen mit 8 aus
cd "$(dirname "$0")"; for s in ${3:-d2 a1 d3 b2 g2 c2 c1 b1 e1 a2 d1 g1 b3 f2 a3 a4}; do n=8; case $s in a1|d2|d3) n=12;; esac; "$1" -B film.py $s 0 999 1 "$2" 50 $n; done
