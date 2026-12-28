/* 28.12.2026 (Alex): kleine süße Dinge zum Antippen auf jedem Gelände. Kein Fenster, kein Erfolg, keine Taler: das Ding wackelt kurz und etwas Nettes passiert.
   Eintrag: [x, y (vom Mittelpunkt des Ortes), Größe, Wirkung, Spruch, Farbe]. Neue Gebäude hier mit 2 bis 4 Einträgen ergänzen. */
const NETT={
 'Dönerbude':[[-14,-12,5.5,'krume','Duftet das gut!','#c8853a'],[-33,-8,5,'tropf','Schön kalt!'],[-23,19,5,'dampf','Möp möp!']],
 'Strandbar':[[-31,1,5,'blatt','Aloha!','#5cb85c'],[-61,4,4,'ball','Boing!','#ff5c8a'],[-51,20,4.5,'dampf','Eiskalt!'],[89,-1,6,'note','Umz umz!']],
 'Strandvilla':[[-46,0,9,'tropf','Platsch!'],[3,8,7,'tropf','Blubb!'],[46,8,5,'kling','Ding-Dong!']],
 'Açaí-Stand':[[-30,15,5.5,'kling','Klingeling!'],[11,-28,4,'herz','Miau!'],[4,9,4,'herz',''],[-26,-6,4,'tropf','Surf’s up!']],
 'Werkstatt':[[-33,-4,4.5,'ball','Boing!','#4a4a55'],[-26,16,5,'dampf','Pffft!'],[25,-1,5,'kling','Klingeling!']],
 'Bäckerei':[[25,-3,5,'dampf','Hatschi!'],[34,-9,4.5,'blatt','Raschel!','#e8b54a'],[25,6,5.5,'krume','Mmmh!','#c8853a']],
 'Ocean Nails':[[-28,2,5,'blase','Blubb!'],[29,10,5.5,'funke','So viel Glitzer!'],[31,-5,5,'blatt','Raschel!','#5cb85c']],
 'Tierheim Pfotenkuss':[[-21,-5,3.6,'herz','Wuff!'],[-21,9,3.6,'herz','Wau wau!'],[29,-15,5,'herz','Miau!'],[26,11,4,'herz','Schnupper!'],[33,8,3.6,'herz','Nag nag!']],
 'Hotel Sandkorn':[[22,7,6.5,'tropf','Plitsch platsch!'],[-22,9,7,'tropf','Platsch!'],[8,-6,5,'blatt','Raschel!','#5cb85c']],
 'Meerkauf':[[33,5,6,'kling','Klapper!'],[-32,2,6,'krume','Knackig frisch!','#5cb85c'],[-14,-18,4,'blase','Blubb!'],[-33,24,5,'kling','Klingeling!']],
 'Coco Bay':[[-34,30,6,'tropf','Surf’s up!'],[-36,5,6,'nuss','Plumps!'],[23,24,4.5,'funke','Knister!']],
 'Kokos-Bad':[[-27,-7,6,'tropf','Huiii!'],[-14,16,5,'tropf','Platsch!'],[37,-3,5,'blatt','Ahhh, Schatten!','#8fd3ff']],
 'Coast & Cotton':[[24,3,5,'funke','Siehst gut aus!'],[-23,4,6,'konf','Neuer Look?'],[35,19,5,'herz','Schick!']],
 'KOK(O)S':[[0,-20,4,'konf','Disco!'],[30,-11,6,'note','Umz umz!'],[0,14,5,'blitz','Klick! Star-Foto!']],
 'CocoCare':[[-26,7,5,'blase','Mmmh, Kokos!'],[-36,4,4,'funke','Sonne kann kommen!'],[16,5,4,'kling','Klapper!']],
 'Game Lagoon':[[-34,4,5,'stern','Highscore!'],[27,13,7,'dampf','Brumm!'],[2,20,6,'funke','Zapp!']],
 'Freiluftkino':[[36,20,5,'krume','Plopp plopp!','#fff3c4'],[0,24,4.5,'blitz','Film ab!'],[-29,-9,4.5,'blatt','Raschel!','#ff8ab4'],[0,-1,4,'ball','Weicher Sitz!','#ff9f1c']],
 'Café Miau':[[-26,9,4,'herz','Schnurrr …'],[-33,-12,3.6,'herz','Miau!'],[-36,-1,4,'herz','Mau?'],[23,20,4,'ball','Miau!','#f5d13d']],
 'Föhn & Flut':[[24,7,5,'funke','Wow, diese Haare!'],[34,11,4.5,'dampf','Pffft!'],[-39,24,5,'blatt','Raschel!','#5cb85c']],
 'Matcha Café':[[-38,5,6,'blatt','','#ffb3cf'],[-25,12,4,'dampf','Mmmh, Matcha!'],[-34,20,4,'tropf','Klonk!'],[34,21,4,'funke','']],
 'Palm Court':[[-37,14,4.5,'ball','Plopp!','#d8f03c'],[35,5,5,'blase','Vitamine!'],[28,-10,5,'note','Ruhe, bitte!']],
 'Bizeps-Bucht':[[31,-21,5,'stern','Bämm!'],[0,-33,4,'kling','Tick tack!'],[52,23,5,'blase','Shake it!'],[54,-31,6,'kling','Klack!']],
 'Kiosk Kunterbunt':[[-30.5,4,4.5,'dampf','Brrr, Eis!'],[-51,4,4.5,'blatt','Raschel!','#dff1ff']],
 'Boba Beach':[[-10.5,6,4.5,'blase','Blubb!'],[11,12,4,'ball','Plumps!','#b48cf0']],
 'Porto Pizza':[[31,8,4,'krume','Mampf!','#e8b54a'],[50,8,4,'herz','Mamma mia!']],
 'Golden Pearl':[[-35,-18,9,'funke','Perle poliert!'],[35,-18,9,'funke','Glänzt!'],[0,71,15,'tropf','Plitsch platsch!'],[-100,8,10,'blatt','Raschel!','#5cb85c']],
 'Muschelpalast':[[-36,33,6,'note','Roarrr!'],[36,33,6,'note','Mini-Roar!'],[-55,50,13,'tropf','Platsch!'],[55,50,13,'tropf','Platsch!']],
 'Lagerfeuer':[[0,0,9,'funke','Knister!']]};
