#!/usr/bin/env node
/* Zeichnet Bewohner GENAU wie im Spiel (gleicher Code, Live-Daten von muscheltal.de) – Vorlage für alle Muschel-Tal-Videos.
   Aufruf im Repo-Ordner:  node tools/spielfiguren.cjs <Zielordner> name1 name2 …   (Namen mit oder ohne @)
   Je Person ein Ordner mit durchsichtigen PNGs: vorn, winkt, seite, hinten, gesicht, huette, dazu tier und fahrzeug, falls ausgerüstet.
   uebersicht.png = alle zusammen, steckbrief.json = Farben, Frisur, Kleidung, Deko, Insel, Job je Person. */
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),http=require('http'),{execFileSync}=require('child_process');
const [ziel,...roh]=process.argv.slice(2),namen=roh.join(' ').split(/[\s,]+/).map(n=>n.trim().toLowerCase().replace(/^@/,'')).filter(Boolean);
if(!ziel||!namen.length){console.error('Aufruf: node tools/spielfiguren.cjs <Zielordner> name1 name2 …');process.exit(1);}
const SITE=path.join(__dirname,'..','muscheltal','site'),TYP={'.html':'text/html; charset=utf-8','.js':'text/javascript','.css':'text/css','.json':'application/json','.webp':'image/webp','.png':'image/png','.svg':'image/svg+xml','.woff2':'font/woff2'};
(async()=>{
 const live=execFileSync('curl',['-sS','--fail','--max-time','40','https://muscheltal.de/api/muscheln?aus=1'],{maxBuffer:5e7}).toString();JSON.parse(live);
 const srv=http.createServer((q,r)=>{const f=path.normalize(path.join(SITE,decodeURIComponent(q.url.split('?')[0]).replace(/\/$/,'/index.html')));if(!f.startsWith(SITE)||!fs.existsSync(f)||fs.statSync(f).isDirectory()){r.writeHead(404);return r.end();}r.writeHead(200,{'content-type':TYP[path.extname(f)]||'application/octet-stream'});fs.createReadStream(f).pipe(r);});
 await new Promise(r=>srv.listen(0,'127.0.0.1',r));const url='http://127.0.0.1:'+srv.address().port;
 const b=await chromium.launch(),p=await(await b.newContext({viewport:{width:900,height:900}})).newPage();
 try{
  await p.route('**/api/**',r=>/[?&]aus=1/.test(r.request().url())?r.fulfill({contentType:'application/json',body:live}):r.fulfill({json:{ok:false}}));
  await p.goto(url+'/?zeit=tag');await p.waitForFunction(()=>typeof hutBody==='function'&&typeof AUS==='object'&&Object.keys(AUS).length>0,null,{timeout:30000});await p.evaluate(()=>document.fonts.ready);
  const bau=n=>p.evaluate(n=>{
   const q=byName.get('@'+n);if(!q)return null;const A=ausH(n),L={...look(q.k),noOcc:1,ph:0,A},Z={},K=100;
   const mal=(w,h,f)=>{const cv=document.createElement('canvas');cv.width=w;cv.height=h;const c=cv.getContext('2d');f(c);/* leeren Rand abschneiden */const d=c.getImageData(0,0,w,h).data;let x0=w,y0=h,x1=0,y1=0;for(let y=0;y<h;y++)for(let x=0;x<w;x++)if(d[(y*w+x)*4+3]>3){if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;if(y>y1)y1=y;}if(x1<=x0)return null;const o=document.createElement('canvas');o.width=x1-x0+21;o.height=y1-y0+21;o.getContext('2d').drawImage(cv,10-x0,10-y0);return o.toDataURL('image/png');};
   const fig=(front,wave)=>mal(1700,1700,c=>{c.translate(850,1020);c.scale(K,K);person(c,L,0,front,wave);});
   Z.vorn=fig(true,0);Z.winkt=fig(true,.9);Z.seite=fig(false,0);Z.hinten=fig('back',0);
   Z.gesicht=mal(1700,1900,c=>{c.beginPath();c.rect(0,0,1700,1640);c.clip();c.translate(850,1940);c.scale(210/L.h,210/L.h);person(c,L,0,true,0);});
   if(A.fahrzeug)Z.fahrzeug=mal(1900,1700,c=>{c.translate(950,900);c.scale(K,K);drawMover(c,{...L,bikec:MOPEDC,ohneTier:1},0,0,1,false,'moped');});
   if(A.tier){const [art,st]=String(A.tier).split('|');for(const [nm,view] of[['tier','side'],['tier_vorn','front'],['tier_hinten','back']])Z[nm]=mal(2200,2200,c=>{c.translate(1100,1300);c.scale(K,K);tierZ(c,{x:0,y:0,art,st:+st,view,dir:1,mv:false,ruhig:1,t:1.2,sz:1});});}
   const ohneHuette=!!(q.gb||q.sonder);
   if(!ohneHuette)Z.huette=mal(2000,2000,c=>{c.translate(1000,1250);c.scale(44,44);hutBody(c,{i:q.isl&&q.isl.i===1?1:0},{p:{x:0,y:0},isl:q.isl,nr:q.nr,wall:q.wall||'#f4e3c3',round:!!q.round,win:true,name:'',wd:q.name,A},40,false,false);});
   const G=ausL(L),items=Object.entries(AUS[n]||{}).filter(([s,id])=>SIT[id]).map(([s,id])=>({platz:s,id,name:SIT[id].name,wert:SIT[id].wert}));
   return{Z,S:{name:'@'+n,figur:{m:'männlich',f:'weiblich',d:'divers'}[GEN[q.k]]||'unbekannt',groesse:+L.h.toFixed(3),breite:+L.wide.toFixed(3),haut:G.skin,haare:G.hair,frisur:A.frisur||['kurz','lang','Standard 2'][G.hs],oberteil:G.shirt,hose:G.pants,schuhe:G.shoe||null,haustier:A.tier||null,fahrzeug:A.fahrzeug||null,ausgeruestet:items,insel:q.isl&&q.isl.i===1?'Kokos-Küste':'Haupt-Insel',huette:ohneHuette?'wohnt in einem Gebäude':q.round?'runde Kokos-Hütte':'Strohhütte',wandfarbe:q.wall||null,nachbar:q.nb||null}};
  },n);
  const alle=[],fehlt=[];fs.mkdirSync(ziel,{recursive:true});
  for(const n of namen){let r=await bau(n);if(!r){fehlt.push(n);continue;}await p.waitForTimeout(250);r=await bau(n);/* Bilder von Deko sind beim 2. Mal geladen */const o=path.join(ziel,n);fs.mkdirSync(o,{recursive:true});for(const [k,u] of Object.entries(r.Z))if(u)fs.writeFileSync(path.join(o,k+'.png'),Buffer.from(u.split(',')[1],'base64'));alle.push(r);}
  fs.writeFileSync(path.join(ziel,'steckbrief.json'),JSON.stringify(alle.map(r=>r.S),null,1));
  if(alle.length){const v=await b.newPage({viewport:{width:1500,height:900}});await v.setContent('<body style="margin:0;background:#fff7e6;font:700 22px sans-serif;color:#2a1b12">'+alle.map(r=>'<div style="display:flex;align-items:flex-end;gap:26px;height:236px;padding:8px 20px;border-bottom:2px solid #d9c49a"><div style="width:230px;align-self:center">'+r.S.name+'<br><small style="font-weight:400">'+r.S.insel+'</small></div>'+['vorn','seite','hinten','gesicht','fahrzeug','tier','huette'].map(k=>r.Z[k]?'<img style="height:'+(k==='tier'?120:215)+'px;max-width:250px;object-fit:contain" src="'+r.Z[k]+'">':'').join('')+'</div>').join(''));await v.waitForTimeout(300);await v.screenshot({path:path.join(ziel,'uebersicht.png'),fullPage:true});}
  console.log(alle.length+' Personen gezeichnet → '+ziel+(fehlt.length?' · NICHT auf der Insel: '+fehlt.join(', '):''));
 }finally{await b.close();srv.close();}
})().catch(e=>{console.error('Fehler:',e.message);process.exit(1);});
