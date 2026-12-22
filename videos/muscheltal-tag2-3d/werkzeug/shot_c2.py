exec(open(HIER+'/gemein.py').read());EXPO=.25
himmel(hx('#4a4fa8'),hx('#ff8a78'),hx('#ffbe66'),.12,.55,(1.,.58,.28),4.4,size=.014,stren=1.,glow=(1.,.58,.25),cl=(1.35,.78,.55),cl2=(.5,.34,.55),clouds=.45,ge=1.4)
insel();meer(.85);CX,CY=0,-116.;CZ=1.0;o=cocobay(FT);o.matrix_basis=T(CX,CY,CZ);dorf(keep=lambda x,y:abs(x)<60 and -104<y<-70)
PM=palm(8,2)
for x,y,r_,s in((-6.4,-.8,.3,1.),(6.6,-.4,2.8,1.05),(-9.5,3,1.2,1.2),(10,3,2.,1.2)):ob(PM,T(CX+x,CY+y,hoehe(CX+x,CY+y)-.1,0,0,r_,s))
FA,FL=fackel(),flamme()
for x in(-5.3,5.3,-3.2,3.2):
    z=hoehe(x,CY-4.4);ob(FA,T(x,CY-4.4,z));q=ob(FL);l=licht((x,CY-4.5,z+2.4),70,(1.,.5,.18),.2);runde(lambda i,t,q=q,x=x,z=z:key(q,i,T(x,CY-4.4,z+2.05,.1*math.sin(t*9+x),.1*math.sin(t*7+x),t*3,(1+.1*math.sin(t*17+x),1,1+.22*math.sin(t*13+x)))))
for k,(c,d) in enumerate((('#ff5d9f','#fff'),('#3fb5e0','#fff'),('#ffd23f','#fff'))):x=-4.7-k*.75;ob(surf(c,d),T(x,CY-2.6+.1*k,hoehe(x,CY-2.6)-.1,-.12,.05*(k-1)))
B=human(None,'#e8b48a','#2b1710','#ff7a4a','#5a3f2a',long=True);m=mund(B);g=G();g.lathe([(.05,0),(.085,.24),(.075,.27),(.05,.34),(.025,.36)],'gold','#e6e9f0',18);SH=ob(g.mesh('shaker'))
for p,x in((0,-2.0),(4,2.2)):J=human(None,PAL[p][0],PAL[p][1],'#ff7a4a','#3b4a5a',long=p==0);runde(lambda i,t,J=J,x=x:jubel(J,i,t,(CX+x,CY+.15,CZ+.48),.1,x,.07,5.,arme=1))
def f(i,t):
    a=sm(.0,.4,t);w=1.42+.16*math.sin(t*19);key(B['root'],i,T(CX+.1,CY-.05,CZ+.50+.07*abs(math.sin(t*5.6)),0,0,.12*math.sin(t*2.8)));key(B['armL'],i,T(-.185,0,1.05,-w,0,.36));key(B['armR'],i,T(.185,0,1.05,-w,0,-.36));key(B['head'],i,T(0,0,1.2,-.05,.12*math.sin(t*5.6)));key(B['body'],i,T(0,0,0,0,.05*math.sin(t*5.6),0))
    bpy.context.view_layer.update();p=B['body'].matrix_world@Vector((0,-.44*math.sin(w)-.02,1.02-.44*math.cos(w)));key(SH,i,T(p.x,p.y,p.z-.12,.5*math.sin(t*19),.35))
runde(f)
for p,x,ph in((5,-2.4,0),(2,2.4,1)):J=human(None,*PAL[p],long=p==2);runde(lambda i,t,J=J,x=x,ph=ph:(jubel(J,i,t,(CX+x,CY-2.6,CZ+.05),math.pi-.3*x/2.4,ph,.12,5.6)))
CA=pelztier('hund','sitz',.5,None,0,9);runde(lambda i,t:leben(CA,i,t,(CX-1.15,CY-2.75,CZ-.0),.2,0,1.05,0,0,.12*math.sin(t*3)));PI=pelztier('pinguin','steh',.5,None,0,19);runde(lambda i,t:leben(PI,i,t,(CX+1.0,CY-2.9,CZ-.0),-.2,0,1.05,.08))
licht((CX,CY-.6,CZ+2.7),150,(1.,.72,.42),.5);licht((CX,CY-5.5,3.4),240,(1.,.78,.6),1.2)
fahrt(lambda u:(catm([(3.2,CY-11.5,3.0),(1.6,CY-9.,2.7),(.4,CY-6.3,2.55),(.1,CY-5.3,2.6)],sm(0,1,u)),catm([(0,CY,4.6),(0,CY,4.2),(.05,CY,3.4),(.08,CY,2.95)],sm(0,1,u))),24,dof=(5.6,lambda t:11.6-6.4*sm(0,3.7,t)))
