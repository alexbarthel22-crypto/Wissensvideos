# Tag 12: Cappy trocken, Taube Günther, Señor Smash, Erzähler (ElevenLabs v3). stimme.py <ausgabe> [Zeilen] [Startwert]
import json,subprocess,base64,sys
from concurrent.futures import ThreadPoolExecutor
ICH='raYPS0b2ZPlIzZWkcD0G';CAP='CoFoB7a7PXA8RBsMHbua';TAUBE='SOYHLrjzK2X1ezoPC6cr';SM='JBFqnCBsd6RMkjVDRZzb'
T={'H1':(CAP,'[deadpan, very calm, dry] Fragt nicht. [short pause] Im Palast steckt ein Fischpopo.'),
'V1':(CAP,'[bossy, excited, loud] Alle zehn an die Flosse! [shouting, straining] HAU! [short pause] RUCK!'),
'K2':(TAUBE,'[smug, cheeky, singing] Tschüssi!'),
'K1':(CAP,'[shocked, shouting] Er hat die KRONE! [panicking, fast] Ohne Krone kein Palast-Fest! Und das ist HEUTE!'),
'S1':(SM,'[deep, mysterious, confident] Ich hab ihn.'),
'S2':(CAP,'[deadpan, dry] Das war Oma.'),
'W1':(CAP,'[deadpan, resigned, sighing] Ja, toll. Jetzt ist er im Wasser.'),
'W2':(ICH,'[excited, fast, clear] Den Kronen-Karpfen fängst du nur HEUTE! Von neunzehn bis zwanzig Uhr, am Angelsteg vom Weltenbaum!'),
'P1':(ICH,'[ecstatic, loud] Um neunzehn Uhr steigt das PALAST-FEST! [urgent] Nur EINE Stunde! Und den Fest-Sticker gibt es NUR dann!'),
'P2':(ICH,'[excited, inviting, fast] Einloggen auf muscheltal punkt de und mitfeiern!'),
'M1':(CAP,'[excited, urging, fast] Wer holt die Krone zurück? Schreib ICH! Und markier deine Angel-Crew!'),
'O1':(CAP,'[delighted, loud] Oma hat einen! [worried, slow] Oma. [panicking] Nicht so fest!')}
O=sys.argv[1];Z=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2]!='-' else list(T);S0=int(sys.argv[3]) if len(sys.argv)>3 else 10
def g(a):
  n,v=a;vo,tx=T[n];b={"text":tx,"model_id":"eleven_v3","language_code":"de","seed":S0+v,"voice_settings":{"stability":0.0 if n in('V1','K1') else .5,"similarity_boost":.8,"style":.35,"use_speaker_boost":True}}
  r=subprocess.run(['curl','-sS','-m','60','https://api.elevenlabs.io/v1/text-to-speech/'+vo+'/with-timestamps?output_format=pcm_24000','-H','xi-api-key: proxy-injected','-H','content-type: application/json','-d',json.dumps(b)],capture_output=True,text=True).stdout
  try:d=json.loads(r)
  except Exception:return n,v,'FEHLER',r[:120]
  if 'audio_base64' not in d:return n,v,r[:200]
  x=base64.b64decode(d['audio_base64']);open(f'{O}/{n}_{v}.pcm','wb').write(x);subprocess.run(f'ffmpeg -y -loglevel error -f s16le -ar 24000 -ac 1 -i {O}/{n}_{v}.pcm {O}/{n}_{v}.wav',shell=True);return n,v,round(len(x)/48000,2)
if __name__=='__main__':
  with ThreadPoolExecutor(4) as ex:
    for r in ex.map(g,[(n,v) for n in Z for v in range(3)]):print(r)
