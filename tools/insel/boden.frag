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

vec3 licht(vec3 al,float sh){return pow(al,vec3(1.6))*(vec3(1.85,1.66,1.38)*.80*sh+vec3(.46,.60,.74));}
vec3 ton(vec3 c){c*=.52;c=c*(2.51*c+.03)/(c*(2.43*c+.59)+.14);c=pow(clamp(c,0.,1.),vec3(1./2.2));return clamp(mix(vec3(dot(c,vec3(.3,.59,.11))),c,1.12),0.,1.);}
float n2(vec2 p){return noise(vec3(p,uT*.0+3.));}
float weg(vec2 p){vec2 q=p+14.*(vec2(n2(p*.021),n2(p*.021+9.))-.5)+5.*(vec2(n2(p*.09),n2(p*.09+5.))-.5);
 float d=min(min(abs(q.y-868.)-30.,abs(q.y-1560.)-34.),abs(q.x-540.)-42.);d=max(d,-1e3);return d;}
void main(){vec2 p=vec2(gl_FragCoord.x,1920.-gl_FragCoord.y);vec2 w=vec2(p.x,p.y/.581);
 float d=weg(p);vec2 e=(p-vec2(540,1218))/vec2(1.,.581);float r=length(e);float pl=r-318.;
 float kue=p.y-(1792.+16.*sin(p.x*.0075+.6)+9.*sin(p.x*.021));kue+=8.*(n2(p*.03)-.5);
 // Wiese
 float g=fbm(vec3(w*.010,1.)),f=n2(w*vec2(.34,.16)),f2=n2(w*vec2(.75,.30)+40.),bu=smoothstep(.45,.62,n2(w*.030+20.));
 vec3 c=mix(vec3(.35,.56,.23),vec3(.54,.71,.33),g*1.1);c*=.86+.20*f+.12*f2;c=mix(c,c*vec3(.84,.92,.80),bu*.55);
 vec2 zl=floor(w/19.);vec2 zp=fract(w/19.)-.5;float h=hash(vec3(zl,5.));vec2 of=(vec2(hash(vec3(zl,6.)),hash(vec3(zl,7.)))-.5)*.6;if(h>.955&&d>14.&&pl>14.){float b=length((zp-of)*vec2(1.,.8));vec3 bf=h>.985?vec3(1.,.55,.70):h>.97?vec3(1.,.86,.35):vec3(1.);c=mix(bf,c,smoothstep(.13,.17,b));c=mix(vec3(1.,.8,.2),c,smoothstep(.04,.07,b));}
 float sh=1.;
 // Sand
 float sf=n2(w*.9),sg=fbm(vec3(w*.02,4.));vec3 sand=mix(vec3(.86,.72,.48),vec3(.97,.87,.66),.35+.6*sg)*(.92+.13*sf);
 vec2 kz=floor(w/13.);float kh=hash(vec3(kz,2.));vec2 ko=(vec2(hash(vec3(kz,3.)),hash(vec3(kz,4.)))-.5)*.5;float kd=length((fract(w/13.)-.5-ko)*vec2(1.,1.1));if(kh>.93){sand=mix(mix(vec3(.75,.68,.60),vec3(.96,.92,.86),kh*14.-13.),sand,smoothstep(.13,.20,kd));sand*=mix(.80,1.,smoothstep(.0,.2,abs(length(fract(w/13.)-.5-ko-vec2(.06,.08))-.16)));}
 float st=min(d,-(kue+74.));st=min(d,-(kue)-74.+0.);float strand=-(kue+78.);float zack=9.*(n2(w*vec2(.30,.10))-.5);float sd=min(d,strand)+zack;
 c*=mix(.66,1.,smoothstep(-2.,13.,sd));c=mix(sand*mix(.80,1.,smoothstep(.0,-11.,sd)),c,smoothstep(-1.5,1.5,sd));
 // Muschelplatz
 if(pl<14.){float a=atan(e.x,-e.y);float ri=r/44.;float zr=floor(ri);float seg=max(8.,floor(zr*6.));float u=a/6.2832*seg+.5*mod(zr,2.);float k=fract(u),v=fract(ri);float fu=min(min(k,1.-k)*r*6.2832/seg,min(v,1.-v)*44.);float h1=hash(vec3(floor(u),zr,1.));
  vec3 t=mix(vec3(.90,.83,.70),vec3(.99,.95,.86),h1);float mu=smoothstep(.0,.03,.07-abs(fract(a/6.2832*16.+.5)-.5)*r/500.);t=mix(t,mix(vec3(.98,.72,.72),vec3(1.,.82,.78),h1),step(.5,fract(a/6.2832*8.))*step(5.,zr)*step(zr,5.)*.8);t*=.93+.10*n2(w*.5);t*=mix(.70,1.,smoothstep(.5,2.6,fu))*(1.+.05*smoothstep(3.,5.,fu)*smoothstep(8.,5.,fu));
  vec3 rs=mix(vec3(.80,.72,.60),vec3(.95,.88,.76),hash(vec3(floor(a/6.2832*56.),1.,1.)))*mix(.68,1.,smoothstep(.0,.10,min(fract(a/6.2832*56.),1.-fract(a/6.2832*56.))));
  vec3 q=pl<-20.?t*mix(.78,1.,smoothstep(-20.,-28.,pl)):rs;c=mix(q,c,smoothstep(-1.,1.,pl));}
 if(pl>=0.)c*=mix(.70,1.,smoothstep(0.,20.,pl-e.x*.02));
 c=ton(licht(c,1.-.20*smoothstep(.52,.75,fbm(vec3(w*.0035,9.)))));
 // Meer
 float ks=kue;c=mix(c,c*vec3(.80,.74,.66),smoothstep(-20.,-6.,ks));
 if(ks>-9.){float ti=smoothstep(0.,130.,ks);vec3 m=mix(vec3(.55,.90,.84),vec3(.05,.55,.70),ti);float k=noise(vec3(w*.045,uT*.5)),k2=noise(vec3(w*.045+k*1.5,uT*.4+4.));float ne=smoothstep(.10,.0,abs(k2-.5));m+=vec3(.30,.34,.30)*ne*(1.-.55*ti);m+=vec3(.10)*smoothstep(.72,.85,noise(vec3(w*vec2(.03,.12),uT)));
  float sc=smoothstep(12.,4.,abs(ks-2.-5.*sin(uT*1.05)))+.65*smoothstep(4.,1.,abs(ks-30.-9.*n2(w*.03)-6.*sin(uT*1.05+1.)))*step(.35,n2(w*.05+7.));m=mix(m,vec3(.99,1.,.98),clamp(sc,0.,1.)*(.72+.28*n2(w*.4)));c=mix(c,m,smoothstep(-9.,-4.,ks));}
 o=vec4(c,1.);}
