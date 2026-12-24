exec(open(HIER+'/gemein.py').read());EXPO=.2
NEU=['sakura_summertop','maria_140886','just.sophie26','naya_15228','sophiab3ar','lotte974','viviana.scotti','mia.christ27','anna.novacek','leon67u']   # eingezogen am 22.12.
PAL+=[('#f0b98d','#3a2214','#7ad04f','#5a3f8a'),('#f3c4a0','#d9a34f','#ff8c42','#3b4a5a'),('#a86a42','#1c120d','#ffd23f','#2f4f8a')]
def fern(*a,**k):
    FERN[0]=True;J=human(None,*a,**k);FERN[0]=False;return J
def kplatz():
    ob(lagerfeuer(),T(0,0,1));PP=[palm(7,k) for k in(1,2,3)];l=lantern()
    for k in range(18):a=k/18*math.tau+.1;ob(l if k%2 else PP[k%3],T(40*math.cos(a),40*math.sin(a),1,0,0,k))
    licht((0,0,3),900,(1.,.6,.25),.8)
def lebend(J,i,t,ph=0.,b=(0,0),k=.7):mimik(J['F'],i,t,{q:v*k for q,v in redet(t,ph).items()},1.,.92,(b[0]+.1*math.sin(t*1.3+ph),b[1]),.010+.006*math.sin(t*4+ph))
def fall(o,M,t0,h0,d=.34,wob=.05,dreh=0.):
    for i in range(-1,n+1):
        t=i/FPS;u=(t-t0)/d
        if u<0:
            if i<0 or t>t0-.15:key(o,i,Matrix.Translation((0,0,h0))@M@T(rz=dreh,s=.0005))
            continue
        if t-t0>d+.75:break
        z=h0*(1-min(1,u)**1.7);w=t-t0-d;q=wob*math.exp(-w*7)*math.cos(w*24) if w>=0 else -.04;key(o,i,Matrix.Translation((0,0,z))@M@T(rz=dreh*(1-min(1,u)),s=(1+q,1+q,1-1.5*q)))
_st=[]
def staub(x,y,t0,m=10,r0=2.1,seed=0):
    if not _st:g=G();g.ell((0,0,0),(.42,.42,.34),'matte','#ead9b4',10);_st.append(g.mesh('staub'))
    rr=random.Random(seed+int(x*7+y*3))
    for q in range(m):
        a=q/m*math.tau+rr.random();o=ob(_st[0]);r1=rr.uniform(1.2,2.3);s0=rr.uniform(.5,1.15)
        for i in range(-1,n+1):
            t=i/FPS-t0
            if t<0:
                if i<0 or t>-.1:key(o,i,T(0,0,-40))
            elif t<.75:u=t/.7;e=1-math.exp(-4*u);key(o,i,T(x+(r0+r1*e)*math.cos(a),y+(r0+r1*e)*math.sin(a),1.1+.75*u,q,q,0,max(.01,s0*(.45+e)*max(0,1-u)**.8)))
            elif t<.9:key(o,i,T(0,0,-40))
def schildf(name,x,y,t0,s=1.3,**k):
    b,t=schild(name,FI,**k);M=T(x,y,1,0,0,0,s);fall(ob(b),M,t0,8,.26,.16);fall(ob(t),M@T(0,-.06,.72,math.pi/2),t0,8,.26,.0)
def an(J,i,t,p,a,L=None,R_=None,kopf=(0,0,0),neig=0.,hop=0.,beinL=0.,beinR=0.):
    """Stehen mit freien Armen/Kopf; leichtes Atmen"""
    key(J['root'],i,T(p[0],p[1],p[2]+hop,0,0,a));key(J['body'],i,T(0,0,0,neig,.012*math.sin(t*3),.02*math.sin(t*2)));L=L or (-.12+.03*math.sin(t*3),0,0);R_=R_ or (-.12+.03*math.cos(t*3),0,0)
    key(J['armL'],i,T(-.185,0,1.05,*L));key(J['armR'],i,T(.185,0,1.05,*R_));key(J['head'],i,T(0,0,1.2,kopf[0]+.02*math.sin(t*4),kopf[1]+.03*math.sin(t*2.6),kopf[2]));key(J['legL'],i,T(-.09,0,.62,beinL));key(J['legR'],i,T(.09,0,.62,beinR))
def txt(s,gr,w,col,M,par=None,f=None):return ob(text(s,f or FI,gr,.006,w,col),M@T(rx=math.pi/2),par)
def nacht(st=.75):
    import lib;lib.NIGHT[0]=1.;return himmel(hx('#050a2c'),hx('#17307c'),hx('#7a55c8'),.5,-2.5,(.62,.76,1.),2.6,stren=st,glow=(.3,.4,.8),cl=(.45,.45,.8),cl2=(.1,.12,.32),clouds=.58,stars=4.5,ge=.0)
_fb={}
def farb(c):
    if c not in _fb:m,n_,b,o=newmat('farb');b.inputs['Base Color'].default_value=(*hx(c),1);b.inputs['Roughness'].default_value=.42;b.inputs['Emission Color'].default_value=(*hx(c),1);b.inputs['Emission Strength'].default_value=.18;_fb[c]=m
    return _fb[c]
