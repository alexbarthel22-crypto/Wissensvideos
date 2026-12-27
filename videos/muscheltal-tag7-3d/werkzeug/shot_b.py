exec(open(HIER+'/vorspann7.py').read())
# Sonnen-Steg völlig außer Rand und Band: Tanz, Roller, Bombe ins Wasser, Delfine springen quer über den Steg
tag(-2.5,.62,4.6);insel(paths=False);X0=rad(0)*.94;L=30;XE=X0+L;ZP=1.36;meer(near=None);dorf(keep=lambda x,y:x>40 and abs(y)<46);strand((-.5,.5),14,4,lambda x,y:abs(y)<4);ob(pier(L,4.6),T(X0,0,0));TA=WO('T7','ausge');TT_=WO('T7','tiktok')
g=G()
for s in(-1,1):
    for q in range(7):x=X0+3+q*4.;g.tube([(x,s*2.2,1.3),(x,s*2.2,4.6)],.05,'wood','#7a4c26',10)
ob(g.mesh('masten'));[girlande((X0+3+q*4.,s*2.2,4.55),(X0+7+q*4.,s*2.2,4.55),.4,9) for s in(-1,1) for q in range(6)]
NM=['luana.mus1c','_bxsti7','buddiesmum91','minuscha99','wilma.bchmn','l4n4.2202','johanna_8.12','e.l0780','nxemi.blk','miolone'];L_=[figur(q,NM[q],q in(1,6)) for q in range(10)];J=cappy(dicht=1.);SC=[ob(scooter(c)) for c in('#ff3f8f','#24c08a')];X=schatten();CX=XE-5.2
def f(i,t):
    b=t*2.3;s_=math.sin(math.pi*b);h=abs(s_);cap(J,i,t,(CX,.0,ZP),math.pi/2+.35*s_,maul=.6,kopf=(-.16,.25*s_,0),braue=.8,hop=.32*h,sq=.12*(1-h)**2,beine=(-.6*h,-.6*h,.4*h,.4*h),ohr=2.);blatt(J,i,t,1.)
    for q in range(5):p=((1.5,-1.35),(1.2,1.4),(-.9,-1.55),(-1.3,1.5),(-2.6,.1))[q];M=L_[q];tanz(M,i,t,(CX+p[0],p[1],ZP),math.pi/2+.25*(-1 if p[1]>0 else 1),b+.0*q,1.,.24,q%2);mund(M,i,t,trocken=False,lach=1.,ruf=.6,off=1.05)
    for q,M in((5,0),(6,1)):   # Rollerfahrer schießen links und rechts nach vorn vorbei
        y=(-1.75,1.72)[M];x=CX-13+6.2*(t-.35*M);le=.10*math.sin(t*5+M);key(SC[M],i,T(x,y,ZP,0,le,math.pi/2,1.35));Z=L_[q];steh(Z,i,t,(x,y,ZP+.24),math.pi/2,(-.1,0,0),.16,L=(-1.2,.25,0,.08),R_=(-2.6-.2*math.sin(t*14),.2,0,.2),bL=(-.2,.35),bR=(.15,.25),roll=le);mund(Z,i,t,trocken=False,ruf=.8,lach=1.,off=1.1)
    for q,(t0,s) in((7,(.35,-1)),(8,(1.35,1)),(9,(TA-.25,-1))):   # Anlauf und Arschbombe
        w=t-t0;Z=L_[q]
        if w<0:sprint(Z,i,t*12+q,(CX-1.8+.2*q*0,s*(1.0+w*1.6) if w>-.6 else s*.05,ZP),math.pi/2+s*math.pi/2)
        else:
            tl=.98;u=min(w,tl);y=s*(1.0+2.6*u);z=ZP+.3+4.2*u-4.9*u*u
            if w<tl:wurf(Z,i,T(CX-1.8+.5*u,y,z+.62,-s*5.4*u,0,math.pi/2),S_(.1,.4,u),(0,0));glied(Z,i,'legL',-1.5*S_(.1,.35,u),1.9*S_(.1,.35,u));glied(Z,i,'legR',-1.5*S_(.1,.35,u),1.9*S_(.1,.35,u));arme(Z,i,(-1.3,.9,0,.2),(-1.3,.9,0,-.2))
            else:weg_(Z,i)
        mund(Z,i,t,trocken=False,ruf=1.,lach=.8,off=1.1)
    s=t*1.15;steh(X,i,t,(CX-6.5+2.4*t,-.6,ZP),math.pi/2,(0,0,.4*math.sin(t*5)),.15,L=(-1.,.9,0,.1),R_=(-1.,.9,0,-.1),bL=(-.35-.5*math.sin(t*11),.6),bR=(-.35+.5*math.sin(t*11),.6));mund(X,i,t)
runde(f);[tropfen((CX-1.3,s*3.6,.1),t0+.98,46,3.4,q+3,.030,(0,0,1.5)) for q,(t0,s) in enumerate(((.35,-1),(1.35,1),(TA-.25,-1)))]
sprung(.25,CX-6.,.3,9.5,3.4,math.pi/2,1.25,n,3);sprung(TA-.45,CX+.2,.2,9.5,3.5,-math.pi/2,1.35,n,5);HOOK.append(konfetti((CX,0,1.4),(12,7,7),200,5,1.5))
fahrt(lambda u:((CX+6.0-.5*u,-1.0+2.0*u,2.5+.6*u),(CX-1.2,0,2.35+.15*u)),25)
