# Muschel-Tal – Tag 4: Wer hat sich DAS gewünscht?! (24.12.)

Neuer 3D-Animationsfilm (Blender/bpy, 24 fps, 65,6 s). Alle Szenen, Kamerafahrten und Kulissen neu; Hook-Auswahl aus 20 Ideen in `HOOKS.md`.

1. Stimme: `werkzeug/stimme.py`, `stimme_bau.py` → `assets/voice/roh.wav`, `timings_roh.json`
2. Bilder: `werkzeug/alles.sh <blender-python> <bilder> "h1 h2 h3 h4 b0 b1 b2 b3 w0 w1 w2 w3 w4 g1 e1 e2 e3"` (Probe: `probe.sh`)
   - `shot_h.py` Döner-Hook, `shot_b0.py` Geschenke-Regen, `shot_b.py` drei Wunsch-Kisten, `shot_w.py` Winter-Herz (Eisbahn, Karussell, Rodelhügel, Geheimcode, Finale); neue Bauteile in `kit4.py`
3. Musik: `make_music_tropical.py musik.wav 66 --bpm 132 --xmas --seed 24 --lufs -14`
4. Rest automatisch: `werkzeug/fertig.sh <blender-python> <bilder> musik.wav` (Farbe, Ton, Texte, Export, Cover)

Die Kommentarflut zeigt Beispiel-Wünsche ohne Namen; die vier Kommentare mit Namen sind echt.
