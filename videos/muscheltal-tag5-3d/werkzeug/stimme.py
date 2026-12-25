# Alle Sprecher (ElevenLabs v3, Regie in Klammern). stimme.py <ausgabe> [Zeilen] [Startwert]
import json,subprocess,base64,sys
from concurrent.futures import ThreadPoolExecutor
ICH='raYPS0b2ZPlIzZWkcD0G';TAUBE='SOYHLrjzK2X1ezoPC6cr';FISCH='JBFqnCBsd6RMkjVDRZzb';KNOLLE='cgSgspJ2msm6clMCkdW9';CHOR=['TX3LPaxmHKxFdv7VOQHJ','IKne3meq5aSn9XLyUdCD','cgSgspJ2msm6clMCkdW9']
T={'H1':(ICH,'[screaming in panic, extremely loud] ACHTUNG!!! EINHORN!!!'),
'H1b':(ICH,'[yelling at the top of his lungs] Achtung! EIIIN-HORN!!'),
'H2':(ICH,'[breathless, laughing in disbelief] Buddiesmum wollte ein Einhorn aufs Dach. [short pause] Jetzt STECKT es drin!'),
'H3':(ICH,'[amazed, excited] Kein Witz! Das Horn siehst du wirklich, auf muscheltal punkt de!'),
'T5':(ICH,'[excited, loud] Tag FÜNF! Und eure Wünsche eskalieren komplett!'),
'M1':(ICH,'[excited] Dilara und Luisa wollen in den Meerkauf? [shouting] ZACK! Eingestellt! Alle beide!'),
'M2':(ICH,'[excited, fast] Und NEU: Da kannst du jetzt echt einkaufen! Zur Tür laufen, Regal ansehen, mit Muschel-Talern zahlen, fertig!'),
'S1':(ICH,'[curious, suspicious] Köder. Tickets. Eine SCHAUFEL? [confused] Wozu denn bitte eine Schaufel?'),
'S2':(ICH,'[whispering, mysterious] Weil irgendwo auf Kokos-Küste eine Schatzkarte liegt. [short pause] Psst! Mehr sag ich nicht!'),
'A1':(ICH,'[excited, friendly] Und jetzt zu DIR! Muschelpass öffnen, auf dein Bild tippen, Hautfarbe aussuchen!'),
'A2':(ICH,'[cheerful] Neue Haare? Ab zu Föhn und Flut! [laughing] Okay, vielleicht nicht die!'),
'A3':(ICH,'[cheerful] Neues Outfit? Coast and Cotton!'),
'A4':(ICH,'[excited] Und Rahmen, Titel und Hintergrund für dein Profil gibts im Muschel-Shop!'),
'E1':(ICH,'[excited, urging] Du willst mitspielen? Dann folg mir und kommentier: EINZUG! Deine Hütte wird über Nacht gebaut!'),
'E2':(ICH,'[happy, energetic] Und dann ab auf muscheltal punkt de!'),
'G1':(FISCH,'[deep, polite, embarrassed] Ähm. Entschuldigung? Kann mich mal jemand rausziehen?')}
O=sys.argv[1];Z=sys.argv[2].split(',') if len(sys.argv)>2 else list(T);S0=int(sys.argv[3]) if len(sys.argv)>3 else 10
def g(a):
  n,v=a;vo,tx=T[n];b={"text":tx,"model_id":"eleven_v3","language_code":"de","seed":S0+v,"voice_settings":{"stability":0.0 if n in('H1','H1b','S2') else .5,"similarity_boost":.8,"style":.35,"use_speaker_boost":True}}
  r=subprocess.run(['curl','-sS','-m','60','https://api.elevenlabs.io/v1/text-to-speech/'+vo+'/with-timestamps?output_format=pcm_24000','-H','xi-api-key: proxy-injected','-H','content-type: application/json','-d',json.dumps(b)],capture_output=True,text=True).stdout
  try:d=json.loads(r)
  except Exception:return n,v,'FEHLER',r[:120]
  if 'audio_base64' not in d:return n,v,r[:200]
  x=base64.b64decode(d['audio_base64']);open(f'{O}/{n}_{v}.pcm','wb').write(x);subprocess.run(f'ffmpeg -y -loglevel error -f s16le -ar 24000 -ac 1 -i {O}/{n}_{v}.pcm {O}/{n}_{v}.wav',shell=True);return n,v,round(len(x)/48000,2)
if __name__=='__main__':
  with ThreadPoolExecutor(4) as ex:
    for r in ex.map(g,[(n,v) for n in Z for v in range(3)]):print(r)
