#!/usr/bin/env python3
"""Muschel-Tal: Einwohnerliste -> Webseite (site/index.html) + Daten fürs Video (daten/video.json).

  python3 muscheltal/bau.py                     # Seite aus daten/ neu bauen
  python3 muscheltal/bau.py --import user_data_tiktok.json   # neue Follower aus TikTok-Export anhängen, dann bauen
  python3 muscheltal/bau.py --liste Follower.txt              # komplette Followerliste (Datum/Anmeldename): neue anhängen, Entfolgte ziehen aus
  python3 muscheltal/bau.py --liste Follower.txt --insta followers_1.html   # TikTok und Instagram zusammen (26.12.)
  python3 muscheltal/bau.py --demo 3000 --out /tmp/demo       # Vorschau mit Testnamen (nie veröffentlichen)

Reihenfolge in daten/einwohner.csv = Folge-Reihenfolge = Einwohner-Nr. Wer entfolgt, zieht aus und wird komplett
aus der Liste gelöscht (Name taucht nirgends mehr auf); alle danach rücken eine Nummer auf – wer dadurch unter die Grenze einer Insel rutscht, zieht auf die vorige Insel um (in ein frei
gewordenes Haus). Spalte „platz“ (Insel:Platz) merkt sich das Haus, damit sonst niemand umziehen muss.
Spalte „gruender“ = 1: hat den Erfolg Gründer (die ersten 500 Follower + Ausnahmen).
"""
import argparse, csv, datetime as dt, json, os, random, re, sys, urllib.parse

HIER = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(HIER, "daten", "einwohner.csv")
INSEL = os.path.join(HIER, "daten", "insel.json")
VORLAGE = os.path.join(HIER, "vorlage.html")
MONATE = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August",
          "September", "Oktober", "November", "Dezember"]


def ausgeschlossen():
    """7.12.: Namen, die nie (wieder) einziehen – daten/ausgeschlossen.json (eigene Datei, weil das Entfernen alle Namen aus insel.json löscht)."""
    p = os.path.join(HIER, "daten", "ausgeschlossen.json")
    return {n.lower().lstrip("@") for n in (json.load(open(p, encoding="utf-8")) if os.path.exists(p) else [])}


def norm(name):
    name = name.strip().lstrip("@").strip()
    return "@" + name if re.fullmatch(r"[A-Za-z0-9._]{1,40}", name) else None


def lade_csv():
    if not os.path.exists(CSV):
        return []
    with open(CSV, newline="", encoding="utf-8") as f:
        return [r for r in csv.DictReader(f)]


