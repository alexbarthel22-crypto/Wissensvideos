// Story „Karte erklärt“ (9.12.): Homepage-Karte (2D) mit Kamerafahrt nach timings.json
// node aufnahme_karte.cjs <site/index.html> <timings.json> <out> <dauer> <t0> <t1> [test-zeiten]
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [site,timf,out,durS,t0S,t1S,test]=process.argv.slice(2);const T=JSON.parse(fs.readFileSync(timf));const L={};for(const l of T.lines)L[l.id]=l;
const at=(id,w)=>{const x=L[id].words.find(q=>q.display.toLowerCase().startsWith(w.toLowerCase()));return x?x.start:L[id].start;};
const dur=+durS,N=Math.round(dur*30);const b=await chromium.launch();
const p=await b.newPage({viewport:{width:405,height:720},deviceScaleFactor:2.6667});
await p.clock.install({time:new Date('2026-12-09T14:10:00+01:00')});await p.goto('file://'+site+'?zeit=tag&wetter=sonne');await p.clock.runFor(8000);
await p.addStyleTag({content:'body *{visibility:hidden!important}canvas#map{visibility:visible!important;position:fixed!important;left:0!important;top:0!important;width:100vw!important;height:100vh!important;z-index:9}'});
const G=await p.evaluate(()=>{resize();cancelAnimationFrame(fly);return{a:fitAll(),m:fitMain(),ko:{x:ISL[1].x,y:ISL[1].y,R:ISL[1].R},wh:{x:ADV.x,y:ADV.y,R:ADV.R},n1:{x:ISL[3].x,y:ISL[3].y,R:ISL[3].R},n2:{x:ISL[2].x,y:ISL[2].y,R:ISL[2].R}};});
console.error(JSON.stringify(G));
const a=G.a,m=G.m,ko=G.ko,wh=G.wh,n1=G.n1;
const K=[[0,0,-10,m.z*3.0],[.9,0,-10,m.z*2.6],[L.L1.end-.2,a.x,a.y,a.z*1.02],
 [L.L2.start-.1,a.x,a.y,a.z*1.06],[at('L2','haupt'),m.x,m.y,m.z*.95],[L.L2.end+.3,m.x,m.y,m.z*1.18],
 [L.L3.start,m.x,m.y,m.z*1.4],[at('L3','muschel'),0,-10,m.z*3.2],[L.L3.end+.35,0,-10,m.z*3.6],
 [L.L4.start+.1,ko.x,ko.y,190/ko.R],[at('L4','hier'),ko.x,ko.y,215/ko.R],[at('L4','kokosn'),ko.x,ko.y+30,m.z*2.6],[L.L4.end+.35,ko.x,ko.y+30,m.z*2.9],
 [L.L5.start+.1,wh.x,wh.y,150/wh.R],[L.L5.end+.35,wh.x,wh.y,175/wh.R],
 [L.L6.start+.1,n1.x,n1.y+60,105/n1.R],[L.L6.end+.3,n1.x,n1.y+60,125/n1.R],
 [L.L7.start+.1,a.x,a.y,a.z*1.0],[L.L7.end+.3,a.x,a.y,a.z*1.08],
 [L.L8.start,m.x,m.y,m.z*.9],[at('L8','such')-.1,-170,130,m.z*2.2],[at('L8','hütte'),-170,130,m.z*3.4],[L.L8.end+.3,-170,130,m.z*3.7],
 [L.L9.start,m.x,m.y,m.z*.5],[dur,m.x,m.y,m.z*.6]];
const cam=t=>{let j=0;while(j<K.length-1&&K[j+1][0]<=t)j++;const A=K[j],C=K[Math.min(j+1,K.length-1)];let k=C[0]>A[0]?Math.max(0,Math.min(1,(t-A[0])/(C[0]-A[0]))):1;k=k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;
 return [A[1]+(C[1]-A[1])*k,A[2]+(C[2]-A[2])*k,Math.exp(Math.log(A[3])+(Math.log(C[3])-Math.log(A[3]))*k)];};
let last=0;const shot=async(t,f)=>{const c=cam(t);const ms=Math.round((t-last)*1000);if(ms>0)await p.clock.runFor(ms);last=t;
 await p.evaluate(c=>{cam.x=c[0];cam.y=c[1];cam.z=c[2];draw();},c);await p.screenshot({path:f,type:'jpeg',quality:92});};
fs.mkdirSync(out,{recursive:true});
if(test){for(const t of test.split(',').map(Number))await shot(t,`${out}/t${t}.jpg`);}else{const i0=Math.round(+t0S*30),i1=Math.min(N,Math.round(+t1S*30));if(i0>0){await p.clock.runFor(Math.round(i0/30*1000));last=i0/30;}for(let i=i0;i<i1;i++)await shot(i/30,`${out}/f${String(i).padStart(5,'0')}.jpg`);}
await b.close();console.log('ok',N);})();
