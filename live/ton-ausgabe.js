// macOS (osascript -l JavaScript): Ton-Ausgabe lesen und umstellen. Braucht keine Zusatzprogramme.
//   liste      → {"aktuell":ID,"mehrfach":[ID,…]}   (mehrfach = „Gerät mit mehreren Ausgängen“)
//   setze ID   → stellt die Ausgabe um, gibt {"aktuell":ID} zurück
//   laut [0–100 | stumm | an] → Lautstärke der echten Lautsprecher (auch hinter dem Mehrfach-Gerät) lesen/ändern; BlackHole bleibt unberührt
ObjC.import('Foundation'); ObjC.import('CoreAudio');
ObjC.bindFunction('AudioObjectGetPropertyDataSize', ['int', ['unsigned int', 'void *', 'unsigned int', 'void *', 'void *']]);
ObjC.bindFunction('AudioObjectGetPropertyData', ['int', ['unsigned int', 'void *', 'unsigned int', 'void *', 'void *', 'void *']]);
ObjC.bindFunction('AudioObjectSetPropertyData', ['int', ['unsigned int', 'void *', 'unsigned int', 'void *', 'unsigned int', 'void *']]);
var ABC = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/';
function b64(b) { var s = ''; for (var i = 0; i < b.length; i += 3) { var n = (b[i] << 16) | ((b[i + 1] || 0) << 8) | (b[i + 2] || 0); s += ABC[n >> 18 & 63] + ABC[n >> 12 & 63] + (i + 1 < b.length ? ABC[n >> 6 & 63] : '=') + (i + 2 < b.length ? ABC[n & 63] : '='); } return s; }
function unb64(s) { var o = [], n = 0, k = 0; for (var i = 0; i < s.length; i++) { var v = ABC.indexOf(s[i]); if (v < 0) continue; n = (n << 6 | v) & 0xffffff; k += 6; if (k >= 8) { k -= 8; o.push(n >> k & 255); } } return o; }
function daten(zahlen) { var b = []; zahlen.forEach(function (z) { b.push(z & 255, z >>> 8 & 255, z >>> 16 & 255, z >>> 24 & 255); }); return $.NSMutableData.alloc.initWithBase64EncodedStringOptions(b64(b), 0); }
function zahlen(d) { var b = unb64(d.base64EncodedStringWithOptions(0).js), o = []; for (var i = 0; i + 3 < b.length; i += 4) o.push((b[i] | b[i + 1] << 8 | b[i + 2] << 16 | b[i + 3] << 24) >>> 0); return o; }
function kennung(t) { return (t.charCodeAt(0) << 24 | t.charCodeAt(1) << 16 | t.charCodeAt(2) << 8 | t.charCodeAt(3)) >>> 0; }
function adresse(was, bereich, kanal) { return daten([kennung(was), kennung(bereich || 'glob'), kanal || 0]); }
function lies(id, was, bereich, kanal) {
  var a = adresse(was, bereich, kanal), g = daten([0]), leer = daten([0]);
  if ($.AudioObjectGetPropertyDataSize(id, a.mutableBytes, 0, leer.mutableBytes, g.mutableBytes) !== 0) return [];
  var n = zahlen(g)[0]; if (!n) return [];
  var d = daten(new Array(Math.ceil(n / 4)).fill(0));
  return $.AudioObjectGetPropertyData(id, a.mutableBytes, 0, leer.mutableBytes, g.mutableBytes, d.mutableBytes) === 0 ? zahlen(d) : [];
}
function schreib(id, was, kanal, wert) { return $.AudioObjectSetPropertyData(id, adresse(was, 'outp', kanal).mutableBytes, 0, daten([0]).mutableBytes, 4, daten([wert]).mutableBytes) === 0; }
function alsBits(f) { var v = new DataView(new ArrayBuffer(4)); v.setFloat32(0, f); return v.getUint32(0); }
function alsZahl(b) { var v = new DataView(new ArrayBuffer(4)); v.setUint32(0, b); return v.getFloat32(0); }
function lautsprecher() {                                           // alles Hörbare der jetzigen Ausgabe, ohne virtuelle Geräte wie BlackHole
  var akt = lies(1, 'dOut')[0], art = lies(akt, 'tran')[0], l = art === kennung('grup') ? lies(akt, 'agrp') : [akt];
  l = l.filter(function (id) { return id && lies(id, 'tran')[0] !== kennung('virt'); });
  return l.length || art !== kennung('grup') ? l : lies(1, 'dev#').filter(function (id) { return lies(id, 'tran')[0] === kennung('bltn') && lies(id, 'stm#', 'outp').length > 0; });   // sonst die eingebauten Lautsprecher
}
function laut(wunsch) {
  var werte = [], stumm = false;
  lautsprecher().forEach(function (id) {
    if (wunsch === 'stumm' || wunsch === 'an') schreib(id, 'mute', 0, wunsch === 'stumm' ? 1 : 0);
    else if (wunsch != null && isFinite(+wunsch)) {
      var bits = alsBits(Math.max(0, Math.min(100, +wunsch)) / 100);
      if (!(lies(id, 'volm', 'outp', 0).length && schreib(id, 'volm', 0, bits))) [1, 2].forEach(function (k) { schreib(id, 'volm', k, bits); });
      if (+wunsch > 0 && lies(id, 'mute', 'outp')[0]) schreib(id, 'mute', 0, 0);
    }
    var v = lies(id, 'volm', 'outp', 0); if (!v.length) v = lies(id, 'volm', 'outp', 1); if (v.length) werte.push(alsZahl(v[0]));
    if (lies(id, 'mute', 'outp')[0]) stumm = true;
  });
  return JSON.stringify({ laut: werte.length ? Math.round(Math.max.apply(null, werte) * 100) : null, stumm: stumm });
}
function run(argv) {
  if (argv[0] === 'laut') return laut(argv[1]);
  if (argv[0] === 'setze') $.AudioObjectSetPropertyData(1, adresse('dOut').mutableBytes, 0, daten([0]).mutableBytes, 4, daten([+argv[1]]).mutableBytes);
  var r = { aktuell: lies(1, 'dOut')[0] || 0 };
  if (argv[0] === 'liste') r.mehrfach = lies(1, 'dev#').filter(function (id) { return lies(id, 'tran')[0] === kennung('grup') && lies(id, 'stm#', 'outp').length > 0; });
  return JSON.stringify(r);
}
