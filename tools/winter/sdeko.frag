#version 300 es
precision highp float;
uniform vec2 uRes; uniform float uObj,uSkala,uFuss,uYaw,uT; uniform vec3 uC1,uC2,uC3; uniform float P[40]; uniform float uMaske,uNK,uBoden;
#define NK uNK

vec3 gT=vec3(0); float gS=1.;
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
const float NK_=0.;
float stern2(vec2 p,float r){const vec2 k1=vec2(.809016994,-.587785252),k2=vec2(-k1.x,k1.y);p.x=abs(p.x);p-=2.*max(dot(k1,p),0.)*k1;p-=2.*max(dot(k2,p),0.)*k2;p.x=abs(p.x);p.y-=r;vec2 ba=.45*vec2(-k1.y,k1.x)-vec2(0,1);float h=clamp(dot(p,ba)/dot(ba,ba),0.,r);return length(p-ba*h)*sign(p.y*ba.x-p.x*ba.y);}
float herz(vec2 p){p.x=abs(p.x);p.y+=.55;if(p.y+p.x>1.)return sqrt(dot(p-vec2(.25,.75),p-vec2(.25,.75)))-.3535;vec2 a=p-vec2(0,1),b=p-.5*max(p.x+p.y,0.);return sqrt(min(dot(a,a),dot(b,b)))*sign(p.x-p.y);}
float plat(float d2,float z,float t){return length(max(vec2(d2,abs(z)-t),0.))+min(max(d2,abs(z)-t),0.);}
vec2 topper(vec3 p,int k){vec2 r=vec2(1e3,0.);
 if(k==1)r=vec2(fan(p,.9,.13)*.7,13.);
 else if(k==2){r=vec2(length(p-vec3(0,.42,0))-.42,14.);r=mm(r,vec2(tor(p-vec3(0,.08,0),.28,.08),8.));}
 else if(k==3)r=vec2(plat(stern2(p.xy-vec2(0,.55),.6),p.z,.10)-.03,8.);
 else if(k==4){vec2 q=p.xy-vec2(0,.55);r=vec2(plat(max(length(q)-.55,-(length(q-vec2(.26,.10))-.44)),p.z,.10)-.03,8.);}
 else if(k==5){vec3 q=p-vec3(0,.6,0);float w=atan(q.x,q.y);r=vec2(ell(q,vec3(.36,.36,.16)),8.);float ra=plat(length(q.xy)-.46-.16*pow(.5+.5*cos(w*10.),2.),q.z,.05);r=mm(r,vec2(ra*.6,25.));}
 else if(k==6){vec3 q=p-vec3(0,.55,0);float x=q.x;q.y-=.35-.9*x*x*.8;float b=length(vec2(q.y,q.z))-.23*sqrt(max(0.,1.-pow(abs(x+.02)/.72,2.)))-.01;b=max(b*.6,abs(x)-.75);b=min(b,ell(p-vec3(.70,.42,0),vec3(.17,.05,.07)));b=min(b,ell(p-vec3(-.72,.42,0),vec3(.12,.07,.26)));b=min(b,plat(length(p.xy-vec2(.02,1.12))-.13,p.z,.02));r=vec2(b,25.);r=mm(r,vec2(cap(p,vec3(0,0,0),vec3(0,.7,0),.05,.04),8.));}
 else if(k==7){float b=ell(p-vec3(-.05,.72,0),vec3(.36,.24,.22));b=smin(b,cap(p,vec3(.22,.80,0),vec3(.42,1.12,0),.08,.06),.08);b=min(b,cap(p,vec3(.42,1.12,0),vec3(.30,1.36,0),.06,.06));b=min(b,length(p-vec3(.30,1.40,0))-.11);r=vec2(b,25.);r=mm(r,vec2(min(cap(p,vec3(0,0,.05),vec3(0,.55,.05),.028,.028),cap(p,vec3(-.1,0,-.05),vec3(-.05,.55,-.05),.028,.028)),25.));r=mm(r,vec2(cap(p,vec3(.38,1.40,0),vec3(.50,1.28,0),.05,.015),18.));}
 else if(k==8){r=vec2(ell(p-vec3(0,.48,0),vec3(.38,.50,.38)),26.);for(int i=0;i<7;i++){float w=float(i)*.898;vec3 v=p-vec3(0,.94,0);v.xz=R(w)*v.xz;r=mm(r,vec2(cap(v,vec3(0),vec3(.22,.38,0),.07,.01),9.));}}
 else if(k==9){vec3 q=abs(p-vec3(0,.62,0));r=vec2((q.x*1.5+q.y*.75+q.z*1.5-.50)*.45,27.);vec3 u=abs(p-vec3(.34,.30,.1));r=mm(r,vec2((u.x*1.5+u.y*.75+u.z*1.5-.26)*.45,27.));u=abs(p-vec3(-.32,.36,.05));r=mm(r,vec2((u.x*1.5+u.y*.75+u.z*1.5-.30)*.45,27.));}
 else if(k==10){vec3 q=p-vec3(0,.52,0);float w=atan(q.x,q.y),l=length(q.xy);r=vec2(plat(l-.36-.20*abs(cos(w*2.5)),q.z-.35*l*l,.05)*.55,25.);r=mm(r,vec2(ell(q-vec3(0,0,.12),vec3(.14,.14,.16)),8.));}
 else if(k==11)r=vec2(plat(herz(p.xy*.9-vec2(0,.55))/.9,p.z,.12)*.8-.05,25.);
 else if(k==12){vec3 q=p-vec3(0,.45,0);float l=length(q.xy);float w=atan(q.y,q.x);float d=abs(l-.12-.10*(w+PI))-.10;r=vec2(plat(max(d,l-.62),q.z,.10)*.6,25.);}
 else if(k==13){float w=atan(p.x,p.z);float h=.42+.20*abs(cos(w*2.5));r=vec2(max(abs(length(p.xz)-.46-.12*p.y)-.05,max(-p.y,p.y-h))*.6,8.);for(int i=0;i<5;i++){float a=float(i)*1.2566;r=mm(r,vec2(length(p-vec3(sin(a)*.54,.66,cos(a)*.54))-.08,25.));}}
 else if(k==14){vec3 q=p-vec3(0,.62,0);float w=length(q.xz);float d=q.y>0.?max((w+q.y*1.1-.52)*.65,q.y-.22):(w-q.y*-.0+(-q.y)*.86-.52)*.7;r=vec2(d,27.);}
 else if(k==15){float f=.05*sin(p.x*7.);r=vec2(cap(p,vec3(0),vec3(0,1.5,0),.045,.035),5.);r=mm(r,vec2(box(p-vec3(.42,1.2,f),vec3(.42,.26,.02),.01)*.7,25.));r=mm(r,vec2(length(p-vec3(0,1.54,0))-.08,8.));}
 else if(k==16){r=vec2(cap(p,vec3(0,.15,0),vec3(0,1.1,0),.07,.07),8.);r=mm(r,vec2(tor((p-vec3(0,1.24,0)).xzy,.13,.045),8.));r=mm(r,vec2(cap(p,vec3(-.28,.92,0),vec3(.28,.92,0),.055,.055),8.));vec3 q=p-vec3(0,.62,0);float b=max(abs(length(q.xy)-.50)-.07,max(abs(q.z)-.07,q.y+.12));r=mm(r,vec2(b,8.));}
 else if(k==17){r=vec2(ell(p-vec3(0,.45,0),vec3(.42,.46,.36)),25.);r=mm(r,vec2(ell(p-vec3(.22,.98,0),vec3(.26,.06,.12)),9.));r=mm(r,vec2(cap(p,vec3(0,.85,0),vec3(.05,1.02,0),.04,.03),10.));}
 else if(k==18){float a=1e3;for(int i=0;i<3;i++){float f=float(i);vec3 q=p-vec3(0,.05,0);float d=abs(length(q.xy)-.45-f*.16)-.075;d=max(max(d,-q.y),abs(q.z)-.10);if(d<a){a=d;r=vec2(d,28.+f);}}}
 else if(k==19){float d=1e3;for(int i=0;i<7;i++){float a=float(i)*.9;vec3 b=vec3(cos(a)*.30,.75+.22*sin(a*2.1),sin(a)*.20);d=min(d,cap(p,vec3(0),b,.09,.055));d=min(d,cap(p,b,b*1.18+vec3(.1*sin(a),.12,0),.055,.05));}r=vec2(d,25.);}
 else if(k==20)r=vec2(min(box(p-vec3(0,.6,0),vec3(.18,.52,.12),.05),box(p-vec3(0,.6,0),vec3(.52,.18,.12),.05)),25.);
 else if(k==21){vec3 q=p-vec3(0,.6,0);r=vec2(zyl(q.xzy,.58,.12,.03),5.);r=mm(r,vec2(tor(q.xzy-vec3(0,.12,0),.56,.07),8.));r=mm(r,vec2(min(cap(q,vec3(0,0,.14),vec3(0,.38,.14),.04,.03),cap(q,vec3(0,0,.14),vec3(.24,-.10,.14),.045,.035)),18.));}
 else if(k==22)r=vec2(length(p-vec3(0,.52,0))-.52,31.);
 else if(k==23){vec3 q=p-vec3(0,.45,0);float y=q.y-.14*abs(sin(abs(q.x)*2.6));q.yz=R(-.7)*q.yz;y=q.y-.16*sin(min(abs(q.x)*4.,3.));r=vec2(max(abs(y)-.05,max(abs(q.x)-.72,abs(q.z)-.48))*.6,5.);r=mm(r,vec2(max(abs(y+.09)-.04,max(abs(q.x)-.78,abs(q.z)-.54))*.6,25.));}
 else if(k==24){r=vec2(max(keg(p-vec3(0,.42,0),.30,.44,.38),-keg(p-vec3(0,.52,0),.25,.39,.38)),5.);r=mm(r,vec2(zyl(p-vec3(0,.66,0),.36,.03,.01),3.));r=mm(r,vec2(max(tor((p-vec3(.50,.45,0)).xzy,.18,.055),-1.),5.));r=mm(r,vec2(ell(p-vec3(0,.02,0),vec3(.62,.06,.62)),5.));}
 else if(k==25){r=vec2(keg(p-vec3(0,.42,0),.03,.34,.44),3.);r=mm(r,vec2(length(p-vec3(-.17,1.0,.05))-.30,25.));r=mm(r,vec2(length(p-vec3(.19,1.0,.05))-.30,5.));r=mm(r,vec2(length(p-vec3(0,1.36,0))-.30,32.));r=mm(r,vec2(length(p-vec3(0,1.70,0))-.09,33.));}
 else if(k==27){vec3 q=p-vec3(0,.6,0);r=vec2(ell(q,vec3(.55,.32,.16)),25.);r=mm(r,vec2(plat(max(abs(q.y)-.34*clamp((-q.x-.40)*2.6,0.,1.),abs(q.x+.62)-.22),q.z,.05)*.7,8.));r=mm(r,vec2(length(vec3(q.x-.32,q.y-.08,abs(q.z)-.13))-.07,18.));}
 else if(k==28){vec3 q=p-vec3(0,.56,0);r=vec2(zyl(q.xzy,.54,.09,.03),8.);r=mm(r,vec2(fan(q-vec3(0,-.18,.08),.34,.06)*.7,13.));}
 else if(k==29){vec3 q=p-vec3(0,.45,0);r=vec2(box(q,vec3(.66,.42,.07),.03),5.);float v=abs(q.y-.36+abs(q.x)*.62)-.03;r=mm(r,vec2(max(max(v,abs(q.z-.08)-.03),abs(q.x)-.62)*.7,25.));}
 return r;}
