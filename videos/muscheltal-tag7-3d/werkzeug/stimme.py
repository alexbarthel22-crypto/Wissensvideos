# Tag 7: Erzähler und Cappy (ElevenLabs v3, Regie in Klammern). stimme.py <ausgabe> [Zeilen] [Startwert]
import json,subprocess,base64,sys
from concurrent.futures import ThreadPoolExecutor
ICH='raYPS0b2ZPlIzZWkcD0G';CAP='CoFoB7a7PXA8RBsMHbua'
T={'H1':(CAP,'[screaming at the top of her lungs, panicked] ALAAAARM!!! ALAAAARM!!!'),
'H2':(ICH,'[shouting, breathless, thrilled] EINE WOCHE online! Und die Insel ist AUSSER KONTROLLE!'),
'C1':(CAP,'[panicked, whining, fast] Ich hab nur EIN Nickerchen gemacht!'),
'T7':(ICH,'[laughing, excited, fast] Das verrückteste Spiel auf TikTok! Und ihr seid komplett AUSGERASTET!'),
'W1':(ICH,'[excited, fast] Und eure Wünsche? Miriam wollte hinter die Bar im Kokos. [shouting] ZACK! Erfüllt!'),
'C2':(CAP,'[cool, flirty, deep voice] Einen Mandarinensaft. Geschüttelt.'),
'W2':(ICH,'[excited, fast] Frosia wollte zur Coco Bay. [shouting] ZACK! Schon im Team!'),
'E1':(ICH,'[warm, suspenseful, rhythmic] Und so ziehst DU ein: Folgen. [whispering] Schlafen. [shouting, joyful] Und am nächsten Morgen steht DEINE Hütte!'),
'A1':(ICH,'[excited, fast] Auf muscheltal punkt de läuft das Angel Fieber: Alle angeln zusammen, jeder Fang zählt!'),
'A2':(ICH,'[amazed, breathless, fast] Und wer holt den ersten KOSMISCHEN Fang?! [whispering] Extrem selten.'),
'P1':(ICH,'[shocked, fast, loud] Der Palast ist LEER! Gesucht: ein Bürgermeister! Eine Woche lang bestimmt der EINE Regel im Spiel!'),
'C5':(CAP,'[greedy, excited] Egal WAS?!'),
'P1b':(ICH,'[dry, deadpan] Fast. Das letzte Wort hab ich.'),
'P2':(ICH,'[excited, fast] Und eine Palast-Leitung! Die sagt, WANN das Palast-Fest steigt. Mit Event, Erfolgen und seltenen Fischen!'),
'P3':(ICH,'[confident, urging] Beide werden ausgelost. Unter allen, die aktiv mitspielen!'),
'B1':(ICH,'[excited, urging, loud] Und was bauen wir als Nächstes? Einen LEUCHTTURM? Schreib DEINE Idee in die Kommentare!'),
'B2':(ICH,'[happy, energetic] Und dann ab auf muscheltal punkt de!'),
'G1':(CAP,'[curious, innocent, slow] Hm. [pause] Und was macht dieser Knopf?')}
O=sys.argv[1];Z=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2]!='-' else list(T);S0=int(sys.argv[3]) if len(sys.argv)>3 else 10
def g(a):
  n,v=a;vo,tx=T[n];b={"text":tx,"model_id":"eleven_v3","language_code":"de","seed":S0+v,"voice_settings":{"stability":0.0 if n in('H1','C1','C5') else .5,"similarity_boost":.8,"style":.35,"use_speaker_boost":True}}
  r=subprocess.run(['curl','-sS','-m','60','https://api.elevenlabs.io/v1/text-to-speech/'+vo+'/with-timestamps?output_format=pcm_24000','-H','xi-api-key: proxy-injected','-H','content-type: application/json','-d',json.dumps(b)],capture_output=True,text=True).stdout
  try:d=json.loads(r)
  except Exception:return n,v,'FEHLER',r[:120]
  if 'audio_base64' not in d:return n,v,r[:200]
  x=base64.b64decode(d['audio_base64']);open(f'{O}/{n}_{v}.pcm','wb').write(x);subprocess.run(f'ffmpeg -y -loglevel error -f s16le -ar 24000 -ac 1 -i {O}/{n}_{v}.pcm {O}/{n}_{v}.wav',shell=True);return n,v,round(len(x)/48000,2)
if __name__=='__main__':
  with ThreadPoolExecutor(4) as ex:
    for r in ex.map(g,[(n,v) for n in Z for v in range(3)]):print(r)
