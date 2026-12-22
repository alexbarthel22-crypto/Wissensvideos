# Baut haeuser.frag aus welt.frag + Baukasten (Objekt 30) + Aufsätzen
s=open('welt.frag').read()
def R(a,b):
  global s; assert a in s,a[:70]; s=s.replace(a,b,1)
R("uniform vec3 uC1,uC2;","uniform vec3 uC1,uC2,uC3; uniform float P[40]; uniform float uMaske;\nvec3 gT=vec3(0); float gS=1.;")
R("const float NK=.62;","""const float NK_=0.;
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
vec2 szeneX(vec3 p){vec2 r;int ob=int(uObj+.5);float hoch=P[30];gS=P[28];
 if(ob==30){r=bauwerk(p);}else r=szene(p);
 int k=int(P[27]+.5);if(k>0){gT=vec3(P[29],hoch,P[31]);vec3 q=(p-gT)/gS;float gr=length(q-vec3(0,.6,0))-1.35;if(gr*gS<r.x){vec2 t=gr>.3?vec2(gr+.25,5.):topper(q,k);t.x*=gS;r=mm(r,t);}}
 return r;}
const float NK=.62;""")
R("return szene(drehen(p));","return szeneX(drehen(p));")
R("vec3 z=uObj==7.?q-vec3(0,.62,-.16):q-vec3(0,1.30,.56);float w=atan(z.x,z.y),l=length(z.xy)/(uObj==7.?1.32:.5);",
  "vec3 z=uObj==7.?q-vec3(0,.62,-.16):uObj==5.?q-vec3(0,1.30,.56):uObj==16.&&length(q-vec3(0,1.72,.40))<.4?q-vec3(0,1.72,.4):q-gT;if(P[27]>27.5)z.y+=.0;float w=atan(z.x,z.y),l=length(z.xy)/(uObj==7.?1.32:uObj==5.?.5:gS*.9);")
R(" if(m==1){float ri=",""" if(m==1&&uObj>=29.5){int wm=int(P[26]+.5);float u=abs(nl.x)>abs(nl.z)?q.z:q.x;if(P[8]>.5)u=atan(q.x,q.z)*P[0];float t=1.;
  if(wm==0)t=.96+.06*g;else if(wm==1)t=.80+.22*smoothstep(0.,.10,fract(q.y*9.));else if(wm==2){float ze=floor(q.y*7.);t=.80+.20*smoothstep(0.,.07,fract(u*3.6+.5*ze))*smoothstep(0.,.10,fract(q.y*7.))-.14*hash(vec3(floor(u*3.6+.5*ze),ze,2.));}
  else if(wm==3){float f=fract(u*9.);t=.62+.42*sqrt(max(0.,1.-pow(2.*f-1.,2.)))-.12*smoothstep(.05,.0,abs(fract(q.y*2.3+floor(u*9.)*.37)-.5));}
  else if(wm==4){float ze=floor(q.y*8.);vec2 f=vec2(fract(u*5.+.5*mod(ze,2.))-.5,fract(q.y*8.));t=.74+.28*smoothstep(.62,.30,length(vec2(f.x,(1.-f.y)*.55)));}
  else if(wm==5)t=.86+.14*step(.5,fract(.5*(floor(u*4.)+floor(q.y*4.))));
  else if(wm==6)t=.93+.10*g-.22*smoothstep(.06,.0,abs(fbm(q*2.6)-.47));
  else if(wm==7)t=.84+.16*smoothstep(.42,.5,fract(u*2.6))*smoothstep(1.,.92,fract(u*2.6));
  c=licht(vec3(.97)*t,n,a,sh,.1)*vec3(.985,1.,1.02);if(P[26]==6.)c+=himmel(rf)*(.03+.2*fr);}
 else if(m==25||m==33){c=licht(m==33?vec3(.90,.12,.16):uC3,n,mix(a,1.,.3),mix(sh,1.,.3),.35)+himmel(rf)*(.05+.25*fr);}
 else if(m==26){vec3 z=(q-gT)/gS;float w=atan(z.x,z.z)*1.27;vec2 f=fract(vec2(w+z.y*3.,w-z.y*3.)*1.6)-.5;c=licht(mix(vec3(.62,.36,.08),vec3(1.,.76,.20),smoothstep(.48,.30,max(abs(f.x),abs(f.y)))),n,a,sh,.25);}
 else if(m==27){vec3 rr=refract(-vec3(0,sin(NK),cos(NK)),n,.7);c=mix(uC3*1.2,vec3(1.),.35)*(.35+.6*pow(.5+.5*sin(dot(rr,vec3(9.,13.,7.))),2.))+himmel(rf)*(.30+.7*fr);}
 else if(m>=28&&m<=30){c=licht(m==28?vec3(.25,.55,.95):m==29?vec3(1.,.80,.20):vec3(.95,.25,.35),n,mix(a,1.,.4),mix(sh,1.,.3),.4)+himmel(rf)*.05;}
 else if(m==31){vec3 z=normalize((q-gT)/gS-vec3(0,.52,0));float k=min(min(abs(z.x),abs(z.y)),abs(length(z.xz-vec2(.9,.3))-.75));c=licht(mix(vec3(.10),uC3,smoothstep(.03,.05,k)),n,a,sh,.25)+himmel(rf)*.05;}
 else if(m==32){c=licht(vec3(.55,.30,.18),n,a,sh,.35)+himmel(rf)*.06;}
 else if(m==1){float ri=""")
