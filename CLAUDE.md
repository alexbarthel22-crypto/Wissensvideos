# TikTok-Videos

Für jedes neue Video oder jede Änderung den Skill `tiktok-video` nutzen (`.claude/skills/tiktok-video/SKILL.md`). Immer Deutsch, alles mit HyperFrames.

Token sparsam einsetzen, ohne Qualität zu verlieren: bestehende Pipeline und Vorlagen wiederverwenden, gezielt lesen/editieren statt neu schreiben, nur Schlüsselmomente snapshotten, kurze Antworten (Details: Abschnitt „Effizient arbeiten“ im Skill).

Website muscheltal.de (Ordner `muscheltal/`, Netlify): Jeder Push mit Änderungen in `muscheltal/` kostet Netlify-Credits (ca. 15 pro Deploy). Website-Änderungen daher nur lokal committen und erst pushen, wenn der Nutzer „jetzt veröffentlichen“ sagt. Video-Änderungen dürfen normal gepusht werden (lösen keinen Build aus).

Videos und Homepage inhaltlich immer abgleichen: `MUSCHELTAL_FAKTEN.md` ist die gemeinsame Quelle. Vor jedem Muschel-Tal-Video oder jeder Homepage-Änderung lesen, bei Änderungen aktualisieren und den Nutzer auf inhaltliche Abweichungen hinweisen. Vorher `git pull`, weil Videos und Homepage in getrennten Chats bearbeitet werden können.

Nutzernamen: Der Nutzer schickt TikTok-Namen im Chat ohne „@“ (z. B. `vidafilipa`). Auf der Homepage und in den Daten stehen sie meist mit „@“ (z. B. `@vidafilipa`) – beim Suchen/Abgleichen immer ohne „@“ und ohne Groß-/Kleinschreibung vergleichen.

Am Ende jeder Antwort angeben, wie viele lokale Commits für das nächste Website-Update geplant sind (`git log --oneline origin/<branch>..HEAD | wc -l`).

- **Goldene Hütte (Einwohner 1000) gehört @mitzirikanroji:** Bei jeder Followerliste die bau.py-Ausgabe auf „ACHTUNG – ALEX INFORMIEREN“ prüfen – dann ist er ausgezogen und Alex muss sofort informiert werden.

## Währung heißt „Muschel-Taler“ (seit 19.12.2026)
Die Spielwährung heißt **Muschel-Taler** (Symbol bleibt 🐚). In allen sichtbaren Texten (Seite, Statistik, AGB, Erfolge, Server-Texte, LIVE-App) wurde „Muscheln“ durch „Muschel-Taler“ ersetzt, Komposita: Taler-Konto, Taler-Pakete, Taler-Rangliste, Taler-Vermögen. Interne Namen (`muscheln`, `/api/muscheln`, Felder wie `muscheln`) bleiben unverändert! Neue Texte immer „Muschel-Taler“ schreiben; echte Strand-Muscheln der Muschel-Sammlung bleiben „Muscheln“.

- **Währungs-Symbol in Grafiken:** Muschel-Taler immer mit dem Münz-Icon der Homepage zeigen (CSS `.mtc` aus `muscheltal/site/index.html` übernehmen), nicht als 🐚-Emoji. 🐚 nur für echte Muscheln/Deko.

- **Uhrzeiten:** Immer in deutscher Zeit nennen (`TZ=Europe/Berlin date`). Die Container-Uhr läuft in UTC und geht dagegen 1 Stunde (Sommerzeit: 2 Stunden) nach.

## Zeichenstil (Regel des Nutzers, 23.12.2026, ausnahmslos)
- **Alles Neue auf der Website sofort im neuen, feinen Zeichenstil:** Pop-ups, Menüs, Seiten, Gebäude, Figuren, Gegenstände, Symbole. Nie Handy-Emojis oder flache Alt-Zeichnungen stehen lassen.
- Emojis in Texten brauchen ein eigenes Bild in `muscheltal/popkunst.py` (`A`), große Szenen in `SZ`; eigene SVGs laufen durch `svg_fein.fein`. `python3 muscheltal/bau.py` meldet „ACHTUNG – Emoji ohne eigenes Bild“, wenn etwas fehlt.
- Dabei muss alles so schnell und flüssig bleiben wie vorher.

