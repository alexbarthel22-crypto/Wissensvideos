# Tag 4, Heiligabend: es hagelt Geschenke an Fallschirmen auf Kokos-Küste
exec(open(HIER+'/gemein4.py').read());KOKOS[0]=True;EXPO=.45
abend(1.);insel();meer();kplatz();dorf(keep=lambda x,y:abs(x)>5.5 and y<-20 and abs(x)<60 or abs(x)>10,H=[kokoshuette(k) for k in(1,2,3,4)]);strand((-2.4,-.75),14,6,lambda x,y:abs(x)<9)
RR=random.Random(4);Y0=-96.
GLD,ng,bg_,og=newmat('goldschrift');ng.set(bg_,'Base Color',(.8,.012,.02,1));ng.set(bg_,'Metallic',.0);ng.set(bg_,'Roughness',.28);ng.set(bg_,'Emission Color',(1.,.01,.015,1));ng.set(bg_,'Emission Strength',.2)
L=[]
for z,(w,sz) in ((6.6,('TAG 4',2.9)),):
    me=[text(c,FT,sz,.20,9,'#ffcf4a',GLD,.035) if c!=' ' else None for c in w];wd=[max(v.co.x for v in m.vertices)-min(v.co.x for v in m.vertices)+.14 if m else .5 for m in me];x=-sum(wd)/2
    for m,d in zip(me,wd):
        if m:L.append((ob(m),x+d/2,z,len(L)))
        x+=d
def tg(i,t):
    for o,x,z,k in L:
        t0=.62+.10*k;w=t-t0;y=z+16*(1-sm_(t,t0-.4,t0)) if w<0 else z+.55*abs(math.sin(w*9))*math.exp(-w*4.5);q=.18*math.exp(-max(0,w)*7)*math.cos(w*20) if w>0 else 0;key(o,i,T(x,Y0+3,y,math.pi/2,0,.05*math.sin(t*2.5+k),(1+q*.5,1-q,1)))
runde(tg)
FS=[fallschirm(c) for c in('#e3263a','#2f8f5a','#f2a51e','#3a6fd0')];CO=[('#d3203a','#ffd35a'),('#2f9f5a','#ffffff'),('#3a6fd0','#ffd35a'),('#ff4f9a','#fff2c8'),('#8a4fe0','#ffd35a'),('#ffb52e','#d3203a')]
PK=[]
for k in range(54):
    nah=k<9;x=RR.uniform(-3.6,3.6) if nah else RR.uniform(-26,26);y=Y0+(RR.uniform(-3.5,2) if nah else RR.uniform(4,48));x=math.copysign(2.75+.45*abs(x),x) if nah else x;e=_e();ob(paket(1.,.9,*CO[k%6]),T(0,0,0),e);f=ob(FS[k%4],None,e);PK.append((e,f,x,y,RR.uniform(3.4,15) if nah else RR.uniform(2,24),RR.uniform(1.6,2.6),RR.random()*6,RR.uniform(.62,1.1)))
def pk(i,t):
    for e,f,x,y,z,v,p,s in PK:
        zz=z-v*t;l=zz<1.04;zz=max(1.04,zz);w=0 if l else .16*math.sin(t*2.2+p);key(e,i,T(x+w*1.5,y,zz,0,w,p,s));tl=(z-1.04)/v;key(f,i,T(0,0,-.55*sm(tl,tl+.5,t),0,1.3*sm(tl,tl+.6,t),0,(1,1,max(.02,1-.9*sm(tl+.1,tl+.7,t)))))
runde(pk)
NN=['kiraqq153','enes.demircan32','mick06976','johanna_8.12','lisa.hentrup','sofie9668','melanie.goller','leon.zeta1','lilumiro7','bennet.162','mia029049','saskigxpetm','judithpastor92','matthias.fritz18']
for k in range(46):
    nah=k<4;x,y=((-1.5,-5.7),(-.5,-6.3),(.6,-5.9),(1.55,-5.6))[k] if nah else (RR.uniform(-9,9),RR.uniform(-4.6,9));J=human(None,*PAL[(k*3+2)%10],long=k%2==0,hat=k%2==1) if nah else fern(*PAL[k%10],long=k%2==0,hat=k%2==0);k<18 and k>=4 and tafel(J,NN[k-4],FI);ph=RR.random()*6
    if nah or k%3:runde(lambda i,t,J=J,x=x,y=y,ph=ph,h=RR.uniform(.12,.36),v=RR.uniform(4,5.4),nah=nah:jubel(J,i,t,(x,Y0+y,1),-.08*x,ph,h,v,m=J if nah else None))
    else:runde(lambda i,t,J=J,x=x,y=y,ph=ph,s=(-1)**k,v=RR.uniform(2.6,3.8):walk(J,i,t+ph,(x+s*v*(t-2.5),Y0+y,1),s*math.pi/2,v,1.))
l=lantern();[(ob(l,T(x,y,1)),licht((x,y-.3,3.9),90,(1.,.62,.28),.25)) for x,y in((-4.2,Y0-2.4),(4.2,Y0-2.4),(-4.2,Y0+6),(4.2,Y0+6))]
for y in(-2.4,6):girlande((-4.2,Y0+y,4.4),(4.2,Y0+y,4.4),.6,14)
licht((0,Y0-9,4.5),260,(1.,.82,.62),1.2);HOOK.append(konfetti((0,Y0,3),(18,16,11),320,4,1.2))
fahrt(lambda u:Vector(catm([(1.8,Y0-13.,2.0),(.6,Y0-12.3,2.6),(-.3,Y0-12.6,3.0),(-1.,Y0-13.6,3.4)],u)) and (Vector(catm([(1.8,Y0-13.,2.0),(.6,Y0-12.3,2.6),(-.3,Y0-12.6,3.0),(-1.,Y0-13.6,3.4)],u))+beben(u*(n-1)/FPS,[.62,.72,.82,.92],.07,6),(0,Y0+1,zw(5.2,4.9,u))),22)