vec2 dach(vec3 p,int k,float w,float d){vec2 r=vec2(1e3,0.); // p ab Dachkante
 float a=w+.14,b=d+.14;
 if(k==1)r=vec2(max(giebel(p,w*.92,.92,a,b,.05),-1.),2.);
 else if(k==2)r=vec2(walm(p,min(w,d)*1.05,min(w,d)*1.05/min(a,b)*.98,vec2(a,b),.06,max(0.,w-d)*.9),2.);
 else if(k==3){float h=min(w,d)*1.35;r=vec2((walm(p,h,h/min(a,b)*.98,vec2(a+.06,b+.06),.09,max(0.,w-d)*.7)-.02*noise(vec3(p.x*24.,p.y*5.,p.z*24.)))*.7,6.);}
 else if(k==4){r=vec2(max(ell(p,vec3(w*.86,min(w,d)*1.05,d*.86)),-p.y)-.012*cos(atan(p.x,p.z)*14.),2.);r=mm(r,vec2(box(p-vec3(0,.03,0),vec3(w+.06,.05,d+.06),.02),5.));}
 else if(k==5){float h=min(w,d)*2.0;r=vec2(walm(p,h,h/min(a,b)*.99,vec2(a,b),.06,0.)*.9,2.);}
 else if(k==6){float m=min(w,d);float y=p.y/m;float ra=m*(.92+.20*sin(clamp(y,0.,1.)*3.1))*pow(clamp(1.-y/1.95,0.,1.),.62);r=vec2(max(length(p.xz)-ra-.012*cos(atan(p.x,p.z)*12.),max(-p.y,p.y-m*2.))*.5,2.);r=mm(r,vec2(box(p-vec3(0,.03,0),vec3(w+.06,.05,d+.06),.02),8.));}
 else if(k==7){float k2=max(ell(p-vec3(0,-.06,0),vec3(w+.45,min(w,d)*1.25,d+.45)),-p.y-.05+.10*length(p.xz));r=vec2(k2,24.);}
 else if(k==8){r=vec2(max(box(p-vec3(0,.05,0),vec3(w+.05,.11,d+.05),.01),-box(p-vec3(0,.16,0),vec3(w-.05,.13,d-.05),.01)),5.);r=mm(r,vec2(box(p-vec3(0,.05,0),vec3(w,.012,d),.0),3.));}
 else if(k==9){float dd=dot(p-vec3(0,.22,0),normalize(vec3(0.,1.,-.34)));r=vec2(max(abs(dd)-.05,max(abs(p.x)-a,abs(p.z)-b)),2.);r=mm(r,vec2(max(box(p-vec3(0,.12,0),vec3(w,.45,d),.0),dd),1.));}
 else if(k==10){float dd=p.y-.12-.38*abs(p.x)/w;r=vec2(max(abs(dd)-.045,max(abs(p.x)-a,abs(p.z)-b))*.85,2.);r=mm(r,vec2(max(box(p-vec3(0,.2,0),vec3(w-.02,.4,d-.02),.0),dd),4.));}
 else if(k==11){float dd=length(p.xy*vec2(1.,1.35))-w-.02;r=vec2(max(max(dd,-p.y),abs(p.z)-b)*.8,2.);}
 else if(k==12){float st=1e3;for(int i=0;i<4;i++){float f=float(i);st=min(st,box(p-vec3(0,.12+f*.22,0),vec3(max(w*(1.-f*.24),.05),.12,max(d*(1.-f*.24),.05)),.02));}r=vec2(st,2.);}
 else if(k==13){float cr=max(box(p-vec3(0,.12,0),vec3(w+.06,.20,d+.06),.01),-box(p-vec3(0,.20,0),vec3(w-.08,.20,d-.08),.0));float zx=fract(p.x*3.3)-.5,zz=fract(p.z*3.3)-.5;cr=max(cr,-max(.14-p.y,min(abs(zx),abs(zz))*0.+(abs(abs(p.x)-w)<.12?abs(zz):abs(zx))-.24)*.3);r=vec2(cr,1.);r=mm(r,vec2(box(p,vec3(w,.03,d),0.),11.));}
 return r;}
float dachH(int k,float w,float d){float m=min(w,d);return k==1?w*.90:k==2?m*1.0:k==3?m*1.33:k==4?m*1.05:k==5?m*1.95:k==6?m*1.9:k==7?m*1.18:k==9?.34:k==10?.16:k==11?w*.74:k==12?.95:k==13?.10:.06;}
vec2 bauwerk(vec3 p){
 float w=P[0],d=P[1],hs=P[2],sb=P[4],y0=P[5];int n=int(P[3]+.5),ba=int(P[6]+.5),dk=int(P[7]+.5);bool ru=P[8]>.5;vec2 r=vec2(1e3,0.);
 // Sockel
 if(ba==1)r=vec2(box(p-vec3(0,y0*.5,.06),vec3(w+.16,y0*.5,d+.22),.02),11.);
 else if(ba==2){float st=1e3;vec3 a=vec3(abs(p.x),p.y,p.z);st=min(cap(a,vec3(w-.05,0,d+.05),vec3(w-.05,y0,d+.05),.055,.055),cap(a,vec3(w-.05,0,-d),vec3(w-.05,y0,-d),.055,.055));r=vec2(st,3.);r=mm(r,vec2(box(p-vec3(0,y0-.04,.16),vec3(w+.16,.045,d+.32),.01),3.));}
 else if(ba==3){for(int i=0;i<3;i++){float f=float(i);r=mm(r,vec2(box(p-vec3(0,y0*(f+.5)/3.,.05),vec3(w+.42-f*.13,y0/6.,d+.42-f*.13),.015),11.));}}
 else if(ba==4){float b=ell(p-vec3(0,0,0),vec3(w+.55,y0+.12,d+.55))-.10*noise(p*4.)-.03*noise(p*11.);b=max(b*.75,p.y-y0);r=vec2(b,11.);}
 // Stockwerke
 float y=y0;for(int i=0;i<6;i++){if(i>=n)break;float f=float(i),ww=w-sb*f,dd=d-sb*f;vec3 q=p-vec3(0,y+hs*.5,0);
  if(ru)r=mm(r,vec2(zyl(q,ww,hs*.5,.015),1.));else r=mm(r,vec2(box(q,vec3(ww,hs*.5,dd),.015),1.));
  if(i>0){if(ru)r=mm(r,vec2(zyl(p-vec3(0,y,0),ww+.05,.03,.01),P[33]>.5?8.:5.));else r=mm(r,vec2(box(p-vec3(0,y,0),vec3(ww+.05,.03,dd+.05),.01),P[33]>.5?8.:5.));}
  if(P[9]>.5&&i>0){vec2 u=vec2(walm(p-vec3(0,y,0),.34,.8,vec2(ww+.30,dd+.30),.045,ww-.05),2.);u.x=max(u.x,-(p.y-y+.12));r=mm(r,u);}
  // Fenster
  float nf=P[10];if(nf>.5){vec2 fs=vec2(P[11],P[12]);
   if(ru){float wi=atan(q.x,q.z);float zl=nf*2.;float c=2.*PI/zl;float k=floor(wi/c+.5);if(!(i==0&&abs(k)<.5)){vec3 v=q;v.xz=R(k*c)*v.xz;r=mm(r,fen(v,vec3(0,.02,ww-.01),fs));}}
   else{float c=2.*ww/nf;float k=clamp(floor(q.x/c+.5*nf),0.,nf-1.);float x=(k+.5)*c-ww;if(!(i==0&&abs(x)<.30))r=mm(r,fen(q,vec3(x,.02,dd),fs));
    float ns=max(1.,floor(nf*dd/ww+.3));float cs=2.*dd/ns;float ks=clamp(floor(q.z/cs+.5*ns),0.,ns-1.);vec3 v=vec3(q.z-((ks+.5)*cs-dd),q.y,abs(q.x));r=mm(r,fen(v,vec3(0,.02,ww),fs));}}
  // Balkon
  if(P[13]>.5&&i>0&&(P[13]>1.5||i==1)){float bw=min(ww*.62,.62),bz=ru?ww:dd;r=mm(r,vec2(box(p-vec3(0,y+.0,bz+.16),vec3(bw,.03,.20),.01),5.));float gx=(fract(p.x/.11)-.5)*.11;float ge=max(box(vec3(gx,p.y-y-.13,p.z-bz-.34),vec3(.013,.11,.013),.004),abs(p.x)-bw);ge=min(ge,box(p-vec3(0,y+.24,bz+.34),vec3(bw,.018,.022),.006));r=mm(r,vec2(ge,5.));}
  y+=hs;}
 float wt=w-sb*float(n-1),dt=d-sb*float(n-1);
 {vec3 q=p-vec3(0,y,0);if(ru&&(dk==1||dk==2||dk==3||dk==5)){float h=wt*(dk==5?2.1:dk==3?1.35:1.1);float kk=keg(q-vec3(0,h*.5-.04,0),wt+.17,.01,h*.5);if(dk==3)kk=(kk-.02*noise(vec3(p.x*24.,p.y*5.,p.z*24.)))*.8;r=mm(r,vec2(kk,dk==3?6.:2.));}
  else if(ru&&(dk==8||dk==13||dk==12)){r=mm(r,vec2(max(zyl(q-vec3(0,.05,0),wt+.05,.13,.02),-zyl(q-vec3(0,.2,0),wt-.06,.17,.0)),5.));}
  else if(ru&&(dk==4||dk==6)){r=mm(r,vec2(zyl(q-vec3(0,.02,0),wt+.09,.05,.02),dk==6?8.:5.));vec2 u=dach(q-vec3(0,.02,0),dk,wt*1.12,dt*1.12);if(u.y!=5.&&u.y!=8.)r=mm(r,u);else r=mm(r,vec2(max(ell(q,vec3(wt*.98,wt*1.12,wt*.98)),-q.y),2.));}
  else r=mm(r,dach(q,dk,wt,dt));}
 float fz=ru?w:d;
 r=mm(r,tuer(p,vec3(0,y0+.30,fz),vec2(.16,.30)));
 if(y0>.12){for(int i=0;i<4;i++){float f=float(i);float yy=y0*(1.-(f+1.)/5.);r=mm(r,vec2(box(p-vec3(0,yy*.5,fz+.30+f*.11+(ba>1?.12:0.)),vec3(.24,max(yy*.5,.012),.07),.008),ba==2?3.:5.));}}
 // Vordach / Saeulen / Markise
 int vo=int(P[14]+.5);
 if(vo==1){vec3 v=p-vec3(0,y0+.70,fz+.20);v.yz=R(.45)*v.yz;r=mm(r,vec2(box(v,vec3(.34,.018,.22),.01),7.));}
 else if(vo==2){float bw=min(w*.7,.6);r=mm(r,vec2(box(p-vec3(0,y0+hs-.02,fz+.24),vec3(bw,.045,.27),.01),5.));vec3 a=vec3(abs(p.x),p.yz);r=mm(r,vec2(min(zyl(a-vec3(bw-.07,y0+hs*.5-.02,fz+.43),.045,hs*.5,.01),zyl(a-vec3(bw*.40,y0+hs*.5-.02,fz+.43),.045,hs*.5,.01)),5.));if(P[33]>.5)r=mm(r,vec2(tor(a-vec3(bw-.07,y0+hs-.10,fz+.43),.05,.02),8.));}
 else if(vo==3){r=mm(r,vec2(giebel(p-vec3(0,y0,fz+.20),.98,.75,.42,.26,.035),2.));vec3 a=vec3(abs(p.x),p.yz);r=mm(r,vec2(cap(a,vec3(.33,y0,fz+.40),vec3(.33,y0+.70,fz+.40),.03,.03),5.));}
 // Anbau rechts
 if(P[15]>.05){float aw=P[15],ah=P[16];float x=w+aw-.02;vec3 q=p-vec3(x,ah*.5,-.05);r=mm(r,vec2(box(q,vec3(aw,ah*.5,d*.8),.015),1.));r=mm(r,fen(q,vec3(0,.0,d*.8),vec2(min(aw*.55,.22),.17)));int ad=int(P[17]+.5);r=mm(r,dach(p-vec3(x,ah,-.05),ad,aw,d*.8));}
 // Tuerme
 int tn=int(P[18]+.5);if(tn>0){float tr=P[19],th=P[20];int tk=int(P[21]+.5);
  for(int j=0;j<2;j++){if(j==1&&tn<3)break;float zz=j==0?d*.72:-d*.85,hh=th*(j==0?1.:P[22]),rr=tr*(j==0?1.:.92);float xx=(w+tr*.35)*(j==0?1.:.72);vec3 a=vec3(tn==1?p.x:abs(p.x),p.yz);vec3 q=a-vec3(xx,0,zz);
   if(max(length(q.xz)-rr-.6,q.y-hh-1.6)>r.x)continue;
   r=mm(r,vec2(zyl(q-vec3(0,hh*.5,0),rr,hh*.5,.015),1.));r=mm(r,vec2(tor(q-vec3(0,hh,0),rr+.01,.04),P[33]>.5?8.:5.));r=mm(r,vec2(tor(q-vec3(0,hh*.52,0),rr,.025),P[33]>.5?8.:5.));
   if(tk==4)r=mm(r,vec2(max(length(q-vec3(0,hh,0))-rr-.03,-(q.y-hh)),2.));
   else if(tk==6){float y2=(q.y-hh)/rr;float ra=rr*(.95+.30*sin(clamp(y2,0.,1.)*3.1))*pow(clamp(1.-y2/2.3,0.,1.),.62);r=mm(r,vec2(max(length(q.xz)-ra,max(-(q.y-hh),q.y-hh-rr*2.35))*.5,2.));}
   else if(tk==13){float cr=max(abs(length(q.xz)-rr-.02)-.05,max(-(q.y-hh+.08),q.y-hh-.20));float wi=fract(atan(q.x,q.z)*8./6.2832)-.5;cr=max(cr,-max((abs(wi)-.24)*.5,.06-(q.y-hh))*.5);r=mm(r,vec2(cr,1.));}
   else {r=mm(r,vec2(keg(q-vec3(0,hh+rr*1.15,0),rr+.11,.01,rr*1.15)*.9,2.));}
   float sp=tk==13?hh+.55:hh+rr*(tk==4?1.05:2.35);if(P[23]<.5)r=mm(r,vec2(length(q-vec3(0,sp,0))-.055,8.));else {r=mm(r,vec2(cap(q,vec3(0,sp-.1,0),vec3(0,sp+.42,0),.018,.014),5.));float fl=.03*sin(q.x*14.);r=mm(r,vec2(box(q-vec3(.15,sp+.31,fl),vec3(.15,.085,.012),.004)*.7,25.));}
   r=mm(r,fen(q,vec3(0,hh*.76,rr-.005),vec2(.075,.13)));r=mm(r,fen(q,vec3(0,hh*.30,rr-.005),vec2(.075,.13)));}
 }
 int ex=int(P[24]+.5);
 if((ex&1)!=0){vec3 q=p-vec3(w*.55,y+.22,-dt*.45);r=mm(r,vec2(box(q,vec3(.10,.34,.10),.01),11.));r=mm(r,vec2(box(q-vec3(0,.35,0),vec3(.13,.03,.13),.01),5.));}
 if((ex&2)!=0){vec3 q=p-vec3(w*.35+.25,.02,fz+.92);r=mm(r,vec2(max(box(q,vec3(.62,.06,.32),.05),-box(q-vec3(0,.05,0),vec3(.53,.09,.23),.05)),5.));r=mm(r,vec2(box(q,vec3(.54,.035,.24),.03),12.));}
 if((ex&4)!=0){r=mm(r,busch(p-vec3(-w-.12,0,fz+.18),.85));r=mm(r,busch(p-vec3(w+.16,0,fz+.14),.75));}
 if((ex&8)!=0){for(int i=0;i<3;i++){vec3 q=p-vec3(-w-.10,y0+.45,d*.55-float(i)*.24);q.xy=R(-.18)*q.xy;r=mm(r,vec2(ell(q,vec3(.032,.52-.05*float(i),.11))*.8,i==1?25.:7.));}}
 if((ex&16)!=0){r=mm(r,topf(p-vec3(-.36,y0>.3&&ba!=2?0.:y0,fz+.20)));r=mm(r,topf(p-vec3(.36,y0>.3&&ba!=2?0.:y0,fz+.20)));}
 if((ex&32)!=0){float za=1e3;vec3 q=p-vec3(0,.14,fz+.72);float zx=(fract(q.x/.14)-.5)*.14;if(abs(p.x)>.24)za=max(box(vec3(zx,q.y,q.z),vec3(.035,.15,.016),.008),abs(q.x)-w-.2);za=min(za,max(box(q-vec3(0,.04,0),vec3(w+.2,.018,.012),.005),.24-abs(p.x)));r=mm(r,vec2(za,5.));}
 if((ex&64)!=0){vec3 a=vec3(abs(p.x)-.42,p.y,p.z-fz-.55);r=mm(r,vec2(cap(a,vec3(0),vec3(0,.52,0),.022,.018),18.));r=mm(r,vec2(length(a-vec3(0,.60,0))-.075,19.));}
 if((ex&128)!=0){vec3 q=p-vec3(w*.2,y0+hs*float(n)*.62,fz+.22);float w2=P[25];q.xy=R(w2)*q.xy;vec2 a=abs(q.xy);if(a.y>a.x)a=a.yx;r=mm(r,vec2(max(box(vec3(a.x-.55,a.y-.0,q.z),vec3(.48,.11,.012),.004),-1.),5.));r=mm(r,vec2(min(box(vec3(a.x-.5,a.y,q.z+.02),vec3(.55,.016,.02),.004),zyl(q.xzy,.09,.10,.02)),3.));}
 if((ex&256)!=0){for(int i=0;i<9;i++){float x=-w+(float(i)+.5)*w/4.5;r=mm(r,vec2(length(p-vec3(x,y-.10-.06*abs(sin(float(i)*1.57)),(ru?w:dt)+.10))-.045,19.));}}
 if((ex&512)!=0){vec3 a=vec3(abs(p.x)-w-.35,p.y,p.z-.35);r=mm(r,vec2(cap(a,vec3(0),vec3(.10,.95,0),.055,.04),10.));vec3 q=a-vec3(.10,.95,0);for(int i=0;i<7;i++){float g=float(i)*.898;vec3 v=q;v.xz=R(g)*v.xz;float l=v.x,h=.34*l-1.0*l*l,br=.13*sin(PI*pow(clamp(l/.62,0.,1.),.6))+.004;float yy=v.y-h+abs(v.z)*.5;r=mm(r,vec2(max(max(abs(yy)-.012,abs(v.z)-br),max(-l,l-.62))*.55,9.));}}
 return r;}