let NETTP=null;const NETTL=[],NETTZ=new Map();
function nettPunkte(){if(NETTP)return NETTP;const L=[];for(const [n,A] of Object.entries(NETT)){const g=GEB.find(q=>q.name===n),k=KSHOPS.find(q=>q.name===n);let x,y,da=()=>true;
  if(g){x=g.cx;y=g.cy;da=()=>!g.at||limit>=g.at;}else if(k){x=k.cx;y=k.cy;da=()=>exDa(k);}else if(n==='Meerkauf'){x=MKT.cx;y=MKT.cy;da=()=>exDa(MKT);}else if(n==='Bizeps-Bucht'){x=GYM.x;y=GYM.cy;da=()=>KOKV.open;}else if(n==='Golden Pearl'){x=GP.X;y=GP.Y;da=()=>KOKV.open;}else if(n==='Muschelpalast'){x=0;y=0;}else if(n==='Lagerfeuer'){x=KOKV.x;y=KOKV.y;da=()=>KOKV.open;}else{x=KI.x;y=KI.cy;}
  for(const a of A)L.push({n,x:x+a[0],y:y+a[1],r:a[2],w:a[3],t:a[4],f:a[5],da});}return NETTP=L;}
function nettTap(wx,wy){if(BOOT||GROWK!=null||cam.z*S<6)return false;let b=null,bd=9;for(const q of nettPunkte()){const d=Math.hypot(q.x-wx,q.y-wy)/Math.max(q.r,14/cam.z);if(d<1&&d<bd&&q.da()){bd=d;b=q;}}if(!b)return false;
 /* Personen, eigene Haustiere und Schilder gehen vor */const m=bd*Math.max(b.r,14/cam.z);if(TAPS.some(([x,y,q])=>q!==WK.me&&Math.hypot(x-wx,y-3-wy)<Math.min(6,m+1))||jobAt(wx,wy)||ideeAt(wx,wy)||eigAt(wx,wy))return false;
 if(NETTL.some(e=>e.q===b&&T-e.t0<.9))return true;NETTL.push({q:b,t0:T,s:Math.random()*99});if(NETTL.length>5)NETTL.shift();try{navigator.vibrate&&navigator.vibrate(12);}catch(e){}kick();return true;}
