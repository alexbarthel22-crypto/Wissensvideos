const { chromium } = require('playwright'); const fs = require('fs'); const { execSync } = require('child_process');
(async () => { const [J, F, W] = JSON.parse(execSync(`python3 -c "import setzen,json;print(json.dumps([setzen.J,setzen.FEST,setzen.BEW]))"`).toString());
const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const med = a => a.sort((x, y) => x - y)[a.length >> 1].toFixed(1);
const p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); p.on('pageerror', e => console.log(e.message)); await p.goto('http://localhost:8790/?vorschau&zeit=12:00'); await p.waitForTimeout(4000);
const alt = await p.evaluate(async () => { window.requestAnimationFrame = () => 0; await new Promise(r => setTimeout(r, 300)); const a = [], js = []; let t = performance.now() + 1000; for (let i = 0; i < 110; i++) { t += 40; const s = performance.now(); bild(t); const m = performance.now(); C.getContext('2d').getImageData(0, 0, 1, 1); if (i > 30) { a.push(performance.now() - s); js.push(m - s); } } return [a, js, cam.z]; });
console.log('heute  gesamt', med(alt[0]), 'ms  nur Programm', med(alt[1]), 'ms  Zoom', alt[2]);
await p.close(); const q = await b.newPage({ viewport: { width: 1080, height: 1920 } }); q.on('pageerror', e => console.log(e.message)); await q.goto('http://localhost:8791/probe2.html'); await q.evaluate(([J, F, W]) => los(J, F, W), [J, F, W]);
const neu = await q.evaluate(() => { const a = [], js = []; for (let i = 0; i < 110; i++) { const s = performance.now(); frame(i * .04); const m = performance.now(); X.getImageData(0, 0, 1, 1); if (i > 30) { a.push(performance.now() - s); js.push(m - s); } } return [a, js]; });
console.log('neu    gesamt', med(neu[0]), 'ms  nur Programm', med(neu[1]), 'ms'); await b.close(); })();
