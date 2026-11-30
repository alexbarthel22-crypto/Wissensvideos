// Vorgeschmack mit dem detaillierten Modell + Tropen-Kulisse (werkzeug/insel3d_abend.html = videos/muscheltal-3d/insel3d.html mit ?abend=1&tropen=1)
// node aufnahme_modell.cjs <timings.json> <out> <dauer> <t0> <t1> [test-zeiten]   (Server :8077: videos/muscheltal-3d + muscheltal/site)
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [timf,out,durS,t0S,t1S,test]=process.argv.slice(2);const T=JSON.parse(fs.readFileSync(timf));const L={};for(const l of T.lines)L[l.id]=l;const dur=+durS;const VW=810,VH=1440;
const br=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const pg=[];for(const ins of [0,1]){const p=await br.newPage({viewport:{width:VW,height:VH}});p.setDefaultTimeout(900000);p.on('pageerror',e=>console.log('ERR',e.message));
 await p.goto(`http://localhost:8077/videos/muscheltal-3d/insel3d.html?insel=${ins}&w=${VW}&h=${VH}&still=1&t=0&abend=1&tropen=1`);await p.waitForFunction(()=>window.BEREIT===true);pg.push(p);}
const MID=(L.L2.start+L.L2.end)/2, KB=[MID-.1,L.L3.start-.15];
const KA=[[0,[430,42,780],[0,28,0],44],[L.L1.end,[250,80,450],[0,30,-40],44],
 [L.L1.end+.15,[0,640,720],[0,0,-120],50],[KB[0],[0,560,560],[0,0,-120],50],
 [KB[1],[95,68,190],[0,20,40],48],[L.L3.end,[40,46,130],[0,24,40],44],
 [L.L4.start+.1,[60,80,190],[0,26,30],46],[dur,[330,320,660],[-40,70,-300],48]];
const KK=[[KB[0],[1153,950,1950],[1153,0,800],50],[KB[1],[1300,620,1700],[1153,20,850],50]];
const cam=(K,t)=>{let j=0;while(j<K.length-1&&K[j+1][0]<=t)j++;const a=K[j],b=K[Math.min(j+1,K.length-1)];let k=b[0]>a[0]?Math.max(0,Math.min(1,(t-a[0])/(b[0]-a[0]))):1;k=k*k*(3-2*k);
 const ln=(p,q)=>p.map((v,i)=>v+(q[i]-v)*k);return {p:ln(a[1],b[1]),l:ln(a[2],b[2]),f:a[3]+(b[3]-a[3])*k};};
// harte Schnitte: Zeitpunkte, an denen zwischen zwei Einstellungen nicht interpoliert wird
const CUT=[L.L1.end+.15,KB[1]];const camA=t=>{for(const c of CUT){const i=KA.findIndex(k=>k[0]===c);if(t<c&&t>=KA[i-1][0])return cam(KA.slice(0,i),t);}return cam(KA,t);};
fs.mkdirSync(out,{recursive:true});
const ts=test?test.split(',').map(Number):[...Array(Math.round(dur*30)).keys()].map(i=>i/30).slice(Math.round(+t0S*30),Math.round(+t1S*30));
for(const t of ts){const ko=t>=KB[0]&&t<KB[1],p=pg[ko?1:0],c=ko?cam(KK,t):camA(t);
 await p.evaluate(([c,t])=>{window.KAM_SET(c.p,c.l,c.f);window.BEREIT=false;window.ZEIT(t);},[c,t]);await p.waitForFunction(()=>window.BEREIT===true);
 await p.screenshot({path:test?`${out}/t${t}.jpg`:`${out}/f${String(Math.round(t*30)).padStart(5,'0')}.jpg`,type:'jpeg',quality:93});}
await br.close();console.log('ok',ts.length);})();
