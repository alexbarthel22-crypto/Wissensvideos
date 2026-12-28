// Sperre für muscheltal.de: Ohne Zugang sieht man nur „Bald verfügbar“ mit Link zum TikTok-Account.
// Mit dem Passwort (unten nur als SHA-256-Hash gespeichert) bekommt man ein Cookie und sieht die Seite normal.
// Zum Aufheben der Sperre: SPERRE = false setzen (oder den [[edge_functions]]-Eintrag in netlify.toml entfernen).
import { BEWOHNER, INSEL, SEIT } from "../lib/bewohner.mjs";
const SPERRE = true;
const SPERRE_ENDE = Date.parse("2026-12-20T14:59:00+01:00");// ab hier öffnet sich die Seite von selbst (pro Anfrage geprüft)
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
  return `<div class="ziel"><div class="zk">🎯 ZIEL</div><div class="zz"><b>${n.toLocaleString("de-DE")}</b> / ${ZIEL.toLocaleString("de-DE")} Bewohner</div>
<div class="bar"><i style="width:${pr}%"></i><span>${Math.floor(pr)} %</span></div>
<div class="zt">${fehlt ? `🔓 Bei <b>1.000</b> wird das Spiel <b>freigeschaltet</b>!<br><small>Noch ${fehlt.toLocaleString("de-DE")} – hol deine Freunde dazu!</small>` : `🎉 <b>Ziel erreicht!</b> Spielstart: <b>Sonntag, 20.12. um 15 Uhr</b>`}</div></div>`;
}
function seite(fehler, q) {
  const r = suche(q);
  const treffer = !r ? "" : r.da
    ? `<div class="erg"><div class="wohnt">🎉 Du wohnst schon in Muschel-Tal!</div>${huette(r)}<div class="chips"><span>🏝️ ${esc(r.insel)}</span><span>🪪 Einwohner Nr. ${r.nr}</span>${r.seit ? `<span>📅 seit ${datum(r.seit)}</span>` : ""}</div>
<div class="lock">🔒 Mitspielen ab Sonntag, 20.12. um 15 Uhr!</div></div>`
    : `<div class="erg nein"><div class="wohnt">🏗️ @${esc(r.n)} wohnt hier noch nicht</div><p>Folge <span style="font-weight:900">@${ACC}</span> – dann bekommst du deine Hütte.</p></div>`;
  return `<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Muschel-Tal – Spielstart 20.12. um 15 Uhr</title><meta name="robots" content="noindex">
<style>
:root{--ink:#2a1b12;--sun:#ffd23f;--pink:#e8467c;--mint:#2fb3a0;--sky:#5fe8ff}
*{box-sizing:border-box}html,body{margin:0;min-height:100%}
body{font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--ink);min-height:100vh;display:flex;align-items:center;justify-content:center;padding:28px 16px 90px;position:relative;overflow-x:hidden;
 background:radial-gradient(600px 400px at 85% 8%,rgba(255,236,150,.85),transparent 60%),radial-gradient(700px 500px at 10% 0%,rgba(255,140,190,.45),transparent 60%),linear-gradient(180deg,#7fe6f0 0%,#25b9cf 38%,#0a7fa6 70%,#065478 100%)}
.sonne{position:fixed;right:-40px;top:-40px;width:200px;height:200px;border-radius:50%;background:radial-gradient(circle,#fff6c0,#ffd23f 55%,rgba(255,210,63,0) 72%);animation:p 4s ease-in-out infinite}@keyframes p{50%{transform:scale(1.08)}}
.welle{position:fixed;left:0;right:0;bottom:0;height:120px;pointer-events:none}
.bl{position:fixed;bottom:-30px;border-radius:50%;border:3px solid rgba(255,255,255,.55);background:radial-gradient(circle at 35% 35%,rgba(255,255,255,.5),rgba(255,255,255,.05) 60%);animation:auf linear infinite}@keyframes auf{to{transform:translateY(-110vh)}}
.k{position:relative;z-index:1;background:#fff8e7;border:4px solid var(--ink);border-radius:30px;box-shadow:0 10px 0 var(--ink),0 30px 60px rgba(0,40,70,.35);max-width:440px;width:100%;overflow:hidden;text-align:center}
.kopf{padding:22px 20px 16px;background:linear-gradient(135deg,#ff7ab6,#ffb86b 55%,#ffd23f);border-bottom:4px solid var(--ink);position:relative}
.kopf::after{content:"";position:absolute;inset:0;background:radial-gradient(circle at 20% 30%,rgba(255,255,255,.35) 0 6px,transparent 7px) 0 0/46px 46px;opacity:.5}
.logo{font-size:58px;line-height:1;cursor:default;user-select:none;display:inline-block;animation:w 3s ease-in-out infinite;filter:drop-shadow(0 4px 0 rgba(0,0,0,.2));position:relative;z-index:1}@keyframes w{50%{transform:rotate(-8deg) scale(1.06)}}
h1{margin:6px 0 2px;font-size:32px;font-weight:900;letter-spacing:.5px;color:#fff;-webkit-text-stroke:2px var(--ink);paint-order:stroke fill;text-shadow:0 4px 0 var(--ink);position:relative;z-index:1}
.by{font-weight:800;color:#5a2a10;position:relative;z-index:1}
.inhalt{padding:18px 18px 20px}
.bald{display:inline-block;background:var(--sun);border:3px solid var(--ink);border-radius:999px;padding:5px 16px;font-weight:900;font-size:17px;margin:-34px 0 14px;position:relative;z-index:2;box-shadow:0 3px 0 var(--ink)}
p{font-size:15.5px;line-height:1.45;margin:0 0 10px}
.suche{margin:0 0 16px;padding:16px 14px;border-radius:22px;background:linear-gradient(180deg,#e8fbff,#fff);border:3px solid var(--sky);box-shadow:0 0 0 4px rgba(95,232,255,.25)}
.suche b{display:block;margin-bottom:10px;font-size:22px}
form{display:flex;gap:8px}input{flex:1;min-width:0;font:inherit;font-size:16px;padding:11px 12px;border:2px solid var(--ink);border-radius:14px;background:#fff}
button{font:inherit;font-weight:900;font-size:15px;padding:11px 14px;border:2px solid var(--ink);border-radius:14px;background:var(--pink);color:#fff;cursor:pointer;box-shadow:0 3px 0 var(--ink)}
.erg{margin:14px 0 2px;padding:12px;border-radius:18px;background:linear-gradient(180deg,#c8f3ff,#9fd77a);border:3px solid var(--ink)}.erg.nein{background:#fff3d6}
.wohnt{font-weight:900;font-size:18px;margin-bottom:6px}.hut{width:100%;max-width:250px;display:block;margin:0 auto}
.chips{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;margin-top:8px}.chips span{background:#fff8e7;border:2px solid var(--ink);border-radius:999px;padding:4px 10px;font-weight:800;font-size:13px}
.lock{margin-top:10px;font-weight:800;font-size:13.5px;background:rgba(255,255,255,.8);border-radius:12px;padding:8px}
.ziel{margin:0 0 16px;padding:14px;border-radius:22px;background:linear-gradient(135deg,#2a1b5a,#5b2d8f);color:#fff;border:3px solid var(--ink);box-shadow:0 4px 0 var(--ink)}
.zk{display:inline-block;background:var(--sun);color:var(--ink);border-radius:999px;padding:2px 12px;font-weight:900;font-size:13px;letter-spacing:.1em}
.zz{font-weight:900;font-size:22px;margin:8px 0}.zz b{color:var(--sun);font-size:28px}
.bar{position:relative;height:22px;background:rgba(255,255,255,.18);border:2px solid #fff;border-radius:999px;overflow:hidden}.bar i{position:absolute;left:0;top:0;bottom:0;background:linear-gradient(90deg,#7ed957,#2fb3a0,#5fe8ff);border-radius:999px;box-shadow:0 0 14px rgba(126,217,87,.8)}
.bar span{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:13px;color:#fff;text-shadow:0 1px 2px rgba(0,0,0,.6)}
.zt{margin-top:10px;font-weight:800;font-size:15px}.zt b{color:var(--sun)}.zt small{font-weight:700;opacity:.85}
.start{margin:-34px 0 16px;position:relative;z-index:2;padding:16px 14px 14px;border-radius:24px;background:linear-gradient(135deg,#2a1b5a,#5b2d8f);color:#fff;border:3px solid var(--ink);box-shadow:0 5px 0 var(--ink)}
.sk{display:inline-block;background:var(--sun);color:var(--ink);border:2px solid var(--ink);border-radius:999px;padding:3px 14px;font-weight:900;font-size:14px;letter-spacing:.12em}
.sd{margin-top:8px;font-weight:900;font-size:34px;line-height:1.05;color:var(--sun);text-shadow:0 3px 0 rgba(0,0,0,.35)}
.su{font-weight:900;font-size:26px;margin-top:2px}
.cd{margin-top:10px;font-weight:800;font-size:15px;background:rgba(255,255,255,.14);border-radius:12px;padding:7px 10px}
.btn{display:inline-block;background:var(--pink);color:#fff;text-decoration:none;font-weight:900;font-size:17px;border:3px solid var(--ink);border-radius:999px;padding:11px 20px;box-shadow:0 4px 0 var(--ink)}
#pw{margin-top:22px;padding-top:14px;border-top:2px dashed rgba(0,0,0,.15)}.pwl{font-size:13px;font-weight:800;opacity:.7;margin-bottom:6px}#pw button{background:var(--sun);color:var(--ink)}.f{color:#c0392b;font-weight:800;margin-top:8px}
</style></head><body><div class="sonne"></div>${[[8,34,9],[22,22,12],[47,30,7],[71,18,11],[88,40,8]].map(([x,w,d],i)=>`<div class="bl" style="left:${x}%;width:${w}px;height:${w}px;animation-duration:${d}s;animation-delay:-${i*1.7}s"></div>`).join("")}
<svg class="welle" viewBox="0 0 1200 120" preserveAspectRatio="none"><path d="M0 60 Q150 20 300 60 T600 60 T900 60 T1200 60 V120 H0Z" fill="rgba(255,255,255,.18)"/><path d="M0 85 Q150 50 300 85 T600 85 T900 85 T1200 85 V120 H0Z" fill="#f3dca0"/></svg>
<main class="k"><div class="kopf"><div class="logo" id="lg">🐚</div><h1>MUSCHEL-TAL</h1><div class="by">by @${ACC}</div></div>
<div class="inhalt"><div class="start"><div class="sk">🎮 SPIELSTART</div><div class="sd">Sonntag, 20.12.</div><div class="su">um 15:00 Uhr</div><div class="cd" id="cd">⏳ Bald geht's los!</div></div>
<div class="suche"><b>🔎 Finde deine Hütte</b>
<form method="get" action="/"><input name="n" placeholder="Dein TikTok-Name" value="${r ? esc(r.n) : ""}" autocomplete="off" autocapitalize="none" spellcheck="false" maxlength="41" required><button type="submit">Suchen</button></form>${treffer}</div>
${fortschritt()}
<a class="btn" href="https://www.tiktok.com/@${ACC}" target="_blank" rel="noopener">➕ @${ACC} auf TikTok folgen</a>
<div id="pw"><div class="pwl">🔑 Zugang mit Passwort</div><form method="post" action="/zugang"><input type="password" name="pw" placeholder="Passwort" autocomplete="current-password" required><button type="submit">→</button></form>${fehler ? '<div class="f">Falsches Passwort</div>' : ""}</div>
</div>
</main><script>(function(){var z=Date.parse("2026-12-20T14:59:00+01:00"),e=document.getElementById("cd");function f(){var m=Math.max(0,Math.floor((z-Date.now())/60000));if(!m){e.textContent="🎉 Jetzt geht's los!";return;}var d=Math.floor(m/1440),h=Math.floor(m%1440/60),n=m%60;e.textContent="⏳ Noch "+(d?d+(d==1?" Tag ":" Tage "):"")+h+" Std. "+n+" Min.";}f();setInterval(f,30000);})();</script></body></html>`;
}
const html = (body, status = 200, extra = {}) => new Response(body, { status, headers: { "content-type": "text/html; charset=utf-8", "cache-control": "no-store", ...extra } });

