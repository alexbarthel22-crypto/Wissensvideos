exec(open(HIER+'/vorspann8.py').read())
# d1: ein Stück Mond plumpst in den Tee; d2: das goldene Abzeichen SILVESTER steigt heraus
EXPO=.32;nachtstrand();J=cappy11(dicht=1.7);AB=abzeichen();AB.parent=WU;licht3((-2.3,-4.6,3.4),230,(1.,.84,.64),.8);licht3((2.4,-3.4,2.6),120,(.70,.78,1.),.8);GL=licht3((0,-1.6,1.6),0,(1.,.78,.32),.4)
if SHOT=='d1':
    TI_,TA=teetisch(WU,T(.50,-.42,hl(.5,-.4),s=.80));DA=lambda i,t:0;TP_=WO('E1','oh')-.02;ST=mondkugel(.115,False,3.);TE=WO('E1','erfolg')-.12;TO=L3(.50,-.42,.70);HOOK.append(funken(TO,90,4,'#ffb76a',.9,TP_,.9,5.,.030));HOOK.append(funken(TO,40,6,'#fff0d0',.6,TP_+.02,.8,5.,.022));HOOK.append(funken(TO,80,8,'#ffe28a',1.0,TE,1.2,.6,.022))
    def f(i,t):
        w=TP_-t;key(ST,i,W3@T(.50+.5*max(0,w),-.42-.3*max(0,w),.66+30*w*w*.55+4.6*w,t*9) if w>0 else T(0,0,-90,s=.001));u=S_(TE,TE+.55,t);key(TI_,i,T(.50,-.42,hl(.5,-.4)+.030*math.exp(-max(0,-w)*9)*abs(math.sin(w*30))*(w<0),s=.80))
        key(AB,i,T(.42,-.55,.66+.82*u+.02*math.sin(t*5),0,0,6.28*(1-u)**2*1.5,max(.001,0.33*u)));GL.data.energy=26*u;GL.data.keyframe_insert('energy',frame=i);sh=S_(TP_-.02,TP_+.04,t);cap(J,i,t,(-.36,.12+.03*sh,0),0,maul=max(spr('E1',t)*.9,.7*sh*(1-S_(TP_+.12,TP_+.25,t))),kopf=(.10-.12*sh+.10*u*0,.10*S_(TP_+.3,TP_+.6,t)*(1-u),0),lid=.25*(1-sh),braue=.2+.7*sh,ohr=.4+1.2*sh,blick=(.5,-.6),blinz=False);DA(i,t)
    runde(f);kam(lambda t:((.10,-3.2,1.50),(.10,-.2,1.28)),27)
if SHOT=='d2':
    T0=WO('E1','silvester')-.04;TH=WO('E1','heute')-.04;TL=WO('E1','einloggen');nur=[muschelrakete(L3(x,38,z),t0,r_,c1,c2,1.9) for x,z,t0,r_,c1,c2 in((-6.5,20,.10,3.4,'#ff4fa0','#fff2b8'),(6.8,22,.45,3.4,'#3fc0ff','#e8fbff'),(-5.5,25,1.5,3.2,'#ffc21f','#fff2b8'),(6.2,19,2.3,3.4,'#b06aff','#ffe8ff'),(-6.6,20,3.1,3.4,'#4fe08a','#f4ffe0'))]
    HOOK.append(funken(L3(0,-1.0,2.4),130,5,'#ffe28a',2.3,T0,1.6,.8,.040));HOOK.append(funken(L3(0,-1.0,2.4),110,8,'#ff8ad0',2.4,TH,1.5,.8,.040))
    def f(i,t):
        w=t-T0;k=min(1,max(0,(w+.12)/.22));bo=1+.28*math.exp(-max(0,w-.10)*7)*math.cos(max(0,w-.1)*20)*(w>.10);h=t-TH;b2=.16*math.exp(-max(0,h)*7)*math.cos(max(0,h)*20)*(h>0);key(AB,i,T(0,-.8,2.42+.04*math.sin(t*2.4),.06*math.sin(t*2),0,.22*math.sin(t*1.7)+6.28*(1-k),max(.001,.80*k*bo*(1+b2))));GL.data.energy=70+90*math.exp(-abs(h)*5);GL.data.keyframe_insert('energy',frame=i);key(GL,i,T(*L3(0,-2.1,1.9)))
        cap(J,i,t,(0,.0,0),0,maul=max(spr('E1',t),.25),kopf=(-.16+.10*S_(TL-.1,TL+.1,t),.08*math.sin(t*3),.12*math.sin(t*2.2)),braue=.9,ohr=1.5,blick=(0,.7*(1-S_(TL-.1,TL+.1,t))),hop=.10*abs(math.sin((t-TH)*8))*S_(TH-.02,TH+.02,t)*(1-S_(TL-.1,TL,t)))
    runde(f);kam(lambda t:((.12*math.sin(t*.7),-4.7+.35*S_(0,4,t),1.60),(0,-.6,1.86)),25)
