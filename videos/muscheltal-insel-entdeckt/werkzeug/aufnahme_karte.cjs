// „Eilmeldung“ (11.12.): Homepage-Karte (2D) mit Kamerafahrt nach timings.json
// node aufnahme_karte.cjs <site/index.html> <timings.json> <out> <dauer> <t0> <t1> [test-zeiten]
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [site,timf,out,durS,t0S,t1S,test]=process.argv.slice(2);const T=JSON.parse(fs.readFileSync(timf));const L={};for(const l of T.lines)L[l.id]=l;
const at=(id,w)=>{const x=L[id].words.find(q=>q.display.toLowerCase().startsWith(w.toLowerCase()));return x?x.start:L[id].start;};
const dur=+durS,N=Math.round(dur*30);const b=await chromium.launch();
const p=await b.newPage({viewport:{width:405,height:720},deviceScaleFactor:2.6667});
await p.clock.install({time:new Date('2026-12-11T13:10:00+01:00')});await p.goto('file://'+site+'?zeit=tag&wetter=sonne');await p.clock.runFor(8000);
await p.addStyleTag({content:'body *{visibility:hidden!important}canvas#map{visibility:visible!important;position:fixed!important;left:0!important;top:0!important;width:100vw!important;height:100vh!important;z-index:9}'});
const G=await p.evaluate(()=>{resize();cancelAnimationFrame(fly);return{a:fitAll(),m:fitMain(),ko:{x:ISL[1].x,y:ISL[1].y,R:ISL[1].R},wh:{x:ADV.x,y:ADV.y,R:ADV.R},n1:{x:ISL[3].x,y:ISL[3].y,R:ISL[3].R},n2:{x:ISL[2].x,y:ISL[2].y,R:ISL[2].R},hm:(()=>{const q=PEOPLE.filter(q=>q.p&&q.isl===ISL[0]).sort((a,b)=>a.nr-b.nr);const r=q[Math.floor(q.length*.45)];return{x:r.p.x,y:r.p.y}})(),kf:fitIsl(ISL[1]),dn:(()=>{const g=GEB.find(q=>q.typ==='doener');return{x:g.cx,y:g.cy}})(),la:(()=>{const q=PEOPLE.filter(q=>q.p&&q.isl===ISL[1]).sort((a,b)=>b.nr-a.nr)[0];return{x:q.p.x,y:q.p.y}})()};});
console.error(JSON.stringify(G));
const a=G.a,m=G.m,ko=G.ko,wh=G.wh,n1=G.n1;
const FX=G.la.x+30,FY=G.la.y+20;
const hm=G.hm,kf=G.kf;
const PX=0,PY=-21.76,NCx=1502,NCy=603,VX=-380,VY=36;
const K=[[0,a.x,a.y,a.z*.9],[at('L1','geheime'),a.x,a.y,a.z*1.0],[at('L1','entdeckt'),m.x,m.y,m.z*.9],[L.L1.end+.1,m.x,m.y,m.z*1.05],
 [L.L2.start+.2,m.x,m.y,m.z*1.1],[at('L2','haus')-.4,hm.x,hm.y,2.0],[L.L2.end+.1,hm.x,hm.y,2.6],
 [L.L3.start+.2,hm.x,hm.y,2.7],[at('L3','spielfigur')+.3,hm.x,hm.y,3.3],[at('L3','läufst'),hm.x,hm.y,3.0],[at('L3','inseln'),PX,PY,1.5],[at('L3','triffst')+.3,PX,PY,2.0],[at('L3','und')+.1,PX,PY,2.2],[at('L3','job')-.1,G.dn.x,G.dn.y,2.4],[L.L3.end+.2,G.dn.x,G.dn.y,2.9],
 [L.L4.start+.3,a.x,a.y,a.z*1.0],[at('L4','folgt'),FX,FY,1.2],[L.L4.end+.2,FX,FY,2.1],
 [L.L5.start+.3,kf.x,kf.y,kf.z*.95],[L.L5.end,a.x,a.y,a.z*1.08],
 [L.L6.start+.1,kf.x,kf.y,kf.z*1.1],[L.L6.end+.2,kf.x,kf.y,kf.z*1.5],
 [L.L7.start+.3,hm.x,hm.y,1.5],[L.L7.end,hm.x,hm.y,2.3],
 [L.L8.start+.2,FX,FY,1.8],[at('L8','entdecke'),FX,FY,2.2],[dur,a.x,a.y,a.z*1.05]];
const cam=t=>{let j=0;while(j<K.length-1&&K[j+1][0]<=t)j++;const A=K[j],C=K[Math.min(j+1,K.length-1)];let k=C[0]>A[0]?Math.max(0,Math.min(1,(t-A[0])/(C[0]-A[0]))):1;k=k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;
 return [A[1]+(C[1]-A[1])*k,A[2]+(C[2]-A[2])*k,Math.exp(Math.log(A[3])+(Math.log(C[3])-Math.log(A[3]))*k)];};
let last=0;const shot=async(t,f)=>{const c=cam(t);const ms=Math.round((t-last)*1000);if(ms>0)await p.clock.runFor(ms);last=t;
 await p.evaluate(c=>{cam.x=c[0];cam.y=c[1];cam.z=c[2];draw();},c);await p.screenshot({path:f,type:'jpeg',quality:92});};
fs.mkdirSync(out,{recursive:true});
if(test){for(const t of test.split(',').map(Number))await shot(t,`${out}/t${t}.jpg`);}else{const i0=Math.round(+t0S*30),i1=Math.min(N,Math.round(+t1S*30));if(i0>0){await p.clock.runFor(Math.round(i0/30*1000));last=i0/30;}for(let i=i0;i<i1;i++)await shot(i/30,`${out}/f${String(i).padStart(5,'0')}.jpg`);}
await b.close();console.log('ok',N);})();
