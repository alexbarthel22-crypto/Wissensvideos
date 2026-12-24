#!/bin/bash
# warte.sh <pid> <python> <ausgabe> "<shots>": startet, sobald der Vorgänger fertig ist
while kill -0 $1 2>/dev/null; do sleep 5; done; exec "$(dirname "$0")/alles.sh" "$2" "$3" "$4"
