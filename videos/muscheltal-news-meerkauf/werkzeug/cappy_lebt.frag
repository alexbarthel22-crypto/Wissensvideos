#version 300 es
precision highp float;
uniform vec2 uRes; uniform float uMund, uLid, uBrille, uKopf; uniform float uAcc,uSitz,uRaum; uniform vec4 uBein,uHub; uniform vec4 uExt; /* uExt: Nicken, Ohr links, Ohr rechts, Mandarine */ uniform vec4 uCam; // uCam: yaw, zielY, zielX, breite
out vec4 o;
#define PI 3.14159265
mat2 R(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}
float smin(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
float smax(float a,float b,float k){return -smin(-a,-b,k);}
float ell(vec3 p,vec3 r){float k0=length(p/r),k1=length(p/(r*r));return k0*(k0-1.)/k1;}
float cap(vec3 p,vec3 a,vec3 b,float r1,float r2){vec3 pa=p-a,ba=b-a;float h=clamp(dot(pa,ba)/dot(ba,ba),0.,1.);return length(pa-ba*h)-mix(r1,r2,h);}
float box(vec3 p,vec3 b,float r){vec3 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.)-r;}
const vec3 HP=vec3(0.,1.93,.78);
vec3 bodyP(vec3 p){p.xz=R(uCam.x)*p.xz;return p;}
vec3 headP(vec3 b){vec3 h=b-HP;h.xz=R(-uCam.x*.72)*h.xz;h.xy=R(.07+uKopf)*h.xy;h.yz=R(.13+uExt.x)*h.yz;return h;}
vec3 beinP(vec3 b){if(b.y>1.)return b;bool vo=b.z>-.15;float r=b.x>0.?1.:0.;float w=vo?mix(uBein.y,uBein.x,r):mix(uBein.w,uBein.z,r),l=vo?mix(uHub.y,uHub.x,r):mix(uHub.w,uHub.z,r);float g=1.-smoothstep(.45,1.0,b.y);b.z-=w*g;b.y-=l*g;return b;}
float hash(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float noise(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);
 return mix(mix(mix(hash(i),hash(i+vec3(1,0,0)),f.x),mix(hash(i+vec3(0,1,0)),hash(i+vec3(1,1,0)),f.x),f.y),mix(mix(hash(i+vec3(0,0,1)),hash(i+vec3(1,0,1)),f.x),mix(hash(i+vec3(0,1,1)),hash(i+vec3(1,1,1)),f.x),f.y),f.z);}
float mundY(float x){return -.275+1.25*x*x;}
float mundLoch(vec3 h){vec3 q=vec3(h.x,h.y-mundY(h.x)+.075*uMund,h.z-.84);return ell(q,vec3((.185+.01*uMund),.021+.10*uMund,.20));}
// Kopf-Haut
float kopf(vec3 h){
 vec3 a=vec3(abs(h.x),h.yz);
 float d=ell(h-vec3(0,.05,-.02),vec3(.50,.46,.52));
 d=smin(d,ell(a-vec3(.27,-.14,.14),vec3(.29,.29,.34)),.22);
 d=smin(d,box(h-vec3(0,-.085,.47),vec3(.315,.265,.42),.20),.24);
 d=smin(d,ell(a-vec3(.15,-.17,.74),vec3(.19,.17,.19)),.12);
 d=smin(d,ell(h-vec3(0,-.33-.10*uMund,.52),vec3(.23,.13,.29)),.12);
 d=smax(d,-(length(a-vec3(.335,.21,.405))-.10),.05);
 return d;
}
float ohr(vec3 h){float zu=h.x>0.?uExt.y:uExt.z;vec3 a=vec3(abs(h.x),h.yz)-vec3(.355,.42,-.22);a/=.68;a.xy=R(.45)*a.xy;a.yz=R(zu)*a.yz;a.xy=R(zu*.7)*a.xy;a.xz=R(-.35)*a.xz;
 float d=ell(a,vec3(.125,.15,.06));return .68*smax(d,-ell(a-vec3(0,.015,.06),vec3(.08,.10,.05)),.03);}
