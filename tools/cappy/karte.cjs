const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); p.on('pageerror', e => console.log(e.message));
await p.goto('http://localhost:8790/?vorschau&zeit=12:00'); await p.waitForTimeout(2500);
await p.evaluate(() => { const alt = window.ereignis; window.ereignis = e => { if (e.typ !== 'zustand') return; e.s.test = false; e.s.shelly = false; alt(e); }; S.test = false; untertitel.text = ''; banner.length = 0; window.kopf = () => 700; window.overlay = () => {}; window.shellyZeichnen = () => {}; });
await p.waitForTimeout(9000); await p.screenshot({ path: 'karte.jpg', type: 'jpeg', quality: 92 }); await b.close(); })();
