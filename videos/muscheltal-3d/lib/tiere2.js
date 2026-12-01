// Detailliertere Tiere für die Muschel-Tal-3D-Welt (three.js r128, globales THREE).
// hund2({fell, fell2, ohr, sz, coll}) · katze2({fell, muster, sz}) · moewe2() · tier2Gang(t, ph, amp)
(function () {
  const C = {}, G = {};
  const LINC = c => new THREE.Color(c).convertSRGBToLinear();
  const mat = (c, o = {}) => { const k = c + JSON.stringify(o); return C[k] || (C[k] = new THREE.MeshStandardMaterial(Object.assign({ color: LINC(c), roughness: .8 }, o))); };
  const geo = (k, f) => G[k] || (G[k] = f());
  const sph = (r, w = 14, h = 10) => geo('s' + r + w + h, () => new THREE.SphereGeometry(r, w, h));
  const kap = (r1, r2, l, seg = 10) => geo('k' + [r1, r2, l, seg], () => { const p = []; for (let i = 0; i <= 4; i++) { const a = -Math.PI / 2 + i / 4 * Math.PI / 2; p.push(new THREE.Vector2(Math.cos(a) * r2, Math.sin(a) * r2 - l)); } for (let i = 0; i <= 4; i++) { const a = i / 4 * Math.PI / 2; p.push(new THREE.Vector2(Math.cos(a) * r1, Math.sin(a) * r1)); } return new THREE.LatheGeometry(p, seg); });
  function add(par, g, m, x, y, z, o = {}) { const me = new THREE.Mesh(g, m); me.position.set(x, y, z); if (o.s) me.scale.set(...o.s); if (o.rx) me.rotation.x = o.rx; if (o.ry) me.rotation.y = o.ry; if (o.rz) me.rotation.z = o.rz; me.castShadow = o.cast !== false; me.receiveShadow = true; par.add(me); return me; }
  // Beine: Gelenk-Gruppe an der Schulter/Hüfte, Unterschenkel mit Pfote
  function bein(par, m, pf, x, y, z, l, r) { const g = new THREE.Group(); g.position.set(x, y, z); par.add(g); add(g, kap(r, r * .75, l * .55), m, 0, 0, 0); const k = new THREE.Group(); k.position.set(0, -l * .55, 0); g.add(k); add(k, kap(r * .75, r * .6, l * .42), m, 0, 0, 0); add(k, sph(r * .85, 8, 6), pf, 0, -l * .45, r * .3, { s: [1, .55, 1.3] }); return [g, k]; }

  window.hund2 = function (L = {}) {
    const t = new THREE.Group(), k = new THREE.Group(); t.add(k); k.scale.setScalar(L.sz || 1);
    const f = mat(L.fell || '#c98a4a'), f2 = mat(L.fell2 || L.fell || '#f2e2c4'), nase = mat('#1a1a1a', { roughness: .3 });
    add(k, kap(1.0, .9, 2.9, 14), f, 0, 2.75, 1.45, { rx: Math.PI / 2 }); // Rumpf
    add(k, sph(.82, 12, 8), f2, 0, 2.3, 1.0, { s: [1, .7, 1.6] }); // Bauch/Brust hell
    const hals = new THREE.Group(); hals.position.set(0, 3.15, 1.7); k.add(hals);
    add(hals, kap(.55, .5, 1.0), f, 0, .9, .2, { rx: -.5 });
    const kopf = new THREE.Group(); kopf.position.set(0, 1.25, .55); hals.add(kopf);
    add(kopf, sph(.82, 16, 12), f, 0, 0, 0, { s: [1, .95, 1.05] });
    add(kopf, kap(.45, .38, .85, 12), f2, 0, -.18, .55, { rx: Math.PI / 2 }); // Schnauze
    add(kopf, sph(.2, 8, 6), nase, 0, -.05, 1.45, { s: [1.2, .8, .8] });
    add(kopf, sph(.12, 6, 4), mat('#c0505a'), 0, -.48, 1.15, { s: [1, .4, 1.4], cast: false }); // Zunge
    for (const s of [-1, 1]) {
      add(kopf, sph(.13, 8, 6), mat('#111', { roughness: .15 }), s * .33, .18, .7, { cast: false });
      add(kopf, sph(.04, 4, 3), mat('#fff'), s * .3, .22, .8, { cast: false });
      if (L.ohr === 1) add(kopf, new THREE.ConeGeometry(.28, .7, 8), f, s * .45, .85, -.1, { rz: s * -.25 }); // Stehohren
      else add(kopf, sph(.32, 10, 8), mat(L.fell2 && L.ohr === 2 ? L.fell2 : (L.fell || '#c98a4a')), s * .72, -.05, -.05, { s: [.45, 1.25, .85], rz: s * .25 }); // Schlappohren
    }
    const legs = [];
    for (const [x, z] of [[-.52, 2.55], [.52, 2.55], [-.52, -.05], [.52, -.05]]) legs.push(bein(k, f, f2, x, 2.35, z, 2.25, .36));
    const schw = new THREE.Group(); schw.position.set(0, 3.05, -1.6); k.add(schw); add(schw, kap(.18, .1, 1.5, 8), f, 0, 0, 0, { rx: -2.2 });
    if (L.coll) add(hals, new THREE.TorusGeometry(.56, .12, 6, 18), mat(L.coll, { roughness: .4 }), 0, .55, .05, { rx: Math.PI / 2 - .5, cast: false });
    t.userData = { legs, schw, kopf, hals, art: 'hund' };
    return t;
  };

  window.katze2 = function (L = {}) {
    const t = new THREE.Group(), k = new THREE.Group(); t.add(k); k.scale.setScalar((L.sz || 1) * .75);
    const f = mat(L.fell || '#f4a460'), f2 = mat(L.fell2 || '#fff4e6');
    add(k, kap(.78, .72, 2.5, 14), f, 0, 2.3, 1.3, { rx: Math.PI / 2 });
    if (L.muster) add(k, sph(.7, 12, 8), mat(L.muster), 0, 2.62, .05, { s: [.95, .55, 1.9] });
    const kopf = new THREE.Group(); kopf.position.set(0, 3.25, 1.75); k.add(kopf);
    add(kopf, sph(.72, 16, 12), f, 0, 0, 0, { s: [1.05, .95, .95] });
    add(kopf, sph(.38, 10, 8), f2, 0, -.22, .5, { s: [1.1, .75, .7] });
    add(kopf, sph(.1, 6, 4), mat('#e88a9a'), 0, -.08, .74, { cast: false });
    for (const s of [-1, 1]) {
      add(kopf, new THREE.ConeGeometry(.3, .62, 4), f, s * .42, .7, -.05, { rz: s * -.2 });
      add(kopf, sph(.16, 8, 6), mat('#8acb4a', { roughness: .1 }), s * .3, .12, .6, { s: [1, 1.1, .5], cast: false });
      add(kopf, sph(.06, 6, 4), mat('#111'), s * .3, .12, .68, { s: [.5, 1.3, .5], cast: false });
      for (const dy of [-.05, -.15]) add(kopf, new THREE.CylinderGeometry(.012, .012, .9, 3), mat('#fff'), s * .55, -.15 + dy, .55, { rz: Math.PI / 2 + s * dy, cast: false });
    }
    const legs = []; for (const [x, z] of [[-.42, 2.2], [.42, 2.2], [-.42, .15], [.42, .15]]) legs.push(bein(k, f, f2, x, 1.95, z, 1.95, .28));
    const schw = new THREE.Group(); schw.position.set(0, 2.55, -1.3); k.add(schw);
    const c = new THREE.CatmullRomCurve3([new THREE.Vector3(0, 0, 0), new THREE.Vector3(0, .9, -.6), new THREE.Vector3(0, 2.2, -.5), new THREE.Vector3(0, 2.8, .1)]);
    add(schw, new THREE.TubeGeometry(c, 16, .16, 6, false), f, 0, 0, 0);
    t.userData = { legs, schw, kopf, art: 'katze' };
    return t;
  };

  window.moewe2 = function () {
    const t = new THREE.Group(), w = mat('#f7f7f4', { roughness: .6 }), gr = mat('#9aa4ae'), sw = mat('#222');
    add(t, kap(.45, .3, 2.0, 10), w, 0, 0, .9, { rx: Math.PI / 2 });
    add(t, sph(.42, 10, 8), w, 0, .25, 1.15);
    add(t, new THREE.ConeGeometry(.12, .7, 6), mat('#ffc23a'), 0, .15, 1.75, { rx: Math.PI / 2 });
    for (const s of [-1, 1]) add(t, sph(.06, 4, 3), sw, s * .2, .35, 1.4, { cast: false });
    const fl = [];
    for (const s of [-1, 1]) {
      const g = new THREE.Group(); g.position.set(s * .3, .1, .1); t.add(g);
      const sh = new THREE.Shape(); sh.moveTo(0, .5); sh.lineTo(s * 2.2, .2); sh.lineTo(s * 3.6, -.4); sh.lineTo(s * 2.0, -.6); sh.lineTo(0, -.5);
      const m = new THREE.Mesh(new THREE.ShapeGeometry(sh), new THREE.MeshStandardMaterial({ color: LINC('#dfe3e6'), side: THREE.DoubleSide, roughness: .7 })); m.rotation.x = -Math.PI / 2; g.add(m);
      const sp = new THREE.Shape(); sp.moveTo(s * 2.8, -.2); sp.lineTo(s * 3.6, -.4); sp.lineTo(s * 2.6, -.55);
      const m2 = new THREE.Mesh(new THREE.ShapeGeometry(sp), new THREE.MeshStandardMaterial({ color: LINC('#2a2a2a'), side: THREE.DoubleSide })); m2.rotation.x = -Math.PI / 2; m2.position.y = .01; g.add(m2);
      fl.push(g);
    }
    add(t, new THREE.ConeGeometry(.35, .9, 4), gr, 0, 0, -.3, { rx: -Math.PI / 2, s: [1.4, 1, .3] });
    t.userData = { fl, art: 'moewe' };
    return t;
  };

  // Gangart: ph Phase, amp 0..1; Hund/Katze: Diagonalgang, Schwanz wedelt, Kopf nickt. Möwe: Flügelschlag (amp = Schlagstärke)
  window.tier2Gang = function (t, ph, amp = 1) {
    const u = t.userData; if (!u) return;
    if (u.art === 'moewe') { const a = Math.sin(ph) * .55 * amp + .1; u.fl[0].rotation.z = a; u.fl[1].rotation.z = -a; return; }
    const o = [0, Math.PI, Math.PI, 0];
    u.legs.forEach(([g, k], i) => { const s = Math.sin(ph + o[i]); g.rotation.x = s * .42 * amp; k.rotation.x = (i < 2 ? -1 : 1) * Math.max(0, -Math.cos(ph + o[i])) * .45 * amp; });
    u.schw.rotation.y = Math.sin(ph * (u.art === 'hund' ? 2.5 : .6)) * (u.art === 'hund' ? .7 : .25);
    if (u.hals) u.hals.rotation.x = Math.sin(ph * 2) * .05 * amp;
    t.userData.bob = Math.abs(Math.sin(ph)) * .15 * amp;
  };
})();
