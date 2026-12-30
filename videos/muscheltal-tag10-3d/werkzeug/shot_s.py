exec(open(HIER+'/vorspann8.py').read())
EXPO=.18;fest(16,bogen_=False);Y0=FY+.9;GZ=hoehe(0,Y0+1.);R10=[['ann4.lg','ju1e_smt'],['seyit.koyuncu7','emma_nagel10','priv.greto.2','elikk.xxn'],['mimposible','m_hmb1307','emma_lou117','just.elina57']];YR=[Y0+2.2,Y0+1.1,Y0];ZR_=[GZ,GZ+1.30,GZ+2.95]
g=G()
for q in(1,2):
    g.box((0,YR[q]-.10,(ZR_[q]+GZ-.6)/2),(6.0,1.25,ZR_[q]-GZ+.6),'wood','#b07a45',.04);g.tube([(-3.0,YR[q]+.54,ZR_[q]-.02),(3.0,YR[q]+.54,ZR_[q]-.02)],.045,'gold','#ffc64a',8);[g.box((-2.8+.7*k,YR[q]+.535,ZR_[q]-.52),(.62,.03,.86),'wood','#c99358',.02) for k in range(9)]
ob(g.mesh('buehne'));O=[]
for q,R_ in enumerate(R10):
    m=len(R_)
    for k,nm in enumerate(R_):O.append((bewohner(nm),(-(k-(m-1)/2)*(2.7,1.42,1.36)[q],YR[q],ZR_[q]),q*3+k))
lichterkette((-4.2,Y0-1.,GZ+6.6),(4.2,Y0-1.,GZ+6.6),.8,17);lichterkette((-4.2,Y0+2.6,GZ+5.5),(4.2,Y0+2.6,GZ+5.5),.7,17)
licht((-2.6,Y0+6.,GZ+4.4),420,(1.,.88,.74),1.1);licht((2.8,Y0+5.6,GZ+3.4),300,(.86,.84,1.),1.1);J=cappy(dicht=1.5);partyhut(J['head']);YC=Y0+3.35;HOOK.append(konfetti((0,Y0+2.,GZ),(7,6.,6.6),190,5,1.2))
FW=[(-4.5,.02,3.2,'#ff4fa0','#fff2b8'),(5.0,.30,3.0,'#3fc0ff','#e8fbff'),(0.,.62,4.3,'#ffb52e','#fff6c8'),(-6.4,1.15,2.8,'#a070ff','#f0e4ff'),(5.8,1.5,3.2,'#ff6a5a','#ffe9c0'),(-1.2,2.0,4.0,'#ff4fa0','#fff2b8'),(6.6,2.45,2.8,'#6bff9a','#eafff0'),(-5.6,2.7,3.3,'#3fc0ff','#e8fbff'),(1.4,3.1,4.2,'#ffb52e','#fff6c8'),(-6,3.5,2.8,'#ff6a5a','#ffe9c0')]
for x,t0,R_,a,b in FW:
    if t0<n/FPS:muschelrakete((x,Y0-16,GZ+11.5+(.8 if abs(x)<2 else -1.6)),t0,R_,a,b,1.7)
def f(i,t):
    e=1.;tz=t+(2.2 if SHOT=='s2' else 0)
    for Z,(x,y,z),q in O:
        v=q%4;tk=tz*2.2+q*.31
        if v in(0,2):tanz9(Z,i,tz,(x,y,z),PI_+.08*x,tk,1.,.16,0)
        else:w=math.sin(tz*9+q);h=.10*abs(math.sin(tz*6.9+q));steh(Z,i,tz,(x,y,z),PI_+.08*x+.10*math.sin(tz*4+q),(-.05,.08*math.sin(tz*4+q),0),0,Z['gr'],h,(-2.6-.15*w,.25,0,-.45),(-2.35,.35+.25*w,0,.30+.18*w),(-.1,.2),(-.05,.15),boden=h<.02)
        mund(Z,i,tz,trocken=False,lach=1.,ruf=.75*(.6+.4*math.sin(tz*8+q)))
    h=.16*abs(math.sin(tz*6.9));cap(J,i,tz,(0,YC,hoehe(0,YC)),PI_+.18*math.sin(tz*2.3),maul=.7+.3*math.sin(tz*7),kopf=(-.06,.08*math.sin(tz*3),.28*math.sin(tz*2.8)),braue=1.,ohr=1.6,hop=h,sq=.06*max(0,math.cos(tz*13.8)));key(J['mand'],i,T(0,0,-90,s=.001))
runde(f)
if SHOT=='s1':fahrt(lambda u:(lambda t:((.0,Y0+7.2+3.0*S_(-.1,.9,t),GZ+2.2+.5*S_(0,.9,t)),(0,Y0,GZ+2.6+.75*S_(0,.9,t))))(u*(n-1)/FPS),24)
else:fahrt(lambda u:((2.1-4.2*u,Y0+9.6-.6*u,GZ+1.9),(0,Y0,GZ+3.2)),24)
