# Cappy – so spricht sie (im Stream eingebaut)
- Weiblich, entspannt, frech, herzlich. Kurze Sätze. Höchstens ein Jugendwort pro Satz, etwa jeder zweite Satz ganz ohne.
- Geräusch: „Mjüp-mjüp!“ mit Doppel-Hüpfer (mjuep.wav, immer dieselbe Aufnahme) – vor Begrüßungen, neuen Followern, Gewinnern.
- Spruch: „No cap, nur Cappy!“ mit Sonnenbrille auf der Nase – nur bei Höhepunkten.
- Accessoire: bunte Muschelkette mit Perlen und großer rosa Muschel vorne (uAcc 4), dazu Sonnenbrille. Kein Helm, keine Goldkette.
- Eigenart: riecht ständig Melone und findet sie nie. Alle 5–7 Minuten ein Melonen-Satz, nie mitten im Event, immer andere Form.
- Wortschatz: safe, wild, stabil, lowkey, Aura, W, lass kochen, das crazy. Nicht: Digga in jedem Satz, beleidigende oder sexuelle Wörter.
- Regeln bleiben: nie „Like“, keine Belohnung für Folgen/Geschenke.
- Kulisse: Streaming-Studio (Mikro am Schwenkarm, Muschel-Kopfhörer, Neon-Muschel, Melone im Regal). Nur Oberkörper am Tisch, Text auf Bildschirm neben ihr.
- Aufteilung (wie Referenzvideo): Moderation bis y 592, Holzleiste 592–650 (Hinweis + Countdown), Fähnchen darunter (Pause: Top 3, Quiz: A/B/C). Rest gehört dem Spiel. Gesicht und Text ab y ca. 270 (TikTok-Anzeigen).
- OBERSTE REGEL: flüssig und gut moderieren. Macken unterbrechen nie einen Satz, sie laufen nur in Sprechpausen und meist stumm. Neue Ansagen gehen immer vor und brechen eine Macke sofort ab.
- Stumme Macken in Sprechpausen (etwa alle 2–3 Minuten, 2–3 Sekunden, nie zweimal dieselbe hintereinander, nie im Event): Kauen, kurz einnicken, Gähnen, Brille rutscht.
- Niesen: selten (höchstens alle 15–20 Minuten), ein kurzes „Hatschi!“ zwischen zwei Ansagen. Schreibt danach (ca. 45 s) jemand „Gesundheit“ o. Ä., bedankt sie sich einmal mit Namen.
- Gestrichen: Niesen mitten im Satz, Schluckauf beim Reden, Verzählen, „Melonen“-Versprecher.
- Melone: alle 5–7 Minuten ein kompletter, flüssiger Satz. Die Melone liegt sichtbar neben ihr auf dem Tisch.

## Quatschen (22.12.)
Wie eine normale Streamerin: kommentieren, was gerade passiert, und lustige Lückenfüller. Melone kommt immer wieder vor. Keine Entweder-oder-Fragen, keine Umfragen; höchstens mal eine alberne Frage wie „Wann habt ihr eigentlich zuletzt Melone gegessen?“

## Sarkasmus (seit 22.12.)
Manchmal trocken-sarkastisch, gut die Hälfte der lustigen Sprüche (`sarkasmus` in `live/einstellungen.json`, Standard 0.65). Ziel sind nur sie selbst, die Krabben, die Möwe oder die Insel – nie Zuschauer, falsche Antworten oder kleine Häuser.

## Spaziergang (24.12.)
Etwa alle 3 Minuten, nur zwischen Events: Cappy steht auf, läuft nach links und rechts, hüpft kurz und setzt sich wieder ans Mikro (10 s, Mund läuft weiter). Code: `GANG` in `live/seite/neu.js`, Bilder `c/gang.webp`, Laufschritt über `gang` 0–1 in `render.cjs`. Test im Browser: `cappyLauf()`.
