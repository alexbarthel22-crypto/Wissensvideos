# Tag 9: Erzähler und Cappy (ElevenLabs v3, Regie in Klammern). stimme.py <ausgabe> [Zeilen] [Startwert]
import json,subprocess,base64,sys
from concurrent.futures import ThreadPoolExecutor
ICH='raYPS0b2ZPlIzZWkcD0G';CAP='CoFoB7a7PXA8RBsMHbua'
T={'H1':(CAP,'[screaming, panicked, shocked] WO sind die ALLE hin?!'),
'A1':(CAP,'[panicked, shouting, fast] Zehn Hütten, und ALLE leer!'),
'B1':(ICH,'[excited, fast, loud] Zum Glück gibt es jetzt das VERMISSTEN-BRETT! Hol jemanden zurück, und ihr bekommt BEIDE dreißig Muschel-Taler!'),
'A2':(ICH,'[shocked, loud, fast] Sogar die BESTE PERSON ist weg!'),
'A3':(CAP,'[gasps, suspicious] Und was ist DAS? [amazed] Ein GOLDENER Tennisball!'),
'S1':(CAP,'[accusing, dramatic, loud] Senjor Smäsch! Der hat ein MOTIV!'),
'S2':(ICH,'[mysterious, dramatic] Ihn zu besiegen ist fast unmöglich. [thrilled, shouting] Aber FÜNF von euch haben es geschafft!'),
'V1':(CAP,'[excited, fast] Lana! Unser neues Ballmädchen! [whispering, suspicious] War ER es?'),
'P0':(CAP,'[scared, whispering, slow] Der Palast ...'),
'P1':(ICH,'[many people shouting with joy] ÜBERRASCHUNG!!!'),
'P1b':(CAP,'[shouting with joy] ÜBERRASCHUNG!!!'),
'P2':(CAP,'[amazed, laughing, loud] Ihr bereitet heimlich das PALAST-FEST vor?!'),
'F1':(ICH,'[thrilled, announcing, loud, fast] Lucia hat entschieden: Samstag, zweiter Januar, neunzehn Uhr! Nur EINE Stunde!'),
'F2':(ICH,'[excited, fast] Schnapp dir den Fest-Sticker und den Kronen-Karpfen. Den gibt es NUR dann!'),
'G1':(ICH,'[excited, fast, warm] Und das ist für DICH: Code WEIHNACHT sechsundzwanzig! Auf muscheltal punkt de deine Muschel-Taler antippen, ganz nach unten, eingeben!'),
'Q1':(CAP,'[cheeky, fast, proud] Fragen? Tipp auf mein Gesicht! [whispering, mysterious, fast] Und in meinem Chat steckt ein geheimer Erfolg! [giggles] Mmmh, lecker!'),
'E1':(CAP,'[excited, urging, fast] Und DEINE Hütte? [shouting with joy, fast] Folg mir, und morgen früh steht sie da! Dann spiel mit auf muscheltal punkt de!'),
'E2':(CAP,'[proud, relaxed, yawning] Fall gelöst! Alle zu Hause. Licht aus, gute Na-')}
O=sys.argv[1];Z=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2]!='-' else list(T);S0=int(sys.argv[3]) if len(sys.argv)>3 else 10
def g(a):
  n,v=a;vo,tx=T[n];b={"text":tx,"model_id":"eleven_v3","language_code":"de","seed":S0+v,"voice_settings":{"stability":0.0 if n in('H1','A1','P1','P1b') else .5,"similarity_boost":.8,"style":.35,"use_speaker_boost":True}}
  r=subprocess.run(['curl','-sS','-m','60','https://api.elevenlabs.io/v1/text-to-speech/'+vo+'/with-timestamps?output_format=pcm_24000','-H','xi-api-key: proxy-injected','-H','content-type: application/json','-d',json.dumps(b)],capture_output=True,text=True).stdout
  try:d=json.loads(r)
  except Exception:return n,v,'FEHLER',r[:120]
  if 'audio_base64' not in d:return n,v,r[:200]
  x=base64.b64decode(d['audio_base64']);open(f'{O}/{n}_{v}.pcm','wb').write(x);subprocess.run(f'ffmpeg -y -loglevel error -f s16le -ar 24000 -ac 1 -i {O}/{n}_{v}.pcm {O}/{n}_{v}.wav',shell=True);return n,v,round(len(x)/48000,2)
if __name__=='__main__':
  with ThreadPoolExecutor(4) as ex:
    for r in ex.map(g,[(n,v) for n in Z for v in range(3)]):print(r)
