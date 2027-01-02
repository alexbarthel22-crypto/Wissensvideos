// 🎯 24.12.: „Deine Hebel“ auf der Statistikseite – feste Regeln, nur ganze Tage (bis gestern), dadurch jede Nacht um 0 Uhr neu und tagsüber gleich.
// Quelle: Kontobuch (b/<name>/<art>/<JJJJ-MM-TT…>/<betrag>) und Tagessummen der anonymen Besuche. Zahlen zeigen Zusammenhänge, keine sicheren Ursachen.
export const START = "2026-12-20";
const FEHLER_AB = "2026-12-25";// Alex, 24.12.: alle Fehlermeldungen seit Spielstart sind behoben → nur neue ab dem Update zählen
const fehlerN = T => Object.entries((T && T.ereignisse) || {}).reduce((a, [k, v]) => a + (k.startsWith("fehler") ? v : 0), 0);
const plus = (d, n) => new Date(Date.parse(d + "T12:00:00Z") + n * 864e5).toISOString().slice(0, 10);
const TUN = new Set(["quest", "quest2", "angeln", "reuse", "giessen", "natur", "treibgut", "tierfund", "stern", "shell", "cappy", "shake", "tuning", "schenken", "spieltag", "moewe", "flasche", "drache", "regatta", "gebaeck", "kauf", "koeder", "retter"]);
const DA = new Set([...TUN, "login", "geschenk", "neupaket", "advgeschenk", "zurueck", "qbonus", "qbonus2"]);
// was man am ersten Tag machen kann: Kürzel → [Arten, „wer am ersten Tag …“, Aufforderung]
const TAT = { quest: [["quest"], "eine Aufgabe erledigt", "die erste Aufgabe"], angeln: [["angeln", "reuse"], "angelt", "den ersten Fisch"], giessen: [["giessen"], "den Weltenbaum gießt", "das erste Gießen am Weltenbaum"], kauf: [["kauf"], "etwas im Shop kauft", "den ersten Kauf im Shop"] };
// Maßnahmen je Hebel: stärkste zuerst, je eine außerhalb (o = wo) und eine im Spiel; alles ohne Kosten. t = was tun, w = warum gerade das, m = Minuten Aufwand. Schon Ausprobiertes macht der nächsten Platz
const M = (o, t, w, m) => ({ o, t, w, m });
const MASS = {
  wieder: { titel: "Neue sollen am nächsten Tag wiederkommen",
    aussen: [
      M("TikTok LIVE", "„Einzug des Tages“: Geh jeden Abend zur gleichen Uhrzeit LIVE, lies alle neuen Namen vor und zeig ihre Hütten. Sag im Video vorher: „Heute Abend bist du dran.“", "Von den ersten Neuen (20. bis 22.12.) waren mit LIVE-Erfolg 37 % am 23. oder 24.12. noch da, ohne nur 8 %. Treue Fans schauen aber auch eher LIVE.", 30),
      M("TikTok-Nachricht", "Schreib den Leuten in „💌 Zurückholen“ einzeln, jedes Mal anders und ohne Link: „Hey, neben deiner Hütte ist jemand eingezogen. Schon gesehen?“ Nur, wenn es stimmt.", "Persönlich schlägt Rundnachricht. Wer dir nicht folgt, bekommt nur eine Anfrage – die erste Nachricht muss sitzen. Gleiche Texte an viele wirken wie Spam.", 15),
      M("Instagram & Snapchat Story", "Jeden Abend eine Story „Morgen im Muschel-Tal“ mit genau einer Sache und dem Link als Sticker.", "Ein fester Grund für morgen, und du erreichst Leute, denen TikTok dein Video nicht zeigt.", 5)],
    spiel: [
      M("Spiel", "Erste Aufgabe und erstes Minispiel für Neue deutlich leichter machen, sodass jeder sofort gewinnt.", "In einem Versuch mit über 300.000 Spielern hielt ein leichterer Einstieg die Leute länger im Spiel.", 0)] },
  tag1: { titel: "Neue sollen gleich am ersten Tag etwas erleben",
    aussen: [
      M("TikTok", "Challenge im Video: „Schaff {tat} und schreib FERTIG.“ Die ersten 10 zeigst du mit Hütte im nächsten Video.", "Alle sehen eine klare Aufgabe, und wer mitmacht, wartet auf das nächste Video.", 15),
      M("Instagram & Snapchat Story", "Film die erste Minute im Spiel ohne Schnitt: Hütte finden, dann {tat}. Darunter der Link als Sticker.", "Wer genau gesehen hat, wie es geht, macht es eher nach.", 10)],
    spiel: [
      M("Spiel", "Nach dem Verknüpfen nur einen Knopf zeigen: „Los geht’s“. Er führt direkt dorthin: {tat}, mit sofortiger Belohnung.", "Je weniger Auswahl am Anfang, desto mehr machen den ersten Schritt.", 0),
      M("Spiel", "Fenster vor der ersten Aktion auf höchstens eins begrenzen.", "Jedes Fenster ist eine Stelle, an der Neue abspringen.", 0)] },
  kurz: { titel: "Besucher sollen länger als 30 Sekunden bleiben",
    aussen: [
      M("TikTok", "Video mit einem einzigen Satz: „Such deinen Namen, deine Hütte steht schon.“ In der ersten Sekunde nur Hütten mit Namen zeigen.", "Wer mit einer genauen Frage kommt, sucht sofort los statt gleich wieder zu gehen.", 15),
      M("TikTok-Kommentare", "Antworte auf Kommentare mit dem Weg zur eigenen Hütte: „muscheltal.de/?n=DeinName“ mit dem echten Namen eingesetzt.", "Der Link öffnet direkt die eigene Hütte statt der allgemeinen Startseite.", 10)],
    spiel: [
      M("Spiel", "Wer noch kein Konto hat, sieht oben nur ein Feld: „Wie heißt du auf TikTok?“ Danach fliegt die Karte zur Hütte.", "Die eigene Hütte ist der stärkste Moment. Er muss in den ersten Sekunden kommen.", 0)] },
  verkn: { titel: "Mehr Besucher sollen ihren Namen verknüpfen",
    aussen: [
      M("TikTok", "Serie „Kommentier HÜTTE, ich zeig dir deine“: Beantworte jeden Tag 3 Kommentare per Video-Antwort mit der echten Hütte der Person.", "Jede Hütte ist ein neues Video nur für diese Person, und alle anderen wollen ihre auch sehen.", 20),
      M("Instagram Reels & Snapchat Spotlight", "Lade dasselbe Hütten-Video dort noch einmal hoch, aber die Originaldatei ohne TikTok-Wasserzeichen.", "Kostet kaum Arbeit. Instagram zeigt Videos mit TikTok-Wasserzeichen weniger Leuten.", 5)],
    spiel: [
      M("Spiel", "Direkt an der gefundenen Hütte fragen: „Bist du das?“ – mit einem Knopf und den ersten Talern gleich sichtbar.", "Wer seine Hütte gerade gesehen hat, ist am ehesten bereit.", 0)] },
  fehler: { titel: "Neue Fehlermeldungen beheben lassen", aussen: null,
    spiel: [M("Spiel", "Kopier oben „Daten für Auswertung“ und schick sie Claude mit dem Satz „Bitte die neuen Fehler beheben“.", "Wer einen Fehler sieht, kommt oft nicht wieder.", 0)] },
  stamm: { titel: "Stammspieler sollen öfter vorbeischauen",
    aussen: [
      M("TikTok", "Lass die Kommentare entscheiden: „A oder B, was bauen wir als Nächstes?“ Im nächsten Video zeigst du das Ergebnis fertig im Spiel.", "Wer mitentschieden hat, will das Ergebnis sehen. Das kann kaum ein anderes Spiel.", 15),
      M("Instagram & Snapchat Story", "„Bewohner der Woche“: Zeig einen aktiven Spieler mit Hütte und Erfolgen und markier ihn, wenn er einverstanden ist.", "Die Person teilt es oft weiter, und alle anderen wollen auch drankommen.", 10)],
    spiel: [
      M("Spiel", "Gemeinsames Wochenziel für beide Inseln gegeneinander, bei dem jeder Tag für die eigene Insel zählt.", "Man kommt nicht nur für sich, sondern für seine Insel.", 0)] },
  // immer genau eine Aktion für mehr neue Leute, unabhängig von den drei Hebeln
  reich: { titel: "Mehr neue Leute auf die Insel bringen",
    aussen: [
      M("Andere Creator", "Bau 3 kleineren TikTok-Creatorn (1.000 bis 20.000 Follower) ihre eigene Hütte und schick ihnen das Video davon: „Du wohnst jetzt bei uns.“ Ohne Bedingung und ohne Bitte um Werbung.", "Kostet nichts und so etwas bekommt sonst niemand. Zeigt es nur einer von dreien, sehen dich lauter neue Leute. Als Gegenleistung vereinbart, müsste es als Werbung gekennzeichnet sein.", 45),
      M("Snapchat & WhatsApp", "Bitte im Video: „Schick deinem besten Freund seine Hütte.“ Zeig dabei den Knopf „Freund einladen“, mit dem beide Taler bekommen.", "Empfehlungen von Freunden sind glaubwürdiger als jedes Video. Bisher kommen kaum Besuche über Einladungen, da ist am meisten Luft.", 15),
      M("Instagram Reels & Snapchat Spotlight", "Lade deine 3 besten TikToks dort hoch, als Originaldatei ohne Wasserzeichen, eins pro Tag.", "Fertige Videos, neues Publikum. Am 24.12. kamen nur 2 Besuche über Instagram.", 10),
      M("Lokalzeitung & Radio", "Schreib deiner Lokalzeitung und einem Radiosender 5 Sätze: „Über 1.000 Leute wohnen auf meiner TikTok-Insel, und jeder hat eine Hütte mit seinem Namen.“ Plus ein Bild.", "Eine ungewöhnliche Geschichte aus der Region wird gern genommen und erreicht Leute, die TikTok dir nie zeigt.", 30),
      M("Reddit & Spiele-Verzeichnisse", "Stell das Spiel in einem Forum für Browserspiele als dein eigenes Projekt vor. Lies vorher die Regeln zur Eigenwerbung.", "Dort suchen Leute gezielt nach kostenlosen Spielen zum sofort Ausprobieren.", 30)] },
};
// schon laufende Neuerungen, deren Wirkung von selbst gemessen wird
export const FEST = [{ id: "verlassen", k: "tag1", ab: "2027-01-02", text: "Verlassene Hütten zum Zurückholen" }, { id: "start05", k: "tag1", ab: "2026-12-25", text: "„Start 0/5“ leuchtet für Neue", fest: 1 }, { id: "update2512", k: "stamm", ab: "2026-12-25", text: "Schatzsuche und tägliches schweres Spiel", fest: 1 }, { id: "cappy", k: "stamm", ab: "2026-12-26", text: "Cappy beantwortet Fragen und sagt täglich, was offen ist", fest: 1 }, { id: "tutorial2612", k: "tag1", ab: "2026-12-27", text: "Start-Tutorial komplett überarbeitet", fest: 1 }, { id: "tutorial2612v", k: "verkn", ab: "2026-12-27", text: "Start-Tutorial komplett überarbeitet", fest: 1 }, { id: "angelrang", k: "stamm", ab: "2026-12-28", text: "Angel-Rangliste und 7 neue Fänge", fest: 1 }, { id: "haustier", k: "stamm", ab: "2026-12-28", text: "Eigenes Haustier und 14 Tage Login-Bonus", fest: 1 }, { id: "laterne", k: "stamm", ab: "2026-12-30", text: "Wunsch-Laternen zu Neujahr", fest: 1 }, { id: "fluessig", k: "stamm", ab: "2027-01-02", text: "Spiel läuft flüssiger, Leute besser verteilt, Erfolg Buchstabensuppe", fest: 1 }, { id: "bau", k: "tag1", ab: "2027-01-02", text: "Direkt einziehen: Hütte im Bau", fest: 1 }, { id: "vermisst", k: "stamm", ab: "2026-12-29", text: "Vermissten-Brett am Muschelpalast und persönliche Cappy-Tipps", fest: 1 }];
export const HEBEL = Object.keys(MASS);
const einsetzen = (t, tat) => t.replace("{tat}", (TAT[tat] || TAT.quest)[2]);
export function massText(k, art, v, tat) { const L = (MASS[k] || {})[art]; return L ? einsetzen(L[v % L.length].t, tat) : ""; }
const vorschlag = (k, tat, marken) => ["aussen", "spiel"].filter(art => MASS[k][art]).map(art => { const v = marken.filter(x => x.k === k && x.art === art).length, L = MASS[k][art], x = L[v % L.length]; return { art, v, ort: x.o, text: einsetzen(x.t, tat), warum: x.w, min: x.m }; });
// 📣 neue Besucher = ohne Konto auf der Startseite
export const reich = (marken) => ({ k: "reich", titel: MASS.reich.titel, mass: vorschlag("reich", "", marken) });

