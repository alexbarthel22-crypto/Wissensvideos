# Tag 11: Cappy trocken, Taube Günther, Señor Smash, Erzähler (ElevenLabs v3). stimme.py <ausgabe> [Zeilen] [Startwert]
import json,subprocess,base64,sys
from concurrent.futures import ThreadPoolExecutor
ICH='raYPS0b2ZPlIzZWkcD0G';CAP='CoFoB7a7PXA8RBsMHbua';TAUBE='SOYHLrjzK2X1ezoPC6cr';SM='JBFqnCBsd6RMkjVDRZzb'
T={'H1':(CAP,'[deadpan, very calm, dry] Also. [short pause] Der Mond ist kaputt.'),
'S1':(CAP,'[deadpan, dry, slightly annoyed] Senjor Smäsch hat aufgeschlagen.'),
'S2':(SM,'[deep, mysterious, embarrassed] Ups.'),
'E1':(CAP,'[mildly surprised] Oh! Da war ein ERFOLG drin! [excited, fast] SILVESTER! Den gibt es nur HEUTE! Einloggen auf muscheltal punkt de reicht!'),
'U1':(CAP,'[deadpan, dramatic] Ohne Mond keine Mitternacht. Ohne Mitternacht kein zweitausendsiebenundzwanzig!'),
'G1':(TAUBE,'[whispering, shady, conspiratorial] Psst! Mond. Gebraucht.'),
'G2':(CAP,'[outraged] Der ist aus KÄSE!'),
'G3':(TAUBE,'[shrugging, dry] Darum gebraucht.'),
'V1':(CAP,'[relieved, joyful, loud] Da seid ihr ja! [urgent, fast] Wir brauchen einen MOND! SOFORT!'),
'O1':(CAP,'[deadpan, dry] Oma hält. [short pause] Aber sie blendet.'),
'K1':(CAP,'[thoughtful, dry] Der ist krumm. [excited] Der ist PERFEKT! [shouting] SMÄSCH!'),
'N1':(ICH,'[shouting, excited, countdown, loud] DREI! ZWEI! EINS!'),
'N3':(CAP,'[shouting, excited, countdown, loud] DREI! ZWEI! EINS!'),
'N2':(CAP,'[ecstatic, shouting with joy] FROHES NEUES JAHR! [amazed] Und der Mond hat einen CODE!'),
'C1':(ICH,'[excited, fast, clear] Auf muscheltal punkt de einloggen, Muschel-Taler antippen, ganz nach unten, Code eingeben, einlösen!'),
'K2':(CAP,'[delighted, excited] Und du kriegst deinen eigenen GLÜCKSKEKS! [reading aloud, deadpan] In meinem steht: Kauf Oma einen Helm.'),
'F1':(CAP,'[excited, urging, fast] Wer soll zweitausendsiebenundzwanzig neben dir wohnen? Markier deine Freunde! [shouting with joy, fast] Folgt mir, und morgen früh stehen eure Hütten!'),
'E2':(CAP,'[relaxed, satisfied, sighing] So. Jetzt kann wirklich nichts mehr ...')}
O=sys.argv[1];Z=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2]!='-' else list(T);S0=int(sys.argv[3]) if len(sys.argv)>3 else 10
def g(a):
  n,v=a;vo,tx=T[n];b={"text":tx,"model_id":"eleven_v3","language_code":"de","seed":S0+v,"voice_settings":{"stability":0.0 if n in('N1','N3') else .5,"similarity_boost":.8,"style":.35,"use_speaker_boost":True}}
  r=subprocess.run(['curl','-sS','-m','60','https://api.elevenlabs.io/v1/text-to-speech/'+vo+'/with-timestamps?output_format=pcm_24000','-H','xi-api-key: proxy-injected','-H','content-type: application/json','-d',json.dumps(b)],capture_output=True,text=True).stdout
  try:d=json.loads(r)
  except Exception:return n,v,'FEHLER',r[:120]
  if 'audio_base64' not in d:return n,v,r[:200]
  x=base64.b64decode(d['audio_base64']);open(f'{O}/{n}_{v}.pcm','wb').write(x);subprocess.run(f'ffmpeg -y -loglevel error -f s16le -ar 24000 -ac 1 -i {O}/{n}_{v}.pcm {O}/{n}_{v}.wav',shell=True);return n,v,round(len(x)/48000,2)
if __name__=='__main__':
  with ThreadPoolExecutor(4) as ex:
    for r in ex.map(g,[(n,v) for n in Z for v in range(3)]):print(r)