def speichere_csv(rows):
    with open(CSV, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["name", "datum", "markierung", "platz", "gruender"], extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def finde_follower(obj, drin=False):
    """Sucht im TikTok-Datenexport die Follower-Liste (Einträge mit UserName + Date).
    Nur unterhalb von Schlüsseln mit 'Follower'/'Fans' – nicht 'Following' (denen DU folgst) oder 'Block'."""
    if isinstance(obj, dict):
        keys = {k.lower(): k for k in obj}
        if drin and "username" in keys and "date" in keys:
            yield obj[keys["username"]], str(obj[keys["date"]])
            return
        for k, v in obj.items():
            kl = k.lower()
            if "following" in kl or "block" in kl:
                continue
            yield from finde_follower(v, drin or "follower" in kl or "fans" in kl)
    elif isinstance(obj, list):
        for v in obj:
            yield from finde_follower(v, drin)


def importiere(pfad, rows):
    with open(pfad, encoding="utf-8") as f:
        data = json.load(f)
    neu = sorted(finde_follower(data), key=lambda x: x[1])
    da = {r["name"].lower() for r in rows}
    n = 0
    for user, datum in neu:
        name = norm(user)
        if not name or name.lower() in da:
            continue
        d = re.match(r"(\d{4})-(\d{2})-(\d{2})", datum)
        rows.append({"name": name, "datum": f"{int(d[3])}.{int(d[2])}.{d[1]}" if d else "", "markierung": ""})
        da.add(name.lower())
        n += 1
    print(f"Import: {n} neue Einwohner")
    return n


FAKTEN = os.path.join(os.path.dirname(HIER), "MUSCHELTAL_FAKTEN.md")


def news_ohne(e, n):
    """29.12. (Alex): Namen aus einem News-Eintrag nehmen. Der Rest bleibt ein sauberer Satz; dreht sich der Eintrag nur um die Person: None (Eintrag ganz weg)."""
    N = r"@" + re.escape(n) + r"(?![a-z0-9_]|\.[a-z0-9_])(?:\s*\([^()]*\))?"
    if not re.search("(?i)" + N, e[2] + " " + e[3]):
        return e
    if re.search("(?i)" + N, e[2]):
        return None
    t = e[3]
    for muster, neu in ((N + r"(?:,\s*|\s+und\s+)(?=@)", ""), (r"(?<=[\w.)])(?:,\s*|\s+und\s+)" + N, ""), (r"(?:[,.]?\s*)(?:im Team|Leitung|Team|mit dabei):\s*" + N, ""), (r"(?:,\s*|\s+)(?:zusammen )?mit\s+" + N, "")):
        # (steht der Name hinter „Leitung: @a, im Team: @b“, greift die dritte Regel)
        t2 = re.sub("(?i)" + muster, neu, t)
        if t2 != t:
            t = t2
            break
    else:
        return None
    if re.search("(?i)" + N, t):
        return None
    A = r"@[\w.]*\w(?:\s*\([^()]*\))?"
    t = re.sub(r"(" + A + r"), (" + A + r")(?=\s*(?:[.!–]|$))", r"\1 und \2", t)  # letzte zwei wieder mit „und“
    t = re.sub(r"\s{2,}", " ", t).replace("..", ".").replace(" .", ".").strip()
    t = re.sub(r"(^|\. |(?<=[a-zäöüß])(?=,)|^)(?:, )im Team:", lambda m: (m[1].strip() or ("" if m.start() == 0 else ".")) + (" " if m.start() else "") + "Im Team:", t)
    return [e[0], e[1], e[2], t] + list(e[4:])


def news_aufraeumen(rows):
    """29.12. (Alex): Wer auszieht oder seinen Job verliert oder wechselt, verschwindet bei jedem Bau von selbst aus den News.
    Job: Vergleich mit dem Stand des letzten Baus (netlify/lib/jobs.mjs), nur in Einträgen zu diesem Ort. Ämter mit Ablaufdatum bleiben stehen."""
    insel = json.load(open(INSEL, encoding="utf-8"))
    wohnt = {r["name"].lower().lstrip("@") for r in rows} | {s["name"].lower().lstrip("@") for s in insel.get("sonder_bewohner") or []} | {"muscheltal"}
    jobs = {k.lower(): v for k, v in (insel.get("jobs") or {}).items()}
    alt = {}
    try:
        m = re.search(r"JOBS = (\{.*?\});?\s*$", open(os.path.join(HIER, "netlify", "lib", "jobs.mjs"), encoding="utf-8").read(), re.M)
        alt = {k.lower(): v for k, v in json.loads(m[1]).items()} if m else {}
    except (OSError, ValueError):
        pass
    if not alt:
        print("ACHTUNG – Job-Stand vom letzten Bau nicht lesbar, News nicht nach Jobs aufgeräumt")
    verloren = [(n, v[1]) for n, v in alt.items() if len(v) == 2 and (n not in jobs or jobs[n][1] != v[1])]
    neu, weg = [], 0
    for e in insel["ereignisse"]:
        text = e[2] + " " + e[3]
        namen = {x.lower() for x in re.findall(r"@([\w.]+)", text)}
        raus = [x.rstrip(".") for x in namen if x not in wohnt and x.rstrip(".") not in wohnt]
        raus += [n for n, ort in verloren if ort in text and n in {x.rstrip(".") for x in namen} | namen]
        f = e
        for n in raus:
            f = f and news_ohne(f, n)
        if f != e:
            weg += 1
            print("🧹 News angepasst:", e[2], "→", f[3] if f else "Eintrag entfernt")
        if f:
            neu.append(f)
    if weg:
        insel["ereignisse"] = neu
        json.dump(insel, open(INSEL, "w", encoding="utf-8"), ensure_ascii=False, indent=2)


def entferne_ausgezogene(namen):
    """Wer ausgezogen ist (entfolgt), wird ausnahmslos überall entfernt: Jobs (mit Nachfolge der Leitung),
    Wohnorte, Nachbarn, Pool, Erfolgs-Entzug, Ämter, alle Texte (News, Chronik …) und die Faktenliste.
    Die Server-Daten (Konto, Erfolge, Aufgaben, Spenden) löscht die Funktion muscheln.mjs einmal täglich."""
    namen = {n.lower().lstrip("@") for n in namen if n}
    if not namen:
        return
    insel = json.load(open(INSEL, encoding="utf-8"))
    jobs = insel.get("jobs") or {}
    verloren = [(n, jobs[n]) for n in list(jobs) if n.lower().lstrip("@") in namen]
    # 23.12.: Freie Jobs durch Auszug automatisch ausschreiben: merken, wie viele Leute die Rolle dort vorher hatte.
    # offene_stellen() zeigt die Stelle auf der Berufe-Seite, bis wieder so viele da sind (Ämter und befristete Jobs nicht).
    for n, j in verloren:
        if len(j) == 2 and j[1] != "Muschelpalast":
            soll = insel.setdefault("stellen_soll", {}).setdefault(j[1], {})
            for k in {v[0] for v in jobs.values() if v and v[1] == j[1]}:  # alle Rollen dort: rückt jemand zur Leitung auf, fehlt danach im Team einer
                soll[k] = max(soll.get(k, 0), sum(1 for v in jobs.values() if v and v[0] == k and v[1] == j[1]))
    for n, j in verloren:
        del jobs[n]
    nachfolge = []
    for n, j in verloren:
        if "Leitung" not in str(j[0]) or any(v and v[1] == j[1] and v[0] == j[0] for v in jobs.values()):
            continue
        for m, v in jobs.items():
            if v and v[1] == j[1] and "Leitung" not in str(v[0]):
                jobs[m] = [j[0]] + list(v[1:])
                nachfolge.append((m, j[0], j[1]))
                break
    aemter = []
    for a in list(insel.get("aemter") or []):
        if str(a[1]).lower().lstrip("@") in namen:
            insel["aemter"].remove(a)
            aemter.append(a)
    texte = []

    def weg(x, schluessel=""):
        if isinstance(x, dict):
            return {k: weg(v, k) for k, v in x.items() if k.lower().lstrip("@") not in namen}
        if isinstance(x, list):
            if schluessel == "umbenannt":  # Paare [alt, neu, Datum]: ganz raus statt nur den Namen – sonst rutscht das Datum an die Stelle des neuen Namens
                return [u for u in x if not (isinstance(u, list) and any(str(n).lower().lstrip("@") in namen for n in u[:2]))]
            neu = [weg(v, schluessel) for v in x if not (isinstance(v, str) and v.lower().lstrip("@") in namen)]
            return neu
        if isinstance(x, str):
            y = x
            for n in namen:
                y = re.sub(r"(?i)(,?\s*(Leitung|Team|von|mit|und)?:?\s*)@" + re.escape(n) + r"(?![a-z0-9_]|\.[a-z0-9_])", "", y)
            y = re.sub(r"\s{2,}", " ", y).replace(" .", ".").replace(" ,", ",").replace("( )", "").strip()
            if y != x:
                texte.append(y[:80])
            return y
        return x
    for n in namen:  # News sauber umformulieren, bevor der Name überall sonst gelöscht wird
        insel["ereignisse"] = [f for f in (news_ohne(e, n) for e in insel.get("ereignisse") or []) if f]
    insel = weg(insel)
    insel["nachbarn"] = [g for g in (insel.get("nachbarn") or []) if isinstance(g, list) and len(g) >= 2]
    insel["jobs"] = {k: v for k, v in jobs.items() if k.lower().lstrip("@") not in namen}
    json.dump(insel, open(INSEL, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    # Faktenliste: Namen raus
    if os.path.exists(FAKTEN):
        f = open(FAKTEN, encoding="utf-8").read()
        f2 = f
        for n in namen:
            f2 = re.sub(r"(?i)@" + re.escape(n) + r"(?![a-z0-9_]|\.[a-z0-9_])", "(ausgezogen)", f2)
        if f2 != f:
            open(FAKTEN, "w", encoding="utf-8").write(f2)
    if verloren:
        print("⚠️  JOB VERLOREN (entfolgt):")
        for n, j in verloren:
            print(f"   @{n.lstrip('@')}: {j[0]} – {j[1]}")
    for m, rolle, ort in nachfolge:
        print(f"⭐ NEUE {rolle.upper()}: @{m.lstrip('@')} übernimmt {ort}")
    for a in aemter:
        print(f"⚠️  AMT FREI (entfolgt): {a[1]} war {a[0]}")
    if texte:
        print(f"🧹 {len(texte)} Text(e) bereinigt (Namen von Ausgezogenen entfernt)")


def umzug_wunsch(rows, weg):
    """insel.json „umzug_haupt“: Zieht jemand von der Haupt-Insel aus, bekommt der/die Wartende genau diese Hütte."""
    frei = [r["platz"] for r in weg if re.fullmatch(r"0:\d+", r["platz"] or "")]
    for n in json.load(open(INSEL, encoding="utf-8")).get("umzug_haupt", []):
        for r in rows:
            if frei and r["name"].lower().lstrip("@") == n.lower() and not str(r["platz"]).startswith("0:"):
                r["platz"] = frei.pop(0)
                print(f"Umzugswunsch: @{n} zieht in die frei gewordene Hütte {r['platz']} auf der Haupt-Insel")


INSTA = os.path.join(HIER, "daten", "instagram.json")


def insta_daten():
    """26.12.: daten/instagram.json: follower {name: Folge-Zeit}, gleich {instagram: tiktok} = dieselbe Person, behält den TikTok-Namen, warten = nie automatisch gleichgesetzt"""
    return json.load(open(INSTA, encoding="utf-8")) if os.path.exists(INSTA) else {"follower": {}, "gleich": {}}


def insta_bewohner():
    """Wer wegen Instagram wohnen bleibt, auch wenn er in der TikTok-Liste fehlt: Instagram-Namen und ihre zugeordneten TikTok-Namen"""
    d = insta_daten()
    return {d["gleich"].get(n, n).lower() for n in d["follower"]}


def lies_insta(pfad):
    """Instagram-Export (followers_1.html oder .json) → {name: Folge-Zeit}"""
    txt = open(pfad, encoding="utf-8").read()
    if txt.lstrip()[:1] in "[{":
        j = json.loads(txt)
        j = j if isinstance(j, list) else next((v for v in j.values() if isinstance(v, list)), [])
        return {s["value"].lower(): str(s.get("timestamp", "")) for e in j for s in e.get("string_list_data") or [] if s.get("value")}
    return {n.lower(): z.strip() for n, z in re.findall(r'instagram\.com/(?:_u/)?([A-Za-z0-9._]+)/?"[^>]*>[^<]*</a></div><div>([^<]*)<', txt)}


def importiere_insta(pfad, rows):
    """Komplette Instagram-Followerliste: Neue ziehen ein, wer dort fehlt und auch nicht auf TikTok folgt, zieht aus.
    Gleiche Buchstaben wie ein TikTok-Bewohner (nur Punkte, Striche oder Zahlen anders) = dieselbe Person, TikTok-Name gilt."""
    neu = lies_insta(pfad)
    if len(neu) < 10:
        sys.exit("Instagram-Liste nicht erkannt (zu wenige Einträge) – nichts geändert.")
    d, aus = insta_daten(), ausgeschlossen()
    neu = {n: z for n, z in neu.items() if n not in aus}
    fz = os.path.join(HIER, "daten", "folgezeit.json")
    tiktok = set(json.load(open(fz, encoding="utf-8"))) if os.path.exists(fz) else set()
    gleich = {i: t for i, t in d["gleich"].items() if i in neu}
    da = {r["name"].lower().lstrip("@") for r in rows}
    # Umbenannt auf Instagram: gleiche Folge-Zeit, alter Name weg → alles bleibt
    paare = []
    for a, z in d["follower"].items():
        if a in neu or a in tiktok or a not in da:
            continue
        kand = [n for n, y in neu.items() if y == z and n not in d["follower"] and n not in da]
        if len(kand) == 1 and sum(1 for y in d["follower"].values() if y == z) == 1:
            for r in rows:
                if r["name"].lower().lstrip("@") == a:
                    r["name"] = kand[0]
            da.discard(a)
            da.add(kand[0])
            paare.append((a, kand[0]))
            print(f"Umbenannt (Instagram): @{a} → @{kand[0]} (alles bleibt, nur der Name ändert sich)")
    if paare:
        umbenennen_insel(paare)
    kern = lambda n: re.sub(r"[^a-z]", "", n)
    for n in neu:
        if n in gleich or n in da or n in d["follower"]:
            continue
        k = [t for t in da & tiktok if kern(t) == kern(n) and len(kern(n)) >= 6]
        if len(k) == 1:
            gleich[n] = k[0]
            print(f"Instagram @{n} = TikTok @{k[0]} (behält den TikTok-Namen)")
    json.dump({**d, "follower": neu, "gleich": gleich}, open(INSTA, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    bleibt = insta_bewohner() | tiktok
    alt = {d["gleich"].get(n, n).lower() for n in d["follower"]}
    weg_rows = [r for r in rows if r["name"].lower().lstrip("@") in alt - bleibt]
    if weg_rows:
        rows[:] = [r for r in rows if r not in weg_rows]
        entferne_ausgezogene([r["name"] for r in weg_rows])
        umzug_wunsch(rows, weg_rows)
    h, ein = dt.date.today(), 0
    for n in reversed(list(neu)):  # Export: neueste zuerst → älteste ziehen zuerst ein
        if n not in da and n not in gleich:
            rows.append({"name": n, "datum": f"{h.day}.{h.month}.{h.year}", "markierung": "", "platz": "", "gruender": ""})
            da.add(n)
            ein += 1
    print(f"Instagram: {len(neu)} Follower, {ein} neu eingezogen, {len(weg_rows)} ausgezogen{': ' + ', '.join('@' + r['name'] for r in weg_rows) if weg_rows else ''}")


def importiere_liste(pfad, rows):
    """Komplette Followerliste im Format 'Datum: 2026-11-07 22:54:52 UTC / Anmeldename: name'.
    Neue werden (älteste zuerst) hinten angehängt, wer fehlt, zieht aus, wer wieder folgt, zieht hinten neu ein."""
    txt = open(pfad, encoding="utf-8").read()
    paare = re.findall(r"Datum:\s*(\d{4})-(\d\d)-(\d\d)[ T]([\d:]+)[^\n]*\n\s*Anmeldename:\s*(\S+)", txt)
    if len(paare) < 10:
        sys.exit("Liste nicht erkannt (zu wenige Einträge) – nichts geändert.")
    # 7.12.: ausgeschlossene Namen (daten/ausgeschlossen.json) nie (wieder) einziehen lassen – auch wenn sie folgen
    aus = ausgeschlossen()
    paare = [p for p in paare if p[4].lower().lstrip("@") not in aus]
    paare.sort(key=lambda p: p[:4])
    drin = {p[4].lower().lstrip("@") for p in paare} | insta_bewohner()  # 26.12.: Instagram-Follower bleiben wohnen
    heute = dt.date.today()
    # Umbenennungen: wer mit sekundengenau derselben Folge-Zeit wie ein bisheriger Bewohner unter neuem Namen auftaucht,
    # ist derselbe Mensch → alles bleibt (Hütte, Nummer, Muschel-Taler, Erfolge, Verknüpfung …), nur der Name ändert sich
    fz_pfad = os.path.join(HIER, "daten", "folgezeit.json")
    alt_zeit = json.load(open(fz_pfad, encoding="utf-8")) if os.path.exists(fz_pfad) else {}
    zeit_neu = {}
    for y, m, d, t, n in paare:
        zeit_neu.setdefault(f"{y}-{m}-{d} {t}", []).append(n.lower().lstrip("@"))
    vorhanden = {r["name"].lower().lstrip("@") for r in rows}
    umbenannt = []
    for r in rows:
        a = r["name"].lower().lstrip("@")
        if a in drin or a not in alt_zeit:
            continue
        kand = [n for n in zeit_neu.get(alt_zeit[a], []) if n not in vorhanden]
        if len(kand) == 1:
            umbenannt.append((a, kand[0]))
            r["name"] = kand[0]
            vorhanden.add(kand[0])
    if umbenannt:
        umbenennen_insel(umbenannt)
        for a, n in umbenannt:
            print(f"Umbenannt: @{a} → @{n} (alles bleibt, nur der Name ändert sich)")
    json.dump({p[4].lower().lstrip("@"): f"{p[0]}-{p[1]}-{p[2]} {p[3]}" for p in paare}, open(fz_pfad, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    json.dump({"ms": int(dt.datetime.now(dt.timezone.utc).timestamp() * 1000)}, open(os.path.join(HIER, "daten", "listenstand.json"), "w"))  # 2.1.2027: Zeitpunkt der letzten Followerliste – entscheidet über „Hütte im Bau“
    weg = 0
    weg_namen, weg_rows = [], []
    sonder = {s["name"].lower().lstrip("@") for s in (json.load(open(INSEL, encoding="utf-8")).get("sonder_bewohner") or [])}
    sonder |= {n for n, bis in (json.load(open(INSEL, encoding="utf-8")).get("bleibt_wohnen") or {}).items() if not bis or dt.datetime.now().isoformat() < bis}  # 1.1.2027 (Alex): bleibt trotz Entfolgen, leer = für immer
    for r in list(rows):  # Entfolgte ziehen aus und verschwinden komplett aus der Liste (Sonder-Bewohner bleiben)
        if r["name"].lower().lstrip("@") not in drin and r["name"].lower().lstrip("@") not in sonder:
            rows.remove(r)
            weg += 1
            weg_namen.append(r["name"].lower().lstrip("@"))
            weg_rows.append(r)
    # Wer entfolgt, wird ausnahmslos überall entfernt (Jobs mit Meldung, Texte, Faktenliste …)
    entferne_ausgezogene(weg_namen)
    umzug_wunsch(rows, weg_rows)
    aktiv = {r["name"].lower().lstrip("@") for r in rows}
    neu = 0
    for y, m, d, _, n in paare:
        if n.lower().lstrip("@") in aktiv:
            continue
        rows.append({"name": n, "datum": f"{int(d)}.{int(m)}.{y}", "markierung": "", "platz": "", "gruender": ""})
        aktiv.add(n.lower().lstrip("@"))
        neu += 1
    print(f"Liste: {neu} neu eingezogen, {weg} ausgezogen (komplett gelöscht)")
    # Ausgezogene dürfen nirgends mehr namentlich auftauchen: Erwähnungen in insel.json melden
    if weg_namen:
        roh = open(INSEL, encoding="utf-8").read().lower()
        for n in weg_namen:
            if "@" + n in roh:
                print(f"⚠️  NAME NOCH IN insel.json (News/Texte): @{n} – bitte entfernen")


def umbenennen_insel(paare):
    """Namen in insel.json (Jobs, Wohnorte, Nachbarn, News …) ersetzen und für den Server merken (Konto-Umzug)."""
    roh = open(INSEL, encoding="utf-8").read()
    insel = json.loads(roh)
    def neu_text(v):
        for a, n in paare:
            if v.lower().lstrip("@") == a:
                return ("@" if v.startswith("@") else "") + n
            v = re.sub("@" + re.escape(a) + r"(?![\w.])", "@" + n, v, flags=re.I)
        return v
    def lauf(o):
        if isinstance(o, dict):
            return {neu_text(k): lauf(v) for k, v in o.items()}
        if isinstance(o, list):
            return [lauf(v) for v in o]
        return neu_text(o) if isinstance(o, str) else o
    insel = lauf(insel)
    insel.setdefault("umbenannt", []).extend([a, n, dt.date.today().isoformat()] for a, n in paare)
    open(INSEL, "w", encoding="utf-8").write(json.dumps(insel, ensure_ascii=False, indent=2) + ("\n" if roh.endswith("\n") else ""))


def _gebaeude_bewohner(insel):
    """Wer in einem Gebäude wohnt und deshalb keine Hütte braucht. Ausnahme Muschelpalast
    (Palast-Leitung, befristet): behält seine Hütte mit Namen."""
    return {k.lower().lstrip("@") for k, o in (insel.get("wohnorte") or {}).items()
            if (o[0] if isinstance(o, list) else o) != "Muschelpalast"}


def _haupt_jobs(insel):
    """Wer auf der Haupt-Insel arbeitet (Job in einem Gebäude der Haupt-Insel oder im Muschelpalast)."""
    orte = {g["name"] for g in insel.get("gebaeude", []) if str(g.get("key", "")).startswith("0:")} | {"Muschelpalast", "Kiosk Kunterbunt", "Boba Beach", "Meerkauf", "Porto Pizza", "Strand"}
    return {n.lower().lstrip("@") for n, j in (insel.get("jobs") or {}).items() if j and j[1] in orte}


def einzugszeiten(rows, insel):
    """22.12.: Wann jeder Neue wirklich sichtbar eingezogen ist (ms) – für „NEU“-Schild (48 h) und Begrüßungs-Erfolg.
    Wer noch nicht veröffentlicht ist (fehlt auf origin), bekommt bei jedem Bau die aktuelle Zeit; ab dem Push bleibt sie stehen. Älter als 14 Tage fliegt raus."""
    import subprocess, time
    pfad, jetzt = os.path.join(HIER, "daten", "einzug.json"), int(time.time() * 1000)
    E = json.load(open(pfad, encoding="utf-8")) if os.path.exists(pfad) else {}
    try:
        t = subprocess.run(["git", "show", "origin/claude/sweet-hamilton-2bxep9:muscheltal/daten/einwohner.csv"], cwd=HIER, capture_output=True, text=True, check=True).stdout
        online = {z.split(",")[0].strip().lower().lstrip("@") for z in t.splitlines()[1:]}
    except Exception:
        online = None
    umb = {str(u[1]).lower().lstrip("@") for u in insel.get("umbenannt") or []}
    neu = {}
    for r in rows:
        n = r["name"].lower().lstrip("@")
        if n in umb and n not in E:
            continue  # nur umbenannt, nicht neu
        if online and n not in online and _iso(r.get("datum")) < (dt.date.today() - dt.timedelta(days=30)).isoformat():
            continue  # Rückkehrer mit altem Einzugsdatum (29.12.): kein „NEU“-Schild
        if online and n not in online:
            neu[n] = jetzt
        elif n in E:
            neu[n] = E[n]
        elif _iso(r.get("datum")):
            neu[n] = int(dt.datetime.fromisoformat(_iso(r["datum"]) + "T11:00:00+00:00").timestamp() * 1000)
    neu = {n: t for n, t in neu.items() if t > jetzt - 14 * 864e5}
    json.dump(neu, open(pfad, "w", encoding="utf-8"), ensure_ascii=False, indent=0, sort_keys=True)
    return neu


def _iso(d):
    """„7.11.2026“ → „2026-11-07“ (für den Server)"""
    m = re.match(r"\s*(\d{1,2})\.(\d{1,2})\.(\d{4})", d or "")
    return f"{m[3]}-{int(m[2]):02d}-{int(m[1]):02d}" if m else ""


def _kokos_jobs(insel):
    """Wer auf Kokos-Küste arbeitet (Gebäude mit key 1:… oder Coco Bay, Kokos-Bad, Coast & Cotton) – muss dort wohnen."""
    orte = {g["name"] for g in insel.get("gebaeude", []) if str(g.get("key", "")).startswith("1:")} | {"Coco Bay", "Kokos-Bad", "Coast & Cotton", "KOK(O)S", "CocoCare", "Game Lagoon", "Föhn & Flut", "Matcha Café", "Bizeps-Bucht"}
    return {n.lower().lstrip("@") for n, j in (insel.get("jobs") or {}).items() if j and j[1] in orte}


_ARB_CACHE = {}


def _arbeiter_huetten(sauber, insel):
    """Haupt-Insel-Arbeiter, die (noch) in ihrem Gebäude wohnen, bekommen eine Hütte auf der Haupt-Insel,
    sobald dort eine frei wird (Entfolgen) – vor den Nachrückern. Wer schon eine Hütte hat (platz 0:Zahl), behält sie.
    Gibt die Namen der Arbeiter mit Hütte zurück."""
    if id(sauber) in _ARB_CACHE:  # einmal je Build berechnen (später ist die Platz-Spalte schon umgewandelt)
        return _ARB_CACHE[id(sauber)]
    wo, jobs = _gebaeude_bewohner(insel), _haupt_jobs(insel)
    arbeiter = [j for j, r in enumerate(sauber) if r[0].lower().lstrip("@") in wo and r[0].lower().lstrip("@") in jobs]
    # Arbeiter ohne Gebäude-Wohnung, die schon eine Haupt-Insel-Hütte haben (z. B. von Kokos-Küste umgezogen), behalten sie
    mit = {j for j, r in enumerate(sauber) if r[0].lower().lstrip("@") in jobs and re.fullmatch(r"0:\d+", r[3] or "")}
    warten = [j for j in arbeiter if j not in mit]
    while warten:
        grenzen = inselgrenzen(sauber, insel, mit)
        neu = [j for j in range(min(len(sauber), int(grenzen[0]))) if j not in mit and sauber[j][0].lower().lstrip("@") not in wo
               and not re.fullmatch(r"0:\d+", sauber[j][3] or "")]
        if not neu:
            break
        j = warten.pop(0)
        mit.add(j)
        print(f"Hütte frei: @{sauber[j][0].lstrip('@')} (arbeitet auf der Haupt-Insel) bekommt sie vor @{sauber[max(neu)][0].lstrip('@')}")
    _ARB_CACHE[id(sauber)] = mit
    return mit


def inselgrenzen(sauber, insel, mit_huette=None):
    """Letzte Einwohner-Nr. je Insel. Wer in einem Gebäude wohnt (wohnorte), braucht keine Hütte –
    seine Hütte wird frei und der Nächste rückt nach (Insel fasst dann entsprechend mehr Einwohner).
    mit_huette: Arbeiter, die trotz Gebäude eine Hütte auf der Haupt-Insel haben (zählen dort voll)."""
    wo = _gebaeude_bewohner(insel)
    mit_huette = mit_huette or set()
    sonder = [r[0].lower().lstrip("@") in wo and j not in mit_huette for j, r in enumerate(sauber)]
    grenzen, s = [], 0
    for i_v, v in enumerate(insel["inseln"]):
        if not v["plaetze"]:
            grenzen.append(float("inf")); continue
        start, g = s, s + v["plaetze"]
        if i_v == 0:  # Arbeiter mit Hütte, deren Nr. hinter der Haupt-Insel liegt, belegen dort trotzdem eine Hütte
            aussen = sum(1 for j in mit_huette if j >= g)
            g -= aussen
        while True:
            extra = sum(1 for j in range(start, min(g, len(sauber))) if sonder[j])
            aussen = sum(1 for j in mit_huette if j >= g) if i_v == 0 else 0
            if start + v["plaetze"] + extra - aussen == g:
                break
            g = start + v["plaetze"] + extra - aussen
        s = g
        grenzen.append(g)
    return grenzen


_INSEL_CACHE = {}


def insel_je(sauber, insel):
    """Einmal je Build berechnen: später ist die Platz-Spalte umgewandelt, dann würde die Insel nur nach Nummer geraten."""
    if id(sauber) not in _INSEL_CACHE:
        _INSEL_CACHE[id(sauber)] = _insel_je(sauber, insel)
    return _INSEL_CACHE[id(sauber)]


def _insel_je(sauber, insel):
    """Insel-Index je Einwohner (nach Einwohner-Nr. und Inselgrenzen) – plus Nachbarn-Wünsche (insel.json → nachbarn):
    Ist von einem Paar nur einer auf der Haupt-Insel, zieht der andere dazu; dafür zieht der zuletzt auf die
    Haupt-Insel Gekommene (höchste Nr. dort, ohne Gebäude-Bewohner) auf die Insel des Nachziehenden."""
    mit = _arbeiter_huetten(sauber, insel)
    grenzen = inselgrenzen(sauber, insel, mit)
    isl = [next(i for i, g in enumerate(grenzen) if nr <= g) for nr in range(1, len(sauber) + 1)]
    # 23.11.: Wer schon eine Hütte hat, behält seine Insel – auch wenn durch Auszüge die Nummern nachrücken
    # (sonst wechseln Einzelne ungewollt die Insel). Nur Neue werden nach Nummer verteilt.
    anz = len(sauber)
    for j, r in enumerate(sauber):
        m = re.fullmatch(r"(\d+):(\d+)", str(r[3] or ""))
        if m:
            alt = int(m[1])
            if alt < len(insel["inseln"]) and anz > insel["inseln"][alt]["ab"]:
                isl[j] = alt
    for j in mit:
        isl[j] = 0
    wo = _gebaeude_bewohner(insel)
    idx = {r[0].lower().lstrip("@"): j for j, r in enumerate(sauber)}
    paare = [[idx.get(n.lower().lstrip("@")) for n in paar] for paar in (insel.get("nachbarn") or [])]
    geschuetzt = {j for pa in paare for j in pa if j is not None}
    # 23.12.: Wer auf Kokos-Küste arbeitet, zieht nicht zu Nachbarn auf die Haupt-Insel (sonst tauscht jedes Bauen zwei
    # Unbeteiligte hin und her); wer per Umzugswunsch auf der Haupt-Insel wohnt, wird dort nie verdrängt
    wunsch = {n.lower().lstrip("@") for n in insel.get("umzug_haupt", [])}
    kj = _kokos_jobs(insel) - wunsch
    # 23.12. (Alex, feste Regel): Niemand zieht wegen eines Jobs um und niemand wird nach Kokos-Küste verdrängt – wer auf einer
    # anderen Insel arbeitet, pendelt. Nachbarschaften werden nie aufgelöst, außer Alex sagt es ausdrücklich.
    h = insel["inseln"][0]
    gold0 = (h.get("gold") or {}).get("nr")
    def huette0(j):
        return isl[j] == 0 and not (sauber[j][0].lower().lstrip("@") in wo and j not in mit) and j + 1 != gold0
    def freie0():
        return h["plaetze"] - len({g for g in (h.get("gesperrt") or []) if g < h["plaetze"]}) - sum(1 for j in range(len(sauber)) if huette0(j))
    for gruppe in paare:  # neuer Nachbarn-Wunsch: zieht nur in eine FREIE Hütte der Haupt-Insel, nie im Tausch gegen andere
        if any(j is None for j in gruppe) or len({isl[j] for j in gruppe}) == 1 or not any(isl[j] == 0 for j in gruppe):
            continue
        for k in [j for j in gruppe if isl[j] != 0 and sauber[j][0].lower().lstrip("@") not in kj]:
            if freie0() < 1:
                break
            isl[k] = 0
            print(f"Nachbarn: @{sauber[k][0].lstrip('@')} zieht in eine freie Hütte auf der Haupt-Insel")
    getrennt = [" + ".join("@" + sauber[j][0].lstrip("@") for j in g) for g in paare if all(j is not None for j in g) and len({isl[j] for j in g}) > 1]
    if getrennt:
        print("Hinweis – Nachbarn auf verschiedenen Inseln: " + "; ".join(getrennt))
    # 7.12.: Haupt-Insel immer voll – frei gewordene Hütten (Auszüge) bekommen die, die am frühesten nach Kokos-Küste
    # gezogen sind (niedrigste Einwohner-Nr. dort; ohne Kokos-Job, Gebäude-Bewohner und Nachbarn-Paare)
    frei = freie0()
    gold1 = (insel["inseln"][1].get("gold") or {}).get("nr")
    kand = [j for j in range(len(sauber)) if isl[j] == 1 and j not in geschuetzt and j not in mit and j + 1 != gold1
            and sauber[j][0].lower().lstrip("@") not in wo and sauber[j][0].lower().lstrip("@") not in kj]
    kand = [j for j, r in enumerate(sauber) if isl[j] == 1 and r[0].lower().lstrip("@") in wunsch] + [j for j in kand if sauber[j][0].lower().lstrip("@") not in wunsch]
    for j in kand[:max(0, frei)]:
        isl[j] = 0
        print(f"Auffüllen: @{sauber[j][0].lstrip('@')} zieht von Kokos-Küste auf die Haupt-Insel")
    return isl


def verteile(sauber, insel):
    """Insel je Einwohner-Nr.; jeder behält sein Haus (platz), Frei gewordene werden mit den Nachrückern
    (nach Einwohner-Nr.) besetzt. Gibt Liste 'i:k' zurück."""
    isl = insel_je(sauber, insel)
    wo = _gebaeude_bewohner(insel)
    mit = _arbeiter_huetten(sauber, insel)
    sonder = [r[0].lower().lstrip("@") in wo and j not in mit for j, r in enumerate(sauber)]  # wohnen in einem Gebäude, kein Hütten-Platz
    # ✨ Goldene Hütte (insel.json → inseln[i].gold = {block, nr}): eigener Block mit Wegen rundherum, die Karte setzt
    # Einwohner-Nr. nr dorthin – braucht also keinen normalen Hütten-Platz ("H" wie Gebäude-Bewohner)
    for j in range(len(sauber)):
        g = insel["inseln"][isl[j]].get("gold")
        if g and j + 1 == g["nr"]:
            sonder[j] = True
    plaetze, belegt = [None] * len(sauber), {}
    for j, r in enumerate(sauber):
        if sonder[j]:
            plaetze[j] = "H"
    for j, r in enumerate(sauber):  # 1. Durchgang: wer auf seiner Insel bleibt, behält sein Haus
        if sonder[j]:
            continue
        m = re.fullmatch(r"(\d+):(\d+)", r[3] or "")
        if m and int(m[1]) == isl[j]:
            k, cap = int(m[2]), insel["inseln"][isl[j]]["plaetze"] or 10 ** 9
            if k < cap and k not in belegt.setdefault(isl[j], set()) and k not in set(insel["inseln"][isl[j]].get("gesperrt") or []):
                belegt[isl[j]].add(k)
                plaetze[j] = k
    for j in range(len(sauber)):  # 2. Durchgang: Neue und Umzügler bekommen das nächste freie Haus (nah an der Mitte)
        if plaetze[j] is None and not sonder[j]:
            # gesperrte Plätze (liegen in Blöcken, auf denen später ein Gebäude entstand) nie vergeben – sonst landet die Hütte einsam am Küstenrand
            b, k, gs = belegt.setdefault(isl[j], set()), 0, set(insel["inseln"][isl[j]].get("gesperrt") or [])
            while k in b or k in gs:
                k += 1
            b.add(k)
            plaetze[j] = k
    return [f"{isl[j]}:{plaetze[j]}" for j in range(len(sauber))]


def uebersicht(sauber, insel, out):
    """einwohner.html: alle Einwohner von Muschel-Tal nach Insel, Gründer mit kleiner Münze."""
    import html as H
    erf = open(os.path.join(HIER, "erfolge.html"), encoding="utf-8").read()
    head = erf[:erf.index("<style>") + len("<style>")]
    head = head.replace("<title>Erfolge – Muschel-Tal</title>", "<title>Einwohner – Muschel-Tal</title>").replace(
        "Alle Erfolge und Abzeichen der Bewohner von Muschel-Tal.", "Alle Einwohner von Muschel-Tal auf einen Blick.")
    css = erf[erf.index("<style>") + len("<style>"):erf.index("</style>")]
    keep = "\n".join(l for l in css.split("\n") if l.startswith((":root", " --f", "*{", "body{", ".top", "main{", ".cta{", ".count")))
    m = re.search(r'<svg class="coin".*?</svg>', erf, re.S)
    coin = re.sub(r'class="coin" ', "", m[0]) if m else ""
    coin_uri = "data:image/svg+xml;charset=utf-8," + coin.replace("#", "%23").replace('"', "'").replace("\n", "")
    isl = insel_je(sauber, insel)
    teile = []
    for i, v in enumerate(insel["inseln"]):
        leute = [(j + 1, r) for j, r in enumerate(sauber) if isl[j] == i]
        if not leute or len(sauber) < v["ab"]:
            continue
        li = "".join(f'<li><a href="./?n={H.escape(r[0])}"><span class="nr">{nr}</span><b>{H.escape(r[0])}</b>{"<i class=g title=Gründer></i>" if r[4] else ""}</a></li>' for nr, r in leute)
        teile.append(f'<section><h2>{H.escape(v["emoji"])} {H.escape(v["name"])} <small>{len(leute):,} Einwohner</small></h2><ul>{li}</ul></section>'.replace(",", "."))
    gr = sum(1 for r in sauber if r[4])
    seite = head + "\n" + keep + f"""
.count{{margin-bottom:14px}}
.such{{display:block;width:100%;border:3px solid var(--ink);border-radius:14px;padding:12px 14px;font:800 17px var(--f);margin:0 0 16px;box-shadow:3px 3px 0 var(--ink)}}
section h2{{font-size:22px;margin:22px 0 10px;display:flex;align-items:baseline;gap:8px;flex-wrap:wrap}}
section h2 small{{font-size:14px;color:var(--soft)}}
ul{{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:6px}}
li a{{display:flex;align-items:center;gap:6px;background:#fff;border:2px solid #f0e2c8;border-radius:10px;padding:5px 8px;color:var(--ink);text-decoration:none;min-width:0}}
li a:active{{background:#fff3cf}}
li .nr{{font-size:11px;font-weight:900;color:var(--soft);min-width:26px}}
li b{{font-size:14px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;min-width:0}}
li .g{{flex:none;width:16px;height:16px;background:url("{coin_uri}") center/contain no-repeat}}
.leg{{display:flex;align-items:center;justify-content:center;gap:6px;color:var(--soft);font-weight:800;font-size:14px;margin:-6px 0 14px}}
.leg i{{width:18px;height:18px;background:url("{coin_uri}") center/contain no-repeat}}
.nix{{text-align:center;color:var(--soft);font-weight:800}}
</style>
</head>
<body>
<header class="top"><a href="./">← Zur Karte</a><small>MUSCHEL-TAL</small><h1>👥 Einwohner</h1><p>Alle Bewohner von Muschel-Tal – tipp einen Namen an, um zu seiner Hütte zu fliegen.</p>
<svg viewBox="0 0 400 24" preserveAspectRatio="none"><path d="M0 14 Q25 2 50 14 T100 14 T150 14 T200 14 T250 14 T300 14 T350 14 T400 14 V24 H0Z" fill="#fff4e0"/></svg></header>
<main>
 <div class="count"><span>{len(sauber):,} Einwohner</span><span>{len(teile)} Inseln</span></div>
 <p class="leg"><i></i> = Gründer ({gr:,})</p>
 <input class="such" id="such" type="search" placeholder="Namen suchen …" autocomplete="off" autocapitalize="off" spellcheck="false">
 {"".join(teile)}
 <p class="nix" id="nix" hidden>Niemand gefunden – folgst du schon @muscheltal?</p>
 <a class="cta einz" href="https://www.tiktok.com/@muscheltal" target="_blank" rel="noopener">➕ @muscheltal folgen und einziehen</a>
</main>
<script>
const f=document.getElementById('such');f.addEventListener('input',()=>{{const t=f.value.trim().toLowerCase().replace(/^@/,'');let n=0;
document.querySelectorAll('li').forEach(li=>{{const ok=!t||li.textContent.toLowerCase().includes(t);li.hidden=!ok;if(ok)n++;}});
document.querySelectorAll('section').forEach(s=>s.hidden=![...s.querySelectorAll('li')].some(li=>!li.hidden));document.getElementById('nix').hidden=n>0;}});
</script>
</body>
</html>
""".replace("{len(sauber):,}", "")
    seite = seite.replace(f"{len(sauber):,} Einwohner</span>", f"{len(sauber):,}".replace(",", ".") + " Einwohner</span>").replace(f"Gründer ({gr:,})", "Gründer (" + f"{gr:,}".replace(",", ".") + ")")
    open(os.path.join(out, "einwohner.html"), "w", encoding="utf-8").write(seite)


SPIELSTART = dt.date(2026, 12, 20)  # offizieller Spielstart: seit 24.12.: 21.12. = Tag 1 (Alex)


def namen_verlinken(out, bewohner):
    """🔗 14.12.: @Namen auf den Zusatzseiten antippbar machen → Muschelpass (./?n=%40name)."""
    js = ("<script>(()=>{const B=new Set(" + json.dumps(sorted(bewohner), ensure_ascii=False) + "),RX=/@[a-z0-9._]{2,40}/gi,S=new Set(['SCRIPT','STYLE','A','BUTTON','INPUT','TEXTAREA','svg']);"
          "const w=document.createTreeWalker(document.body,4,{acceptNode(t){if(t.nodeValue.indexOf('@')<0)return 2;for(let e=t.parentElement;e;e=e.parentElement)if(S.has(e.tagName))return 2;return 1;}}),L=[];while(w.nextNode())L.push(w.currentNode);"
          "for(const t of L){const v=t.nodeValue;let m,l=0,f=null;RX.lastIndex=0;while((m=RX.exec(v))){const n=m[0].replace(/\\.+$/,'');if(!B.has(n.slice(1).toLowerCase()))continue;f=f||document.createDocumentFragment();f.append(v.slice(l,m.index));const a=document.createElement('a');a.href='./?n='+encodeURIComponent(n);a.textContent=n;a.style.color='inherit';f.append(a);l=m.index+n.length;}if(f){f.append(v.slice(l));t.replaceWith(f);}}})();</script>")
    for datei in ("news.html", "einwohner.html", "berufe.html", "bau.html", "erfolge.html", "regeln.html"):
        p = os.path.join(out, datei)
        if os.path.exists(p):
            t = open(p, encoding="utf-8").read()
            if "</body>" in t and "namen_verlinken" not in t:
                open(p, "w", encoding="utf-8").write(t.replace("</body>", "<!-- namen_verlinken -->" + js + "\n</body>", 1))


# 26.12. (Alex): News verlinken passend – (Muster in Titel oder Text, Knopf-Text, Ziel). Reihenfolge = Vorrang, höchstens 2 je News. Neue Orte hier eintragen (Name wie im Navi)
HT_FRAGEN = ("Kann ich mein eigenes Haustier", "Wie bekomme ich den Erfolg Herzenstier")  # Cappy-Antworten nur, wenn das Angebot sichtbar ist
NEWS_LINKS = [
    (r"Login-Bonus", "🔥 Zum Login-Bonus", "./?aktion=bonus"),
    (r"Angel-Rangliste", "🏆 Zur Rangliste", "./index.html#rangliste"),
    (r"Angel Fieber", "🎣 Zum Event", "./?aktion=event"), (r"Deine Figur", "🎨 Figur ansehen", "./?aktion=figur"), (r"Freunde.*einladen|von Instagram", "💌 Einladen", "./?aktion=einladen"),
    (r"Alle Erfolge|neue Erfolge", "🏅 Alle Erfolge", "erfolge.html"), (r"Insel-Museum", "🏗️ Zum Bauprojekt", "bau.html#insel-museum"), (r"TCG Muscheltal", "🏗️ Zum Bauprojekt", "bau.html#tcg-muscheltal"), (r"Neu in den Teams|neue Stellen|Neue Ämter|hat eine Bürgermeisterin", "💼 Berufe", "berufe.html"),
] + [(m, "📍 " + n, n) for m, n in [(r"Bizeps-Bucht", "Bizeps-Bucht"), (r"Meerkauf", "Meerkauf"), (r"Coast & Cotton", "Coast & Cotton"), (r"Matcha", "Matcha Café"), (r"Palm Court", "Palm Court"), (r"Föhn & Flut", "Föhn & Flut"), (r"Hotel Sandkorn", "Hotel Sandkorn"),
    (r"Café Miau", "Café Miau"), (r"Golden Pearl", "Golden Pearl"), (r"KOK\(O\)S", "KOK(O)S"), (r"Sandburg(en-Platz)?\b(?!-)", "Sandburg"), (r"Sunken Pearl", "Sunken Pearl"), (r"Weltenbaum", "Weltenbaum"), (r"Angelst|angeln|Angelstelle", "Angelsteg"), (r"Freiluftkino", "Freiluftkino"), (r"Game Lagoon", "Game Lagoon"),
    (r"Kiosk", "Kiosk Kunterbunt"), (r"Boba", "Boba Beach"), (r"Strandbar", "Strandbar"), (r"Porto Pizza", "Porto Pizza"), (r"Tierheim (Pfotenkuss|zuerst)", "Tierheim Pfotenkuss"), (r"CocoCare", "CocoCare"), (r"Werkstatt", "Werkstatt"), (r"Bäckerei", "Bäckerei"), (r"Coco Bay", "Coco Bay"),
    (r"Kokos-Bad", "Kokos-Bad"), (r"Kokos-Anleger", "Kokos-Anleger"), (r"Boots-Anlegestelle", "Haupt-Insel-Anleger"), (r"Ocean Nails", "Ocean Nails"), (r"Açaí", "Açaí-Stand"), (r"Strandvilla steht", "Strandvilla"), (r"Dönerbude", "Dönerbude"), (r"Palast", "Muschelpalast")]]


def news_links(titel, text):
    import re, html as H
    from urllib.parse import quote
    L, t = [], titel + " " + text
    for wo in (titel, t):  # steht im Titel schon etwas Passendes, reicht das
        if L:
            break
        for m, k, z in NEWS_LINKS:
            if len(L) < 2 and re.search(m, wo) and k not in [x[0] for x in L]:
                L.append((k, z if "." in z else "./?ort=" + quote(z, safe="")))
    return '<div class="nl">' + "".join(f'<a href="{z}">{H.escape(k)}</a>' for k, z in L) + "</div>" if L else ""


def nachrichten(insel, out):
    """news.html: alles, was in Muschel-Tal passiert ist – neueste zuerst, nach Datum."""
    import html as H
    erf = open(os.path.join(HIER, "erfolge.html"), encoding="utf-8").read()
    head = erf[:erf.index("<style>") + len("<style>")].replace("<title>Erfolge – Muschel-Tal</title>", "<title>News – Muschel-Tal</title>").replace(
        "Alle Erfolge und Abzeichen der Bewohner von Muschel-Tal.", "Neue Gebäude, neue Berufe und Bauprojekte in Muschel-Tal.")
    css = erf[erf.index("<style>") + len("<style>"):erf.index("</style>")]
    keep = "\n".join(l for l in css.split("\n") if l.startswith((":root", " --f", "*{", "body{", ".top", "main{", ".cta{")))
    start = dt.date.fromisoformat(insel["start"]) if insel.get("start") else None
    gruppen = {}
    for e in insel.get("ereignisse", []):
        gruppen.setdefault(e[0], []).append(e)
    teile, vorher, spaeter = [], [], []
    try:
        from zoneinfo import ZoneInfo
        heute = dt.datetime.now(ZoneInfo("Europe/Berlin")).date()
    except Exception:
        heute = dt.date.today()
    gestartet = heute >= SPIELSTART  # ab 20.12.2026: alte News unter „Vor Spielstart“, Tage zählen neu
    for datum, liste in gruppen.items():
        t, m, j = (int(x) for x in datum.split("."))
        d = dt.date(j, m, t)
        alt = gestartet and d < SPIELSTART
        tag = (d - SPIELSTART).days if gestartet else ((d - start).days + 1 if start else 0)
        kopf = f"{t}. {MONATE[m - 1]} {j}" + (f" <span>Tag {tag}</span>" if tag >= 1 and not alt else "")
        karten = "".join(f'<div class="n"{f""" data-ab="{e[4]}" hidden""" if len(e) > 4 else ""}><div class="em">{H.escape(e[1])}</div><div><h3>{H.escape(e[2])}</h3><p>{H.escape(e[3])}</p>{news_links(e[2], e[3])}</div></div>' for e in liste)
        spaet = all(len(e) > 4 for e in liste)
        (vorher if alt else spaeter if spaet else teile).append(f"<section{' hidden' if spaet else ''}><h2>{kopf}</h2>{karten}</section>")
    seite = head + "\n" + keep + """
section h2{font-size:18px;margin:22px 0 10px;display:flex;align-items:center;gap:8px}
section h2 span{background:var(--sun);border:2px solid var(--ink);border-radius:999px;padding:0 10px;font-size:14px}
.n[hidden],section[hidden]{display:none!important}
.n{display:grid;grid-template-columns:46px 1fr;gap:12px;align-items:start;background:#fff;border:3px solid var(--ink);border-radius:18px;padding:12px;margin-bottom:10px;box-shadow:3px 3px 0 var(--ink)}
.n .em{width:46px;height:46px;border-radius:50%;background:var(--sand);border:2px solid var(--ink);display:grid;place-items:center;font-size:24px}
.n h3{margin:2px 0 2px;font-size:18px;line-height:1.25}
.n p{margin:0;color:var(--soft);font-weight:700;font-size:15px}
.nl{display:flex;flex-wrap:wrap;gap:8px;margin-top:9px}.nl a{background:#e3f4f1;color:#0b5e57;border:2px solid var(--ink);border-radius:999px;padding:6px 12px;font-weight:900;font-size:14px;line-height:1.2;text-decoration:none;white-space:nowrap}
.alt{margin:22px 0 6px}.alt summary{cursor:pointer;list-style:none;display:block;text-align:center;background:#fff;border:3px solid var(--ink);border-radius:999px;padding:10px 16px;font-weight:900;font-size:16px;box-shadow:3px 3px 0 var(--ink)}.alt summary::-webkit-details-marker{display:none}.alt[open] summary{margin-bottom:6px}
</style>
</head>
<body>
<header class="top"><a href="./">← Zur Karte</a><small>MUSCHEL-TAL</small><h1>📰 News</h1><p>Alles, was auf den Inseln passiert ist – neue Inseln, Gebäude, Events, Jobs und Bürgermeister.</p>
<svg viewBox="0 0 400 24" preserveAspectRatio="none"><path d="M0 14 Q25 2 50 14 T100 14 T150 14 T200 14 T250 14 T300 14 T350 14 T400 14 V24 H0Z" fill="#fff4e0"/></svg></header>
<main>
""" + "\n".join(spaeter) + "\n".join(teile[:3]) + (f'''<details class="alt"><summary>📂 Ältere News</summary>{"".join(teile[3:])}</details>''' if len(teile) > 3 else "") + (f'''<details class="alt"{" open" if not teile else ""}><summary>🕰️ Vor Spielstart (bis 19.12.2026)</summary>{"".join(vorher)}</details>''' if vorher else "") + """
<script>/* News mit Startzeit (daten/insel.json, 5. Feld) erscheinen von selbst */function nab(){document.querySelectorAll('[data-ab]').forEach(e=>{if(Date.now()>=Date.parse(e.dataset.ab)){e.hidden=false;e.closest('section').hidden=false;}});}nab();setInterval(nab,30000);</script>
 <a class="cta einz" href="https://www.tiktok.com/@muscheltal" target="_blank" rel="noopener">➕ @muscheltal folgen und einziehen</a>
</main>
</body>
</html>
"""
    open(os.path.join(out, "news.html"), "w", encoding="utf-8").write(seite)



def bauprojekte(sauber, insel, out):
    """bau.html: alle aktuellen Baustellen mit Ziel zur Fertigstellung; Ort verlinkt auf die Karte."""
    import html as H
    from urllib.parse import quote
    erf = open(os.path.join(HIER, "erfolge.html"), encoding="utf-8").read()
    head = erf[:erf.index("<style>") + len("<style>")].replace("<title>Erfolge – Muschel-Tal</title>", "<title>Bauprojekte – Muschel-Tal</title>").replace(
        "Alle Erfolge und Abzeichen der Bewohner von Muschel-Tal.", "Aktuelle Bauprojekte in Muschel-Tal und wann sie fertig werden.")
    css = erf[erf.index("<style>") + len("<style>"):erf.index("</style>")]
    # 2.1. (Alex): Kassenstand schon beim Betreten abrufen, bis dahin keinen alten Stand zeigen
    head = head[:-len("<style>")] + "<script>window.KS=()=>fetch('/api/kasse',{cache:'no-store'}).then(r=>r.ok?r.json():null).catch(()=>null);window.KS1=KS();</script>\n<style>"
    keep = "\n".join(l for l in css.split("\n") if l.startswith((":root", " --f", "*{", "body{", ".top", "main{", ".cta{")))
    n = len(sauber)
    tz = lambda x: f"{x:,}".replace(",", ".")
    teile = []
    basis = n * insel.get("muscheln_pro_einwohner", 5) + insel.get("kasse_korrektur", 0)  # + Story-Boni/Spenden (lädt die Seite live nach)
    rest = max(0, basis)
    for b in insel.get("baustellen", []):  # Reihenfolge = Bau-Reihenfolge, bezahlt aus der Inselkasse
        ist = max(0, min(b["preis"], rest)); rest -= b["preis"]
        pr = min(100, round(ist * 100 / b["preis"]))
        ort = "am Steg der Haupt-Insel" if b.get("ort") == "steg" else (lambda n: "auf der " + n if n.startswith("Haupt") else "auf " + n)(insel["inseln"][int(b["key"].split(":")[0])]["name"] if b.get("key") else "Haupt-Insel")
        zk = re.sub(r"[^0-9a-zA-Z_-]", "", str(b.get("key") or b["name"]).replace(":", "_", 1).replace(",", "_", 1))  # wie zielKey() in vorlage.html
        teile.append(f'''<div class="bp" id="{re.sub(r"[^a-z]+", "-", b["name"].lower().replace("ö","oe").replace("ü","ue").replace("ä","ae")).strip("-")}" data-preis="{b["preis"]}" data-z="{zk}"><div class="kopf"><span class="em">{H.escape(b.get("emoji", "🏗️"))}</span><div><b>{H.escape(b["name"])}</b><small>{H.escape(ort)}</small></div></div>
<div class="bar"><i style="width:{pr}%"></i></div><div class="zl"><span class="ist">{tz(ist)} von {tz(b["preis"])} 🐚</span><span class="noch">noch {tz(b["preis"] - ist)} 🐚</span></div><div class="bpk"><a class="spb" href="./#spenden={zk}">💛 Für dieses Projekt spenden</a><a class="kl" href="./?ort={quote(b["name"])}">📍 Auf der Karte ansehen →</a></div></div>''')
    leer = '<p class="hint">Gerade wird nichts gebaut. Neue Projekte kommen bald!</p>' if not teile else ""
    seite = head + "\n" + keep + """
.hint{background:#fff;border:3px dashed var(--ink);border-radius:18px;padding:14px;margin:4px 0 18px;font-weight:800;text-align:center}
#projekte,.bp{scroll-margin-top:14px}
.bp{display:block;background:#fff;border:3px solid var(--ink);border-radius:20px;padding:14px;margin-bottom:14px;box-shadow:4px 4px 0 var(--ink);color:var(--ink);text-decoration:none}
.kopf{display:flex;align-items:center;gap:12px}
.em{font-size:34px;line-height:1}
.kopf{min-width:0}.kopf>div{min-width:0}
.kopf b{display:block;font-size:min(22px,5.6vw);font-weight:900;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.kopf small{display:block;font-size:14px;font-weight:800;color:#7a5a2b}
.bar{height:14px;background:#f0e2c8;border:2px solid var(--ink);border-radius:999px;overflow:hidden;margin:12px 0 6px}
.bar i{display:block;height:100%;background:#2e9e5b}
.zl{display:flex;justify-content:space-between;gap:10px;font-size:14px;font-weight:900}
.bpk{display:flex;flex-direction:column;gap:8px;margin-top:10px}
.spb{display:block;text-align:center;background:#ffd23f;color:var(--ink);border:3px solid var(--ink);border-radius:14px;padding:10px;font-weight:900;font-size:16px;text-decoration:none;box-shadow:3px 3px 0 var(--ink)}
.spb[hidden]{display:none}
.kl{font-size:14px;font-weight:900;color:#0a8fd0;text-decoration:none}
@media (min-width:900px){main{max-width:1040px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:20px;align-items:start}main>.shint,main>.hint,main>.cta{grid-column:1/-1}}
.laedt .bar i{width:0!important}.laedt .zl{position:relative}.laedt .zl span{visibility:hidden}.laedt .zl::after{content:'Stand wird geladen …';position:absolute;left:0;color:#7a5a2b}
.shint{font-size:13px;font-weight:800;color:#7a5a2b;text-align:center;margin:0 0 16px}
</style>
</head>
<body>
<header class="top"><a href="./">← Zur Karte</a><small>MUSCHEL-TAL</small><h1>🏗️ Aktuelle Bauprojekte</h1><p>Was gerade gebaut wird. Die Inselkasse füllt sich durch Spenden und 1 Muschel-Taler von jeder Fährfahrt – sie bezahlt zuerst das oberste Projekt, dann das nächste. Mit einer Spende entscheidest du selbst, welches Projekt deine Muschel-Taler bekommt.</p>
<svg viewBox="0 0 400 24" preserveAspectRatio="none"><path d="M0 14 Q25 2 50 14 T100 14 T150 14 T200 14 T250 14 T300 14 T350 14 T400 14 V24 H0Z" fill="#fff4e0"/></svg></header>
<main class="laedt">
""" + ('<p class="shint" id="projekte">Such dir aus, wohin deine Muschel-Taler gehen: Tipp bei einem Projekt auf „💛 Für dieses Projekt spenden“.</p>' if teile else "") + leer + "\n".join(teile) + """
 <a class="cta einz" href="https://www.tiktok.com/@muscheltal" target="_blank" rel="noopener">🐚 Folgen &amp; mitbauen</a>
</main>
<script>/* Inselkasse live: Story-Boni + Spenden dazu, Projekte der Reihe nach füllen */
const zeig=d=>{if(!d||!(d.bonus>=0))return;let k=Math.max(0,""" + str(basis) + """+d.bonus);const f=x=>x.toLocaleString('de-DE');
const Z=d.ziel||{},B=[...document.querySelectorAll('.bp[data-preis]')];B.forEach(a=>{k-=Math.min(+a.dataset.preis,Z[a.dataset.z]||0);});
B.forEach(a=>{const p=+a.dataset.preis,z=Math.min(p,Z[a.dataset.z]||0),t=Math.max(0,Math.min(p-z,k)),i=z+t;k-=t;const sb=a.querySelector('.spb');if(sb)sb.hidden=i>=p;a.querySelector('.bar i').style.width=Math.min(100,Math.round(i*100/p))+'%';a.querySelector('.ist').textContent=f(i)+' von '+f(p)+' 🐚';a.querySelector('.noch').textContent='noch '+f(p-i)+' 🐚';});};
const fertig=()=>document.querySelector('main').classList.remove('laedt');
const lade=p=>p.then(d=>{zeig(d);fertig();});lade(window.KS1);setTimeout(fertig,6000);
addEventListener('pageshow',e=>{if(e.persisted)lade(KS());});</script>
</body>
</html>
"""
    open(os.path.join(out, "bau.html"), "w", encoding="utf-8").write(seite)


def auslagern(out):
    """Schnelleres Laden: Programmcode der Karte als eigene Datei app.<hash>.js (verkleinert, falls terser da ist).
    Der Browser speichert sie dauerhaft (Netlify-Header: immutable) – beim nächsten Besuch wird sie nicht neu geladen
    und kann vorkompiliert ausgeführt werden. Die täglich wechselnden Daten bleiben klein in der Seite (JSON.parse)."""
    import hashlib, subprocess, glob, tempfile
    f = os.path.join(out, "index.html")
    t = open(f, encoding="utf-8").read()
    a = t.find("<script>\nconst DATA=")
    if a < 0:
        return
    e = t.find("</script>", a)
    body = t[a + len("<script>\n"):e]
    z = body.find("\n")
    datalinie, code = body[:z], body[z + 1:]
    roh = datalinie[len("const DATA="):].rstrip(";")
    daten = "<script>const DATA=JSON.parse(" + json.dumps(roh, ensure_ascii=False).replace("</", "<\\/") + ");</script>"
    def klein(roh_js):  # verkleinern (auf Netlify per npm installiert; lokal optional)
        try:
            k = subprocess.run(["node", "-e", "const {minify}=require('terser');let s='';process.stdin.on('data',d=>s+=d).on('end',()=>minify(s,{compress:{keep_fargs:true,keep_fnames:true},mangle:{keep_fnames:true},format:{comments:false}}).then(r=>process.stdout.write(r.code)).catch(e=>{console.error(e.message);process.exit(1);}))"],
                               input=roh_js, capture_output=True, text=True, timeout=180, cwd=os.path.dirname(HIER)).stdout
            return k if len(k) >= len(roh_js) * .5 else roh_js
        except Exception:
            return roh_js
    # 28.12.: in zwei Pakete teilen (teilen.cjs): Karte zuerst, Fenster/Cappy/Spiele/Erfolgsbilder direkt danach. Klappt das nicht, bleibt alles in einem Paket.
    teil1, teil2 = code, ""
    with tempfile.TemporaryDirectory() as tmp:
        p = [os.path.join(tmp, x) for x in ("alles.js", "1.js", "2.js")]
        open(p[0], "w", encoding="utf-8").write(code)
        try:
            e2 = subprocess.run(["node", os.path.join(HIER, "teilen.cjs")] + p, capture_output=True, text=True, timeout=120)
            print((e2.stdout + (e2.stderr if e2.returncode == 0 else "Pakete: nicht geteilt (acorn fehlt?)")).strip())
            if e2.returncode == 0:
                teil1, teil2 = (open(x, encoding="utf-8").read() for x in p[1:])
        except Exception as f2:
            print("Pakete: nicht geteilt", f2)
    js, js2 = klein(teil1), klein(teil2) if teil2 else ""
    h, h2 = (hashlib.sha1(x.encode("utf-8")).hexdigest()[:10] for x in (js, js2))
    for alt in glob.glob(os.path.join(out, "app.*.js")):
        os.remove(alt)
    open(os.path.join(out, "app." + h + ".js"), "w", encoding="utf-8").write(js)
    if js2:
        open(os.path.join(out, "app.p2." + h2 + ".js"), "w", encoding="utf-8").write(js2)
        daten = "<script>window.P2SRC='app.p2." + h2 + ".js'</script>" + daten
    t = t[:a] + daten + '\n<script src="app.' + h + '.js" defer></script>' + t[e + len("</script>"):]
    # schneller Start: Programmcode schon im Kopf anfordern (parallel zum Rest der Seite)
    t = t.replace("</head>", '<link rel="preload" href="app.' + h + '.js" as="script">\n</head>', 1)
    open(f, "w", encoding="utf-8").write(t)
    print(f"Programmcode ausgelagert: app.{h}.js ({len(js) // 1024} KB, vorher {len(code) // 1024} KB)")


def schnell(out):
    """Seitenwechsel ohne spürbare Ladezeit: weiche Übergänge (View Transitions), Unterseiten werden beim
    Antippen/Überfahren vorgeladen (bzw. in Chrome vorgerendert), „← Zur Karte“ springt per Zurück sofort
    auf die noch geladene Karte (Back-Forward-Cache) statt sie neu zu laden."""
    css = "<style>@view-transition{navigation:auto}</style>"
    unter = ["bau.html", "berufe.html", "einwohner.html", "news.html", "regeln.html", "erfolge.html", "impressum.html", "datenschutz.html", "agb.html"]
    spec = '<script type="speculationrules">{"prerender":[{"where":{"href_matches":"/*.html"},"eagerness":"moderate"}],"prefetch":[{"where":{"href_matches":"/*"},"eagerness":"moderate"}]}</script>'
    vor = """<script>(()=>{const done=new Set(),pre=u=>{if(done.has(u))return;done.add(u);try{const l=document.createElement('link');l.rel='prefetch';l.href=u;document.head.appendChild(l);fetch(u,{credentials:'same-origin'}).catch(()=>{});}catch(e){}};
const h=e=>{const a=e.target.closest&&e.target.closest('a[href]');if(!a)return;const u=new URL(a.href,location.href);if(u.origin===location.origin&&u.pathname!==location.pathname)pre(u.pathname);};
addEventListener('pointerdown',h,{passive:true});addEventListener('mouseover',h,{passive:true});addEventListener('touchstart',h,{passive:true});
})();</script>"""
    # 23.12.: Fußzeile auf allen Seiten genau wie auf der Startseite (Vorlage: $('foot') in vorlage.html); die Lupe öffnet seit 28.12. ihr Fenster direkt auf der Seite (kein Seitenwechsel mehr)
    lupe = re.search(r"const LUPE_SVG='(.*?)';", open(os.path.join(HIER, "vorlage.html"), encoding="utf-8").read()).group(1)
    leiste = OLEISTE_JS.replace("@LEISTE@", open(os.path.join(HIER, "leiste.js"), encoding="utf-8").read())
    cappy = re.search(r"const cpBild=\(\)=>'(<svg.*?</svg>)'", open(os.path.join(HIER, "vorlage.html"), encoding="utf-8").read()).group(1).replace("#(", "(").replace('f#"', 'f"').replace('m#"', 'm"').replace('o#"', 'o"').replace("f#)", "f)").replace("m#)", "m)").replace("o#)", "o)")
    # 26.12.: quelle.js – Texte und Links je nach Herkunft (TikTok, Instagram, beides)
    quelle = open(os.path.join(HIER, "quelle.js"), encoding="utf-8").read()
    FUSS = ('<footer class="ft"><a class="cpfuss" href="./?aktion=cappy">🦫 Hilfe oder eine Frage? <b>Frag Cappy!</b></a><a href="https://www.tiktok.com/@muscheltal" target="_blank" rel="noopener">@muscheltal</a> auf TikTok<button type="button" class="ftl" aria-label="Lupe">' + lupe + '</button>'
            '<div class="legal-fuss"><a href="regeln.html">📜 Regeln</a> · <a href="impressum.html">Impressum</a> · <a href="datenschutz.html">Datenschutz</a> · <a href="agb.html">AGB</a></div></footer>'
            '<script>try{if((JSON.parse(localStorage.getItem("mt-claim")||"null")||{}).n)document.documentElement.classList.add("verkn");if(((JSON.parse(localStorage.getItem("mt-erf")||"{}")||{})[String((JSON.parse(localStorage.getItem("mt-claim")||"null")||{}).n||"-").toLowerCase()]||{}).LUPE)document.documentElement.classList.add("luphat");}catch(e){}</script><style>/* wer schon mitspielt, braucht kein „folgen und einziehen“ */.verkn .cta.einz{display:none!important}.luphat footer.ft .ftl{display:none!important}footer.ft button.ftl{padding:0;border:0;background:none;color:inherit;cursor:pointer;-webkit-tap-highlight-color:transparent}#lupf{position:fixed;inset:0;z-index:90;display:flex;align-items:center;justify-content:center;padding:16px;background:rgba(42,27,18,.55)}#lupf .lb{position:relative;box-sizing:border-box;width:100%;max-width:330px;max-height:100%;overflow:auto;background:#fff8ec;border:3px solid #2a1b12;border-radius:22px;box-shadow:0 6px 0 #2a1b12;padding:22px 18px 18px;text-align:center;color:#2a1b12;font-size:15px;font-weight:600;line-height:1.4}#lupf h2{margin:8px 0 2px;font-size:22px;line-height:1.15}#lupf p{margin:6px 0 0}#lupf .lm{width:92px;height:92px;margin:0 auto;border-radius:50%;border:4px solid #2a1b12;background:radial-gradient(circle at 35% 28%,#fff6c8,#ffc83a 60%,#e79a12);box-shadow:inset 0 0 0 5px rgba(255,255,255,.45),0 4px 0 #2a1b12;display:grid;place-items:center}#lupf .lm svg{width:56px;height:56px}#lupf .lg{display:inline-block;margin-top:10px;padding:5px 14px;border-radius:999px;border:2.5px solid #2a1b12;background:#ffd23f;font-weight:900}#lupf .lk{display:block;margin-top:14px;padding:11px;border:3px solid #2a1b12;border-radius:999px;background:#ff5d8f;color:#fff!important;font-weight:900;text-decoration:none!important;box-shadow:0 3px 0 #2a1b12}#lupf .lz{position:absolute;right:6px;top:6px;width:40px;height:40px;border:0;background:none;font-size:26px;font-weight:900;color:#2a1b12;cursor:pointer}</style><style>footer.ft a.cpfuss{display:block;width:max-content;max-width:100%;margin:0 auto 18px;padding:10px 18px;border:2.5px solid #2a1b12;border-radius:999px;background:#fff3d6;box-shadow:0 3px 0 #2a1b12;color:#2a1b12!important;text-decoration:none!important;font-size:15px;font-weight:700!important;box-sizing:border-box}footer.ft{padding:30px 16px 14px;margin:0;text-align:center;color:#7a5a45;font-size:14px;font-weight:600;line-height:1.5;background:none;border:0}footer.ft a{color:#7a5a45;font-weight:600;text-decoration:underline}footer.ft .ftl{display:block;margin:16px auto 0;width:30px;height:30px;opacity:.28;animation:lupeblink 6s ease-in-out infinite}footer.ft .ftl svg{width:100%;height:100%;display:block}footer.ft .legal-fuss{font-size:13px;margin-top:8px;opacity:.8}@keyframes lupeblink{0%,84%,100%{opacity:.28;filter:none;transform:none}90%{opacity:1;filter:drop-shadow(0 0 7px #ffd23f) drop-shadow(0 0 2px #ffb000);transform:scale(1.15) rotate(-8deg)}}@media(prefers-reduced-motion:reduce){footer.ft .ftl{animation:none}}</style>')
    vor_lupe = """<script>/* 28.12. (Alex): Lupe in der Fußzeile öffnet ihr Fenster direkt hier, ohne Seitenwechsel */(()=>{let k;const J=(x,v)=>{try{return JSON.parse(localStorage.getItem(x)||'null')||v;}catch(e){return v;}},esc=t=>String(t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const zeig=(h,t,g,l)=>{const a=document.getElementById('lupf');if(a)a.remove();const d=document.createElement('div');d.id='lupf';d.innerHTML='<div class="lb" role="dialog" aria-modal="true"><button class="lz" type="button" aria-label="Schließen">×</button><div class="lm">'+k.innerHTML+'</div><h2>'+h+'</h2>'+t+(g?'<div class="lg">'+g+'</div>':'')+(l||'')+'</div>';d.onclick=e=>{if(e.target===d||e.target.closest('.lz'))d.remove();};document.body.appendChild(d);};
addEventListener('keydown',e=>{const d=document.getElementById('lupf');if(d&&e.key==='Escape')d.remove();});
const weg=()=>document.documentElement.classList.add('luphat');const hab=()=>{zeig('Schon gefunden 🔍','<p>Die Lupe hast du bereits. Gute Augen!</p>','','<a class="lk" href="erfolge.html">🏅 Zu den Erfolgen</a>');weg();};
const los=async()=>{const c=J('mt-claim',null);if(!c||!c.n){zeig('Gut entdeckt! 🔍','<p>Den geheimen Erfolg <b>„Die Lupe“</b> bekommst du, sobald du deinen Namen verknüpft hast.</p>','','<a class="lk" href="./?aktion=verknüpfen">🔐 Namen verknüpfen</a>');return;}
const n=String(c.n).toLowerCase(),L=J('mt-erf',{});if((L[n]||{}).LUPE){hab();return;}if(k.disabled)return;k.disabled=true;const ts=Date.now(),P=(u,d)=>fetch(u,{method:'POST',keepalive:true,headers:{'content-type':'application/json'},body:JSON.stringify(d)});let ok=0;
try{const r=await P('/api/muscheln',{act:'erf',name:c.n,token:c.t,key:'LUPE'}),d=r.ok?await r.json():null;ok=d&&d.ok===true?1:d&&d.ok===false?2:0;}catch(e){}k.disabled=false;
if(!ok){zeig('Kein Netz 📶','<p>Gerade klappt die Verbindung nicht. Tipp gleich nochmal auf die Lupe!</p>');return;}
const M=J('mt-erf',{});(M[n]=M[n]||{}).LUPE=ts;try{localStorage.setItem('mt-erf',JSON.stringify(M));}catch(e){}if(ok===2){hab();return;}P('/api/erfolge',{name:n,key:'LUPE',ts}).catch(()=>{});
zeig('Geheimer Erfolg! ✨','<p style="font-size:18px;font-weight:900">Die Lupe</p><p>Du bist richtig neugierig, '+esc(c.n)+'! Genau das wird hier belohnt.</p>','+5&nbsp;🐚 Muschel-Taler','<a class="lk" href="erfolge.html">🏅 Zu meinen Erfolgen</a>');weg();};document.addEventListener('click',e=>{k=e.target.closest('footer.ft .ftl');if(k)los();});})();</script>"""
    for name in ["index.html"] + unter:
        f = os.path.join(out, name)
        if not os.path.exists(f):
            continue
        t = open(f, encoding="utf-8").read()
        if "@view-transition" in t:
            continue
        t = t.replace("</head>", css + (spec if name == "index.html" else "") + "</head>", 1)
        t = t.replace("</body>", vor + "</body>", 1) if "</body>" in t else t + vor
        if name != "index.html":
            t = t.replace("</body>", vor_lupe + "</body>", 1)
        if name != "index.html" and "/api/stat" not in t:  # Unterseiten zählen als eigener Besuch (Neuladen nicht)
            t = t.replace("</body>", STAT_UNTER.replace("@SEITE@", name[:-5]) + "</body>", 1)
        if name != "index.html":  # 28.12. (Alex): feste Leiste oben, Cappy immer an derselben Stelle rechts, nichts wird verdeckt
            ti = re.sub(r"&shy;", "", re.search(r'<header class="top">.*?<h1>(.*?)</h1>', t, re.S).group(1))
            recht_s = name in ("agb.html", "datenschutz.html", "impressum.html")  # Rechtstexte behalten ihre volle Überschrift auf der Seite
            ti = {"AGB und Widerrufsbelehrung": "📜 AGB", "🏗️ Aktuelle Bauprojekte": "🏗️ Bauprojekte", "Datenschutzerklärung": "🔐 Datenschutz", "Impressum": "🐚 Impressum"}.get(ti, ti)
            t = t.replace('<header class="top">', '<header class="top' + ("" if recht_s else " obt") + '">', 1).replace('<a href="./">← Zur Karte</a>', "", 1)
            t = t.replace("</header>", '</header><nav class="obl" id="oleiste" aria-label="Menü"><a class="obz" href="./">← Erkunden</a><a class="obi" href="./" aria-label="Zur Insel" hidden>🏝️</a><div class="obt" aria-hidden="true"></div><a class="obc" href="./?aktion=cappy" aria-label="Cappy fragen: Hilfe zum Spiel"><i>' + cappy + "</i></a></nav>" + leiste.replace("@TITEL@", ti), 1)
            t = t.replace("</head>", OLEISTE_CSS + "</head>", 1)
        if name != "index.html" and 'class="legal-fuss"' not in t:  # Impressum/Datenschutz von jeder Seite erreichbar
            t = t.replace("</body>", FUSS + "</body>", 1)
        if name != "index.html":
            t = t.replace("</body>", "<script>(()=>{" + quelle + "qSeite(document.body);window.qT=qT;window.QW=QW;window.QTT=QTT;window.QIG=QIG;})();</script></body>", 1)
        open(f, "w", encoding="utf-8").write(t)

# 28.12.: feste Leiste der Unterseiten (erscheint beim Scrollen); Cappy sitzt immer rechts oben an derselben Stelle
OLEISTE_CSS = "<style>" + open(os.path.join(HIER, "leiste.css"), encoding="utf-8").read() + """#oleiste{z-index:7}header.top{padding-top:calc(72px + env(safe-area-inset-top,0px))!important}header.top>small,header.top.obt>h1{position:absolute!important;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);margin:0!important}html{scroll-padding-top:calc(64px + env(safe-area-inset-top,0px))}</style>"""
# Zurück-Knopf der Unterseiten: Name der Seite, von der man kam (auch ein auf der Karte offenes Menü), sonst „Erkunden“
OLEISTE_JS = """<script>(()=>{
@LEISTE@
const l=document.getElementById('oleiste'),z=l.querySelector('.obz'),S=(k,v)=>{try{sessionStorage.setItem(k,v);}catch(e){}};let von='',karte=false,V=null;
try{const r=document.referrer&&new URL(document.referrer);if(r&&r.origin===location.origin&&history.length>1&&r.pathname!==location.pathname){const m=/([a-z]+)(\\.html)?$/.exec(r.pathname);if(r.pathname==='/'||m&&m[1]==='index'){karte=true;V=JSON.parse(sessionStorage.getItem('mt-von')||'null');von=V&&V.n||'';}else if(m)von=OBSEITE[m[1]]||'';}}catch(e){}
const f=()=>obSetz(l,'@TITEL@',von||'Erkunden',!!von);f();let b=innerWidth;addEventListener('resize',()=>{if(innerWidth!==b){b=innerWidth;f();}});
z.onclick=e=>{if(!von&&!karte)return;e.preventDefault();S('mt-zu',von?(karte?'menue':''):'insel');history.back();};
/* 🏝️: zurück bis zur noch geladenen Karte, sonst neu öffnen */l.querySelector('.obi').onclick=e=>{try{const v=JSON.parse(sessionStorage.getItem('mt-von')||'null'),c=window.navigation&&navigation.currentEntry;if(v&&v.i>=0&&c&&v.i<c.index&&new URL(navigation.entries()[v.i].url).pathname==='/'){e.preventDefault();S('mt-zu','insel');history.go(v.i-c.index);}}catch(x){}};
})();</script>"""

# Anonyme Besuchs-Statistik für Unterseiten (wie auf der Startseite: zufällige Nummer nur im Arbeitsspeicher, zählt ab 3 s sichtbar)
STAT_UNTER = """<script>(()=>{if(navigator.webdriver)return;try{if(localStorage.getItem('mt-nostat'))return;}catch(e){}
const n='@SEITE@',ua=navigator.userAgent||'',r=(document.referrer||'').toLowerCase(),q=new URLSearchParams(location.search);let nv=null;try{nv=performance.getEntriesByType('navigation')[0];}catch(e){}
const ST={sid:(crypto.randomUUID?crypto.randomUUID():String(Math.random())).replace(/[^a-z0-9]/gi,'').slice(0,32).toLowerCase(),t0:Date.now(),dauer:0,sicht:0,bereiche:{},ereignisse:{besuch:1},ende:'unterseite_'+n,seite:n,neu:nv&&nv.type==='reload'?0:1,konto:0,
geraet:/iPad|Tablet/i.test(ua)||(/Macintosh/.test(ua)&&navigator.maxTouchPoints>1)?'tablet':/Mobi|Android|iPhone/i.test(ua)?'handy':'computer',
quelle:q.get('von')?'einladung':/musical_ly|bytedancewebview|tiktok|trill_/i.test(ua)?'tiktok_app':/tiktok/.test(r)?'tiktok':/instagram/i.test(ua)||/instagram/.test(r)?'instagram':/whatsapp|wa\\.me/.test(r)?'whatsapp':/snapchat/.test(r)?'snapchat':/google|bing|duckduckgo|ecosia/.test(r)?'suchmaschine':r&&r.includes(location.host)?'intern':r?'andere_seite':'direkt'};
setInterval(()=>{if(document.hidden)return;ST.sicht++;ST.bereiche['unterseite_'+n]=ST.sicht;},1000);
let g='';const s=()=>{if(ST.sicht<3)return;ST.dauer=Math.round((Date.now()-ST.t0)/1000);const b=JSON.stringify(ST);if(b===g)return;g=b;try{if(navigator.sendBeacon)navigator.sendBeacon('/api/stat',new Blob([b],{type:'application/json'}));else fetch('/api/stat',{method:'POST',body:b,keepalive:true});}catch(e){}};
setInterval(s,60000);addEventListener('visibilitychange',()=>{if(document.hidden)s();});addEventListener('pagehide',s);})();</script>"""

def fest_pruefen(insel):
    """🎉 Palast-Fest darf sich nicht mit anderen Terminen auf dem Muschelplatz/am Palast überschneiden – sonst Abbruch."""
    import datetime as _dt
    P = insel.get("palastfest") or {}
    if P.get("start"):
        s = _dt.datetime.strptime(P["start"], "%Y-%m-%dT%H:%M")
    elif P.get("woechentlich"):  # 7.12.: jede Woche (tag wie in JS: 0 = So, 1 = Mo …)
        w = P["woechentlich"]
        heute = _dt.date.today()
        d = next(heute + _dt.timedelta(days=k) for k in range(7) if ((heute + _dt.timedelta(days=k)).weekday() + 1) % 7 == w["tag"])
        s = _dt.datetime.combine(d, _dt.datetime.strptime(w["zeit"], "%H:%M").time())
    else:
        return
    e = s + _dt.timedelta(minutes=P.get("dauer") or 60)
    # feste Termine am Muschelplatz (Wochentag Mo=0 … So=6, Stunden) – siehe termin0() in vorlage.html
    TERMINE = [(2, 6, 12, "Wochenmarkt (Mi 6–12 Uhr)"), (4, 20, 20.5, "Feuerwerk (Fr 20:00–20:30 Uhr)"), (5, 10, 18, "Flohmarkt (Sa 10–18 Uhr)"), (6, 16, 19, "Konzert der Muschelband (So 16–19 Uhr)")]
    for wd, h0, h1, name in TERMINE:
        for d in range(-1, 2):
            tag = (s + _dt.timedelta(days=d)).date()
            if tag.weekday() != wd:
                continue
            a = _dt.datetime.combine(tag, _dt.time()) + _dt.timedelta(hours=h0)
            b = _dt.datetime.combine(tag, _dt.time()) + _dt.timedelta(hours=h1)
            if s < b and a < e:
                raise SystemExit("⚠️ Palast-Fest " + s.strftime("%a %d.%m. %H:%M") + "–" + e.strftime("%H:%M") + " überschneidet sich mit: " + name + " – bitte eine andere Uhrzeit wählen.")
    print("🎉 Palast-Fest " + s.strftime("%d.%m. %H:%M") + "–" + e.strftime("%H:%M") + ": keine Überschneidung mit anderen Terminen am Palast")


# Orte mit offener Stelle (Berufe-Seite, Job-Schild, Hinweis im Insel-Infos-Menü): Ort -> (Text, Personal insgesamt).
# Sobald so viele Leute dort arbeiten (insel.json „jobs“), verschwinden Ausschreibung und Schild von selbst.
SUCHT_ORTE = {"Bizeps-Bucht": ("1 Trainer/in gesucht", 3),
              "Golden Pearl": ("Personal gesucht", 3), "KOK(O)S": ("1 Barkeeper/in gesucht", 3),
              "Boba Beach": ("Personal gesucht", 4),
              "Föhn & Flut": ("Personal gesucht", 3), "Game Lagoon": ("Personal gesucht", 4), "Porto Pizza": ("Personal gesucht", 4),  # 27.12. (Alex)
              "Palm Court": ("1 Balljunge/Ballmädchen gesucht", 2),  # 28.12. (Alex)
              "Kokos-Bad": ("Personal gesucht", 4), "Kiosk Kunterbunt": ("Personal gesucht", 4)}


def offene_stellen(insel):
    """Ort -> (Text, Anzahl): feste Ausschreibungen (SUCHT_ORTE) + durch Auszug frei gewordene Jobs (insel.json „stellen_soll“).
    Sobald die Rolle dort wieder besetzt ist, verschwindet die Ausschreibung von selbst."""
    da = {}
    for v in (insel.get("jobs") or {}).values():
        if v:
            da[(v[1], v[0])] = da.get((v[1], v[0]), 0) + 1
    leute = lambda o: sum(n for (ort, _), n in da.items() if ort == o)
    aus = {o: (t, int(t.split()[0]) if t[0].isdigit() else 1) for o, (t, soll) in SUCHT_ORTE.items() if leute(o) < soll}
    for ort, rollen in (insel.get("stellen_soll") or {}).items():
        fehlt = {k: n - da.get((ort, k), 0) for k, n in rollen.items() if n > da.get((ort, k), 0)}
        if not fehlt:
            continue
        name = lambda k, n: ("Personal" if n == 1 else f"{n} fürs Team") if k == "Team" else (k if n == 1 else f"{n}× {k}")
        fest, zahl = aus.get(ort, ("", 0))
        teile = [name(k, n) for k, n in sorted(fehlt.items(), key=lambda x: x[0] == "Team")]
        if fest and fest[: -len(" gesucht")] not in teile:
            teile.append(fest[: -len(" gesucht")])
        else:
            zahl = 0
        aus[ort] = (" und ".join(teile) + " gesucht", zahl + sum(fehlt.values()))
    return aus


# 26.12. (Alex): Bewerbungstext je Ort (wo, 1-2 Stärken) – zusammen höchstens 150 Zeichen, damit er auch als TikTok-Kommentar passt. Neue Gebäude hier eintragen
BEWERBUNG = {
    "Dönerbude": ("in der Dönerbude", "Ich bin flink und bleib auch bei langen Schlangen freundlich."),
    "Strandbar": ("in der Strandbar", "Ich mixe gern Getränke und hab immer gute Laune."),
    "Açaí-Stand": ("am Açaí-Stand", "Ich liebe frisches Obst und richte alles hübsch an."),
    "Werkstatt": ("in der Werkstatt", "Ich schraube gern und finde jeden Fehler."),
    "Bäckerei": ("in der Bäckerei", "Ich backe richtig gern und bin auch früh morgens gut drauf."),
    "Ocean Nails": ("bei Ocean Nails", "Ich bin kreativ und hab eine ruhige Hand."),
    "Tierheim Pfotenkuss": ("im Tierheim Pfotenkuss", "Ich liebe Tiere und kümmere mich geduldig um sie."),
    "Hotel Sandkorn": ("im Hotel Sandkorn", "Ich bin ordentlich und sorge dafür, dass sich alle wohlfühlen."),
    "Meerkauf": ("im Meerkauf", "Ich bin ordentlich und helfe allen gern beim Einkaufen."),
    "Coco Bay": ("in der Coco Bay", "Ich mixe gern Cocktails und bringe gute Stimmung mit."),
    "Kokos-Bad": ("im Kokos-Bad", "Ich schwimme gut und passe aufmerksam auf alle auf."),
    "Coast & Cotton": ("bei Coast & Cotton", "Ich liebe Mode und berate andere gern."),
    "KOK(O)S": ("im KOK(O)S", "Ich mixe gern Drinks und sorge für richtig gute Stimmung."),
    "CocoCare": ("bei CocoCare", "Ich kenn mich mit Pflege aus und berate andere gern."),
    "Game Lagoon": ("in der Game Lagoon", "Ich zocke für mein Leben gern und erkläre Spiele gut."),
    "Café Miau": ("im Café Miau", "Ich liebe Katzen und serviere immer mit einem Lächeln."),
    "Föhn & Flut": ("bei Föhn & Flut", "Ich hab ein Händchen für Haare und höre gern zu."),
    "Palm Court": ("auf dem Palm Court", "Ich bin flink, liebe Tennis und verliere keinen Ball aus den Augen."),
    "Matcha Café": ("im Matcha Café", "Ich liebe Matcha und bereite alles sorgfältig zu."),
    "Bizeps-Bucht": ("in der Bizeps-Bucht", "Ich bin sportlich und motiviere andere richtig gern."),
    "Golden Pearl": ("im Golden Pearl", "Ich kenne die Minispiele gut und helfe allen gern weiter."),
    "Muschelpalast": ("im Muschelpalast", "Ich bin zuverlässig und hab gute Ideen für die Insel."),
    "Kiosk Kunterbunt": ("im Kiosk Kunterbunt", "Ich liebe Eis und Süßes und bin zu allen freundlich."),
    "Boba Beach": ("bei Boba Beach", "Ich liebe Bubble Tea und bin schnell und freundlich."),
    "Porto Pizza": ("bei Porto Pizza", "Ich backe gern Pizza und behalte auch bei Trubel den Überblick."),
}


def bewerbungen(ort, text):
    """Ausschreibung („Leitung und 2 fürs Team gesucht“) -> [(Rolle, fertiger Bewerbungstext)]."""
    import re as _re
    wo, kann = BEWERBUNG.get(ort, (f"bei {ort}", "Ich bin zuverlässig und arbeite gern mit anderen zusammen."))
    aus = []
    for t in _re.sub(r" gesucht$", "", text).split(" und "):
        t = _re.sub(r"^\d+×?\s*", "", t).strip()
        rolle = "Team" if t in ("Personal", "fürs Team") else t
        satz = f"Hey! 👋 Ich möchte mich {wo} {'fürs Team' if rolle == 'Team' else 'als ' + rolle} bewerben. {kann}"
        if len(satz) > 150:
            print(f"ACHTUNG – Bewerbungstext zu lang für einen TikTok-Kommentar ({len(satz)}): {ort}")
        if rolle not in [a[0] for a in aus]:
            aus.append((rolle, satz))
    return aus


def berufe(sauber, insel, out):
    """berufe.html: alle Einwohner mit Job, nach Arbeitsort; Ort und Name verlinkt auf die Karte."""
    import html as H
    from urllib.parse import quote
    erf = open(os.path.join(HIER, "erfolge.html"), encoding="utf-8").read()
    head = erf[:erf.index("<style>") + len("<style>")].replace("<title>Erfolge – Muschel-Tal</title>", "<title>Berufe – Muschel-Tal</title>").replace(
        "Alle Erfolge und Abzeichen der Bewohner von Muschel-Tal.", "Alle Berufe in Muschel-Tal: wer wo arbeitet.")
    css = erf[erf.index("<style>") + len("<style>"):erf.index("</style>")]
    keep = "\n".join(l for l in css.split("\n") if l.startswith((":root", " --f", "*{", "body{", ".top", "main{", ".cta{")))
    nr = {r[0].lower().lstrip("@"): i + 1 for i, r in enumerate(sauber)}
    orte, emo = {}, {g["name"]: g.get("emoji", "📍") for g in insel.get("gebaeude", [])}
    emo.setdefault("Muschelpalast", "🏰")
    emo.setdefault("Kiosk Kunterbunt", "🍦")
    emo.setdefault("Boba Beach", "🧋")
    emo.setdefault("Meerkauf", "🛒")
    emo.setdefault("Bizeps-Bucht", "💪")
    emo.setdefault("Porto Pizza", "🍕")
    emo.setdefault("Coco Bay", "🍹")
    emo.setdefault("Kokos-Bad", "🏊")
    emo.setdefault("Coast & Cotton", "👗")
    emo.setdefault("KOK(O)S", "🪩")
    emo.setdefault("CocoCare", "🧴")
    emo.setdefault("Café Miau", "🐱")
    emo.setdefault("Game Lagoon", "🎮")
    emo.setdefault("Strand", "🛟")
    for o, e in (("Föhn & Flut", "✂️"), ("Matcha Café", "🍵"), ("Palm Court", "🎾"), ("Golden Pearl", "💎"), ("Hotel Sandkorn", "🏨")):
        emo.setdefault(o, e)
    import datetime as _dt
    try:
        from zoneinfo import ZoneInfo
        jetzt = _dt.datetime.now(ZoneInfo("Europe/Berlin")).strftime("%Y-%m-%dT%H:%M")
    except Exception:
        jetzt = _dt.datetime.now().strftime("%Y-%m-%dT%H:%M")
    bis_ok = lambda b: not b or jetzt < (b if len(b) > 10 else b + "T24:00")
    for n, job in (insel.get("jobs") or {}).items():
        beruf, ort, bis = (list(job) + [None])[:3]
        if n.lower() in nr and bis_ok(bis):
            orte.setdefault("Muschelpalast" if beruf in ("Bürgermeisterin", "Bürgermeister", "Bürgermeister/in", "Palast-Leitung") else ort, []).append((beruf, n, bis))  # Ämter immer ganz oben (Palast)
    SUCHT = {o: t for o, (t, _) in offene_stellen(insel).items()}
    for o in SUCHT:
        orte.setdefault(o, [])  # offene Stellen auch zeigen, wenn dort noch niemand arbeitet
    rang = {"Bürgermeisterin": 0, "Bürgermeister": 0, "Bürgermeister/in": 0, "Leitung": 1, "Palast-Leitung": 1}
    KOKOS_ORTE = {"Coco Bay", "Kokos-Bad", "Coast & Cotton", "KOK(O)S", "CocoCare", "Café Miau", "Game Lagoon", "Föhn & Flut", "Matcha Café", "Palm Court", "Golden Pearl", "Bizeps-Bucht"}
    INSELN = [("Haupt-Insel", "🏝️"), ("Kokos-Küste", "🥥"), ("Sunken Pearl", "🫧"), ("Weltenbaum-Insel", "🌳")]
    insel_von = lambda o: "Kokos-Küste" if o in KOKOS_ORTE else "Sunken Pearl" if o == "Sunken Pearl" else "Haupt-Insel"
    # 20.12.: „Personal gesucht“-Zeile (Tippen zeigt den Hinweis zum Melden auf TikTok)
    def sucht_zeile(ort):
        t = SUCHT.get(ort)
        if not t:
            return ""
        return (f'<div class="sps" role="button" tabindex="0" data-ps="1"><b{' style="white-space:normal"' if len(t) > 23 else ''}>🔎 {t}</b><span>Tippen</span></div>'
                f'<div class="psh" hidden data-o="{H.escape(ort)}" data-b="{H.escape(json.dumps(bewerbungen(ort, t), ensure_ascii=False))}"></div>')
    # 28.12. (Alex): beide Ämter immer ganz oben mit Restzeit, Vorteilen und „So wirst du das auch“
    # Auf den ersten Blick nur, wer was ist; alles andere kurz und eingeklappt (Alex)
    aemter = ""
    if "Muschelpalast" in orte:
        zeilen, ende = "", None
        for beruf, n, bis in sorted(orte.pop("Muschelpalast"), key=lambda x: (rang.get(x[0], 5), nr[x[1].lower()])):
            em = "👑" if beruf == "Palast-Leitung" else "🎖️" if rang.get(beruf) == 0 else ""
            if not em:
                continue
            if bis and len(bis) > 10:
                ende = _dt.datetime.strptime(bis, "%Y-%m-%dT%H:%M")
            zeilen += f'<a class="p chef"{f' data-bis="{bis}"' if bis else ""} data-s="{H.escape((n + " " + beruf + " amt muschelpalast").lower())}" href="./?n={quote("@" + n)}"><b>{em} @{H.escape(n)}</b><span>{H.escape(beruf)}</span></a>'
        if zeilen:
            zeit = f'<li class="amtz">⏳ Bis {["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"][ende.weekday()]}, {ende.day}.{ende.month}., {ende.hour} Uhr <em data-rest="{ende.replace(tzinfo=ZoneInfo("Europe/Berlin")).isoformat()}"></em></li>' if ende else ""
            aemter = (f'<section class="aemter" data-ort="muschelpalast"><div class="pl">{zeilen}</div><details class="amt"><summary>Amtszeit &amp; Vorteile</summary><ul>{zeit}'
                      '<li>🐚 +4 Taler pro Login-Tag</li><li>🎖️ Entscheidet etwas für die Insel</li><li>👑 Bestimmt das Palast-Fest</li>'
                      '<li>🎬 Auslosung im Video: Logg dich jede Woche ein!</li></ul></details></section>')
    import berufe_art
    if aemter:  # 🎨 28.12. (Alex): jeder Ort mit eigenem Bild und eigenen Farben (berufe_art.py)
        aemter = aemter.replace('data-ort="muschelpalast">', 'data-ort="muschelpalast">' + berufe_art.bild("Muschelpalast")[3], 1)
    # 🏷️ 28.12. (Alex): Orte mit Mitarbeiter-Rabatt (Quelle: RABWAS in vorlage.html) zeigen ihn dezent im Banner
    rabatt = set(re.findall(r"'([^']+)':'", re.search(r"RABWAS=\{(.*?)\}", open(os.path.join(HIER, "vorlage.html"), encoding="utf-8").read())[1]))
    gruppen = {}
    for ort in sorted(orte, key=lambda o: (o != "Muschelpalast", o)):
        bgf, bgr, bem, bsvg = berufe_art.bild(ort)
        leute = sorted(orte[ort], key=lambda x: (rang.get(x[0], 5), nr[x[1].lower()]))
        li = "".join(f'<a class="p{" chef" if x[0] in rang else ""}" data-s="{H.escape((x[1] + " " + x[0]).lower())}" href="./?n={quote("@" + x[1])}"{f' data-bis="{x[2]}"' if x[2] else ""}><b>{"👑 " if x[0] == "Palast-Leitung" else "⭐ " if rang.get(x[0]) == 1 else "🎖️ " if rang.get(x[0]) == 0 else ("🎤" if "usik" in x[0] else "🏆" if "Trainer" in x[0] else "🎾" if "Ball" in x[0] else "🚪" if "steher" in x[0] else bem) + " "}@{H.escape(x[1])}</b><span>{H.escape(x[0])}{H.escape(" · bis Mo " + ".".join(str(int(t)) for t in reversed(x[2][:10].split("-")[1:])) + "." + (", " + str(int(x[2][11:13])) + " Uhr" if len(x[2]) > 10 else "")) if x[2] else ""}</span>{'<small class="zus">📜 Zu jedem Wochenanfang eine Amtshandlung</small>' if rang.get(x[0]) == 0 else ""}</a>' for x in leute)
        li += sucht_zeile(ort)
        gruppen.setdefault(insel_von(ort), []).append(f'<section class="oz" style="--of:{bgf};--or:{bgr}" data-ort="{H.escape(ort.lower())}">{bsvg}<a class="ort" href="./?ort={quote(ort)}">{emo.get(ort, "📍")} {H.escape(ort)} <small>auf der Karte ansehen →</small>{'<small class="rb">🏷️ 10&nbsp;% Rabatt für Mitarbeitende</small>' if ort in rabatt else ""}</a><div class="pl">{li}</div></section>')
    teile = []
    for iname, iemo in INSELN:
        if iname in gruppen:
            n = sum(x.count('class="p') for x in gruppen[iname])
            teile.append(f'<details class="ins"><summary>{iemo} {iname} <small>{len(gruppen[iname])} Orte · {n} Jobs</small></summary>' + "\n".join(gruppen[iname]) + '</details>')
    seite = head + "\n" + keep + """
details.ins{margin-bottom:14px}
details.ins>summary{list-style:none;cursor:pointer;background:var(--hib);color:#fff;border:3px solid var(--ink);border-radius:20px;padding:14px 16px;font-size:22px;font-weight:900;box-shadow:4px 4px 0 var(--ink);display:flex;align-items:baseline;gap:8px;white-space:nowrap}
details.ins>summary::-webkit-details-marker{display:none}
details.ins>summary:after{content:"▾";margin-left:auto}
details.ins[open]>summary:after{content:"▴"}
details.ins>summary small{font-size:14px;opacity:.9}
@media(max-width:420px){details.ins>summary{font-size:clamp(17px,5.1vw,22px);gap:6px;padding:14px 12px}details.ins>summary small{font-size:clamp(11px,3.2vw,14px)}}
details.ins[open]>summary{margin-bottom:14px}
details.ins[hidden]{display:none}
.hint{background:#fff;border:3px dashed var(--ink);border-radius:18px;padding:14px;margin:4px 0 18px;font-weight:800;text-align:center}
.hint a{color:var(--hib)}
section{background:#fff;border:3px solid var(--ink);border-radius:20px;padding:14px;margin-bottom:14px;box-shadow:4px 4px 0 var(--ink)}
.ort{display:flex;align-items:baseline;gap:8px;flex-wrap:wrap;font-size:22px;font-weight:900;color:var(--ink);text-decoration:none;margin-bottom:10px}
.ort small{font-size:14px;color:#0a8fd0}
.pl{display:grid;gap:8px}
.p{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:4px 10px;background:var(--sand);border:2px solid #f0e2c8;border-radius:12px;padding:8px 12px;color:var(--ink);text-decoration:none}
.p b{flex:1 1 auto;min-width:0;overflow-wrap:anywhere}
.p>span{flex:none;font-size:14px;font-weight:900;color:#fff;background:var(--ink);border-radius:999px;padding:2px 10px}
.p.chef>span{background:var(--hib)}
.p .zus{flex-basis:100%;font-size:13px;font-weight:800;color:#7a5a45}
.such{position:relative;margin:0 0 16px}.such input{width:100%;font:800 17px var(--f);padding:13px 44px 13px 44px;border:3px solid var(--ink);border-radius:16px;background:#fff;box-shadow:3px 3px 0 var(--ink);outline:none;color:var(--ink)}
.such:before{content:"🔎";position:absolute;left:14px;top:50%;transform:translateY(-50%);font-size:18px}
.such button{position:absolute;right:10px;top:50%;transform:translateY(-50%);border:0;background:#f0e2c8;border-radius:50%;width:28px;height:28px;font:900 15px var(--f);cursor:pointer;color:var(--ink)}
.p[hidden],section[hidden]{display:none}
section.oz{background:var(--of);overflow:hidden}.oz .ort .rb{flex-basis:auto;margin:3px auto 2px;background:rgba(255,255,255,.2);border-radius:999px;padding:1px 10px;font-size:12px;opacity:1}.obild{display:block;height:auto;aspect-ratio:360/110;border-bottom:3px solid var(--ink);margin:-14px -14px 0;width:calc(100% + 28px)}.aemter{overflow:hidden}.aemter .obild{margin:-12px -12px 12px;width:calc(100% + 24px)}
.oz .ort{position:relative;justify-content:center;width:fit-content;max-width:100%;margin:-13px auto 12px;background:var(--or);color:#fff;border:3px solid var(--ink);border-radius:14px;padding:5px 16px 6px;font-size:20px;line-height:1.2;text-align:center;gap:0 8px;box-shadow:2px 2px 0 var(--ink)}.oz .ort small{flex-basis:100%;color:#fff;font-size:12.5px;font-weight:800;opacity:.92}
.oz .p{background:#fff;border-color:var(--or)}.oz .p>span{background:var(--or)}
details.ins:not([open]) .obild{display:none}
.aemter{background:linear-gradient(#fff7da,#fff);border-color:#d79a10;padding:12px}.aemter .p.chef{border-color:#e8b93a;background:#fff3c4}.amt{margin-top:8px}.amt summary{list-style:none;cursor:pointer;text-align:center;font-size:14px;font-weight:900;color:#0a6fa8;padding:8px 4px 2px}.amt summary::-webkit-details-marker{display:none}.amt summary:after{content:" ▾"}.amt[open] summary:after{content:" ▴"}.amt ul{list-style:none;margin:6px 4px 2px;padding:0;display:grid;gap:7px;font-size:15px;font-weight:700;line-height:1.35}.amtz em{font-style:normal;white-space:nowrap;background:#ffd23f;border:2px solid var(--ink);border-radius:999px;padding:0 9px;font-size:13px}.amtz em:empty{display:none}
.sps{display:flex;justify-content:space-between;align-items:center;gap:8px;background:#fff3c4;border:2px dashed #e8a21a;border-radius:12px;padding:8px 12px;color:var(--ink);cursor:pointer;font-weight:900}
.sps span{font-size:13px;font-weight:900;color:#fff;background:#e8a21a;border-radius:999px;padding:2px 10px}
.psh{margin:0;background:#fffaf0;border:2px solid #e8a21a;border-radius:12px;padding:10px 12px;font-weight:700;font-size:14px;line-height:1.4}
.psh a{color:var(--hib)}.psh p{margin:0 0 10px}.psh .bk{color:#1c7a45;font-weight:900;font-size:15px}.psh .bt{background:#fff;border:2px dashed #e0cfae;border-radius:10px;padding:9px 11px;font-weight:700;user-select:all;-webkit-user-select:all}.psh .br{display:flex;flex-wrap:wrap;gap:7px;margin:0 0 10px}.psh .br button{font:800 14px var(--f);color:var(--ink);background:#fff;border:2px solid var(--ink);border-radius:999px;padding:7px 14px;cursor:pointer}.psh .br button.an{background:#ffd23f}
.psh .bew{display:block;text-align:center;background:var(--hib);color:#fff;text-decoration:none;font-size:17px;font-weight:900;border:3px solid var(--ink);border-radius:14px;padding:11px;box-shadow:3px 3px 0 var(--ink)}.psh .bew+.bew{margin-top:10px}.psh .bew.ig{background:linear-gradient(90deg,#f0803c,#d62f7a,#8a3ab9)}.psh .berf{text-align:center;background:#fff3c4;border:3px solid #e8a21a;border-radius:14px;padding:10px 12px;margin:0 0 8px;font-size:16px}.psh .berf span{display:block;font-weight:800;font-size:15px;margin-top:2px}.psh .bew:active{transform:translate(2px,2px);box-shadow:1px 1px 0 var(--ink)}.psh .bok{text-align:center;background:#dff5e6;color:#1c7a45;font-size:17px;font-weight:900;border:3px solid #1c7a45;border-radius:14px;padding:11px;margin:0 0 8px}.psh .bno{display:block;margin:0 auto;background:none;border:0;font:800 14px var(--f);color:#7a5a45;text-decoration:underline;padding:8px;cursor:pointer}.sps.bw{background:#dff5e6;border-color:#1c7a45}.sps.bw span{background:#1c7a45}
.sps[hidden],.psh[hidden]{display:none}
.sps b{white-space:nowrap;min-width:0;font-size:clamp(11.6px,calc(5.9vw - 7.2px),17px)!important}.sps span{flex:none;font-size:clamp(11px,3.3vw,13px)!important}.sps{flex-wrap:nowrap!important;gap:8px!important}
.jobda{border-style:solid;animation:jobda 1.1s ease-in-out 4}@keyframes jobda{50%{box-shadow:0 0 0 7px rgba(255,190,40,.55);background:#ffe27a}}@media (prefers-reduced-motion:reduce){.jobda{animation:none}}
.filt{margin:-4px 0 14px}.filt button{font:900 15px var(--f);color:var(--ink);background:#fff;border:3px solid var(--ink);border-radius:999px;padding:9px 16px;box-shadow:3px 3px 0 var(--ink);cursor:pointer}.filt button small{font-weight:800;opacity:.7}.filt button.on{background:#ffd23f}.filt button.on:before{content:"✓ "}
.such input::-webkit-search-cancel-button{-webkit-appearance:none;display:none}
.leer{text-align:center;font-weight:800;color:#7a5a45;margin:10px 0 18px}
</style>
</head>
<body>
<header class="top"><a href="./">← Zur Karte</a><small>MUSCHEL-TAL</small><h1>💼 Berufe</h1><p>Wer in Muschel-Tal wo arbeitet – tipp auf einen Ort oder Namen, um auf der Karte hinzukommen.</p>
<svg viewBox="0 0 400 24" preserveAspectRatio="none"><path d="M0 14 Q25 2 50 14 T100 14 T150 14 T200 14 T250 14 T300 14 T350 14 T400 14 V24 H0Z" fill="#fff4e0"/></svg></header>
<main>
 <div class="such"><input id="bs" type="search" placeholder="Beruf, Ort oder Name" autocomplete="off" autocapitalize="off" spellcheck="false" enterkeyhint="search"><button type="button" id="bx" hidden aria-label="Suche leeren">✕</button></div>
 <div class="filt"><button type="button" id="bj" aria-pressed="false">🔎 Nur Orte mit Jobsuche <small>(__NSUCHT__)</small></button></div>
 <p class="leer" id="bl" hidden>Nichts gefunden 🐚</p>
""" + aemter + berufe_art.vorrat() + """
 <p class="hint">💼 Du willst auch einen Job in Muschel-Tal? Tipp bei einem Ort auf <b>🔎 gesucht</b>, dein Bewerbungstext ist dann schon fertig!</p>
""" + "\n".join(teile) + """
 <a class="cta" href="https://www.tiktok.com/@muscheltal" target="_blank" rel="noopener">💬 Jetzt kommentieren</a>
</main>
<script>/* 28.12.: Restzeit der Ämter */(()=>{const f=()=>document.querySelectorAll('[data-rest]').forEach(e=>{const m=Math.floor((Date.parse(e.dataset.rest)-Date.now())/6e4);if(m<=0){e.textContent='';return;}const t=Math.floor(m/1440),h=Math.floor(m%1440/60);e.textContent='noch '+(t?t+(t===1?' Tag':' Tage')+(h?' '+h+' Std.':''):h?h+' Std. '+m%60+' Min.':m+' Min.');});f();setInterval(f,6e4);})();</script>
<script>/* Jobs mit Ablaufdatum: nach dem letzten Tag automatisch ausblenden */
(()=>{let h;try{const p=Object.fromEntries(new Intl.DateTimeFormat('en-CA',{timeZone:'Europe/Berlin',year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',hourCycle:'h23'}).formatToParts(new Date()).map(x=>[x.type,x.value]));h=p.year+'-'+p.month+'-'+p.day+'T'+p.hour+':'+p.minute;}catch(e){h=new Date().toISOString().slice(0,16);}
document.querySelectorAll('[data-bis]').forEach(a=>{const b=a.dataset.bis;if(h>=(b.length>10?b:b+'T24:00'))a.remove();});document.querySelectorAll('section').forEach(s=>{if(!s.querySelector('.p,.sps'))s.remove();});})();</script>
<script>/* 26.12. (Alex): Bewerben – beim Aufklappen wird der fertige Text kopiert, „Jetzt bewerben“ öffnet @muscheltal auf TikTok bzw. Instagram, je nach Herkunft, sonst beide Knöpfe (TikTok erlaubt keinen Link direkt in eine neue Nachricht). „Beworben“ steht nur im eigenen Browser, 30 Tage lang */
const BEW=(()=>{const K='mt-bew',esc=t=>t.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));let wer='';try{wer=String((JSON.parse(localStorage.getItem('mt-claim')||'null')||{}).n||'').toLowerCase();}catch(e){}
 const lies=()=>{try{return JSON.parse(localStorage.getItem(K)||'{}')||{};}catch(e){return{};}},key=(o,r)=>wer+'|'+o+'|'+r,hat=(o,r)=>Date.now()-(lies()[key(o,r)]||0)<2592e6,merk=(o,r)=>{try{const L=lies();for(const k in L)if(Date.now()-L[k]>2592e6)delete L[k];L[key(o,r)]=Date.now();localStorage.setItem(K,JSON.stringify(L));}catch(e){}};
 const alt=t=>{try{const a=document.createElement('textarea');a.value=t;a.readOnly=true;a.style.cssText='position:fixed;top:0;left:0;opacity:0;font-size:16px';document.body.appendChild(a);a.select();a.setSelectionRange(0,t.length);const ok=document.execCommand('copy');a.remove();return ok;}catch(e){return false;}},kopier=async t=>{try{await navigator.clipboard.writeText(t);return true;}catch(e){return alt(t);}};
 const B=h=>JSON.parse(h.dataset.b),wahl=h=>B(h)[+h.dataset.i||0];
 function zeig(h,ok,neu){const L=B(h),i=+h.dataset.i||0,[r,t]=L[i],o=h.dataset.o,fertig=hat(o,r)&&!neu;h.innerHTML=(L.length>1?'<p>Welcher Job soll es sein?</p><div class="br">'+L.map((x,k)=>'<button type="button" data-i="'+k+'"'+(k===i?' class="an"':'')+' aria-pressed="'+(k===i)+'">'+esc(x[0])+(hat(o,x[0])?' ✅':'')+'</button>').join('')+'</div>':'')+(fertig?'<div class="bok">✅ Beworben</div>'+erfZ()+'<p style="text-align:center;margin:0">Daumen sind gedrückt! 🍀 Das siehst nur du.</p><button class="bno" type="button">Nochmal bewerben</button>':'<p class="bk">'+(ok?'📋 Dein Bewerbungstext ist schon kopiert!':'📋 Das ist dein Bewerbungstext:')+'</p><p class="bt">'+esc(t)+'</p><p>Tipp unten auf den Knopf, geh bei @muscheltal auf <b>„Nachricht“</b> und füg den Text ein. Fertig! 🎉<br><small>Nachricht geht bei dir nicht? Dann schreib ihn als Kommentar unter das neueste Video.</small></p>'+(QW?knopf(QW,'💌 Jetzt bewerben'):knopf('tt','💌 Auf TikTok bewerben')+knopf('ig','💌 Auf Instagram bewerben')));}
 const knopf=(q,t)=>'<a class="bew '+q+'" data-q="1" href="'+(q==='ig'?QIG:QTT)+'" target="_blank" rel="noopener">'+t+'</a>';
 /* 🏅 27.12. (Alex): erste Bewerbung = Erfolg „Traumjob gesucht“ (5 Taler), gebucht beim Tippen auf den TikTok-/Instagram-Knopf. Das große Erfolgs-Fenster kommt danach auf der Karte (Warteschlange mt-erfq); Gäste nehmen ihn beim Verknüpfen mit (mt-gast) */
 let erfN='';const J=(k,v)=>{try{return JSON.parse(localStorage.getItem(k)||'null')||v;}catch(e){return v;}},W=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v));}catch(e){}};
 const erfGib=()=>{const E='BEWERBER',c=J('mt-claim',null);if(!c||!c.n){const g=J('mt-gast',{});g.e=g.e||{};if(!g.e[E]){g.e[E]=Date.now();W('mt-gast',g);erfN='g';}return;}
  const n=String(c.n).toLowerCase(),L=J('mt-erf',{});if((L[n]||{})[E])return;const ts=Date.now(),q=()=>{const x=J('mt-erfq',null);return x&&x.n===c.n?x.L||[]:[];},ab=()=>{const M=J('mt-erf',{});if(M[n])delete M[n][E];W('mt-erf',M);W('mt-erfq',{n:c.n,L:q().filter(k=>k!==E)});erfN='';};
  (L[n]=L[n]||{})[E]=ts;W('mt-erf',L);W('mt-erfq',{n:c.n,L:[...q().filter(k=>k!==E),E]});erfN='m';const P=(u,d)=>fetch(u,{method:'POST',keepalive:true,headers:{'content-type':'application/json'},body:JSON.stringify(d)});
  P('/api/erfolge',{name:n,key:E,ts}).catch(()=>{});P('/api/muscheln',{act:'erf',name:c.n,token:c.t,key:E}).then(async r=>{if(!r.ok)return ab();const d=await r.json();if(!d||d.ok!==true){erfN='';W('mt-erfq',{n:c.n,L:q().filter(k=>k!==E)});}}).catch(ab);};
 const erfZ=()=>{const x=erfN;erfN='';return x?'<div class="berf">🏅 <b>Neuer Erfolg: „Traumjob gesucht“</b><span>'+(x==='m'?'+5 Muschel-Taler für dich!':'Verknüpfe deinen Namen, dann gehören er und 5 Muschel-Taler dir.')+'</span></div>':'';};
 const reihe=()=>document.querySelectorAll('.psh[data-b]').forEach(h=>{const e=h.previousElementSibling,n=B(h).filter(x=>hat(h.dataset.o,x[0])).length;e.classList.toggle('bw',n>0);e.lastElementChild.textContent=n?'✅ Beworben':'Tippen';});
 const auf=(h,neu)=>{const [r,t]=wahl(h);if(hat(h.dataset.o,r)&&!neu){zeig(h);return;}zeig(h,false,neu);kopier(t).then(ok=>{if(ok)zeig(h,true,neu);});};
 let offen=null;const zurueck=()=>{if(!offen)return;const h=offen;offen=null;zeig(h);reihe();};
 document.addEventListener('click',e=>{const h=e.target.closest('.psh[data-b]');if(!h)return;const b=e.target.closest('.br button');if(b){h.dataset.i=b.dataset.i;auf(h);return;}if(e.target.closest('.bno')){auf(h,true);return;}if(e.target.closest('.bew')){const [r,t]=wahl(h);kopier(t);merk(h.dataset.o,r);erfGib();offen=h;setTimeout(zurueck,1500);}});
 addEventListener('pageshow',reihe);document.addEventListener('visibilitychange',()=>{if(!document.hidden)zurueck();});reihe();return{auf};})();</script>
<script>/* Suche: Berufe, Orte und Mitarbeiter (ohne @, Groß-/Kleinschreibung egal) */
(()=>{const i=document.getElementById('bs'),x=document.getElementById('bx'),l=document.getElementById('bl');
 const f=()=>{const q=i.value.trim().toLowerCase().replace(/^@/,''),bj=document.getElementById('bj'),nur=!!(bj&&bj.classList.contains('on'));x.hidden=!q;let n=0;
  document.querySelectorAll('section').forEach(s=>{const ortTreffer=!q||s.dataset.ort.includes(q);let k=0;s.querySelectorAll('.p').forEach(p=>{const ok=ortTreffer||p.dataset.s.includes(q);p.hidden=!ok;if(ok)k++;});s.querySelectorAll('.sps').forEach(e=>{const h=!!q&&!ortTreffer;e.hidden=h;if(!h)k++;if(h&&e.nextElementSibling)e.nextElementSibling.hidden=true;});if(nur&&!s.querySelector('.sps')){s.hidden=true;return;}s.hidden=!k;n+=k;});document.querySelectorAll('details.ins').forEach(g=>{const k=[...g.querySelectorAll('section')].some(x=>!x.hidden);g.hidden=!k;if(q||nur)g.open=k;});l.hidden=n>0;};
 document.addEventListener('click',e=>{const t=e.target.closest('.sps');if(t){const h=t.nextElementSibling;if(h){h.hidden=!h.hidden;if(!h.hidden)BEW.auf(h);}}});document.addEventListener('keydown',e=>{if((e.key==='Enter'||e.key===' ')&&e.target.classList&&e.target.classList.contains('sps')){e.preventDefault();e.target.click();}});i.addEventListener('input',f);{const bj=document.getElementById('bj');if(bj)bj.onclick=()=>{const on=bj.classList.toggle('on');bj.setAttribute('aria-pressed',on?'true':'false');f();};}x.onclick=()=>{i.value='';f();i.focus();};
 /* 29.12. (Alex): Links landen direkt an der passenden Stelle: ?frei=1 = nur Orte mit Jobsuche, ?bereich=amt = Ämter aufgeklappt. mt-qseite: Tagesaufgabe „Beruf entdecken“ */
 {const P=new URLSearchParams(location.search),hin=(e,b)=>{if(!e)return;const z=()=>scrollTo(0,Math.max(0,e.getBoundingClientRect().top+scrollY-84));z();addEventListener('load',z);};if(P.get('frei')){const bj=document.getElementById('bj');if(bj){bj.click();hin(bj);}}if(P.get('bereich')==='amt'){const a=document.querySelector('.aemter');if(a){const d=a.querySelector('details');if(d)d.open=true;hin(a);}}try{localStorage.setItem('mt-qseite',JSON.stringify({t:new Date().toLocaleDateString('sv-SE',{timeZone:'Europe/Berlin'}),jobs:1}));}catch(e){}}
 {const j=(new URLSearchParams(location.search).get('job')||'').toLowerCase(),s=j&&[...document.querySelectorAll('section')].find(s=>s.dataset.ort===j);if(s){const g=s.closest('details.ins');if(g)g.open=true;const e=s.querySelector('.sps');/* nicht von selbst aufklappen: erst das Antippen darf den Text kopieren (Browser-Regel) */(e||s).classList.add('jobda');const z=()=>(e||s).scrollIntoView({block:'center'});z();addEventListener('load',z);}}})();</script>
</body>
</html>
"""
    # 28.12. (Alex): Berufsbezeichnung nach dem selbst gewählten Geschlecht (nur wenn eine Bezeichnung dabei ist, die sich ändert)
    seite = seite.replace("</body>", "<script>" + open(os.path.join(HIER, "anrede.js"), encoding="utf-8").read() + """
fetch('/api/muscheln?fg=1').then(r=>r.ok?r.json():{}).then(o=>{const G={};for(const k in o)G[k.toLowerCase().replace(/^@/,'')]=o[k];document.querySelectorAll('a.p').forEach(a=>{let n='';try{n=new URL(a.href).searchParams.get('n').toLowerCase().replace(/^@/,'');}catch(e){}const s=G[n]&&a.querySelector(':scope>span');if(!s)return;const v=ANR(s.textContent,G[n]);if(v!==s.textContent){s.textContent=v;a.dataset.s+=' '+v.toLowerCase();}});}).catch(()=>{});</script>
</body>""")
    seite = seite.replace("__NSUCHT__", str(sum(1 for o in orte if o in SUCHT)))
    open(os.path.join(out, "berufe.html"), "w", encoding="utf-8").write(seite)


def demo_rows(n):
    rnd = random.Random(7)
    heute = dt.date.today()
    rows = []
    for i in range(n):
        tag = heute - dt.timedelta(days=3 - min(3, int(4 * (i / n) ** 1.6)))
        rows.append({"name": f"@demo_{i + 1:04d}", "datum": f"{tag.day}.{tag.month}.",
                     "markierung": "Video" if rnd.random() < 0.02 else ""})
    return rows



def geheim_kacheln(sauber):
    """23.12.: geheime Erfolge + Abzeichen für „Alle Erfolge“ – die Seite zeigt sie nur, wenn man sie selbst schon hat."""
    from erfolg_art import A as ERFART
    v = open(os.path.join(HIER, "vorlage.html"), encoding="utf-8").read()
    d = v[v.index("const ERFD={"):]
    d = d[:d.index("\n")]
    bild = lambda svg: "data:image/svg+xml;charset=utf-8," + urllib.parse.quote(svg)
    konst = {"GRUENDER": "COIN_SVG", "TESTER": "TESTER_SVG", "ERSTFOL": "FOLG1_SVG", "ERSTER": "ERSTER_SVG"}
    def kachel(k):
        m = re.search(r"\b" + k + r":\['((?:[^'\\]|\\.)*)','((?:[^'\\]|\\.)*)'", d)
        svg = ERFART.get(k) or re.search(r"\b" + konst[k] + r"='([^']*)'", v)[1]
        if "xmlns=" not in svg[:300]:
            svg = svg.replace("<svg", '<svg xmlns="http://www.w3.org/2000/svg"', 1)
        return [k, m[1], m[2], bild(svg)]
    tester = json.loads("[" + re.search(r"TESTER_NAMEN=new Set\(\[(.*?)\]\)", v)[1] + "]")
    return {"g": [kachel(k) for k in ("GEISTER", "LEBKUCHEN", "TUER", "AHNEN", "FRUEH", "SCHOEPFER")],
            "a": [kachel(k) for k in ("ERSTER", "ERSTFOL", "GRUENDER", "TESTER", "OG")],
            "gr": "".join("1" if r[4] else "0" for r in sauber), "te": tester,
            "ef": re.search(r"ERSTFOL_NAME='@?([^']*)'", v)[1].lower()}


def einladungen_eintragen(rows):
    """23.12.: angerechnete Einladungen (Server) automatisch als Nachbarn in insel.json eintragen – höchstens 4 je Reihe.
    Nicht möglich, wenn der Einladende in einem Gebäude oder der goldenen Hütte wohnt: dann normale Hütte für den Freund."""
    import urllib.request
    try:
        with urllib.request.urlopen(urllib.request.Request("https://muscheltal.de/api/muscheln?einladungen=1", headers={"User-Agent": "bau"}), timeout=20) as r:
            paare = json.load(r)["einladungen"]
    except Exception as e:
        return print("ACHTUNG – Einladungen konnten nicht geladen werden (Nachbarn bitte prüfen):", e)
    insel = json.load(open(INSEL, encoding="utf-8"))
    neu = nachbarn_ergaenzen(paare, [r["name"].lower().lstrip("@") for r in rows], insel)
    if neu:
        json.dump(insel, open(INSEL, "w", encoding="utf-8"), ensure_ascii=False, indent=2)


def nachbarn_ergaenzen(paare, namen, insel):
    da, wo, gold = set(namen), _gebaeude_bewohner(insel), {g["nr"] for v in insel["inseln"] for g in [v.get("gold")] if g}
    L, neu = insel.setdefault("nachbarn", []), 0
    kl = lambda g: [str(n).lower().lstrip("@") for n in g]
    for von, wer, _ts in sorted(paare, key=lambda p: p[2] or 0):
        if von not in da or wer not in da or any(von in kl(g) and wer in kl(g) for g in L):
            continue
        if von in wo or wer in wo or namen.index(von) + 1 in gold:
            print(f"Einladung: @{wer} (von @{von}) – keine Nachbar-Hütte möglich (Gebäude/goldene Hütte), wohnt normal")
            continue
        if any(wer in kl(g) for g in L):
            print(f"Einladung: @{wer} (von @{von}) – hat schon andere Nachbarn, bleibt dort")
            continue
        g = next((g for g in L if von in kl(g)), None)
        if g is None:
            L.append([von, wer])
        elif len(g) < 4:
            g.append(wer)
        else:
            print(f"Einladung: @{wer} (von @{von}) – Reihe voll (4 Hütten), wohnt normal")
            continue
        neu += 1
        print(f"Einladung: @{wer} zieht neben @{von}")
    return neu


def baue(rows, out):
    news_aufraeumen(rows)
    insel = json.load(open(INSEL, encoding="utf-8"))
    # Nachbarn-Gruppen: wer schon eingezogen ist, wohnt sofort zusammen; Fehlende kommen beim Einzug dazu (Gruppe ab 2 Anwesenden aktiv)
    _da = {(r["name"] if isinstance(r, dict) else r[0]).lower().lstrip("@") for r in rows}
    insel["nachbarn"] = [g2 for g2 in ([n for n in g if str(n).lower().lstrip("@") in _da] for g in (insel.get("nachbarn") or [])) if len(g2) >= 2]
    insel["nachbarn"] = [t for g in insel["nachbarn"] for t in (g[i:i + 4] for i in range(0, len(g), 4)) if len(t) >= 2]  # eine Reihe hat 4 Hütten
    # Jobs für die Server-Funktion der Taler-Konten (Job-Zuschlag beim Login-Bonus)
    lib = os.path.join(HIER, "netlify", "lib")
    os.makedirs(lib, exist_ok=True)
    with open(os.path.join(lib, "jobs.mjs"), "w", encoding="utf-8") as f:
        f.write("// automatisch aus daten/insel.json erzeugt (bau.py) – nicht von Hand ändern\nexport const JOBS = " + json.dumps({k.lower().lstrip("@"): v for k, v in insel.get("jobs", {}).items()}, ensure_ascii=False) + ";\n"
                + "export const PALASTFEST = " + json.dumps(insel.get("palastfest") or {}, ensure_ascii=False) + ";\n"
                + "export const IDEENGEBER = " + json.dumps(sorted({n.lower().lstrip("@") for v in (insel.get("ideen") or {}).values() for n in v}), ensure_ascii=False) + ";\n"  # 💡 Danke-Fenster + 10 Taler, je Person einmal
                + "export const WOCHENZIELE = " + json.dumps(insel.get("wochenziele") or [], ensure_ascii=False) + ";\n")  # 🎯 gemeinsame Wochenziele  # 🎉 Feier-Stunde am Palast (Start in Berliner Zeit)
    # aktuelle Bewohner für die Server-Funktionen (Rangliste zeigt nur, wer noch da ist)
    # Geheimcodes aus den Videos: nur für den Server (nicht in die öffentliche Seite)
    try:
        codes = json.load(open(os.path.join(HIER, "daten", "codes.json"), encoding="utf-8")).get("codes") or []
    except Exception:
        codes = []
    codes = [{"code": re.sub(r"[^A-Z0-9ÄÖÜ]", "", str(c.get("code", "")).upper()), "von": c.get("von", ""), "bis": c.get("bis") or c.get("von", ""), "muscheln": int(c.get("muscheln") or 10), "schild": str(c.get("schild") or ""), "keks": 1 if c.get("keks") else 0} for c in codes if c.get("code")]
    # Muschel-Shop: Katalog für Server (Tagesangebot, Kauf) und Seite (DATA.shop)
    shop = json.load(open(os.path.join(HIER, "daten", "shop.json"), encoding="utf-8"))
    # 🐾 eigene Haustiere (daten/haustiere.json): normaler Gegenstand der Art „Haustier“, Einzigartig, nur für den Käufer
    eigen, _namen, _nr = json.load(open(os.path.join(HIER, "daten", "haustiere.json"), encoding="utf-8"))["tiere"], {(r["name"] if isinstance(r, dict) else r[0]).lower().lstrip("@") for r in rows}, set()
    ht_an = bool(json.load(open(os.path.join(HIER, "daten", "haustiere.json"), encoding="utf-8")).get("angebot"))  # Angebot „eigenes Haustier“ für alle sichtbar?
    _geheim = {f"tier_eigen_{t['nr']}" for t in eigen if t["fuer"].lower() == "test.muschel"}  # 🧪 nie in den öffentlichen Daten, bekommt nur der Testspieler vom Server (Feld xi)
    for t in eigen:
        if t["nr"] in _nr or not re.fullmatch(r"[\w .'\-!?]{1,16}", t["name"]):
            raise SystemExit(f"haustiere.json: Nr. doppelt oder Name ungültig: {t}")
        _nr.add(t["nr"])
        if t["fuer"].lower().lstrip("@") not in _namen | {"test.muschel"}:
            print(f"ACHTUNG – eigenes Haustier: @{t['fuer']} ist kein Bewohner")
        shop["items"].append({"id": f"tier_eigen_{t['nr']}", "name": t["name"], "kat": "tier", "slot": "tier", "stufe": 10, "wert": f"eigen|{t['nr']}|{t['zeichnung']}", "icon": "🐾", "preis": 0})
    with open(os.path.join(lib, "shop.mjs"), "w", encoding="utf-8") as f:
        f.write("// automatisch aus daten/shop.json erzeugt (bau.py) – nicht von Hand ändern\nexport const SHOP = " + json.dumps({"stufen": [s["gewicht"] for s in shop["stufen"]], "kat": list(shop["kategorien"]), "items": {i["id"]: [i["kat"], i["slot"], i["stufe"], i["preis"], i.get("cent", 0), i["name"]] for i in shop["items"]}, "bundles": shop.get("sets", {}), "bis": shop.get("sonder_bis", "")}, ensure_ascii=False) + ";\nexport const HAUSTIER_AN = " + ("true" if ht_an else "false") + ";\nexport const HAUSTIERE = " + json.dumps([[f"tier_eigen_{t['nr']}", t["fuer"].lower().lstrip("@"), t["name"], f"eigen|{t['nr']}|{t['zeichnung']}"] for t in eigen], ensure_ascii=False) + ";\n")
    with open(os.path.join(lib, "codes.mjs"), "w", encoding="utf-8") as f:
        f.write("// automatisch aus daten/codes.json erzeugt (bau.py) – nicht von Hand ändern\nexport const CODES = " + json.dumps(codes, ensure_ascii=False) + ";\n")
    with open(os.path.join(lib, "bewohner.mjs"), "w", encoding="utf-8") as f:
        _bew = {(r["name"] if isinstance(r, dict) else r[0]).lower().lstrip("@") for r in rows}
        f.write("// automatisch aus daten/einwohner.csv erzeugt (bau.py) – nicht von Hand ändern\nexport const BEWOHNER = new Set(" + json.dumps(sorted({(r["name"] if isinstance(r, dict) else r[0]).lower().lstrip("@") for r in rows}), ensure_ascii=False) + ");\n"
                + "export const LISTE_AB = " + str(json.load(open(os.path.join(HIER, "daten", "listenstand.json")))["ms"]) + ";\nexport const AUSGESCHLOSSEN = " + json.dumps(sorted(ausgeschlossen())) + ";\n"  # 🔨 Zeitpunkt der letzten Followerliste
                + "export const VERMISST_NIE = " + json.dumps(sorted(x.lower() for x in insel.get("vermisst_nie", []))) + ";\n"  # 🔎 möchten nicht ans Vermissten-Brett
                + "export const INSTA = " + json.dumps(sorted(n for n in insta_daten()["follower"] if n not in insta_daten()["gleich"] and n in _bew), ensure_ascii=False) + ";\n"  # 📸 über Instagram eingezogen (Suche auf der Statistik-Seite)
                + "export const NACHBARN = new Set(" + json.dumps(sorted({str(n).lower().lstrip("@") for g in (insel.get("nachbarn") or []) for n in g}), ensure_ascii=False) + ");\n"
                + "export const NACHBAR_GRUPPEN = " + json.dumps([[str(n).lower().lstrip("@") for n in g] for g in (insel.get("nachbarn") or [])], ensure_ascii=False) + ";\n"  # 👯 Freundschafts-Serie  # Erfolg „Nachbar“ erst, wenn alle aus der Gruppe eingezogen sind
                + "export const NEUAB = " + json.dumps(einzugszeiten(rows, insel), ensure_ascii=False) + ";\n"  # 🆕 Einzugszeit der letzten 14 Tage (ms)
                + "export const SEIT = " + json.dumps({(r["name"] if isinstance(r, dict) else r[0]).lower().lstrip("@"): _iso((r.get("datum") if isinstance(r, dict) else r[1]) or "") for r in rows}, ensure_ascii=False) + ";\n")
    try:
        from zoneinfo import ZoneInfo
        jetzt = dt.datetime.now(ZoneInfo("Europe/Berlin"))
    except Exception:
        jetzt = dt.datetime.now()
    insel["stand"] = f"{jetzt.day}. {MONATE[jetzt.month - 1]} {jetzt.year}, {jetzt:%H:%M} Uhr"
    if insel.get("start"):  # Tag 1 = Startdatum, danach zählt der Tag automatisch hoch
        insel["tag"] = max(0, (jetzt.date() - dt.date.fromisoformat(insel["start"])).days + 1)
    if insel.get("tag_aktuell"):  # Tag des neuesten Videos (von Hand), hat Vorrang vor dem Kalender
        insel["tag"] = int(insel["tag_aktuell"])
    if jetzt.date() >= SPIELSTART:  # ab Spielstart zählt der Tag neu: 21.12.2026 = Tag 1
        insel["tag"] = max(1, (jetzt.date() - SPIELSTART).days)
    if insel.get("ereignisse"):  # „Neu:“-Kasten auf der Startseite = neuestes Ereignis
        e = next(x for x in insel["ereignisse"] if len(x) < 5)  # 5. Feld = erscheint erst ab diesem Zeitpunkt
        insel["news"] = [f"{e[1]} {e[2]} – {e[3]}"]
    sauber, gesehen, quelle = [], set(), []
    for pos, r in enumerate(rows):
        name = norm(r.get("name", ""))
        if not name or name.lower() in gesehen:
            if r.get("name", "").strip():
                print("übersprungen:", r.get("name"), file=sys.stderr)
            continue
        gesehen.add(name.lower())
        gr = r.get("gruender")
        sauber.append([name, (r.get("datum") or "").strip(), (r.get("markierung") or "").strip(),
                       (r.get("platz") or "").strip(), (1 if gr.strip() == "1" else 0) if gr is not None else (1 if pos < 500 else 0)])
        quelle.append(r)
    # 16.12.: Goldene Hütte gehört dauerhaft einer festen Person (insel.json → inseln[i].gold.name), nicht der Nummer 1000 –
    # Auszüge davor verschieben sonst die Nummern. Zieht die Person aus, fällt die Hütte auf die alte Nr. und es gibt eine WARNUNG.
    for _v in insel["inseln"]:
        _g = _v.get("gold")
        if _g and _g.get("name"):
            _nm = _g["name"].lower().lstrip("@")
            _ix = [j for j, r in enumerate(sauber) if r[0].lower().lstrip("@") == _nm]
            if _ix:
                _g["nr"] = _ix[0] + 1
            else:
                print(f"\n⚠️⚠️ ACHTUNG – ALEX INFORMIEREN: @{_nm} (Goldene Hütte, Einwohner 1000) ist AUSGEZOGEN!\n", file=sys.stderr)
    plaetze = verteile(sauber, insel)
    isl_l = insel_je(sauber, insel)
    for j, r in enumerate(sauber):
        r[3] = int(plaetze[j].split(":")[1]) if plaetze[j][-1] != "H" else None
        quelle[j]["platz"] = plaetze[j]
    for j, r in enumerate(sauber):
        r.append(isl_l[j])
    # Server (Bootsfahrt): Heimat-Insel je Bewohner + ab wie vielen Einwohnern eine Insel offen ist
    import re as _re
    _vt = open(os.path.join(HIER, "vorlage.html"), encoding="utf-8").read().split("const ERFD={", 1)[1].split("};", 1)[0]
    _erfd_ids = sorted(set(_re.findall(r"(?:^|,)([A-Z0-9_]+):\['", _vt)))
    with open(os.path.join(HIER, "netlify", "lib", "bewohner.mjs"), "a", encoding="utf-8") as f:
        sp_wohnt = {k.lower().lstrip("@") for k, o in (insel.get("wohnorte") or {}).items() if (o[0] if isinstance(o, list) else o) == "Sunken Pearl"}  # Bewohner von Sunken Pearl: Heimat = 99 (Heimfahrt kostenlos)
        f.write("export const INSEL = " + json.dumps({r[0].lower().lstrip("@"): (99 if r[0].lower().lstrip("@") in sp_wohnt else isl_l[j]) for j, r in enumerate(sauber)}, ensure_ascii=False) + ";\n"
                + "export const INSEL_AB = " + json.dumps([v["ab"] for v in insel["inseln"]]) + ";\n"
                + "export const EINGELADEN_VON = " + json.dumps({str(k).lower().lstrip("@"): str(v).lower().lstrip("@") for k, v in (insel.get("eingeladen_von") or {}).items()}, ensure_ascii=False) + ";\n"  # 👯 23.12.: von Alex bestätigte Einladungen (zählen beim Verknüpfen auch ohne Klick-Kennung)
                + "export const UMBENANNT = " + json.dumps([[u[0], u[1]] for u in insel.get("umbenannt") or []], ensure_ascii=False) + ";\n"
                + "// 15.12.: Erfolge-Rangliste zählt wie der Muschelpass: nur echte Erfolge (ERFD) und ohne entzogene (erfolg_entzug / erfolg_entzug_alle)\n"
                + "export const ERF_GUELTIG = new Set(" + json.dumps(_erfd_ids) + ");\n"
                + "export const ENTZUG = " + json.dumps({k.lower().lstrip("@"): v for k, v in (insel.get("erfolg_entzug") or {}).items()}, ensure_ascii=False) + ";\n"
                + "export const ENTZUG_ALLE = " + json.dumps(insel.get("erfolg_entzug_alle") or {}, ensure_ascii=False) + ";\n")
    import copy
    pop = len(sauber)
    web = copy.deepcopy(insel)  # öffentliche Fassung: gesperrte/geheime Inseln ohne echten Namen
    for v in web["inseln"]:
        if pop < v["ab"]:
            v["name"], v["emoji"] = "???", "❔"
    g = web.get("geheim") or {}
    web["geheim"] = g if g.get("offen") else {"name": "???", "emoji": "❔", "offen": False}
    mit_h = _arbeiter_huetten(sauber, insel)
    web["cappy_ab"] = insel.get("cappy_ab", "2026-12-28")  # an diesem Tag (ab 01:30) läuft Cappy auf der Haupt-Insel, dann täglich im Wechsel
    web["grenzen"] = [g if g != float("inf") else None for g in inselgrenzen(sauber, insel, mit_h)]
    weg = {sauber[j][0].lower().lstrip("@") for j in mit_h}
    web["wohnorte"] = {k: o for k, o in (web.get("wohnorte") or {}).items() if k.lower().lstrip("@") not in weg}
    _ez = json.load(open(os.path.join(HIER, "daten", "einzug.json"), encoding="utf-8"))
    web["jobs_offen"] = sorted(offene_stellen(insel))  # Job-Schilder auf dem Gelände
    # 26.12.: Ideen-Tafeln vor den Gebäuden (insel.json "ideen": Ort -> Name(n); immer der echte Username). Zieht die Person aus, verschwindet die Tafel; bei zwei Namen bleibt nur, wer noch da ist.
    web["ideen_ig"] = [n.lower() for L in insel.get("ideen", {}).values() for n in L if n.lower().lstrip("@") in insta_daten()["follower"]]  # 27.12.: Ideen-Tafeln – diese Wünsche kamen von Instagram, alle anderen von TikTok
    web["insta_gleich"] = insta_daten()["gleich"]  # 26.12.: Instagram-Name → Name auf der Insel (Suche, Willkommen, PIN)
    web["ideen"] = {o: w for o, v in (insel.get("ideen") or {}).items() if (w := [n for n in (v if isinstance(v, list) else [v]) if n and n.lower().lstrip("@") in _da])}
    web.pop("stellen_soll", None)
    web.pop("bleibt_wohnen", None); web.pop("vermisst_nie", None)  # intern, nie auf die öffentliche Seite
    _jp = open(VORLAGE, encoding="utf-8").read().split("const JOBP={", 1)[1].split("};", 1)[0]
    for o in web["jobs_offen"]:
        if f"'{o}':" not in _jp:
            print(f"ACHTUNG – Job-Schild ohne Platz: {o} (in JOBP eintragen)")
    data = {"neu": {n: t for n, t in _ez.items() if t > dt.datetime.now().timestamp() * 1000 - 49 * 3600e3}, "r": sauber, "insel": web, "s": [[norm(s["name"]), s.get("seit", "")] for s in insel.get("sonder_bewohner") or []], "shop": {"st": [[x["name"], x["farbe"]] for x in shop["stufen"]], "kat": shop["kategorien"], "it": [[i["id"], i["name"], i["kat"], i["slot"], i["stufe"], i["preis"], i["wert"], i["icon"]] for i in shop["items"] if i["id"] not in _geheim], "sonder": {i["id"]: i["cent"] for i in shop["items"] if i.get("sonder")}, "sets": shop.get("sets", {}), "bis": shop.get("sonder_bis", ""), "ht": 1 if ht_an else 0}}
    html = open(VORLAGE, encoding="utf-8").read()
    js = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = html.replace("/*LEISTE_JS*/", open(os.path.join(HIER, "leiste.js"), encoding="utf-8").read()).replace("/*LEISTE_CSS*/", open(os.path.join(HIER, "leiste.css"), encoding="utf-8").read())
    html = html.replace("/*QUELLE_JS*/", open(os.path.join(HIER, "quelle.js"), encoding="utf-8").read())
    html = html.replace("/*ANREDE_JS*/", open(os.path.join(HIER, "anrede.js"), encoding="utf-8").read())
    html = html.replace("/*NETT_JS*/", open(os.path.join(HIER, "nett.js"), encoding="utf-8").read())
    html = html.replace("/*__DATEN__*/null", js)
    html = html.replace("%%SUCHTHINWEIS%%", (f"<em class=jobs>🔎 {sum(n for _, n in offene_stellen(insel).values())} Stellen offen</em>" if offene_stellen(insel) else ""))
    import treue_art
    html = html.replace("/*__TREUE__*/", treue_art.js())
    from erfolg_art import A as ERFART  # eigene Erfolgs-Artworks statt Emojis
    # 24.12.: Erfolgs-Kategorien (für den Hintergrund im Erfolgs-Fenster) direkt aus den Bereichen der Erfolge-Seite lesen
    _kn = [("Entdecken", "entdecken"), ("Tiere", "natur"), ("Unterwegs", "unterwegs"), ("Spiel", "spiel"), ("Gemeinschaft", "gemein"), ("Events", "events"), ("Shoppen", "shop"), ("Fleiß", "fleiss"), ("Besonderes", "besonders")]
    _ek = {}
    for _t in re.split(r'(?=<details class="grp)', open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "erfolge.html"), encoding="utf-8").read())[1:]:
        _k = next((v for n, v in _kn if n in _t.split("</summary>")[0]), None)
        if _k is None and 'data-k="' in _t.split("</details>")[0]:
            print("ACHTUNG – Erfolge-Bereich ohne Hintergrund im Erfolgs-Fenster (EBG in vorlage.html, _kn in bau.py):", _t[:120])
        if _k:
            _ek.update({x: _k for x in re.findall(r'data-k="([A-Z0-9]+)"', _t.split("</details>")[0])})
    html = html.replace("/*ERFKAT*/{}", json.dumps(_ek))
    html = html.replace("/*ERFART*/{}", json.dumps(ERFART, ensure_ascii=False).replace("</", "<\\/"))
    os.makedirs(out, exist_ok=True)
    # Bilder für Fische, Sticker und Gebäck: feiner Stil (svg_fein), eigene Datei, wird erst nach dem Start geladen
    import hashlib
    from svg_fein import fein
    from sticker_art import A as STKART
    fq = json.load(open(os.path.join(HIER, "daten", "fischbilder_quelle.json"), encoding="utf-8"))
    _u = lambda x: re.sub(r'src="data:image/svg\+xml,([^"]*)"', lambda m: 'src="data:image/svg+xml,' + urllib.parse.quote(fein(urllib.parse.unquote(m[1]))) + '"', x)
    fq = {k: _u(b) for k, b in fq.items()}
    fq.update({(k if k.startswith("gb_") else "stk_" + k): '<img class="fimg" alt="" decoding="async" width="64" height="64" src="data:image/svg+xml,' + urllib.parse.quote(fein(b)) + '">' for k, b in STKART.items()})
    import menue_art as _ma  # 28.12.: Banner in „Meine Sammlung“ und „Insel-Infos“
    fq.update(_ma.bilder())
    import kategorie_art as _ka  # 28.12.: gezeichnete Kategorien der Sticker-Seite
    fq.update({'kat_' + k: _ka.svg(k) for k in ('haupt', 'kokos', 'perle', 'event', 'natur', 'besond', 'fisch0', 'fisch1', 'fisch2', 'fisch3')})
    for _n in ("SCOOT_SVG", "LUPE_SVG"):  # kleine Abzeichen im Programmcode ebenfalls fein
        html = re.sub(r"(const " + _n + r"=')(<svg.*?</svg>)(')", lambda m: m[1] + fein(m[2], pre=_n[:2].lower() + "z") + m[3], html, count=1, flags=re.S)
    fjs = "window.FBILD_DATA=" + json.dumps(fq, ensure_ascii=False, separators=(",", ":")) + ";"
    open(os.path.join(out, "fischbilder.js"), "w", encoding="utf-8").write(fjs)
    html = re.sub(r"fischbilder\.js\?v=\w+", "fischbilder.js?v=" + hashlib.sha1(fjs.encode()).hexdigest()[:8], html)
    # 🦫 Cappy (Hilfe-Bot): Antworten liegen in daten/cappy.json, geladen wird die Datei erst beim ersten Öffnen
    # Statistik „Oft gefragt“: Liste aller vorbereiteten Fragen (1 = Antwort verweist auf @muscheltal), der Server zählt nur diese
    cfr = {x["f"]: 1 if re.search(r"(schreib|frag|meld|wende)[^.!?]*@muscheltal|@muscheltal[^.!?]*(schreib|antwort)", x["a"], re.I) else 0 for x in [x for x in json.load(open(os.path.join(HIER, "daten", "cappy.json"), encoding="utf-8")) if ht_an or not x["f"].startswith(HT_FRAGEN)]}
    with open(os.path.join(HIER, "netlify", "lib", "cappyfragen.mjs"), "w", encoding="utf-8") as fh:
        fh.write("// automatisch von bau.py erzeugt\nexport const CPFRAGEN = " + json.dumps(cfr, ensure_ascii=False, separators=(",", ":")) + ";\n")
    cjs = "window.CAPPY_DATA=" + json.dumps([x for x in json.load(open(os.path.join(HIER, "daten", "cappy.json"), encoding="utf-8")) if ht_an or not x["f"].startswith(HT_FRAGEN)], ensure_ascii=False, separators=(",", ":")) + ";"
    # Vornamen fürs Ansprechen (cpName in vorlage.html); cappy_namen.json = von Hand geprüfte Ausnahmen je TikTok-Name ("" = nicht ansprechen)
    cjs += "window.CAPPY_NAMEN=" + json.dumps({"l": " ".join(open(os.path.join(HIER, "daten", "vornamen.txt"), encoding="utf-8").read().split()), "x": json.load(open(os.path.join(HIER, "daten", "cappy_namen.json"), encoding="utf-8"))}, ensure_ascii=False, separators=(",", ":")) + ";"
    # Flaschenpost-Quiz: nur die Fragen (ohne Antworten) – die beantwortet Cappy nicht
    cjs += "window.CAPPY_QUIZ=" + json.dumps(re.findall(r'q: "([^"]+)"', open(os.path.join(HIER, "netlify", "lib", "quiz.mjs"), encoding="utf-8").read()), ensure_ascii=False, separators=(",", ":")) + ";"
    open(os.path.join(out, "cappy.js"), "w", encoding="utf-8").write(cjs)
    html = re.sub(r"cappy\.js\?v=\w+", "cappy.js?v=" + hashlib.sha1(cjs.encode()).hexdigest()[:8], html)
    for datei in ("CNAME",):
        quelle = os.path.join(HIER, "site", datei)
        if os.path.exists(quelle) and os.path.abspath(out) != os.path.join(HIER, "site"):
            open(os.path.join(out, datei), "w", encoding="utf-8").write(open(quelle, encoding="utf-8").read())
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(html)
    # Zusatzseiten (statisch) mitkopieren
    for datei in ("erfolge.html", "regeln.html", "impressum.html", "datenschutz.html", "agb.html", "statistik.html"):
        quelle = os.path.join(HIER, datei)
        if os.path.exists(quelle):
            txt = open(quelle, encoding="utf-8").read()
            txt = txt.replace("/*ANREDE_JS*/", open(os.path.join(HIER, "anrede.js"), encoding="utf-8").read())
            if datei == "erfolge.html" and not ht_an:  # „Herzenstier“ erst zeigen, wenn man es auch schaffen kann
                txt = re.sub(r'\n <div class="e" id="herztier">.*', "", txt)
            if datei == "agb.html" and not ht_an:
                txt = re.sub(r"\n<p>\(6c\) Eigenes Haustier:.*", "", txt).replace(", beim eigenen Haustier (§ 4 Abs. 6c) mit dessen Bereitstellung im Spiel", "")
            if datei == "datenschutz.html" and not ht_an:
                txt = re.sub(r"<li>Eigenes Haustier: .*?</li>", "", txt)
            if datei in ("impressum.html", "datenschutz.html", "agb.html"):  # 23.12.: Kopfbild, Karten, Zeichen (Text bleibt unverändert)
                import recht
                txt = recht.verschoenere(datei, txt)
            if datei == "statistik.html" and os.path.exists(os.path.join(HIER, "daten", "inselumriss.json")):  # Insel-Umrisse für die Heatmap
                txt = txt.replace("/*UMRISS*/null", open(os.path.join(HIER, "daten", "inselumriss.json"), encoding="utf-8").read())
            if datei == "statistik.html":
                txt = txt.replace("[/*NIE*/]", json.dumps(sorted(x.lower() for x in insel.get("vermisst_nie", []))))
            if datei == "statistik.html":  # Namen der Erfolge (aus der Vorlage) für die Erfolgs-Rangliste
                vt = open(VORLAGE, encoding="utf-8").read()
                md, me = re.search(r"const ERFD=\{(.*?)\};", vt), re.search(r"const ERFEMO=\{(.*?)\};", vt)
                emo = dict(re.findall(r"(\w+):'([^']{1,4})'", me[1])) if me else {}
                namen = {k: (emo[k] + " " if k in emo else "") + n for k, n in re.findall(r"(\w+):\['([^']+)'", md[1])} if md else {}
                txt = txt.replace("/*ERFN*/{}", json.dumps(namen, ensure_ascii=False))
                # 22.12.: Klarnamen für „Die 10 neuesten Spieler“ (Aufgaben, Sticker, Fische, Inseln)
                qb = vt[vt.index("const MKQ={"):]; qb = qb[:qb.index("\n};") if "\n};" in qb else 20000]
                sb = vt[vt.index("const STK=["):]; sb = sb[:sb.index("const STKEV=")]
                fb = vt[vt.index("const FISCH=["):]; fb = fb[:fb.index("\n")]
                nm3 = {"quest": {"bm": "🎖️ Bürgermeister/in besuchen", **{k: i + " " + re.sub(r"<[^>]+>", "", t) for k, i, t in re.findall(r"^ (\w+):\{ic:'([^']+)',t:'([^']+)'", qb, re.M)}},
                       "sticker": {k: i + " " + t for k, i, t in re.findall(r"\['(\w+)','([^']+)','([^']+)'", sb)},
                       "fisch": {k: i + " " + t for k, i, t in re.findall(r"\['(\w+)','([^']+)','([^']+)',\d", fb)},
                       "insel": {**{str(i): x["name"] for i, x in enumerate(json.load(open(os.path.join(HIER, "daten", "insel.json"), encoding="utf-8"))["inseln"])}, "97": "Weltenbaum", "98": "Winter-Herz", "99": "Sunken Pearl"}}
                ij = json.load(open(os.path.join(HIER, "daten", "insel.json"), encoding="utf-8"))  # Spenden-Ziel „0_2_-1“ → Bauprojekt; fertige Gebäude mit dabei
                nm3["bau"] = {re.sub("[:,]", "_", g["key"]): g.get("emoji", "") + " " + g["name"] for g in ij.get("gebaeude", []) + ij.get("baustellen", [])}
                txt = txt.replace("/*NEUN*/{}", json.dumps(nm3, ensure_ascii=False))
            if datei == "erfolge.html":  # Erfolgs-Artworks statt Emojis
                from erfolg_art import A as ERFART
                def _ic(m):
                    k = {"livedabei": "LIVE"}.get(m[1], m[1].upper())
                    return m[0] if k not in ERFART else m[0][:m[0].rfind(">", 0, len(m[0]) - len(m[2])) + 1] + '<img class="med" alt="" src="data:image/svg+xml;charset=utf-8,' + urllib.parse.quote(ERFART[k]) + '">'
                txt = re.sub(r'class="e[^"]*" id="([^"]*)"><div class="ic">([^<]*)', _ic, txt)
                from svg_fein import fein  # die eingebetteten Bilder (Lupe, Moped …) im selben feinen Stil
                _z = iter(range(999))
                txt = re.sub(r'(<div class="ic[^"]*">)(<svg.*?</svg>)', lambda m: m[1] + fein(m[2], f"e{next(_z)}_"), txt)
            if datei == "erfolge.html":  # 28.12.: gezeichnete Hintergründe der Kategorie-Knöpfe
                import kategorie_art
                txt = kategorie_art.einsetzen(txt)
            if datei == "erfolge.html":  # Bewohner, Gründer und Erfolgs-Entzug für die %-Angaben
                n = len(set(re.findall(r'<span class=.pct. data-k=.([A-Z0-9]+)', txt)))  # 23.12.: oben feierlich „Über 100/150/200 … Erfolge“ (50er-Schritte, zählt sich selbst)
                txt = re.sub(r"<span class=.feier.>.*?</span>", f'<span class="feier">🎉 Über {(n - 1) // 50 * 50} Erfolge! 🎉</span>', txt)
                txt = (txt.replace("/*BEW*/[]", json.dumps([r[0].lower().lstrip("@") for r in sauber], ensure_ascii=False))
                       .replace("/*GRUEND*/0", str(sum(1 for r in sauber if r[4])))
                       .replace("/*GEH*/{}", json.dumps(geheim_kacheln(sauber), ensure_ascii=False))
                       .replace("/*ENT*/{}", json.dumps({k.lower().lstrip("@"): v for k, v in (insel.get("erfolg_entzug") or {}).items()}, ensure_ascii=False))
                       .replace("/*ENTA*/{}", json.dumps(insel.get("erfolg_entzug_alle") or {}, ensure_ascii=False)))
            open(os.path.join(out, datei), "w", encoding="utf-8").write(txt)
    uebersicht(sauber, insel, out)
    nachrichten(insel, out)
    berufe(sauber, insel, out)
    namen_verlinken(out, {r[0].lower().lstrip("@") for r in sauber})
    fest_pruefen(insel)
    bauprojekte(sauber, insel, out)
    schnell(out)
    auslagern(out)
    import popkunst
    popkunst.baue(out)  # eigene Bilder statt Handy-Emojis (Pop-ups, alle Seiten)
    # Hinweis: Nachbarn-Wünsche, sobald beide eingezogen sind (Karte setzt sie automatisch nebeneinander)
    namen = {r[0].lower().lstrip("@") for r in sauber}
    for paar in insel.get("nachbarn") or []:
        da = [n for n in paar if n.lower().lstrip("@") in namen]
        print(f"Nachbarn-Wunsch {' + '.join('@' + n for n in paar)}: " + ("alle da → wohnen nebeneinander" if len(da) == len(paar) else f"noch nicht alle Follower ({len(da)}/{len(paar)})"))
    alt = os.path.join(out, "einwohner.json")
    if os.path.exists(alt):
        os.remove(alt)  # nicht mehr öffentlich (enthielt echte Inselnamen)

    # Daten fürs Video (HyperFrames) – NICHT im öffentlichen Ordner, enthält echte Inselnamen
    isl_v = insel_je(sauber, insel)
    def wo(nr):
        v = insel["inseln"][isl_v[nr - 1]]
        return v["name"] if pop >= v["ab"] else "wartet am Steg"
    video = {"stand": insel["stand"], "tag": insel["tag"], "einwohner": pop,
             "muscheln": pop * insel["muscheln_pro_einwohner"], "aemter": insel["aemter"], "projekt": insel.get("projekt"),
             "inseln": [{"name": v["name"], "ab": v["ab"], "offen": pop >= v["ab"]} for v in insel["inseln"]],
             "liste": [{"nr": i + 1, "name": r[0], "insel": wo(i + 1), "seit": r[1], "markierung": r[2]}
                       for i, r in enumerate(sauber)]}
    ziel = os.path.join(HIER, "daten", "video.json") if os.path.abspath(out) == os.path.join(HIER, "site") else os.path.join(out, "video.json")
    json.dump(video, open(ziel, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"Fertig: {len(sauber)} Einwohner -> {os.path.join(out, 'index.html')}")


def icons_einbauen(ziel):
    """23.12.: Seiten-Icon (icons/, gezeichnet in icons/logo.py) auf jeder Seite – Tab, Lesezeichen, Startbildschirm."""
    for f in ("favicon.ico", "favicon.svg", "favicon-32.png", "favicon-96.png", "apple-touch-icon.png"):
        with open(os.path.join(HIER, "icons", f), "rb") as q, open(os.path.join(ziel, f), "wb") as z:
            z.write(q.read())
    link = ('<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png"><link rel="icon" type="image/png" sizes="96x96" href="/favicon-96.png">'
            '<link rel="icon" type="image/svg+xml" sizes="any" href="/favicon.svg"><link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">')
    for f in os.listdir(ziel):
        if f.endswith(".html"):
            p = os.path.join(ziel, f)
            t = open(p, encoding="utf-8").read()
            if 'href="/favicon.ico"' not in t:
                open(p, "w", encoding="utf-8").write(t.replace("</title>", "</title>\n" + link, 1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--import", dest="imp", help="TikTok-Datenexport (JSON)")
    ap.add_argument("--liste", help="komplette Followerliste als Text (Datum + Anmeldename)")
    ap.add_argument("--insta", help="komplette Instagram-Followerliste (followers_1.html oder .json)")
    ap.add_argument("--demo", type=int, help="Testnamen statt echter Liste")
    ap.add_argument("--out", default=os.path.join(HIER, "site"))
    a = ap.parse_args()
    if a.demo:
        if os.path.abspath(a.out) == os.path.join(HIER, "site"):
            sys.exit("Demo nie nach site/ bauen – bitte --out angeben.")
        return baue(demo_rows(a.demo), a.out)
    rows = lade_csv()
    aus = ausgeschlossen()
    raus = [r["name"].lower().lstrip("@") for r in rows if r["name"].lower().lstrip("@") in aus]
    if raus:  # komplett entfernen wie beim Entfolgen (Jobs, Texte, Faktenliste …); Hütte wird neu besetzt
        weg_rows = [r for r in rows if r["name"].lower().lstrip("@") in aus]
        rows[:] = [r for r in rows if r["name"].lower().lstrip("@") not in aus]
        entferne_ausgezogene(raus)
        umzug_wunsch(rows, weg_rows)
        print("Ausgeschlossen (entfernt):", ", ".join("@" + n for n in raus))
    if a.liste:
        importiere_liste(a.liste, rows)
        einladungen_eintragen(rows)
    if a.insta:
        importiere_insta(a.insta, rows)
    if a.imp:
        importiere(a.imp, rows)
        speichere_csv(rows)
    # Sonder-Bewohner (insel.json → sonder_bewohner): wohnen da, zählen aber NICHT als Einwohner
    # (keine Nummer, nicht in Liste/Suche/Zählung); sie kommen getrennt als DATA.s in die Karte
    sn = {s["name"].lower().lstrip("@") for s in json.load(open(INSEL, encoding="utf-8")).get("sonder_bewohner") or []}
    rows[:] = [r for r in rows if r["name"].lower().lstrip("@") not in sn]
    baue(rows, a.out)
    icons_einbauen(a.out)
    if os.path.abspath(a.out) == os.path.join(HIER, "site"):
        speichere_csv(rows)  # Häuser (platz) und Auszüge merken


if __name__ == "__main__":
    main()
