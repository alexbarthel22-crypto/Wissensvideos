# Tag 8: Erzähler und Cappy (ElevenLabs v3, Regie in Klammern). stimme.py <ausgabe> [Zeilen] [Startwert]
import json,subprocess,base64,sys
from concurrent.futures import ThreadPoolExecutor
ICH='raYPS0b2ZPlIzZWkcD0G';CAP='CoFoB7a7PXA8RBsMHbua'
T={'H1':(ICH,'[screaming, epic, thrilled] WER REGIERT MUSCHELTAL?!'),
'H2':(ICH,'[shouting, breathless, thrilled] EINER von euch! Ab HEUTE! [amazed] Und weiß es noch NICHT!'),
'C1':(CAP,'[panicked, whining, fast] Ich hab nur den Knopf gedrückt!'),
'I1':(ICH,'[warm, excited, fast] Muscheltal ist eine Insel zum Mitspielen: Jeder Follower bekommt hier seine EIGENE Hütte!'),
'L1':(ICH,'[game show host, excited, fast, loud] ALLE aktiven Spieler! EINE Krone! Cappy, HEBEL!'),
'L2':(ICH,'[tense, quiet, very suspenseful, slow] Drei ... zwei ... eins ...'),
'C2':(CAP,'[terrified, whispering] Ich kann nicht hinsehen!'),
'L3':(ICH,'[screaming with joy] SOFIE!!!'),
'L4':(ICH,'[excited, fast, loud] Du bestimmst eine Woche lang EINE Regel im Spiel! [urgent] Bitte melde dich DRINGEND bei uns!'),
'P1':(ICH,'[curious, suspenseful] Und wer leitet den Palast? [shocked] Sie klemmt!'),
'C3':(CAP,'[cool, deadpan, confident] Ich mach das.'),
'P2':(ICH,'[screaming with joy] LUCIA!!!'),
'P3':(ICH,'[excited, fast, loud] Du bestimmst, WANN das Palast-Fest steigt! [urgent] Auch du: Melde dich DRINGEND!'),
'T1':(ICH,'[thrilled, fast] Und Ilvanas Wunsch wird wahr: ein TENNISPLATZ! Mit Ilvana als Trainerin!'),
'T2':(ICH,'[excited, fast] Spiel selbst mit! Knack den Rekord! [suddenly dark, suspenseful, quiet] Aber hinterm Netz ... wartet ER.'),
'T3':(ICH,'[whispering, mysterious, dramatic] Senjor Smäsch. Seit neunzehnhundertfünfundachtzig ... ungeschlagen.'),
'C4':(CAP,'[scared, whispering] Und wer IST das?'),
'T4':(ICH,'[mysterious, teasing, quiet] Finde es raus. Auf dem Tennisplatz.'),
'W1':(ICH,'[thrilled, shouting, fast] Sselien macht Live-Musik an der Strandbar! Talia kommt ins Golden Pearl! Und Johanna ins Tierheim! [confused] Johanna?'),
'E1':(ICH,'[warm, excited, fast] Und welcher deiner Freunde soll das alles mit dir erleben und direkt NEBEN dich ziehen? [urging] Markier ihn oder sie!'),
'E2':(ICH,'[excited, urging] Und dann ab auf muscheltal punkt de!'),
'E3':(ICH,'[building suspense, excited, rising] Bleibt nur noch EINE Frage ...')}
O=sys.argv[1];Z=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2]!='-' else list(T);S0=int(sys.argv[3]) if len(sys.argv)>3 else 10
def g(a):
  n,v=a;vo,tx=T[n];b={"text":tx,"model_id":"eleven_v3","language_code":"de","seed":S0+v,"voice_settings":{"stability":0.0 if n in('H1','C1','E3') else .5,"similarity_boost":.8,"style":.35,"use_speaker_boost":True}}
  r=subprocess.run(['curl','-sS','-m','60','https://api.elevenlabs.io/v1/text-to-speech/'+vo+'/with-timestamps?output_format=pcm_24000','-H','xi-api-key: proxy-injected','-H','content-type: application/json','-d',json.dumps(b)],capture_output=True,text=True).stdout
  try:d=json.loads(r)
  except Exception:return n,v,'FEHLER',r[:120]
  if 'audio_base64' not in d:return n,v,r[:200]
  x=base64.b64decode(d['audio_base64']);open(f'{O}/{n}_{v}.pcm','wb').write(x);subprocess.run(f'ffmpeg -y -loglevel error -f s16le -ar 24000 -ac 1 -i {O}/{n}_{v}.pcm {O}/{n}_{v}.wav',shell=True);return n,v,round(len(x)/48000,2)
if __name__=='__main__':
  with ThreadPoolExecutor(4) as ex:
    for r in ex.map(g,[(n,v) for n in Z for v in range(3)]):print(r)