/* kleine Bildchen einmal zeichnen, dann nur noch kopieren */
function nettBild(w,f){const k=w+(f||'');let v=NETTZ.get(k);if(v)return v;v=document.createElement('canvas');v.width=v.height=96;const c=v.getContext('2d');c.translate(48,48);c.scale(40,40);c.lineJoin=c.lineCap='round';c.lineWidth=.14;c.strokeStyle='#2a1b12';const P=(d,col)=>{const p=new Path2D(d);if(col){c.fillStyle=col;c.fill(p);}c.stroke(p);};
 if(w==='herz'){P('M0 .85C-1.1.1-1-.75-.45-.75C-.15-.75 0-.5 0-.35C0-.5.15-.75.45-.75C1-.75 1.1.1 0 .85Z','#ff5c8a');c.fillStyle='rgba(255,255,255,.75)';c.beginPath();c.ellipse(-.42,-.38,.16,.1,-.6,0,TAU);c.fill();}
 else if(w==='note'){c.strokeStyle='#fff';c.lineWidth=.42;P('M-.25.55L-.25-.75L.6-.9L.6.35','');for(const [x,y] of[[-.45,.58],[.4,.4]]){c.beginPath();c.ellipse(x,y,.25,.19,-.3,0,TAU);c.stroke();}c.strokeStyle='#2a1b12';c.lineWidth=.14;P('M-.25.55L-.25-.75L.6-.9L.6.35','');for(const [x,y] of[[-.45,.58],[.4,.4]]){c.fillStyle='#8a5ae0';c.beginPath();c.ellipse(x,y,.25,.19,-.3,0,TAU);c.fill();c.stroke();}}
 else if(w==='tropf'){P('M0-.85C.35-.3.6.05.6.35A.6.55 0 0 1-.6.35C-.6.05-.35-.3 0-.85Z','#5cc8f5');c.fillStyle='rgba(255,255,255,.85)';c.beginPath();c.ellipse(-.22,.3,.1,.2,.3,0,TAU);c.fill();}
 else if(w==='blatt'){P('M-.8.5C-.8-.4 0-.8.85-.7C.8.2.2.8-.8.5Z',f||'#5cb85c');c.beginPath();c.moveTo(-.7,.45);c.quadraticCurveTo(0,.1,.55,-.45);c.stroke();}
 else if(w==='stern'||w==='funke'){let d='';const z=w==='stern'?5:4,i=w==='stern'?.42:.24;for(let a=0;a<z*2;a++){const R=a%2?i:.9,u=a/z*Math.PI-Math.PI/2;d+=(a?'L':'M')+(Math.cos(u)*R).toFixed(3)+' '+(Math.sin(u)*R).toFixed(3);}if(w==='funke')c.lineWidth=.1;P(d+'Z',w==='stern'?'#ffd23f':'#fff3a8');}
 else if(w==='blase'){c.fillStyle='rgba(190,235,255,.55)';c.strokeStyle='rgba(60,130,180,.9)';c.lineWidth=.1;c.beginPath();c.arc(0,0,.75,0,TAU);c.fill();c.stroke();c.fillStyle='#fff';c.beginPath();c.ellipse(-.3,-.32,.2,.13,-.6,0,TAU);c.fill();}
 else if(w==='dampf'){const g=c.createRadialGradient(0,0,.1,0,0,.95);g.addColorStop(0,'rgba(255,255,255,.95)');g.addColorStop(1,'rgba(255,255,255,0)');c.fillStyle=g;c.beginPath();c.arc(0,0,.95,0,TAU);c.fill();}
 else if(w==='krume'){P('M-.6-.2C-.5-.7.3-.75.6-.35C.85.1.5.6 0 .6C-.5.6-.8.25-.6-.2Z',f||'#c8853a');}
 else if(w==='ball'){c.fillStyle=f||'#ff5c8a';c.beginPath();c.arc(0,0,.8,0,TAU);c.fill();c.stroke();c.strokeStyle='rgba(255,255,255,.8)';c.beginPath();c.arc(-1.1,0,1,-.7,.7);c.moveTo(.35,-.65);c.arc(1.1,0,1,Math.PI+.7,Math.PI-.7,true);c.stroke();}
 else if(w==='nuss'){c.fillStyle='#7a4a26';c.beginPath();c.arc(0,0,.8,0,TAU);c.fill();c.stroke();c.fillStyle='#2a1b12';for(const [x,y] of[[-.22,-.2],[.22,-.2],[0,.15]]){c.beginPath();c.arc(x,y,.11,0,TAU);c.fill();}}
 else{c.fillStyle=f||'#ffd23f';c.fillRect(-.6,-.32,1.2,.64);c.strokeRect(-.6,-.32,1.2,.64);}
 NETTZ.set(k,v);return v;}
