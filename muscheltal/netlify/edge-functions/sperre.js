// Sperre für muscheltal.de: Ohne Zugang sieht man nur „Bald verfügbar“ mit Link zum TikTok-Account.
// Mit dem Passwort (unten nur als SHA-256-Hash gespeichert) bekommt man ein Cookie und sieht die Seite normal.
// Zum Aufheben der Sperre: SPERRE = false setzen (oder den [[edge_functions]]-Eintrag in netlify.toml entfernen).
import { BEWOHNER, INSEL, SEIT } from "../lib/bewohner.mjs";
const SPERRE = true;
const PW_HASH = "89cc150be1d60cac7344f42747358384c8ffa851364ebf6af0b88eeec859fdb4";
const COOKIE = "mt_zugang";
const ACC = "muscheltal";

const sha = async (t) => [...new Uint8Array(await crypto.subtle.digest("SHA-256", new TextEncoder().encode(t)))].map((b) => b.toString(16).padStart(2, "0")).join("");
const gleich = (a, b) => { if (a.length !== b.length) return false; let d = 0; for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i); return d === 0; };

// 6.12.: Vorschau – Namen eingeben, eigene Hütte ansehen, Fortschritt bis zum Spielstart. Passwort-Feld versteckt (3× auf die Muschel tippen).
const ISL_NAME = { 0: "Haupt-Insel", 1: "Kokos-Küste", 99: "Sunken Pearl" };
const ZIEL = 1000, STUFEN = [[1000, "🎮 Das Spiel geht online"], [2000, "🏝️ Neue Insel"], [5000, "🏝️ Neue Insel"], [10000, "🏝️ Neue Insel"]];
const esc = (t) => String(t).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
const NAMEN = Object.keys(INSEL);
function suche(q) {
  const n = String(q || "").trim().toLowerCase().replace(/^@+/, "").slice(0, 40);
  if (!n) return null;
  const i = NAMEN.indexOf(n);
  if (i < 0) return { n, da: false };
  return { n, da: true, nr: i + 1, insel: ISL_NAME[INSEL[n]] || "Haupt-Insel", sp: INSEL[n] === 99, seit: SEIT[n] || "" };
}
const datum = (iso) => { const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(iso || ""); return m ? `${+m[3]}.${+m[2]}.${m[1]}` : ""; };
function huette(r) {
  let h = 0; for (const c of r.n) h = (h * 31 + c.charCodeAt(0)) >>> 0;
  const wand = ["#c98a4b", "#b97a3e", "#d39a5c", "#a96f3a"][h % 4], tuer = ["#e8467c", "#2fb3a0", "#3f7ad8", "#9b5de5", "#ff8a1e"][(h >> 3) % 5], dach = ["#e7b85a", "#d9a64a", "#f0c46a"][(h >> 6) % 3];
  const name = "@" + r.n, fs = name.length > 16 ? 15 : name.length > 12 ? 18 : 21;
  if (r.sp) return `<svg viewBox="0 0 260 230" class="hut" aria-hidden="true"><rect x="40" y="40" width="180" height="150" rx="14" fill="#f7cdb8" stroke="#3a2414" stroke-width="5"/><path d="M30 46 Q130 -10 230 46Z" fill="#e9a08a" stroke="#3a2414" stroke-width="5"/>
<g fill="#bfe8ff" stroke="#3a2414" stroke-width="4"><circle cx="85" cy="90" r="18"/><circle cx="130" cy="90" r="18"/><circle cx="175" cy="90" r="18"/></g><rect x="110" y="125" width="40" height="65" rx="18" fill="${tuer}" stroke="#3a2414" stroke-width="5"/>
<rect x="30" y="196" width="200" height="30" rx="10" fill="#fff8e7" stroke="#3a2414" stroke-width="4"/><text x="130" y="217" text-anchor="middle" font-size="${fs}" font-weight="900" fill="#2a1b12">${esc(name)}</text></svg>`;
  return `<svg viewBox="0 0 260 230" class="hut" aria-hidden="true">
<ellipse cx="130" cy="186" rx="105" ry="16" fill="rgba(0,0,0,.18)"/>
<g stroke="#3a2414" stroke-width="5"><line x1="62" y1="150" x2="62" y2="186"/><line x1="198" y1="150" x2="198" y2="186"/></g>
<rect x="52" y="92" width="156" height="72" rx="8" fill="${wand}" stroke="#3a2414" stroke-width="5"/>
<g stroke="rgba(58,36,20,.35)" stroke-width="3"><line x1="52" y1="112" x2="208" y2="112"/><line x1="52" y1="132" x2="208" y2="132"/><line x1="52" y1="152" x2="208" y2="152"/></g>
<rect x="111" y="112" width="38" height="52" rx="16" fill="${tuer}" stroke="#3a2414" stroke-width="5"/><circle cx="141" cy="140" r="3" fill="#ffd23f"/>
<rect x="68" y="112" width="30" height="26" rx="5" fill="#ffe9a0" stroke="#3a2414" stroke-width="4"/><rect x="162" y="112" width="30" height="26" rx="5" fill="#ffe9a0" stroke="#3a2414" stroke-width="4"/>
<path d="M24 100 L130 18 L236 100 Z" fill="${dach}" stroke="#3a2414" stroke-width="5" stroke-linejoin="round"/>
<g stroke="rgba(120,80,20,.45)" stroke-width="3"><path d="M60 90 L130 36"/><path d="M95 95 L130 40"/><path d="M165 95 L130 40"/><path d="M200 90 L130 36"/></g>
<g fill="#ff5aa8"><circle cx="70" cy="170" r="6"/><circle cx="190" cy="170" r="6"/></g><g fill="#3f9b45"><circle cx="60" cy="174" r="7"/><circle cx="200" cy="174" r="7"/></g>
<rect x="30" y="196" width="200" height="30" rx="10" fill="#fff8e7" stroke="#3a2414" stroke-width="4"/><text x="130" y="217" text-anchor="middle" font-size="${fs}" font-weight="900" fill="#2a1b12">${esc(name)}</text></svg>`;
}
function fortschritt() {
  const n = BEWOHNER.size, pr = Math.min(100, Math.round(n / ZIEL * 1000) / 10), fehlt = Math.max(0, ZIEL - n);
  return `<button type="button" class="fbtn" onclick="var e=document.getElementById('fs');e.hidden=!e.hidden">📈 Fortschritt: <b>${n.toLocaleString("de-DE")}</b> / ${ZIEL.toLocaleString("de-DE")} Bewohner</button>
<div class="bar"><i style="width:${pr}%"></i></div><div class="fz">Noch <b>${fehlt.toLocaleString("de-DE")}</b> Follower bis das Spiel online geht 🚀</div>
<div id="fs" hidden><ul class="st">${STUFEN.map(([z, t]) => `<li class="${n >= z ? "ok" : ""}"><span>${z.toLocaleString("de-DE")}</span>${t}${z > ZIEL ? " 🤫" : ""}</li>`).join("")}</ul><div class="fz">Jeder neue Follower von <b>@${ACC}</b> zieht ein und bringt uns näher ans Ziel.</div></div>`;
}
function seite(fehler, q) {
  const r = suche(q);
  const treffer = !r ? "" : r.da
    ? `<div class="erg"><div class="wohnt">🎉 Du wohnst schon in Muschel-Tal!</div>${huette(r)}<div class="chips"><span>🏝️ ${esc(r.insel)}</span><span>🪪 Einwohner Nr. ${r.nr}</span>${r.seit ? `<span>📅 seit ${datum(r.seit)}</span>` : ""}</div>
<div class="lock">🔒 Reingehen, erkunden und mitspielen kannst du, sobald das Spiel online geht.</div></div>`
    : `<div class="erg nein"><div class="wohnt">🏗️ @${esc(r.n)} wohnt hier noch nicht</div><p>Folge <b>@${ACC}</b> auf TikTok – dann wird deine Hütte mit deinem Namen gebaut! (Neue Bewohner ziehen nach ein paar Tagen ein.)</p><a class="btn" href="https://www.tiktok.com/@${ACC}" target="_blank" rel="noopener">➕ Jetzt folgen</a></div>`;
  return `<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Muschel-Tal – bald verfügbar</title><meta name="robots" content="noindex">
<style>
:root{--ink:#2a1b12;--sun:#ffd23f;--pink:#e8467c;--mint:#2fb3a0}
*{box-sizing:border-box}html,body{margin:0;min-height:100%}
body{font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--ink);background:radial-gradient(900px 600px at 50% 0%,#5fe0e8,transparent 60%),linear-gradient(160deg,#14b3c2,#07547a);min-height:100vh;display:flex;align-items:center;justify-content:center;padding:24px 16px}
.k{background:#fff8e7;border:4px solid var(--ink);border-radius:28px;box-shadow:0 8px 0 var(--ink);max-width:440px;width:100%;padding:24px 20px 20px;text-align:center}
.logo{font-size:60px;line-height:1;cursor:default;user-select:none;display:inline-block;animation:w 3s ease-in-out infinite}@keyframes w{50%{transform:rotate(-8deg) scale(1.06)}}
h1{margin:6px 0 2px;font-size:30px;font-weight:900;letter-spacing:.5px}.by{font-weight:800;color:#7a5a2b;margin:0 0 14px}
.bald{display:inline-block;background:var(--sun);border:3px solid var(--ink);border-radius:999px;padding:6px 16px;font-weight:900;font-size:18px;margin-bottom:12px}
p{font-size:15.5px;line-height:1.45;margin:0 0 14px}
.feat{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;margin:0 0 16px}.feat span{background:#fff;border:2px solid #e6d3a8;border-radius:999px;padding:4px 10px;font-weight:800;font-size:13px}
.suche{margin:4px 0 16px;padding:14px;border-radius:20px;background:#fff;border:3px dashed var(--pink)}
.suche b{display:block;margin-bottom:8px;font-size:16px}
form{display:flex;gap:8px}input{flex:1;min-width:0;font:inherit;font-size:16px;padding:10px 12px;border:2px solid var(--ink);border-radius:12px}
button{font:inherit;font-weight:900;font-size:15px;padding:10px 14px;border:2px solid var(--ink);border-radius:12px;background:var(--sun);cursor:pointer}
.erg{margin:14px 0 4px;padding:12px;border-radius:18px;background:linear-gradient(180deg,#c8f3ff,#9fd77a);border:3px solid var(--ink)}.erg.nein{background:#fff3d6}
.wohnt{font-weight:900;font-size:18px;margin-bottom:6px}.hut{width:100%;max-width:260px;display:block;margin:0 auto}
.chips{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;margin-top:8px}.chips span{background:#fff8e7;border:2px solid var(--ink);border-radius:999px;padding:4px 10px;font-weight:800;font-size:13px}
.lock{margin-top:10px;font-weight:800;font-size:13.5px;background:rgba(255,255,255,.75);border-radius:12px;padding:8px}
.btn{display:inline-block;background:var(--pink);color:#fff;text-decoration:none;font-weight:900;font-size:17px;border:3px solid var(--ink);border-radius:999px;padding:11px 20px;box-shadow:0 4px 0 var(--ink)}
.fbtn{width:100%;background:var(--mint);color:#fff;border:3px solid var(--ink);border-radius:16px;box-shadow:0 4px 0 var(--ink);padding:12px;font-size:16px;margin-top:6px}
.bar{height:16px;margin:10px 0 6px;background:#eadbc0;border:2px solid var(--ink);border-radius:999px;overflow:hidden}.bar i{display:block;height:100%;background:linear-gradient(90deg,#7ed957,#2fb3a0)}
.fz{font-size:13.5px;font-weight:700;color:#5a4a3a;margin-bottom:12px}
.st{list-style:none;padding:0;margin:6px 0 10px;text-align:left}.st li{display:flex;gap:10px;align-items:center;padding:7px 10px;border-radius:12px;background:#fff;border:2px solid #e6d3a8;margin-bottom:6px;font-weight:800;font-size:14px}.st li span{min-width:62px;font-weight:900}.st li.ok{background:#e4f8d8;border-color:#7ed957}
#pw{margin-top:14px}.f{color:#c0392b;font-weight:800;margin-top:8px}
</style></head><body><main class="k">
<div class="logo" id="lg">🐚</div><h1>MUSCHEL-TAL</h1><div class="by">by @${ACC}</div>
<div class="bald">✨ Bald geht's los</div>
<p>Ein <b>interaktives Community-Spiel</b> im Browser – jeder Follower von <b>@${ACC}</b> bekommt eine eigene Hütte mit seinem Namen. Und alles wird auf TikTok gestaltet: <b>ihr bestimmt</b>, was gebaut wird.</p>
<div class="feat"><span>🏝️ Inseln erkunden</span><span>🎣 Angeln</span><span>🧁 Backen</span><span>🎮 Minispiele</span><span>🌦️ echtes Wetter</span><span>🤫 viele Geheimnisse</span></div>
<div class="suche"><b>🔎 Wohnst du schon hier? Schau dir deine Hütte an:</b>
<form method="get" action="/"><input name="n" placeholder="Dein TikTok-Name" value="${r ? esc(r.n) : ""}" autocomplete="off" autocapitalize="none" spellcheck="false" maxlength="41" required><button type="submit">Ansehen</button></form>${treffer}</div>
${fortschritt()}
<a class="btn" href="https://www.tiktok.com/@${ACC}" target="_blank" rel="noopener">➕ @${ACC} auf TikTok folgen</a>
<div id="pw"${fehler ? "" : " hidden"}><form method="post" action="/zugang"><input type="password" name="pw" placeholder="Passwort" autocomplete="current-password" required><button type="submit">→</button></form>${fehler ? '<div class="f">Falsches Passwort</div>' : ""}</div>
<script>(function(){var n=0,t=0,l=document.getElementById('lg');l.addEventListener('click',function(){var j=Date.now();n=j-t<800?n+1:1;t=j;if(n>=3)document.getElementById('pw').hidden=false;});})();</script>
</main></body></html>`;
}
const html = (body, status = 200, extra = {}) => new Response(body, { status, headers: { "content-type": "text/html; charset=utf-8", "cache-control": "no-store", ...extra } });

