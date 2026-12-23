# Cappys Stimme: gleiche ElevenLabs-Stimme und gleiche Werte wie im LIVE (live/eleven-stimme.mjs)
import json,subprocess,base64
from concurrent.futures import ThreadPoolExecutor
T={'L1':'Ich bin gerade live und baue mit euch die Live-Insel!','L2':'Wenn du das siehst: Komm rein!','L3':'Öhm, das Haus stand eben noch nicht da.','L4':'Einfach rechts auf mein Profilbild tippen!','L5':'Moment … riecht das hier nach Melone?','L6':'Egal! Profilbild, rechts, tippen!','L7':'Ich freu mich auf dich!'}
def g(a):
  n,v=a;k=list(T);i=k.index(n)
  b={"text":T[n],"model_id":"eleven_flash_v2_5","language_code":"de","seed":10+v,"voice_settings":{"stability":.4,"similarity_boost":.8,"style":.35,"use_speaker_boost":True}}
  r=subprocess.run(['curl','-sS','-m','45','https://api.elevenlabs.io/v1/text-to-speech/CoFoB7a7PXA8RBsMHbua/with-timestamps?output_format=pcm_24000','-H','xi-api-key: proxy-injected','-H','content-type: application/json','-d',json.dumps(b)],capture_output=True,text=True).stdout
  d=json.loads(r)
  if 'audio_base64' not in d:return n,v,r[:200]
  open(f'assets/voice/{n}_{v}.pcm','wb').write(base64.b64decode(d['audio_base64']));json.dump(d['alignment'],open(f'assets/voice/{n}_{v}.json','w'))
  return n,v,round(d['alignment']['character_end_times_seconds'][-1],2)
if __name__=='__main__':
  with ThreadPoolExecutor(3) as ex:
    for r in ex.map(g,[(n,v) for n in T for v in range(2)]):print(r)
