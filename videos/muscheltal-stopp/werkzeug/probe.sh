#!/bin/bash
# probe.sh <python> <ausgabe> <shot:bild,bild> … : kleine Probebilder, zwei gleichzeitig
export PYTHONHASHSEED=0
P=$1;O=$2;shift 2;cd "$(dirname "$0")";printf '%s\n' "$@" | xargs -P 2 -I{} bash -c 's={};n=${s%%:*};for b in $(echo ${s#*:}|tr , " ");do timeout 170 '"$P"' -B film.py $n $b $b 1 '"$O"' 34 8 2>&1 | grep -E "BILD|Error|line [0-9]+, in|error" | grep -v CUEW;done'
