const {chromium}=require('playwright');(async()=>{const [html,out,fps,dur]=[process.argv[2],process.argv[3],+process.argv[4],+process.argv[5]];
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+html);await p.waitForTimeout(800);await p.evaluate(()=>gsap.ticker.sleep());
for(let i=0;i<fps*dur;i++){await p.evaluate(t=>tl.seek(t,false),i/fps);await p.screenshot({path:`${out}/f${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:92,animations:'disabled',timeout:60000});}
await b.close();})();