## Neue Bewohner: eingeladen? (Regel des Nutzers, 23.12.2026)
- Bei jeder neuen Namensliste immer dazusagen, wer eingeladen wurde und von wem: `curl -s "https://muscheltal.de/api/muscheln?einladungen=1"` → `[Einlader, Eingeladener, Zeit]`.
- Der Server kennt eine Einladung erst, wenn der Neue nach dem Einzug seinen Namen verknüpft hat. Deshalb bei jeder Liste auch die zuletzt Eingezogenen nachprüfen und nachmelden.

## Freie Jobs bei Auszug (Regel des Nutzers, 23.12.2026)
- Zieht jemand mit Job aus, wird die Stelle automatisch auf der Berufe-Seite ausgeschrieben: `entferne_ausgezogene()` merkt die Sollstärke in insel.json `stellen_soll`, `offene_stellen()` (bau.py) zeigt sie, bis die Rolle dort wieder besetzt ist. Nichts von Hand löschen. Ämter im Palast und befristete Jobs ausgenommen.

**Umzüge (Alex, 23.12.):** Niemand zieht automatisch wegen eines Jobs oder zugunsten anderer auf eine andere Insel. Nachbarschaften nie auflösen, außer Alex sagt es ausdrücklich. Vor jedem Commit an `daten/einwohner.csv` prüfen, wer gegenüber dem Live-Stand umzieht.

**Jobs & Inaktivität (Alex, 23.12.):** Wer 2 Wochen nicht eingeloggt war, verliert seinen Job. Gezählt wird ab Spielstart (20.12.2026, 15 Uhr), also erstmals ab 3.1.2027; nie Verknüpfte zählen als nicht eingeloggt. **Nach jedem Update und nach jeder Followerliste** `https://muscheltal.de/api/muscheln?jobruhe=1` abrufen und Alex immer kurz sagen, ob jemand dazugehört (Name, Job, Tage) – auch wenn niemand. Den Job erst nach Alex' Ja entfernen.
- **Schreibweise (23.12., Regel von Alex):** Es heißt „**auf Kokos-Küste**“, nie „auf der Kokos-Küste“ – der Name steht immer ohne Artikel („nach/von Kokos-Küste“, „an der Westküste von Kokos-Küste“). Nicht „Kokos-Insel“ schreiben. Gilt auch für News, Storys und Videos.
- **Nach jeder Followerliste immer nennen (Alex, 25.12.):** alle Ausgezogenen mit Namen und ob sie einen Job hatten (umbenannte Konten getrennt nennen).
- **Einzug (Alex, 25.12., fix):** Wer @muscheltal folgt, hat am nächsten Morgen seine Hütte. Überall auf der Homepage so schreiben, nie „meistens“ oder „meist“.
- **Ton (Alex, 25.12.):** Nette, lustige, auflockernde Wörter („einsacken“, „schnappen“, „ruckzuck“, „losflitzen“), nie anmaßend, anstößig oder beleidigend. Keinerlei Anspielungen auf Herkunft, Religion oder Politik.
- **Cappy bei jedem Update mitpflegen (Alex, 25.12.2026):** „Ab sofort bei jedem Update die Wissensbank von Cappy entsprechend mit erweitern damit er zu allen Neuerungen 100% aussagekräftig ist.“ Zu jeder Neuerung mindestens „Was ist …?“, „Wo …?“, „Was kostet/bringt …?“ in `muscheltal/daten/cappy.json` ergänzen und auch die Antwort auf „Was ist neu im Update?“ anpassen. Dazu die 3 größten Änderungen in `CPNEU` (vorlage.html) eintragen und Alex vorher zeigen. Alex (25.12.): „Cappy soll nur aufleuchten wenn es wirklich etwas Neues gibt oder was offen ist […] sonst nicht. Etwas Neues ist etwas aus einem Update, was wichtig ist für User oder interessant, maximal 3 Punkte. Oder wenn ich was explizit rein haben will“ → Kleinkram und reine Fehlerbehebungen nie in `CPNEU`; was Alex ausdrücklich nennt, immer, ganz oben.
- **Cappy sagt nie „Ist notiert“ o. Ä.** (Alex, 25.12.): Fehlermeldungen und Auffälligkeiten nur still auf der Statistikseite zeigen; bei Unsicherheit verweist Cappy auf @muscheltal bei TikTok.
- **Cappy schlägt nur Fragen zum Spiel vor** (Alex, 25.12.: „Diese Frage hat nichts mit dem Spiel zu tun, solche Fragen sollen nicht vorgeschlagen werden“): Einträge in `daten/cappy.json` ohne Spielbezug (Smalltalk, Privates, Schule …) bekommen `"n":1`. Beantwortet werden sie weiterhin.
- **Cappy antwortet vollständig (Alex, 25.12.):** Vor jeder neuen oder geänderten Antwort die Regel im Code nachlesen (muscheln.mjs). Immer dazu: Limit pro Tag, was verloren geht oder auf 0 springt, wann etwas NICHT gilt. Zwei Antworten dürfen sich nie widersprechen. Neue Serien-Erfolge in `CPNULL` (vorlage.html) eintragen.
- **Personen in Videos (Alex, 28.12.):** Sehen immer genau aus wie im Spiel. Vorher `node tools/spielfiguren.cjs <Zielordner> namen…` ausführen, Regeln im Skill `tiktok-video`.