vec2 rad(vec3 p,float a){return R(a)*p.xz;}
float quad(vec3 p,vec2 a,vec2 b,float r,float t){vec2 pa=p.xy-a,ba=b-a;float h=clamp(dot(pa,ba)/dot(ba,ba),0.,1.);return max(length(pa-ba*h)-r,abs(p.z)-t);}
float koerper(vec3 p,vec3 r,float bieg){p.y+=bieg*p.x*p.x;return ell(p,r);}
vec2 auge(vec3 p,float r){vec2 a=vec2(length(p)-r,45.);a=mm(a,vec2(length(p-vec3(0,0,r*.42))-r*.72,46.));return mm(a,vec2(length(p-vec3(-r*.3,r*.35,r*.92))-r*.22,45.));}
vec2 ding(vec3 p,int o){vec2 r=vec2(1e3,0.);vec3 a=vec3(abs(p.x),p.yz);float s=sin(uT),c=cos(uT);
 if(o==40){float t=.13;float d=quad(p,vec2(.12,1.35),vec2(-.18,.72),.13,t);d=min(d,quad(p,vec2(-.18,.70),vec2(.20,.72),.13,t));d=min(d,quad(p,vec2(.20,.72),vec2(-.12,.08),.11,t));r=vec2(d-.03,41.);}
 else if(o==41){r=vec2(zyl(p-vec3(0,.08,0),.36,.09,.02),3.);r=mm(r,vec2(keg(p-vec3(0,.22,0),.24,.08,.07),8.));r=mm(r,vec2(cap(p,vec3(0,.2,0),vec3(0,.5,0),.06,.06),8.));float k=max(abs(length((p-vec3(0,1.12,0))*vec3(1.,.72,1.))-.46)-.03,p.y-1.18);r=mm(r,vec2(k*.8,8.));r=mm(r,vec2(max(tor((a-vec3(.50,.95,0)).xzy,.19,.045),-1.),8.));r=mm(r,vec2(plat(stern2(p.xy-vec2(0,.88),.19),p.z-.44,.03)-.01,45.));}
 else if(o==42){r=vec2(box(p-vec3(0,.28,0),vec3(.60,.28,.40),.02),3.);float d=max(length(p.yz-vec2(.56,0))-.40,max(abs(p.x)-.60,.56-p.y));vec3 q=p-vec3(0,.56,-.40);q.yz=R(-.75)*q.yz;q+=vec3(0,.56,-.40);d=max(length(q.yz-vec2(.56,0))-.40,max(abs(q.x)-.60,.56-q.y));d=max(d,-max(length(q.yz-vec2(.5,0))-.34,abs(q.x)-.54));r=mm(r,vec2(d,3.));float b=min(abs(a.x-.45)-.05,1.);r=mm(r,vec2(max(b,min(box(p-vec3(0,.28,0),vec3(.70,.29,.42),.02),d-.02)),8.));r=mm(r,vec2(box(p-vec3(0,.52,.42),vec3(.09,.11,.03),.02),8.));float g=ell(p-vec3(0,.54,0),vec3(.54,.26,.35))-.05*noise(p*11.);r=mm(r,vec2(g*.7,8.));r=mm(r,vec2(length(p-vec3(.22,.80,.12))-.09,14.));r=mm(r,vec2(length(p-vec3(-.25,.78,.16))-.08,44.));}
 else if(o==43){r=vec2(box(p-vec3(0,.38,0),vec3(.50,.38,.50),.03),17.);r=mm(r,vec2(box(p-vec3(0,.78,0),vec3(.56,.10,.56),.03),17.));r=mm(r,vec2(min(box(p-vec3(0,.45,0),vec3(.10,.46,.58),.01),box(p-vec3(0,.45,0),vec3(.58,.46,.10),.01)),22.));vec3 q=a-vec3(.22,1.02,0);q.xy=R(.5)*q.xy;r=mm(r,vec2(max(abs(length(q.xy*vec2(.75,1.3))-.17)-.045,abs(q.z)-.09),22.));r=mm(r,vec2(length(p-vec3(0,.94,0))-.10,22.));}
 else if(o==44){vec3 q=p-vec3(0,.95,0);r=vec2(length(q*vec3(1.,.86-.10*q.y,1.))-.48,25.);r=mm(r,vec2(keg(p-vec3(0,.40,0),.08,.02,.05),25.));float w=.05*sin(p.y*9.);r=mm(r,vec2(cap(p-vec3(w,0,0),vec3(0,-.4,0),vec3(0,.38,0),.014,.014),45.));}
 else if(o==45){vec3 q=p;q.xy=R(.6)*(q.xy-vec2(0,.6));r=vec2(cap(q,vec3(0,-.62,0),vec3(0,.42,0),.075,.065),3.);r=mm(r,vec2(box(q-vec3(0,.50,0),vec3(.36,.15,.15),.04),46.));r=mm(r,vec2(zyl((q-vec3(-.40,.50,0)).yxz,.18,.05,.02),46.));}
 else if(o==46){vec3 q=p-vec3(0,.52,0);q.yz=R(-.9)*q.yz;float d=max(length(q)-.55,q.y);r=vec2(d-.015*noise(q*22.),3.);r=mm(r,vec2(max(max(abs(length(q)-.46)-.05,q.y-.012),-q.y-.06),45.));r=mm(r,vec2(max(length(q)-.44,abs(q.y+.13)-.02),45.));}
 else if(o==47){float h=.03*abs(s);vec3 q=p-vec3(0,.36+h,0);r=vec2(ell(q,vec3(.50,.28,.36)),40.);for(int i=0;i<3;i++){float f=float(i);float w=.09*sin(uT*1.+f*2.1);vec3 k=vec3(.62+.02*f,.24+w,.20-.20*f);r=mm(r,vec2(min(cap(a,vec3(.36,.32+h,.16-.16*f),k,.055,.045),cap(a,k,vec3(.78,.02,.26-.26*f),.045,.02)),40.));}vec3 z=vec3(a.x,p.y,p.z)-vec3(.58,.72+h+.06*s,.28);r=mm(r,vec2(cap(a,vec3(.40,.40+h,.22),vec3(.56,.60+h,.28),.07,.06),40.));float sc=max(length(z*vec3(1.,.85,1.5))-.20,-max(abs(z.x)-.05-.2*z.y,-z.y));r=mm(r,vec2(sc*.7,40.));vec3 e=a-vec3(.16,.72+h,.24);r=mm(r,vec2(cap(a,vec3(.14,.52+h,.18),vec3(.16,.70+h,.22),.035,.035),40.));r=mm(r,auge(e,.105));float mu=max(tor((q-vec3(0,-.02,.33)).xzy,.11,.018),q.y+.02);r=mm(r,vec2(mu,46.));}
 else if(o==48){vec3 q=p-vec3(0,.28,0);r=vec2(max(ell(q,vec3(.52,.40,.60)),-q.y),50.);r=mm(r,vec2(ell(p-vec3(0,.26,0),vec3(.56,.10,.64)),41.));r=mm(r,vec2(ell(p-vec3(0,.40,.80),vec3(.20,.19,.22)),43.));r=mm(r,vec2(cap(p,vec3(0,.28,.5),vec3(0,.36,.75),.12,.12),43.));r=mm(r,auge(a-vec3(.11,.50,.92),.07));vec3 f=a-vec3(.56,.17,.34);f.xz=R(-.5+.35*s)*f.xz;r=mm(r,vec2(ell(f,vec3(.34,.055,.15)),43.));f=a-vec3(.42,.15,-.50);f.xz=R(.6-.3*s)*f.xz;r=mm(r,vec2(ell(f,vec3(.22,.05,.12)),43.));}
 else if(o==49){vec3 q=p-vec3(0,.6,0);q.z+=.06*sin(q.x*3.+uT);r=vec2(ell(q-vec3(.08,0,0),vec3(.50,.36,.20)),51.);float sch=plat(max(abs(q.y)-.36*clamp((-q.x-.30)*2.4,0.,1.),abs(q.x+.56)-.24),q.z,.03);r=mm(r,vec2(sch*.7,25.));r=mm(r,vec2(plat(max(length(q.xy-vec2(.0,.24))-.26,.16-q.y),q.z,.025),25.));r=mm(r,vec2(ell(q-vec3(.10,-.10,.20),vec3(.14,.06,.05)),25.));r=mm(r,auge(vec3(q.x-.36,q.y-.07,q.z-.14),.085));}
 else if(o==50){vec3 q=p-vec3(0,.6,0);q.y+=.42*q.x*q.x;float x=q.x;float b=length(q.yz)-.27*sqrt(max(0.,1.-pow(abs(x-.08)/.85,2.)));b=max(b*.7,abs(x-.08)-.85);r=vec2(b,52.);r=mm(r,vec2(ell(q-vec3(.90,-.04,0),vec3(.20,.06,.08)),52.));vec3 f=q-vec3(-.02,.30,0);f.x+=.35*f.y;r=mm(r,vec2(ell(f,vec3(.15,.20,.03)),52.));f=vec3(q.x-.28,q.y+.20,abs(q.z)-.24);f.xy=R(.5)*f.xy;r=mm(r,vec2(ell(f,vec3(.09,.03,.18)),52.));r=mm(r,vec2(ell(vec3(q.x+.86,q.y,abs(q.z)-.13),vec3(.13,.03,.17)),52.));r=mm(r,auge(vec3(q.x-.62,q.y-.04,q.z-.155),.05));}
 else if(o==51){vec3 q=p-vec3(0,.52,0);r=vec2(smin(ell(q-vec3(.18,0,0),vec3(.78,.50,.52)),cap(q,vec3(-.3,-.05,0),vec3(-1.05,.28,0),.28,.08),.25),53.);r=mm(r,vec2(ell(vec3(q.x+1.15,q.y-.36,abs(q.z)-.20),vec3(.16,.05,.26)),53.));vec3 f=vec3(q.x-.25,q.y+.30,abs(q.z)-.56);f.yz=R(-.4)*f.yz;r=mm(r,vec2(ell(f,vec3(.16,.05,.26)),53.));r=mm(r,auge(vec3(q.x-.62,q.y+.02,q.z-.40),.07));for(int i=0;i<5;i++){float w=float(i)*1.2566;vec3 d=vec3(cos(w)*.30,0,sin(w)*.30);float t=clamp((q.y-.45)/.75,0.,1.);r=mm(r,vec2((length(q-vec3(.25,0,0)-vec3(d.x*t*t,q.y,d.z*t*t))-.05-.05*t)*.6+max(0.,.45-q.y)+max(0.,q.y-1.15),12.));}}
 else if(o==52){vec3 q=p-vec3(0,.5,0);r=vec2(ell(q,vec3(.15,.13,.38)),45.);r=mm(r,vec2(length(q-vec3(0,.08,.38))-.12,45.));r=mm(r,vec2(cap(q,vec3(0,.05,.48),vec3(0,.02,.62),.04,.012),47.));r=mm(r,vec2(length(vec3(abs(q.x)-.07,q.y-.11,q.z-.45))-.025,46.));float l=abs(q.x);float h=.30*s*l+.10*l*(1.-l)*2.;float fl=max(abs(q.y-h-.04)-.022,max(abs(q.z+.05+.16*l*l)-.17*(1.-.55*l),l-.95));r=mm(r,vec2(fl*.7,l>.72?46.:45.));r=mm(r,vec2(max(ell(q-vec3(0,.0,-.42),vec3(.14,.03,.16)),-1.),45.));}
 else if(o==53){vec3 q=p;q.x+=.45*q.y*q.y;float d=max(max(length(vec2(q.x,q.z*3.2))-.42*(1.-q.y*.92),q.y-1.),-q.y-.05);r=vec2(d*.5,54.);r=mm(r,vec2(max(tor(p-vec3(0,.0,0),.62,.03),-.2),45.));}
 else if(o==54){vec3 q=p-vec3(0,.36,0);float ru=max(ell(q-vec3(0,.12,0),vec3(1.05,.55,.42)),q.y-.10+.0-.22*q.x*q.x);r=vec2(ru,3.);r=mm(r,vec2(box(p-vec3(-.78,.66,0),vec3(.26,.20,.30),.02),3.));r=mm(r,vec2(box(p-vec3(-.78,.88,0),vec3(.29,.03,.33),.01),8.));for(int i=0;i<2;i++){float x=i==0?.38:-.22,h=i==0?1.65:1.95;r=mm(r,vec2(cap(p,vec3(x,.3,0),vec3(x,h,0),.04,.03),3.));vec3 v=p-vec3(x+.10,h-.62,0);v.x-=.16*cos(v.y*2.6);float sg=max(abs(v.x)-.018,max(abs(v.y)-.42,abs(v.z)-.48+.10*v.y));r=mm(r,vec2(sg*.8,55.));}vec3 fl=p-vec3(-.42,2.05,0);r=mm(r,vec2(cap(p,vec3(-.22,1.9,0),vec3(-.22,2.25,0),.02,.02),3.));r=mm(r,vec2(box(fl+vec3(0,0,.03*sin(p.x*12.)),vec3(.20,.14,.012),.003)*.7,46.));r=mm(r,vec2(length(fl-vec3(0,.02,.03))-.07,45.));for(int i=0;i<3;i++)r=mm(r,vec2(zyl((p-vec3(-.35+float(i)*.35,.38,.42)).xzy,.07,.06,.01),46.));}
 else if(o==55){vec3 q=p-vec3(0,.28,0);float ru=max(max(ell(q-vec3(-.15,.16,0),vec3(1.35,.50,.40)),q.y-.16),-1.05-q.x);r=vec2(ru,45.);r=mm(r,vec2(max(ell(q-vec3(-.15,.16,0),vec3(1.37,.52,.42)),abs(q.y-.02)-.035),17.));r=mm(r,vec2(box(p-vec3(-.25,.60,0),vec3(.60,.16,.28),.06),45.));r=mm(r,vec2(box(p-vec3(-.22,.62,0),vec3(.61,.07,.29),.05),46.));r=mm(r,vec2(box(p-vec3(-.38,.88,0),vec3(.36,.12,.22),.06),45.));r=mm(r,vec2(box(p-vec3(-.34,.90,0),vec3(.36,.055,.23),.05),42.));r=mm(r,vec2(cap(p,vec3(-.55,.98,0),vec3(-.68,1.35,0),.03,.02),45.));r=mm(r,vec2(max(length(p-vec3(-.45,1.02,0))-.07,-1.),45.));}
 else if(o==56){vec3 q=p-vec3(0,.6,0);r=vec2(ell(q,vec3(.85,.25,.24)),45.);r=mm(r,vec2(max(abs(q.y+.02)-.03,ell(q,vec3(.865,.262,.25))),17.));r=mm(r,vec2(ell(q-vec3(.20,.17,0),vec3(.22,.17,.15)),42.));vec3 f=q-vec3(.12,-.06,0);r=mm(r,vec2(box(f,vec3(.17,.025,1.0),.02),17.));r=mm(r,vec2(box(q-vec3(-.72,.05,0),vec3(.10,.02,.36),.02),17.));vec3 v=q-vec3(-.76,.22,0);v.x+=.3*v.y;r=mm(r,vec2(box(v,vec3(.11,.20,.02),.02),17.));r=mm(r,vec2(length(q-vec3(.86,0,0))-.08,17.));vec3 pr=q-vec3(.92,0,0);pr.yz=R(uT)*pr.yz;r=mm(r,vec2(box(pr,vec3(.015,.36,.045),.01),46.));}
 else if(o==57){vec3 q=p-vec3(0,1.65,0);float w=q.y<0.?1.+.42*q.y:1.;r=vec2((length(vec3(q.x/max(w,.3),q.y,q.z/max(w,.3)))-.82)*.6,56.);r=vec2(max(r.x,-q.y-.95),56.);r=mm(r,vec2(box(p-vec3(0,.16,0),vec3(.20,.15,.20),.04),3.));r=mm(r,vec2(box(p-vec3(0,.32,0),vec3(.225,.03,.225),.02),3.));vec3 e=vec3(abs(p.x),p.y,abs(p.z));r=mm(r,vec2(cap(e,vec3(.18,.32,.18),vec3(.32,.86,.32),.012,.012),46.));r=mm(r,vec2(length(p-vec3(0,.62,0))-.07,19.));}
 else if(o==58){vec3 b=p-vec3(0,.16,0);float bo=ell(b,vec3(.80,.32,.32));bo=max(bo,b.y-.10);r=vec2(bo,17.);r=mm(r,vec2(max(abs(b.y-.10)-.03,ell(b,vec3(.83,.36,.35))),45.));r=mm(r,vec2(cap(p,vec3(.05,.1,0),vec3(.05,1.75,0),.03,.02),3.));vec3 g=p-vec3(.02,.42,0);float z=g.z-.10*sin(clamp(g.y,0.,1.3)*2.4);float se=max(max(abs(z)-.015,g.x),max(-g.x+g.y*.56-.70,-g.y));r=mm(r,vec2(max(abs(z)-.015,max(g.x,max(-(g.x)*1.8+g.y-1.26,-g.y)))*.6,45.));r=mm(r,vec2(max(abs(z)-.015,max(.10-g.x,max(g.x*2.1+g.y-1.18,-g.y)))*.6,25.));}
 else if(o==59){vec3 q=p-vec3(0,1.0,0);float l=length(q.xy);float d=max(max(l-.90,q.y+.0),abs(q.z)-.13);r=vec2(max(d,l-.70),57.);r=mm(r,vec2(max(d,max(l-.78,.70-l)),45.));r=mm(r,vec2(max(d,.78-l),43.));}
 else if(o==60){r=vec2(keg(p-vec3(0,.52,0),.26,.36,.46),47.);r=mm(r,vec2(keg(p-vec3(0,.16,0),.27,.29,.10),40.));r=mm(r,vec2(max(abs(length(p.xz)-.27-.105*p.y)-.02,abs(p.y-.56)-.52),4.));r=mm(r,vec2(cap(p,vec3(-.05,.8,0),vec3(.28,1.5,0),.035,.035),44.));vec3 o2=p-vec3(-.34,1.05,.05);r=mm(r,vec2(zyl(o2.xzy,.24,.035,.01),47.));r=mm(r,vec2(tor(o2.xzy,.23,.04),41.));vec3 u=p-vec3(.30,1.05,-.2);r=mm(r,vec2(max(abs(length(u-vec3(0,-.10,0))-.42)-.015,-u.y+.10),7.));}
 else if(o==61){vec3 q=p-vec3(0,.55,0);q.xz=R(.5)*q.xz;r=vec2(box(q,vec3(.42),.10),45.);float d=length(q-vec3(0,0,.42))-.10;vec3 e=vec3(q.x,abs(q.y)-.22,abs(q.z)-.22);d=min(d,length(e-vec3(.42,0,0))-.09);d=min(d,length(vec3(e.x+.42,e.yz))-.09);vec3 k=vec3(abs(q.x)-.22,q.y-.42,abs(q.z)-.22);d=min(d,length(k)-.09);r.x=max(r.x,-d);r=mm(r,vec2(max(d+.012,box(q,vec3(.405),.08)),40.));}
 else if(o==62){vec3 q=p-vec3(0,.95,0);q.xy=R(.15)*q.xy;r=vec2(ell(q,vec3(.27,.95,.06)),17.);r=mm(r,vec2(max(ell(q,vec3(.275,.955,.066)),abs(q.x)-.05),45.));r=mm(r,vec2(max(ell(q,vec3(.275,.955,.066)),abs(q.y+.25)-.10),25.));}
 else if(o==63){vec3 q=p-vec3(0,.55,0);q.xy=R(.7+.12*s)*q.xy;r=vec2(smin(zyl(q-vec3(0,-.12,0),.20,.36,.08),zyl(q-vec3(0,.42,0),.075,.20,.02),.12),58.);r=mm(r,vec2(zyl(q-vec3(0,.66,0),.065,.07,.02),3.));r=mm(r,vec2(zyl(q-vec3(0,-.10,.0),.205,.17,.01),55.));}
 else if(o==64){float g=1e3;vec3 q=vec3(abs(p.x)-.13,p.y,abs(p.z)-.13);g=max(length(q.xz)-.03,abs(p.y-1.3)-1.3);float f=fract(p.y/.30)-.5;vec3 k=vec3(p.x,f*.30,p.z);float zi=mod(floor(p.y/.30),2.)*2.-1.;g=min(g,max(min(length(vec2(k.y-zi*p.x*1.0,abs(p.z)-.13))-.018,length(vec2(k.y-zi*p.z*1.0,abs(p.x)-.13))-.018)*.7,max(abs(p.y-1.3)-1.3,max(abs(p.x),abs(p.z))-.15)));vec3 u=p-vec3(0,2.6,0);u.xz=R(-.25+.25*s)*u.xz;vec3 v=vec3(u.x-.65,u.y,abs(u.z)-.09);g=min(g,max(min(length(v.yz)-.028,length(vec2(u.y-.18,u.z))-.028),abs(u.x-.65)-1.25));g=min(g,max(length(vec2((fract(u.x/.3)-.5)*.3,u.z))-.018,max(abs(u.y-.09)-.09,abs(u.x-.65)-1.25)));r=vec2(g,41.);r=mm(r,vec2(box(u-vec3(-.50,-.14,0),vec3(.20,.16,.16),.02),46.));r=mm(r,vec2(box(p-vec3(.18,2.42,.12),vec3(.15,.15,.13),.03),41.));r=mm(r,vec2(cap(u,vec3(1.45,0,0),vec3(1.45,-.9,0),.012,.012),46.));r=mm(r,vec2(box(u-vec3(1.45,-1.02,0),vec3(.24,.05,.12),.01),3.));r=mm(r,vec2(box(p-vec3(0,.05,0),vec3(.32,.06,.32),.02),11.));}
 else if(o==65){float d=box(p-vec3(0,.16,0),vec3(.46,.18,.40),.03);vec3 e=vec3(abs(p.x)-.44,p.y,abs(p.z)-.38);d=min(d,zyl(e-vec3(0,.26,0),.15,.28,.02));d=min(d,keg(e-vec3(0,.66,0),.17,.01,.13));d=min(d,zyl(p-vec3(0,.45,0),.20,.30,.02));d=min(d,keg(p-vec3(0,.88,0),.22,.01,.15));r=vec2(d-.012*noise(p*24.),59.);r=mm(r,vec2(cap(p,vec3(0,1.,0),vec3(0,1.32,0),.015,.015),3.));r=mm(r,vec2(box(p-vec3(.12,1.24,0),vec3(.12,.07,.01),.003),40.));r=mm(r,vec2(box(p-vec3(0,.14,.41),vec3(.08,.13,.01),.01),46.));r=mm(r,vec2(max(keg(p-vec3(.95,.18,.35),.15,.21,.18),-keg(p-vec3(.95,.24,.35),.12,.18,.18)),42.));}
 else if(o==66){float w=atan(p.x,p.z),l=length(p.xz);float ra=.26+.36*pow(.5+.5*cos(w*5.),1.6);float h=.16*(1.-l/ra);r=vec2(max(l-ra,abs(p.y)-max(h,.0)-.03)*.55,60.);}
 else if(o==67){float h=.03+.012*sin(p.z*9.)*sin(p.x*5.);r=vec2(max(abs(p.y-.02)-h,max(abs(p.x)-.34,abs(p.z)-.68))*.7,7.);}
 else if(o==68){float d=1e3;for(int i=0;i<9;i++){float f=float(i);vec3 k=vec3(sin(f*2.4)*.75*sqrt(f/9.),.08+.02*f,cos(f*2.4)*.45*sqrt(f/9.));d=min(d,length(p-k)-.10);}r=vec2(d,20.);}
 else if(o==69){vec3 q=p-vec3(0,.1,0);r=vec2(max(ell(q,vec3(.62,.62,.72)),-q.y),41.);r=mm(r,vec2(max(ell(q,vec3(.75,.09,.92)),-q.y-.02),41.));r=mm(r,vec2(max(max(abs(q.x)-.07,ell(q,vec3(.65,.67,.75))),-q.y),45.));}
 else if(o==70){float d=1e3;vec2 q=abs(p.xy-vec2(0,.7));d=pow(pow(q.x,.62)+pow(q.y,.62),1.6)-.62;r=vec2(max(d*.35,abs(p.z)-.12*(1.-min(1.,length(q)*1.5))-.02),8.);}
 else if(o==71){vec3 q=p-vec3(0,.7,0);q.xy=R(-.5)*q.xy;r=vec2(zyl((q-vec3(0,.42,0)).yxz,.17,.42,.03),25.);r=mm(r,vec2(min(cap(q,vec3(.50,.42,0),vec3(.56,.10,0),.03,.03),cap(q,vec3(.56,.10,0),vec3(0,.05,0),.03,.03)),46.));r=mm(r,vec2(cap(q,vec3(0,.05,0),vec3(0,-.55,0),.075,.085),3.));}
 else if(o==72){r=vec2(box(p-vec3(0,.42,0),vec3(.50,.42,.38),.03),42.);r=mm(r,vec2(box(p-vec3(0,.86,0),vec3(.55,.05,.43),.02),45.));r=mm(r,vec2(box(p-vec3(0,.91,0),vec3(.22,.02,.05),.01),46.));vec3 q=p-vec3(.03,1.10,0);q.xy=R(.12)*q.xy;r=mm(r,vec2(box(q,vec3(.20,.28,.02),.01),45.));r=mm(r,vec2(plat(herz((q.xy-vec2(0,.02))*4.)/4.,q.z-.02,.02)*.8,40.));}
 else if(o==73){float g=max(length(p.xz)-.16,0.);r=vec2(smin(cap(p,vec3(0,0,0),vec3(0,.9,0),.15,.10),1e3,.1),10.);float d=length(p-vec3(0,1.35,0))-.58;d=smin(d,length(p-vec3(.38,1.1,.15))-.36,.12);d=smin(d,length(p-vec3(-.38,1.12,.1))-.38,.12);d=smin(d,length(p-vec3(.05,1.75,0))-.36,.12);r=mm(r,vec2((d-.07*noise(p*12.))*.75,9.));}
 else if(o==74){r=vec2(box(p-vec3(0,.30,0),vec3(.62,.035,.17),.015),3.);r=mm(r,vec2(box(p-vec3(0,.56,-.17),vec3(.62,.13,.025),.012),3.));r=mm(r,vec2(min(box(a-vec3(.48,.15,0),vec3(.035,.15,.15),.01),cap(a,vec3(.48,.28,-.16),vec3(.48,.66,-.19),.025,.025)),46.));}
 else if(o==75){vec3 e=vec3(abs(p.x),p.y,abs(p.z+.05));r=vec2(cap(e,vec3(.52,0,.46),vec3(.40,.95,.36),.045,.045),45.);r=mm(r,vec2(box(p-vec3(0,.96,0),vec3(.62,.04,.56),.01),45.));r=mm(r,vec2(box(p-vec3(0,1.32,-.05),vec3(.42,.34,.38),.02),40.));r=mm(r,vec2(giebel(p-vec3(0,0,-.05),1.98,.62,.58,.50,.035),45.));r=mm(r,vec2(box(p-vec3(0,1.36,.33),vec3(.24,.18,.02),.01),4.));r=mm(r,vec2(min(box(p-vec3(-.34,1.36,.335),vec3(.03,.10,.02),.005),box(p-vec3(-.34,1.36,.335),vec3(.10,.03,.02),.005)),45.));float le=1e3;for(int i=0;i<6;i++)le=min(le,box(p-vec3(0,.12+float(i)*.16,.98-float(i)*.075),vec3(.16,.015,.03),.004));r=mm(r,vec2(le,3.));vec3 t=p-vec3(.66,1.25,.4);r=mm(r,vec2(tor(t.xzy,.16,.05),47.));}
 else if(o==76){r=vec2(ell(p-vec3(0,.18,0),vec3(.95,.24,.62))-.02*noise(p*7.),59.);r=mm(r,vec2(ell(p-vec3(-.05,.30,-.05),vec3(.66,.18,.42)),9.));vec3 b=vec3(.16,1.22,0);r=mm(r,vec2(min(cap(p,vec3(0,.3,0),vec3(.03,.8,0),.08,.065),cap(p,vec3(.03,.8,0),b,.065,.05)),10.));vec3 q=p-b;for(int i=0;i<7;i++){float w=float(i)*.898;vec3 v=q;v.xz=R(w)*v.xz;float l=v.x,h=.34*l-.95*l*l,br=.17*sin(PI*pow(clamp(l/.75,0.,1.),.6))+.004;float y=v.y-h+abs(v.z)*.5;r=mm(r,vec2(max(max(abs(y)-.014,abs(v.z)-br),max(-l,l-.75))*.55,9.));}r=mm(r,vec2(ell(p-vec3(0,.0,0),vec3(1.25,.05,.85)),12.));}
 else if(o==77){float d=1e3;vec3 q=p-vec3(0,.10,0);vec2 u=vec2(q.x+q.z,q.x-q.z)*.7071;d=min(box(vec3(u.x,q.y,u.y),vec3(.62,.07,.15),.03),box(vec3(u.x,q.y,u.y),vec3(.15,.07,.62),.03));r=vec2(d,40.);}
 else if(o==78){vec3 q=p-vec3(0,.8,0);float d=(abs(q.x)*1.5+abs(q.y)*(q.y<0.?.85:1.2)-.72)*.5;r=vec2(max(d,abs(q.z+.1*q.y*q.y)-.02),61.);for(int i=0;i<4;i++){float f=float(i);vec3 k=p-vec3(.10*sin(f*1.7+uT),-.15-f*.20,0);r=mm(r,vec2(ell(vec3(abs(k.x)-.08,k.yz),vec3(.09,.05,.02)),f==1.?41.:f==2.?42.:44.));}}
 else if(o==79){vec3 q=p-vec3(0,.62,0);float n=length(q)-.55;r=vec2(n,62.);}
 else if(o==80){vec3 q=p-vec3(0,.55,0);r=vec2(length(q*vec3(1.,.92,1.))-.40,49.);for(int i=0;i<8;i++){float w=float(i)*.785+.39;vec3 d=vec3(cos(w),0,sin(w));vec3 m=d*(.55+.05*sin(uT+float(i)))+vec3(0,.14,0);r.x=min(smin(r.x,cap(p,d*.25+vec3(0,.32,0),m,.12,.08),.08),cap(p,m,d*.80+vec3(0,.08+.07*sin(uT+float(i)*2.),0),.08,.03));}r=mm(r,auge(a-vec3(.15,.66,.34),.10));}
 else if(o==99)r=vec2(1e3,0.);
 else if(o==81){r=vec2(zyl(p-vec3(0,.05,0),.42,.06,.02),46.);vec3 q=p-vec3(0,.55,0);q.xy=R(.35)*q.xy;q.xz=R(uT)*q.xz;float k=length(q.xz);r=mm(r,vec2(max(k-.34+.42*max(0.,abs(q.y-.02)-.10),abs(q.y)-.42)*.8,47.));r=mm(r,vec2(max(abs(q.y-.02)-.05,k-.36),45.));}
 return r;}
