# Muschel-Tal – Tag 4: Wer hat sich DAS gewünscht?! (24.12.)

Neuer 3D-Animationsfilm (Blender/bpy, 24 fps, 69 s). Alle Szenen, Kamerafahrten und Kulissen neu; Hook-Auswahl aus 20 Ideen in `HOOKS.md`.

1. Stimme: `werkzeug/stimme.py`, `stimme_bau.py` → `assets/voice/roh.wav`, `timings_roh.json`
2. Bilder: `werkzeug/alles.sh <blender-python> <bilder> "h1 h3 h4 b0 b1 b2 b3 w0 f1 w1 w2 w3 w4 s1 g1 e1 e2 e3 e4"` (Probe: `probe.sh`)
   - `shot_h.py` Döner-Hook (Sprint, Wurfparabel, Sturz; Knie/Ellbogen in `gelenk4.py`, Angstgesicht `angst` in `kopf3d.py`), `shot_b0.py` Geschenke-Regen, `shot_b.py` drei Wunsch-Kisten, `shot_w.py` Winter-Herz (Fähre, Eisbahn, Karussell, Rodelhügel, geheimer Erfolg, Geheimcode, Finale, Riesen-Pizza); neue Bauteile in `kit4.py`
3. Musik: `make_music_tropical.py musik.wav 71 --bpm 132 --xmas --seed 24 --lufs -14`
4. Rest automatisch: `werkzeug/fertig.sh <blender-python> <bilder> musik.wav` (Farbe, Ton, Texte, Export, Cover)

Die Kommentarflut zeigt Beispiel-Wünsche ohne Namen; die vier Kommentare mit Namen sind die Originalbilder (ohne Nutzernamen, Georgs Nachname verpixelt). Job-Karten (`assets/job*.png`) und Abzeichen (`heilig.png`) stammen von der Homepage. `j1`, `k1`, `c1` entstehen erst in `nach.py` aus vorhandenen Bildern.
