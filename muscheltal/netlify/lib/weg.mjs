// 📱 27.12.: Balken „Unser Weg zur eigenen App“ – nach außen geht nur der gerundete Prozentwert, nie ein Betrag.
// Quelle: bestätigte Stripe-Zahlungen (x/euro/…) und freiwillige Unterstützung (x/unterst/…), abzüglich Erstattungen; höchstens alle 10 Min. neu gerechnet
const ZIEL = 5000, START = 598;// Cent; START = Stand vom 27.12.2026, darunter fällt der Balken nie
export async function wegProzent(store) {
  const js = t => { try { return JSON.parse(t || "null"); } catch (e) { return null; } };
  try {
    const c = js(await store.get("x/weg")); if (c && Date.now() - c.t < 6e5) return c.p;
    let sum = 0;
    for (const prefix of ["x/euro/", "x/unterst/"]) {
      const K = []; let cursor; do { const r = await store.list({ prefix, cursor }); K.push(...r.blobs.map(b => b.key)); cursor = r.cursor; } while (cursor);
      for (let i = 0; i < K.length; i += 50) for (const v of (await Promise.all(K.slice(i, i + 50).map(k => store.get(k)))).map(js)) {
        if (!v || v.nm === "test.muschel" || v.von === "test.muschel" || (v.sid && String(v.sid).startsWith("cs_test_"))) continue;
        sum += Math.max(0, (Number(v.cent) || 0) - (Number(v.zur) || 0));
      }
    }
    const p = Math.min(100, Math.max(1, Math.round(Math.max(START, sum) / ZIEL * 100)));
    await store.set("x/weg", JSON.stringify({ p, t: Date.now() })); return p;
  } catch (e) { return undefined; }
}
