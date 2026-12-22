#version 300 es
precision highp float;
uniform vec2 uRes; uniform float uObj,uSkala,uFuss,uYaw,uT; uniform vec3 uC1,uC2;
out vec4 o;
#define PI 3.14159265
mat2 R(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}
float hash(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float noise(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);
 return mix(mix(mix(hash(i),hash(i+vec3(1,0,0)),f.x),mix(hash(i+vec3(0,1,0)),hash(i+vec3(1,1,0)),f.x),f.y),mix(mix(hash(i+vec3(0,0,1)),hash(i+vec3(1,0,1)),f.x),mix(hash(i+vec3(0,1,1)),hash(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fbm(vec3 p){return .5*noise(p)+.25*noise(p*2.1+3.)+.125*noise(p*4.3+7.)+.0625*noise(p*8.7+1.);}
float smin(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
float box(vec3 p,vec3 b,float r){vec3 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.)-r;}
float zyl(vec3 p,float r,float h,float e){vec2 d=abs(vec2(length(p.xz),p.y))-vec2(r,h)+e;return min(max(d.x,d.y),0.)+length(max(d,0.))-e;}
float keg(vec3 p,float r1,float r2,float h){float q=length(p.xz);float k=(p.y+h)/(2.*h);float r=mix(r1,r2,clamp(k,0.,1.));return max((q-r)*(2.*h/length(vec2(2.*h,r1-r2))),abs(p.y)-h);}
float cap(vec3 p,vec3 a,vec3 b,float r1,float r2){vec3 pa=p-a,ba=b-a;float h=clamp(dot(pa,ba)/dot(ba,ba),0.,1.);return length(pa-ba*h)-mix(r1,r2,h);}
float ell(vec3 p,vec3 r){float k0=length(p/r),k1=length(p/(r*r));return k0*(k0-1.)/k1;}
float tor(vec3 p,float r,float d){return length(vec2(length(p.xz)-r,p.y))-d;}
vec2 mm(vec2 a,vec2 b){return a.x<b.x?a:b;}
// Material: 1 Wand 2 Dachziegel 3 Holz 4 Glas 5 weiss 6 Stroh 7 Stoff gestreift 8 Gold 9 Blatt 10 Stamm 11 Stein 12 Wasser 13 Muschel 14 Perle 15 Tuer 16 Haut 17 Kleidung 18 dunkel 19 Glut 20 Bluete 21 Leuchtturm 22 Hose 23 Zeltstoff
vec2 fen(vec3 p,vec3 c,vec2 s){p-=c;vec2 r=vec2(box(p,vec3(s,.02),.006),4.);float f=box(p,vec3(s+.035,.03),.012);f=max(f,-box(p,vec3(s-.004,.2),0.));f=min(f,min(box(p,vec3(.012,s.y,.027),.004),box(p,vec3(s.x,.012,.027),.004)));r=mm(r,vec2(f,5.));return mm(r,vec2(box(p+vec3(0,s.y+.05,-.03),vec3(s.x+.06,.018,.05),.01),5.));}
vec2 tuer(vec3 p,vec3 c,vec2 s){p-=c;float b=max(box(p,vec3(s.x,s.y,.03),.01),0.*p.x);float ru=length(vec2(p.x,max(p.y-s.y*.55,0.)));float d=max(b,ru-s.x);vec2 r=vec2(d,15.);float d2=max(box(p+vec3(0,0,.01),vec3(s.x+.04,s.y+.03,.03),.01),ru-s.x-.04);r=mm(r,vec2(d2,5.));return mm(r,vec2(length(p-vec3(s.x*.6,-.05,.04))-.02,8.));}
float giebel(vec3 p,float ht,float k,float w,float l,float d){vec2 q=vec2(abs(p.x),p.y-ht);vec2 n=normalize(vec2(k,1.));float s=abs(dot(q,n)+d)-d;return max(max(s,abs(p.z)-l),abs(p.x)-w);}
float walm(vec3 p,float ht,float k,vec2 w,float d,float sx){float a=dot(vec2(max(abs(p.x)-sx,0.),p.y-ht),normalize(vec2(k,1.))),b=dot(vec2(abs(p.z),p.y-ht),normalize(vec2(k*w.x/(w.y+.001)*(w.x-sx)/w.x,1.)));float s=max(a,b);s=abs(s+d)-d;return max(s,max(abs(p.x)-w.x,abs(p.z)-w.y));}
float fan(vec3 m,float gr,float dk){float aw=atan(m.x,m.y),rl=length(m.xy);float rand=gr*(1.+.045*cos(aw*14.));float fl=max(rl-rand,(abs(aw)-1.15)*rl);float t=dk*sqrt(max(0.,1.-pow(rl/gr/1.05,2.)*.75))*(1.+.20*cos(aw*14.));return length(max(vec2(fl,abs(m.z)-t),0.))+min(max(fl,abs(m.z)-t),0.);}
vec2 topf(vec3 p){vec2 r=vec2(keg(p-vec3(0,.07,0),.06,.085,.07),2.);r=mm(r,vec2(length(p-vec3(0,.19,0))-.10-.02*noise(p*28.),9.));vec3 q=p-vec3(0,.19,0);float b=1e3;for(int i=0;i<5;i++){float a=float(i)*1.26;b=min(b,length(q-vec3(cos(a)*.075,.055+.02*sin(a*3.),sin(a)*.075))-.026);}return mm(r,vec2(b,20.));}
vec2 busch(vec3 p,float s){p/=s;float d=length(p-vec3(0,.16,0))-.20;d=smin(d,length(p-vec3(.17,.12,.04))-.15,.05);d=smin(d,length(p-vec3(-.17,.13,.02))-.16,.05);d-=.028*noise(p*26.);vec2 r=vec2(d*s*.8,9.);float b=1e3;for(int i=0;i<7;i++){float a=float(i)*.9+.3;vec3 c=vec3(cos(a)*.21,.20+.09*sin(a*2.3),.09+.10*sin(a));b=min(b,length(p-c)-.030);}return mm(r,vec2(b*s,20.));}
vec2 szene(vec3 p){
 vec2 r=vec2(1e3,0.);int ob=int(uObj+.5);
 if(ob==1){ // Zelt
  float k=dot(vec2(abs(p.x),p.y-1.18),normalize(vec2(1.55,1.)));float d=max(max(abs(k+.02)-.02,abs(p.z)-.72),-p.y);d=max(d,-(max(max(k+.14,-(p.z)),-1.)+0.)*0.-1e3*0.);r=vec2(d,23.);
  float vo=max(max(k+.03,abs(p.z-.69)-.012),-(abs(p.x)-.30+.24*(p.y)));r=mm(r,vec2(max(vo,-p.y),23.));
  r=mm(r,vec2(max(max(k+.03,abs(p.z+.69)-.012),-p.y),23.)); r=mm(r,vec2(cap(p,vec3(0,1.17,-.80),vec3(0,1.17,.80),.025,.025),3.));r=mm(r,vec2(cap(p,vec3(0,0,.74),vec3(0,1.2,.74),.022,.022),3.));
  r=mm(r,vec2(box(p-vec3(0,.03,.1),vec3(.62,.03,.55),.01),7.));
  vec3 q=p-vec3(.95,0,.75);for(int i=0;i<7;i++){float a=float(i)*.898;r=mm(r,vec2(length(q-vec3(cos(a)*.20,.03,sin(a)*.20))-.062,11.));}
  r=mm(r,vec2(min(cap(q,vec3(-.13,.05,.05),vec3(.13,.08,-.05),.035,.03),cap(q,vec3(-.05,.05,-.12),vec3(.06,.09,.12),.035,.03)),3.));r=mm(r,vec2(max(ell(q-vec3(0,.17,0),vec3(.085,.18,.085))-.02*noise(q*16.),-1.),19.));
  r=mm(r,topf(p-vec3(-1.05,0,.55)));
 } else if(ob==2){ // Strohhuette auf Stelzen
  for(int i=0;i<4;i++){vec2 s=vec2(i<2?-.72:.72,(i%2)==0?-.52:.62);r=mm(r,vec2(cap(p,vec3(s.x,0,s.y),vec3(s.x,.35,s.y),.06,.06),3.));}
  r=mm(r,vec2(box(p-vec3(0,.34,.10),vec3(.95,.045,.80),.015),3.));r=mm(r,vec2(box(p-vec3(0,.87,-.08),vec3(.70,.52,.50),.02),3.));
  float dr=walm(p-vec3(0,0,-.05),2.22,1.02,vec2(.98,.78),.08,.14);dr-=.02*noise(vec3(p.x*24.,p.y*5.,p.z*24.));r=mm(r,vec2(dr*.7,6.));
  r=mm(r,tuer(p,vec3(-.22,.70,.43),vec2(.17,.32)));r=mm(r,fen(p,vec3(.34,.84,.43),vec2(.17,.15)));
  r=mm(r,vec2(box(p-vec3(-.22,.17,1.02),vec3(.22,.03,.14),.01),3.));r=mm(r,vec2(box(p-vec3(-.22,.07,1.22),vec3(.22,.03,.14),.01),3.));
  vec3 q=p-vec3(.98,.55,.62);q.xy=R(.16)*q.xy;r=mm(r,vec2(ell(q,vec3(.155,.58,.035))*.8,7.));
  r=mm(r,topf(p-vec3(.62,.38,.72)));r=mm(r,busch(p-vec3(-1.02,0,.55),.9));
 } else if(ob==3){ // Strandhaus
  float w=max(box(p-vec3(0,.85,-.05),vec3(.82,.82,.72),.01),dot(vec2(abs(p.x),p.y-1.72),normalize(vec2(.82,1.))));r=vec2(w,1.);
  r=mm(r,vec2(giebel(p-vec3(0,0,-.02),1.86,.82,1.02,.92,.045),2.));r=mm(r,vec2(giebel(p-vec3(0,0,-.02),1.80,.82,1.045,.95,.02),5.));
  r=mm(r,vec2(box(p-vec3(0,.05,.10),vec3(.95,.06,.95),.015),11.));
  r=mm(r,vec2(box(p-vec3(.45,1.62,-.35),vec3(.11,.38,.11),.01),11.));r=mm(r,vec2(box(p-vec3(.45,2.0,-.35),vec3(.14,.035,.14),.01),5.));
  r=mm(r,tuer(p,vec3(0,.46,.68),vec2(.17,.36)));r=mm(r,fen(p,vec3(-.50,.55,.68),vec2(.15,.17)));r=mm(r,fen(p,vec3(.50,.55,.68),vec2(.15,.17)));r=mm(r,fen(p,vec3(0,1.24,.68),vec2(.15,.15)));
  vec3 v=p-vec3(0,1.0,.90);v.yz=R(.42)*v.yz;r=mm(r,vec2(box(v,vec3(.42,.02,.24),.01),7.));r=mm(r,vec2(min(cap(p,vec3(-.36,.1,1.04),vec3(-.36,.92,1.04),.025,.025),cap(p,vec3(.36,.1,1.04),vec3(.36,.92,1.04),.025,.025)),5.));
  float za=1e3;vec3 q=p-vec3(0,.14,1.22);float zx=(fract(q.x/.14)-.5)*.14;if(abs(p.x)>.24)za=max(box(vec3(zx,q.y,q.z),vec3(.035,.15,.016),.008),abs(q.x)-1.05);za=min(za,max(box(q-vec3(0,.04,0),vec3(1.05,.018,.012),.005),.24-abs(p.x)));r=mm(r,vec2(za,5.));
  r=mm(r,busch(p-vec3(-.92,0,.92),.75));r=mm(r,busch(p-vec3(.95,0,.90),.8));
 } else if(ob==4){ // Villa mit Pool
  r=vec2(box(p-vec3(-.12,.95,-.25),vec3(.98,.95,.72),.02),1.);r=mm(r,vec2(box(p-vec3(-.12,.97,-.25),vec3(1.02,.035,.76),.01),5.));
  r=mm(r,vec2(walm(p-vec3(-.12,0,-.25),2.62,.72,vec2(1.22,.96),.05,.35),2.));
  r=mm(r,vec2(box(p-vec3(.95,.52,-.05),vec3(.42,.52,.55),.02),1.));r=mm(r,vec2(box(p-vec3(.95,1.06,-.05),vec3(.47,.04,.60),.01),5.));
  for(int i=0;i<3;i++){float x=-.75+float(i)*.62;r=mm(r,fen(p,vec3(x,1.42,.48),vec2(.17,.20)));}
  r=mm(r,tuer(p,vec3(-.13,.42,.48),vec2(.20,.40)));r=mm(r,fen(p,vec3(-.75,.50,.48),vec2(.17,.22)));r=mm(r,fen(p,vec3(.50,.50,.48),vec2(.16,.22)));r=mm(r,fen(p,vec3(1.0,.52,.51),vec2(.22,.24)));
  r=mm(r,vec2(box(p-vec3(-.13,.99,.66),vec3(.62,.035,.22),.01),5.));float bx=(fract((p.x)/.11)-.5)*.11;r=mm(r,vec2(max(box(vec3(bx,p.y-1.12,p.z-.86),vec3(.014,.11,.014),.004),abs(p.x+.13)-.60),5.));r=mm(r,vec2(box(p-vec3(-.13,1.23,.86),vec3(.62,.018,.022),.006),5.));
  r=mm(r,vec2(min(zyl(p-vec3(-.70,.5,.80),.04,.5,.01),zyl(p-vec3(.44,.5,.80),.04,.5,.01)),5.));
  vec3 q=p-vec3(.62,.02,1.28);r=mm(r,vec2(max(box(q,vec3(.68,.06,.38),.05),-box(q-vec3(0,.05,0),vec3(.58,.09,.28),.05)),5.));r=mm(r,vec2(box(q-vec3(0,.0,0),vec3(.59,.035,.29),.03),12.));
  r=mm(r,busch(p-vec3(-1.10,0,.70),.9));r=mm(r,topf(p-vec3(-.42,0,.98)));r=mm(r,topf(p-vec3(-.95,1.07-1.07,1.15)));
 } else if(ob==5){ // Muschelpalast
  r=vec2(box(p-vec3(0,.12,.05),vec3(1.50,.12,.95),.03),11.);r=mm(r,vec2(box(p-vec3(0,.98,-.15),vec3(.90,.80,.62),.02),1.));r=mm(r,vec2(box(p-vec3(0,1.80,-.15),vec3(.97,.05,.69),.02),8.));
  float x2=abs(p.x);vec3 a=vec3(x2,p.yz);
  r=mm(r,vec2(zyl(a-vec3(1.15,1.15,.05),.32,1.0,.02),1.));r=mm(r,vec2(tor(a-vec3(1.15,2.12,.05),.33,.045),8.));r=mm(r,vec2(tor(a-vec3(1.15,1.25,.05),.325,.025),8.));r=mm(r,vec2(keg(a-vec3(1.15,2.55,.05),.42,.01,.42)*.9,2.));r=mm(r,vec2(length(a-vec3(1.15,3.0,.05))-.06,8.));
  r=mm(r,vec2(zyl(p-vec3(0,2.05,-.20),.52,.25,.02),1.));r=mm(r,vec2(tor(p-vec3(0,2.28,-.20),.53,.04),8.));float ku=max(ell(p-vec3(0,2.28,-.20),vec3(.52,.66,.52)),2.28-p.y);r=mm(r,vec2(ku-.012*cos(atan(p.x,p.z+.2)*14.),2.));r=mm(r,vec2(cap(p,vec3(0,2.9,-.2),vec3(0,3.18,-.2),.03,.012),8.));r=mm(r,vec2(length(p-vec3(0,3.02,-.20))-.055,14.));
  r=mm(r,vec2(fan(p-vec3(0,1.30,.56),.50,.07)*.7,13.));r=mm(r,vec2(length(p-vec3(0,1.34,.66))-.085,14.));
  r=mm(r,tuer(p,vec3(0,.68,.50),vec2(.24,.46)));for(int i=0;i<1;i++){r=mm(r,fen(a,vec3(.60,.85,.48),vec2(.13,.24)));}
  vec3 q=a-vec3(1.15,.0,.05);r=mm(r,fen(q,vec3(0,1.62,.31),vec2(.09,.17)));r=mm(r,fen(q,vec3(0,.75,.31),vec2(.09,.17)));
  for(int i=0;i<3;i++){float f=float(i);r=mm(r,vec2(box(p-vec3(0,.20-f*.07,1.02+f*.13),vec3(.42+f*.05,.035,.12),.01),5.));}
  r=mm(r,busch(a-vec3(.78,.0,1.22),.9));
 } else if(ob==6){ // Palme
  float s=sin(uT)*.05;vec3 a=vec3(0),b=vec3(.10,.9,0),c=vec3(.34+s,1.75,.05);float d=min(cap(p,a,b,.13,.095),cap(p,b,c,.095,.075));d-=.018*abs(sin(p.y*26.));r=vec2(d*.8,10.);
  vec3 q=p-c;for(int i=0;i<3;i++){float w=float(i)*2.1+.4;r=mm(r,vec2(length(q-vec3(cos(w)*.12,-.08,sin(w)*.12))-.085,3.));}
  for(int i=0;i<9;i++){float w=float(i)*.698+.2;vec3 v=q;v.xz=R(w)*v.xz;v.x+=0.;float l=v.x,n1=1.18+.12*sin(w*5.);float h=.34*l-.62*l*l+s*l;float u=clamp(l/n1,0.,1.);float br=.21*sin(PI*pow(u,.62))+.004;float zk=.5+.5*cos(l*46.-abs(v.z)*30.);br*=1.-.32*zk*u;
   float y=v.y-h+abs(v.z)*.55;float bl=max(max(abs(y)-.012,abs(v.z)-br),max(-l,l-n1));r=mm(r,vec2(bl*.55,9.));}
 } else if(ob==7){ // Muschelbrunnen
  r=vec2(max(zyl(p-vec3(0,.16,0),1.55,.20,.05),-zyl(p-vec3(0,.30,0),1.36,.20,.03)),11.);r=mm(r,vec2(tor(p-vec3(0,.36,0),1.455,.055),8.));r=mm(r,vec2(zyl(p-vec3(0,.20,0),1.38,.05,.01),12.));
  r=mm(r,vec2(zyl(p-vec3(0,.36,0),.62,.20,.05),11.));r=mm(r,vec2(tor(p-vec3(0,.55,0),.58,.04),8.));
  vec3 q=p-vec3(0,.62,-.16);q.yz=R(-.16)*q.yz;q.z-=.24*dot(q.xy,q.xy)*.45;r=mm(r,vec2(fan(q,1.32,.085)*.55,13.));
  vec3 u=p-vec3(0,.56,.10);u.y-=.16*dot(u.xz,u.xz);r=mm(r,vec2(max(ell(u,vec3(.62,.12,.42)),-1.),13.));r=mm(r,vec2(length(p-vec3(0,.90,.20))-.235,14.));
  for(int i=0;i<6;i++){float w=float(i)*1.047+.52;vec3 c=vec3(cos(w)*1.02,.25,sin(w)*1.02);float l=clamp((length(p.xz)-.55)/.5,0.,1.);vec3 v=p;v.xz=R(w)*v.xz;float bo=.60+.55*l*1.4-1.30*l*l;float st=length(vec2(v.z,v.y-bo))-.022-.012*l;st=max(st,max(.55-v.x,v.x-1.06));r=mm(r,vec2(st*.55,12.));}
 } else if(ob==8){r=busch(p,1.);}
 else if(ob==9){ // Laterne
  r=vec2(zyl(p-vec3(0,.05,0),.11,.05,.02),18.);r=mm(r,vec2(cap(p,vec3(0),vec3(0,1.15,0),.035,.028),18.));r=mm(r,vec2(length(p-vec3(0,1.28,0))-.13,19.));r=mm(r,vec2(keg(p-vec3(0,1.43,0),.15,.03,.05),18.));
 } else if(ob==10){ // Bewohner
  float g=sin(uT)*.16;r=vec2(min(cap(p,vec3(-.07,.30,0),vec3(-.07,.05,g),.06,.05),cap(p,vec3(.07,.30,0),vec3(.07,.05,-g),.06,.05)),22.);r=mm(r,vec2(min(ell(p-vec3(-.07,.03,g+.03),vec3(.055,.035,.09)),ell(p-vec3(.07,.03,-g+.03),vec3(.055,.035,.09))),5.));
  float b=smin(ell(p-vec3(0,.46,0),vec3(.15,.20,.12)),min(cap(p,vec3(-.14,.55,0),vec3(-.20,.38,-g*.7),.045,.04),cap(p,vec3(.14,.55,0),vec3(.20,.38,g*.7),.045,.04)),.03);r=mm(r,vec2(b,17.));r=mm(r,vec2(min(length(p-vec3(-.205,.35,-g*.8))-.045,length(p-vec3(.205,.35,g*.8))-.045),16.));
  r=mm(r,vec2(length(p-vec3(0,.84,0))-.20,16.));float ha=max(length(p-vec3(0,.87,-.02))-.215,-(p.y-.86+(p.z)*.9)*.8);r=mm(r,vec2(ha,3.));r=mm(r,vec2(length(vec3(abs(p.x)-.07,p.y-.84,p.z-.185))-.026,18.));
 } else if(ob==11){ // Leuchtturm
  r=vec2(keg(p-vec3(0,1.25,0),.52,.33,1.25),21.);r=mm(r,vec2(zyl(p-vec3(0,.07,0),.68,.08,.03),11.));r=mm(r,vec2(zyl(p-vec3(0,2.52,0),.48,.045,.015),18.));r=mm(r,vec2(zyl(p-vec3(0,2.78,0),.23,.24,.02),19.));float x=1e3;for(int i=0;i<8;i++){float w=float(i)*.785;x=min(x,cap(p,vec3(cos(w)*.44,2.55,sin(w)*.44),vec3(cos(w)*.44,2.75,sin(w)*.44),.014,.014));}x=min(x,tor(p-vec3(0,2.75,0),.44,.016));r=mm(r,vec2(x,5.));r=mm(r,vec2(keg(p-vec3(0,3.17,0),.35,.01,.17),2.));r=mm(r,vec2(length(p-vec3(0,3.37,0))-.045,8.));
  r=mm(r,tuer(p,vec3(0,.42,.50),vec2(.15,.30)));r=mm(r,fen(p,vec3(0,1.32,.42),vec2(.09,.13)));r=mm(r,busch(p-vec3(-.62,0,.45),.75));
 } else if(ob==12){ // Sonnenschirm mit Liege
  r=vec2(cap(p,vec3(0),vec3(.08,1.25,0),.025,.025),5.);vec3 q=p-vec3(.08,.72,0);q.xy=R(.06)*q.xy;float s=abs(length(q*vec3(1.,1.25,1.))-.80)-.012;r=mm(r,vec2(max(s,.36-q.y)*.8,7.));vec3 l=p-vec3(.75,.16,.18);r=mm(r,vec2(box(l,vec3(.20,.03,.50),.02),7.));vec3 k=l-vec3(0,.13,-.55);k.yz=R(.75)*k.yz;r=mm(r,vec2(box(k,vec3(.20,.03,.24),.02),7.));r=mm(r,vec2(box(vec3(abs(l.x)-.16,l.y+.09,abs(l.z)-.4),vec3(.02,.08,.02),.005),3.));
 }
 else if(ob==13){ // Haengematten-Camp
  for(int i=0;i<2;i++){float x=i==0?-.85:.85;r=mm(r,vec2(cap(p,vec3(x,0,0),vec3(x*1.08,1.35,0),.07,.055)-.012*abs(sin(p.y*22.)),10.));}
  float h=.95-.55*(1.-p.x*p.x/.72);float br=.30*(1.-pow(abs(p.x)/.86,3.))+.02;float y=p.y-h-.5*p.z*p.z/(br+.05);r=mm(r,vec2(max(max(abs(y)-.018,abs(p.z)-br),abs(p.x)-.82)*.55,7.));
  float d=dot(vec2(abs(p.z),p.y-1.62),normalize(vec2(.55,1.)));r=mm(r,vec2(max(max(abs(d)-.02,abs(p.z)-.62),abs(p.x)-1.05),23.));
  r=mm(r,vec2(box(p-vec3(.55,.12,.75),vec3(.16,.12,.13),.02),3.));r=mm(r,vec2(length(p-vec3(.55,.30,.75))-.07,3.));vec3 q=p-vec3(-.35,0,.85);for(int i=0;i<7;i++){float a=float(i)*.898;r=mm(r,vec2(length(q-vec3(cos(a)*.19,.03,sin(a)*.19))-.06,11.));}r=mm(r,vec2(ell(q-vec3(0,.15,0),vec3(.08,.17,.08))-.02*noise(q*16.),19.));r=mm(r,busch(p-vec3(-1.15,0,.35),.8));
 } else if(ob==14){ // Fischerhuette
  float w=max(box(p-vec3(-.1,.62,-.1),vec3(.68,.62,.58),.01),dot(vec2(abs(p.x+.1),p.y-1.42),normalize(vec2(.85,1.))));r=vec2(w,3.);r=mm(r,vec2(giebel(p-vec3(-.1,0,-.08),1.55,.86,.88,.74,.045),2.));r=mm(r,vec2(giebel(p-vec3(-.1,0,-.08),1.49,.86,.90,.76,.02),5.));
  r=mm(r,tuer(p,vec3(-.32,.40,.49),vec2(.17,.34)));r=mm(r,fen(p,vec3(.24,.62,.49),vec2(.16,.16)));vec3 k=p-vec3(-.1,1.08,.50);r=mm(r,vec2(max(tor(k.xzy,.12,.035),-1.),5.));
  vec3 b=p-vec3(1.05,.17,.62);b.xz=R(.5)*b.xz;float bo=ell(b,vec3(.24,.20,.62));bo=max(max(bo,-ell(b-vec3(0,.05,0),vec3(.19,.17,.55))),b.y-.05);r=mm(r,vec2(bo*.8,7.));r=mm(r,vec2(max(box(b-vec3(0,-.01,0),vec3(.17,.015,.07),.005),0.),3.));
  r=mm(r,vec2(zyl(p-vec3(-1.0,.18,.42),.14,.18,.03),3.));r=mm(r,vec2(zyl(p-vec3(-1.05,.14,.75),.11,.14,.03),3.));r=mm(r,vec2(cap(p,vec3(.52,0,.55),vec3(.70,1.25,.50),.018,.012),3.));
 } else if(ob==15){ // Baumhaus
  r=vec2(cap(p,vec3(.05,0,-.1),vec3(0,1.5,-.1),.26,.17)-.03*noise(vec3(p.x*9.,p.y*3.,p.z*9.)),10.);for(int i=0;i<4;i++){float a=float(i)*1.57+.6;r=mm(r,vec2(cap(p,vec3(.05,.12,-.1),vec3(cos(a)*.42,0,sin(a)*.42-.1),.10,.05),10.));}
  r=mm(r,vec2(box(p-vec3(0,1.02,.1),vec3(.88,.045,.72),.01),3.));r=mm(r,vec2(box(p-vec3(-.05,1.42,.0),vec3(.56,.38,.42),.02),3.));float dr=walm(p-vec3(-.05,0,0),2.42,1.0,vec2(.80,.64),.07,.10)-.02*noise(vec3(p.x*24.,p.y*5.,p.z*24.));r=mm(r,vec2(dr*.7,6.));
  r=mm(r,tuer(p,vec3(-.28,1.36,.43),vec2(.14,.28)));r=mm(r,fen(p,vec3(.20,1.46,.43),vec2(.14,.13)));
  float le=1e3;for(int i=0;i<7;i++)le=min(le,box(p-vec3(-.28,.12+float(i)*.14,.98-float(i)*.02),vec3(.14,.016,.02),.004));le=min(le,min(cap(p,vec3(-.42,0,1.0),vec3(-.42,1.1,.84),.018,.018),cap(p,vec3(-.14,0,1.0),vec3(-.14,1.1,.84),.018,.018)));r=mm(r,vec2(le,3.));
  float gx=(fract(p.x/.16)-.5)*.16;r=mm(r,vec2(max(box(vec3(gx,p.y-1.18,p.z-.80),vec3(.014,.13,.014),.004),max(abs(p.x)-.86,.45-abs(p.x+.28)-.3)),3.));
  float la=1e3;for(int i=0;i<5;i++){float a=float(i)*1.25+.5;la=min(la,length(p-vec3(cos(a)*.72,2.10+.22*sin(a*2.),sin(a)*.5-.55))-.36);}r=mm(r,vec2((la-.09*noise(p*13.))*.75,9.));
 } else if(ob==16){ // Surferhuette
  r=vec2(box(p-vec3(0,.62,-.15),vec3(.88,.56,.52),.02),1.);float d=dot(p-vec3(0,1.36,-.15),normalize(vec3(0,1.,-.28)));d=max(abs(d)-.04,max(abs(p.x)-1.05,abs(p.z+.10)-.80));r=mm(r,vec2(d,3.));r=mm(r,vec2(box(p-vec3(0,.05,.25),vec3(1.05,.05,1.0),.01),3.));
  r=mm(r,tuer(p,vec3(-.52,.47,.38),vec2(.16,.34)));r=mm(r,vec2(box(p-vec3(.26,.72,.38),vec3(.40,.20,.03),.01),18.));r=mm(r,vec2(box(p-vec3(.26,.50,.47),vec3(.46,.025,.12),.01),3.));vec3 v=p-vec3(.26,1.03,.60);v.yz=R(.45)*v.yz;r=mm(r,vec2(box(v,vec3(.46,.018,.25),.01),7.));
  for(int i=0;i<3;i++){vec3 q=p-vec3(-1.12+float(i)*.0,.55,.55-float(i)*.32);q.xy=R(-.18)*q.xy;r=mm(r,vec2(ell(q,vec3(.035,.60-.05*float(i),.135))*.8,i==1?20.:7.));}
  r=mm(r,topf(p-vec3(.86,.10,.90)));vec3 s=p-vec3(0,1.72,.40);r=mm(r,vec2(fan(s,.34,.05)*.7,13.));
 } else if(ob==17){ // Pilzhaus
  r=vec2(smin(keg(p-vec3(0,.55,0),.62,.46,.55),ell(p-vec3(0,.12,0),vec3(.72,.22,.72)),.2),1.);float k=max(ell(p-vec3(0,1.05,0),vec3(1.12,.92,1.12)),1.02-p.y+.10*length(p.xz));r=mm(r,vec2(k,24.));r=mm(r,tuer(p,vec3(-.12,.42,.56),vec2(.19,.36)));r=mm(r,fen(p,vec3(.30,.72,.47),vec2(.10,.11)));vec3 s=p-vec3(.55,1.72,-.1);r=mm(r,vec2(cap(s,vec3(0,-.3,0),vec3(.05,.28,0),.09,.08),11.));r=mm(r,busch(p-vec3(-.80,0,.45),.9));r=mm(r,busch(p-vec3(.82,0,.40),.7));
 } else if(ob==18){ // Kokosnuss-Haus
  float d=ell(p-vec3(0,.82,-.05),vec3(.95,.90,.85));r=vec2(d-.02*noise(p*vec3(9.,34.,9.)),3.);r=mm(r,tuer(p,vec3(-.10,.46,.82),vec2(.22,.42)));vec3 a=p;a.xz=R(-.72)*a.xz;r=mm(r,fen(a,vec3(0,.85,.84),vec2(.14,.14)));vec3 q=p-vec3(0,1.70,-.05);for(int i=0;i<6;i++){float w=float(i)*1.047+.3;vec3 v=q;v.xz=R(w)*v.xz;float l=v.x,h=.30*l-.75*l*l,br=.16*sin(PI*pow(clamp(l/.95,0.,1.),.6))+.004;float y=v.y-h+abs(v.z)*.5;r=mm(r,vec2(max(max(abs(y)-.012,abs(v.z)-br),max(-l,l-.95))*.55,9.));}r=mm(r,topf(p-vec3(-.62,0,.95)));r=mm(r,topf(p-vec3(.45,0,1.05)));
 }
 else if(ob==19){ // Steg mit Boot
  r=vec2(box(p-vec3(0,.20,.8),vec3(.26,.03,1.1),.01),3.);for(int i=0;i<6;i++)r=mm(r,vec2(cap(p,vec3((i%2)==0?-.27:.27,-.1,float(i/2)*.9-.1),vec3((i%2)==0?-.27:.27,.34,float(i/2)*.9-.1),.045,.045),3.));
  vec3 b=p-vec3(.72,.12,1.05);float bo=ell(b,vec3(.27,.22,.66));bo=max(max(bo,-ell(b-vec3(0,.05,0),vec3(.22,.19,.59))),b.y-.07);r=mm(r,vec2(bo*.8,7.));r=mm(r,vec2(cap(p,vec3(.72,.05,.95),vec3(.72,1.35,.95),.022,.018),3.));vec3 g=p-vec3(.72,.35,.98);float se=max(max(abs(g.x+.05*sin(g.y*3.))-.014,-g.z),max(g.z+g.y*.62-.60,-g.y));r=mm(r,vec2(se*.7,5.));
 } else if(ob==20){ // Bogenbruecke
  float h=.42*(1.-p.x*p.x/2.6);r=vec2(max(max(abs(p.y-h)-.035,abs(p.z)-.28),abs(p.x)-1.6)*.8,3.);float gx=(fract(p.x/.28)-.5)*.28;float az=abs(p.z)-.27;r=mm(r,vec2(max(box(vec3(gx,p.y-h-.14,az),vec3(.02,.16,.02),.005),abs(p.x)-1.55)*.8,5.));r=mm(r,vec2(max(length(vec2(p.y-h-.30,az))-.022,abs(p.x)-1.58)*.8,5.));
 }
 return r;}
const float NK=.62; // Kameraneigung
vec3 drehen(vec3 p){p.xz=R(uYaw)*p.xz;return p;}
vec2 map(vec3 p){return szene(drehen(p));}
vec3 nrm(vec3 p){vec2 k=vec2(1,-1);float e=.0012;return normalize(k.xyy*map(p+k.xyy*e).x+k.yyx*map(p+k.yyx*e).x+k.yxy*map(p+k.yxy*e).x+k.xxx*map(p+k.xxx*e).x);}
const vec3 L=vec3(-.50,.70,.51);
float ao(vec3 p,vec3 n){float a=0.,s=1.;for(int i=1;i<=5;i++){float h=.04+.055*float(i*i)*.45;a+=max(0.,h-min(map(p+n*h).x,max(p.y+n.y*h,0.)))*s;s*=.68;}return clamp(1.-1.15*a,0.,1.);}
float schatten(vec3 p){float r=1.,t=.04;for(int i=0;i<44;i++){float d=map(p+L*t).x;r=min(r,11.*d/t);t+=clamp(d,.02,.20);if(r<.01||t>5.)break;}return clamp(r,0.,1.);}
vec3 himmel(vec3 d){vec3 c=mix(vec3(.62,.60,.45),vec3(.50,.78,.96),smoothstep(-.3,.6,d.y));c+=vec3(2.6,2.4,2.)*smoothstep(.95,.985,dot(d,normalize(vec3(-.45,.62,.64))));return c;}
vec3 licht(vec3 al,vec3 n,float a,float sh,float w){al=pow(al,vec3(1.6));float df=clamp((dot(n,L)+w)/(1.+w),0.,1.);return al*(vec3(1.85,1.66,1.38)*df*mix(sh,1.,.10)+vec3(.46,.60,.74)*(.55+.45*n.y)*a+vec3(.34,.38,.20)*clamp(.35-n.y*.6,0.,1.)*a);}
vec3 farbe(int m,vec3 q,inout vec3 n,vec3 nl,vec3 rf,float a,float sh,float fr){
 vec3 c;float g=fbm(q*6.);
 if(m==1){float ri=uObj==3.||uObj==2.?smoothstep(.0,.10,fract(q.y*9.))*.22+.80:1.-.05*g;c=licht(uC2*ri*(.94+.12*g),n,a,sh,.1);}
 else if(m==2){float u=abs(nl.x)>abs(nl.z)?q.z:q.x;float re=q.y*8.5;float zi=floor(re);float k=fract(u*6.+.5*mod(zi,2.));float f=fract(re);float s=smoothstep(.0,.28,f)*(1.-.35*pow(abs(k-.5)*2.,5.));c=licht(uC1*(.62+.45*s)*(.86+.28*hash(vec3(floor(u*6.+.5*mod(zi,2.)),zi,1.))),n,a,sh,.1)+himmel(rf)*.05*s;}
 else if(m==3){float u=abs(nl.y)>.7?q.x:q.y;float b=floor(u*8.);float ma=fbm(vec3(q.x*3.,q.y*3.,q.z*3.)*vec3(1.,5.,1.)+b*7.);vec3 h=mix(vec3(.50,.32,.19),vec3(.78,.56,.35),ma+.25*hash(vec3(b,2.,3.)));h*=.62+.38*smoothstep(.0,.10,fract(u*8.));if(uObj==10.)h=vec3(.30,.18,.10);c=licht(h,n,a,sh,.1);}
 else if(m==4){c=mix(vec3(.10,.30,.40),vec3(.55,.85,.95),.35+.4*smoothstep(-.2,.3,fract(q.y*1.7+q.x*.8)-.4))*(.6+.4*a)+himmel(rf)*(.22+.5*fr);}
 else if(m==5){c=licht(vec3(.97,.95,.90),n,a,sh,.15);}
 else if(m==6){float f=noise(vec3(q.x*34.,q.y*7.,q.z*34.));float la=smoothstep(.0,.25,fract(q.y*5.+.25*noise(q*7.)));c=licht(mix(vec3(.62,.42,.18),vec3(.96,.78,.42),f)*(.58+.46*la),n,a,sh,.2);}
 else if(m==7){float s=step(.5,fract(q.x*(uObj==12.?3.4:5.)));if(uObj==12.&&q.y>.9)s=step(.5,fract(atan(q.x-.08,q.z)*8./6.2832));c=licht(mix(vec3(.97,.94,.88),uC1,s)*(.96+.08*g),n,a,sh,.2);}
 else if(m==23){float s=smoothstep(.46,.5,fract(q.z*3.+.25))*smoothstep(1.,.96,fract(q.z*3.+.25));if(abs(nl.z)>.7)s=0.;c=licht(mix(uC1,vec3(.98,.93,.82),s)*(.90+.18*g),n,a,mix(sh,1.,.1),.3);}
 else if(m==8){vec3 au=vec3(1.,.66,.20);float h=dot(himmel(rf),vec3(.33));c=au*(.24+.50*h*h)*(.45+.55*a)*mix(.6,1.,sh)+au*au*.22*a;}
 else if(m==9){float f=noise(q*38.);vec3 h=mix(vec3(.16,.42,.13),vec3(.46,.74,.24),f*.6+.4*g*1.6);if(uObj==6.){h=mix(vec3(.13,.42,.14),vec3(.50,.76,.24),clamp(.25+.6*noise(q*9.)+(q.y-1.5)*.5,0.,1.));n=n.y<0.?-n:n;}c=licht(h,n,a,mix(sh,1.,uObj==6.?.22:0.),.35)+vec3(.35,.5,.05)*.12*sh;}
 else if(m==10){c=licht(mix(vec3(.42,.28,.17),vec3(.72,.55,.36),.5+.5*sin(q.y*26.*1.)+.3*(g-.5)),n,a,sh,.15);}
 else if(m==11){float w=atan(q.x,q.z);float f=uObj==7.?smoothstep(.0,.05,fract(w*7./PI*2.))*smoothstep(.0,.06,fract(q.y*7.)):smoothstep(.0,.05,fract(q.x*4.+.5*floor(q.y*8.)))*smoothstep(.0,.1,fract(q.y*8.));c=licht(vec3(.90,.84,.73)*(.80+.22*f)*(.85+.30*g),n,a,sh,.15);}
 else if(m==12){float k=noise(vec3(q.xz*9.,uT*.6))+.5*noise(vec3(q.xz*19.,uT));n=normalize(n+vec3(k-.75,0,noise(vec3(q.zx*9.,2.+uT*.6))-.5)*.35);c=licht(vec3(.13,.70,.74),n,mix(a,1.,.4),mix(sh,1.,.3),.3)+himmel(reflect(-vec3(0,sin(NK),cos(NK)),n))*.22+vec3(.6,.9,.9)*smoothstep(.95,1.15,k)*.35;}
 else if(m==13){vec3 z=uObj==7.?q-vec3(0,.62,-.16):q-vec3(0,1.30,.56);float w=atan(z.x,z.y),l=length(z.xy)/(uObj==7.?1.32:.5);vec3 h=mix(vec3(.93,.42,.56),vec3(1.,.80,.78),.5+.5*cos(w*14.));h=mix(h,vec3(1.,.93,.84),smoothstep(.55,1.,l)*.75);h=mix(h,h*vec3(.86,.70,.74),.45*smoothstep(.5,1.,sin(l*42.)*.5+.5));c=licht(h,n,a,sh,.35)+himmel(rf)*(.08+.4*fr)+vec3(.10,.02,.12)*fr*3.;}
 else if(m==14){c=licht(vec3(.96,.92,.95),n,mix(a,1.,.4),mix(sh,1.,.4),.5)+himmel(rf)*(.20+.5*fr)+vec3(.20,.05,.18)*fr;}
 else if(m==15){float b=smoothstep(.0,.08,fract(q.x*11.));c=licht(uC1*(.70+.30*b),n,a,sh,.15)+himmel(rf)*.04;}
 else if(m==16){c=licht(vec3(.96,.76,.60),n,a,sh,.4);}
 else if(m==17){c=licht(uC1,n,a,sh,.3);}
 else if(m==22){c=licht(uC2,n,a,sh,.3);}
 else if(m==18){c=licht(vec3(.10,.10,.13),n,a,sh,.2)+himmel(rf)*(.05+.3*fr);}
 else if(m==19){c=(uObj==1.||uObj==13.)?mix(vec3(1.6,1.1,.25),vec3(1.5,.35,.05),clamp(q.y*3.,0.,1.)):vec3(1.25,1.08,.70)+himmel(rf)*.15;}
 else if(m==24){vec3 d=normalize(q-vec3(0,.9,0));vec2 u=vec2(atan(d.x,d.z)*2.1,d.y*4.2);vec2 z=fract(u+vec2(.5*mod(floor(u.y),2.),0.))-.5;c=licht(mix(vec3(.98,.95,.90),uC1,smoothstep(.27,.31,length(z)))*(.95+.08*g),n,a,sh,.25)+himmel(rf)*(.05+.2*fr);}
 else if(m==20){float h=hash(floor(q*7.));vec3 b=h<.4?vec3(1.,.42,.60):h<.7?vec3(1.,.80,.25):vec3(.98,.96,.95);c=licht(b,n,mix(a,1.,.4),mix(sh,1.,.3),.5);}
 else {float s=step(.5,fract(q.y*1.0+.1));c=licht(mix(vec3(.97,.94,.90),uC1,s)*(.93+.1*g),n,a,sh,.15)+himmel(rf)*.03;}
 return c;}
vec3 ton(vec3 c){c*=.52;c=c*(2.51*c+.03)/(c*(2.43*c+.59)+.14);c=pow(clamp(c,0.,1.),vec3(1./2.2));return clamp(mix(vec3(dot(c,vec3(.3,.59,.11))),c,1.12),0.,1.);}
vec4 strahl(vec2 f){
 vec2 uv=vec2(f.x-.5*uRes.x,f.y-uFuss)/uSkala;vec3 rd=vec3(0,-sin(NK),-cos(NK)),up=vec3(0,cos(NK),-sin(NK)),ro=vec3(uv.x,0,0)+up*uv.y-rd*9.;
 float t=3.;vec2 m=vec2(0);bool hit=false;for(int i=0;i<150;i++){m=map(ro+rd*t);if(m.x<.0012){hit=true;break;}t+=m.x*.88;if(t>16.)break;}
 float tb=ro.y/-rd.y;
 if(hit&&t<tb+.001){vec3 p=ro+rd*t,n=nrm(p),q=drehen(p),nl=drehen(n);vec3 rf=reflect(rd,n);float fr=pow(1.-max(0.,dot(n,-rd)),4.);return vec4(ton(farbe(int(m.y+.5),q,n,nl,rf,ao(p,n),schatten(p+n*.006),fr)),1.);}
 vec3 p=ro+rd*tb;float s=schatten(p+vec3(0,.004,0)),a=ao(p,vec3(0,1,0));float k=1.-(1.-.42*(1.-s)*smoothstep(4.2,.6,length(p.xz)-1.))*(1.-.45*(1.-a));vec2 ra=min(f,uRes-f);k*=smoothstep(0.,.10*uRes.x,ra.x)*smoothstep(0.,.05*uRes.y,ra.y);return vec4(.07,.09,.05,k);
}
void main(){vec4 s=vec4(0);for(int i=0;i<4;i++){vec4 c=strahl(gl_FragCoord.xy+vec2((i&1)==0?-.25:.25,i<2?-.25:.25));s+=vec4(c.rgb*c.a,c.a);}s*=.25;o=vec4(s.a>0.?s.rgb/s.a:vec3(0),s.a);}
