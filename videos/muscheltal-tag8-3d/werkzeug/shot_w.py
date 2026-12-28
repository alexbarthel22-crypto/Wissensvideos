exec(open(HIER+'/shot_d.py').read())
if SHOT=='w1':    # Story: Señor Smash als Schatten vorm Mond, vorne lugt Cappy hinter dem Blumenkübel hervor
    nacht();gelaende(huetten=False);PC=tennisplatz(2,schrift_=False);mond((2,TYM-150,43),33,1.6)
    X=smash();SY=TYM-3.2;licht((.3,SY-6.,4.8),1500,(.60,.72,1.),1.6);licht((-6,TYM+2,5.),150,(.45,.55,1.),1.);nebel(34,(-11,11,-16,-4.4),(-.2,.8),3.0,.40,5,.8)
    CX,CY=-.92,TYM+4.6;J=cappy(frucht=True,dicht=1.35);licht((CX+1.6,CY+2.6,3.1),150,(1.,.80,.52),.6);licht((CX-.7,CY-1.5,2.7),170,(1.,.70,.30),.5)
    g=G();g.lathe([(.001,0),(.36,0),(.50,.50),(.55,.50),(.55,.60),(.46,.60),(.001,.54)],'shell','#ff8f5a',40);ob(g.mesh('kuebel'),T(CX-.10,CY+1.05,1.05,s=.78))
    for q,(dx,dy,s_) in enumerate(((0,0,.50),(.22,.10,.38),(-.25,.05,.42))):ob(bush(1+q),T(CX-.10+dx*.8,CY+1.05+dy*.8,1.46,0,0,q*1.7,s_*.72))
    BL=[ob(tennisball(.10)) for _ in range(3)];bpy.context.view_layer.update()
    [key(o,0,T(x,TYM+y,grund(x,TYM+y,BL)+.099,q,q*2.,q)) for q,(o,(x,y)) in enumerate(zip(BL,((1.1,3.6),(-.1,2.2),(1.7,1.6))))]
    def f(i,t):
        steh(X,i,t,(.42,SY,1.05),math.pi-.25,(.05,0,.10),0,2.55,0,(-.15,.55,0,-.42),(-.55,2.05,0,.55),(-.16,.10),(.16,.10));smashlebt(X,i,t,.85)
        cap(J,i,t,(CX,CY,1.05),math.pi-.12,maul=.55,kopf=(-.04,.12,-.12),braue=.9,ohr=.6,blinz=False)
    runde(f);fahrt(lambda u:((0,TYM+9.3,2.12),(0,SY,2.05)),27)