uniform float uX;vec2 tanne(vec3 p,float h){ // p am Fuß, h Höhe
 p/=h;float w=atan(p.x,p.z),r=length(p.xz);vec2 e=vec2(zyl(p-vec3(0,.05,0),.055,.07,.01),10.);
 for(int i=0;i<4;i++){float f=float(i);float y0=.12+f*.19,ho=.36-f*.045,ra=.36-f*.075;float k=clamp((p.y-y0)/ho,0.,1.);float d=max(r-ra*(1.-k)*(1.+.10*cos(w*9.+f*2.)),y0+.05*(r/ra)*0.-p.y+.03*cos(w*9.+f*2.));d=max(d,p.y-y0-ho);e=mm(e,vec2(d*.62,9.));}
 float a=p.y*30.+w;for(int i=0;i<16;i++){float f=float(i);float y=.17+f*.047,an=f*2.4,ra=.37*(1.-(y-.12)/.90)+.0;vec3 b=vec3(sin(an)*ra,y,cos(an)*ra);e=mm(e,vec2(length(p-b)-.026,90.+mod(f,5.)));}
 e=mm(e,vec2(plat(stern2(p.xy-vec2(0,.99),.085),p.z,.018)-.006,95.));e.x*=h;return e;}

vec2 deko(vec3 p,int o){vec2 r=vec2(1e3,0.);
 if(o==200)return tanne(p,1.9);
 if(o==201){r=vec2(ell(p-vec3(0,.32,0),vec3(.38,.34,.38)),99.);r=mm(r,vec2(length(p-vec3(0,.80,0))-.27,99.));r=mm(r,vec2(length(p-vec3(0,1.18,0))-.205,99.));
  r=mm(r,vec2(tor(p-vec3(0,1.01,0),.175,.055),90.));r=mm(r,vec2(box(p-vec3(.13,.86,.24),vec3(.05,.17,.03),.02),90.));
  r=mm(r,vec2(cap(p,vec3(0,1.17,.19),vec3(.02,1.14,.42),.042,.008),47.));vec3 a=vec3(abs(p.x),p.yz);r=mm(r,vec2(length(a-vec3(.075,1.25,.18))-.028,18.));
  for(int i=0;i<3;i++)r=mm(r,vec2(length(p-vec3(0,.68+float(i)*.12,.255+(i==1?.015:0.)))-.026,18.));
  for(int i=0;i<4;i++){float w=-.6+float(i)*.4;r=mm(r,vec2(length(p-vec3(sin(w)*.11,1.105-.0+.03*w*w,.185))-.014,18.));}
  r=mm(r,vec2(zyl(p-vec3(0,1.355,0),.24,.018,.01),46.));r=mm(r,vec2(zyl(p-vec3(0,1.49,0),.155,.14,.02),46.));r=mm(r,vec2(zyl(p-vec3(0,1.40,0),.162,.028,.005),90.));
  r=mm(r,vec2(cap(a,vec3(.24,.86,.05),vec3(.60,1.08,.10),.02,.014),10.));r=mm(r,vec2(cap(a,vec3(.50,1.02,.08),vec3(.58,.98,.14),.013,.01),10.));return r;}
 if(o==202){for(int j=0;j<2;j++){vec3 q=p;q.x=(j==0?q.x+.0:-q.x);q.xy=R(j==0?.28:.28)*(q.xy-vec2(-.10,0.));q.z-=float(j)*.09;float d=cap(q,vec3(0),vec3(0,.95,0),.065,.065);vec3 h=q-vec3(.17,.95,0);float b=length(vec2(length(h.xy)-.17,h.z))-.065;d=min(d,max(b,-h.y));r=mm(r,vec2(d,96.));}
  r=mm(r,vec2(ell(p-vec3(-.10,.50,.10),vec3(.13,.08,.06)),90.));r=mm(r,vec2(ell(p-vec3(.10,.50,.10),vec3(.13,.08,.06)),90.));r=mm(r,vec2(length(p-vec3(0,.50,.13))-.05,95.));return r;}
 if(o==203){r=vec2(tor(p.xzy,.40,.13)-.03*sin(atan(p.x,p.y)*22.)*sin(p.z*30.),9.);for(int i=0;i<9;i++){float a=float(i)*.698;r=mm(r,vec2(length(p-vec3(sin(a)*.40,cos(a)*.40,.13))-.05,90.+mod(float(i),2.)));}
  r=mm(r,vec2(ell(vec3(abs(p.x)-.13,p.y+.40,p.z-.15),vec3(.15,.10,.06)),90.));r=mm(r,vec2(length(p-vec3(0,-.40,.18))-.06,95.));return r;}
 if(o==204){vec3 q=p-vec3(-.22,.20,0);r=vec2(box(q,vec3(.24,.20,.22),.02),40.);r=mm(r,vec2(min(box(q,vec3(.045,.21,.23),.01),box(q,vec3(.25,.21,.045),.01)),41.));r=mm(r,vec2(ell(vec3(abs(q.x)-.08,q.y-.25,q.z),vec3(.09,.05,.04)),41.));
  q=p-vec3(.26,.15,.10);q.xz=R(.4)*q.xz;r=mm(r,vec2(box(q,vec3(.17,.15,.17),.02),43.));r=mm(r,vec2(min(box(q,vec3(.035,.16,.18),.01),box(q,vec3(.18,.16,.035),.01)),45.));r=mm(r,vec2(ell(vec3(abs(q.x)-.06,q.y-.19,q.z),vec3(.07,.04,.03)),45.));
  q=p-vec3(-.02,.11,.34);q.xz=R(-.3)*q.xz;r=mm(r,vec2(box(q,vec3(.15,.11,.12),.02),42.));r=mm(r,vec2(min(box(q,vec3(.03,.12,.13),.01),box(q,vec3(.16,.12,.03),.01)),45.));return r;}
 if(o==205){float h=clamp(p.y/.62,0.,1.);vec3 q=p-vec3(.16*h*h*h,0,0);r=vec2(max(length(q.xz)-.30*(1.-h*.93)-.02,max(-p.y,p.y-.62))*.75,40.);r=mm(r,vec2(tor(p-vec3(0,.03,0),.30,.085)-.012*noise(p*30.),99.));r=mm(r,vec2(length(p-vec3(.19,.64,0))-.10-.01*noise(p*30.),99.));return r;}
 return r;}