export default async (req, context) => {
  if (!SPERRE || Date.now() >= SPERRE_ENDE) return context.next();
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
    if (url.searchParams.has("vorschau")) return html(seite(false, url.searchParams.get("n")).replace('<form method="get" action="/">', '<form method="get" action="/"><input type="hidden" name="vorschau" value="1">'));// 6.12.: Betreiber sieht die Sperrseite (ohne Zählung)
    const r = await context.next();
    const h = new Headers(r.headers);
    // Programmcode (app.<hash>.js, Name ändert sich bei jeder Änderung) und Musik dürfen im Browser bleiben – sonst lädt jeder Besuch alles neu
    if (/^\/app\.(?:p2\.|pk\.)?[0-9a-f]+\.js$/.test(url.pathname)) h.set("cache-control", "private, max-age=31536000, immutable");
    else if (url.pathname.startsWith("/musik/")) h.set("cache-control", "private, max-age=604800");
    else h.set("cache-control", "private, no-store");
    return new Response(r.body, { status: r.status, statusText: r.statusText, headers: h });
  }
  if (url.pathname === "/api/live") return context.next();
  if (url.pathname === "/api/sperrstat" && req.method === "POST") return context.next();// nur mit Kennung (siehe melden)
  if (url.pathname === "/api/stripe") return context.next();// Stripe meldet Zahlungen (signiert, eigener geheimer Schlüssel)// Live-Overlay meldet Zuschauer (eigener geheimer Schlüssel)
  if (url.pathname.startsWith("/api/") || url.pathname.startsWith("/.netlify/")) return new Response(JSON.stringify({ fehler: "Gesperrt" }), { status: 403, headers: { "content-type": "application/json", "cache-control": "no-store" } });
  const q = url.searchParams.get("n");
  if (req.method === "GET" && (req.headers.get("accept") || "").includes("text/html")) melden(req, context, url, q);
  return html(seite(false, q));
};
// 6.12.: Aufrufe und Suchen der Sperrseite für die Statistik melden (ohne IP – nur Tages-Hash; Bots ausgenommen)
function melden(req, context, url, q) {
  try {
    const ua = req.headers.get("user-agent") || "";
    if (/bot|crawl|spider|preview|facebookexternalhit|slurp|headless|lighthouse/i.test(ua)) return;
    const p = (async () => {
      const tag = new Date().toISOString().slice(0, 10), b = (await sha((context.ip || "") + "|" + ua + "|" + tag + "|" + PW_HASH)).slice(0, 16);
      let qu = ""; try { const r = req.headers.get("referer"); if (r) { const h = new URL(r).hostname.replace(/^www\./, ""); if (h !== url.hostname) qu = h; } } catch (e) {}
      const r = q ? suche(q) : null, body = r ? { art: "suche", n: r.n, da: r.da, b, q: qu } : { art: "besuch", b, q: qu };
      await fetch(url.origin + "/api/sperrstat", { method: "POST", headers: { "content-type": "application/json", "x-sp": await sha(PW_HASH + ":sperrstat") }, body: JSON.stringify(body) });
    })().catch(() => {});
    if (context.waitUntil) context.waitUntil(p);
  } catch (e) {}
}

export const config = { path: "/*" };
