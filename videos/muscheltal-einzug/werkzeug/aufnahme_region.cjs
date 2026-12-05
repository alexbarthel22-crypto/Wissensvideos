// Muschel-Tal 3D-Welt (welt3d.html: alle Inseln, originalgetreu nach muscheltal.de), volle Auflösung 1080x1920.
// bau.json: {teil: zeitpunkt} – wann welches Teil gebaut wird; Einstellung mit "fertig":1 zeigt die fertige Insel.
// Einstellungen (SHOTS) mit harten Schnitten; jede Einstellung = langsame Fahrt von a nach b.
// node aufnahme_region.cjs <shots.json> <timings.json> <out> <dauer> <t0> <t1> [test-zeiten]   (Server :8077: videos/muscheltal-3d + muscheltal/site)
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [shf,timf,out,durS,t0S,t1S,test]=process.argv.slice(2);const T=JSON.parse(fs.readFileSync(timf));const L={};for(const l of T.lines)L[l.id]=l;const dur=+durS;const VW=1080,VH=1920;
const w=(id,s)=>{const x=L[id].words.find(q=>q.display.toLowerCase().replace(/[^\p{L}\p{N}-]/gu,'').startsWith(s.toLowerCase()));return x?x.start:L[id].start;};
const ev=e=>typeof e==='number'?e:e==='dur'?dur:(e.includes(':')?w(...e.split(':')):L[e.replace(/[.]?(start|end)$/,'')][e.endsWith('end')?'end':'start']);
const SH=JSON.parse(fs.readFileSync(shf)).map(s=>({...s,t:ev(s.t)+(s.dt||0)}));
const br=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const pg={};
{const p=await br.newPage({viewport:{width:VW,height:VH}});p.setDefaultTimeout(900000);p.on('pageerror',e=>console.log('ERR',e.message));
 await p.goto(`http://localhost:8077/videos/muscheltal-3d/welt3d.html?w=${VW}&h=${VH}&still=1&t=0&toon=1&wolken=1&nb=0&hs=0.78&menge=0&lauf=260&leben=1&wind=1&wasser=4&lnamen=0&${(()=>{const q=require('path').join(require('path').dirname(shf),'query.txt');return fs.existsSync(q)?fs.readFileSync(q,'utf8').trim():''})()}`);await p.waitForFunction(()=>window.BEREIT===true);pg[0]=p;}
{const bf=require('path').join(require('path').dirname(shf),'bau.json');if(fs.existsSync(bf)){const B=JSON.parse(fs.readFileSync(bf));const O={};for(const k in B){const v=B[k];O[k]=(Array.isArray(v)&&typeof v[0]==='string'?ev(v[0])+v[1]:Array.isArray(v)?v:ev(v));}await pg[0].evaluate(o=>{window.BAU=o;},O);}}
const shot=t=>{let j=0;while(j<SH.length-1&&SH[j+1].t<=t)j++;return j;};
const cam=t=>{const j=shot(t),s=SH[j],e=j<SH.length-1?SH[j+1].t:dur;let k=Math.max(0,Math.min(1,(t-s.t)/(e-s.t)));k=k*k*(3-2*k)*.85+k*.15;
 const ln=(p,q)=>p.map((v,i)=>v+(q[i]-v)*k);if(s.orb){const o=s.orb,an=o.a0+(o.a1-o.a0)*k,r=o.r0+(o.r1-o.r0)*k,h=o.h0+(o.h1-o.h0)*k;return {i:0,fe:s.fertig?1:0,p:[o.c[0]+r*Math.sin(an),h,o.c[2]+r*Math.cos(an)],l:o.c,f:(s.f||46),ts:s.ts||0};}return {i:0,fe:s.fertig?1:0,p:ln(s.a[0],s.b[0]),l:ln(s.a[1],s.b[1]),f:(s.f||46),ts:s.ts||0};};
fs.mkdirSync(out,{recursive:true});fs.writeFileSync(out+'/../cuts.json',JSON.stringify(SH.map(s=>s.t)));
const ts=test?test.split(',').map(Number):[...Array(Math.round(dur*30)).keys()].map(i=>i/30).slice(Math.round(+t0S*30),Math.round(+t1S*30));
for(const t of ts){const c=cam(t),p=pg[c.i];
 await p.evaluate(([c,t])=>{window.KAM_SET(c.p,c.l,c.f,c.ts);window.FORCE=!!c.fe;window.BEREIT=false;window.ZEIT(t);},[c,t]);await p.waitForFunction(()=>window.BEREIT===true);
 await p.screenshot({path:test?`${out}/t${t}.jpg`:`${out}/f${String(Math.round(t*30)).padStart(5,'0')}.jpg`,type:'jpeg',quality:93});}
await br.close();console.log('ok',ts.length);})();