vec2 zug(vec3 p,vec2 a,vec2 b,float r){return vec2(cap(p,vec3(a,0),vec3(b,0),r,r),41.);}
vec2 ziffer(vec3 p,int z){float r=.135;vec2 e=vec2(1e3,41.);
 if(z==0){float d=length(max(abs(p.xy-vec2(0,.55))-vec2(.0,.20),0.))-.27;e.x=length(vec2(d,p.z))-r;}
 else if(z==2){vec2 q=p.xy-vec2(0,.77);float an=atan(q.y,q.x);float d=an>-.75&&an<2.9?abs(length(q)-.25):1e3;d=min(d,min(length(q-.25*vec2(cos(-.75),sin(-.75))),length(q-.25*vec2(cos(2.9),sin(2.9)))));e.x=length(vec2(d,p.z))-r;
  e=mm(e,zug(p,vec2(.183,.60),vec2(-.25,.12),r));e=mm(e,zug(p,vec2(-.25,.12),vec2(.27,.12),r));}
 else {e=zug(p,vec2(-.26,1.01),vec2(.27,1.01),r);e=mm(e,zug(p,vec2(.27,1.01),vec2(-.08,.12),r));}
 return e;}
vec2 party(vec3 p,int o){vec2 r=vec2(1e3,0.);
 if(o==210){float h=clamp(p.y/.72,0.,1.);r=vec2(max(length(p.xz)-.30*(1.-h)-.012,max(-p.y,p.y-.72))*.8,97.);r=mm(r,vec2(tor(p-vec3(0,.02,0),.30,.05)-.014*sin(atan(p.x,p.z)*18.),95.));float w=atan(p.x,p.z);r=mm(r,vec2((length(p-vec3(0,.74,0))-.10-.02*sin(w*9.)*sin(p.y*50.))*.7,41.));return r;}
 if(o==211){r=vec2(box(p-vec3(0,.19,0),vec3(.36,.19,.26),.02),98.);for(int i=0;i<3;i++){float f=float(i)-1.;vec3 q=p-vec3(f*.24,.36,-.02+.06*abs(f));q.xy=R(f*.16)*q.xy;r=mm(r,vec2(zyl(q-vec3(0,.42,0),.085,.24,.01),i==0?40.:i==1?42.:44.));r=mm(r,vec2(zyl(q-vec3(0,.30,0),.092,.025,.005),41.));r=mm(r,vec2(keg(q-vec3(0,.76,0),.12,.005,.11),41.));r=mm(r,vec2(cap(q,vec3(.10,-.1,0),vec3(.10,.5,0),.014,.014),10.));}return r;}
 if(o==212){r=vec2(max(keg(p-vec3(-.12,.22,0),.21,.27,.22),-keg(p-vec3(-.12,.30,0),.18,.24,.22)),47.5);r.y=45.;r=mm(r,vec2(tor(p-vec3(-.12,.44,0),.265,.025),41.));
  for(int i=0;i<6;i++){float w=float(i)*1.05;r=mm(r,vec2(box(p-vec3(-.12+sin(w)*.15,.42,cos(w)*.15),vec3(.06),.015),99.));}
  vec3 q=p-vec3(-.10,.30,0);q.xy=R(.20)*q.xy;float b=cap(q,vec3(0),vec3(0,.26,0),.12,.12);b=smin(b,cap(q,vec3(0,.30,0),vec3(0,.62,0),.055,.045),.12);r=mm(r,vec2(b,43.));r=mm(r,vec2(cap(q,vec3(0,.52,0),vec3(0,.66,0),.056,.055),41.));r=mm(r,vec2(length(q-vec3(0,.74,0))-.06,10.));
  for(int i=0;i<2;i++){vec3 g=p-vec3(.32+float(i)*.20,0,.12-float(i)*.10);r=mm(r,vec2(zyl(g-vec3(0,.015,0),.075,.012,.005),45.));r=mm(r,vec2(cap(g,vec3(0),vec3(0,.22,0),.014,.014),45.));r=mm(r,vec2(keg(g-vec3(0,.36,0),.045,.075,.14),41.));}return r;}
 if(o==213){vec3 q=p;float k=q.x<-.86?-1.29:q.x<0.?-.43:q.x<.86?.43:1.29;int z=k<-1.?2:k<0.?0:k<1.?2:7;q.x-=k;q.y-=.16;r=ziffer(q,z);r.x*=.8;r=mm(r,vec2(box(p-vec3(0,.09,0),vec3(1.85,.09,.30),.03),98.));return r;}
 if(o==214){r=vec2(ell(p-vec3(0,.36,0),vec3(.34,.29,.42)),44.);vec3 h=p-vec3(0,.52,.36);float d=length(h)-.25;r.x=smin(r.x,d,.08);r.x=smin(r.x,zyl((h-vec3(0,-.03,.25)).xzy,.095,.05,.02),.03);vec3 a=vec3(abs(p.x),p.yz);r=mm(r,vec2(cap(a,vec3(.18,.2,.22),vec3(.18,.05,.24),.075,.07),44.));r=mm(r,vec2(cap(a,vec3(.18,.2,-.22),vec3(.18,.05,-.22),.075,.07),44.));r=mm(r,vec2(ell(a-vec3(.15,.75,.34),vec3(.07,.10,.035)),44.));
  r=mm(r,vec2(length(a-vec3(.095,.57,.585))-.030,18.));r=mm(r,vec2(length(a-vec3(.035,.49,.665))-.017,18.));vec3 k=p-vec3(.16,.42,.68);k.z+=.0;for(int i=0;i<4;i++){float w=float(i)*1.5708+.78;r=mm(r,vec2(ell(k-vec3(cos(w)*.075,sin(w)*.075,0),vec3(.07,.07,.022)),43.));}r=mm(r,vec2(cap(k,vec3(0),vec3(.03,-.16,0),.012,.01),43.));return r;}
 return r;}
