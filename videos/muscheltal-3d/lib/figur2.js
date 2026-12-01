// Realistischere Menschen für die Muschel-Tal-3D-Welt (three.js r128, globales THREE).
// figur2(L, opts) → THREE.Group mit userData {legs, knees, arms, elbows, kopf, torso}
// L: {skin, hair, shirt, pants, shoe, h (Größe), hs (Frisur 0–7), w (weiblich 0/1), kl (Kleidung 0–4), acc (Accessoire 0–5), seed}
// Höhe ca. 10.5 Einheiten wie die bisherigen Figuren (Hütten/Läden passen weiter).
(function () {
  const C = {};
  const LINC = c => new THREE.Color(c).convertSRGBToLinear();
  const mat = (c, o = {}) => { const k = c + JSON.stringify(o); return C[k] || (C[k] = new THREE.MeshStandardMaterial(Object.assign({ color: LINC(c), roughness: .75, metalness: 0 }, o))); };
  const G = {};
  const geo = (k, f) => G[k] || (G[k] = f());
  // Kapsel mit verschiedenen Radien oben/unten (für Gliedmaßen)
  const kap = (r1, r2, l, seg = 12) => geo('k' + r1 + ',' + r2 + ',' + l + ',' + seg, () => {
    const p = [];
    for (let i = 0; i <= 5; i++) { const a = -Math.PI / 2 + i / 5 * Math.PI / 2; p.push(new THREE.Vector2(Math.cos(a) * r2, Math.sin(a) * r2 - l)); }
    for (let i = 0; i <= 5; i++) { const a = i / 5 * Math.PI / 2; p.push(new THREE.Vector2(Math.cos(a) * r1, Math.sin(a) * r1)); }
    return new THREE.LatheGeometry(p, seg);
  });
  const sph = (r, w = 14, h = 10) => geo('s' + r + ',' + w + ',' + h, () => new THREE.SphereGeometry(r, w, h));
  const lathe = (k, pts, seg = 16) => geo(k, () => new THREE.LatheGeometry(pts.map(([x, y]) => new THREE.Vector2(x, y)), seg));
  const rb = (w, h, d, r) => geo('rb' + [w, h, d, r], () => { // abgerundete Box
    const s = new THREE.Shape(), x = -w / 2, y = -h / 2;
    s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.quadraticCurveTo(x + w, y, x + w, y + r); s.lineTo(x + w, y + h - r); s.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
    s.lineTo(x + r, y + h); s.quadraticCurveTo(x, y + h, x, y + h - r); s.lineTo(x, y + r); s.quadraticCurveTo(x, y, x + r, y);
    const g = new THREE.ExtrudeGeometry(s, { depth: d - r * 2, bevelEnabled: true, bevelThickness: r, bevelSize: r * .9, bevelSegments: 3, curveSegments: 4 });
    g.translate(0, 0, -(d - r * 2) / 2); return g;
  });
  const h01 = (a, b) => { let h = (a * 374761393 + b * 668265263) | 0; h = (h ^ (h >>> 13)) * 1274126177 | 0; return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };
  function add(par, g, m, x, y, z, o = {}) {
    const me = new THREE.Mesh(g, m); me.position.set(x, y, z);
    if (o.s) me.scale.set(...o.s); if (o.rx) me.rotation.x = o.rx; if (o.ry) me.rotation.y = o.ry; if (o.rz) me.rotation.z = o.rz;
    me.castShadow = o.cast !== false; me.receiveShadow = true; par.add(me); return me;
  }
  // Stoffmuster (Streifen, Blumen, Karo) als kleine Textur
  const MUST = {};
  function muster(c1, c2, typ) {
    const k = c1 + c2 + typ; if (MUST[k]) return MUST[k];
    const cv = document.createElement('canvas'); cv.width = cv.height = 64; const g = cv.getContext('2d'); g.fillStyle = c1; g.fillRect(0, 0, 64, 64); g.fillStyle = c2;
    if (typ === 1) for (let i = 0; i < 4; i++) g.fillRect(0, i * 16, 64, 7);
    else if (typ === 2) for (let i = 0; i < 9; i++) { const x = (i * 23) % 64, y = (i * 37) % 64; for (let a = 0; a < 5; a++) { g.beginPath(); g.arc(x + Math.cos(a * 1.26) * 4, y + Math.sin(a * 1.26) * 4, 3, 0, 7); g.fill(); } }
    else if (typ === 3) { g.globalAlpha = .55; for (let i = 0; i < 4; i++) { g.fillRect(i * 16, 0, 7, 64); g.fillRect(0, i * 16, 64, 7); } }
    const t = new THREE.CanvasTexture(cv); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(2, 2); t.encoding = THREE.sRGBEncoding;
    return MUST[k] = new THREE.MeshStandardMaterial({ map: t, roughness: .85 });
  }
  const HAUT = ['#f6d2b5', '#eec19a', '#e0ac7e', '#c98e62', '#a86b45', '#7d4b2f', '#5a3522'];
  const HAAR = ['#1d1410', '#3a2a20', '#5c3b23', '#8a5a33', '#c49a5c', '#e6cf8f', '#b8432b', '#d8d4cf'];
  const TOPS = ['#ffffff', '#e8433c', '#2f7fc0', '#ffd23f', '#3fb07a', '#ff8fb6', '#1f2a44', '#f08a3c', '#8a5cc8', '#5ac8e0', '#f2e6d0'];
  const UNTEN = ['#2f4a6e', '#3a5a8a', '#1f2533', '#d9c8a5', '#6b7a5a', '#ffffff', '#c0262d', '#8a6a4a'];
  const SCHUH = ['#ffffff', '#2a2a2a', '#c0262d', '#2f7fc0', '#d9b48a', '#ff8fb6'];

  window.figur2 = function (L = {}, o = {}) {
    const sd = L.seed != null ? L.seed : (Math.random() * 1e6 | 0), R = i => h01(sd, i);
    const w = L.w != null ? L.w : (R(1) < .5 ? 1 : 0);
    const skin = mat(L.skin || HAUT[(R(2) * HAUT.length) | 0], { roughness: .55 });
    const hairC = L.hair || HAAR[(R(3) * HAAR.length) | 0], hair = mat(hairC, { roughness: .65 });
    const topC = L.shirt || TOPS[(R(4) * TOPS.length) | 0], unC = L.pants || UNTEN[(R(5) * UNTEN.length) | 0];
    const kl = L.kl != null ? L.kl : (w ? [0, 1, 2, 3, 4][(R(6) * 5) | 0] : [0, 1, 1, 3][(R(6) * 4) | 0]); // 0 lange Hose, 1 Shorts, 2 Rock, 3 Kleid(w)/Shorts+Hemd(m), 4 Sommerkleid
    const mu = (R(7) * 6) | 0, top = mu < 3 ? mat(topC, { roughness: .85 }) : muster(topC, mu === 3 ? '#ffffff' : mu === 4 ? '#ffd23f' : '#2a2a2a', mu - 2);
    const unten = mat(unC, { roughness: .9 }), schuh = mat(L.shoe || SCHUH[(R(8) * SCHUH.length) | 0], { roughness: .5 }), sohle = mat('#f4f1ea', { roughness: .6 });
    const kleid = w && (kl === 3 || kl === 4);
    const g = new THREE.Group(), sc = (L.h || (w ? .96 : 1.02)) * (.94 + R(9) * .12);
    g.scale.setScalar(sc);
    // Beine (Hüftgelenk → Oberschenkel → Knie → Unterschenkel → Schuh)
    const legs = [], knees = [];
    const kurz = kl === 1 || kl === 2 || kleid, schenkelM = kurz ? (kl === 1 ? unten : skin) : unten, schienM = kurz ? skin : unten;
    for (const s of [-1, 1]) {
      const hip = new THREE.Group(); hip.position.set(s * .5, 5.05, 0); g.add(hip);
      add(hip, kap(.56, .46, 2.3), schenkelM, 0, 0, 0);
      if (kl === 1) add(hip, kap(.6, .55, 1.1), unten, 0, -.05, 0); // Shorts-Bein weiter
      const knee = new THREE.Group(); knee.position.set(0, -2.35, 0); hip.add(knee);
      add(knee, kap(.44, .33, 2.25), schienM, 0, 0, 0);
      const fuss = new THREE.Group(); fuss.position.set(0, -2.45, .05); knee.add(fuss);
      add(fuss, rb(.66, .36, 1.45, .15), schuh, 0, -.05, .3);
      add(fuss, rb(.7, .12, 1.5, .05), sohle, 0, -.24, .3);
      legs.push(hip); knees.push(knee);
    }
    // Becken + Rumpf (Lathe-Profil: Hüfte – Taille – Brust – Schultern)
    const torso = new THREE.Group(); torso.position.set(0, 5.0, 0); g.add(torso);
    const prof = w ? [[0, -.2], [.95, -.1], [1.05, .45], [.86, 1.35], [.98, 2.1], [1.02, 2.6], [.82, 3.05], [.35, 3.3], [0, 3.32]]
      : [[0, -.2], [.92, -.1], [.98, .5], [.92, 1.3], [1.08, 2.2], [1.12, 2.7], [.9, 3.1], [.38, 3.32], [0, 3.34]];
    add(torso, lathe('t' + w, prof, 20), kleid ? top : top, 0, 0, 0, { s: [1, 1, .62] });
    if (!kleid) add(torso, lathe('h' + w, [[0, -.25], [.98, -.2], [1.02, .35], [.95, .7], [0, .72]], 18), unten, 0, -.05, 0, { s: [1, 1, .64] });
    if (kl === 2) add(torso, lathe('rock', [[0, .5], [.98, .5], [1.35, -1.6], [0, -1.62]], 18), unten, 0, 0, 0, { s: [1, 1, .72] });
    if (kleid) add(torso, lathe('kl' + kl, [[0, .6], [1.0, .6], [kl === 4 ? 1.55 : 1.3, -2.1], [0, -2.12]], 20), top, 0, 0, 0, { s: [1, 1, .72] });
        // Arme (Schulter → Oberarm → Ellbogen → Unterarm → Hand)
    const arms = [], elbows = [], armel = !(kl === 4 || (w && R(10) < .35)) ;
    for (const s of [-1, 1]) {
      const sh = new THREE.Group(); sh.position.set(s * 1.02, 7.7, 0); g.add(sh);
      add(sh, sph(.38, 12, 8), armel ? top : skin, 0, 0, 0);
      add(sh, kap(.36, .31, 1.75), armel ? top : skin, 0, -.05, 0);
      const el = new THREE.Group(); el.position.set(0, -1.85, 0); sh.add(el);
      add(el, kap(.33, .27, 1.6), skin, 0, 0, 0);
      const hand = new THREE.Group(); hand.position.set(0, -1.85, .02); el.add(hand);
      add(hand, sph(.33, 10, 8), skin, 0, 0, 0, { s: [.75, 1.15, .55] });
      add(hand, kap(.11, .1, .35, 6), skin, s * -.2, .05, .16, { rz: s * .5 });
      sh.rotation.z = s * .07; el.rotation.x = -.12;
      arms.push(sh); elbows.push(el);
    }
    // Hals + Kopf
    add(g, kap(.33, .36, .55), skin, 0, 8.65, 0);
    const kopf = new THREE.Group(); kopf.position.set(0, 9.45, 0); g.add(kopf);
    add(kopf, sph(.92, 22, 16), skin, 0, 0, 0, { s: [.9, 1.08, .98] });
    add(kopf, sph(.5, 14, 10), skin, 0, -.42, .2, { s: [1.1, .75, .95] }); // Kiefer/Kinn
    add(kopf, sph(.13, 8, 6), skin, 0, -.08, .93, { s: [.9, 1.3, 1] }); // Nase
    for (const s of [-1, 1]) {
      add(kopf, sph(.13, 10, 8), mat('#ffffff', { roughness: .25 }), s * .3, .1, .8, { cast: false, s: [1.25, .8, .6] });
      add(kopf, sph(.085, 10, 8), mat(['#4a2f1c', '#2f6aa8', '#3a7a4a', '#1d1410'][(R(11) * 4) | 0], { roughness: .2 }), s * .3, .1, .86, { cast: false, s: [.85, .85, .6] });
      add(kopf, sph(.04, 6, 4), mat('#0a0a0a', { roughness: .1 }), s * .3, .1, .91, { cast: false });
      add(kopf, rb(.32, .06, .07, .025), hair, s * .3, .3, .86, { cast: false, rz: s * -.1 });
      add(kopf, sph(.16, 8, 6), skin, s * .86, .02, -.02, { s: [.45, 1, .75] });
      if (w) add(kopf, sph(.06, 6, 4), mat('#ffd23f', { metalness: .8, roughness: .3 }), s * .87, -.2, .02, { cast: false });
    }
    add(kopf, sph(.2, 10, 6), mat(w ? '#c8505a' : '#a8564a', { roughness: .4 }), 0, -.43, .83, { cast: false, s: [1.1, .32, .4] });
    // Frisuren
    const hs = L.hs != null ? L.hs : (w ? [1, 2, 3, 4, 5, 6][(R(12) * 6) | 0] : [0, 0, 7, 5, 6][(R(12) * 5) | 0]);
    const kappe = (y = .3, s2 = 1) => add(kopf, new THREE.SphereGeometry(.97 * s2, 22, 12, 0, Math.PI * 2, 0, Math.PI * .5), hair, 0, y, -.06, { s: [.95, .95, 1.02] });
    kappe();
    add(kopf, sph(.93, 18, 12), hair, 0, -.05, -.2, { s: [.95, 1.0, .85] }); // Hinterkopf
    if (hs === 1) add(kopf, kap(.85, .7, 2.6, 16), hair, 0, -.1, -.38, { s: [1.05, 1, .55] }); // lang offen
    if (hs === 2) { add(kopf, sph(.32, 10, 8), hair, 0, .45, -.95); add(kopf, kap(.3, .14, 2.3, 10), hair, 0, .35, -1.05, { rx: .25 }); } // Pferdeschwanz
    if (hs === 3) add(kopf, sph(.48, 14, 10), hair, 0, .78, -.55); // Dutt
    if (hs === 4) for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2; add(kopf, sph(.38, 8, 6), hair, Math.cos(a) * .78, .35 + Math.sin(i * 1.7) * .15, Math.sin(a) * .7 - .1); } // Locken
    if (hs === 5) add(kopf, kap(.7, .55, 1.5, 14), hair, 0, -.15, -.45, { s: [1.15, 1, .6] }); // Bob/halblang
    if (hs === 6) for (const s of [-1, 1]) add(kopf, kap(.22, .12, 2.1, 8), hair, s * .55, -.3, -.55); // Zöpfe
    if (hs === 7) for (let i = 0; i < 9; i++) add(kopf, sph(.24, 6, 5), hair, -.6 + i * .15, .92 + Math.sin(i) * .05, .1 + Math.cos(i * 2) * .1); // Strubbel
    // Accessoires
    const acc = L.acc != null ? L.acc : (R(13) < .55 ? 0 : 1 + ((R(14) * 5) | 0));
    if (acc === 1) { add(kopf, new THREE.SphereGeometry(1.02, 18, 8, 0, Math.PI * 2, 0, Math.PI * .45), mat(R(15) < .5 ? '#c0262d' : '#1f2a44', { roughness: .7 }), 0, .18, 0, { s: [.95, 1, 1] }); add(kopf, rb(1.2, .1, .9, .04), mat(R(15) < .5 ? '#c0262d' : '#1f2a44'), 0, .38, .85, { rx: -.15 }); } // Kappe
    if (acc === 2) { add(kopf, new THREE.CylinderGeometry(1.75, 1.75, .06, 24), mat('#e8cf8a', { roughness: .9 }), 0, .55, 0); add(kopf, new THREE.CylinderGeometry(.75, .95, .55, 18), mat('#e8cf8a', { roughness: .9 }), 0, .85, 0); add(kopf, new THREE.CylinderGeometry(.96, .96, .14, 18), mat('#c0262d'), 0, .65, 0); } // Strohhut
    if (acc === 3) { const sb = mat('#141414', { roughness: .1, metalness: .4 }); for (const s of [-1, 1]) add(kopf, rb(.42, .26, .06, .05), sb, s * .3, .14, .97, { cast: false }); add(kopf, rb(.2, .05, .05, .02), sb, 0, .2, .99, { cast: false }); } // Sonnenbrille
    if (acc === 4) { add(torso, rb(.9, 1.1, .4, .12), mat(['#d9b48a', '#c0262d', '#2f7fc0'][(R(16) * 3) | 0], { roughness: .6 }), 1.1, .6, .4, { rz: -.1 }); add(torso, kap(.05, .05, 3, 4), mat('#6b4a2a'), .7, 3, .55, { rz: .55 }); } // Tasche
    if (acc === 5) add(g, rb(1.7, 2.2, .7, .25), mat(['#3a5a8a', '#3fb07a', '#e8433c'][(R(17) * 3) | 0], { roughness: .8 }), 0, 6.8, -.85); // Rucksack
    g.userData = { legs, knees, arms, elbows, kopf, torso, figur2: true };
    return g;
  };

  // Gang: phase in Bogenmaß, amp 0..1 (Gehen), wird pro Bild aufgerufen
  window.figur2Gang = function (f, ph, amp = 1, run = 0) {
    const u = f.userData; if (!u || !u.knees) return;
    const a = (.55 + run * .35) * amp;
    for (let i = 0; i < 2; i++) {
      const p = ph + i * Math.PI, sw = Math.sin(p);
      u.legs[i].rotation.x = -sw * a;
      u.knees[i].rotation.x = Math.max(0, Math.cos(p)) * (.85 + run * .5) * amp; // Knie beugt beim Vorschwingen
      u.arms[i].rotation.x = sw * a * .85;
      u.elbows[i].rotation.x = -.18 - Math.max(0, sw) * .35 * amp - run * .9;
    }
    u.torso.rotation.y = Math.sin(ph) * .08 * amp; u.kopf.rotation.y = -Math.sin(ph) * .05 * amp;
    f.userData.bob = Math.abs(Math.cos(ph)) * .22 * amp;
  };
})();
