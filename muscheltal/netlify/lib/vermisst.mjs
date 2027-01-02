// 🔎 Vermissten-Brett am Muschelpalast (28.12.2026, Alex): 10 verknüpfte Bewohner, die am längsten nicht da waren.
// Eine Anzeige bleibt, bis die Person wieder spielt ; dann rückt jemand nach. Dazu wird jeden Tag ein Fall getauscht, den gerade niemand übernommen hat (30.12., Alex). "x/vermtag" = Tag des letzten Tauschs. Niemand steht gleichzeitig hier und in der Video-Liste der Statistik.
// "x/vermisst" = [{n: Name, l: letzter Tag, t: seit wann am Brett}] · "x/verman/<vermisst>/<Helfer>" = Zeitpunkt der Annahme
// "x/vermda/<vermisst>" = {t, H: [Helfer], von?} (Fenster für den Rückkehrer) · "x/vermneu/<Helfer>/<vermisst>" (Fenster für den Helfer) · "x/vermalt/<Name>" = letzte Rückkehr
export const BRETT = 10, MIN_TAGE = 3, MAX_OFFEN = 3, LOHN = 30, MAX_HELFER = 10, PAUSE = 30 * 864e5, VERLASSEN = 20;
/* Erfolg „Finderlohn“: gelöste Fälle, Kennung, Taler */
export const STUFEN = [[1, "FINDER1", 5], [3, "FINDER2", 5], [5, "FINDER3", 10], [7, "FINDER4", 10], [10, "FINDER5", 25]];
export const geloest = async (st, n) => (await alle(st, "x/vermerf/" + n + "/")).length;
const tagVon = t => new Date(t).toLocaleDateString("sv-SE", { timeZone: "Europe/Berlin" });
const js = (s, d = null) => { try { return JSON.parse(s) ?? d; } catch (e) { return d; } };
const alle = async (st, prefix) => { const out = []; let cursor; do { const r = await st.list({ prefix, cursor }); out.push(...r.blobs.map(b => b.key)); cursor = r.cursor; } while (cursor); return out; };
export const brett = async st => js(await st.get("x/vermisst"), []) || [];
/* 🕸️ 2.1.2027 (Alex): „verlassene“ Hütten – die nächsten am längsten Abwesenden nach dem Brett, gleiche Regeln; "x/verlassen" */
export const verlassen = async st => js(await st.get("x/verlassen"), []) || [];
const beide = async st => (await brett(st)).concat(await verlassen(st));
const raus = async (st, k, n) => { const L = js(await st.get(k), []) || []; if (L.some(x => x.n === n)) await st.set(k, JSON.stringify(L.filter(x => x.n !== n))); };
export const helfer = async (st, n) => (await Promise.all((await alle(st, "x/verman/" + n + "/")).map(async k => [k.split("/")[3], Number(await st.get(k)) || 0]))).sort((a, b) => a[1] - b[1]).map(x => x[0]);
/* Auswahl: am längsten weg zuerst; tabu = Video-Liste der Statistik */
export function nachruecken(B, P, heute, tabu, darf, max = BRETT) {
  const ab = new Date(Date.parse(heute + "T12:00:00Z") - MIN_TAGE * 864e5).toISOString().slice(0, 10), da = new Set(B.map(x => x.n));
  const neu = P.map(p => ({ n: p.name.slice(1), l: p.letzter })).filter(x => x.l && x.l <= ab && !da.has(x.n) && !tabu.has(x.n) && darf(x.n)).sort((a, b) => a.l < b.l ? -1 : a.l > b.l ? 1 : a.n < b.n ? -1 : 1);
  return B.concat(neu.slice(0, Math.max(0, max - B.length)).map(x => ({ ...x, t: Date.now() })));
}
/* Belohnung für beide, Erfolg „Finderlohn“ für den Helfer (erf = Erfolgs-Speicher) */
/* seit = Zeitpunkt der Anzeige: feste Kennung, damit ein zweiter Durchlauf (Abbruch, zwei Geräte gleichzeitig) nie doppelt auszahlt */
export async function belohnen(st, erf, n, von, seit = Date.now()) {
  const t = seit;
  await st.set("b/" + von + "/vermisst/" + n + "-" + t + "/" + LOHN, String(t));
  await st.set("b/" + n + "/vermisst/" + von + "-" + t + "/" + LOHN, String(t));
  await st.set("x/vermneu/" + von + "/" + n, String(t));
  await st.set("x/vermerf/" + von + "/" + n + "-" + t, String(t)); const anz = await geloest(st, von);
  for (const [z, id, w] of STUFEN) { const pre = "e/" + von + "/" + id + "/"; if (anz >= z && !(await erf.list({ prefix: pre })).blobs.length) { await erf.set(pre + Date.now(), "1"); await st.set("b/" + von + "/erf/" + id + "/" + w, String(t)); await st.set("x/erfmeld/" + von + "/" + id, "1"); } }
}
/* Die vermisste Person spielt wieder: Anzeige weg. Ein Helfer → Belohnung sofort, mehrere → sie sagt selbst, wer es war (sonst nach 3 Tagen der erste) */
export async function rueckkehr(st, erf, n, darf = () => true) {
  const B = await beide(st); if (!B.some(x => x.n === n)) return false;
  const seit = B.find(x => x.n === n).t;/* Reihenfolge wichtig: erst Belohnung, dann aufräumen, Brett zuletzt – bricht es ab, holt auffuellen() alles nach */
  const H = (await helfer(st, n)).filter(h => h !== n && darf(h));
  if (H.length === 1) await belohnen(st, erf, n, H[0], seit);
  if (H.length) await st.set("x/vermda/" + n, JSON.stringify({ t: Date.now(), seit, H, ...(H.length === 1 ? { von: H[0] } : {}) }));
  await st.set("x/vermalt/" + n, String(Date.now()));
  await Promise.all((await alle(st, "x/verman/" + n + "/")).map(k => st.delete(k)));
  await raus(st, "x/vermisst", n); await raus(st, "x/verlassen", n);
  return true;
}
/* Fenster beim Rückkehrer: gesehen (nur ein Helfer) oder gewählt (mehrere) */
export async function gewaehlt(st, erf, n, von) {
  const k = "x/vermda/" + n, d = js(await st.get(k)); if (!d) return null;
  if (!d.von) { if (!d.H.includes(von)) return null; await belohnen(st, erf, n, von, d.seit || d.t); await st.delete(k); return von; }
  await st.delete(k); return d.von;
}
export async function annehmen(st, nm, n) {
  const B = await beide(st); if (n === nm || !B.some(x => x.n === n) || B.some(x => x.n === nm)) return { ok: false, grund: "weg" };
  const M = await meine(st, nm, B); if (M.includes(n)) return { ok: true, mein: M };
  if (M.length >= MAX_OFFEN) return { ok: false, grund: "voll", mein: M };
  if ((await alle(st, "x/verman/" + n + "/")).length >= MAX_HELFER) return { ok: false, grund: "besetzt", mein: M };
  await st.set("x/verman/" + n + "/" + nm, String(Date.now())); return { ok: true, mein: M.concat(n) };
}
export async function abgeben(st, nm, n) { await st.delete("x/verman/" + n + "/" + nm); return { ok: true, mein: await meine(st, nm) }; }
export async function meine(st, nm, B) { B = B || await beide(st); return (await Promise.all(B.map(async x => (await st.get("x/verman/" + x.n + "/" + nm)) ? x.n : null))).filter(Boolean); }
/* Brett auffüllen und aufräumen (aus stat.mjs, dort liegt „zuletzt da“ aller Bewohner). holeP lädt die Spielerliste nur, wenn etwas fehlt */
export async function auffuellen(st, erf, holeP, heute, tabu, darf) {
  for (const k of await alle(st, "x/vermda/")) { const d = js(await st.get(k)); if (d && !d.von && Date.now() - d.t > 3 * 864e5) await gewaehlt(st, erf, k.slice(9), d.H[0]); }
  for (const x of await beide(st)) if ((await alle(st, "x/tagda/" + x.n + "/")).some(k => k.split("/")[3] > x.l)) await rueckkehr(st, erf, x.n, darf);// Sicherheitsnetz: war schon wieder da, hängt aber noch am Brett
  let B = await brett(st); const alt = JSON.stringify(B); B = B.filter(x => darf(x.n));
  // 30.12. (Alex): jeden Tag kommt für einen Fall ohne Helfer jemand anderes dran – der am längsten hängt zuerst
  const still = []; if ((await st.get("x/vermtag")) !== heute) for (const x of B.filter(x => tagVon(x.t) < heute).sort((a, b) => a.t - b.t || (a.l < b.l ? -1 : 1))) if (!(await alle(st, "x/verman/" + x.n + "/")).length) { still.push(x); break; }
  if (still.length) await st.set("x/vermtag", heute);
  if (B.length < BRETT || still.length) {
    const P = await holeP(), M = new Map(P.map(p => [p.name.slice(1), p.letzter]));
    for (const x of B) if ((M.get(x.n) || "") > x.l) await rueckkehr(st, erf, x.n, darf);
    B = B.filter(x => !((M.get(x.n) || "") > x.l));
    const frisch = new Set(); await Promise.all((await alle(st, "x/vermalt/")).map(async k => { if (Date.now() - Number(await st.get(k)) < PAUSE) frisch.add(k.slice(10)); }));
    /* schon einmal ohne Erfolg getauscht: 60 Tage Pause, damit andere drankommen */
    const pause = new Set(); await Promise.all((await alle(st, "x/vermweg/")).map(async k => { if (Date.now() - Number(await st.get(k)) < 60 * 864e5) pause.add(k.slice(10)); else await st.delete(k); }));
    const da = n => darf(n) && !frisch.has(n) && !pause.has(n);
    B = nachruecken(B, P, heute, tabu, da);
    for (const x of still) {
      const i = B.findIndex(y => y.n === x.n); if (i < 0) continue;
      const neu = nachruecken(B, P, heute, tabu, da, B.length + 1)[B.length] || nachruecken(B, P, heute, tabu, n => darf(n) && !frisch.has(n), B.length + 1)[B.length];// alle schon einmal dran gewesen → von vorn
      if (!neu) continue;
      if ((await alle(st, "x/verman/" + x.n + "/")).length) continue;// gerade eben doch übernommen
      B.splice(i, 1); B.push(neu); pause.add(x.n); await st.set("x/vermweg/" + x.n, String(Date.now()));
    }
  }
  if (JSON.stringify(B) !== alt) await st.set("x/vermisst", JSON.stringify(B));
  // verlassene Hütten auffüllen: niemand vom Brett, sonst dieselbe Auswahl
  const vAlt = await verlassen(st), amBrett = new Set(B.map(x => x.n));
  let V = vAlt.filter(x => darf(x.n) && !amBrett.has(x.n));
  if (V.length < VERLASSEN) V = nachruecken(V, await holeP(), heute, new Set([...tabu, ...amBrett]), darf, VERLASSEN);
  if (JSON.stringify(V) !== JSON.stringify(vAlt)) await st.set("x/verlassen", JSON.stringify(V));
  return B;
}