export default async (req, context) => {
  if (!SPERRE) return context.next();
  const token = await sha(PW_HASH + ":zugang");
  const url = new URL(req.url);
  if (url.pathname === "/zugang" && req.method === "POST") {
    let pw = "";
    try { pw = String((await req.formData()).get("pw") || ""); } catch (e) {}
    if (gleich(await sha(pw), PW_HASH))
      return new Response(null, { status: 303, headers: { location: "/", "cache-control": "no-store", "set-cookie": `${COOKIE}=${token}; Path=/; Max-Age=31536000; HttpOnly; Secure; SameSite=Lax` } });
    return html(seite(true), 401);
  }
  const m = (req.headers.get("cookie") || "").match(new RegExp("(?:^|;\\s*)" + COOKIE + "=([0-9a-f]{64})"));
  if (m && gleich(m[1], token)) {
    const r = await context.next();
    const h = new Headers(r.headers);
    // Programmcode (app.<hash>.js, Name ändert sich bei jeder Änderung) und Musik dürfen im Browser bleiben – sonst lädt jeder Besuch alles neu
    if (/^\/app\.[0-9a-f]+\.js$/.test(url.pathname)) h.set("cache-control", "private, max-age=31536000, immutable");
    else if (url.pathname.startsWith("/musik/")) h.set("cache-control", "private, max-age=604800");
    else h.set("cache-control", "private, no-store");
    return new Response(r.body, { status: r.status, statusText: r.statusText, headers: h });
  }
  if (url.pathname === "/api/live") return context.next();
  if (url.pathname === "/api/stripe") return context.next();// Stripe meldet Zahlungen (signiert, eigener geheimer Schlüssel)// Live-Overlay meldet Zuschauer (eigener geheimer Schlüssel)
  if (url.pathname.startsWith("/api/") || url.pathname.startsWith("/.netlify/")) return new Response(JSON.stringify({ fehler: "Gesperrt" }), { status: 403, headers: { "content-type": "application/json", "cache-control": "no-store" } });
  return html(seite(false, url.searchParams.get("n")));
};

export const config = { path: "/*" };
