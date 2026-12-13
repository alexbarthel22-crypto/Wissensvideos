// node render.cjs <design> [ausgabe.png] [news-datei.js]  – rendert vorlage.html mit news.js als Story-Bild 1080×1920
const {chromium}=require('playwright');const path=require('path');const d=process.argv[2]||'2',out=process.argv[3]||`news_d${d}.png`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.join(__dirname,'vorlage.html')+'?d='+d+(process.argv[4]?'&n='+process.argv[4]:''));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
await p.screenshot({path:out.replace(/\.jpg$/,'.png')});await b.close();})();