float rumpf(vec3 b){
 if(uSitz>.5){float d=ell(b-vec3(0,.78,.02),vec3(.80,.86,.70));d=smin(d,ell(b-vec3(0,1.02,.42),vec3(.60,.64,.52)),.3);return smin(d,cap(b,vec3(0,1.25,.42),vec3(0,1.75,.68),.50,.42),.3);}
 vec3 a=vec3(abs(b.x),b.yz);
 float d=ell(b-vec3(0,1.0,-.30),vec3(.74,.68,1.0));
 d=smin(d,ell(b-vec3(0,1.04,-.86),vec3(.74,.74,.66)),.3);
 d=smin(d,ell(b-vec3(0,1.02,.42),vec3(.60,.64,.52)),.3);
 d=smin(d,cap(b,vec3(0,1.25,.42),vec3(0,1.75,.68),.50,.42),.3);
 return d;
}
float beine(vec3 b){
 if(uSitz>.5){vec3 a=vec3(abs(b.x),b.yz);float d=cap(a,vec3(.56,1.12,.38),vec3(.66,.86,.92),.23,.165);return smin(d,cap(a,vec3(.66,.86,.92),vec3(.50,.83,1.26),.165,.125),.12);}
 b=beinP(b);vec3 a=vec3(abs(b.x),b.yz);
 float d=cap(a,vec3(.35,.80,.50),vec3(.36,.20,.56),.235,.165);
 d=smin(d,ell(a-vec3(.50,.62,-.85),vec3(.30,.42,.42)),.2);
 d=smin(d,cap(a,vec3(.50,.45,-.92),vec3(.50,.18,-.86),.21,.16),.15);
 return d;
}
float pfoten(vec3 b){
 if(uSitz<.5)b=beinP(b);
 vec3 a=vec3(abs(b.x),b.yz);float d=1e3;
 if(uSitz>.5){for(int i=0;i<3;i++){float k=float(i)-1.;d=smin(d,cap(a,vec3(.49+k*.055,.81,1.27),vec3(.465+k*.085,.765,1.43-abs(k)*.03),.078,.058),.035);}return d;}
 for(int i=0;i<3;i++){float k=float(i)-1.;
  d=smin(d,cap(a,vec3(.37+k*.05,.10,.60),vec3(.37+k*.098,.062,.79-abs(k)*.035),.075,.058),.035);
  d=smin(d,cap(a,vec3(.51+k*.05,.10,-.80),vec3(.51+k*.10,.062,-.58-abs(k)*.035),.075,.058),.035);}
 return d;
}
float fell(vec3 b,vec3 h){
 float d=smin(rumpf(b),beine(b),.16);
 float k=kopf(h);
 d=smin(d,k,.14);
 d=smin(d,pfoten(b),.06);
 d=smin(d,ohr(h),.05);
 return smax(d,-mundLoch(h),.02);
}
float kettK(vec3 b){return uSitz>.5?rumpf(b):smin(rumpf(b),beine(b),.16);}
float kettePl(vec3 b){vec3 n=normalize(vec3(0,.80,.60));return dot(b-vec3(0,uSitz>.5?1.43:1.17,.62),n);}
// 1 Fell 2 Auge 3 Nase 4 Gold 5 Muschel 6 Perle 7 Glas 8 Rahmen 9 Zahn 10 Zunge 11 Lid
vec2 mm(vec2 a,vec2 b){return a.x<b.x?a:b;}
vec3 brP(vec3 h){ if(uBrille<.5){vec3 q=h-vec3(0,.50,.21);q.yz=R(-.55)*q.yz;return q/.98;} vec3 q=h-vec3(0,.25,.60);q.yz=R(.04)*q.yz;return q/1.12;}
vec2 brille(vec3 h){
 vec3 q=brP(h);vec3 a=vec3(abs(q.x),q.yz);
 a.z+=a.x*a.x*.55;
 vec3 l=a-vec3(.205,0,0);
 float ov=length(vec2(max(abs(l.x)-.055,0.),max(abs(l.y+.01)-.03,0.)))-.105-.02*l.y;
 float glas=max(ov+.008,abs(l.z)-.012);
 float rah=length(vec2(max(ov,-ov-.002),max(abs(l.z)-.012,0.)))-.017;
 float st=cap(a,vec3(0,.052,.0),vec3(.10,.05,.0),.015,.015);
 st=min(st,cap(a,vec3(.355,.06,.0),vec3(.43,.05,-.42),.017,.014));
 return mm(vec2(glas,7.),vec2(min(rah,st),8.));
}
float muschelD(vec3 m){float aw=atan(m.x,m.y+.17),rl=length(vec2(m.x,m.y+.17));float rand=.335+.014*cos(aw*15.);float fl=max(rl-rand,abs(aw)-1.08);
 float dick=.075*sqrt(max(0.,1.-pow(rl/.36,2.)*.8))+.013*cos(aw*15.)*smoothstep(.05,.25,rl);return length(max(vec2(fl,abs(m.z)-dick),0.))+min(max(fl,abs(m.z)-dick),0.)-.015;}
vec3 ohrP(vec3 h){vec3 a=vec3(abs(h.x),h.yz)-vec3(.60,.05,-.02);a.xz=R(-.38)*a.xz;return a;} // x nach aussen
vec3 muP(vec3 h){vec3 a=ohrP(h);return vec3(-a.z,a.y+.02,a.x-.085)/1.0;}
vec3 huP(vec3 h){vec3 q=h-vec3(-.01,.365,-.12);q.xy=R(-.15)*q.xy;q.yz=R(.16)*q.yz;return q;}
// Muschelkette: liegt auf dem Fell, Faecher zeigen nach unten, vorne die groesste
const float KN=17.;
vec4 kettM(vec3 b,float ko){float w=atan(b.x,b.z-.45),sl=6.2831853/KN,ix=floor(w/sl+.5),rad=max(.35,length(b.xz-vec2(0,.45)));float s=(w-ix*sl)*rad;float gr=mix(.36,.30,smoothstep(1.,6.,abs(ix)));
 return vec4(s/gr,-(kettePl(b)/gr)-.17+.05,(ko-.115)/gr,ix);}
vec3 kettG(vec3 b,float ko){float w=atan(b.x,b.z-.45),rad=length(b.xz-vec2(0,.45));return vec3(w*rad,-(kettePl(b))-.17*.80+.02,ko-.185)/.80;}
vec2 muschelkette(vec3 b,float ko){
 vec4 m=kettM(b,ko);float gr=mix(.36,.30,smoothstep(1.,6.,abs(m.w)));vec2 r=vec2(1e3,18.);
 if(abs(m.w)>.5)r.x=muschelD(m.xyz)*gr*.55;
 float w=atan(b.x,b.z-.45);if(abs(w)<.75)r.x=min(r.x,muschelD(kettG(b,ko))*.80*.5);
 float sl=6.2831853/KN,rad=max(.35,length(b.xz-vec2(0,.45))),p=(fract(w/sl)-.5)*sl*rad;
 float pe=length(vec3(p*1.25,kettePl(b)-.012,ko-.118))-.038;r=mm(r,vec2(pe*.8,6.));
 float fa=length(vec2(kettePl(b)-.012,ko-.105))-.011;r=mm(r,vec2(fa*.8,19.));
 return r;}
