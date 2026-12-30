"""Gemeinsames für die Tag-2-Einstellungen"""
PAL=[('#f0b98d','#5a2f18','#ff4f86','#3a78c2'),('#c98a5c','#1c120d','#22b0a4','#f2e6cf'),('#f5c9a3','#f2cf72','#ffd23f','#c84f6b'),('#e8ab7c','#2b1a10','#6f58d9','#3b4a5a'),('#8a5a3a','#140d0a','#ff8c42','#2f4f8a'),('#f3c4a0','#b5502a','#3fb5f0','#f2e6cf'),('#d9a06e','#3a2214','#7ad04f','#5a3f8a')]
def tag(az=-2.35,el=.55,e=5.):return himmel(hx('#2473cc'),hx('#7cc0f2'),hx('#ffe2b8'),el,az,(1.,.83,.60),e,stren=.92,glow=(1.,.85,.6),cl=(1.25,1.18,1.1),cl2=(.62,.70,.86),clouds=.5)
SAM=('#f3c9a8','#f4f4f6','#24242c','#3a3f4a')
BX,BY=16,-67.5
def lichtung(x,y):return abs(x)<70 and y<-44 and not(abs(x-BX)<15 and abs(y-BY)<13) and not(abs(x-BX)<15 and y<BY)
def runde(fn):
    for i in range(-1,n+1):fn(i,i/FPS)
