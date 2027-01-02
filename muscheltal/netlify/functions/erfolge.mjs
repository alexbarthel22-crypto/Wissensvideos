// Erfolge dauerhaft speichern: Wer einen Erfolg erzielt, hat ihn für immer auf seinem Muschelpass – auf jedem Gerät.
// Ein Eintrag je Erfolg: Schlüssel "e/<name>/<ERFOLG>/<zeitstempel>" (kein Überschreiben, keine Wettläufe).
import { getStore } from "@netlify/blobs";
import { BEWOHNER } from "../lib/bewohner.mjs";

// 15.12.: alle im Browser vergebenen Erfolge (wie ERF_CLIENT in muscheln.mjs) – sonst löscht der Abgleich sie wieder und sie kommen erneut
const ERLAUBT = new Set(["CARDIO", "PFAU", "GYMRAT1", "GYMRAT3", "GYMRAT5", "GYMRAT8", "GYMRAT10", "ANGEKOMMEN", "LUPE", "AUF", "UNTER", "CAPFUND", "JOBRADAR", "BEWERBER", "IDEENSCOUT", "SCOOT", "SCHOEPFER", "WAL", "SCHILD", "MOND", "NACHT", "FRUEH", "TIEFSEE", "TUER", "REGENGANG", "LEBKUCHEN", "SCHNAPS", "BRUCH", "FAULPELZ", "PIZZA", "COZY", "AHNEN", "WETTERLEUCHT", "DELFIN", "SCHMETTER", "TINTE"]);
const json = (d, s = 200) => new Response(JSON.stringify(d), { status: s, headers: { "content-type": "application/json", "cache-control": "no-store" } });

export default async (req) => {
  const store = getStore("erfolge");
  if (req.method === "GET") {
    const alle = {};
    let cursor;
    do {
      const r = await store.list({ prefix: "e/", cursor });
      for (const b of r.blobs) {
        const [, n, k, ts] = b.key.split("/"); if (!BEWOHNER.has(n) && n !== "echter.alex") continue;// 🔨 2.1.2027: Namen von Hütten im Bau nie öffentlich
        const m = (alle["@" + n] = alle["@" + n] || {});
        if (!m[k] || Number(ts) < m[k]) m[k] = Number(ts);
      }
      cursor = r.cursor;
    } while (cursor);
    return json({ erfolge: alle });
  }
  if (req.method !== "POST") return json({ fehler: "Methode" }, 405);
  let name = "", key = "", ts = 0;
  try { const d = await req.json(); name = String(d.name || "").trim().toLowerCase(); key = String(d.key || ""); ts = Number(d.ts) || 0; } catch (e) {}
  if (!/^@[a-z0-9._]{1,40}$/.test(name) || !ERLAUBT.has(key)) return json({ fehler: "Daten" }, 400);
  const jetzt = Date.now();
  if (!(ts >= 1 && ts <= jetzt)) ts = jetzt;
  const pre = "e/" + name.slice(1) + "/" + key + "/";
  const da = await store.list({ prefix: pre });
  if (da.blobs.length) return json({ ok: true, neu: false });
  await store.set(pre + ts, "1");
  try { await getStore({ name: "muscheln", consistency: "strong" }).set("x/bew/" + jetzt + "/" + name.slice(1) + "/0", "1"); } catch (e) {}// 📡 Live-Rangliste: Erfolge dieses Namens neu zählen
  return json({ ok: true, neu: true });
};

export const config = { path: "/api/erfolge" };
