// „Vorschau“ (10.12.): wirkt wie Handy-Bildschirmaufnahme der Sperrseite (seiten/a.html = leer, b.html = Ergebnis „dein.name“)
// node aufnahme_handy.cjs <timings.json> <out> <dauer> [testzeiten]
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const [timf,out,durS,test]=process.argv.slice(2);const T=JSON.parse(fs.readFileSync(timf));const L={};for(const l of T.lines)L[l.id]=l;
const at=(id,w)=>{const x=L[id].words.find(q=>q.display.toLowerCase().startsWith(w.toLowerCase()));return x?x.start:L[id].start;};
const dur=+durS,N=Math.round(dur*30);const b=await chromium.launch();const dir=path.join(__dirname,'seiten');
const CSS=`#sb{position:fixed;left:0;right:0;top:0;height:44px;z-index:99;display:flex;justify-content:space-between;align-items:center;padding:0 26px 0 34px;font:600 16px/1 -apple-system,Inter,sans-serif;color:#000;background:linear-gradient(rgba(255,255,255,.55),rgba(255,255,255,0))}
#sb b{font-weight:600;letter-spacing:.2px}#sb i{font-style:normal;font-size:13px;letter-spacing:1px}
#ub{position:fixed;left:0;right:0;bottom:0;height:64px;z-index:99;background:rgba(246,246,248,.94);backdrop-filter:blur(10px);border-top:1px solid rgba(0,0,0,.08);display:flex;justify-content:center;padding-top:9px}
#ub div{width:330px;height:36px;border-radius:12px;background:rgba(118,118,128,.14);display:flex;align-items:center;justify-content:center;gap:6px;font:500 16px/1 -apple-system,Inter,sans-serif;color:#000}
#tc{position:fixed;width:46px;height:46px;margin:-23px 0 0 -23px;border-radius:50%;background:rgba(120,120,120,.45);border:2px solid rgba(255,255,255,.8);z-index:100;opacity:0;pointer-events:none}`;
const mk=async(f)=>{const p=await b.newPage({viewport:{width:405,height:720},deviceScaleFactor:2.6667});await p.goto('file://'+dir+'/'+f);await p.waitForTimeout(600);
 await p.addStyleTag({content:CSS});await p.evaluate(()=>{document.body.insertAdjacentHTML('beforeend','<div id="sb"><b>12:41</b><i>▂▄▆█ 5G ▮▮▮</i></div><div id="ub"><div>🔒 muscheltal.de</div></div><div id="tc"></div>');});return p;};
const pa=await mk('a.html'),pb=await mk('b.html');
const inp=await pa.evaluate(()=>{const i=document.querySelector('input');const r=i.getBoundingClientRect();const bt=[...document.querySelectorAll('button')].find(x=>/Suchen/.test(x.textContent));const s=bt.getBoundingClientRect();return {ix:r.x+r.width/2,iy:r.y+r.height/2,bx:s.x+s.width/2,by:s.y+s.height/2};});
const fol=await pb.evaluate(()=>{const e=[...document.querySelectorAll('a,button')].find(x=>/folgen/i.test(x.textContent));const r=e.getBoundingClientRect();return {x:r.x+r.width/2,y:r.y+r.height/2+scrollY};});
const ease=k=>k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;
const tTap1=at('L2','tiktok')-.25,ty0=at('L2','tiktok')+.1,ty1=L.L2.end-.2,tTap2=L.L2.end+.25,tNav=L.L2.end+.55;
const SC=[[tNav,0],[at('L3','und')-.2,0],[at('L3','deine'),190],[L.L5.start+.1,190],[at('L5','echte'),430],[L.L7.start,430],[L.L7.start+.6,560],[dur,560]];
const tTap3=at('L7','dann');
const scr=t=>{let j=0;while(j<SC.length-1&&SC[j+1][0]<=t)j++;const A=SC[j],C=SC[Math.min(j+1,SC.length-1)];const k=C[0]>A[0]?Math.max(0,Math.min(1,(t-A[0])/(C[0]-A[0]))):1;return A[1]+(C[1]-A[1])*ease(k);};
const txt='dein.name';
const shot=async(t,f)=>{if(t<tNav){const n=t<ty0?0:Math.min(txt.length,Math.floor((t-ty0)/(ty1-ty0)*txt.length)+1);
  let tc=null;if(Math.abs(t-tTap1)<.18)tc=[inp.ix,inp.iy];if(Math.abs(t-tTap2)<.18)tc=[inp.bx,inp.by];
  await pa.evaluate(([v,tc,foc])=>{const i=document.querySelector('input');i.value=v;if(foc)i.focus();const c=document.getElementById('tc');if(tc){c.style.left=tc[0]+'px';c.style.top=tc[1]+'px';c.style.opacity=1;}else c.style.opacity=0;},[txt.slice(0,n),tc,t>tTap1]);
  await pa.screenshot({path:f,type:'jpeg',quality:92});}
 else{const y=scr(t);let tc=null;if(Math.abs(t-tTap3)<.2)tc=[fol.x,fol.y-y];
  await pb.evaluate(([y,tc])=>{window.scrollTo(0,y);const c=document.getElementById('tc');if(tc){c.style.left=tc[0]+'px';c.style.top=tc[1]+'px';c.style.opacity=1;}else c.style.opacity=0;},[y,tc]);
  await pb.screenshot({path:f,type:'jpeg',quality:92});}};
fs.mkdirSync(out,{recursive:true});
if(test){for(const t of test.split(',').map(Number))await shot(t,`${out}/t${t}.jpg`);}else{for(let i=0;i<N;i++)await shot(i/30,`${out}/f${String(i).padStart(5,'0')}.jpg`);}
await b.close();console.log('ok',N,JSON.stringify(inp),JSON.stringify(fol));})();
