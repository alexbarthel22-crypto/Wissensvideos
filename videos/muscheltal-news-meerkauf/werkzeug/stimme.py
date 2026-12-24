# Cappys Stimme: gleiche ElevenLabs-Stimme wie im LIVE, hier mit dem ausdrucksstarken Modell (Regie in eckigen Klammern). stimme.py <ausgabe> [Zeilen] [Startwert]
import json,subprocess,base64,sys,re
from concurrent.futures import ThreadPoolExecutor
T={'L1':'[shouting, excited news anchor] EILMELDUNG aus Muschel-Tal!',
'L2':'[excited, very fast] Im Meerkauf kannst du ab sofort einkaufen! Angel-Köder, Fähren-Tickets und mehr!',
'L3':'[amazed, very fast] Und auch neu: die Bizeps-Bucht, unser Gym im Meer!',
'L4':'[enthusiastic, fast] Entdeck alles selbst, auf muscheltal punkt de!'}
O=sys.argv[1];Z=sys.argv[2].split(',') if len(sys.argv)>2 else list(T);S0=int(sys.argv[3]) if len(sys.argv)>3 else 10
def g(a):
  n,v=a;b={"text":T[n],"model_id":"eleven_v3","language_code":"de","seed":S0+v,"voice_settings":{"stability":0.0 if n in('L1',) else .5,"similarity_boost":.8,"style":.35,"use_speaker_boost":True}}
  r=subprocess.run(['curl','-sS','-m','60','https://api.elevenlabs.io/v1/text-to-speech/CoFoB7a7PXA8RBsMHbua/with-timestamps?output_format=pcm_24000','-H','xi-api-key: proxy-injected','-H','content-type: application/json','-d',json.dumps(b)],capture_output=True,text=True).stdout
  try:d=json.loads(r)
  except Exception:return n,v,'FEHLER',r[:120]
  if 'audio_base64' not in d:return n,v,r[:200]
  open(f'{O}/{n}_{v}.pcm','wb').write(base64.b64decode(d['audio_base64']));subprocess.run(f'ffmpeg -y -loglevel error -f s16le -ar 24000 -ac 1 -i {O}/{n}_{v}.pcm {O}/{n}_{v}.wav',shell=True);return n,v,round(len(base64.b64decode(d['audio_base64']))/48000,2)
if __name__=='__main__':
  with ThreadPoolExecutor(4) as ex:
    for r in ex.map(g,[(n,v) for n in Z for v in range(3)]):print(r)
