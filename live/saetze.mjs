// Muschel-Tal LIVE – was Cappy sagt. Für jede Situation mehrere Varianten;
// die zuletzt benutzten werden ausgelassen, damit er sich nicht wiederholt.
// Platzhalter: {name} {namen} {geschenk} {anzahl} {stufe} {anbau} {rest} {projekt} {kasse} {zahl}

const SAETZE = {
  gesundheit: [
    'Danke, {name}! Du bist stabil.',
    'Oh, danke dir, {name}!',
    'Danke, {name}, wie lieb!',
  ],
  meloneAntwort: [
    'Neben mir? Ach, {name}, da ist doch nichts.',
    '{name}, ich gucke gerade überall und sehe keine Melone!',
    'Haha, {name}, netter Versuch. Hier ist keine Melone.',
  ],
  meloneName: [
    '{name}, sei ehrlich, hast du die Melone?',
    '{name}, du riechst verdächtig nach Melone.',
    '{name}, hilfst du mir, die Melone zu suchen?',
  ],
  melone: [
    'Leute … riecht das hier nach Melone oder bin ich lost?',
    'Ich schwöre, hier liegt irgendwo eine Melone. Ich rieche sie doch!',
    'Hat jemand Melone gegessen und mir nichts abgegeben? Gar nicht stabil.',
    'Wenn ihr eine Melone seht, sagt mir sofort Bescheid.',
    'Ganz ehrlich, dieser Melonengeruch macht mich fertig.',
    'Ich hab gestern den ganzen Strand abgesucht. Keine Melone. Safe ein Komplott.',
    'Kurze Frage in die Runde: Melone mit Kernen oder ohne?',
    'Mein Traumhaus hätte einen Melonenpool, lowkey genial.',
    'Irgendjemand versteckt hier eine Melone. Ich finde dich.',
    'Meine Nase sagt Melone. Meine Augen sagen nein. Wild.',
    'Wer mir die Melone bringt, hat für immer Aura.',
    'Riecht ihr das auch? So süß, so frisch … Melone!',
  ],
  // Geschenke: immer mit Geschenk-Namen, je wertvoller desto größer der Dank
  danke: [                                                      // Geschenk: nur Danke + Name (ohne Geschenk-Namen)
    'Danke, {name}!',
    'Danke dir, {name}!',
  ],
  geschenkKlein: [
    'Danke {name} für {fuer}!',
    'Danke für {fuer}, {name}!',
    'Lieben Dank für {fuer}, {name}!',
  ],
  geschenkMittel: [
    'Wow! Danke {name} für {fuer}! … Dein Haus wächst!',
    'Vielen Dank für {fuer}, {name}! … Das freut die ganze Insel!',
    '{EinNom} von {name}! … Tausend Dank, das ist super lieb!',
  ],
  geschenkGross: [
    'Wahnsinn! … Danke {name} für {fuer}! … Du bist großartig! … Die Krabben bauen schon an deinem Haus!',
    'Riesigen Dank für {fuer}, {name}! … Was für ein tolles Geschenk! … Die ganze Insel feiert!',
    '{name} schickt {einAkk}! … Danke, danke, danke! … Dein Haus macht einen riesigen Sprung!',
  ],
  geschenkMega: [
    'Ich bin sprachlos! … {name}, vielen, vielen Dank für {fuer}! … Das ist unglaublich! … Das ganze Muschel-Tal feiert dich! … Schaut euch dieses Feuerwerk an!',
    'Alle mal herschauen! … {EinNom} von {name}! … Wahnsinn, tausend Dank! … Du bist eine echte Legende! … Die ganze Insel jubelt für dich!',
  ],
  followEins: [
    '{name} ist gerade nach Muschel-Tal gezogen, vielen Dank!',
  ],
  followMehrere: [
    'Danke fürs Folgen, {namen}!',
    'Willkommen, {namen}!',
  ],
  followZiel: [
    'Noch {rest} Bewohner bis {projekt}!',
    'Nur noch {rest} Bewohner für {projekt}!',
  ],
  hinweis: [
    'Spiel bei den Events mit und sammle Muscheln!',
    'Schreib haus, dann zeige ich dir dein Haus.',
    'Sammle Muscheln durch Events!',
    'Mit Muscheln steigst du in der Rangliste auf.',
    'Schreib haus, dann zeige ich dir dein Haus.',
  ],
  likeDank: [
    'Danke für die vielen Likes, {name}!',
    'Wow, {name}! So viele Likes! Danke!',
    'Like-Regen von {name}! Danke!',
  ],
  teilen: [
    'Danke fürs Teilen, {name}!',
    '{name} hat geteilt! Danke!',
    'Geteilt von {name}! Danke!',
  ],
  neu: [
    '{name} baut das erste Zelt!',
    'Neues Zelt auf der Insel! Willkommen, {name}!',
    '{name} ist eingezogen! Das Zelt steht.',
    'Ein Zelt für {name}! Willkommen!',
    '{name} ist am Start! … Das Zelt steht!',
    'Willkommen, {name}! … Dein Zelt ist safe das schönste!',
  ],
  inselUmzug: [
    'Alter, {name} zieht um! … Auf die eigene Insel vor der Küste!',
    '{name} hat jetzt eine eigene Insel! … Das ist wild!',
  ],
  stufe: [
    '{name} wohnt jetzt in {stufeDativ}!',
    'Neues Haus für {name}! … {stufeName}! … Stabil!',
    '{name} lässt kochen! … Jetzt mit {stufeDativ}!',
    'Glückwunsch, {name}! … {stufeName}!',
  ],
  anbau: [
    '{name} baut {anbau}.',
    '{anbau} für {name}!',
  ],
  zielErreicht: [
    'Geschafft! {zahl} Bewohner! {projekt} ist fertig!',
    'Wahnsinn! {projekt} ist fertig!',
  ],
  projektFertig: [
    'Geschafft! {Projekt} ist fertig!',
    '{Projekt} steht! Danke an alle!',
  ],
  start: [
    'Hi, ich bin Cappy! … Willkommen im Muschel-Tal, los geht es!',
    'Cappy ist live! … Schreibt Zelt und baut mit!',
  ],
  // ---------- Dauer-Moderation („…“ = kurze Sprechpause) ----------
  begruessungZelt: [
    '{gruss}, {name}! … Schreib Zelt, um mitzumachen!',
    '{gruss}, {name}! … Schreib einfach Zelt in den Chat, dann baust du mit!',
    '{gruss}, {name}! … Schreib Zelt in den Chat und du bist am Start!',
  ],
  begruessungZeltMehrere: [
    '{gruss}, {namen}! … Schreibt Zelt, um mitzumachen!',
    '{gruss}, {namen}! … Schreibt Zelt in den Chat, dann baut ihr mit!',
    '{gruss}, {namen}! … Schreibt Zelt in den Chat und ihr seid am Start!',
  ],
  begruessungZeltOhneMehrere: [
    '{gruss} an alle Neuen! … Schreibt Zelt, um mitzumachen!',
    '{gruss} und willkommen! … Schreibt Zelt in den Chat, dann bekommt ihr euer eigenes Zelt!',
  ],
  begruessungZeltOhne: [
    '{gruss}! … Schreib Zelt, um mitzumachen!',
    '{gruss} und willkommen auf der Insel! … Schreib Zelt in den Chat, dann bekommst du dein eigenes Zelt!',
  ],
  begruessungEins: [
    'Hallo {name}!',
    'Willkommen, {name}!',
    'Hey {name}!',
    'Hi {name}!',
  ],
  begruessungMehrere: [
    'Hallo {namen}!',
  ],
  rundgang: [
    'Hier wohnt {name}. {stufeCap}{anbauText}.',
    'Besuch bei {name}! {stufeCap}{anbauText}.',
    'Das ist das Haus von {name}.',
  ],
  tipp: [
    'Schreib pool oder garten für einen Anbau!',
    'Schreib rot oder blau für eine neue Farbe!',
    'Schreib haus, dann zeige ich dein Haus!',
    'Teilt den Stream mit Freunden!',
  ],
  fakt: [
    'Auf der Haupt-Insel steht der Muschelpalast.',
    'Auf der Kokos-Küste sind die Häuser Kokosnüsse!',
    'Auf der Haupt-Insel gibt es eine Bäckerei.',
    'Jeder Follower bekommt in Muschel-Tal eine Hütte.',
  ],
  frage: [
    'Welche Farbe hat euer Traumhaus?',
    'Pool oder Garten? Schreibt es!',
    'Wie gefällt euch die Insel?',
  ],
  rangliste: [
    'Platz eins: {erster}!',
    'Das beste Haus hat {erster}.',
    'Platz zwei: {zweiter}. Wer holt Platz eins?',
  ],
  kasse: [
    '{kasse} Muscheln in der Kasse!',
    'Die Muschelkasse wächst: {kasse}!',
  ],
  ziel: [
    'Noch {rest} Bewohner bis {projekt}!',
    'Bald ist es geschafft!',
  ],
  projekt: [
    '{projekt}: {prozent} Prozent fertig!',
    'Wir bauen {projekt}. {prozent} Prozent!',
  ],
  teaser: [
    'In {zeit} kommt eine Überraschung!',
    'Bleibt dran! Bald gibt es ein Event.',
  ],
  countdown30: [
    'Noch dreißig Sekunden bis zum Event!',
    'Gleich geht es los! … Noch dreißig Sekunden!',
  ],
  countdown10: [
    'Zehn Sekunden! Macht euch bereit!',
    'Zehn Sekunden! … Finger an die Tastatur!',
  ],
  stimmung: [
    'Was für eine schöne Insel!',
    'Die Krabben bauen fleißig!',
    '{aktive} Leute bauen mit!',
    'Herrlich hier!',
  ],
  abend: [
    'Die Laternen sind an.',
    'Gemütlicher Abend auf der Insel.',
  ],
  eventAllgemein: [
    'Macht mit!',
    'Noch {rest} Sekunden!',
    'Jetzt mitmachen!',
    'Los, los, los!',
    'Spannend!',
  ],
  hausZeigen: [
    '{name}, hier ist dein Haus!',
    'Schau mal, {name}, hier ist dein Haus!',
    'Hier wohnst du, {name}! … Hier ist dein Haus!',
    '{name}, guck mal, hier ist dein Haus! … Voll schön, oder?',
  ],
  begruessungZurueck: [
    'Willkommen zurück, {name}!',
    'Schön, dass du wieder da bist, {name}!',
    'Da ist ja {name} wieder!',
    '{name} ist wieder da! … Stabil!',
  ],
  begruessungTreu: [
    '{name}, schon zum {besuche}. Mal da! Danke!',
  ],
  begruessungZurueckMehrere: [
    'Willkommen zurück, {namen}!',
  ],
  baustelleZeigen: [
    'Hier entsteht {ein}!',
    'Die Baustelle! {prozent} Prozent!',
    '{Projekt} wächst!',
  ],
  topEins: [
    'Neuer Platz eins: {name}!',
    'Wechsel an der Spitze: {name}!',
    '{name} holt sich Platz eins! … No cap, nur Cappy!',
    'Platz eins geht an {name}! … So viel Aura!',
  ],
  topNeu: [
    '{name} ist jetzt auf Platz {platz}!',
    'Neu auf Platz {platz}: {name}!',
    '{name} ist neu in den Top fünf! … Platz {platz}!',
  ],
  topUeberholt: [
    '{name} überholt {zweite} und ist jetzt auf Platz {platz}!',
    '{name} zieht an {zweite} vorbei! … Platz {platz}!',
    'Überholt! … {name} ist jetzt auf Platz {platz}!',
    '{name} schnappt sich Platz {platz}! … {zweite}, das kannst du nicht so stehen lassen!',
  ],
  aufruf: [                                                     // einzige Moderation ohne Anlass: Liken, Folgen, Teilen (ohne Versprechen)
    'Teil den LIVE mit deinen Freunden, dann bauen wir zusammen!',
    'Bring deine Freunde mit und teil den LIVE!',
    'Folg muscheltal, dann verpasst du keinen LIVE.',
    'Wer mag, folgt muscheltal.',
  ],
  folgeAufruf: [
    'Folg muscheltal, dann ziehst du auf die echten Muschel-Tal-Inseln und spielst mit!',
    'Wer muscheltal folgt, wird Bewohner der echten Muschel-Tal-Insel! … Und ist beim Spiel dabei!',
    'Dein Haus auf der echten Insel wartet! … Folg muscheltal, dann ziehst du ein.',
    'Mit einem Folgen ziehst du auf die Muschel-Tal-Inseln! … Und machst beim großen Inselspiel mit!',
    'Noch kein Bewohner? … Folg muscheltal, dann bekommst du deinen Platz auf der echten Insel!',
    'Folg muscheltal! … Dann wohnst du auf den Muschel-Tal-Inseln und baust mit uns weiter!',
    'Die echte Muschel-Tal-Insel sucht neue Bewohner! … Folg muscheltal und zieh ein!',
    'Pssst … wer muscheltal folgt, zieht auf die Insel und ist bei jedem Spiel dabei!',
  ],
  eventNoch10: [
    'Noch zehn Sekunden!',
  ],
};

const zuletzt = {};
export function satz(art, werte = {}) {
  const liste = SAETZE[art]; if (!liste) return '';
  const weg = zuletzt[art] || [];
  let frei = liste.map((_, i) => i).filter(i => !weg.includes(i));
  if (!frei.length) frei = liste.map((_, i) => i);                  // Gruppen mit nur einem Satz: einfach wiederholen
  const i = frei[Math.floor(Math.random() * frei.length)];
  zuletzt[art] = [i, ...weg].slice(0, Math.floor(liste.length / 2));
  return liste[i].replace(/\{(\w+)\}/g, (_, k) => werte[k] ?? '');
}
export const namenListe = n => n.length > 1 ? `${n.slice(0, -1).join(', ')} und ${n.at(-1)}` : n[0];
// Alle Sätze ohne Platzhalter (werden beim Start vorab als Sprachdatei erzeugt)
export const festeSaetzeAus = gruppen => gruppen.flatMap(g => SAETZE[g] || []).filter(t => !t.includes('{'));
export const festeSaetze = () => Object.values(SAETZE).flat().filter(t => !t.includes('{'));
