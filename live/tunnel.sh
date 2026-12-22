#!/bin/bash
# https-Link für TikTok LIVE Studio („Link“-Quelle) über einen Cloudflare Quick Tunnel.
# LIVE Studio nimmt nur echte https-Adressen an – dieser Tunnel macht die Insel auf deinem Mac unter
# https://….trycloudflare.com erreichbar, solange das Programm läuft. Der Link ist bei jedem Start neu.
# Wird von den .command-Dateien eingebunden (source), nicht direkt starten.

starte_tunnel() {
  local CF="" A URL i
  mkdir -p werkzeug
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
  if [ -z "$CF" ]; then
    echo "⚠️  Tunnel-Programm konnte nicht geladen werden (Internet?). Notlösung: in LIVE Studio die Fensteraufnahme nehmen."
    return 1
  fi
  case "$CF" in /*) ;; werkzeug/*) CF="$PWD/$CF";; esac
  # Eigene leere Einstellung: eine vorhandene ~/.cloudflared/config.yaml würde Quick Tunnels blockieren
  echo "no-autoupdate: true" > werkzeug/tunnel.yml
  rm -f werkzeug/link.txt
  echo "🔗 Cloudflare-Link wird erzeugt (meist 10 bis 30 Sekunden) – bitte warten …"
  local VERSUCH=0 PROTO PID GEPRUEFT
  while true; do                                                       # nie aufgeben: ohne Link kein Stream
    VERSUCH=$((VERSUCH + 1)); [ $((VERSUCH % 2)) = 1 ] && PROTO=auto || PROTO=http2   # manche Router sperren das schnelle Protokoll (QUIC)
    : > werkzeug/tunnel.log
    "$CF" tunnel --config werkzeug/tunnel.yml --protocol "$PROTO" --url http://localhost:8790 > werkzeug/tunnel.log 2>&1 &
    PID=$!; echo $PID > werkzeug/tunnel.pid; URL=""
    for i in $(seq 1 40); do
      URL=$(grep -o 'https://[-a-z0-9]*\.trycloudflare\.com' werkzeug/tunnel.log 2>/dev/null | grep -v '//api\.' | head -1)
      [ -n "$URL" ] && grep -qi "registered tunnel connection" werkzeug/tunnel.log && break
      kill -0 $PID 2>/dev/null || break
      sleep 1
    done
    # Link da und Programm läuft: wird IMMER angezeigt, die Prüfung danach ist nur ein Hinweis
    [ -n "$URL" ] && kill -0 $PID 2>/dev/null && break
    echo "⚠️  Noch kein Link (Versuch $VERSUCH). Meldung von Cloudflare:"
    grep -i "err\|fail\|limit\|dyld\|killed" werkzeug/tunnel.log | tail -2 | cut -c1-220 | sed 's/^/     /'; [ -s werkzeug/tunnel.log ] || echo "     (keine)"
    stoppe_tunnel; echo "   … neuer Versuch in 8 Sekunden, Fenster offen lassen."; sleep 8
  done
  # Kurz warten, damit der neue Name überall bekannt ist (fragt man zu früh, merkt sich der Mac „gibt es nicht“)
  sleep 6; GEPRUEFT=""
  for i in 1 2 3 4; do curl -fsS -m 5 --doh-url https://1.1.1.1/dns-query "$URL/" 2>/dev/null | grep -q "Muschel-Tal" && { GEPRUEFT=1; break; }; sleep 1; done
  printf '%s' "$URL" | pbcopy
  echo "$URL" > werkzeug/link.txt
  echo ""
  echo "════════════════════════════════════════════════════════════════"
  [ -n "$GEPRUEFT" ] && echo "  ✅ Link für TikTok LIVE Studio – geprüft, schon in der Zwischenablage:" || echo "  ✅ Link für TikTok LIVE Studio – schon in der Zwischenablage:"
  echo ""
  echo "     $URL"
  echo ""
  echo "  LIVE Studio → Quelle „Link“ → einfügen (⌘V) → 1080 × 1920"
  echo "  Der Link ist bei jedem Start neu – vorhandene Quelle bearbeiten."
  echo "  Er geht nur, solange dieses Fenster offen ist."
  [ -z "$GEPRUEFT" ] && echo "  Bleibt das Bild leer: 1 Minute warten und in LIVE Studio die Quelle neu laden."
  echo "════════════════════════════════════════════════════════════════"
  echo ""
  # Zusätzlich als kleines Fenster zum Kopieren – im Terminal rutscht der Link leicht nach oben weg
  command -v osascript >/dev/null 2>&1 && osascript -e "display dialog \"Link für TikTok LIVE Studio (schon kopiert, mit ⌘V einfügen):\" default answer \"$URL\" buttons {\"OK\"} default button 1 with title \"Muschel-Tal LIVE\"" >/dev/null 2>&1 &
  return 0
}

stoppe_tunnel() { [ -s werkzeug/tunnel.pid ] && kill "$(cat werkzeug/tunnel.pid)" 2>/dev/null; : > werkzeug/tunnel.pid; }
# Erst wenn die Insel läuft, den Link erzeugen (läuft im Hintergrund neben dem Programm)
tunnel_wenn_bereit() { local i; for i in $(seq 1 120); do curl -fsS -m 2 http://localhost:8790/ >/dev/null 2>&1 && break; sleep 1; done; starte_tunnel; }
