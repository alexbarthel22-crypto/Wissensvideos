#!/bin/bash
# Doppelklick: sucht alle Spielstände auf diesem Mac und holt den gewünschten zurück (löscht nie etwas)
cd "$(dirname "$0")" || exit 1
export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"
command -v node >/dev/null || { echo "Node.js fehlt – bitte schick Claude ein Foto von diesem Fenster."; read -r; exit 1; }
node spielstand-retten.mjs
read -r -p "Enter zum Schließen …"
