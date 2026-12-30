#!/bin/bash
# Doppelklick startet Muschel-Tal LIVE (Fenster offen lassen, solange du streamst).
# Läuft vollautomatisch: erzeugt den https-Link für LIVE Studio, wartet auf den LIVE, verbindet sich,
# startet sich bei Fehlern selbst neu.
cd "$(dirname "$0")"
if ! command -v node >/dev/null; then
  echo "Node.js fehlt. Bitte einmal installieren: https://nodejs.org (LTS-Version), dann nochmal doppelklicken."
  read -r; exit 1
fi
# Pakete installieren bzw. ergänzen (z. B. nach einem Update)
if [ ! -d node_modules/onnxruntime-node ] || [ ! -d node_modules/@diffusionstudio/piper-wasm ] || [ ! -d node_modules/tiktok-live-connector ]; then
  echo "📦 Installiere Programmteile (einmalig, kann ein paar Minuten dauern) …"
  ONNXRUNTIME_NODE_INSTALL=skip npm install --silent
fi
# Musik: liegt in werkzeug/musik (Updates überschreiben das nie). Neue Stücke aus „Downloads“ automatisch übernehmen.
mkdir -p werkzeug/musik
for f in "$HOME"/Downloads/strand_*.mp3 "$HOME"/Downloads/cozy_*.mp3 "$HOME"/Downloads/insel_*.mp3; do [ -f "$f" ] && [ ! -f "werkzeug/musik/$(basename "$f")" ] && cp "$f" werkzeug/musik/ && echo "🎵 Musik übernommen: $(basename "$f")"; done
# Läuft noch ein Probelauf (Test-Fenster)? Den beenden – sonst sähen die Zuschauer simulierte Daten.
if pgrep -f "server.mjs --test" >/dev/null; then
  echo "🧪 Ein Probelauf lief noch – wird beendet."; pkill -f "server.mjs --test"; pkill -f "cloudflared tunnel"; sleep 2
fi
# Schlüssel: werden einmal abgefragt und dauerhaft in ~/.muscheltal gespeichert (gelten für alle Ordner und Updates).
# Leer lassen = ohne (wird auch gemerkt). Neu eingeben: Datei in ~/.muscheltal und hier im Ordner löschen.
mkdir -p "$HOME/.muscheltal"
schluessel() {   # $1 Datei, $2 Frage, $3 Erklärung
  if [ ! -f "$1" ] && [ -f "$HOME/.muscheltal/$1" ]; then cp "$HOME/.muscheltal/$1" "$1"; fi
  if [ ! -f "$1" ]; then
    echo "$3"; read -r -p "$2 " EINGABE
    printf '%s' "$EINGABE" > "$1"; cp "$1" "$HOME/.muscheltal/$1"
    [ -n "$EINGABE" ] && echo "✅ Gespeichert – wird nie wieder abgefragt." || echo "ℹ️  Ohne Schlüssel gemerkt."
  elif [ ! -f "$HOME/.muscheltal/$1" ]; then cp "$1" "$HOME/.muscheltal/$1"; fi
}
schluessel live-schluessel.txt "Schlüssel:" "📺 Für die Rangliste auf muscheltal.de: Netlify-Schlüssel (LIVE_SCHLUESSEL) einfügen und Enter (leer = ohne)."
schluessel elevenlabs-schluessel.txt "ElevenLabs-Schlüssel:" "🎙️  Für Cappys Stimme (neue Namen aussprechen): ElevenLabs-API-Schlüssel einfügen und Enter (leer = nur die fertigen Sätze, ohne Namen)."
source ./tunnel.sh
tunnel_wenn_bereit &
BEREIT=$!
trap 'kill $BEREIT $TONTAB 2>/dev/null; stoppe_tunnel' EXIT
# Ton-Tab im Browser öffnen: Kerstin + Musik laufen dort (einmal „Ton starten“ klicken, Tab offen lassen)
( warte_auf_spiel >/dev/null; open "http://localhost:8790/?ton" ) &
TONTAB=$!
# Einmalig: den beim Silvester-Update verlorenen Spielstand suchen und zurückholen (danach nie wieder)
RETTUNG="$HOME/.muscheltal/rettung-2026-12-30.txt"
if [ ! -f "$RETTUNG" ] && [ -f spielstand-retten.mjs ] && ! pgrep -f "node server.mjs" >/dev/null; then
  node spielstand-retten.mjs --auto "$PWD" & SUCHE=$!
  for i in $(seq 1 20); do kill -0 $SUCHE 2>/dev/null || break; sleep 1; done      # höchstens 20 s, danach startet das Spiel auf jeden Fall
  if kill -0 $SUCHE 2>/dev/null; then kill -9 $SUCHE 2>/dev/null; wait $SUCHE 2>/dev/null; echo "ℹ️  Spielstand-Suche dauert zu lange – das Spiel startet jetzt trotzdem. Nach dem Stream „Spielstand retten.command“ doppelklicken."
  else wait $SUCHE && date > "$RETTUNG"; fi
fi
while true; do
  caffeinate -dimsu node server.mjs      # Mac bleibt wach, solange das Programm läuft
  [ $? -eq 2 ] && { read -r -p "Enter drücken zum Schließen"; exit 0; }   # läuft schon in einem anderen Fenster
  echo "Programm beendet – Neustart in 3 Sekunden (zum Beenden: Fenster schließen)."
  sleep 3
done
