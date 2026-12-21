// node render.cjs → profilbild.png (1080) + vorschau_kreis.png
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1080}});
await p.goto('file://'+__dirname+'/profil.html');await p.waitForTimeout(400);await p.screenshot({path:__dirname+'/profilbild.png'});const q=await b.newPage({viewport:{width:1080,height:1080}});await q.goto('file://'+__dirname+'/profil_ohne_text.html');await q.waitForTimeout(400);await q.screenshot({path:__dirname+'/profilbild_ohne_text.png'});await b.close();})();