vec3 huMuP(vec3 h){vec3 m=huP(h)-vec3(.245,.215,.485);m.xz=R(.46)*m.xz;m.yz=R(-.50)*m.yz;m.xy=R(.25)*m.xy;return m/.50;}
vec3 mandP(vec3 h){vec3 q=h-vec3(.01,.655,.20);q.xy=R(-.10)*q.xy;return q;}
vec2 zubehoer(vec3 b,vec3 h){
 vec2 r=vec2(1e3,0.);
 if(uExt.w>.5){vec3 q=mandP(h);float w=atan(q.x,q.z);float m=ell(q,vec3(.205,.168,.205))+.006*cos(w*10.)*smoothstep(.0,.16,abs(q.y));m+=.022*exp(-dot(q.xz,q.xz)*220.)*step(0.,q.y);r=mm(r,vec2(m*.85,30.));
  r=mm(r,vec2(cap(q,vec3(0,.15,0),vec3(.012,.20,.0),.016,.013),31.));vec3 l=q-vec3(.105,.205,.02);l.xy=R(-.35)*l.xy;l.y+=1.6*l.x*l.x;r=mm(r,vec2(ell(l,vec3(.105,.012,.050))*.7,32.));}
 if(uAcc>5.5){vec2 k=muschelkette(b,kettK(b));if(b.y<2.1)r=mm(r,k);} else if((uAcc>.5&&uAcc<1.5)||uAcc>4.5){
  vec3 a=ohrP(h);
  float ku=length(max(vec2(length(a.yz)-.150,abs(a.x+.01)-.035),0.))-.045;r=mm(r,vec2(ku,8.));
  r=mm(r,vec2(muschelD(muP(h))*.6,5.)); r=mm(r,vec2(length(muP(h)-vec3(0,-.145,.075))-.05,6.));
  vec2 q=h.xy-vec2(0,.03);float bo=length(max(vec2(abs(length(q*vec2(1.,.97))-.632)-.012,abs(h.z+.05)-.042),0.))-.022;bo=max(bo,-(h.y-.12));r=mm(r,vec2(bo*.8,12.));
  if(uAcc<1.5){float mi=min(cap(h,vec3(-.60,-.08,.12),vec3(-.52,-.36,.52),.013,.013),cap(h,vec3(-.52,-.36,.52),vec3(-.37,-.40,.80),.013,.013));
  r=mm(r,vec2(mi,8.)); r=mm(r,vec2(ell(h-vec3(-.345,-.40,.83),vec3(.055,.048,.055)),15.));}
  if(uAcc>4.5){vec2 k=muschelkette(b,kettK(b));if(b.y<2.1)r=mm(r,k);}
 } else if(uAcc>1.5&&uAcc<2.5){
  vec3 q=huP(h);float e=ell(q,vec3(.57,.47,.59));float hu=max(max(e,-(e+.075)),-q.y);
  r=mm(r,vec2(hu*.9,q.y<.012?14.:13.)); vec3 hm=huMuP(h);r=mm(r,vec2(muschelD(hm)*.30,5.));r=mm(r,vec2((length(hm-vec3(0,-.145,.085))-.062)*.5,6.));
  r=mm(r,vec2(cap(q,vec3(0,.46,0),vec3(.05,.57,.0),.022,.016),16.)); r=mm(r,vec2(cap(q,vec3(.05,.57,0),vec3(.13,.585,.03),.016,.012),16.));
 } else if(uAcc>3.5){
  r=muschelkette(b,kettK(b));r.x=b.y>2.1?1e3:r.x;
 } else if(uAcc>2.5){
  vec3 q=h-vec3(.02,.60,-.05);q.xy=R(.10)*q.xy;q.xz=R(-.25)*q.xz; float sc=max(length(q.xy-vec2(0,.24))-.30,q.y-.24);float d=length(max(vec2(sc,abs(q.z)-.055),0.))+min(max(sc,abs(q.z)-.055),0.)-.012;r=vec2(d,17.);
 }
 return r;}
