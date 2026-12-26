# Alle Sprecher (ElevenLabs v3, Regie in Klammern). stimme.py <ausgabe> [Zeilen] [Startwert]
import json,subprocess,base64,sys
from concurrent.futures import ThreadPoolExecutor
ICH='raYPS0b2ZPlIzZWkcD0G';TAUBE='SOYHLrjzK2X1ezoPC6cr';FISCH='JBFqnCBsd6RMkjVDRZzb';KNOLLE='cgSgspJ2msm6clMCkdW9';CHOR=['TX3LPaxmHKxFdv7VOQHJ','IKne3meq5aSn9XLyUdCD','cgSgspJ2msm6clMCkdW9']
T={'S9':(ICH,'[screaming at the top of his lungs, panicked, extremely loud] ALAAARM!!!'),
'A1':(ICH,'[screaming, panicked, extremely loud] Da fällt DEIN HAUS vom HIMMEL!!!'),
'A2':(ICH,'[laughing, amazed, very fast] Eine Kokosnuss mit TÜR! Und mit DEINEM Namen dran!'),
'B1':(ICH,'[excited, proud, very fast] Jeden Tag ziehen hier neue Leute ein!'),
'C1':(ICH,'[excited, mysterious] Du willst auch eine? [shouting] Dann FOLG mir!'),
'C2':(ICH,'[whispering, excited] Heute Nacht wird gebaut...'),
'C3':(ICH,'[shouting, overjoyed] und morgen früh steht deine Hütte!'),
'D1':(ICH,'[excited, urging, very loud, fast] Also FOLG mir und zieh EIN!')}
O=sys.argv[1];Z=sys.argv[2].split(',') if len(sys.argv)>2 else list(T);S0=int(sys.argv[3]) if len(sys.argv)>3 else 10
def g(a):
  n,v=a;vo,tx=T[n];b={"text":tx,"model_id":"eleven_v3","language_code":"de","seed":S0+v,"voice_settings":{"stability":0.0 if n in('S9','A1','C3','D1') else .5,"similarity_boost":.8,"style":.35,"use_speaker_boost":True}}
  r=subprocess.run(['curl','-sS','-m','60','https://api.elevenlabs.io/v1/text-to-speech/'+vo+'/with-timestamps?output_format=pcm_24000','-H','xi-api-key: proxy-injected','-H','content-type: application/json','-d',json.dumps(b)],capture_output=True,text=True).stdout
  try:d=json.loads(r)
  except Exception:return n,v,'FEHLER',r[:120]
  if 'audio_base64' not in d:return n,v,r[:200]
  x=base64.b64decode(d['audio_base64']);open(f'{O}/{n}_{v}.pcm','wb').write(x);subprocess.run(f'ffmpeg -y -loglevel error -f s16le -ar 24000 -ac 1 -i {O}/{n}_{v}.pcm {O}/{n}_{v}.wav',shell=True);return n,v,round(len(x)/48000,2)
if __name__=='__main__':
  with ThreadPoolExecutor(4) as ex:
    for r in ex.map(g,[(n,v) for n in Z for v in range(3)]):print(r)
