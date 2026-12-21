// node aufnahme.cjs <html> <outdir> <fps> <sek>: Frames per Web-Animations-API deterministisch
const {chromium}=require('playwright');const [,,html,out,fps,sek]=process.argv;(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+html);await p.waitForTimeout(800);await p.evaluate(()=>document.getAnimations().forEach(a=>a.pause()));
const n=Math.round(fps*sek);for(let i=0;i<n;i++){const t=i/fps*1000;await p.evaluate(t=>document.getAnimations().forEach(a=>{a.currentTime=t}),t);await p.screenshot({path:out+'/f'+String(i).padStart(5,'0')+'.jpg',type:'jpeg',quality:92});}
await b.close();})();
