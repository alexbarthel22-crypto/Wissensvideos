/* 24.12. v2: bewusst wenig Details – Muschel, Tor, Krone, Perle. Läuft in der Startseite (nutzt palShell, PGO) */
(()=>{const N=2160,e=document.createElement('canvas');e.width=e.height=N;e.id='profil';document.body.append(e);
const c=e.getContext('2d');c.scale(2,2);c.lineJoin=c.lineCap='round';const T2=Math.PI*2,OUT='#4a2413';
const rad=(x,y,r0,r1,...s)=>{const g=c.createRadialGradient(x,y,r0,x,y,r1);s.forEach(([o,f])=>g.addColorStop(o,f));return g;},lin=(y0,y1,...s)=>{const g=c.createLinearGradient(0,y0,0,y1);s.forEach(([o,f])=>g.addColorStop(o,f));return g;};
/* Meer mit weichem Schein */c.fillStyle=rad(540,520,120,760,[0,'#a8f4ec'],[.45,'#3fc9d6'],[1,'#0f7fb4']);c.fillRect(0,0,1080,1080);
c.translate(540,548);c.scale(.89,.89);c.translate(-540,-540);
/* Sandinsel */const insel=(rx,ry,f)=>{c.fillStyle=f;c.beginPath();c.ellipse(540,850,rx,ry,0,0,T2);c.fill();};insel(500,172,'rgba(255,255,255,.35)');insel(470,150,'#fff');insel(448,134,lin(716,984,[0,'#fff0c4'],[1,'#e9bd74']));
c.fillStyle='rgba(120,74,30,.28)';c.beginPath();c.ellipse(540,868,372,62,0,0,T2);c.fill();
/* Muschel: 7 breite Rippen */const cx=540,cy=838,R=404,b=50,n=7,a0=-3.02,W=2.9/n,P=(a,r)=>[cx+Math.cos(a)*r,cy+Math.sin(a)*r];
palShell(c,cx,cy,R,b,n);c.strokeStyle=OUT;c.lineWidth=62;c.stroke();c.fillStyle=rad(cx,cy,40,R*1.12,[0,'#fff6ee'],[.4,'#ffd3da'],[.75,'#ff9dbd'],[1,'#ee6c9c']);c.fill();
c.save();c.clip();for(let i=0;i<n;i++){const s=a0+W*i;for(const [u,v,f] of[[0,.2,'rgba(190,40,100,.3)'],[.36,.62,'rgba(255,255,255,.5)']]){c.fillStyle=f;c.beginPath();c.moveTo(cx,cy);c.lineTo(...P(s+W*u,R*1.25));c.lineTo(...P(s+W*v,R*1.25));c.closePath();c.fill();}}c.restore();
palShell(c,cx,cy,R,b,n);c.strokeStyle=PGO(c,cx-R,cy-R,cx+R*.7,cy);c.lineWidth=40;c.stroke();c.strokeStyle='rgba(255,248,205,.9)';c.lineWidth=8;c.stroke();
/* Sockel */c.fillStyle=PGO(c,0,800,0,890);c.strokeStyle=OUT;c.lineWidth=12;c.beginPath();c.roundRect(150,806,780,74,30);c.fill();c.stroke();c.strokeStyle='rgba(255,248,205,.85)';c.lineWidth=7;c.beginPath();c.moveTo(182,826);c.lineTo(898,826);c.stroke();
/* Tor */const tor=(w,h,f)=>{c.fillStyle=f;c.beginPath();c.moveTo(540-w,880);c.lineTo(540-w,880-h+w);c.arc(540,880-h+w,w,Math.PI,0);c.lineTo(540+w,880);c.closePath();c.fill();};
tor(118,278,OUT);tor(106,266,PGO(c,440,610,640,880));tor(76,234,OUT);tor(68,226,lin(650,880,[0,'#c9793a'],[1,'#7a3d18']));c.strokeStyle=OUT;c.lineWidth=8;c.beginPath();c.moveTo(540,656);c.lineTo(540,878);c.stroke();for(const s of[-1,1]){c.fillStyle='#ffd867';c.beginPath();c.arc(540+s*20,784,9,0,T2);c.fill();}
/* Krone */const krone=()=>{c.beginPath();c.moveTo(384,408);c.lineTo(356,246);c.lineTo(456,322);c.lineTo(540,226);c.lineTo(624,322);c.lineTo(724,246);c.lineTo(696,408);c.quadraticCurveTo(540,440,384,408);c.closePath();};
krone();c.strokeStyle=OUT;c.lineWidth=26;c.stroke();c.fillStyle=PGO(c,380,230,700,420);c.fill();c.strokeStyle='rgba(255,248,205,.9)';c.lineWidth=8;c.beginPath();c.moveTo(396,372);c.quadraticCurveTo(540,402,684,372);c.stroke();
const kugel=(x,y,r,l)=>{c.fillStyle=OUT;c.beginPath();c.arc(x,y,r+l,0,T2);c.fill();c.fillStyle=rad(x-r*.3,y-r*.35,r*.05,r*1.5,[0,'#fff'],[.45,'#f3e9ff'],[.8,'#c3a9f0'],[1,'#8f74cc']);c.beginPath();c.arc(x,y,r,0,T2);c.fill();c.fillStyle='rgba(255,255,255,.95)';c.beginPath();c.ellipse(x-r*.36,y-r*.42,r*.26,r*.17,-.7,0,T2);c.fill();};
kugel(356,240,21,9);kugel(724,240,21,9);c.fillStyle='#e8467c';c.strokeStyle=OUT;c.lineWidth=7;c.beginPath();c.moveTo(540,316);c.lineTo(566,348);c.lineTo(540,380);c.lineTo(514,348);c.closePath();c.fill();c.stroke();
/* Perle */kugel(540,170,88,13);
/* zwei Funken */const stern=(x,y,r,f)=>{c.fillStyle=f;c.beginPath();for(let i=0;i<4;i++){const a=i/4*T2-Math.PI/2,b=a+Math.PI/4;c.lineTo(x+Math.cos(a)*r,y+Math.sin(a)*r);c.quadraticCurveTo(x+Math.cos(b)*r*.16,y+Math.sin(b)*r*.16,x+Math.cos(a+Math.PI/2)*r,y+Math.sin(a+Math.PI/2)*r);}c.closePath();c.fill();};stern(214,316,54,'#fff');stern(858,330,44,'#ffe27a');})();
