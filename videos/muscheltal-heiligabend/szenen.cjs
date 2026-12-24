/* Szenen aus dem Spiel als Bilder für die Christbaumkugeln (Server auf Port 8765 nötig) */
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:900,height:900}});p.on('pageerror',e=>console.log('ERR',e.message.slice(0,120)));
await p.addInitScript(()=>{for(const k of['mt-willkommen','mt-coach-w','mt-coach-k'])localStorage.setItem(k,'1');});await p.route('**/api/**',r=>r.fulfill({json:{ok:false}}));
await p.goto('http://localhost:8765/?advent&wetter=schnee&zeit='+(process.argv[3]||'nacht'));await p.waitForTimeout(3500);

const P=await p.evaluate(()=>{window.LBL=0;try{labels=()=>{};}catch(e){}window.requestAnimationFrame=()=>0;const w=wbz=>wbz;return{advent:[ADV.x,ADV.y-22*ADV.K,ADV.K*150],perl:[GP.X,GP.Y-30,300],palast:[0,-30,170],kokos:[ISL[1].x,ISL[1].y,260],isl:ISL.map(v=>[v.i,v.x,v.y,v.open]),S};});console.log(JSON.stringify(P).slice(0,900));
const Z=JSON.parse(process.argv[2]||'{}');for(const [n,q] of Object.entries({...P,...Z})){if(!Array.isArray(q)||n==='isl')continue;const d=await p.evaluate(([x,y,w])=>{cam.x=x;cam.y=y;cam.z=900/w;for(let i=0;i<8;i++)draw(performance.now());return ctx.canvas.toDataURL('image/jpeg',.9);},q);fs.writeFileSync(__dirname+'/s_'+(process.argv[3]||'nacht')+'_'+n+'.jpg',Buffer.from(d.split(',')[1],'base64'));}
await b.close();})();
