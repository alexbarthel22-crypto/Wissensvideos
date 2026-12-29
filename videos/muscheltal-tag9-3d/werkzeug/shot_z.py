exec(open(HIER+'/vorspann8.py').read())
himmel(hx('#8fb8e8'),hx('#cfe0f2'),hx('#f3efe6'),.7,-2.6,(1,.95,.88),3.2,stren=.8);g=G();g.box((0,0,.9),(60,60,.2),'matte','#d8d2c6',0);ob(g.mesh('bo'))
L_=[bewohner(k) for k in VERMISST[int(os.environ.get('AB','0')):][:5]] if os.environ.get('AB') else [bewohner(k) for k in(['l4n4.2202','lucia.krschbr','minuscha99','ilvana.esn45','wilma.bchmn','_bxsti7'] if os.environ.get('GR') else VERMISST)]
def f(i,t):
    for q,J in enumerate(L_):steh(J,i,t,((q%5-2)*.66,-.5*(q%2),1.) if q<5 else ((q%5-2)*.92,-2.2,1.),0,s=J['gr']*.95);mund(J,i,t,lach=.6)
runde(f);co_=1 if os.environ.get('NAH') else 0
fahrt(lambda u:((0,-5.6,2.1),(0,0,1.75)),30)
