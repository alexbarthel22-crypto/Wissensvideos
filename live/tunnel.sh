#!/bin/bash
# https-Link für TikTok LIVE Studio („Link“-Quelle) über einen Cloudflare Quick Tunnel, ersatzweise localhost.run.
# LIVE Studio nimmt nur echte https-Adressen an – dieser Tunnel macht die Insel auf deinem Mac unter
# https://….trycloudflare.com erreichbar, solange das Programm läuft. Der Link ist bei jedem Start neu.
# Wird von den .command-Dateien eingebunden (source), nicht direkt starten.

starte_tunnel() {
  local A i; CF=""; URL=""; PID=""; GEPRUEFT=""; DIREKT=""; LEISE=""; LOGNR=0; LOG=""
  mkdir -p werkzeug; rm -f werkzeug/tunnel*.log
  if command -v cloudflared >/dev/null 2>&1; then CF=cloudflared
  elif [ -x werkzeug/cloudflared ]; then CF=werkzeug/cloudflared
  else
    echo "⬇️  Lade einmalig das Tunnel-Programm „cloudflared“ von Cloudflare …"
    [ "$(uname -m)" = "arm64" ] && A=arm64 || A=amd64
    if curl -fsSL "https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-darwin-$A.tgz" -o werkzeug/cf.tgz \
       && tar -xzf werkzeug/cf.tgz -C werkzeug && chmod +x werkzeug/cloudflared; then
      CF=werkzeug/cloudflared; rm -f werkzeug/cf.tgz
    fi
  fi
  [ -z "$CF" ] && echo "ℹ️  Cloudflare-Programm nicht geladen – nehme den zweiten Anbieter."
  case "$CF" in werkzeug/*) CF="$PWD/$CF";; esac
  # Eigene leere Einstellung: eine vorhandene ~/.cloudflared/config.yaml würde Quick Tunnels blockieren
  echo "no-autoupdate: true" > werkzeug/tunnel.yml
  # Übrig gebliebene Tunnel früherer Starts beenden (nur die von Muschel-Tal LIVE, Port 8790)
  pkill -f "tunnel .*--url http://localhost:8790" 2>/dev/null; pkill -f "80:localhost:8790 nokey" 2>/dev/null
  while true; do                                             # nach einem Abbruch von selbst einen neuen Link holen
    rm -f werkzeug/link.txt
    [ -z "$LEISE" ] && echo "🔗 Link wird erzeugt und getestet (meist 10 bis 20 Sekunden) – bitte warten …"
    hole_link || return 0
    zeige_link
    bewache_link
  done
}

# Holt so lange Links, bis einer auf DIESEM Mac wirklich aufgeht. Abwechselnd zwei Anbieter:
# Manche Router/Internetanbieter finden trycloudflare.com-Adressen nicht – dann hilft der zweite (localhost.run, über ssh).
hole_link() {
  local RUNDE=0 ART
  while true; do
    RUNDE=$((RUNDE + 1))
    for ART in ssh cloudflare; do                              # localhost.run zuerst: dessen Adressen finden alle Router sofort
      [ "$ART" = cloudflare ] && [ -z "$CF" ] && continue
      starte_anbieter $ART $RUNDE
      if [ -z "$URL" ]; then
        [ -n "$DIREKT" ] || echo "   … $(name_von $ART): kein Link bekommen."; [ -n "$DIREKT" ] || grep -av "^ *$" "$LOG" | tail -3 | cut -c1-200 | sed 's/^/     /'
      elif geht_hier $ART; then GEPRUEFT=1; return 0
      elif [ $RUNDE -ge 2 ]; then GEPRUEFT=""; return 0     # Prüfung klappt nie: Link trotzdem zeigen
      elif [ -z "$DIREKT" ]; then echo "   … $(name_von $ART): Link ist da, dein Mac findet ihn aber nicht. Ich nehme einen anderen."; fi
      stoppe_tunnel
    done
    [ $RUNDE = 1 ] && { echo "ℹ️  Kein Internet-Link – versuche den direkten Weg."; zeige_direkt; }
    [ -n "$DIREKT" ] && return 1
    [ $RUNDE -ge 2 ] && sleep 20 || sleep 5                    # nicht hämmern, sonst sperrt Cloudflare für eine Weile
  done
}
name_von() { [ "$1" = ssh ] && echo "Zweiter Anbieter (localhost.run)" || echo "Cloudflare"; }

link_im_protokoll() { grep -aEo 'https://[-a-z0-9.]+\.(trycloudflare\.com|lhr\.life|lhr\.rocks|lhr\.pro)' "$LOG" 2>/dev/null | grep -v '//api\.' | tail -1; }

starte_anbieter() {   # $1 cloudflare|ssh, $2 Runde
  local i
  LOGNR=$((LOGNR + 1)); LOG="werkzeug/tunnel-$LOGNR.log"; : > "$LOG"; URL=""
  if [ "$1" = cloudflare ]; then
    # Runde 1 genau wie in den Streams im November; danach mit eigener Einstellung und dem Protokoll, das fast jeder Router durchlässt
    if [ $(($2 % 2)) = 1 ]; then "$CF" tunnel --no-autoupdate --url http://localhost:8790 > "$LOG" 2>&1 &
    else "$CF" tunnel --config werkzeug/tunnel.yml --protocol http2 --url http://localhost:8790 > "$LOG" 2>&1 & fi
  else
    ssh -T -o BatchMode=yes -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -o ConnectTimeout=12 \
        -o ServerAliveInterval=30 -o ServerAliveCountMax=3 -o ExitOnForwardFailure=yes \
        -R 80:localhost:8790 nokey@localhost.run > "$LOG" 2>&1 < <(exec sleep 172800) &
  fi
  PID=$!; echo $PID > werkzeug/tunnel.pid
  for i in $(seq 1 30); do
    URL=$(link_im_protokoll)
    [ -n "$URL" ] && { [ "$1" = ssh ] || grep -aqi "registered tunnel connection" "$LOG"; } && break
    kill -0 $PID 2>/dev/null || { URL=""; break; }
    sleep 1
  done
}

seite_kommt() { curl -fsS -m 6 "$@" "$URL/" 2>/dev/null | grep -q "Muschel-Tal"; }
geht_hier() {   # öffnet der Mac den Link selbst, so wie Safari und LIVE Studio?
  local i
  if [ "$1" = cloudflare ]; then
    # Der Name ist ganz neu. Fragt der Mac zu früh, merkt er sich „gibt es nicht“ – daher erst direkt bei Cloudflare fragen bzw. warten
    # (dig fragt direkt Cloudflares eigenen Namensserver – das merkt sich niemand)
    local NAME="${URL#https://}" NS=""
    NS=$(dig +short +time=2 +tries=1 NS trycloudflare.com 2>/dev/null | grep -E '^[a-z]' | head -1)
    if [ -n "$NS" ]; then for i in $(seq 1 15); do dig +short +time=2 +tries=1 "@$NS" "$NAME" 2>/dev/null | grep -Eq '^[0-9]' && break; sleep 2; done; sleep 2
    else sleep 15; fi
  fi
  for i in $(seq 1 6); do seite_kommt && return 0; sleep 3; done
  return 1
}

# Direkter Weg ohne Tunnel: LIVE Studio nimmt „localhost“ nicht an, wohl aber Adressen mit Punkt.
# localtest.me und lvh.me zeigen immer auf den eigenen Rechner, der .local-Name ist der Name dieses Macs. Schneller, kein Upload, bleibt immer gleich.
zeige_direkt() {
  local H N L=""
  N=$(scutil --get LocalHostName 2>/dev/null)
  for H in localtest.me lvh.me ${N:+$N.local}; do
    curl -fsS -m 5 "http://$H:8790/" 2>/dev/null | grep -q "Muschel-Tal" && L="$L http://$H:8790"
  done
  [ -z "$L" ] && { echo "ℹ️  Direkter Link klappt auf diesem Mac nicht – ich versuche weiter den Internet-Link."; return; }
  for H in $L; do DIREKT="$H"; break; done
  printf '%s' "$DIREKT" | pbcopy; echo "$DIREKT" > werkzeug/link-direkt.txt
  echo ""
  echo "════════════════════════════════════════════════════════════════"
  echo "  ✅ Link für TikTok LIVE Studio – auf diesem Mac getestet, schon kopiert:"
  echo ""
  echo "     $DIREKT"
  echo ""
  echo "  LIVE Studio → Quelle „Link“ → alten Link löschen → ⌘V → 1080 × 1920 → Anwenden"
  echo "  Dieser Link bleibt bei jedem Start gleich."
  for H in $L; do [ "$H" != "$DIREKT" ] && echo "  Nimmt LIVE Studio ihn nicht an, geht auch:  $H"; done
  echo "════════════════════════════════════════════════════════════════"
  echo ""
  fenster "$DIREKT"
}
fenster() { command -v osascript >/dev/null 2>&1 && osascript -e "display dialog \"Link für TikTok LIVE Studio (schon kopiert, mit ⌘V einfügen):\" default answer \"$1\" buttons {\"OK\"} default button 1 with title \"Muschel-Tal LIVE\"" >/dev/null 2>&1 & }

zeige_link() {
  if [ -n "$LEISE" ]; then echo "$URL" > werkzeug/link.txt; echo "ℹ️  Neuer Link (nur nötig, wenn du die Quelle in LIVE Studio neu lädst – sonst einfach weiterstreamen): $URL"; return; fi
  printf '%s' "$URL" | pbcopy
  echo "$URL" > werkzeug/link.txt
  echo ""
  echo "════════════════════════════════════════════════════════════════"
  [ -n "$GEPRUEFT" ] && echo "  ✅ Link für TikTok LIVE Studio – auf diesem Mac getestet, schon kopiert:" \
                     || echo "  ⚠️  Link für TikTok LIVE Studio – konnte hier nicht getestet werden, schon kopiert:"
  echo ""
  echo "     $URL"
  echo ""
  echo "  LIVE Studio → Quelle „Link“ → alten Link löschen → ⌘V → „Immer aktiv halten“ an → Anwenden"
  echo "  Der Link ist bei jedem Start neu und geht nur, solange dieses Fenster offen ist."
  echo "════════════════════════════════════════════════════════════════"
  echo ""
  fenster "$URL"                                             # im Terminal rutscht der Link leicht nach oben weg
}

# Läuft der Link weiter? Bricht die Verbindung ab, wird ein neuer geholt; ändert der Anbieter die Adresse, wird sie neu gezeigt
bewache_link() {
  local NEU
  while kill -0 $PID 2>/dev/null; do
    sleep 10; NEU=$(link_im_protokoll)
    if [ -n "$NEU" ] && [ "$NEU" != "$URL" ]; then URL="$NEU"; echo "$URL" > werkzeug/link.txt; echo "ℹ️  Neuer Link (nur nötig, wenn du die Quelle in LIVE Studio neu lädst – sonst einfach weiterstreamen): $URL"; fi
  done
  LEISE=1
}

stoppe_tunnel() { [ -s werkzeug/tunnel.pid ] && kill "$(cat werkzeug/tunnel.pid)" 2>/dev/null; : > werkzeug/tunnel.pid; }
# Erst wenn die Insel läuft, den Link erzeugen (läuft im Hintergrund neben dem Programm)
# Wartet so lange, wie das Spiel zum Starten braucht (keine Zeitgrenze: sonst gäbe es bei einem langsamen Start gar keinen Link)
warte_auf_spiel() { local i=0; until curl -fsS -m 3 http://localhost:8790/ >/dev/null 2>&1; do sleep 1; i=$((i + 1)); [ $((i % 30)) = 0 ] && echo "⏳ Das Spiel startet noch ($i s) – der Link kommt gleich danach."; done; }
tunnel_wenn_bereit() { warte_auf_spiel; starte_tunnel; }
