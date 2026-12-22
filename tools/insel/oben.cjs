const { chromium } = require('playwright'); const fs = require('fs');
const L1 = '<span>Schreib <i>Zelt</i> = du bist dabei</span><span>Event in <i>0:48</i></span>', F1 = ['#e9a50c|1. Lara|Palast', '#8a97a8|2. Max|Villa', '#c0713a|3. Anna|Strandhaus'], L2 = '<span>Was zeigt Schiffen nachts den Weg?</span><span><i>0:21</i></span>', F2 = ['#e0457b|A|Leuchtturm', '#1c9c95|B|Möwe', '#7a55c7|C|Sandburg'];
const T = ['Mjüp-mjüp!', 'Yo, was geht, <i>Lara</i>? Schreib <i>Zelt</i> in den Chat, dann bist du safe dabei!', 'Okay, <i>Max</i> baut hier gerade komplett wild. Plus <i>tausend Aura</i> für die Hütte!'];
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); const h = fs.readFileSync('oben.html', 'utf8').replace('FONT', process.argv[2]);
const f = a => a.map(x => { const [c, n, u] = x.split('|'); return `<div style="background:${c}">${n}<small>${u}</small></div>`; }).join('');
const go = async (n, t, c, l, fa) => { fs.writeFileSync('t.html', h.replace('TEXT', t).replace('CAPPY', c ? `<img class=c src=${c}>` : '').replace('LEISTE', l).replace('FAHNEN', f(fa))); await p.goto('file://' + process.cwd() + '/t.html'); await p.evaluate(() => document.fonts.ready); await p.screenshot({ path: n, omitBackground: true }); };

for (let i = 0; i < T.length; i++) await go('tafel' + i + '.png', T[i], '', L1, F1); await b.close(); })();
