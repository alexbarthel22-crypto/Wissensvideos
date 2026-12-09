#!/usr/bin/env python3
"""Such-Challenge „3 Namen, 30 Sekunden“: scenes/s01.html + sfx aus timings.json. Aufruf im Projektordner: python3 werkzeug/szene.py"""
import json
from pathlib import Path
P=Path(__file__).resolve().parent.parent
exec((P/'werkzeug/css_line.py').read_text())
S=json.loads((P/'script.json').read_text());C=S['challenge']
T=json.loads((P/'assets/voice/timings.json').read_text());L={l['id']:l for l in T['lines']}
st=lambda i:round(L[i]['start'],3);en=lambda i:round(L[i]['end'],3)
def w(lid,word):
    r=[x['start'] for x in L[lid]['words'] if x['display'].lower().startswith(word)]
    return round(r[0] if r else L[lid]['start'],3)
# Runden: [Bild ab, Timer ab, Timer Ende = Auflösung]
R=[[0,w('L1','los')+.3,st('L2')],[st('L3')-.25,round(en('L3')-.6,3),st('L4')],[st('L5')-.25,w('L5','sekunden')+.35,st('L6')]]
for r in R: r[1]=round(r[2]-round(r[2]-r[1]),3)   # ganze Sekunden
END=round(en('L8')+1.6,3)
D=dict(R=R,C=C,ends={i:en(i) for i in L},cta=st('L8'),hk=w('L1','los'),nu=w('L1','nur'),fi=w('L1','findet'),fo=st('L8'),fm=w('L8','folg'),fe=w('L8','ein!'),end=END)
imgs=''.join(f'<div id="s01-im{k}" class="im"><img src="{c["img"]}"><div class="ring" style="left:{c["x"]}px;top:{c["y"]}px;width:{c["w"]+30}px;height:{c.get("h",62)+16}px;margin-top:-{(c.get("h",62)+16)//2}px"></div></div>' for k,c in enumerate(C))
digs=''.join(f'<span id="s01-d{k}-{n}" class="dg">{n}</span>' for k,r in enumerate(R) for n in range(round(r[2]-r[1]),-1,-1))
html=r"""<template>
__CSS__
  <style>
    .im { position:absolute; inset:0; opacity:0; }
    .im img { position:absolute; inset:0; width:1080px; height:1920px; }
    .ring { position:absolute; height:62px; margin-top:-31px; transform:translateX(-50%); border:4px solid #fe2c55; border-radius:40px; box-shadow:0 0 0 2px #fff, 0 0 20px rgba(254,44,85,.9), inset 0 0 0 2px #fff; opacity:0; }
    .hud { position:absolute; left:60px; right:60px; top:250px; height:300px; border-radius:44px; background:rgba(14,12,34,.9); box-shadow:0 0 0 6px #ffe14a, 0 20px 50px rgba(0,0,0,.45); }
    .hud .rd { position:absolute; left:44px; top:30px; font:400 50px "Lilita One",sans-serif; color:#ffe14a; white-space:nowrap; }
    .hud .rd span { position:absolute; left:0; top:0; opacity:0; }
    .hud .fn { position:absolute; left:44px; top:100px; width:700px; height:110px; font:400 82px/110px "Lilita One",sans-serif; color:#fff; white-space:nowrap; }
    .hud .fn span { position:absolute; left:0; top:0; opacity:0; }
    .hud .tm { position:absolute; right:34px; top:34px; width:190px; height:190px; border-radius:50%; background:#fe2c55; box-shadow:0 0 0 7px #fff, 0 0 40px rgba(254,44,85,.7); }
    .dg { position:absolute; left:0; right:0; top:0; text-align:center; font:400 136px/186px "Lilita One",sans-serif; color:#fff; opacity:0; }
    .hud .tb { position:absolute; left:44px; right:260px; top:236px; height:30px; border-radius:15px; background:rgba(255,255,255,.18); overflow:hidden; }
    .hud .tb i { position:absolute; left:0; top:0; bottom:0; width:100%; border-radius:15px; background:linear-gradient(90deg,#fe2c55,#ffe14a); transform-origin:0 50%; }
    .ss { position:absolute; left:50%; top:600px; transform:translateX(-50%) rotate(2deg); white-space:nowrap; padding:18px 54px 24px 40px; border-radius:28px; background:rgba(8,12,36,.86); border:5px solid #3ff0ff; box-shadow:0 0 0 3px rgba(63,240,255,.25), 0 0 50px rgba(63,240,255,.75), inset 0 0 30px rgba(63,240,255,.25), 0 20px 50px rgba(0,0,0,.5); font:400 104px/1 "Lilita One",sans-serif; letter-spacing:.07em; color:#fff; text-shadow:0 0 18px rgba(63,240,255,.9); opacity:0; }
    .ss em { display:inline-block; font-style:normal; margin-right:18px; transform-origin:70% 70%; }
    .pc { position:absolute; left:110px; right:110px; top:860px; height:330px; border-radius:46px; background:linear-gradient(135deg,#ff2d6f 0%,#ff5a3c 55%,#ffb02e 100%); transform:rotate(-4deg); box-shadow:0 0 0 8px #fff, 0 0 80px rgba(255,70,90,.75), 0 26px 60px rgba(0,0,0,.5); overflow:visible; opacity:0; }
    .pc .nb { position:absolute; left:-26px; top:-46px; padding:8px 30px 14px; border-radius:22px; background:#ffe14a; color:#1a1030; font:400 70px "Lilita One",sans-serif; transform:rotate(-6deg); box-shadow:0 10px 24px rgba(0,0,0,.35); }
    .pc .big1 { position:absolute; left:0; right:0; top:14px; text-align:center; font:400 270px/1 "Lilita One",sans-serif; color:#fff; letter-spacing:-.02em; text-shadow:0 10px 0 rgba(120,0,40,.45), 0 0 40px rgba(255,255,255,.35); }
    .sub { position:absolute; left:50%; top:1235px; transform:translateX(-50%) rotate(-4deg); white-space:nowrap; padding:16px 44px 22px; border-radius:60px; background:#111; color:#fff; font:400 70px "Lilita One",sans-serif; box-shadow:0 0 0 5px #ffe14a, 0 16px 40px rgba(0,0,0,.45); opacity:0; }
    .sub b { color:#ffe14a; font-weight:400; }
    .ok { position:absolute; left:50%; top:1440px; transform:translateX(-50%); padding:16px 46px 22px; border-radius:60px; background:#22b35a; color:#fff; font:400 76px "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 0 0 8px #fff, 0 0 60px rgba(60,220,110,.7), 0 16px 40px rgba(0,0,0,.4); opacity:0; }
    .zt { position:absolute; left:50%; top:1440px; transform:translateX(-50%); padding:16px 46px 22px; border-radius:60px; background:#fe2c55; color:#fff; font:400 76px "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 0 0 8px #fff, 0 16px 40px rgba(0,0,0,.4); opacity:0; }
    .sc { position:absolute; left:60px; right:60px; top:760px; text-align:center; opacity:0; }
    .sc .q { font:400 104px/1.05 "Lilita One",sans-serif; color:#fff; text-shadow:0 6px 0 rgba(0,0,0,.3), 0 10px 34px rgba(0,0,0,.5); }
    .sc .row { margin-top:40px; display:flex; justify-content:center; gap:24px; }
    .sc .row span { width:190px; height:150px; border-radius:36px; background:#fff; color:#14305a; font:400 84px/150px "Lilita One",sans-serif; box-shadow:0 0 0 6px #ffe14a, 0 12px 30px rgba(0,0,0,.4); }
    .cta3 { position:absolute; left:80px; width:920px; top:1400px; height:150px; border-radius:44px; background:linear-gradient(135deg,#fe2c55,#ff7a45); color:#fff; font:400 52px/150px "Lilita One",sans-serif; text-align:center; white-space:nowrap; box-shadow:0 0 0 8px #fff, 0 0 70px rgba(254,44,85,.7), 0 16px 40px rgba(0,0,0,.4); opacity:0; }
    .ms { position:absolute; left:0; right:0; top:1590px; text-align:center; font:400 50px "Lilita One",sans-serif; color:#fff; text-shadow:0 4px 16px rgba(0,0,0,.7); opacity:0; }
  </style>
  <div id="root" data-composition-id="s01" data-start="0" data-duration="__DUR__" data-width="1080" data-height="1920">
    <div id="s01-stage" class="clip stage" data-start="0" data-duration="__DUR__" data-track-index="0">
      __IMGS__
      <div id="s01-dk" class="dk" style="background:rgba(8,10,30,.78)"></div>
      <div id="s01-fl" class="fl"></div>
      __SP__
      <div id="s01-hud" class="hud">
        <div class="rd"><span id="s01-r0">1/3 · FINDE DIESEN NAMEN:</span><span id="s01-r1">2/3 · NOCH SCHWERER:</span><span id="s01-r2">3/3 · PROFI · NUR 3 SEK.:</span></div>
        <div class="fn"><span id="s01-f0">🔎 __N0__</span><span id="s01-f1">🔎 __N1__</span><span id="s01-f2">🔎 __N2__</span></div>
        <div class="tm">__DIGS__</div>
        <div class="tb"><i id="s01-tb"></i></div>
      </div>
      <div id="s01-ss" class="ss"><em id="s01-ssl">🔍</em>SUCHSPIEL</div>
      <div id="s01-pc" class="pc"><div class="nb">NUR</div><div class="big1">1 %</div></div>
      <div id="s01-sub" class="sub">findet <b>alle 3</b> Namen!</div>
      <div id="s01-zt" class="zt">⏰ ZEIT!</div>
      <div id="s01-ok" class="ok">✅ GEFUNDEN?</div>
      <div id="s01-hv" class="hv" style="height:620px;background:linear-gradient(rgba(5,8,30,.45),rgba(5,8,30,0))"></div>
      <div id="s01-fq" class="sc" style="top:240px"><div class="q" style="font-size:72px">Du willst auch eine Hütte<br>mit deinem Namen? 🏠</div></div>
      <div id="s01-fb" class="cta3" style="top:1540px;font-size:66px;background:linear-gradient(135deg,#22b35a,#2fb3a0)">➕ FOLGEN = EINZIEHEN 🏠</div>
    </div>
  </div>
  <script>
    (() => {
      /*__CUE_HELPERS__*/
      const D = __DATA__, E = D.ends, R = D.R, CH = D.C;
      const tl = gsap.timeline({ paused: true });
      const IN = (s, t, o) => tl.fromTo(s, Object.assign({ opacity: 0, scale: .7 }, o || {}), { opacity: 1, scale: 1, y: 0, duration: .3, ease: "back.out(2.2)" }, t);
      const OUT = (s, t) => tl.to(s, { opacity: 0, duration: .18, ease: "power2.in" }, t - .18);
      const SLAM = (s, t) => tl.fromTo(s, { opacity: 0, scale: 2.6 }, { opacity: 1, scale: 1, duration: .22, ease: "back.out(2.5)" }, t);
      const FLASH = (t, o) => tl.fromTo("#s01-fl", { opacity: o || .35 }, { opacity: 0, duration: .18, immediateRender: false }, t);
      const SHAKE = t => tl.fromTo("#s01-stage", { x: 0, y: 0 }, { x: 12, y: -8, duration: .04, yoyo: true, repeat: 5, ease: "none", immediateRender: false }, t);
      const BURST = (t, x, y) => [[-330,-140],[300,-170],[-280,110],[340,90],[-40,-240],[60,180],[-180,-30],[200,10]].forEach(([dx, dy], k) => {
        tl.fromTo("#s01-sp" + k, { opacity: 0, x: 0, y: 0, left: x, top: y, scale: .3, rotation: 0 }, { opacity: 1, x: dx, y: dy, scale: 1.1, rotation: k * 45, duration: .35, ease: "power3.out" }, t);
        tl.to("#s01-sp" + k, { opacity: 0, scale: .4, duration: .25 }, t + .45); });
      tl.set("#s01-fl", { opacity: 0 }, 0);
      tl.set("#s01-ss", { opacity: 1 }, 0); tl.fromTo("#s01-ss", { x: -1100 }, { x: 0, duration: .3, ease: "back.out(1.6)" }, 0);
      tl.fromTo("#s01-ssl", { rotation: -25 }, { rotation: 25, duration: .35, yoyo: true, repeat: 5, ease: "sine.inOut" }, .2);
      tl.fromTo("#s01-ss", { boxShadow: "0 0 0 3px rgba(63,240,255,.25), 0 0 30px rgba(63,240,255,.5), inset 0 0 20px rgba(63,240,255,.2), 0 20px 50px rgba(0,0,0,.5)" }, { boxShadow: "0 0 0 3px rgba(63,240,255,.5), 0 0 90px rgba(63,240,255,1), inset 0 0 40px rgba(63,240,255,.4), 0 20px 50px rgba(0,0,0,.5)", duration: .4, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, .3);
      tl.fromTo("#s01-pc", { opacity: 0, scale: 2.4, rotation: -14 }, { opacity: 1, scale: 1, rotation: -4, duration: .26, ease: "back.out(2.2)" }, D.nu - .05); FLASH(D.nu, .35); SHAKE(D.nu + .05);
      tl.fromTo("#s01-pc .big1", { scale: 1 }, { scale: 1.08, duration: .22, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, D.nu + .4);
      tl.fromTo("#s01-sub", { opacity: 0, y: 60 }, { opacity: 1, y: 0, duration: .25, ease: "back.out(2)" }, D.fi - .05);
      tl.to("#s01-ss", { x: -1100, duration: .3, ease: "power2.in" }, D.hk); tl.to("#s01-pc", { x: 1200, rotation: 10, duration: .32, ease: "power2.in" }, D.hk + .04); tl.to("#s01-sub", { opacity: 0, y: 80, duration: .25 }, D.hk);
      tl.set("#s01-r0", { opacity: 1 }, 0); tl.set("#s01-f0", { opacity: 1 }, 0);
      R.forEach(([a, t0, t1], k) => {
        const im = "#s01-im" + k, rg = im + " .ring", nx = R[k + 1] ? R[k + 1][0] : D.cta;
        // Bild rein (Runde 1 ab Bild 0)
        if (k) { tl.set("#s01-im" + (k - 1), { opacity: 0 }, a); FLASH(a, .5);
          tl.set(["#s01-r" + (k - 1), "#s01-f" + (k - 1)], { opacity: 0 }, a); IN(["#s01-r" + k, "#s01-f" + k], a, { y: -20 });
          tl.fromTo("#s01-hud", { scale: 1.08 }, { scale: 1, duration: .3, ease: "back.out(3)", immediateRender: false }, a); }
        tl.set(im, { opacity: 1 }, a);
        tl.fromTo(im, { scale: 1.12, transformOrigin: "50% 50%" }, { scale: 1.0, duration: t1 - a, ease: "power1.out" }, a);
        // Timer: Ziffern + Balken
        const n = Math.round(t1 - t0);
        for (let s = n; s >= 0; s--) { const el = "#s01-d" + k + "-" + s, t = t0 + (n - s);
          tl.set(el, { opacity: 1 }, s === n ? a : t); if (s) tl.set(el, { opacity: 0 }, t + 1);
          tl.fromTo(el, { scale: 1.35 }, { scale: 1, duration: .25, ease: "back.out(3)", immediateRender: false }, t); }
        tl.set("#s01-d" + k + "-0", { opacity: 0 }, nx);
        tl.fromTo("#s01-tb", { scaleX: 1 }, { scaleX: 0, duration: t1 - t0, ease: "none", immediateRender: false }, t0);
        // Auflösung: Zoom auf den Namen + Kreis
        const c = CH[k], sx = c.z || 2.8;
        SLAM("#s01-zt", t1 - .05); OUT("#s01-zt", t1 + .55);
        tl.to(im, { scale: sx, transformOrigin: c.x + "px " + c.y + "px", x: Math.min(c.x * (sx - 1), Math.max(1080 - c.x - (1080 - c.x) * sx, 540 - c.x)), y: Math.min(c.y * (sx - 1), Math.max(1920 - c.y - (1920 - c.y) * sx, 1000 - c.y)), duration: .55, ease: "power3.inOut" }, t1 + .15);
        tl.fromTo(rg, { opacity: 0, scale: 2.2 }, { opacity: 1, scale: 1, duration: .3, ease: "back.out(2)" }, t1 + .55);
        tl.fromTo(rg, { scale: 1 }, { scale: 1.07, duration: .25, yoyo: true, repeat: 3, ease: "sine.inOut", immediateRender: false }, t1 + .9);
        FLASH(t1 + .55, .3); SHAKE(t1 + .55); BURST(t1 + .6, "540px", "1000px");
        IN("#s01-ok", t1 + .7, { y: 30 }); OUT("#s01-ok", nx - .02);
      });
      // Ergebnis + CTA
      tl.to("#s01-im2", { opacity: 0, duration: .45 }, D.cta - .2); FLASH(D.cta - .2, .4);
      tl.to("#s01-hv", { opacity: 1, duration: .4 }, D.cta);
      tl.to(["#s01-hud", ".ring"], { opacity: 0, duration: .2 }, D.cta - .1);
      IN("#s01-fq", D.fo, { y: 40 }); SLAM("#s01-fb", D.fm - .05); FLASH(D.fm, .3); BURST(D.fm, "540px", "1610px");
      tl.fromTo("#s01-fb", { scale: 1 }, { scale: 1.06, duration: .3, yoyo: true, repeat: 7, ease: "sine.inOut", immediateRender: false }, D.fm + .35);

      window.__timelines["s01"] = tl;
    })();
  </script>
</template>
"""
SP=''.join(f'<span class="sp" id="s01-sp{k}">{e}</span>' for k,e in enumerate('✨⭐✨🎉✨⭐✨🎉'))
html=html.replace('__CSS__',CSS).replace('__SP__',SP).replace('__IMGS__',imgs).replace('__DIGS__',digs).replace('__DATA__',json.dumps(D,ensure_ascii=False))
for k,c in enumerate(C): html=html.replace(f'<span id="s01-f{k}">',f'<span id="s01-f{k}" style="font-size:{82 if len(c["name"])<=11 else 66}px">').replace(f'__N{k}__',c['name'])
(P/'scenes/s01.html').write_text(html)
# sfx
sf=[{'name':'amb_wellen','at':'s01+0','volume':.25},{'name':'impact-bass-1','at':'s01+0','volume':.45}]
for k,(a,t0,t1) in enumerate(R):
    if k: sf.append({'name':'whoosh-short','at':f's01+{a:.2f}','volume':.45})
    for s in range(round(t1-t0)): sf.append({'name':'tick','at':f's01+{t0+s:.2f}','volume':.5 if t1-t0-s>3 else .7})
    sf+= [{'name':'zap-sting','at':f's01+{t1:.2f}','volume':.4},{'name':'whoosh-zoom','at':f's01+{t1+.1:.2f}','volume':.45},{'name':'impact-bass-2','at':f's01+{t1+.55:.2f}','volume':.45},{'name':'magic-kurz','at':f's01+{t1+.55:.2f}','volume':.45},{'name':'chime','at':f's01+{t1+.8:.2f}','volume':.35}]
sf+= [{'name':'fs_pop','at':f's01+{D["cta"]:.2f}','volume':.35},{'name':'impact-bass-1','at':f's01+{D["fm"]:.2f}','volume':.4},{'name':'sparkle','at':f's01+{D["fm"]:.2f}','volume':.4}]
S['scenes'][0]['sfx']=sf;(P/'script.json').write_text(json.dumps(S,ensure_ascii=False,indent=2))
print('Szene ok',R,END)
