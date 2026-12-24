// 🎯 24.12.: „Deine Hebel“ auf der Statistikseite – feste Regeln, nur ganze Tage (bis gestern), dadurch jede Nacht um 0 Uhr neu und tagsüber gleich.
// Quelle: Kontobuch (b/<name>/<art>/<JJJJ-MM-TT…>/<betrag>) und Tagessummen der anonymen Besuche. Zahlen zeigen Zusammenhänge, keine sicheren Ursachen.
export const START = "2026-12-20";
const FEHLER_AB = "2026-12-25";// Alex, 24.12.: alle Fehlermeldungen seit Spielstart sind behoben → nur neue ab dem Update zählen
const fehlerN = T => Object.entries((T && T.ereignisse) || {}).reduce((a, [k, v]) => a + (k.startsWith("fehler") ? v : 0), 0);
const plus = (d, n) => new Date(Date.parse(d + "T12:00:00Z") + n * 864e5).toISOString().slice(0, 10);
const TUN = new Set(["quest", "angeln", "reuse", "giessen", "natur", "treibgut", "tierfund", "stern", "shell", "shake", "schenken", "spieltag", "moewe", "flasche", "drache", "regatta", "gebaeck", "kauf", "koeder", "retter"]);
const DA = new Set([...TUN, "login", "geschenk", "advgeschenk", "zurueck", "qbonus"]);
// was man am ersten Tag machen kann: Kürzel → [Arten, „wer am ersten Tag …“, Aufforderung]
const TAT = { quest: [["quest"], "eine Aufgabe erledigt", "die erste Aufgabe"], angeln: [["angeln", "reuse"], "angelt", "den ersten Fisch"], giessen: [["giessen"], "den Weltenbaum gießt", "das erste Gießen am Weltenbaum"], kauf: [["kauf"], "etwas im Shop kauft", "den ersten Kauf im Shop"] };
// Maßnahmen je Hebel: höchstens eine auf TikTok und eine im Spiel; schon Ausprobiertes macht der nächsten Platz
const MASS = {
  wieder: { titel: "Neue sollen am nächsten Tag wiederkommen",
    tiktok: ["Schreib heute den Leuten im Bereich „💌 Zurückholen“ kurz und persönlich. Nenn einen Grund, der nur jetzt gilt, z. B. ein laufendes Event.", "Mach jeden Abend eine kurze Story: „Das passiert morgen im Muschel-Tal“ – mit genau einer Sache.", "Begrüß neue Spieler im LIVE mit Namen und frag sie, was sie morgen im Spiel machen wollen."],
    spiel: ["Neue bekommen am ersten Tag etwas, das erst morgen fertig ist, z. B. ein Paket vor der Hütte mit Countdown.", "Am zweiten Tag wartet ein besonderes Geschenk nur für Neue, das man am ersten Tag schon sieht.", "Beim Verlassen des Spiels kurz zeigen, was morgen wartet."] },
  tag1: { titel: "Neue sollen gleich am ersten Tag etwas erleben",
    tiktok: ["Zeig in einem Video die erste Minute im Spiel: Hütte finden, dann {tat}.", "Stell in einer Story eine Mini-Challenge für Neue: {tat} schaffen und Screenshot schicken."],
    spiel: ["Neue nach dem Verknüpfen direkt dorthin führen: {tat}, mit sofortiger kleiner Belohnung.", "Den Weg bis dahin kürzer machen: weniger Fenster vor der ersten Aktion."] },
  kurz: { titel: "Besucher sollen länger als 30 Sekunden bleiben",
    tiktok: ["Sag im Video genau eine Sache, die man auf muscheltal.de machen soll, und zeig, wo man tippt.", "Teste zwei Videos mit unterschiedlichem Einstieg und vergleich am nächsten Tag diese Zahl."],
    spiel: ["Oben auf der Startseite nur eine große Aktion zeigen, alles andere kleiner.", "Den Einstieg kürzen: sofort auf der Insel landen, erklärt wird später."] },
  verkn: { titel: "Mehr Besucher sollen ihren Namen verknüpfen",
    tiktok: ["Antworte neuen Followern unter dem Video: „Deine Hütte steht schon, such deinen Namen auf muscheltal.de“.", "Zeig in einem Video, wie jemand seinen Namen sucht und seine eigene Hütte findet."],
    spiel: ["Beim Verknüpfen gleich zeigen, was man sofort bekommt: Hütte, erste Taler, erster Erfolg.", "Nach dem Finden der eigenen Hütte nur noch einen Knopf zeigen: „Das bin ich“."] },
  fehler: { titel: "Neue Fehlermeldungen beheben lassen", tiktok: null,
    spiel: ["Kopier oben „Daten für Auswertung“ und schick sie Claude mit dem Satz „Bitte die neuen Fehler beheben“."] },
  stamm: { titel: "Stammspieler sollen öfter vorbeischauen",
    tiktok: ["Zeig in einer Story aktive Spieler mit Hütte und Erfolgen und markier sie.", "Lass deine Stammspieler per Umfrage über das nächste Update entscheiden."],
    spiel: ["Ein gemeinsames Ziel mit Ende einbauen, bei dem jeder Tag zählt.", "Einen neuen Sammelbereich einbauen, der nicht an einem Tag zu schaffen ist."] },
};
// schon laufende Neuerungen, deren Wirkung von selbst gemessen wird
export const FEST = [{ id: "start05", k: "tag1", ab: "2026-12-25", text: "„Start 0/5“ leuchtet für Neue", fest: 1 }, { id: "update2512", k: "stamm", ab: "2026-12-25", text: "Schatzsuche und tägliches schweres Spiel", fest: 1 }];
export const HEBEL = Object.keys(MASS);
export function massText(k, art, v, tat) { const L = (MASS[k] || {})[art]; return L ? L[v % L.length].replace("{tat}", (TAT[tat] || TAT.quest)[2]) : ""; }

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
    if (k === "verkn") for (const Q of Object.values(T.qk || {})) { n += Math.max(0, Q.b - Q.k) + Q.v; x += Q.v;/* wer im Besuch verknüpft, zählt schon als „mit Konto“ */ } }
  return [x, n];
}
const q = ([x, n]) => n ? x / n : 0;
// Unterschied zweier Anteile in Standardabweichungen (ab ±1,96 kaum noch Zufall); f = Zähl-Einheiten je Person (Stammspieler zählen mehrfach)
export function zWert([x1, n1], [x2, n2], f = 1) { n1 /= f; n2 /= f; x1 /= f; x2 /= f; if (!n1 || !n2) return 0; const p = (x1 + x2) / (n1 + n2), s = Math.sqrt(p * (1 - p) * (1 / n1 + 1 / n2)); return s ? (x1 / n1 - x2 / n2) / s : 0; }
const pz = v => Math.round(v * 100);

