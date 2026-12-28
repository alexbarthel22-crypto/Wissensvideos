#!/bin/bash
# plan.sh <python> <ausgabe> "<szenen>": jedes 2. Bild, schnelle Stellen jedes Bild; zwei Prozesse
cd "$(dirname "$0")"; export PCT=60 PROBEN=10
declare -A F=([a1]=31:67 [a2]=1:35 [b1]=75:96 [b4]=1:49 [c2]=11:36 [c3]=1:29 [d1]=1:60 [d2]=17:40 [d3]=1:54 [d5]=85:138 [f1]=45:79 [f2]=1:63)
for s in $3; do echo "$s:0:999:2"; [ -n "${F[$s]}" ] && echo "$s:${F[$s]}:2"; done | xargs -P 2 -I{} bash alles.sh $1 $2 {}
echo PLAN_ENDE
