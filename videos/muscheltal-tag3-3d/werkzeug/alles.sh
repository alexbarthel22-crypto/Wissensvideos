#!/bin/bash
# rendert alle neuen Einstellungen, überspringt fertige Bilder: alles.sh <python mit bpy> <ausgabeordner>
# Zwei Läufe gleichzeitig möglich: 3. Angabe = Liste der Einstellungen, z. B. "z1 a1 d2"
# Nahaufnahmen mit Fell brauchen 12 Strahlen je Pixel, Weitwinkel kommen mit 8 aus
cd "$(dirname "$0")"; for s in ${3:-h1 k1 k2 l1 l2 p1 p2 p3 p4 c1 c2 c3 j1 j2 j3 j4 z1}; do n=8; case $s in l1|p1|p3|c1|c2|c3|j1|j2|j4) n=12;; esac; "$1" -B film.py $s 0 999 1 "$2" 50 $n; done
