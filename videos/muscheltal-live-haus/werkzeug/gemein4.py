exec(open(HIER+'/gemein3.py').read());KOKOS[0]=True
NEU=['melanie.goller','miguelminibi','lilumiro7','leon.zeta1','bastifn6','just_zocker92','judithpastor92','sofie9668','leonard.ailbouni','matthias.fritz18']   # eingezogen am 23.12.
HT=[kokoshuette(k,True) for k in(1,2,3)]
def lande(x,y,t0,k,s=1.,h=15,d=.40,st=12,rz=0.):
    fall(ob(HT[k%3][0]),T(x,y,1,0,0,rz,s),t0,h,d,.09);fall(ob(HT[k%3][1]),T(x,y,1,0,0,rz,s),t0,h+.8,d+.07,.12,.5);staub(x,y,t0+d-.02,st)
def beben(t,ST,a=.10):
    """Kamerawackeln bei jedem Einschlag"""
    v=Vector((0,0,0))
    for q,s in enumerate(ST):
        w=t-s
        if 0<=w<.6:e=a*math.exp(-w*8);v+=Vector((e*math.sin(w*70+q),0,e*math.cos(w*62+q)))
    return v
def weich(P,u):return catm(P,max(0,min(1,u)))
def wiese(cx,cy,seed=4,m=26):
    TT=[tuft(k,300,1.1,.24) for k in(1,2)];rr=random.Random(seed);[ob(TT[q%2],T(cx+rr.uniform(-6,6),cy-rr.uniform(0,3.8),.99,0,0,q)) for q in range(m)]
def zw(a,b,u):return a+(b-a)*u