# Dachmuster + Maske
R("else if(m==2){float u=","else if(m==2&&uObj>=29.5&&P[32]>.5){vec2 tz=q.xz;if(length(tz)>P[0]*1.02&&P[18]>.5){float hi=q.z<0.?1.:0.;tz=vec2(abs(q.x)-(P[0]+P[19]*.35)*mix(1.,.72,hi),q.z-mix(P[1]*.72,-P[1]*.85,hi));}float w=atan(tz.x,tz.y);int rm=int(P[32]+.5);float t=1.;vec3 h=uC1;if(rm==1){h=mix(uC1,vec3(.97,.94,.88),step(.5,fract(w*8./6.2832)));}else if(rm==2){float ze=floor(q.y*9.);vec2 f=vec2(fract(w*16./6.2832*1.5+.5*mod(ze,2.))-.5,fract(q.y*9.));t=.62+.45*smoothstep(.70,.25,length(vec2(f.x,(1.-f.y)*.6)));}else if(rm==3){t=.80+.25*pow(.5+.5*cos((abs(nl.x)>abs(nl.z)?q.z:q.x)*30.),.6);}c=licht(h*t*(.92+.12*g),n,a,sh,.12)+himmel(rf)*(rm==3?.12:.05);}\n else if(m==2){float u=")
R("vec3 rf=reflect(rd,n);","if(uMaske>.5){int w=int(m.y+.5);bool j=w==1||w==23||(w==3&&(uObj==2.||uObj==14.||uObj==15.||uObj==18.))||(w==7&&uObj==13.);return vec4(vec3(1.),j?1.:0.);}vec3 rf=reflect(rd,n);")
R("vec3 p=ro+rd*tb;float s=","if(uMaske>.5)return vec4(0);vec3 p=ro+rd*tb;float s=")
open('haeuser.frag','w').write(s)

s=open('haeuser.frag').read()
a="c=licht(mix(vec3(.62,.42,.18),vec3(.96,.78,.42),f)*(.58+.46*la)"
assert a in s
s=s.replace(a,"c=licht(mix(mix(vec3(.62,.42,.18),vec3(.96,.78,.42),f),uC1,uObj>=29.5?.42*step(.5,fract(q.y*2.5+.1))+.08:0.)*(.58+.46*la)")
open('haeuser.frag','w').write(s)