export function hebel(P, A, bis, marken) {
  const a = plus(bis, -13), w = plus(bis, -6), R = [], proW = Math.min(P.filter(p => p.erster >= w).length, P.filter(p => p.erster >= plus(bis, -2)).length * 7 / 3)/* letzte 3 Tage hochgerechnet, damit der Andrang zum Start nicht täuscht */, W = mass("wieder", P, A, a, bis, bis), r = q(W);
  const dazu = (k, m, satz, plusW, beleg, tat) => { const v = art => marken.filter(x => x.k === k && x.art === art).length; R.push({ k, tat, titel: MASS[k].titel, wert: pz(q(m)), n: m[1], satz, plus: Math.round(plusW), beleg, mass: ["tiktok", "spiel"].filter(art => MASS[k][art]).map(art => ({ art, v: v(art), text: massText(k, art, v(art), tat) })) }); };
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
const NAME = { wieder: "Neue, die wiederkommen", tag1: "Neue, die am ersten Tag etwas machen", kurz: "Besuche über 30 Sekunden", verkn: "Besuche, bei denen ein Name verknüpft wird", stamm: "Stammspieler, die an einem Tag da sind", fehler: "Besuche ohne Fehlermeldung" };
// Vorher = 7 Tage davor, nachher = ab Beginn (höchstens 7 Tage)
export function wirkung(P, A, bis, M) {
  return M.map(m => { const v = mass(m.k, P, A, plus(m.ab, -7), plus(m.ab, -1 - (m.k === "wieder" ? 2 : 0)), bis), e = plus(m.ab, 6), n = m.ab <= bis ? mass(m.k, P, A, m.ab, e, bis) : [0, 0], min = m.k === "kurz" || m.k === "verkn" ? 100 : m.k === "stamm" ? 30 : 20, tage = m.ab <= bis ? Math.min(7, Math.round((Date.parse(bis) - Date.parse(m.ab)) / 864e5) + 1) : 0, reif = v[1] >= min && n[1] >= min && tage >= 3, z = zWert(n, v, m.k === "stamm" ? 3 : 1);
    return { id: m.id, fest: m.fest || 0, text: m.text, ab: m.ab, was: NAME[m.k], vor: v[1] ? pz(q(v)) : null, nach: n[1] ? pz(q(n)) : null, nv: v[1], nn: n[1], tage, urteil: !reif ? "misst" : z >= 1.96 ? "besser" : z <= -1.96 ? "schlechter" : "gleich" }; });
}
