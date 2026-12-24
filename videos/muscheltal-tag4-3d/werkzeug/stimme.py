# Erzähler-Stimme der Tag-Reihe (ElevenLabs v3, Regie in Klammern). stimme.py <ausgabe> [Zeilen] [Startwert]
import json,subprocess,base64,sys,re
from concurrent.futures import ThreadPoolExecutor
T={'L1':'[screaming, terrified] GEORG, LAUF!',
'L2':'[ecstatic, fast] Georg wollte einen Döner aufs Dach. [shouting] ZACK, da liegt er! [laughing] Echt! Schau nach auf muscheltal punkt de!',
'L5':'[very excited] Heute ist Tag VIER, es ist Heiligabend, und es hagelt Wünsche!',
'L6':'[excited, fast] Emsi will ins Matcha Café? Zack, Emsi übernimmt die LEITUNG!',
'L7':'[excited, fast] Basti will in die Bizeps-Bucht? Zack, neu im TEAM!',
'L8':'[excited, fast] Und Baddies-Mamm übernimmt den Salon Föhn und Flut!',
'L8b':'[excited, fast] Loggt euch auf muscheltal punkt de ein, dann seht ihr euren neuen JOB!',
'L9':'[in awe, excited] Und jetzt ab nach Winter-Herz! Die Fahrt dahin ist KOSTENLOS! Schlittschuh laufen, Karussell fahren, rodeln!',
'L9b':'[whispering, mysterious] Und irgendwo dort versteckt sich ein GEHEIMER Erfolg.',
'LH':'[urgent, excited] Und nur HEUTE, an Heiligabend: Einloggen, und du bekommst einen besonderen Erfolg! [shouting] Morgen ist er weg!',
'L10':'[gasps, whispering] Moment. Da liegt noch ein Geschenk. [excited] Für DICH! Der Geheimcode: WEIHNACHT sechsundzwanzig!',
'L11':'[excited, fast] Auf muscheltal punkt de tippst du auf deine Muscheltaler, scrollst ganz nach unten, Code eingeben, und die Überraschung gehört dir!',
'L12':'[very excited] Und was wünschst DU dir? Schreib es JETZT in die Kommentare, und dein Wunsch wird erfüllt!',
'L13':'[warm, happy] Folg mir, zieh ein, und spiel mit auf muscheltal punkt de. Frohe Weihnachten!',
'L14':'[nervous] Äh, Leute? [panicked, shouting] Wer hat sich die RIESEN-PIZZA gewünscht?!'}
O=sys.argv[1];Z=sys.argv[2].split(',') if len(sys.argv)>2 else list(T);S0=int(sys.argv[3]) if len(sys.argv)>3 else 10
def g(a):
  n,v=a;b={"text":T[n],"model_id":"eleven_v3","language_code":"de","seed":S0+v,"voice_settings":{"stability":0.0 if n in('L1','L2','LH','L14') else .5,"similarity_boost":.8,"style":.35,"use_speaker_boost":True}}
  r=subprocess.run(['curl','-sS','-m','60','https://api.elevenlabs.io/v1/text-to-speech/raYPS0b2ZPlIzZWkcD0G/with-timestamps?output_format=pcm_24000','-H','xi-api-key: proxy-injected','-H','content-type: application/json','-d',json.dumps(b)],capture_output=True,text=True).stdout
  try:d=json.loads(r)
  except Exception:return n,v,'FEHLER',r[:120]
  if 'audio_base64' not in d:return n,v,r[:200]
  open(f'{O}/{n}_{v}.pcm','wb').write(base64.b64decode(d['audio_base64']));subprocess.run(f'ffmpeg -y -loglevel error -f s16le -ar 24000 -ac 1 -i {O}/{n}_{v}.pcm {O}/{n}_{v}.wav',shell=True);return n,v,round(len(base64.b64decode(d['audio_base64']))/48000,2)
if __name__=='__main__':
  with ThreadPoolExecutor(4) as ex:
    for r in ex.map(g,[(n,v) for n in Z for v in range(3)]):print(r)
