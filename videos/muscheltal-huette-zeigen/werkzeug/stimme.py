# Alle Sprecher (ElevenLabs v3, Regie in Klammern). stimme.py <ausgabe> [Zeilen] [Startwert]
import json,subprocess,base64,sys
from concurrent.futures import ThreadPoolExecutor
ICH='raYPS0b2ZPlIzZWkcD0G';TAUBE='SOYHLrjzK2X1ezoPC6cr';FISCH='JBFqnCBsd6RMkjVDRZzb';KNOLLE='cgSgspJ2msm6clMCkdW9';CHOR=['TX3LPaxmHKxFdv7VOQHJ','IKne3meq5aSn9XLyUdCD','cgSgspJ2msm6clMCkdW9']
T={'S1':(ICH,'[screaming at the top of his lungs, extremely loud] SCHTOPP!!!'),
'S2':(ICH,'[furious screaming, extremely loud, panicked] SCHTOOOPP!!! SCHTOPP!!!'),
'A1':(ICH,'[shouting, excited, out of breath] Eine von diesen Hütten gehört DIR!'),
'A2':(ICH,'[laughing, amazed] Echt jetzt! Hier hat jeder seine eigene. Sogar mit Namen dran!'),
'B1':(ICH,'[excited, mysterious] Du willst deine sehen? [short pause] Dann schreib EIN Wort in die Kommentare: [shouting] HÜTTE!'),
'C1':(ICH,'[excited, happy] Und ich zeig sie dir!'),
'C2':(ICH,'[shouting, overjoyed] ZACK! Da ist sie!'),
'D1':(ICH,'[excited, urging, loud] Also los! Kommentier: HÜTTE!'),
'G1':(KNOLLE,'[tiny, cute, proud, squeaky] Ich hab meine immer dabei!')}
O=sys.argv[1];Z=sys.argv[2].split(',') if len(sys.argv)>2 else list(T);S0=int(sys.argv[3]) if len(sys.argv)>3 else 10
def g(a):
  n,v=a;vo,tx=T[n];b={"text":tx,"model_id":"eleven_v3","language_code":"de","seed":S0+v,"voice_settings":{"stability":0.0 if n in('S1','S2','A1','C2') else .5,"similarity_boost":.8,"style":.35,"use_speaker_boost":True}}
  r=subprocess.run(['curl','-sS','-m','60','https://api.elevenlabs.io/v1/text-to-speech/'+vo+'/with-timestamps?output_format=pcm_24000','-H','xi-api-key: proxy-injected','-H','content-type: application/json','-d',json.dumps(b)],capture_output=True,text=True).stdout
  try:d=json.loads(r)
  except Exception:return n,v,'FEHLER',r[:120]
  if 'audio_base64' not in d:return n,v,r[:200]
  x=base64.b64decode(d['audio_base64']);open(f'{O}/{n}_{v}.pcm','wb').write(x);subprocess.run(f'ffmpeg -y -loglevel error -f s16le -ar 24000 -ac 1 -i {O}/{n}_{v}.pcm {O}/{n}_{v}.wav',shell=True);return n,v,round(len(x)/48000,2)
if __name__=='__main__':
  with ThreadPoolExecutor(4) as ex:
    for r in ex.map(g,[(n,v) for n in Z for v in range(3)]):print(r)
