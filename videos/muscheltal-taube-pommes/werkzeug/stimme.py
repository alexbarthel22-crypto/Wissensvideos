# Alle Sprecher (ElevenLabs v3, Regie in Klammern). stimme.py <ausgabe> [Zeilen] [Startwert]
import json,subprocess,base64,sys
from concurrent.futures import ThreadPoolExecutor
ICH='raYPS0b2ZPlIzZWkcD0G';TAUBE='SOYHLrjzK2X1ezoPC6cr';FISCH='JBFqnCBsd6RMkjVDRZzb';KNOLLE='cgSgspJ2msm6clMCkdW9';CHOR=['TX3LPaxmHKxFdv7VOQHJ','IKne3meq5aSn9XLyUdCD','cgSgspJ2msm6clMCkdW9']
T={'L1':(TAUBE,'[screaming furiously, very clearly articulated] MIETE!! MIEEE-TEEE!!!'),
'L1b':(TAUBE,'[shouting furiously, loud, clear pronunciation] Die MIETE! SOFORT!'),
'L1c':(TAUBE,'[yelling at the top of his lungs, angry landlord] MIETE! SOFORT!'),
'L1d':(TAUBE,'[screaming angrily] Miiiiiiete!'),
'L1e':(TAUBE,'[furious] Miete!! [louder] Miete!!'),
'L2':(ICH,'[deadpan, unimpressed] Das ist Günther. [short pause] Mein Vermieter.'),
'L3':(ICH,'[deadpan] Günther nimmt kein Geld. Günther nimmt nur Pommes. [sighs] Ich schulde ihm vierhundert.'),
'L4':(ICH,'[deadpan storyteller] Auf dieser Insel haben alle Muschel-Taler. [short pause] Außer mir. [proud] Ich hab eine Kartoffel.'),
'L5':(ICH,'[exhausted, out of breath] Pommes dreihundertneunundneunzig! [short pause] [confused, suspicious] Wo ist die letzte?'),
'L2b':(KNOLLE,'[tiny furious squeaky voice, screaming] MIETE!'),
'L5b':(ICH,'[shocked, horrified shout] KARTOFFEL! [voice breaking] Das war dein Cousin!'),
'L5c':(KNOLLE,'[calm, satisfied, deadpan] Lecker.'),
'L6':(ICH,'[deadpan] Es klingelt. [short pause] Ein Fisch. Vom Finanzamt. [short pause] Mit Bodyguards.'),
'L7':(FISCH,'[stern, arrogant tax officer] Sind diese Pommes versteuert?'),
'L8':(ICH,'[realizing slowly, tense whisper] Moment. [long pause] Heute ist FREITAG.'),
'L9':(ICH,'[deadpan] Oma hat übertrieben. [short pause] Jetzt sind wir bei Elon Musk. Auf dem Mond.'),
'L10':(TAUBE,'[whispering, very quiet, menacing] Miete.'),
'L11':(ICH,'[excited, friendly] Meine Hütte ist jetzt frei! Folg mir, schreib Hütte in die Kommentare und spiel mit auf muscheltal punkt de. [deadpan] Und bring Pommes mit.')}
for i,v in enumerate(CHOR):T['C%d'%i]=(v,'[party crowd chanting, shouting rhythmically, ecstatic] ¡VIERNES DE PAPA FRITA! ¡VIERNES DE PAPA FRITA!')
O=sys.argv[1];Z=sys.argv[2].split(',') if len(sys.argv)>2 else list(T);S0=int(sys.argv[3]) if len(sys.argv)>3 else 10
def g(a):
  n,v=a;vo,tx=T[n];b={"text":tx,"model_id":"eleven_v3","language_code":"es" if n[0]=='C' else "de","seed":S0+v,"voice_settings":{"stability":0.0 if n in('L1','L1b','L1c','L1d','L1e','L2b','L8','L10') or n[0]=='C' else .5,"similarity_boost":.8,"style":.35,"use_speaker_boost":True}}
  r=subprocess.run(['curl','-sS','-m','60','https://api.elevenlabs.io/v1/text-to-speech/'+vo+'/with-timestamps?output_format=pcm_24000','-H','xi-api-key: proxy-injected','-H','content-type: application/json','-d',json.dumps(b)],capture_output=True,text=True).stdout
  try:d=json.loads(r)
  except Exception:return n,v,'FEHLER',r[:120]
  if 'audio_base64' not in d:return n,v,r[:200]
  x=base64.b64decode(d['audio_base64']);open(f'{O}/{n}_{v}.pcm','wb').write(x);subprocess.run(f'ffmpeg -y -loglevel error -f s16le -ar 24000 -ac 1 -i {O}/{n}_{v}.pcm {O}/{n}_{v}.wav',shell=True);return n,v,round(len(x)/48000,2)
if __name__=='__main__':
  with ThreadPoolExecutor(4) as ex:
    for r in ex.map(g,[(n,v) for n in Z for v in range(3)]):print(r)
