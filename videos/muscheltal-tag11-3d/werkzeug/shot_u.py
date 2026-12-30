exec(open(HIER+'/vorspann8.py').read())
# u1: Die Uhr bleibt auf 23:59 stehen, zuckt mit den Schultern und geht in Rente
EXPO=.32;nachtstrand();J=cappy11(dicht=1.5);U=uhr();U['root'].parent=WU;licht3((-2.4,-4.8,3.4),240,(1.,.84,.64),.9);licht3((2.6,-3.6,3.0),150,(.72,.80,1.),.9);TM=WO('U1','mitternacht')-.05;TO=[x['start'] for x in LI['U1']['words'] if x['display']=='Ohne'][1]-C_-.10;TG=TO+1.05
HOOK.append(funken(L3(.75,-.6,2.4),40,3,'#ffe28a',1.1,TM,.7,1.,.030))
def f(i,t):
    zi=.05*math.sin(t*38)*(1-S_(TM-.08,TM,t));v=S_(TG,TG+2.6,t);ge=t>TG;x=.66+1.05*max(0,t-TG);a=zw(.0,PI_/2,S_(TG-.15,TG+.12,t));b=S_(TM+.05,TM+.25,t)*(1-S_(TO-.1,TO+.1,t));hu=S_(TO,TO+.12,t)
    uhr_an(U,i,t,(x,.15,0),a,(t-TG)*9 if ge else None,.18+.35*S_(TO,TO+.2,t)*(1-hu*.5),((-.7*(1-S_(TG-.3,TG,t))),0),zi,1.75*b,.0+.55*b,hu*(1+.5*math.exp(-max(0,t-TO-.12)*8)*math.sin(max(0,t-TO-.12)*25)),0,.06*abs(math.sin(t*19))*(1-S_(TM-.08,TM,t)))
    key(U['kof'],i,T(-.14,-.06,-.52,0,0,-a,max(.001,S_(TO+.15,TO+.3,t)*1.25)))
    ku=S_(TG+.1,TG+.9,t)*(1-S_(TG+1.6,TG+1.85,t));cap(J,i,t,(-.88,.05,0),.12+.0*ku,maul=spr('U1',t)*.8,kopf=(-.05,.06*math.sin(t*1.6),.42*S_(TM-.1,TM+.1,t)*(1-S_(TO-.1,TO+.1,t))*0+.60*ku),lid=.34,braue=.25+.4*ku,ohr=.6,blick=(.5*ku,0))
runde(f);kam(lambda t:((-.05,-4.9+.35*S_(0,3,t),1.62),(-.02,0,1.52)),25)
