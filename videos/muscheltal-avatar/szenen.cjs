/* Figuren und Läden direkt aus dem Spiel (Server auf Port 8765 mit muscheltal/site nötig) */
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:940,height:1200}});p.on('pageerror',e=>console.log('ERR',e.message.slice(0,150)));
await p.addInitScript(()=>{for(const k of['mt-willkommen','mt-coach-w','mt-coach-k'])localStorage.setItem(k,'1');});await p.route('**/api/**',r=>r.fulfill({json:{ok:false}}));
await p.goto('http://localhost:8765/?noadvent&zeit=tag&wetter=sonne');await p.waitForTimeout(3000);
await p.evaluate(a=>{window.__A=a;},process.argv[2]||'[]');const R=await p.evaluate(()=>{try{labels=()=>{};}catch(e){}NAMES.push=()=>0;const DM=drawMover;drawMover=()=>{};window.requestAnimationFrame=()=>0;const o={};
 for(const [n,g] of [['fris',KFRIS],['mode',KMODE]]){cam.x=g.cx;cam.y=g.cy+3;cam.z=940/98;for(let i=0;i<8;i++)draw(performance.now());o['s_'+n]=ctx.canvas.toDataURL('image/jpeg',.92);}
 const L={...look('beispielfigur'),g:'w',h:1,shirt:'#9aa3ad',s0:'#9aa3ad',pants:'#6b7280',p0:'#6b7280',hair:'#5a3418'};
 const H=5,fig=(n,x,A)=>{const c=document.createElement('canvas');c.width=520;c.height=760;const k=c.getContext('2d');k.translate(260,390);k.scale(62,62);person(k,{...L,skin:SKINS[H],...x,A:{frisur:'bob|eigen',...A}},0,true,0);o['f_'+n]=c.toDataURL('image/png');};
 SKINS.forEach((s,i)=>fig('h'+i,{skin:s}));
 [['a','zopf|#b8552a'],['b','afro|eigen|muschel'],['c','lang|#ff9fd0|blume']].forEach(([n,f])=>fig('r'+n,{},{frisur:f}));
 const M=DATA.shop.it.filter(x=>x[2]==='mode'),g=(sl,re)=>(M.find(x=>x[3]===sl&&re.test(x[1]))||[])[6];const N=M.map(x=>x[3]+':'+x[1]);
 const T=JSON.parse(window.__A||'[]');T.forEach((A,i)=>{const q={};for(const n of A){const it=M.find(x=>x[1]===n);if(it)q[it[3]]=it[6];}fig('m'+'abc'[i],{},q);});
 return{o,L,N};});
for(const [k,d] of Object.entries(R.o))fs.writeFileSync(__dirname+'/'+k+(k[0]==='s'?'.jpg':'.png'),Buffer.from(d.split(',')[1],'base64'));console.log(JSON.stringify(R.L).slice(0,500));console.log(R.N.join(' | '));await b.close();})();
