exec(open(HIER+'/gemein3.py').read());KOKOS[0]=True
tag(-2.4,.55,4.9);insel();meer();kplatz();dorf(keep=lambda x,y:y<30 and abs(x)<95,H=[kokoshuette(k) for k in(1,2,3)]);RR=random.Random(5)
S_=ob(scooter('#ff4f86'));J=human(None,'#f0b98d','#3a2214','#3fb5f0','#f2e6cf',wer='m1');B_=human(None,'#f3c4a0','#6b3518','#ff8c42','#3a78c2',long=True,wer='f1');S2=ob(scooter('#24c08a'));D=pelztier('hund','steh',.45,None,0,3)
def f(i,t):
    y=-104+9.2*t
    for S__,Q,x,dy,ph in((S_,J,-.75,0,0),(S2,B_,.75,-1.3,1.7)):
        w=.10*math.sin(t*2.6+ph);x+=w*3;key(S__,i,T(x,y+dy,1,0,.07*math.cos(t*2.6+ph),math.pi+w));key(Q['root'],i,T(x,y+dy-.18,1.16,0,.07*math.cos(t*2.6+ph),math.pi+w));win=sm(.9,1.2,t)*(ph>0);key(Q['armL'],i,T(-.185,0,1.05,-1.2-1.5*win));key(Q['armR'],i,T(.185,0,1.05,-1.2));key(Q['legL'],i,T(-.09,0,.62,.12));key(Q['legR'],i,T(.09,0,.62,-.12));key(Q['head'],i,T(0,0,1.2,-.05,0,.35*math.sin(t*2+ph)));mimik(Q['F'],i,t,dict(auf=.8),1.,1.)
runde(f);runde(lambda i,t:lauf(D,i,t,(1.75,-103+9.2*t,1),math.pi,12.))
for k in range(16):
    s=1 if k%2 else -1;x,y=s*RR.uniform(2.3,3.2),-97+k*3.6;Q=fern(*PAL[k%10],long=k%3==0,hat=k%4==0);ph=RR.random()*6;runde(lambda i,t,Q=Q,x=x,y=y,ph=ph,s=s:jubel(Q,i,t,(x,y,1),-s*1.1,ph,.16,4.8))
for k in range(7):
    b=ob(BALL[0] if 'BALL' in globals() else None) if 0 else None
HOOK.append(konfetti((0,-75,2),(24,60,14),500,6,1.4))
fahrt(lambda u:((.6-1.4*u,-109.4+9.2*u*(n-1)/FPS,3.0+.5*u),(0,-101+9.2*u*(n-1)/FPS,2.3)),23)
