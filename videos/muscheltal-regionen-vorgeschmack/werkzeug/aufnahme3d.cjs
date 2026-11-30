// Vorgeschmack (30.11.): Drohnenflug im Abendlicht – vom Meer über die Hütten zum Muschelpalast, dann hoch
// node aufnahme3d.cjs <timings.json> <out> <dauer> [test-zeiten|-] [t0] [t1]
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [timf,out,durS,test,t0S,t1S]=process.argv.slice(2);const T=JSON.parse(fs.readFileSync(timf));const L={};for(const l of T.lines)L[l.id]=l;const dur=+durS;
const K=[ // [t, pos, look, label, fov]
 [0,[300,14,230],[0,6,0],0,42],[L.L1.end,[175,28,150],[0,6,0],0,42],
 [L.L2.start+.4,[120,34,95],[10,4,6],0,40],[L.L2.end,[60,26,56],[4,4,4],1,40],
 [L.L3.start+.5,[46,24,52],[2,7,2],.3,40],[L.L3.end,[14,22,52],[2,7,1],0,40],
 [L.L4.start+.4,[-30,34,-40],[2,6,2],0,42],[dur,[-70,110,-150],[8,0,-5],0,46]];
const lerp=(a,b,k)=>a+(b-a)*k,cr=(p0,p1,p2,p3,t)=>{const t2=t*t,t3=t2*t;return .5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t2+(-p0+3*p1-3*p2+p3)*t3);};
function cam(t){let j=0;while(j<K.length-2&&K[j+1][0]<=t)j++;const a=K[Math.max(0,j-1)],b=K[j],c=K[j+1],d=K[Math.min(K.length-1,j+2)];
 let k=Math.max(0,Math.min(1,(t-b[0])/(c[0]-b[0])));k=k*k*(3-2*k);
 const v=(i)=>[0,1,2].map(n=>cr(a[i][n],b[i][n],c[i][n],d[i][n],k));return {t,p:v(1),l:v(2),lab:lerp(b[3],c[3],k),f:lerp(b[4],c[4],k)};}
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('http://localhost:8877/welt3d.html');await p.waitForFunction(()=>window.READY,null,{timeout:60000});
fs.mkdirSync(out,{recursive:true});
const all=[...Array(Math.round(dur*30)).keys()].map(i=>i/30);
const isTest=test&&test!=='-';
const ts=isTest?test.split(',').map(Number):all.slice(Math.round(+(t0S||0)*30),Math.round(+(t1S||dur)*30));
for(const t of ts){await p.evaluate(c=>setT(c.t,c),cam(t));await p.screenshot({path:`${out}/${isTest?'t'+t:'f'+String(Math.round(t*30)).padStart(5,'0')}.jpg`,type:'jpeg',quality:92});}
await b.close();console.log('ok',ts.length);})();
