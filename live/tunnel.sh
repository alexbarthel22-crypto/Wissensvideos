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
  # Eigene leere Einstellung: eine vorhandene ~/.cloudflared/config.yaml würde Quick Tunnels blockieren
  echo "no-autoupdate: true" > werkzeug/tunnel.yml
  echo "🔗 Link wird erzeugt und geprüft (dauert bis zu 1 Minute) …"
  local VERSUCH PROTO OK=""
  for VERSUCH in 1 2 3; do
    [ "$VERSUCH" = 1 ] && PROTO=auto || PROTO=http2                  # manche Router sperren das schnelle Protokoll (QUIC)
    : > werkzeug/tunnel.log
    "$CF" tunnel --config werkzeug/tunnel.yml --protocol "$PROTO" --url http://localhost:8790 > werkzeug/tunnel.log 2>&1 &
    echo $! > werkzeug/tunnel.pid
    URL=""
    for i in $(seq 1 25); do
      URL=$(grep -o 'https://[-a-z0-9]*\.trycloudflare\.com' werkzeug/tunnel.log 2>/dev/null | grep -v '//api\.' | head -1)
      [ -n "$URL" ] && break; sleep 1
    done
    # Erst zeigen, wenn die Insel über den Link wirklich ankommt. Gefragt wird direkt bei Cloudflare (DoH):
    # Fragt der Mac zu früh nach dem neuen Namen, merkt er sich „gibt es nicht“ – dann geht der Link minutenlang nicht.
    if [ -n "$URL" ]; then
      for i in $(seq 1 20); do
        curl -fsS -m 6 --doh-url https://1.1.1.1/dns-query "$URL/" 2>/dev/null | grep -q "Muschel-Tal" && { OK=1; break; }
        [ "$i" -ge 15 ] && curl -fsS -m 6 "$URL/" 2>/dev/null | grep -q "Muschel-Tal" && { OK=1; break; }
        sleep 2
      done
    fi
    [ -n "$OK" ] && break
    [ "$VERSUCH" = 3 ] && break
    echo "   … Link antwortet noch nicht, neuer Versuch."; stoppe_tunnel
  done
  if [ -z "$OK" ]; then
    stoppe_tunnel; echo "⚠️  Der Link funktioniert gerade nicht (Internet oder Cloudflare). Details: werkzeug/tunnel.log"
    echo "   Ansehen geht trotzdem hier auf dem Mac: http://localhost:8790 – für LIVE Studio notfalls die Fensteraufnahme nehmen."
    return 1
  fi
  printf '%s' "$URL" | pbcopy
  echo "$URL" > werkzeug/link.txt
  echo ""
  echo "════════════════════════════════════════════════════════════════"
  echo "  ✅ Link für TikTok LIVE Studio – geprüft, schon in der Zwischenablage:"
  echo ""
  echo "     $URL"
  echo ""
  echo "  LIVE Studio → Quelle „Link“ → einfügen (⌘V) → 1080 × 1920"
  echo "  Der Link ist bei jedem Start neu – vorhandene Quelle bearbeiten."
  echo "  Er geht nur, solange dieses Fenster offen ist."
  echo "════════════════════════════════════════════════════════════════"
  echo ""
}

stoppe_tunnel() { [ -s werkzeug/tunnel.pid ] && kill "$(cat werkzeug/tunnel.pid)" 2>/dev/null; : > werkzeug/tunnel.pid; }
# Erst wenn die Insel läuft, den Link erzeugen (läuft im Hintergrund neben dem Programm)
tunnel_wenn_bereit() { local i; for i in $(seq 1 120); do curl -fsS -m 2 http://localhost:8790/ >/dev/null 2>&1 && break; sleep 1; done; starte_tunnel; }