vec2 szeneX(vec3 p){if(uObj>209.)return party(p,int(uObj+.5));if(uObj>199.)return deko(p,int(uObj+.5));vec2 r;int ob=int(uObj+.5);float hoch=P[30];gS=P[28];
 if(ob==30){r=bauwerk(p);}else if(ob>=40)r=ding(p,ob);else r=szene(p);
 int k=int(P[27]+.5);if(k>0){gT=vec3(P[29],hoch,P[31]);vec3 q=(p-gT)/gS;float gr=length(q-vec3(0,.6,0))-1.35;if(gr*gS<r.x){vec2 t=gr>.3?vec2(gr+.25,5.):topper(q,k);t.x*=gS;r=mm(r,t);}}
 return r;}
 // Kameraneigung
vec3 drehen(vec3 p){p.xz=R(uYaw)*p.xz;return p;}
vec2 map(vec3 p){return szeneX(drehen(p));}
vec3 nrm(vec3 p){vec2 k=vec2(1,-1);float e=.0012;return normalize(k.xyy*map(p+k.xyy*e).x+k.yyx*map(p+k.yyx*e).x+k.yxy*map(p+k.yxy*e).x+k.xxx*map(p+k.xxx*e).x);}
const vec3 L=vec3(-.50,.70,.51);
float ao(vec3 p,vec3 n){float a=0.,s=1.;for(int i=1;i<=5;i++){float h=.04+.055*float(i*i)*.45;a+=max(0.,h-min(map(p+n*h).x,uBoden<.5?1e3:max(p.y+n.y*h,0.)))*s;s*=.68;}return clamp(1.-1.15*a,0.,1.);}
float schatten(vec3 p){float r=1.,t=.04;for(int i=0;i<44;i++){float d=map(p+L*t).x;r=min(r,11.*d/t);t+=clamp(d,.02,.20);if(r<.01||t>5.)break;}return clamp(r,0.,1.);}
vec3 himmel(vec3 d){vec3 c=mix(vec3(.62,.60,.45),vec3(.50,.78,.96),smoothstep(-.3,.6,d.y));c+=vec3(2.6,2.4,2.)*smoothstep(.95,.985,dot(d,normalize(vec3(-.45,.62,.64))));return c;}
vec3 licht(vec3 al,vec3 n,float a,float sh,float w){al=pow(al,vec3(1.6));float df=clamp((dot(n,L)+w)/(1.+w),0.,1.);return al*(vec3(1.85,1.66,1.38)*df*mix(sh,1.,.10)+vec3(.46,.60,.74)*(.55+.45*n.y)*a+vec3(.34,.38,.20)*clamp(.35-n.y*.6,0.,1.)*a);}
vec3 farbe(int m,vec3 q,inout vec3 n,vec3 nl,vec3 rf,float a,float sh,float fr){
 vec3 c;float g=fbm(q*6.);
 if(m==99){float k=noise(q*26.);n=normalize(n+.10*(vec3(noise(q*14.),noise(q*14.+5.),noise(q*14.+9.))-.5));c=licht(vec3(.955,.975,1.),n,mix(a,1.,.25),sh,.30)*vec3(.93,.98,1.08)+vec3(.9,.95,1.)*step(.90,k)*.10*sh;}
 else if(m>=90&&m<=95){int k=m-90;vec3 h=k==0?vec3(1.,.13,.10):k==1?vec3(1.,.72,.12):k==2?vec3(.15,.85,.30):k==3?vec3(.20,.50,1.):k==4?vec3(1.,.35,.75):vec3(1.,.78,.20);c=h*(k==5?1.6:1.5)+.25+himmel(rf)*.2;}
 else if(m==97){float w=atan(q.x,q.z);float k=fract(w*.955+q.y*2.2);vec3 h=k<.25?vec3(.95,.20,.52):k<.5?vec3(1.,.80,.22):k<.75?vec3(.12,.70,.72):vec3(.98,.96,.93);c=licht(h,n,mix(a,1.,.3),mix(sh,1.,.3),.4)+himmel(rf)*(.06+.25*fr);}
 else if(m==98){vec2 u=(abs(nl.x)>abs(nl.z)?q.zy:q.xy)*5.;vec2 z=fract(u)-.5;c=licht(mix(vec3(1.,.80,.25),vec3(.10,.10,.34),smoothstep(-.01,.01,stern2(z,.24))),n,mix(a,1.,.2),mix(sh,1.,.2),.3)+himmel(rf)*(.04+.25*fr);}
 else if(m==96){float k=step(.5,fract((q.y*1.0+q.x*.9*sign(q.x)+q.z*.3)*5.5));c=licht(mix(vec3(.98),vec3(.88,.07,.09),k),n,mix(a,1.,.3),mix(sh,1.,.3),.4)+himmel(rf)*(.05+.25*fr);}
 else if(m==1&&uObj>=29.5){int wm=int(P[26]+.5);float u=abs(nl.x)>abs(nl.z)?q.z:q.x;if(P[8]>.5)u=atan(q.x,q.z)*P[0];float t=1.;
  if(wm==0)t=.96+.06*g;else if(wm==1)t=.80+.22*smoothstep(0.,.10,fract(q.y*9.));else if(wm==2){float ze=floor(q.y*7.);t=.80+.20*smoothstep(0.,.07,fract(u*3.6+.5*ze))*smoothstep(0.,.10,fract(q.y*7.))-.14*hash(vec3(floor(u*3.6+.5*ze),ze,2.));}
  else if(wm==3){float f=fract(u*9.);t=.62+.42*sqrt(max(0.,1.-pow(2.*f-1.,2.)))-.12*smoothstep(.05,.0,abs(fract(q.y*2.3+floor(u*9.)*.37)-.5));}
  else if(wm==4){float ze=floor(q.y*8.);vec2 f=vec2(fract(u*5.+.5*mod(ze,2.))-.5,fract(q.y*8.));t=.74+.28*smoothstep(.62,.30,length(vec2(f.x,(1.-f.y)*.55)));}
  else if(wm==5)t=.86+.14*step(.5,fract(.5*(floor(u*4.)+floor(q.y*4.))));
  else if(wm==6)t=.93+.10*g-.22*smoothstep(.06,.0,abs(fbm(q*2.6)-.47));
  else if(wm==7)t=.84+.16*smoothstep(.42,.5,fract(u*2.6))*smoothstep(1.,.92,fract(u*2.6));
  c=licht(vec3(.97)*t,n,a,sh,.1)*vec3(.985,1.,1.02);if(P[26]==6.)c+=himmel(rf)*(.03+.2*fr);}
 else if(m>=40&&m<=49){vec3 h=m==40?vec3(.88,.13,.11):m==41?vec3(1.,.74,.12):m==42?vec3(.14,.48,.90):m==43?vec3(.28,.66,.24):m==44?vec3(1.,.42,.62):m==45?vec3(.97,.96,.93):m==46?vec3(.09,.09,.12):m==47?vec3(1.,.50,.10):m==48?vec3(.14,.72,.70):vec3(.55,.30,.85);if(m==42&&uObj==55.)h=vec3(.1,.35,.5);c=licht(h,n,mix(a,1.,.25),mix(sh,1.,.25),.35)+himmel(rf)*(.04+.28*fr);}
 else if(m==50){vec2 u=vec2(atan(q.x,q.z)*1.9,q.y*7.);vec2 z=vec2(fract(u.x+.5*mod(floor(u.y),2.))-.5,fract(u.y)-.5);c=licht(mix(vec3(.16,.34,.14),vec3(.42,.62,.22),smoothstep(.48,.36,max(abs(z.x)*1.0,abs(z.y)))),n,a,sh,.25)+himmel(rf)*(.05+.2*fr);}
 else if(m==51){float x=q.x-.0;float b=smoothstep(.02,.03,abs(fract(x*2.6+.18)-.5)-.33);c=licht(mix(uC1,vec3(.98),b*step(abs(x),.42)),n,mix(a,1.,.3),mix(sh,1.,.3),.35)+himmel(rf)*(.06+.3*fr);}
 else if(m==52){float y=q.y-.6+.42*q.x*q.x;c=licht(mix(vec3(.90,.94,.97),vec3(.24,.48,.74),smoothstep(-.10,.02,y)),n,mix(a,1.,.3),mix(sh,1.,.3),.3)+himmel(rf)*(.08+.35*fr);}
 else if(m==53){float y=q.y-.52;float ri=.85+.15*smoothstep(.2,.4,abs(fract(q.z*9.)-.5));c=licht(mix(vec3(.88,.92,.96)*ri,vec3(.16,.34,.62),smoothstep(-.16,-.08,y)),n,mix(a,1.,.3),mix(sh,1.,.3),.3)+himmel(rf)*(.08+.35*fr);}
 else if(m==54){c=licht(vec3(.30,.38,.46),n,mix(a,1.,.4),mix(sh,1.,.3),.3)+himmel(rf)*(.08+.3*fr);}
 else if(m==55){c=licht(vec3(.96,.88,.70)*(.88+.14*noise(q*5.))*(.9+.1*smoothstep(.0,.08,fract(q.y*4.))),n,mix(a,1.,.3),mix(sh,1.,.3),.4);}
 else if(m==56){float w=atan(q.x,q.z)*8./6.2832;float k=mod(floor(w+8.),4.);vec3 h=k<.5?vec3(.92,.20,.18):k<1.5?vec3(1.,.80,.18):k<2.5?vec3(.16,.62,.88):vec3(1.,.46,.66);h*=.86+.16*smoothstep(.0,.12,.5-abs(fract(w)-.5));if(abs(q.y-1.55)<.10)h=vec3(.98,.96,.92);c=licht(h,n,mix(a,1.,.3),mix(sh,1.,.3),.35)+himmel(rf)*(.04+.2*fr);}
 else if(m==57){vec2 u=q.xy*6.;vec2 z=fract(u+vec2(.5*mod(floor(u.y),2.),0.))-.5;float k=smoothstep(.10,.13,length(z*vec2(1.5,1.)));c=licht(mix(vec3(.08,.05,.05),vec3(.96,.20,.24),k),n,mix(a,1.,.4),mix(sh,1.,.3),.4)+himmel(rf)*.06;}
 else if(m==58){c=licht(vec3(.30,.78,.52),n,mix(a,1.,.5),mix(sh,1.,.4),.5)+himmel(rf)*(.22+.5*fr);}
 else if(m==59){c=licht(mix(vec3(.80,.62,.36),vec3(.98,.85,.60),noise(q*40.)*.6+g*.7),n,a,sh,.2);}
 else if(m==60){float k=noise(q*34.);c=licht(mix(vec3(.95,.42,.20),vec3(1.,.78,.50),smoothstep(.55,.75,k)),n,a,sh,.35);}
 else if(m==61){int k=(q.x>0.?1:0)+(q.y>.8?2:0);c=licht(k==0?vec3(1.,.78,.15):k==1?vec3(.16,.55,.92):k==2?vec3(.92,.20,.20):vec3(.30,.72,.30),n,1.,1.,.5);}
 else if(m==62){vec3 re=.5+.5*cos(6.2832*(fr*1.6+vec3(0.,.33,.67)));c=re*(.35+1.2*fr)+himmel(rf)*(.35+fr);}
 else if(m==25||m==33){c=licht(m==33?vec3(.90,.12,.16):uC3,n,mix(a,1.,.3),mix(sh,1.,.3),.35)+himmel(rf)*(.05+.25*fr);}
 else if(m==26){vec3 z=(q-gT)/gS;float w=atan(z.x,z.z)*1.27;vec2 f=fract(vec2(w+z.y*3.,w-z.y*3.)*1.6)-.5;c=licht(mix(vec3(.62,.36,.08),vec3(1.,.76,.20),smoothstep(.48,.30,max(abs(f.x),abs(f.y)))),n,a,sh,.25);}
 else if(m==27){vec3 rr=refract(-vec3(0,sin(NK),cos(NK)),n,.7);c=mix(uC3*1.2,vec3(1.),.35)*(.35+.6*pow(.5+.5*sin(dot(rr,vec3(9.,13.,7.))),2.))+himmel(rf)*(.30+.7*fr);}
 else if(m>=28&&m<=30){c=licht(m==28?vec3(.25,.55,.95):m==29?vec3(1.,.80,.20):vec3(.95,.25,.35),n,mix(a,1.,.4),mix(sh,1.,.3),.4)+himmel(rf)*.05;}
 else if(m==31){vec3 z=normalize((q-gT)/gS-vec3(0,.52,0));float k=min(min(abs(z.x),abs(z.y)),abs(length(z.xz-vec2(.9,.3))-.75));c=licht(mix(vec3(.10),uC3,smoothstep(.03,.05,k)),n,a,sh,.25)+himmel(rf)*.05;}
 else if(m==32){c=licht(vec3(.55,.30,.18),n,a,sh,.35)+himmel(rf)*.06;}
 else if(m==1){float ri=uObj==3.||uObj==2.?smoothstep(.0,.10,fract(q.y*9.))*.22+.80:1.-.05*g;c=licht(uC2*ri*(.94+.12*g),n,a,sh,.1);}
 else if(m==2&&uObj>=29.5&&P[32]>.5){vec2 tz=q.xz;if(length(tz)>P[0]*1.02&&P[18]>.5){float hi=q.z<0.?1.:0.;tz=vec2(abs(q.x)-(P[0]+P[19]*.35)*mix(1.,.72,hi),q.z-mix(P[1]*.72,-P[1]*.85,hi));}float w=atan(tz.x,tz.y);int rm=int(P[32]+.5);float t=1.;vec3 h=uC1;if(rm==1){h=mix(uC1,vec3(.97,.94,.88),step(.5,fract(w*8./6.2832)));}else if(rm==2){float ze=floor(q.y*9.);vec2 f=vec2(fract(w*16./6.2832*1.5+.5*mod(ze,2.))-.5,fract(q.y*9.));t=.62+.45*smoothstep(.70,.25,length(vec2(f.x,(1.-f.y)*.6)));}else if(rm==3){t=.80+.25*pow(.5+.5*cos((abs(nl.x)>abs(nl.z)?q.z:q.x)*30.),.6);}c=licht(h*t*(.92+.12*g),n,a,sh,.12)+himmel(rf)*(rm==3?.12:.05);}
 else if(m==2){float u=abs(nl.x)>abs(nl.z)?q.z:q.x;float re=q.y*8.5;float zi=floor(re);float k=fract(u*6.+.5*mod(zi,2.));float f=fract(re);float s=smoothstep(.0,.28,f)*(1.-.35*pow(abs(k-.5)*2.,5.));c=licht(uC1*(.62+.45*s)*(.86+.28*hash(vec3(floor(u*6.+.5*mod(zi,2.)),zi,1.))),n,a,sh,.1)+himmel(rf)*.05*s;}
 else if(m==3){float u=abs(nl.y)>.7?q.x:q.y;float b=floor(u*8.);float ma=fbm(vec3(q.x*3.,q.y*3.,q.z*3.)*vec3(1.,5.,1.)+b*7.);vec3 h=mix(vec3(.50,.32,.19),vec3(.78,.56,.35),ma+.25*hash(vec3(b,2.,3.)));h*=.62+.38*smoothstep(.0,.10,fract(u*8.));if(uObj==10.)h=vec3(.30,.18,.10);c=licht(h,n,a,sh,.1);}
 else if(m==4){c=mix(vec3(.10,.30,.40),vec3(.55,.85,.95),.35+.4*smoothstep(-.2,.3,fract(q.y*1.7+q.x*.8)-.4))*(.6+.4*a)+himmel(rf)*(.22+.5*fr);}
 else if(m==5){c=licht(vec3(.97,.95,.90),n,a,sh,.15);}
 else if(m==6){float f=noise(vec3(q.x*34.,q.y*7.,q.z*34.));float la=smoothstep(.0,.25,fract(q.y*5.+.25*noise(q*7.)));c=licht(mix(mix(vec3(.62,.42,.18),vec3(.96,.78,.42),f),uC1,uObj>=29.5?.42*step(.5,fract(q.y*2.5+.1))+.08:0.)*(.58+.46*la),n,a,sh,.2);}
 else if(m==7){float s=step(.5,fract(q.x*(uObj==12.?3.4:5.)));if(uObj==12.&&q.y>.9)s=step(.5,fract(atan(q.x-.08,q.z)*8./6.2832));c=licht(mix(vec3(.97,.94,.88),uC1,s)*(.96+.08*g),n,a,sh,.2);}
 else if(m==23){float s=smoothstep(.46,.5,fract(q.z*3.+.25))*smoothstep(1.,.96,fract(q.z*3.+.25));if(abs(nl.z)>.7)s=0.;c=licht(mix(uC1,vec3(.98,.93,.82),s)*(.90+.18*g),n,a,mix(sh,1.,.1),.3);}
 else if(m==8){vec3 au=vec3(1.,.66,.20);float h=dot(himmel(rf),vec3(.33));c=au*(.24+.50*h*h)*(.45+.55*a)*mix(.6,1.,sh)+au*au*.22*a;if(uObj>=40.)c=licht(vec3(1.,.70,.13),n,mix(a,1.,.4),mix(sh,1.,.4),.45)+au*h*h*.45+vec3(1.,.9,.6)*fr*.35;}
 else if(m==9){float f=noise(q*38.);vec3 h=mix(vec3(.16,.42,.13),vec3(.46,.74,.24),f*.6+.4*g*1.6);if(uObj==6.){h=mix(vec3(.13,.42,.14),vec3(.50,.76,.24),clamp(.25+.6*noise(q*9.)+(q.y-1.5)*.5,0.,1.));n=n.y<0.?-n:n;}c=licht(h,n,a,mix(sh,1.,uObj==6.?.22:0.),.35)+vec3(.35,.5,.05)*.12*sh;}
 else if(m==10){c=licht(mix(vec3(.42,.28,.17),vec3(.72,.55,.36),.5+.5*sin(q.y*26.*1.)+.3*(g-.5)),n,a,sh,.15);}
 else if(m==11){float w=atan(q.x,q.z);float f=uObj==7.?smoothstep(.0,.05,fract(w*7./PI*2.))*smoothstep(.0,.06,fract(q.y*7.)):smoothstep(.0,.05,fract(q.x*4.+.5*floor(q.y*8.)))*smoothstep(.0,.1,fract(q.y*8.));c=licht(vec3(.90,.84,.73)*(.80+.22*f)*(.85+.30*g),n,a,sh,.15);}
 else if(m==12){float k=noise(vec3(q.xz*9.,uT*.6))+.5*noise(vec3(q.xz*19.,uT));n=normalize(n+vec3(k-.75,0,noise(vec3(q.zx*9.,2.+uT*.6))-.5)*.35);c=licht(vec3(.13,.70,.74),n,mix(a,1.,.4),mix(sh,1.,.3),.3)+himmel(reflect(-vec3(0,sin(NK),cos(NK)),n))*.22+vec3(.6,.9,.9)*smoothstep(.95,1.15,k)*.35;}
 else if(m==13){vec3 z=uObj==7.?q-vec3(0,.62,-.16):uObj==5.?q-vec3(0,1.30,.56):uObj==16.&&length(q-vec3(0,1.72,.40))<.4?q-vec3(0,1.72,.4):q-gT;if(P[27]>27.5)z.y+=.0;float w=atan(z.x,z.y),l=length(z.xy)/(uObj==7.?1.32:uObj==5.?.5:gS*.9);vec3 h=mix(vec3(.93,.42,.56),vec3(1.,.80,.78),.5+.5*cos(w*14.));h=mix(h,vec3(1.,.93,.84),smoothstep(.55,1.,l)*.75);h=mix(h,h*vec3(.86,.70,.74),.45*smoothstep(.5,1.,sin(l*42.)*.5+.5));if(uObj>=40.)h=mix(h,vec3(1.,.45,.60),.35);c=licht(h,n,a,sh,.35)+himmel(rf)*(.08+.4*fr)+vec3(.10,.02,.12)*fr*3.;}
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
 float t=3.;vec2 m=vec2(0);bool hit=false;for(int i=0;i<150;i++){m=map(ro+rd*t);if(m.x<.0012){hit=true;break;}t+=m.x*.85;if(t>16.)break;}
 float tb=uBoden<.5?1e3:ro.y/-rd.y;
 if(hit&&t<tb+.001){vec3 p=ro+rd*t,n=nrm(p),q=drehen(p),nl=drehen(n);if(uMaske>.5){int w=int(m.y+.5);bool j=w==1||w==23||(w==3&&(uObj==2.||uObj==14.||uObj==15.||uObj==18.))||(w==7&&uObj==13.);return vec4(vec3(1.),j?1.:0.);}vec3 rf=reflect(rd,n);float fr=pow(1.-max(0.,dot(n,-rd)),4.);return vec4(ton(farbe(int(m.y+.5),q,n,nl,rf,ao(p,n),schatten(p+n*.006),fr)),m.y==62.?clamp(.12+fr*1.6+dot(himmel(rf),vec3(.12))*step(1.2,himmel(rf).x),0.,1.):m.y==58.?.86:1.);}
 if(uMaske>.5||uBoden<.5)return vec4(0);vec3 p=ro+rd*tb;float s=schatten(p+vec3(0,.004,0)),a=ao(p,vec3(0,1,0));float k=1.-(1.-.42*(1.-s)*smoothstep(4.2,.6,length(p.xz)-1.))*(1.-.45*(1.-a));vec2 ra=min(f,uRes-f);k*=smoothstep(0.,.10*uRes.x,ra.x)*smoothstep(0.,.05*uRes.y,ra.y);return vec4(.07,.09,.05,k);
}
void main(){vec4 s=vec4(0);for(int i=0;i<4;i++){vec4 c=strahl(gl_FragCoord.xy+vec2((i&1)==0?-.25:.25,i<2?-.25:.25));s+=vec4(c.rgb*c.a,c.a);}s*=.25;o=vec4(s.a>0.?s.rgb/s.a:vec3(0),s.a);}
