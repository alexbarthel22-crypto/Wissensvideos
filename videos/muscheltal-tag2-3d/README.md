# Tag 2 als 3D-Animationsfilm (Blender/Cycles, komplett im Code)
1. venv mit `bpy scipy soundfile opencv-python-headless` (Python 3.13)
2. `werkzeug/alles.sh <python> <bilderordner>` – rendert ca. 1.590 Bilder, überspringt fertige; `film.py d2 0 101 1 <ordner> 50 12` = eine Einstellung
3. `python werkzeug/nach.py <bilder muscheltal-3d-film> <bilder neu>` → `assets/bg.mp4` (Schnittfolge: `werkzeug/schnitt.json`; s7 stammt aus dem 3D-Film)
4. `make_music_tropical.py musik.wav 69.5 --bpm 132 --xmas --seed 22 --lufs -14` → `python werkzeug/ton.py musik.wav` → `python3 werkzeug/szene.py` → `build_video.py` → `hf.sh render -f 24`

Bauteile: `pelztiere.py` (Hund, Katze, Hase, Pinguin mit Fell), `bauten3d.py` (Bizeps-Bucht, Tierheim, Dönerbude, Coco Bay, Truhe, Podest, Scooter, Konfetti), `shot_*.py` (Einstellungen).

Stimme: `tts_de.py` (ElevenLabs) → `whisper_zeiten.py <audio> <w.json>` (echte Wortzeiten) → `zeiten.py <w.json> 1.12` → `ton.py`. Haare: `haar3d.py` (feine Kurven, Menge je Einstellung über `ANZ` in `film.py`). Delfin-Sprünge nach Fallgesetz: `sprung()` in `tiere3d.py`.
Anfang (L1/L2): eigene Aufnahmen `assets/voice/L1_neu.wav`, `L2_neu.wav`, mit `werkzeug/stimme_anfang.py` nach `zeiten.py` in `roh.wav` eingesetzt (ohne Tempo-Dehnung, sonst klingen die Rufe verzerrt). Mastering: -12,5 LUFS, sanfter Kompressor.
