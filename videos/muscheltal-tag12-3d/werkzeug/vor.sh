#!/bin/bash
# vor.sh <python> <ausgabe> "<szenen>" [schritt]: kleine Bewegungsvorschau
cd "$(dirname "$0")"; export PCT=22 PROBEN=2; for s in $3; do echo "$s:0:999:${4:-6}"; done | xargs -P 2 -I{} bash alles.sh $1 $2 {} ; echo VOR_ENDE
