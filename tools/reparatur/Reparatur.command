#!/bin/bash
# Doppelklick: repariert „Muschel-Tal LIVE“ auf dem Schreibtisch und startet es. Spielstand, Schlüssel, Stimmen und Bilder bleiben unverändert.
cd "$(dirname "$0")" || exit 1
NEU="$PWD/teile"; Z="$HOME/Desktop/Muschel-Tal LIVE"
if [ ! -f "$Z/Muschel-Tal LIVE starten.command" ]; then
  Z=""; BEST=0
  while IFS= read -r f; do d="$(dirname "$f")"; t=$(stat -f %m "$d/stand.json" 2>/dev/null || echo 1); [ "$t" -gt "$BEST" ] && { BEST=$t; Z="$d"; }; done < <(find "$HOME/Desktop" "$HOME/Downloads" "$HOME/Documents" -maxdepth 4 -name "Muschel-Tal LIVE starten.command" 2>/dev/null)
fi
[ -z "$Z" ] && { echo "❌ Ordner „Muschel-Tal LIVE“ nicht gefunden. Bitte schick Claude ein Foto von diesem Fenster."; read -r -p "Enter zum Schließen …"; exit 1; }
echo "📁 Repariere: $Z"
# hängende Reste vom letzten Start beenden (nur Muschel-Tal LIVE)
pkill -f "Muschel-Tal LIVE starten.command" 2>/dev/null; pkill -f "spielstand-retten.mjs" 2>/dev/null; pkill -f "node server.mjs" 2>/dev/null
pkill -f "tunnel .*--url http://localhost:8790" 2>/dev/null; pkill -f "80:localhost:8790 nokey" 2>/dev/null; sleep 2
if ! cp -R "$NEU/." "$Z/"; then echo "❌ Kopieren hat nicht geklappt (Festplatte voll?). Bitte schick Claude ein Foto."; read -r -p "Enter zum Schließen …"; exit 1; fi
for f in "$Z"/*.command.txt; do mv -f "$f" "${f%.txt}"; chmod +x "${f%.txt}"; done
[ -d "$Z/seite/bilder-silvester" ] || echo "⚠️  Silvester-Bilder fehlen in diesem Ordner – bitte Claude Bescheid sagen."
echo "✅ Repariert – Version $(grep -o "const VERSION = '[^']*'" "$Z/server.mjs" | cut -d"'" -f2). Muschel-Tal LIVE startet jetzt in einem neuen Fenster."
open "$Z/Muschel-Tal LIVE starten.command"
read -r -p "Dieses Fenster kannst du schließen (Enter) …"
