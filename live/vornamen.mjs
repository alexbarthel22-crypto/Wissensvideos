// Muschel-Tal LIVE – Klarnamen in TikTok-Namen erkennen: „lara91554“, „_44lara_66“, „lara.xo“ → „Lara“.
// Nur echte, häufige Vornamen (Deutschland + international). Nichts gefunden → null.
const LISTE = `
anna lara lea leah lena lina mia emma emilia ella sophia sofia sophie sofie hannah hanna marie maria mila nele luisa louisa clara klara
johanna lilly lilli lili emily amelie greta paula ida frieda frida mathilda matilda charlotte lotta lotte luna zoe zoey nora leonie
helena elena isabella jana julia juli julie laura lisa nina sarah sara selina celina vanessa jessica jasmin yasmin melina melanie michelle
alina aleyna elif zeynep aylin ayla amira lia liya alena antonia carla carlotta carolin caroline katharina kathrin katrin kim lucy lucia
maja maya marlene merle milena miriam nadine natalie nathalie nicole olivia pia rebecca romy ronja rosa ruby sina stella svenja tamara
tina valentina valerie vivien viktoria victoria finja fiona franziska hailey hayley jule josephine joséphine jessy jenny jennifer
annika anika anja andrea angelina ann annabell annabelle anne annie ava bella bianca carina chantal chiara daniela denise diana
dilara elisa eliza ellen emely emmi enya esra eva evelyn fatima feli felicitas fenja greta hilal ines irina isabel isabell jacqueline
janina jasmina joana joanna josie jule kaja kiara kira lana larissa leila leyla liana lilia lisa lou louise lucie luise madita
malia mara marie mariam marina marla martina mayla medina melissa meryem mina mira nadja naomi nela nelly nia noemi noemie
paulina pauline philippa rania rieke sabrina saskia selin seyma shirin sienna svea tabea talia tessa theresa tilda tuana vera
yara yaren ylvi zara zehra lucia mariella
ben paul leon luis louis lukas lucas finn fynn jonas elias noah felix max maximilian henry henri emil anton theo theodor jakob jacob
david liam leo milan moritz niklas nicolas nico tim tom timo jan julian julius samuel simon tobias vincent oskar oscar alexander
alex adrian andreas anton arne benedikt benjamin bastian carl karl christian daniel dennis dominik erik eric fabian florian
frederik friedrich gabriel hannes jannik janik jannis janis jason jonathan joshua justin kai kevin konstantin lars lennard lennart
lenny levi linus lorenz luca lukas malte marc marcel mario marius mark marko markus marvin mats matteo mattis matthias maurice
michael mika mike nils noel ole oliver patrick peter philipp phil rafael raphael robin ruben sebastian stefan steffen sven thomas
till valentin yannick yusuf emir ali can deniz eren mehmet mustafa omar omer ömer said hamza ibrahim ahmed ahmet yasin kerem
aaron alessio amir arda bruno cedric colin dario elia emilio enno ferdinand finnley georg hugo ilyas jamie jayden joel johann
johannes jonah josef joseph karim kilian levin luan lion lio mailo malik mats milo nael nick niko noa
pascal quentin rayan ryan sami sascha tarik tyler ben ian yunus luke jack james john harry charlie george sam
xenia alexa alexandra alexia roxy maxi ilayda azra ela defne nisa melek sude asya leni marlena aleksandra ivana milica jovana nikola oliwia
kamila wiktoria arta albana drita besa elira blerta ardit dion edon leotrim erza rina dorentina ariana elisabeth ingrid monika petra sandra susanne
ute birgit heike kerstin manuela marlon matthis mathis emre burak berat kaan umut ayaz josefine nova malou hailie aurora elea elina svetlana
olga natascha collin fabio diego pablo carlos mateo enes baran cem hakan osman rosalie amy cora ylva
chris björn jörg jens jürgen günther christoph christopher klaus uwe torben thorsten torsten holger frank ralf lexi maxim lilian gabriela claudia silvia birte wiebke anke silke
`.split(/\s+/).filter(Boolean);
const NAMEN = new Set(LISTE);
export const vornamen = () => [...NAMEN].map(gross);   // diese Namen liegen fertig gesprochen in „stimme“
const ANHANG = /^(x|xx|xxx|xo|xd|chen|lein|official|offiziell|tv|live|ttv|yt|tiktok|mausi|maus|baby|bby|love|lover)$/;