// Kontobuch → je Spieler die Tage und was an ihnen gemacht wurde
export function lesen(keys, bis) {
  const M = new Map();
  for (const key of keys) { const [, n, art, id] = key.split("/"); if (!DA.has(art) || n === "test.muschel" || n === "echter.alex") continue;
    const d = (/^\d{4}-\d\d-\d\d/.exec(id || "") || [])[0]; if (!d || d < START || d > bis) continue;
    let T = M.get(n); if (!T) M.set(n, T = new Map()); let S = T.get(d); if (!S) T.set(d, S = new Set()); if (TUN.has(art)) S.add(art); }
  return [...M.values()].map(T => ({ T, erster: [...T.keys()].sort()[0] }));
}
// Kennzahl als [Treffer, Anzahl] für Tage a…b; bis = letzter ganzer Tag
export function mass(k, P, A, a, b, bis) {
  if (a < START) a = START; if (b > bis) b = bis; let x = 0, n = 0;
  if (k === "wieder") { const e = plus(bis, -2); if (b > e) b = e; for (const p of P) if (p.erster >= a && p.erster <= b) { n++; if (p.T.has(plus(p.erster, 1)) || p.T.has(plus(p.erster, 2))) x++; } }
  else if (k === "tag1") { for (const p of P) if (p.erster >= a && p.erster <= b) { n++; if (p.T.get(p.erster).size) x++; } }
  else if (k === "stamm") { for (let d = a; d <= b; d = plus(d, 1)) for (const p of P) { let v = 0; for (let i = 1; i <= 7; i++) if (p.T.has(plus(d, -i))) v++; if (v >= 2) { n++; if (p.T.has(d)) x++; } } }
  else for (let d = a; d <= b; d = plus(d, 1)) { const T = A[d]; if (!T) continue;
    if (k === "kurz") { const E = T.endeNach || {}, s = Object.values(E).reduce((q, v) => q + v, 0); n += s; x += s - (E["unter 10 s"] || 0) - (E["10–30 s"] || 0); }
    if (k === "fehler" && d >= FEHLER_AB) { const s = T.sitzungen || 0; n += s; x += Math.max(0, s - fehlerN(T)); }
    if (k === "reich") { n++; for (const Q of Object.values(T.qk || {})) x += Math.max(0, Q.b - Q.k) + Q.v; }
    if (k === "verkn") for (const Q of Object.values(T.qk || {})) { n += Math.max(0, Q.b - Q.k) + Q.v; x += Q.v;/* wer im Besuch verknüpft, zählt schon als „mit Konto“ */ } }
  return [x, n];
}
const q = ([x, n]) => n ? x / n : 0;
// Unterschied zweier Anteile in Standardabweichungen (ab ±1,96 kaum noch Zufall); f = Zähl-Einheiten je Person (Stammspieler zählen mehrfach)
export function zWert([x1, n1], [x2, n2], f = 1) { n1 /= f; n2 /= f; x1 /= f; x2 /= f; if (!n1 || !n2) return 0; const p = (x1 + x2) / (n1 + n2), s = Math.sqrt(p * (1 - p) * (1 / n1 + 1 / n2)); return s ? (x1 / n1 - x2 / n2) / s : 0; }
const pz = v => Math.round(v * 100);

