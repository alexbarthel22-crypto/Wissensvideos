"""Untertitel, LIVE-Schild, Pfeil und Herzen -> index.html (HyperFrames)"""
import sys,os,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from regie import *
D=T['duration'];H='';J=[];G=[]
def gr(l,*n):
    W=LI[l]['words'];i=0
    for k in n:G.append((l,W[i:i+k]));i+=k
    assert i==len(W),(l,len(W))
gr('L1',4,4,2);gr('L2',4,2);gr('L3',3,5);gr('L4',4,2);gr('L5',1,3,2);gr('L6',1,1,1,1);gr('L7',3,2)
KEY={'live':'r','live-insel!':'y','rein!':'y','rechts':'y','profilbild':'r','profilbild,':'r','rechts,':'y','tippen!':'y','melone?':'g','egal!':'w','dich!':'y'}
for k,(l,c) in enumerate(G):
    a=0 if k==0 else c[0]['start']-.04;e=min(c[-1]['end']+.5,G[k+1][1][0]['start']-.04 if k+1<len(G) else D)
    gross=' gr' if l=='L6' else '';H+=f'<div class="ut{gross}" id="u{k}">'+' '.join(f'<span id="u{k}w{i}" class="{KEY.get(w["display"].lower(),"w")}">{w["display"]}</span>' for i,w in enumerate(c))+'</div>\n'
    J.append(f'tl.set("#u{k}",{{opacity:1}},{a:.3f});'+(f'tl.set("#u{k}",{{opacity:0}},{e:.3f});' if k+1<len(G) else ''))
    for i,w in enumerate(c):
        if k==0:J.append(f'tl.fromTo("#u{k}w{i}",{{scale:1}},{{scale:1.14,duration:.09,yoyo:true,repeat:1}},{max(0,w["start"]):.3f});')
        else:J.append(f'tl.fromTo("#u{k}w{i}",{{opacity:0,scale:{1.6 if gross else 1.3}}},{{opacity:1,scale:1,duration:.22,ease:"back.out(2.2)",immediateRender:true}},{w["start"]-.04:.3f});')
AR='<svg viewBox="0 0 240 150"><path d="M14 52h118V14l94 61-94 61V98H14z" fill="#ffd23f" stroke="#fff" stroke-width="12" stroke-linejoin="round"/></svg>'
def pfeil(i,a,e,top):
    global H;H+=f'<div class="pf" id="{i}" style="top:{top}px">{AR}</div>\n'
    J.append(f'tl.fromTo("#{i}",{{opacity:0,x:-160,scale:.6}},{{opacity:1,x:0,scale:1,duration:.3,ease:"back.out(2)"}},{a:.3f});');q=a+.32
    while q+.36<e:J.append(f'tl.to("#{i}",{{x:34,duration:.18,ease:"power2.out",yoyo:true,repeat:1}},{q:.3f});');q+=.40
    J.append(f'tl.set("#{i}",{{opacity:0}},{e:.3f});')
pfeil('p1',WO('L4','rechts')-.03,S4,900);pfeil('p2',WO('L6','rechts')-.03,S6,900);pfeil('p3',WO('L7','auf'),D+1,900)
r=random.Random(2)
for k in range(12):
    x=r.randint(150,800);H+=f'<svg class="hz" id="h{k}" style="left:{x}px;width:{r.randint(56,96)}px" viewBox="0 0 24 22"><path d="M12 21C5 15 1 11 1 6.5 1 3 3.7 1 6.5 1 9 1 11 2.500 12 4.500 13 2.500 15 1 17.500 1 20.300 1 23 3 23 6.500 23 11 19 15 12 21z" fill="{r.choice(["#ff3d6e","#ff7fa8","#ffd23f"])}" stroke="#fff" stroke-width="1.6"/></svg>\n'
    a=WO('L7','dich')+r.random()*.75;J.append(f'tl.fromTo("#h{k}",{{opacity:0,y:0,scale:.3}},{{opacity:1,scale:1,duration:.15}},{a:.3f});tl.to("#h{k}",{{y:{-r.randint(420,800)},x:{r.randint(-60,60)},duration:1.3,ease:"power1.out"}},{a:.3f});tl.to("#h{k}",{{opacity:0,duration:.3}},{a+.95:.3f});')
html=f'''<!doctype html>
<html lang="de" data-resolution="portrait"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><script src="assets/vendor/gsap.min.js"></script><style>
@font-face{{font-family:"Lilita One";src:url("assets/fonts/LilitaOne-Regular.woff2") format("woff2")}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;background:#7cc0f2}}#root{{position:relative;width:1080px;height:1920px;font-family:"Lilita One",sans-serif}}
.sch{{position:absolute;left:0;right:0;top:226px;margin:0 auto;width:fit-content;height:76px;display:flex;align-items:center;gap:18px;padding:0 34px 0 10px;border-radius:99px;background:rgba(20,12,46,.82);color:#fff;font-size:36px;line-height:1;white-space:nowrap}}
.sch b{{height:56px;padding:0 24px 0 20px;border-radius:99px;background:#ff2d55;font-weight:400;font-size:38px;line-height:1;display:flex;align-items:center;gap:12px}}.sch i{{width:20px;height:20px;border-radius:50%;background:#fff}}
.ut{{position:absolute;left:80px;right:80px;top:326px;height:250px;display:flex;flex-wrap:wrap;gap:0 24px;align-content:center;justify-content:center;text-align:center;font-size:106px;line-height:1.1;color:#fff;-webkit-text-stroke:18px #1c0f45;paint-order:stroke fill;filter:drop-shadow(0 8px 0 rgba(20,10,50,.35));opacity:0}}
.ut.gr{{font-size:150px}}.ut span{{display:inline-block}}.r{{color:#ff6f93}}.y{{color:#ffd84a}}.g{{color:#8df06a}}
.pf{{position:absolute;left:688px;width:230px;opacity:0;filter:drop-shadow(0 10px 14px rgba(20,10,50,.45))}}.pf svg{{display:block;width:100%}}
.hz{{position:absolute;top:1180px;opacity:0;filter:drop-shadow(0 6px 8px rgba(40,10,40,.3))}}
</style></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
<video id="bgvid" class="clip" src="assets/bg.mp4" data-start="0" data-duration="{D}" data-track-index="0" muted playsinline style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover"></video>
<div id="ueber" class="clip" data-start="0" data-duration="{D}" data-track-index="1" style="position:absolute;inset:0">
<div class="sch"><b><i id="pkt"></i>LIVE</b>Cappy · KI-Figur</div>
{H}</div>
<audio id="ton" class="clip" src="assets/ton.wav" data-start="0" data-duration="{D}" data-track-index="9" data-volume="1"></audio></div>
<script>window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}});
tl.to("#pkt",{{opacity:.15,duration:.45,yoyo:true,repeat:{int(D/.45)-1}}},0);
{chr(10).join(J)}
window.__timelines["main"]=tl;</script></body></html>'''
open('index.html','w').write(html);print(len(G),'Gruppen')
