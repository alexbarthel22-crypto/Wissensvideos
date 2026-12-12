// 🔒 Statistik der Sperrseite (6.12.): Aufrufe und Namenssuchen auf der Vorschau-Seite.
// Die Edge-Funktion sperre.js meldet jeden Seitenaufruf und jede Suche (mit Kennung, nur sie kennt den Schlüssel).
// Gespeichert: Zeit, Art, gesuchter Name + gefunden ja/nein, Quelle (nur Domain) und eine tägliche Besucher-Kennung
// (Hash aus IP + Gerät + Tag, nicht umkehrbar, keine IP gespeichert). Auswertung nur mit dem Statistik-Passwort.
import { getStore } from "@netlify/blobs";
const TOK_HASH = "6b7efa8ab1f31004bf2661ac6a1db97ab51fb067bfc574d508afb6935246ba02";
const PW_HASH = "e227d80e4bfb21510b4165198616f10483652d45a3b6c32872dedeab805994a5";
const TZ = "Europe/Berlin";
const tag = (t = Date.now()) => new Intl.DateTimeFormat("sv-SE", { timeZone: TZ }).format(new Date(t));
const json = (d, s = 200) => new Response(JSON.stringify(d), { status: s, headers: { "content-type": "application/json", "cache-control": "no-store" } });
const sha = async (t) => [...new Uint8Array(await crypto.subtle.digest("SHA-256", new TextEncoder().encode(t)))].map(b => b.toString(16).padStart(2, "0")).join("");
async function liste(store, prefix) { const out = []; let cursor; do { const r = await store.list({ prefix, cursor }); out.push(...r.blobs.map(b => b.key)); cursor = r.cursor; } while (cursor); return out; }
export default async (req) => {
  const store = getStore({ name: "sperrstat", consistency: "strong" });
  if (!(await store.get("x/reset-1"))) { await store.set("x/reset-1", String(Date.now())); for (const k of await liste(store, "sp/")) await store.delete(k); }// 12.12.: einmal zurücksetzen (mit der Statistik)
  if (req.method === "POST") {
    if ((await sha(req.headers.get("x-sp") || "")) !== TOK_HASH) return json({ fehler: "nein" }, 403);
    let d = {}; try { d = await req.json(); } catch (e) {}
    const art = d.art === "suche" ? "suche" : "besuch", n = String(d.n || "").toLowerCase().replace(/[^a-z0-9._]/g, "").slice(0, 40);
    const e = { t: Date.now(), art, b: String(d.b || "").replace(/[^0-9a-f]/g, "").slice(0, 16), q: String(d.q || "").replace(/[^a-z0-9.\-]/gi, "").slice(0, 60) };
    if (art === "suche") { e.n = n; e.da = !!d.da; }
    await store.set("sp/" + tag() + "/" + e.t + "-" + Math.random().toString(36).slice(2, 8), JSON.stringify(e));
    return json({ ok: true });
  }
  if ((await sha(req.headers.get("x-pw") || "")) !== PW_HASH && (req.headers.get("x-tok") || "") !== (await sha(PW_HASH + ":merken"))) return json({ fehler: "Passwort" }, 403);// 10.12.: gemerkter Schlüssel (angemeldet bleiben)
  const tage = Math.max(1, Math.min(90, Number(new URL(req.url).searchParams.get("tage")) || 14));
  const T = []; for (let i = tage - 1; i >= 0; i--) T.push(tag(Date.now() - i * 864e5));
  const E = [];
  for (const t of T) { const K = await liste(store, "sp/" + t + "/"); const V = await Promise.all(K.map(k => store.get(k).then(v => { try { return JSON.parse(v); } catch (e) { return null; } }))); E.push(...V.filter(Boolean)); }
  const proTag = T.map(t => { const L = E.filter(e => tag(e.t) === t); const B = L.filter(e => e.art === "besuch"), S = L.filter(e => e.art === "suche");
    return { tag: t, aufrufe: L.length, besucher: new Set(L.map(e => e.b)).size, suchen: S.length, gefunden: S.filter(e => e.da).length, sucher: new Set(S.map(e => e.b)).size }; });
  const S = E.filter(e => e.art === "suche"), B = E.filter(e => e.art === "besuch");
  const quellen = {}; for (const e of E) { const q = e.q || "direkt"; quellen[q] = (quellen[q] || 0) + 1; }
  const ohne = new Set(E.map(e => e.b)); for (const e of S) ohne.delete(e.b);
  return json({ ok: true, tage: proTag, gesamt: { aufrufe: E.length, besucher: new Set(E.map(e => e.b)).size, suchen: S.length, gefunden: S.filter(e => e.da).length, nurAngesehen: ohne.size },
    quellen, suchen: S.sort((a, b) => b.t - a.t).slice(0, 300).map(e => ({ t: e.t, n: e.n, da: e.da })) });
};
export const config = { path: "/api/sperrstat" };