## Effizienzmodus (Master-Anweisung von Alex, 1.1.2027)
Ziel: bestes Ergebnis mit möglichst wenig Tokens, Ausgaben, Dateiänderungen und Tool-Aufrufen. Qualität, Funktion und Stabilität leiden nie darunter.
- **Arbeitsweise:** Eindeutige Aufträge selbstständig umsetzen; nur nachfragen, wenn die Entscheidung das Ergebnis erheblich ändert. Nichts Geklärtes erneut fragen. Keine ungefragten Vorschläge, Funktionen oder Inhalte.
- **Code:** Erst den vorhandenen Code prüfen, dann die kleinste sinnvolle Änderung, dann gezielt testen (auch Handy, Ladezeit, Auswirkungen auf andere Spielfunktionen). Nie ganze Dateien neu schreiben, keine unnötigen Umbauten oder neuen Abhängigkeiten. Bestehende Funktionen, Designs, Daten und Spiellogik nie ohne Zustimmung entfernen oder vereinfachen.
- **Fehler:** Erst die echte Ursache finden, dann mit kleinstem Eingriff beheben. Nichts auf Verdacht ändern, erfolglose Versuche nicht wiederholen.
- **Videos:** Kreativ und hochwertig, Figuren, Orte, Farben und Stil einheitlich. Passende vorhandene Materialien nutzen, nur das Bestellte liefern, keine unnötigen Varianten oder Renderläufe. Prompts direkt verwendbar, ohne Vorrede.
- **Tools:** Nur bei konkretem Nutzen. Bekannte Dateien nicht erneut lesen, nur nötige Ausschnitte laden, keine unnötigen Recherchen, Screenshots, Testdateien oder Zwischenversionen.
- **Antworten:** Direkt das Ergebnis. Codeänderung = kurze Angabe; Fehler = Ursache und Lösung; Video = fertiges Konzept oder Ergebnis. Keine langen Einleitungen, Wiederholungen oder Abschlusszusammenfassungen. Die weiter oben verlangten Pflichtangaben (z. B. nach Followerlisten) bleiben.
