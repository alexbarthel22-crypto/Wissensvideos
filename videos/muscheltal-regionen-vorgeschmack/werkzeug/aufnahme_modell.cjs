// Vorgeschmack mit dem detaillierten Modell (videos/muscheltal-3d/insel3d.html, Kopie mit ?abend=1 = werkzeug/insel3d_abend.html)
// node aufnahme_modell.cjs <timings.json> <out> <dauer> <t0> <t1> [test-zeiten]   (Server :8077: videos/muscheltal-3d + muscheltal/site)
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [timf,out,durS,t0S,t1S,test]=process.argv.slice(2);const T=JSON.parse(fs.readFileSync(timf));const L={};for(const l of T.lines)L[l.id]=l;const dur=+durS;const VW=810,VH=1440;
const br=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await br.newPage({viewport:{width:VW,height:VH}});p.setDefaultTimeout(900000);p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto(`http://localhost:8077/videos/muscheltal-3d/insel3d.html?insel=0&w=${VW}&h=${VH}&still=1&t=0&abend=1`);await p.waitForFunction(()=>window.BEREIT===true);
const K=[[0,[430,42,780],[0,12,40],44],[L.L1.end,[280,62,470],[0,14,40],44],
 [L.L2.start+.3,[200,80,330],[0,16,40],46],[L.L2.end,[95,68,190],[0,20,40],48],
 [L.L3.start+.2,[70,56,165],[0,24,40],46],[L.L3.end,[38,44,128],[0,26,40],44],
 [L.L4.start+.2,[30,70,150],[0,22,40],46],[dur,[-120,260,520],[0,0,40],50]];
const cam=t=>{let j=0;while(j<K.length-1&&K[j+1][0]<=t)j++;const a=K[j],b=K[Math.min(j+1,K.length-1)];let k=b[0]>a[0]?Math.max(0,Math.min(1,(t-a[0])/(b[0]-a[0]))):1;k=k*k*(3-2*k);
 const ln=(p,q)=>p.map((v,i)=>v+(q[i]-v)*k);return {p:ln(a[1],b[1]),l:ln(a[2],b[2]),f:a[3]+(b[3]-a[3])*k};};
fs.mkdirSync(out,{recursive:true});
const ts=test?test.split(',').map(Number):[...Array(Math.round(dur*30)).keys()].map(i=>i/30).slice(Math.round(+t0S*30),Math.round(+t1S*30));
for(const t of ts){const c=cam(t);await p.evaluate(([c,t])=>{window.KAM_SET(c.p,c.l,c.f);window.BEREIT=false;window.ZEIT(t);},[c,t]);await p.waitForFunction(()=>window.BEREIT===true);
 await p.screenshot({path:test?`${out}/t${t}.jpg`:`${out}/f${String(Math.round(t*30)).padStart(5,'0')}.jpg`,type:'jpeg',quality:93});}
await br.close();console.log('ok',ts.length);})();
