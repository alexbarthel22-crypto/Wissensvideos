// Spielstart heute (20.12.): Karte mit Kamerafahrt nach timings.json
// node aufnahme_karte.cjs <site/index.html> <timings.json> <out> <dauer> <t0> <t1> [test-zeiten]
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [site,timf,out,durS,t0S,t1S,test]=process.argv.slice(2);const T=JSON.parse(fs.readFileSync(timf));const L={};for(const l of T.lines)L[l.id]=l;
const at=(id,w)=>{const x=L[id].words.find(q=>q.display.toLowerCase().startsWith(w.toLowerCase()));return x?x.start:L[id].start;};
const dur=+durS,N=Math.round(dur*30);const b=await chromium.launch();
const p=await b.newPage({viewport:{width:405,height:720},deviceScaleFactor:2.6667});
await p.clock.install({time:new Date('2026-12-20T13:10:00+01:00')});await p.goto('file://'+site+'?zeit=tag&wetter=sonne');await p.clock.runFor(8000);
await p.addStyleTag({content:'body *{visibility:hidden!important}canvas#map{visibility:visible!important;position:fixed!important;left:0!important;top:0!important;width:100vw!important;height:100vh!important;z-index:9}'});
const G=await p.evaluate(()=>{resize();cancelAnimationFrame(fly);const q=PEOPLE.filter(q=>q.p&&q.isl===ISL[0]).sort((a,b)=>a.nr-b.nr);const r=q[Math.floor(q.length*.45)],r2=q[Math.floor(q.length*.45)+6];const k=PEOPLE.filter(q=>q.p&&q.isl===ISL[1]).sort((a,b)=>b.nr-a.nr)[0];
 return{m:fitMain(),hm:{x:r.p.x,y:r.p.y},h2:{x:r2.p.x,y:r2.p.y},la:{x:k.p.x,y:k.p.y},wh:{x:ADV.x,y:ADV.y}};});
console.error(JSON.stringify(G));
const m=G.m,hm=G.hm,h2=G.h2,la=G.la,wh=G.wh;
const K=[[0,hm.x,hm.y,2.7],[L.L1.start,hm.x,hm.y,2.7],[at('L1','tausend'),hm.x-10,hm.y,1.2],[L.L1.end,m.x,m.y,.3],[at('L2','hütte'),m.x,m.y,.32],[at('L2','namen'),h2.x,h2.y,3.0],[L.L2.end,h2.x+10,h2.y,3.4],
 [L.L3.start,hm.x,hm.y,2.2],[at('L3','entdeckst'),hm.x+40,hm.y+10,2.8],[L.L3.end+.1,hm.x+90,hm.y+30,2.4],
 [L.L4.start+.05,300,300,.1],[at('L4','kokos'),1153,930,.3],[at('L4','sunken')-.25,1153,930,.34],[at('L4','sunken')+.05,1300,-480,1.5],[at('L4','der')-.2,1300,-480,1.7],[at('L4','weltenbaum')-.05,2250,-300,1.4],[at('L4','und')-.05,2250,-300,1.55],[at('L4','und')+.12,800,-1400,.12],[at('L4','winter')-.1,wh.x,wh.y,.75],[L.L4.end+.3,wh.x,wh.y,.85],
 [L.L8.start-.05,m.x,m.y,.13],[L.L8.end,m.x,m.y,.2],
 [L.L9.start-.05,la.x,la.y,2.2],[dur,la.x,la.y,3.6]];
const cam=t=>{let j=0;while(j<K.length-1&&K[j+1][0]<=t)j++;const A=K[j],C=K[Math.min(j+1,K.length-1)];let k=C[0]>A[0]?Math.max(0,Math.min(1,(t-A[0])/(C[0]-A[0]))):1;k=k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;
 return [A[1]+(C[1]-A[1])*k,A[2]+(C[2]-A[2])*k,Math.exp(Math.log(A[3])+(Math.log(C[3])-Math.log(A[3]))*k)];};
let last=0;const shot=async(t,f)=>{const c=cam(t);const ms=Math.round((t-last)*1000);if(ms>0)await p.clock.runFor(ms);last=t;
 await p.evaluate(c=>{cam.x=c[0];cam.y=c[1];cam.z=c[2];draw();},c);await p.screenshot({path:f,type:'jpeg',quality:92});};
fs.mkdirSync(out,{recursive:true});
if(test){for(const t of test.split(',').map(Number))await shot(t,`${out}/t${t}.jpg`);}else{const i0=Math.round(+t0S*30),i1=Math.min(N,Math.round(+t1S*30));if(i0>0){await p.clock.runFor(Math.round(i0/30*1000));last=i0/30;}for(let i=i0;i<i1;i++)await shot(i/30,`${out}/f${String(i).padStart(5,'0')}.jpg`);}
await b.close();console.log('ok',N);})();
