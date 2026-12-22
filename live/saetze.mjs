// Muschel-Tal LIVE – was Cappy sagt. Für jede Situation mehrere Varianten;
// die zuletzt benutzten werden ausgelassen, damit er sich nicht wiederholt.
// Platzhalter: {name} {namen} {geschenk} {anzahl} {stufe} {anbau} {rest} {projekt} {kasse} {zahl}

const SAETZE = {
  gesundheit: [
    'Danke, {name}! … Du bist stabil.',
  ],
  meloneAntwort: [
    'Haha, {name}, … netter Versuch. Hier ist keine Melone.',
  ],
  meloneName: [
    '{name}, … sei ehrlich, hast du die Melone?',
    '{name}, … du riechst verdächtig nach Melone.',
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
  danke: [
    'Danke, {name}!',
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
  followOhne: [   // Name kann gerade nicht gesprochen werden
    'Da ist gerade jemand nach Muschel-Tal gezogen, vielen Dank!',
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
  ],
  neu: [
    '{name} ist eingezogen! … Willkommen!',
    '{name} ist am Start! … Willkommen!',
  ],
  inselUmzug: [
    '{name} hat jetzt eine eigene Insel! … Das ist wild!',
  ],
  stufe: [
    '{name} hat ein neues Haus! … Stabil!',
    '{name} lässt kochen! … Ein neues Haus!',
  ],
  anbau: [
    '{name} baut {anbau}.',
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
    'Hi, ich bin Cappy! … Willkommen im Muschel-Tal! … Schreib Haus und du bist dabei!',
  ],
  // ---------- Dauer-Moderation („…“ = kurze Sprechpause) ----------
  begruessungHaus: [
    '{gruss}, {name}! … Schreib Haus und du bist dabei!',
  ],
  begruessungHausMehrere: [
    '{gruss}, {namen}! … Schreibt Haus und ihr seid dabei!',
  ],
  begruessungHausOhneMehrere: [
    '{gruss} an alle Neuen! … Schreibt Haus und ihr seid dabei!',
  ],
  begruessungHausOhne: [
    '{gruss} und willkommen! … Schreib Haus und du bist dabei!',
  ],
  begruessungEins: [
    'Willkommen, {name}!',
  ],
  begruessungMehrere: [
    'Hallo {namen}!',
  ],
  rundgang: [
    'Hier wohnt {name}. … Schön hast du es hier!',
    'Hier wohnt {name}. … Richtig nice geworden!',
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
  ],
  countdown10: [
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
    '{name}, … hier ist dein Haus!',
    '{name}, … guck mal, hier wohnst du!',
  ],
  begruessungZurueck: [
    'Willkommen zurück, {name}!',
    '{name} ist wieder da! … Stabil!',
  ],
  begruessungTreu: [
    'Willkommen zurück, {name}! … Du bist hier echt Stammgast.',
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
    '{name} holt sich Platz eins! … No cap, nur Cappy!',
    '{name} holt sich Platz eins! … So viel Aura!',
  ],
  topNeu: [
    '{name} ist jetzt auf Platz {platz}!',
  ],
  topUeberholt: [
    '{name} überholt {zweite}! … Jetzt auf Platz {platz}!',
  ],
  aufruf: [                                                     // einzige Moderation ohne Anlass: Liken, Folgen, Teilen (ohne Versprechen)
    'Teil den LIVE mit deinen Freunden, dann bauen wir zusammen!',
    'Bring deine Freunde mit und teil den LIVE!',
    'Folg muscheltal, dann verpasst du keinen LIVE.',
    'Wer mag, folgt muscheltal.',
  ],
  folgeAufruf: [
    'Folg muscheltal, dann ziehst du auf die echten Muschel-Tal-Inseln und spielst mit!',
    'Dein Haus auf der echten Insel wartet! Folg muscheltal, dann ziehst du ein.',
    'Noch kein Bewohner? Folg muscheltal, dann bekommst du deinen Platz auf der echten Insel!',
    'Pssst, wer muscheltal folgt, zieht auf die Insel und ist bei jedem Spiel dabei!',
  ],
  // Werbung für die Homepage: etwa alle 5 Minuten, höchstens zwei kurze Sätze
  werbung: [
    'Auf muscheltal.de kannst du selbst über die Insel laufen. Geh mal drauf, das ist richtig nice!',
    'Kleiner Tipp von mir: muscheltal.de. Da spielst du selbst und läufst durchs ganze Tal!',
    'Du willst selbst rumlaufen? Dann ab auf muscheltal.de, safe eine gute Idee!',
    'Schon auf muscheltal.de gewesen? Da kannst du spielen und die Insel erkunden. Gönn dir!',
  ],
  // Cappy plaudert, damit es nie still ist. Bewusst wenige, längere Sätze: jeder wird einmal erzeugt und bleibt gespeichert.
  plausch: [
    'Wer gerade reinkommt: Schreib einfach Haus in den Chat, dann bekommst du sofort dein eigenes Haus auf der Insel.',
    'So einfach geht das hier: Du schreibst Haus, und schon baust du mit. Mehr musst du gar nicht wissen.',
    'Schreib ruhig öfter Haus! Jedes Mal wächst dein Haus ein kleines Stück weiter.',
    'Du guckst nur zu? Schreib doch mal Haus, dann stehst du auch auf der Insel. Ich warte hier ganz entspannt.',
    'Es gibt hier fünfhundert verschiedene Häuser. Vom kleinen Anfang bis zum Wunderschloss, das ist schon wild.',
    'Ganz am Ende wartet eine eigene Insel vor der Küste. Bis dahin ist es ein weiter Weg, aber ich glaube an euch.',
    'Dein Haus soll eine andere Farbe haben? Schreib einfach rot, blau, gelb oder grün. Die Krabben streichen sofort los.',
    'Du findest dein Haus nicht? Frag mich einfach: Wo ist mein Haus? Dann fliegen wir zusammen hin.',
    'Ich sitze hier übrigens mit Kopfhörern und Muschelkette. Das ist mein Arbeitsoutfit, und ich fühle es sehr.',
    'Mal ehrlich, gibt es etwas Besseres als Meer, Sonne und ein paar nette Leute im Chat? Ich glaube nicht.',
    'Die Krabben arbeiten heute wieder ohne Pause. Ich habe ihnen Limo angeboten, aber sie wollten lieber einen Helm.',
    'Falls ihr euch fragt, was Capybaras den ganzen Tag machen: baden, essen, chillen. Und ich moderiere noch dazu.',
    'Ich habe heute Morgen meine Muschelkette sortiert. Drei Stunden. Hat sich aber komplett gelohnt.',
    'Kurze Umfrage von mir: Seid ihr eher Team Strand oder Team Pool? Schreibt es mal in den Chat.',
    'Was wäre das Erste, was ihr auf eurer eigenen Insel baut? Ich würde ja eine riesige Badewanne nehmen.',
    'Von wo schaut ihr gerade zu? Vom Sofa, aus dem Bett oder heimlich unter dem Tisch? Ich verrate nichts.',
    'Welches Tier fehlt hier noch auf der Insel? Schreibt mal eure Ideen, ich lese alles mit großem Interesse.',
    'Wenn euer Haus einen Namen hätte, wie würde es heißen? Meins heißt Villa Schnauze, ganz schlicht.',
    'Süß oder salzig? Das ist für mich die wichtigste Frage des Tages, und es gibt keine falsche Antwort.',
    'Was war heute euer schönster Moment? Meiner war definitiv das zweite Frühstück.',
    'Schaut euch mal dieses Wasser an. Da möchte ich am liebsten direkt mit den Kopfhörern reinspringen.',
    'Unten am Muschelplatz plätschert der Brunnen, und irgendwo lacht eine Möwe. Genau so mag ich das.',
    'Ich mag es, wie die Insel jeden Tag voller wird. Am Anfang war hier nur Sand, und jetzt schaut euch das an.',
    'Manche Häuser hier haben mehr Fenster als ich Zähne. Und ich habe wirklich auffällige Zähne.',
    'Ein Freund von mir ist ein Flamingo. Der steht immer auf einem Bein und behauptet, das wäre Training.',
    'Gestern wollte eine Möwe mein Brötchen. Wir haben verhandelt. Sie hat gewonnen.',
    'Capybaras werden übrigens nie hektisch. Wir haben das einmal probiert, war nichts für uns.',
    'Wusstet ihr, dass Capybaras richtig gut schwimmen und sogar tauchen können? Das ist unser geheimes Talent.',
    'Wusstet ihr, dass ein Seestern kein Gehirn hat? Und trotzdem liegt der den ganzen Tag entspannter da als wir alle.',
    'Wusstet ihr, dass Delfine sich gegenseitig beim Namen rufen? Die pfeifen einfach. Ich finde das richtig schön.',
    'Wusstet ihr, dass Krabben seitlich laufen, weil ihre Beine sich so besser bewegen? Sieht trotzdem lustig aus.',
    'Wenn ihr gleich beim Event mitmacht: Einfach das Wort in den Chat schreiben, mehr braucht ihr nicht.',
    'Bei den Events kann jeder mitmachen, auch wenn dein Haus noch ganz klein ist. Also traut euch ruhig.',
    'Gleich kommt bestimmt wieder ein Event. Ich weiß natürlich, welches, aber ich sage kein Wort.',
    'Lockert schon mal die Finger, das nächste Spiel kommt schneller, als man denkt.',
    'Schön, dass ihr da seid. Wirklich. Ohne euch würde ich hier allein mit einer Krabbe reden.',
    'Der Chat ist heute wieder richtig nett. So mag ich das, genau so darf es bleiben.',
    'Falls gerade jemand einen stressigen Tag hatte: Setz dich zu uns, hier ist alles ganz entspannt.',
    'Trinkt zwischendurch mal einen Schluck Wasser. Das sage ich euch als halbes Wassertier.',
    'Rücken gerade, Schultern locker, einmal tief durchatmen. So, und jetzt bauen wir weiter.',
    'Ich überlege, ob ich mir auch ein Haus baue. Aber dann müsste ich ja aus dem Studio raus, und hier ist es so gemütlich.',
    'Wenn du ein Haus richtig cool findest, sag es dem Besitzer ruhig im Chat. Das freut hier jeden.',
    'Schaut mal, wer eure Nachbarn sind. Vielleicht könnt ihr euch gegenseitig etwas Salz ausleihen.',
    'Die Rangliste ist noch lange nicht entschieden. Da kann heute alles passieren, wirklich alles.',
    'Mein Plan für heute: gute Laune, nette Leute und am Ende ein kleines Nickerchen.',
    'Ich habe die Palmen gezählt. Bei hundert bin ich eingeschlafen, aber es sind auf jeden Fall viele.',
    'Hört ihr das auch, wenn es ganz ruhig wird? Das ist das Meer. Oder mein Bauch, ich bin mir nicht sicher.',
    'Meine Kopfhörer sind übrigens aus echter Fantasie und zwei rosa Muscheln. Lowkey das beste Teil im ganzen Studio.',
  ],
  // Während eines Events: kurz, passt zu jedem Spiel, verrät nichts
  plauschEvent: [
    'Einfach in den Chat schreiben, dann seid ihr dabei!',
    'Jeder kann mitmachen, auch wenn du gerade erst reingekommen bist!',
    'Oh, das wird spannend! Ich kaue schon vor Aufregung.',
    'Schaut auf die Tafel, da steht genau, was ihr schreiben müsst.',
    'Kommt schon, da geht noch was!',
    'Ich drücke allen die Pfoten. Und davon habe ich vier!',
    'Nicht lange überlegen, einfach schreiben!',
    'Ich finde es stark, wie ihr hier mitmacht!',
    'Wer hat sich noch nicht getraut? Jetzt ist der Moment!',
    'Das ist ja besser als jedes Fernsehprogramm!',
  ],
  // Lückenfüller, wenn gleich eine feste Ansage kommt
  plauschKurz: [
    'Gleich ist es so weit!',
    'Bleibt dran!',
    'Ich bin so gespannt!',
    'Schön hier, oder?',
    'Seid ihr bereit?',
  ],
  // Falls der Text eines Events nicht gesprochen werden kann (kein Internet/Guthaben): passt immer, Details stehen auf der Tafel
  eventErsatz: [
    'Neues Event! Schaut auf die Tafel und schreibt eure Antwort in den Chat!',
    'Es geht wieder los! Was ihr tun müsst, steht oben auf der Tafel.',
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