vec2 extra(vec3 b,vec3 h,float f){
 vec3 a=vec3(abs(h.x),h.yz);
 vec2 r=vec2(length(a-vec3(.315,.205,.385))-.118,2.);
 // Lider
 vec3 e=a-vec3(.315,.205,.385);float ld=length(e)-.130;
 vec3 ln=normalize(vec3(uSitz>.5?.16:-.22,-1.,.40-uLid*1.5));
 float lid=max(ld,dot(e,ln)+(uSitz>.5?.096:.076)-uLid*(uSitz>.5?.230:.21));
 r=mm(r,vec2(lid,11.));
 // Nase
 float n=ell(h-vec3(0,.055,.865),vec3(.185,.088,.075));
 n=smin(n,cap(h,vec3(0,.0,.905),vec3(0,-.21,.925),.016,.007),.05);
 vec3 nl=a-vec3(.095,.055,.925);nl.xy=R(.55)*nl.xy;
 n=smax(n,-ell(nl,vec3(.044,.019,.05)),.02);
 r=mm(r,vec2(n,3.));
 // Zaehne, Zunge
 float z=box(a-vec3(.053,-.300-.012*uMund,.845+.055*(1.-smoothstep(0.,.5,uMund))),vec3(.048,.062,.022),.018);
 r=mm(r,vec2(z,9.));
 float zu=ell(h-vec3(0,-.352-.095*uMund,.66),vec3(.105,.045,.17));
 // Zunge bewusst weggelassen (ragte ueber die Lippe)
 r=mm(r,zubehoer(b,h));
 if(uAcc<.5){
 // Kette
 float koerper=smin(rumpf(b),beine(b),.16);
 float pl=kettePl(b);float w=atan(b.x,b.z-.45);
 float g=cos(w*46.);
 float ke=length(vec2(koerper-.062,pl))-(.040+.011*g);
 if(b.y<2.1) r=mm(r,vec2(ke*.75,4.));
 // Muschel-Anhaenger
 vec3 m=b-vec3(0,.70,1.035);m.yz=R(-.10)*m.yz;
 float aw=atan(m.x,m.y+.17),rl=length(vec2(m.x,m.y+.17));
 float rand=.335+.012*cos(aw*15.);
 float fl=max(rl-rand,abs(aw)-1.02);
 float dick=.050*sqrt(max(0.,1.-pow(rl/.36,2.)*.75))+.010*cos(aw*15.)*smoothstep(.05,.25,rl);
 float mu=length(max(vec2(fl,abs(m.z)-dick),0.))+min(max(fl,abs(m.z)-dick),0.)-.012;
 r=mm(r,vec2(mu*.6,5.));
 r=mm(r,vec2(length(m-vec3(0,-.135,.055))-.052,6.));
 r=mm(r,vec2(length(vec2(length(m.xy-vec2(0,.205))-.040,m.z))-.014,4.));
 // Ohrring
 vec3 oh=h-vec3(-.43,.37,-.17);r=mm(r,vec2(length(vec2(length(oh.xy)-.062,oh.z))-.015,4.));
 }
 if(uBrille<1.5){vec2 br=brille(h);br.x*=.8;r=mm(r,br);}
 return r;
}
vec3 thP(vec3 p){return (p-vec3(-.06,2.10,-.78))/3.85;}
const vec3 MA=vec3(.70,1.33,1.52),MB=vec3(1.02,1.16,1.50);
vec2 moebel(vec3 p){
 vec2 r=vec2(1e3,0.);if(uSitz<.5)return r;
 // (ohne Sessellehne)
 r=mm(r,vec2(box(p-vec3(1.,.58,1.62),vec3(3.4,.11,.66),.05),22.));
 r=mm(r,vec2(ell(p-vec3(-1.00,1.04,1.50),vec3(.25,.20,.22)),25.));r=mm(r,vec2(cap(p,vec3(-1.00,1.225,1.50),vec3(-1.05,1.295,1.52),.018,.013),16.));
 // Mikro
 vec3 ax=normalize(MB-MA);float l=dot(p-MA,ax);float rr=length(p-MA-ax*l);
 r=mm(r,vec2(cap(p,MA,MA+ax*.10,.125,.12),23.));
 r=mm(r,vec2(length(max(vec2(rr-.112,abs(l-.27)-.13),0.))+min(max(rr-.112,abs(l-.27)-.13),0.)-.015,24.));
 r=mm(r,vec2(length(vec2(rr-.128,l-.115))-.022,4.));
 float arm=min(cap(p,MA+ax*.34,vec3(1.40,1.02,1.42),.028,.028),cap(p,vec3(1.40,1.02,1.42),vec3(1.62,.70,1.35),.028,.028));
 arm=min(arm,length(p-vec3(1.40,1.02,1.42))-.05);r=mm(r,vec2(arm,8.));
 return r;}
vec2 map(vec3 p){vec3 b=bodyP(p),h=headP(b);float f=fell(b,h);vec2 r=vec2(f,1.);return mm(mm(r,extra(b,h,f)),moebel(p));}
float mapF(vec3 p){vec3 b=bodyP(p);return fell(b,headP(b));}
vec3 nrmF(vec3 p,float e){vec2 k=vec2(1,-1);return normalize(k.xyy*mapF(p+k.xyy*e)+k.yyx*mapF(p+k.yyx*e)+k.yxy*mapF(p+k.yxy*e)+k.xxx*mapF(p+k.xxx*e));}
vec3 nrm(vec3 p){vec2 k=vec2(1,-1);float e=.0015;return normalize(k.xyy*map(p+k.xyy*e).x+k.yyx*map(p+k.yyx*e).x+k.yxy*map(p+k.yxy*e).x+k.xxx*map(p+k.xxx*e).x);}
float ao(vec3 p,vec3 n){float a=0.,s=1.;for(int i=1;i<=5;i++){float h=.05*float(i)*float(i)*.45+.02;a+=(h-min(map(p+n*h).x,p.y+n.y*h))*s;s*=.72;}return clamp(1.-1.15*a,0.,1.);}
float schatten(vec3 p,vec3 l){float r=1.,t=.06;for(int i=0;i<26;i++){float d=map(p+l*t).x;r=min(r,9.*d/t);t+=clamp(d,.03,.22);if(r<.02||t>3.5)break;}return clamp(r,0.,1.);}
vec3 himmel(vec3 d){vec3 c=mix(vec3(.62,.55,.45),vec3(.55,.80,.95),smoothstep(-.3,.6,d.y));
 c+=vec3(3.2,2.9,2.4)*smoothstep(.965,.985,dot(d,normalize(vec3(-.55,.62,.62))));
 c+=vec3(1.1,1.2,1.3)*smoothstep(.93,.95,dot(d,normalize(vec3(.8,.35,.5))));return c;}
const vec3 L=vec3(-.50,.66,.56);
vec3 licht(vec3 alb,vec3 n,vec3 v,float a,float sh,float wrap){alb=pow(alb,vec3(1.55));
 float df=clamp((dot(n,L)+wrap)/(1.+wrap),0.,1.);
 vec3 c=alb*(vec3(1.62,1.45,1.22)*df*mix(sh,1.,.18)+vec3(.42,.52,.62)*(.55+.45*n.y)*a+vec3(.40,.30,.20)*clamp(-n.y*.6+.3,0.,1.)*a);
 c+=alb*vec3(.55,.62,.68)*clamp(dot(n,normalize(vec3(.85,.15,.25))),0.,1.)*a;
 if(uSitz>.5){float rk=pow(1.-max(0.,dot(n,v)),2.);c=c*.90+alb*a*(vec3(1.05,.20,.70)*clamp(dot(n,normalize(vec3(.9,.25,-.25))),0.,1.)+vec3(.08,.85,1.0)*clamp(dot(n,normalize(vec3(-.95,.15,-.30))),0.,1.));}return c;}