export function hebel(P, A, bis, marken) {
  const a = plus(bis, -13), w = plus(bis, -6), R = [], proW = Math.min(P.filter(p => p.erster >= w).length, P.filter(p => p.erster >= plus(bis, -2)).length * 7 / 3)/* letzte 3 Tage hochgerechnet, damit der Andrang zum Start nicht täuscht */, W = mass("wieder", P, A, a, bis, bis), r = q(W);
  const dazu = (k, m, satz, plusW, beleg, tat) => R.push({ k, tat, titel: MASS[k].titel, wert: pz(q(m)), n: m[1], satz, plus: Math.round(plusW), beleg, mass: vorschlag(k, tat, marken) });
  const sicher = n => n >= 100 ? 2 : 1;
  if (W[1] >= 30 && r < .5) dazu("wieder", W, "Von " + W[1] + " Neuen kamen nur " + W[0] + " in den zwei Tagen danach wieder (" + pz(r) + " %).", proW * .1, sicher(W[1]));
  { // welche Tat am ersten Tag hängt am stärksten mit dem Wiederkommen zusammen?
    const N = P.filter(p => p.erster >= a && p.erster <= plus(bis, -2)); let best = null;
    /* 2,5 statt 1,96, weil vier Taten verglichen werden */for (const [id, [arten]] of Object.entries(TAT)) { const m = [0, 0], o = [0, 0]; for (const p of N) { const S = p.T.get(p.erster), g = arten.some(x => S.has(x)) ? m : o; g[1]++; if (p.T.has(plus(p.erster, 1)) || p.T.has(plus(p.erster, 2))) g[0]++; } const z = zWert(m, o); if (m[1] >= 12 && o[1] >= 12 && z >= 2.5 && (!best || z > best.z)) best = { id, m, o, z }; }
    if (best) { const { m, o, z, id } = best, an = m[1] / (m[1] + o[1]); if (an < .7) dazu("tag1", [m[1], m[1] + o[1]], "Wer am ersten Tag " + TAT[id][1] + ", kam zu " + pz(q(m)) + " % wieder, alle anderen nur zu " + pz(q(o)) + " %. Gemacht haben das aber nur " + m[1] + " von " + (m[1] + o[1]) + " Neuen.", proW * .1 * (q(m) - q(o)), z >= 3.3 && m[1] >= 30 ? 2 : 1, id); } }
  const K = mass("kurz", P, A, w, bis, bis), V = mass("verkn", P, A, w, bis, bis), lv = q(V);
  if (K[1] >= 100 && q(K) < .7) dazu("kurz", K, "In den letzten 7 Tagen waren " + (100 - pz(q(K))) + " von 100 Besuchen nach unter 30 Sekunden vorbei.", V[1] * .1 * lv * r, 2);
  if (V[1] >= 100 && lv < .4) dazu("verkn", V, "Von " + V[1] + " Besuchen ohne Konto wurde nur bei " + V[0] + " ein Name verknüpft (" + pz(lv) + " %).", V[1] * .1 * r, sicher(V[1]));
  { const F = mass("fehler", P, A, plus(bis, -2), bis, bis), f = F[1] - F[0]; if (F[1] >= 30 && f >= 5 && f / F[1] >= .03) dazu("fehler", F, "Seit dem Update gab es in den letzten Tagen " + f + " neue Fehlermeldungen bei " + F[1] + " Besuchen.", Math.max(1, V[1] * lv * r * Math.min(1, f / F[1])), 2); }
  const S = mass("stamm", P, A, w, bis, bis), SP = P.filter(p => [...p.T.keys()].filter(d => d >= w).length >= 2).length;
  if (SP >= 15 && q(S) < .6) dazu("stamm", S, "Deine " + SP + " Stammspieler schauen an einem normalen Tag nur zu " + pz(q(S)) + " % vorbei.", SP * .1, SP >= 40 ? 2 : 1);
  return R.sort((x, y) => y.plus * (y.beleg === 2 ? 1 : .7) - x.plus * (x.beleg === 2 ? 1 : .7)).slice(0, 3);
}
const NAME = { wieder: "Neue, die wiederkommen", tag1: "Neue, die am ersten Tag etwas machen", kurz: "Besuche über 30 Sekunden", verkn: "Besuche, bei denen ein Name verknüpft wird", stamm: "Stammspieler, die an einem Tag da sind", fehler: "Besuche ohne Fehlermeldung", reich: "Besuche von neuen Leuten pro Tag" };
// Vorher = 7 Tage davor, nachher = ab Beginn (höchstens 7 Tage)
export function wirkung(P, A, bis, M) {
  return M.map(m => { const v = mass(m.k, P, A, plus(m.ab, -7), plus(m.ab, -1 - (m.k === "wieder" ? 2 : 0)), bis), e = plus(m.ab, 6), n = m.ab <= bis ? mass(m.k, P, A, m.ab, e, bis) : [0, 0], min = m.k === "kurz" || m.k === "verkn" ? 100 : m.k === "stamm" ? 30 : 20, tage = m.ab <= bis ? Math.min(7, Math.round((Date.parse(bis) - Date.parse(m.ab)) / 864e5) + 1) : 0, reif = v[1] >= min && n[1] >= min && tage >= 3, z = zWert(n, v, m.k === "stamm" ? 3 : 1);
    if (m.k === "reich") { const a = v[1] ? v[0] / v[1] : 0, b = n[1] ? n[0] / n[1] : 0, ok = v[1] >= 3 && n[1] >= 3 && tage >= 3, f = a ? b / a : 0;/* Besuche schwanken stark → erst ab 30 % Unterschied ein Urteil */ return { id: m.id, fest: 0, text: m.text, ab: m.ab, was: NAME.reich, zahl: 1, vor: v[1] ? Math.round(a) : null, nach: n[1] ? Math.round(b) : null, nv: 0, nn: 0, tage, urteil: !ok ? "misst" : f >= 1.3 ? "besser" : f <= .7 ? "schlechter" : "gleich" }; }
    return { id: m.id, fest: m.fest || 0, text: m.text, ab: m.ab, was: NAME[m.k], vor: v[1] ? pz(q(v)) : null, nach: n[1] ? pz(q(n)) : null, nv: v[1], nn: n[1], tage, urteil: !reif ? "misst" : z >= 1.96 ? "besser" : z <= -1.96 ? "schlechter" : "gleich" }; });
}
