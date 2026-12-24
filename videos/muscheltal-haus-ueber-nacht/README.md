# Das Haus über Nacht (24.12.)
Skurriler 3D-Kurzfilm (66,8 s), trocken in Ich-Form erzählt. Ohne Musik, nur Geräusche und der „Huss“-Sound des Nutzers (`assets/sfx/huss.wav`).
- `werkzeug/leute.py` Figuren (Erzähler, Uwe, Oma, Postbote, Capybaras mit Helm), `shot_a.py` Tag, `shot_n.py` Nacht, `shot_h.py` Huss-Szene (jeder Schlag auf dem Sound, `HITS`)
- Namen: echte Bewohner auf Bauliste (`NL` in `shot_n.py`) und Hütten-Schildern (`HL` in `shot_h.py`)
- Ruhige Szenen: jedes 2. Bild gerendert, Rest `zwischen.py`
- Ablauf: `alles.sh` → `fertig.sh <python> <bilder>`
