#!/bin/bash
# plan.sh <python> <ausgabe> "<szenen>": jedes 2. Bild, schnelle Stellen jedes Bild; zwei Prozesse
cd "$(dirname "$0")"; export PCT=${PCT:-56} PROBEN=${PROBEN:-5}
$1 zwischen.py $2 plan "$3" | xargs -P 2 -I{} bash alles.sh $1 $2 {}
echo PLAN_ENDE
