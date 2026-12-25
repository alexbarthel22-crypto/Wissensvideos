# Echte Knie und Ellbogen: weiches Beugen der einteiligen Arme/Beine über Haken mit Gewichten; Sprint und Sturz mit richtiger Ballistik
def beuge(J):pass   # Knie und Ellbogen stecken jetzt im Skelett (mensch3d.py)
def glied(J,i,nm,hx_,kn,ry=0.,rz=0.):
    """nm legL/legR/armL/armR; hx_ Schwung (negativ = nach vorn), kn Beugung >=0 (Knie nach hinten, Ellbogen nach vorn)"""
    s=-1 if nm[-1]=='L' else 1;b=nm[0]=='l';key(J[nm],i,T(s*(.09 if b else .185),0,.62 if b else 1.05,hx_,ry,rz));e,x0,z=J['k_'+nm];key(e,i,T(x0,0,z,kn if b else -kn))
    if b:w=hx_+kn;key(J['fu'+nm[-1]],i,T(0,0,-.265,-w*sm(1.05,.75,abs(w))))
def beinhoehe(h,k):return .30*math.cos(h)+.265*math.cos(h+k)+.055
def sprint(J,i,ph,p,a,panik=1.,tief=.0,blick=(0,0,0)):
    """ein Doppelschritt = 2*pi; Flugphasen, Kniehub, Ellbogen angewinkelt, Oberkörper vor"""
    for nm,q in(('legL',0.),('legR',math.pi)):
        f=ph+q;h=-.28-.80*math.sin(f);k=.28+1.45*max(0,math.cos(f+.25))**1.3;glied(J,i,nm,h,k)
        g=ph+q+math.pi;glied(J,i,'arm'+nm[-1],-.15-.95*math.sin(g),1.45+.35*math.sin(g),0.,(-1 if nm[-1]=='L' else 1)*-.10)
    z=.055+.095*abs(math.sin(ph+.5))-tief;sw=math.sin(ph)
    key(J['root'],i,T(p[0]+.025*sw,p[1],p[2]+z,0,.035*sw,a));key(J['body'],i,T(0,0,0,.24,.0,.20*sw));key(J['head'],i,T(0,0,1.2,-.20+blick[0]+.03*math.cos(2*ph),blick[1],blick[2]-.16*sw))
def wurf(J,i,M,hocke,arme):
    """freier Flug/Rolle: M = Lage im Raum um die Hüfte, hocke 0..1 = eingerollt, arme (Schulter, Ellbogen)"""
    key(J['root'],i,M@T(0,0,-.62));key(J['body'],i,T(0,0,.0,.0+.35*hocke));key(J['head'],i,T(0,0,1.2,.25*hocke-.25*(1-hocke)))