// Platzhalter erkennen: „nximi“, „nxemi“, „n_emi“ → Noemi · „l3na“ → Lena · „m.i.l.a“ → Mila. Nur wenn genau EIN Vorname passt.
const ZIFFER = { 0: 'o', 1: 'i', 3: 'e', 4: 'a', 5: 's', 7: 't' }, VOKAL = 'aeiouyäöü', NAH = { i: 'ey', e: 'i', y: 'i', u: 'o', o: 'u' };
function mitPlatzhalter(wort) {
  const w = wort.replace(/\d+$/, '').replace(/^\d+/, ''); if (w.length < 3) return null;
  const z = w.replace(/[013457]/g, d => ZIFFER[d]); if (z !== w && NAMEN.has(z)) return z;
  const einfach = w.replace(/([a-zäöüß])\1+$/, '$1'); if (einfach !== w && NAMEN.has(einfach)) return einfach;   // „alexx“, „lenaaa“
  const ohne = w.replace(/[._\-*]/g, ''); if (ohne !== w && ohne.length >= 3 && NAMEN.has(ohne)) return ohne;
  if (!/[x*_\-.]/.test(w.slice(1)) || w.length < 4) return null;
  // Kosten: 0 = nur Platzhalter durch Vokal ersetzt, 1 = Platzhalter war überflüssig („laxra“), 2 = dazu ein ähnlicher Vokal („nximi“)
  const treffer = [[], [], []];
  for (const n of NAMEN) {
    if (n.length === w.length && n.length >= 4) {
      let platz = 0, nah = 0, ok = true;
      for (let i = 0; i < n.length && ok; i++) { const a = w[i], b = n[i]; if (a === b) continue; if (i && /[x*_\-.]/.test(a) && VOKAL.includes(b)) platz++; else if ((NAH[a] || '').includes(b)) nah++; else ok = false; }
      if (ok && platz === 1 && nah <= (n.length >= 5 ? 1 : 0)) treffer[nah ? 2 : 0].push(n);
    } else if (n.length >= 4 && n.length === w.length - 1) { for (let i = 1; i < w.length - 1; i++) if (/[x*_\-.]/.test(w[i]) && w.slice(0, i) + w.slice(i + 1) === n) { treffer[1].push(n); break; } }
  }
  for (const t of treffer) if (t.length) return t.length === 1 || w.length >= 5 ? t[0] : null;   // kurze mehrdeutige („lxna“: Lena, Lina, Luna) lieber vorlesen
  return null;
}
export function klarname(benutzer) {
  const roh = String(benutzer || '').replace(/^@/, '').toLowerCase();
  const teile = roh.split(/[^a-zäöüéèçß]+/).filter(t => t.length >= 2);
  for (const t0 of teile) {
    const t = t0.replace(/^x{2,}|x{2,}$/g, '') || t0;            // „xxlea“ → „lea“
    if (NAMEN.has(t)) return gross(t);
    // „laraxo“, „lenachen“: Name + bekannter Anhang
    for (let n = Math.min(t.length - 1, 10); n >= 3; n--) { const a = t.slice(0, n), b = t.slice(n); if (NAMEN.has(a) && ANHANG.test(b)) return gross(a); }
  }
  for (const w of [...roh.split(/[^a-zäöüéèçß0-9*]+/), roh, roh.replace(/[._\-]/g, '')]) { const n = mitPlatzhalter(w); if (n) return gross(n); }
  return null;
}
const gross = t => t.charAt(0).toUpperCase() + t.slice(1);

// Kein Vorname zu erkennen: Nutzernamen ganz vorlesen („aleksander.m“ → „Aleksander“, „wolken_kind22“ → „Wolken kind“). Wörter werden nie abgeschnitten,
// nur unlesbare Reste („_xy22“) fallen weg. Reiner Buchstabensalat würde einzeln buchstabiert: davon höchstens 8 Zeichen.
export function kurzname(benutzer) {
  const roh = String(benutzer || '').replace(/^@/, '').replace(/^x{2,}(?=.{3})|(?<=.{3})x{2,}$/gi, '').replace(/^(?:priv(?:at|ate)?|its|itz|the|real|im|iam|official)[._\-]+(?=.{3})/i, '').replace(/([a-zäöüß]{3,})\d{3,}$/i, '$1').replace(/^[^\p{L}\d]+|[^\p{L}\d]+$/gu, ''); if (roh.length < 2 || /^user\d*$/i.test(roh)) return null;
  const w = roh.split(/[._\-\s]+|(?<=[a-zäöüß]{2})(?=[A-ZÄÖÜ][a-zäöüß]{2})/).map(x => x.replace(/(?<=\p{L}{3})\d{2,}$/u, '')).filter(x => x && !ANHANG.test(x.toLowerCase())), wort = x => /^[\p{L}]{3,}\d{0,2}$/u.test(x) && lesbar(x.toLowerCase().replace(/\d+$/, ''));
  const gut = w.filter(wort); if (!gut.length) return gross(roh.slice(0, 8).replace(/[._\-\s]+/g, ' ').trim());
  let k = gut[0].slice(0, 24); for (const x of gut.slice(1)) { if (k.length + x.length > 20) break; k += ' ' + x; }
  return gross(k.replace(/[._\-\s]+/g, ' ').trim());
}
// So wird ein solcher Name auf Deutsch gelesen: Wörter normal, Buchstabensalat einzeln, Zahlen als Zahl
const BUCHSTABE = { a: 'Ah', b: 'Beh', c: 'Zeh', d: 'Deh', e: 'Eh', f: 'Eff', g: 'Geh', h: 'Hah', i: 'Ih', j: 'Jott', k: 'Kah', l: 'Ell', m: 'Emm', n: 'Enn', o: 'Oh', p: 'Peh', q: 'Kuh', r: 'Err', s: 'Ess', t: 'Teh', u: 'Uh', v: 'Vau', w: 'Weh', x: 'Ix', y: 'Ypsilon', z: 'Zett' };
const lesbar = t => t.length >= 2 && !/[^aeiouyäöü]x[^aeiouyäöü]/.test(t) && /[aeiouyäöüéè]/.test(t) && !(t.length >= 9 ? /[^aeiouyäöüéè]{6,}/ : /[^aeiouyäöüéè]{4,}/).test(t.replace(/sch/g, 's').replace(/ch|ck/g, 'k')) && !(t.length <= 3 && /^[^aeiouyäöü]{2}/.test(t) && !/^(ch|kr|pr|tr|br|dr|fr|gr|bl|fl|kl|pl|sch|st|sp|sk|kn)/.test(t));
export function aussprache(name, zahl) {
  if (NAMEN.has(name.toLowerCase())) return name;
  return (name.toLowerCase().match(/[a-zäöüßéèç]+|\d+/g) || []).map(t => {
    if (/\d/.test(t)) return t.length <= 2 && t[0] !== '0' ? zahl(+t) : [...t].map(z => zahl(+z)).join(' ');
    return lesbar(t) ? gross(t) : [...t].map(b => BUCHSTABE[b] || b).join(' ');
  }).join(' ') || name;
}