function nettZ(c){/* dezentes Funkeln in der Nähe, damit man merkt, dass man hier tippen kann */
 if(WK.on&&!REDUCED&&cam.z*S>=6){const P=nettPunkte();for(let i=0;i<P.length;i++){const q=P[i];if(Math.abs(q.x-WK.x)>42||Math.abs(q.y-WK.y)>48)continue;const u=(T+hash(i,77)*7)%7;if(u>.8||!q.da())continue;const g=Math.sin(u/.8*Math.PI)*1.5;c.globalAlpha=.9;c.drawImage(nettBild('funke'),q.x+q.r*.45-g,q.y-q.r*.5-g,g*2,g*2);c.globalAlpha=1;}}
 for(let i=NETTL.length-1;i>=0;i--){const e=NETTL[i],q=e.q,a=T-e.t0;if(!(a<1.7)||a<0){NETTL.splice(i,1);continue;}const u=a/1.7,x=q.x,y=q.y,r=q.r,G=Math.max(.8,Math.min(2.1,r/5)),h=k=>hash(k+Math.floor(e.s),k*3+5);
  /* das Ding selbst wackelt: weiche Kopie des Bildausschnitts */
  if(a<.6&&!REDUCED){try{const m=c.getTransform(),K=c.canvas,X=Math.floor(m.a*(x-r*1.2)+m.e),Y=Math.floor(m.d*(y-r*1.2)+m.f),w=Math.ceil(m.a*r*2.4),B=nettZ.cv||(nettZ.cv=document.createElement('canvas'));if(w>8&&w<900&&X>=0&&Y>=0&&X+w<=K.width&&Y+w<=K.height){if(B.width!==w||B.height!==w)B.width=B.height=w;const o=B.getContext('2d');o.setTransform(1,0,0,1,0,0);o.globalCompositeOperation='copy';o.drawImage(K,X,Y,w,w,0,0,w,w);o.globalCompositeOperation='destination-in';const g=o.createRadialGradient(w/2,w/2,w*.28,w/2,w/2,w*.5);g.addColorStop(0,'#000');g.addColorStop(1,'rgba(0,0,0,0)');o.fillStyle=g;o.fillRect(0,0,w,w);const d=1-a/.6,z=Math.sin(a*32)*.09*d;c.save();c.translate(x,y+r);c.rotate(Math.sin(a*26)*.05*d);c.scale(1+z,1-z);c.drawImage(B,-r*1.2,-r*2.2,r*2.4,r*2.4);c.restore();}}catch(z){}}
  c.save();const b=nettBild(q.w==='konf'||q.w==='kling'||q.w==='blitz'?'funke':q.w,q.f),put=(B,px,py,g,al,ro)=>{if(al<=0||g<=0)return;c.globalAlpha=Math.min(1,al);if(ro){c.save();c.translate(px,py);c.rotate(ro);c.drawImage(B,-g,-g,g*2,g*2);c.restore();}else c.drawImage(B,px-g,py-g,g*2,g*2);};
  if(REDUCED)put(b,x,y-r,1.8*G,1);
  else if(q.w==='herz'||q.w==='note')for(let k=0;k<5;k++){const v=u*1.35-k*.09;if(v>0&&v<1)put(b,x+(h(k)-.5)*r*1.8+Math.sin(v*6+k)*1.1,y-r*.4-v*11*G,(1.1+h(k+9)*.8)*G*Math.min(1,v*6),(1-v)*1.6,Math.sin(v*5+k)*.25);}
  else if(q.w==='tropf'||q.w==='krume'||q.w==='stern'){if(q.w==='tropf'&&u<.7){c.strokeStyle='rgba(255,255,255,'+(.8*(1-u/.7)).toFixed(2)+')';c.lineWidth=.45;c.beginPath();c.ellipse(x,y+r*.3,r*(.3+u*1.4),r*(.12+u*.55),0,0,TAU);c.stroke();}for(let k=0;k<9;k++){const v=Math.min(1,a/(.75+h(k)*.35)),w=(h(k+20)-.5)*2;put(b,x+w*r*1.35*v,y-Math.sin(v*Math.PI)*(5+h(k+5)*6)*G+v*r*.6,(.65+h(k+9)*.6)*G,(1-v)*3,q.w==='tropf'?0:v*6*w);}}
  else if(q.w==='blatt')for(let k=0;k<8;k++){const v=u*1.2-h(k)*.2;if(v>0&&v<1)put(b,x+(h(k+3)-.5)*r*2.2+Math.sin(v*7+k)*2,y-r*1.1+v*r*2.1,(.8+h(k+9)*.5)*G,(1-v)*2.5,Math.sin(v*6+k)*1.2);}
  else if(q.w==='blase'||q.w==='dampf')for(let k=0;k<7;k++){const v=u*1.25-k*.06;if(v>0&&v<1)put(b,x+(h(k)-.5)*r*1.3+Math.sin(v*5+k)*1.2,y-r*.3-v*9*G,(q.w==='dampf'?1+v*2.6:.7+h(k+9)*.9)*G,(q.w==='dampf'?.9:1.8)*(1-v));}
  else if(q.w==='ball'||q.w==='nuss'){const R=h(1)<.5?-1:1,v=Math.min(1,a/1.35),yy=Math.abs(Math.cos(v*Math.PI*2.5))*(1-v)*10*G;put(b,x+R*v*r*1.5,y+r*.5-yy-1.4,1.7*G,(1-u)*4,R*v*9);}
  else if(q.w==='konf')for(let k=0;k<16;k++){const v=Math.min(1,a/(.9+h(k)*.6)),w=(h(k+20)-.5)*2;put(nettBild('konf',['#ff5c8a','#ffd23f','#3fc0c8','#9b6bff','#7dff5a'][k%5]),x+w*r*1.7*v,y-Math.sin(v*Math.PI*.75)*11*G+v*v*7,.75*G,(1-v)*3,v*9*w);}
  else if(q.w==='kling'){for(let k=0;k<3;k++){const v=(a-k*.13)/.6;if(v>0&&v<1){c.globalAlpha=1-v;c.strokeStyle='#ffd23f';c.lineWidth=.6;c.beginPath();c.arc(x,y-r*.3,r*.5+v*r*.9,-2.5,-.65);c.stroke();}}put(b,x+r*.6,y-r*.9,1.3*G*Math.sin(Math.min(1,u*1.6)*Math.PI),1);}
  else{if(q.w==='blitz'&&a<.22){c.globalAlpha=.75*(1-a/.22);const g=c.createRadialGradient(x,y,0,x,y,r*3);g.addColorStop(0,'#fff');g.addColorStop(1,'rgba(255,255,255,0)');c.fillStyle=g;c.beginPath();c.arc(x,y,r*3,0,TAU);c.fill();}for(let k=0;k<7;k++){const v=u*1.5-h(k)*.5;if(v>0&&v<1)put(b,x+(h(k+3)-.5)*r*2.3,y+(h(k+6)-.6)*r*2,(1+h(k+9))*G*Math.sin(v*Math.PI),1,v);}}
  if(q.t){const s=2.5*Math.max(1,Math.min(1.6,9/(cam.z*2.5))),v=Math.min(1,a/.16);c.globalAlpha=Math.min(1,(1.7-a)*3.5);c.font='900 '+s+'px '+FONT;c.textAlign='center';const tw=c.measureText(q.t).width+s*1.1,ty=y-r-s*2.1-u*1.6;c.translate(x,ty);c.scale(v,v);c.fillStyle='#fff';c.strokeStyle='#2a1b12';c.lineWidth=s*.13;c.lineJoin='round';c.beginPath();c.roundRect(-tw/2,-s*.95,tw,s*1.75,s*.85);c.fill();c.stroke();c.beginPath();c.moveTo(-s*.35,s*.74);c.lineTo(0,s*1.3);c.lineTo(s*.35,s*.74);c.fill();c.beginPath();c.moveTo(-s*.35,s*.8);c.lineTo(0,s*1.3);c.lineTo(s*.35,s*.8);c.stroke();c.fillStyle='#2a1b12';c.fillText(q.t,0,s*.32);}
  c.restore();if(REDUCED)setTimeout(kick,200);}}
