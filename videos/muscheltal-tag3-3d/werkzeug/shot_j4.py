exec(open(HIER+'/gemein3.py').read());KOKOS[0]=True
tag(-2.35,.55,4.8);insel();meer();kplatz();dorf(keep=lambda x,y:y<-50 and abs(x)<62 and y>-94,H=[kokoshuette(k) for k in(1,2)]);RR=random.Random(12);Y=-100.;NM=['sophiab3ar','viviana.scotti','anna.novacek','mia.christ27'];CO=['Ich will ins Café!','Ich bin dabei!','Nimm mich!','Trainer? ICH!']
for k in range(26):
    vo=k<4;x,y=((-1.15,Y-.25),(1.1,Y-.1),(-.02,Y+.75),(.0,Y-1.05))[k] if vo else (RR.uniform(-1,1)*(2.4+(k*.18)),Y+1.6+k*.33);J=(human if k<7 else (lambda _,*a,**q:fern(*a,**q)))(None,*PAL[(k*3+(0,2,5,8)[k%4])%10],long=(k in(0,1,2) or k%3==0),hat=k%6==5);ph=RR.random()*6
    runde(lambda i,t,J=J,x=x,y=y,ph=ph,k=k,vo=vo:(an(J,i,t,(x,y,1),-.15*x,L=(-.3-.2*math.sin(t*6+ph),0,0),R_=(-.3-2.55*sm(.1+.12*(k%4),.35+.12*(k%4),t)+.18*math.sin(t*11+ph),0,.12),kopf=(-.08,.08*math.sin(t*4+ph),0),hop=.17*abs(math.sin(t*5.5+ph))),k<7 and mimik(J['F'],i,t,redet(t,ph),1.,1.,(0,.05),.014)))
HOOK.append(konfetti((0,Y,2),(10,8,8),260,3,1.3))
fahrt(lambda u:(lerp((.35,Y-5.6,2.75),(-.15,Y-4.7,2.6),u),(0,Y,2.55)),29,dof=(5.6,4.9))
