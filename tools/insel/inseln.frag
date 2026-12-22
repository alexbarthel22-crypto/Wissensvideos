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
float bl(vec2 p,vec2 c,float r){vec2 e=(p-c)/vec2(1.,.62);float w=atan(e.y,e.x);return length(e)-r*(1.+.07*sin(w*3.+c.x)+.04*sin(w*5.+c.y));}
void main(){vec2 p=vec2(gl_FragCoord.x,uRes.y-gl_FragCoord.y);vec2 w=vec2(p.x,p.y/.581);
 float d=min(bl(p,vec2(265,350),150.),bl(p,vec2(800,350),205.));d=min(d,bl(p,vec2(265,960),225.));d=min(d,min(bl(p,vec2(790,905),215.),min(bl(p,vec2(985,1120),88.),bl(p,vec2(640,1150),105.))));
 float ks=-d;float kue=d+10.*(n2(p*.03)-.5);
 float g=fbm(vec3(w*.010,1.)),f=n2(w*vec2(.34,.16)),f2=n2(w*vec2(.75,.30)+40.);vec3 c=mix(vec3(.35,.56,.23),vec3(.54,.71,.33),g*1.1)*(.86+.20*f+.12*f2);
 float sf=n2(w*.9);vec3 sand=mix(vec3(.86,.72,.48),vec3(.97,.87,.66),.35+.6*fbm(vec3(w*.02,4.)))*(.92+.13*sf);float sd=-(kue+46.)+9.*(n2(w*vec2(.30,.10))-.5);
 c*=mix(.66,1.,smoothstep(-2.,13.,sd));c=mix(sand,c,smoothstep(-1.5,1.5,sd));c=ton(licht(c,1.));c=mix(c,c*vec3(.80,.74,.66),smoothstep(-20.,-6.,kue));
 if(kue>-9.){float ti=smoothstep(0.,95.,kue);vec3 m=mix(vec3(.55,.90,.84),vec3(.05,.55,.70),ti);float k=noise(vec3(w*.045,uT*.5)),k2=noise(vec3(w*.045+k*1.5,uT*.4+4.));m+=vec3(.30,.34,.30)*smoothstep(.10,.0,abs(k2-.5))*(1.-.62*ti);m-=vec3(.02,.05,.04)*fbm(vec3(w*.006,8.))*2.;
  float sc=smoothstep(11.,4.,abs(kue-1.))+.6*smoothstep(4.,1.,abs(kue-24.-9.*n2(w*.03)))*step(.35,n2(w*.05+7.));m=mix(m,vec3(.99,1.,.98),clamp(sc,0.,1.)*(.72+.28*n2(w*.4)));c=mix(c,m,smoothstep(-9.,-4.,kue));}
 o=vec4(c,1.);}
