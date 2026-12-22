#!/bin/bash
# rendert alle neuen Einstellungen, überspringt fertige Bilder: alles.sh <python mit bpy> <ausgabeordner>
# Zwei Läufe gleichzeitig möglich: 3. Angabe = Liste der Einstellungen, z. B. "z1 a1 d2"
# Nahaufnahmen mit Fell brauchen 12 Strahlen je Pixel, Weitwinkel kommen mit 8 aus
cd "$(dirname "$0")"; for s in ${3:-z1 z2 a1 a3 k1 a4 a2 b1 b2 b3 c1 c2 d1 d2 d3 e1 f2 g1 g2}; do n=8; case $s in a1|d2|d3|k1) n=12;; esac; "$1" -B film.py $s 0 999 1 "$2" 50 $n; done
