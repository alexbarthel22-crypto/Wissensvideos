# Tag 10: Erzähler und Cappy (ElevenLabs v3, Regie in Klammern). stimme.py <ausgabe> [Zeilen] [Startwert]
import json,subprocess,base64,sys
from concurrent.futures import ThreadPoolExecutor
ICH='raYPS0b2ZPlIzZWkcD0G';CAP='CoFoB7a7PXA8RBsMHbua'
T={'H1':(CAP,'[screaming, panicked, high-pitched] HILFE! Meine Laterne nimmt mich MIT!'),
'M1':(CAP,'[suddenly calm, delighted] Oh, schöne Aussicht! [proud, fast] Das ist Muschel-Tal: ein kostenloses Spiel, und jeder Follower bekommt hier seine eigene Hütte!'),
'L1':(ICH,'[thrilled, announcing, loud, fast] Und gerade ist LATERNENFEST! Schreib deinen Wunsch für zweitausendsiebenundzwanzig auf und lass ihn fliegen. Jeden Tag einen, nur bis zweiter Januar, zwölf Uhr!'),
'W1':(CAP,'[warm, touched] Mein Wunsch? Dass ALLE da sind! [confused, suspicious] Moment ... fliegt die mich etwa zu ihnen?!'),
'Z1':(CAP,'[shouting, frantic, fast] Festhalten! Du auch! Und du! [shocked] ZEHN Stück?!'),
'D1':(CAP,'[straining, groaning, deadpan] Wer hat hier so viel DÖNER gegessen?'),
'F1':(CAP,'[screaming, falling] AAAAAAAH!'),
'F2':(CAP,'[proud, out of breath, relieved] Pünktlich!'),
'S1':(ICH,'[ecstatic, shouting, loud, fast] SILVESTER-PARTY auf allen Inseln! Vom dreißigsten Dezember bis zweiten Januar, jeweils zwölf Uhr!'),
'C1':(ICH,'[amazed, loud] Und DAS ist für dich! [excited, fast, clear] Auf muscheltal punkt de einloggen, Muschel-Taler antippen, ganz nach unten, Code eingeben, einlösen!'),
'K1':(CAP,'[greedy, excited, delighted] Und da ist sogar ein GLÜCKSKEKS drin! [crunching, mouth full] Mmmh!'),
'N1':(CAP,'[excited, urging, fast] Wer soll dein NACHBAR werden? Markier deine Freunde! [shouting with joy, fast] Folgt mir, und morgen früh stehen eure Hütten!'),
'E1':(CAP,'[happy, confident, relaxed] So, neuer Wunsch! Und diesmal lass ich rechtzeitig lo-')}
O=sys.argv[1];Z=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2]!='-' else list(T);S0=int(sys.argv[3]) if len(sys.argv)>3 else 10
def g(a):
  n,v=a;vo,tx=T[n];b={"text":tx,"model_id":"eleven_v3","language_code":"de","seed":S0+v,"voice_settings":{"stability":0.0 if n in('H1','Z1','F1') else .5,"similarity_boost":.8,"style":.35,"use_speaker_boost":True}}
  r=subprocess.run(['curl','-sS','-m','60','https://api.elevenlabs.io/v1/text-to-speech/'+vo+'/with-timestamps?output_format=pcm_24000','-H','xi-api-key: proxy-injected','-H','content-type: application/json','-d',json.dumps(b)],capture_output=True,text=True).stdout
  try:d=json.loads(r)
  except Exception:return n,v,'FEHLER',r[:120]
  if 'audio_base64' not in d:return n,v,r[:200]
  x=base64.b64decode(d['audio_base64']);open(f'{O}/{n}_{v}.pcm','wb').write(x);subprocess.run(f'ffmpeg -y -loglevel error -f s16le -ar 24000 -ac 1 -i {O}/{n}_{v}.pcm {O}/{n}_{v}.wav',shell=True);return n,v,round(len(x)/48000,2)
if __name__=='__main__':
  with ThreadPoolExecutor(4) as ex:
    for r in ex.map(g,[(n,v) for n in Z for v in range(3)]):print(r)