float fellLaenge(vec3 b,vec3 h){
 float k=smoothstep(.25,.0,kopf(h));
 float l=mix(.105,.068,k);
 l=mix(l,.018,smoothstep(.42,.72,h.z)*k);
 l*=(uSitz>.5?smoothstep(.0,.22,pfoten(b)):smoothstep(.03,.34,b.y))*.93+.07;
 l=mix(l,.02,smoothstep(.06,.0,ohr(h)));
 float au=length(vec3(abs(h.x),h.yz)-vec3(.335,.21,.405));l*=smoothstep(.09,.24,au)*.9+.1;
 return l;}
vec3 fellFarbe(vec3 b,vec3 h,vec3 n){
 float k=smoothstep(.12,.0,kopf(h));
 vec3 c=vec3(.50,.355,.245);
 c=mix(c,vec3(.66,.53,.41),smoothstep(.2,-.7,n.y)*(1.-k)*.75);
 c=mix(c,vec3(.42,.285,.19),smoothstep(1.35,1.75,b.y)*(1.-k)*.55);
 vec3 kc=mix(vec3(.53,.375,.26),vec3(.68,.535,.41),smoothstep(.02,-.25,h.y));
 kc=mix(kc,vec3(.44,.295,.20),smoothstep(.20,.48,h.y)*.55);
 kc=mix(kc,vec3(.31,.215,.16),smoothstep(.22,.09,length((h-vec3(0,.04,.87))*vec3(.62,.95,.8))));
 c=mix(c,kc,k);
 float au=length(vec3(abs(h.x),h.yz)-vec3(.335,.21,.405));c=mix(vec3(.20,.11,.06),c,smoothstep(.115,.175,au));
 c=mix(c,vec3(.27,.155,.09),uSitz>.5?smoothstep(.16,.0,pfoten(b)):smoothstep(.26,.05,b.y));
 vec3 a=vec3(abs(h.x),h.yz)-vec3(.355,.42,-.22);c=mix(vec3(.42,.22,.15),c,smoothstep(.02,.10,length(a-vec3(0,.02,.06))));
 return c;}
vec3 raum(vec2 fc){
 vec2 uv=(fc-.5*uRes)/uRes.x*uCam.w;vec3 ziel=vec3(uCam.z,uCam.y,0.),ro=ziel+vec3(0.,.95,13.);vec3 fw=normalize(ziel-ro),rt=normalize(cross(fw,vec3(0,1,0))),up=cross(rt,fw),rd=normalize(fw*13.+rt*uv.x+up*uv.y);
 float t=(-2.6-ro.z)/rd.z;vec2 w=(ro+rd*t).xy;w=(w-vec2(uCam.z,uCam.y))*(5./uCam.w)+vec2(1.27,2.12); // Wand
 // Schuppenmuster-Schallpaneele
 vec2 g=w*vec2(1.7,2.6);vec3 c=vec3(0);float tief=0.;float bd=1e3;vec2 zl=vec2(0);
 for(int k=0;k<3;k++){float ry=floor(g.y)+float(k)-0.;float ox=mod(ry,2.)*.5;float cx=floor(g.x-ox)+.5+ox;vec2 d=vec2(g.x-cx,(g.y-ry)*.62);float r=length(d);if(r<.62&&bd>9.){bd=r;zl=vec2(cx,ry);}}
 float h1=hash(vec3(zl,1.));vec3 grund=mix(vec3(.135,.065,.21),vec3(.075,.13,.24),smoothstep(-1.,3.,w.x)+.25*(h1-.5));
 c=grund*(.62+.55*smoothstep(.62,.25,bd))*(.85+.3*h1);c*=mix(.45,1.,smoothstep(.62,.56,bd));
 // LED-Leiste oben, Lichtschein
 float ly=w.y-3.42;c+=vec3(.95,.18,.60)*exp(-abs(ly)*2.3)*.55*(.7+.3*sin(w.x*1.2))+vec3(1.,.55,.8)*smoothstep(.03,.015,abs(ly));
 c+=vec3(.05,.55,.62)*exp(-length((w-vec2(-1.2,1.3))*vec2(.8,.8))*1.1)*.75+vec3(.62,.12,.42)*exp(-length(w-vec2(3.2,1.4))*.9)*.6;
 // Regal links oben mit Melone, Kokosnuss, Perle, Pflanze
 float rg=max(abs(w.x+.62)-.86,abs(w.y-2.78)-.035);c=mix(c,c*.45,smoothstep(.22,.0,max(abs(w.x+.62)-.86,abs(w.y-2.68)-.05)));c=mix(c,vec3(.52,.33,.19),smoothstep(.01,.0,rg));
 vec2 m=(w-vec2(-.95,3.05))/vec2(.29,.235);float r2=dot(m,m);if(false){float z=sqrt(1.-r2);vec3 n=normalize(vec3(m,z));float st=smoothstep(-.1,.3,sin(asin(clamp(m.x/max(.05,sqrt(1.-m.y*m.y)),-1.,1.))*6.5+1.3*noise(vec3(m*3.,1.))));c=mix(vec3(.45,.74,.30),vec3(.09,.33,.15),st)*(.25+.95*max(0.,dot(n,normalize(vec3(-.4,.7,.6)))))+vec3(.9,.25,.6)*pow(max(0.,n.y),4.)*.25;}
 m=(w-vec2(-.33,2.93))/.12;r2=dot(m,m);if(r2<1.){vec3 n=vec3(m,sqrt(1.-r2));c=vec3(.92,.86,.90)*(.35+.8*max(0.,dot(n,normalize(vec3(-.4,.7,.6)))));}
 // Neon-Muschel und Welle rechts oben
 vec2 q=w-vec2(2.55,2.98);float aw=atan(q.x,q.y+.22),rl=length(q+vec2(0,.22));float ra=.60+.03*cos(aw*14.);float d=1e3;if(abs(aw)<1.02){d=abs(rl-ra);for(int i=-2;i<=2;i++)d=min(d,max(abs(aw-float(i)*.41)*rl,max(rl-ra,.10-rl)));}
 d=min(d,cap(vec3(q,0.),vec3(-.51,.09,0),vec3(-.08,-.20,0),0.,0.));d=min(d,cap(vec3(q,0.),vec3(.51,.09,0),vec3(.08,-.20,0),0.,0.));d=min(d,cap(vec3(q,0.),vec3(-.12,-.24,0),vec3(.12,-.24,0),0.,0.));
 c+=vec3(1.,.28,.62)*(exp(-d*9.)*.55+exp(-d*2.2)*.16)+vec3(1.,.86,.94)*smoothstep(.022,.010,d);
 // Lichterkette
 float ky=3.12-.16*sin(fract(w.x*.62+.1)*PI)+.0;float lx=floor(w.x*4.)+.5;float kx=lx/4.;float yy=3.30-.18*sin(fract(kx*.62+.1)*PI);{float fa=smoothstep(.40,.62,w.x)*smoothstep(2.0,1.8,w.x);float dd=length(w-vec2(kx,yy));c+=fa*vec3(1.,.72,.32)*(exp(-dd*13.)*.9)+fa*vec3(1.,.92,.7)*smoothstep(.035,.02,dd);}
 return c;}
