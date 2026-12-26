# Tag 6: Erzähler und Cappy (ElevenLabs v3, Regie in Klammern). stimme.py <ausgabe> [Zeilen] [Startwert]
import json,subprocess,base64,sys
from concurrent.futures import ThreadPoolExecutor
ICH='raYPS0b2ZPlIzZWkcD0G';CAP='CoFoB7a7PXA8RBsMHbua'
T={'H1':(CAP,'[screaming at the top of her lungs, hysterical] MEINE MANDARIIINE!!! [screaming] SIE IST WEEEG!!!'),
'H2':(ICH,'[shocked, breathless, fast] Eingebrochen! Mitten in der Nacht! Jemand hat Cappys Mandarine GEKLAUT!'),
'C1':(CAP,'[deadly serious, menacing, slow] Keiner. [pause] Verlässt. [pause] Die Insel.'),
'T6':(ICH,'[excited, fast] Tag SECHS! Auf muscheltal punkt de beantwortet dir Cappy jede Frage zum Spiel. [shouting] Nur eine nicht: WER WAR DAS?!'),
'S1':(ICH,'[whispering, suspenseful] Spur eins: Pfotenabdrücke! [excited] Sie führen ins Tierheim. Zum neuen Riesenschnauzer!'),
'C2':(CAP,'[strict, commanding] Mund auf! [short pause] [disgusted] Iiih! Das ist eine SOCKE!'),
'S1b':(ICH,'[dry, deadpan] Unschuldig. Aber eklig.'),
'S2':(ICH,'[shouting, panicked] DA! Ein Schatten! Auf einem getunten Roller! Fünfzig Prozent schneller!'),
'C3':(CAP,'[heroic battle cry, shouting] HINTERHEEER!!!'),
'S2b':(ICH,'[dry, deadpan] Cappy hat nicht getunt.'),
'S3':(ICH,'[panicked, very fast, shouting] Quer über den Flohmarkt! Vorsicht, die MUFFINS!'),
'C4':(CAP,'[annoyed, shooing birds away] Huss! Huss! [shouting] HUSS!'),
'S4':(ICH,'[amazed, whispering] Und am Steg, mitten im Angel Fieber, [gasps] da hängt sie. [shouting] Am HAKEN!'),
'C5':(CAP,'[tender, crying with joy] Mein Schatz! Mama kommt!'),
'S5':(ICH,'[stunned, dry] Okay. Das war ein Fisch. [pause] Und das war der Steg.'),
'E1':(ICH,'[excited, urging, loud] Also: WAS sollen wir hier als Nächstes BAUEN? Schreib es JETZT in die Kommentare!'),
'E2':(ICH,'[happy, energetic] Und dann ab auf muscheltal punkt de, mitspielen!'),
'G1':(CAP,'[whispering, menacing, slow] Und dich … [pause] dich finde ich.')}
O=sys.argv[1];Z=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2]!='-' else list(T);S0=int(sys.argv[3]) if len(sys.argv)>3 else 10
def g(a):
  n,v=a;vo,tx=T[n];b={"text":tx,"model_id":"eleven_v3","language_code":"de","seed":S0+v,"voice_settings":{"stability":0.0 if n in('H1','C1','C3','C5','G1') else .5,"similarity_boost":.8,"style":.35,"use_speaker_boost":True}}
  r=subprocess.run(['curl','-sS','-m','60','https://api.elevenlabs.io/v1/text-to-speech/'+vo+'/with-timestamps?output_format=pcm_24000','-H','xi-api-key: proxy-injected','-H','content-type: application/json','-d',json.dumps(b)],capture_output=True,text=True).stdout
  try:d=json.loads(r)
  except Exception:return n,v,'FEHLER',r[:120]
  if 'audio_base64' not in d:return n,v,r[:200]
  x=base64.b64decode(d['audio_base64']);open(f'{O}/{n}_{v}.pcm','wb').write(x);subprocess.run(f'ffmpeg -y -loglevel error -f s16le -ar 24000 -ac 1 -i {O}/{n}_{v}.pcm {O}/{n}_{v}.wav',shell=True);return n,v,round(len(x)/48000,2)
if __name__=='__main__':
  with ThreadPoolExecutor(4) as ex:
    for r in ex.map(g,[(n,v) for n in Z for v in range(3)]):print(r)
