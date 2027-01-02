/* 28.12.2026 (Alex): Titel, Erfolge und Berufe passen sich an das im Profil gewählte Geschlecht an (nur wenn man es selbst gewählt hat).
   f = weiblich, m = männlich, d = divers (Schatzjäger:in); ohne Wahl bleibt alles wie bisher. Gemeinsam für Karte, Erfolge- und Berufe-Seite. */
const ANR=(()=>{const E='(?![a-zäöüß\\u00ad/:])',M='([Bb]auarbeiter|[Jj]äger|[Ss]ammler|[Rr]eiter|[Rr]äuber|flieger|fänger|bummler|[Kk]urier|[Pp]endler|[Aa]ngler|[Ss]hopper|bäcker|[Dd]ealer|[Ff]orscher|schwärmer|[Ii]nfluencer|fischer|aufsteher|scheißer|brecher|botschafter|gießer|[Gg]ründer|Tester|[Ff]inder|hüpfer|[Ff]reund|[Ss]pieler|[Dd]etektiv|[Dd]uellant|pilot|[Pp]irat|gegner|Hüter|Bürgermeister|Trainer|Inhaber|[Mm]usiker|Türsteher|Follower)',
 A=new RegExp(M+E,'g'),R=new RegExp(M+'in'+E,'g'),S=new RegExp(M+'[/:]in'+E,'g'),C=new Map();
 return(t,g)=>{if(!t||!(g==='f'||g==='m'||g==='d'))return t;const k=g+t;let v=C.get(k);if(v!=null)return v;
  if(t==='Ballmädchen'||t==='Balljunge'){v=g==='f'?'Ballmädchen':g==='m'?'Balljunge':'Ballkind';C.set(k,v);return v;}
  v=String(t).replace(S,'$1').replace(R,'$1').replace(/Flüsterin/g,'Flüsterer');
  if(g!=='m'){const i=g==='f'?'in':':in';v=v.replace(A,'$1'+i).replace(/Flüsterer(?![a-zäöüß])/g,g==='f'?'Flüsterin':'Flüster:in').replace(/(^|[^A-Za-zÄÖÜäöüß])Pate(?![a-zäöüß])/g,'$1Pat'+i).replace(/bote(?![a-zäöüß])/g,'bot'+i).replace(/Paparazzo/g,g==='f'?'Paparazza':'Paparazzi').replace(/^Erster Follower/,g==='f'?'Erste Follower':'Erste:r Follower');}
  C.set(k,v);return v;};})();