vec4 render(vec2 fc){
 vec2 uv=(fc-.5*uRes)/uRes.x*uCam.w;
 vec3 ziel=vec3(uCam.z,uCam.y,0.),ro=ziel+vec3(0.,.95,13.);
 vec3 fw=normalize(ziel-ro),rt=normalize(cross(fw,vec3(0,1,0))),up=cross(rt,fw);
 vec3 rd=normalize(fw*13.+rt*uv.x+up*uv.y);
 float t=10.2;vec4 acc=vec4(0);bool hart=false;vec2 m;vec3 p;
 for(int i=0;i<170;i++){
  p=ro+rd*t;if(t>16.)break;
  vec3 b=bodyP(p),h=headP(b);float f=fell(b,h);vec2 e=mm(extra(b,h,f),moebel(p));
  if(e.x<.0012){hart=true;m=e;break;}
  float fl=(f<.16)?fellLaenge(beinP(b),h):.11;
  if(f<fl){ // in der Fellschicht
   if(f<.0015){vec3 n=nrmF(p,.004);vec3 c;float mo=mundLoch(h);
     if(mo<.006&&h.z>.4){c=mix(vec3(.17,.035,.035),vec3(.06,.01,.015),smoothstep(.86,.68,h.z));if(uMund<.06)c=vec3(.10,.045,.03);}
     else c=licht(fellFarbe(beinP(b),h,n)*.55,n,-rd,ao(p,n),schatten(p+n*.01,L),.3);
     acc+=(1.-acc.a)*vec4(c,1.);break;}
   vec3 n=nrmF(p,.012);float hh=f/fl; // 0 Haut .. 1 Spitze
   vec3 k3=smoothstep(.10,.0,kopf(h))>.5?normalize(vec3(b.x*.4,-.55,-1.)):normalize(vec3(b.x*.25,-.9,-.75));
   k3.xz=R(-uCam.x)*k3.xz;vec3 kamm=normalize(k3-n*dot(k3,n));
   vec3 wur=p-n*f-kamm*hh*hh*fl*1.15; // Haarwurzel
   vec3 bi=cross(n,kamm);
   float cl=noise(wur*13.);
   wur+=bi*(cl-.5)*.05*hh;
   // Straehnen: entlang Kaemmrichtung gestreckt
   vec3 w2=wur-kamm*dot(wur,kamm)*.62;
   float s1=noise(w2*105.),s2=noise(w2*230.+7.);
   float st=s1*.62+s2*.38;
   float lang=.50+.55*cl;
   float dens=smoothstep(.0,.16,st-(.30+.42*hh/lang));
   if(hh/lang<.18)dens=1.;
   if(dens>.01){
    vec3 alb=fellFarbe(beinP(b),h,n)*(.62+.62*s2)*mix(.50,1.22,pow(hh,.75))*(.80+.42*cl);
    alb=mix(alb,alb*vec3(1.18,1.05,.86),s1);
    vec3 nn=normalize(n+kamm*.35+bi*(s1-.5)*.9);
    float a=ao(p,n),sh=schatten(p+n*.03,L);
    vec3 c=licht(alb,nn,-rd,a,sh,.45);
    float th=dot(kamm,normalize(L-rd));c+=vec3(1.,.82,.58)*pow(max(0.,1.-th*th),34.)*.13*hh*sh;
    float rim=pow(1.-max(0.,dot(n,-rd)),2.6);c+=vec3(1.,.80,.52)*rim*.42*hh*(.35+.65*smoothstep(-.3,.6,n.y));
    float al=dens*.62;acc+=(1.-acc.a)*vec4(c*al,al);
    if(acc.a>.985)break;}
   t+=max(.0045,fl*.055);
  } else t+=max(.004,min(e.x*.85,(f-fl)*.80+.003));
 }
 if(hart&&acc.a<.985){
  vec3 b=bodyP(p),h=headP(b),n=nrm(p),v=-rd,rf=reflect(rd,n);float a=ao(p,n),sh=schatten(p+n*.01,L);vec3 c;float fr=pow(1.-max(0.,dot(n,v)),5.);
  int id=int(m.y+.5);
  if(id==2){ // Auge: gross, dunkelbraun, glaenzend
    vec3 e=vec3(abs(h.x),h.yz)-vec3(.315,.205,.385);vec3 bl=normalize(vec3(.30,.02,1.));float ir=acos(clamp(dot(normalize(e),bl),-1.,1.));
    c=mix(vec3(.012,.008,.006),vec3(.115,.048,.016)*(1.1-e.y*7.),smoothstep(.46,.58,ir));c=mix(c,vec3(.03,.015,.01),smoothstep(.86,1.0,ir));
    c=c*(.7+.6*a);c+=himmel(rf)*(.05+.5*fr);
    vec3 hp=headP(bodyP(p+0.));vec2 g=vec2(h.x-sign(h.x)*.315,h.y-.205);
    c=mix(c,vec3(1.),smoothstep(.034,.027,length(g-vec2(-.022,.048))));c=mix(c,vec3(.9,.95,1.),.8*smoothstep(.016,.011,length(g-vec2(.032,-.028))));
  } else if(id==3){float kn=noise(h*70.)*.5+noise(h*140.)*.5;c=licht(vec3(.105,.062,.050)*(.75+.5*kn),normalize(n+(kn-.5)*.25),v,a,sh,.3);c+=himmel(normalize(rf+(kn-.5)*.2))*(.045+.25*fr)*a;}
  else if(id==4){vec3 g=vec3(1.,.62,.17);float hl=dot(himmel(rf),vec3(.33));c=g*(.30+.52*hl*hl)*(.45+.55*a)*mix(.5,1.,sh)+g*g*.30*a+vec3(1.,.85,.5)*fr*.3;}
  else if(id==5){vec3 mq=uAcc>1.5&&uAcc<2.5?huMuP(h):uAcc>.5?muP(h):b-vec3(0,.70,1.035);float aw=atan(mq.x,mq.y+.17),rl=length(vec2(mq.x,mq.y+.17));vec3 al=mix(vec3(.92,.22,.42),vec3(.98,.56,.64),.5+.5*cos(aw*15.));al=mix(al,vec3(1.,.80,.74),smoothstep(.16,.34,rl)*.35);c=licht(al,n,v,a,sh,.3)+himmel(rf)*(.06+.35*fr);}
  else if(id==18){float ko=kettK(b);vec4 m4=kettM(b,ko);vec3 mg=kettG(b,ko);bool gross=muschelD(mg)<.03&&abs(mg.x)<.42;vec3 mq=gross?mg:m4.xyz;
    float aw=atan(mq.x,mq.y+.17),rl=length(vec2(mq.x,mq.y+.17));float q=mod(abs(m4.w),3.);
    vec3 d1=gross?vec3(.93,.30,.48):q<.5?vec3(.93,.30,.48):q<1.5?vec3(.90,.66,.50):vec3(.40,.70,.72),d2=gross?vec3(1.,.70,.74):q<.5?vec3(1.,.70,.74):q<1.5?vec3(1.,.92,.80):vec3(.78,.95,.92);
    vec3 al=mix(d1,d2,.5+.5*cos(aw*15.));al=mix(al,al*vec3(.80,.62,.66),.5*smoothstep(.55,1.,.5+.5*sin(rl*62.))*smoothstep(.1,.2,rl));al=mix(al,vec3(1.,.95,.90),smoothstep(.27,.34,rl)*.55);
    c=licht(al,n,v,a,sh,.3)+himmel(rf)*(.10+.4*fr)+vec3(.10,.03,.12)*(.5+.5*sin(rl*20.+n.x*6.))*fr*3.;}
  else if(id==20){vec3 q=thP(p);float aw=atan(q.x,q.y+.17),rl=length(vec2(q.x,q.y+.17));vec3 al=mix(vec3(.72,.17,.42),vec3(.98,.55,.68),.5+.5*cos(aw*15.));al=mix(al,vec3(1.,.82,.62),smoothstep(.300,.325,rl));c=licht(al,n,v,a,sh,.4)*.80+himmel(rf)*.03*fr;}
  else if(id==25){vec3 q=(p-vec3(-1.00,1.04,1.50))/vec3(.25,.20,.22);float st=smoothstep(-.05,.35,sin(atan(q.x,q.z)*8.+1.8*noise(q*3.)));c=licht(mix(vec3(.46,.74,.30),vec3(.10,.35,.15),st),n,v,a,sh,.3)+himmel(rf)*(.05+.35*fr);}
  else if(id==22){float g=noise(vec3(p.x*1.2,p.y*9.,p.z*14.))*.6+noise(vec3(p.x*4.,p.y*20.,p.z*55.))*.4;c=licht(mix(vec3(.55,.36,.22),vec3(.80,.58,.38),g),n,v,a,sh,.2)+himmel(rf)*(.04+.35*fr);}
  else if(id==23){vec3 ax=normalize(MB-MA);vec3 u1=normalize(cross(ax,vec3(0,1,0))),u2=cross(ax,u1);vec3 d=normalize(p-MA);vec2 g=vec2(atan(dot(d,u1),dot(d,u2))*9.,dot(d,ax)*13.);float k=smoothstep(.25,.6,max(abs(sin(g.x*1.57)),abs(sin(g.y*1.57))));vec3 m=mix(vec3(.05),vec3(.80,.78,.80),k);c=licht(m*.8,n,v,a,sh,.2)+himmel(rf)*.22*k;}
  else if(id==24){c=licht(vec3(.10,.62,.60),n,v,a,sh,.2)+himmel(rf)*(.10+.4*fr);}
  else if(id==19){c=licht(vec3(.80,.66,.46),n,v,a,sh,.3);}
  else if(id==12){c=licht(vec3(.10,.62,.60),n,v,a,sh,.2)+himmel(rf)*(.06+.4*fr);}
  else if(id==13||id==14){vec3 q=huP(h);float e=ell(q,vec3(.57,.47,.59));
    if(id==14||q.y<.02){vec3 g=mix(vec3(.96,.25,.30),vec3(.93,.95,.78),smoothstep(-.052,-.034,e));g=mix(g,vec3(.16,.42,.17),smoothstep(-.016,-.006,e));c=licht(g,n,v,a,sh,.3);}
    else{float w=atan(q.x,q.z),z=sin(w*9.+2.2*noise(q*9.)+1.2*noise(q*21.));float st=smoothstep(-.05,.35,z);c=licht(mix(vec3(.44,.70,.28),vec3(.10,.34,.15),st),n,v,a,sh,.2)+himmel(rf)*(.05+.4*fr);}}
  else if(id==15){float kn=noise(h*110.);c=licht(vec3(.96,.36,.52)*(.7+.45*kn),normalize(n+(kn-.5)*.5),v,a,sh,.4);}
  else if(id==16){c=licht(vec3(.42,.50,.20),n,v,a,sh,.3);}
  else if(id==17){vec3 q=h-vec3(.02,.60,-.05);q.xy=R(.10)*q.xy;q.xz=R(-.25)*q.xz;float rr=length(q.xy-vec2(0,.24));vec3 g=mix(vec3(.97,.24,.30),vec3(.95,.96,.80),smoothstep(.235,.25,rr));g=mix(g,vec3(.17,.46,.19),smoothstep(.272,.284,rr));
    vec2 k=q.xy-vec2(0,.24);float aw=atan(k.x,-k.y);float an=(fract(aw/.42+.5)-.5)*.42;float ke=length(vec2(an*rr,(rr-.175)*.6))-.013;g=mix(vec3(.09,.05,.04),g,smoothstep(-.002,.003,ke));c=licht(g,n,v,a,sh,.4)+himmel(rf)*(.05+.2*fr);}
  else if(id==30){vec3 q=mandP(h);float kn=noise(q*95.);c=licht(vec3(.98,.40,.035)*(.88+.22*kn),normalize(n+(kn-.5)*.22),v,mix(a,1.,.25),sh,.35)+himmel(rf)*(.05+.30*fr);c+=vec3(.30,.10,.0)*fr;}
  else if(id==31){c=licht(vec3(.26,.34,.10),n,v,a,sh,.3);}
  else if(id==32){vec3 q=mandP(h)-vec3(.105,.205,.02);c=licht(mix(vec3(.30,.62,.16),vec3(.13,.42,.10),smoothstep(.0,.012,abs(q.z))),n,v,a,sh,.3)+himmel(rf)*(.06+.3*fr);}
  else if(id==6){c=licht(vec3(.93,.90,.88),n,v,a,sh,.5)+himmel(rf)*(.16+.4*fr);c+=vec3(.12,.02,.10)*fr;}
  else if(id==7){vec3 q=brP(h);float y=clamp(q.y*3.4+.5,0.,1.);vec3 g=mix(vec3(1.,.62,.12),vec3(.98,.14,.42),smoothstep(.05,.5,y));g=mix(g,vec3(.18,.10,.55),smoothstep(.5,1.,y));c=g*(.55+.5*max(0.,dot(n,L)))+himmel(rf)*(.13+.5*fr);c+=vec3(.9)*smoothstep(.022,.0,abs(q.x*.75+q.y-(q.x>0.?.19:-.13)))*.30;}
  else if(id==8){c=licht(vec3(.022),n,v,a,sh,.1)+himmel(rf)*(.07+.5*fr);}
  else if(id==9){c=licht(vec3(.96,.89,.74),n,v,mix(a,1.,.55),mix(sh,1.,.5),.4)+himmel(rf)*.05;}
  else if(id==10){c=licht(vec3(.88,.30,.32),n,v,mix(a,1.,.35),mix(sh,1.,.4),.4)+himmel(rf)*.04;}
  else {c=licht(vec3(.43,.31,.215)*(.72+.35*noise(h*vec3(60.,150.,60.))),n,v,mix(a,1.,.3),sh,.4);vec3 e=vec3(abs(h.x),h.yz)-vec3(.315,.205,.385);float li=abs(e.y+.052-2.6*(e.x-.02)*(e.x-.02))-.0065;c=mix(c,vec3(.018,.010,.008),smoothstep(.006,.0,li)*smoothstep(.75,.95,uLid)*smoothstep(.105,.085,abs(e.x-.01)));c=mix(c,c*.45,smoothstep(.085,.125,length(e.xy))*.8);}
  acc+=(1.-acc.a)*vec4(c,1.);
 }
 return acc;
}
void main(){
 vec4 s=uRaum>.5?vec4(raum(gl_FragCoord.xy)*.80,1.):render(gl_FragCoord.xy);
 vec3 c=s.a>0.?s.rgb/s.a:vec3(0);
 c*=.50;c=c*(2.51*c+.03)/(c*(2.43*c+.59)+.14);c=clamp(c,0.,1.);
 c=pow(c,vec3(1./2.2));c=mix(vec3(dot(c,vec3(.3,.59,.11))),c,1.02);
 o=vec4(clamp(c,0.,1.),clamp(s.a,0.,1.));
}
