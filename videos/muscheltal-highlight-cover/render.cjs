// node render.cjs → png/*.png
const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();fs.mkdirSync(__dirname+'/png',{recursive:true});
for(const f of fs.readdirSync(__dirname+'/html').filter(f=>f.endsWith('.html'))){const h=f.includes('_story')?1920:1080;const p=await b.newPage({viewport:{width:1080,height:h}});await p.goto('file://'+__dirname+'/html/'+f);await p.waitForTimeout(400);await p.screenshot({path:__dirname+'/png/'+f.replace('.html','.png')});await p.close();console.log(f);}await b.close();})();
