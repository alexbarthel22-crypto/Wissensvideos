#!/bin/bash
# rendert alle Einstellungen, überspringt fertige Bilder: alles.sh <python mit bpy> <ausgabeordner>
cd "$(dirname "$0")"; for s in s1 s2 s3 s5 s7 s6 s4; do "$1" -B film.py $s 0 999 1 "$2" 50 12; done
