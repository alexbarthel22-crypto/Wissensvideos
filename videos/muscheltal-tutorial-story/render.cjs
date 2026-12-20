// node render.cjs  → folien/NN.png (1080x1920), prüft Überlauf
const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const f of fs.readdirSync(__dirname+'/folien').filter(f=>f.endsWith('.html')).sort()){await p.goto('file://'+__dirname+'/folien/'+f);await p.waitForTimeout(400);
const bad=await p.evaluate(()=>[...document.querySelectorAll('.t,.s,.ch span,.nx span,.bd span,.ph')].map(e=>{const r=e.getBoundingClientRect();return (r.left<40||r.right>1040||r.bottom>1700||e.scrollWidth>e.clientWidth+1)?e.className+':'+Math.round(r.left)+','+Math.round(r.right)+','+Math.round(r.top)+'-'+Math.round(r.bottom):null}).filter(Boolean));
const tb=await p.evaluate(()=>{const t=document.querySelector('.t').getBoundingClientRect(),s=document.querySelector('.s').getBoundingClientRect(),ph=document.querySelector('.ph,.ch,.big').getBoundingClientRect();return [Math.round(t.bottom),Math.round(s.top),Math.round(s.bottom),Math.round(ph.top)]});
console.log(f,JSON.stringify(tb),bad.join(' '));await p.screenshot({path:__dirname+'/folien/'+f.replace('.html','.png')});}await b.close();})();
