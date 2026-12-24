# Erzähler-Stimme der Tag-Reihe (ElevenLabs v3, Regie in Klammern). stimme.py <ausgabe> [Zeilen] [Startwert]
import json,subprocess,base64,sys,re
from concurrent.futures import ThreadPoolExecutor
T={'L1':'[deadpan, calm storyteller] Auf dieser Insel steht jeden Morgen ein neues Haus. [short pause] Mit jemandem drin.',
'L2':'[deadpan] Keiner hat was gehört. Keiner hat was gesehen.',
'L3':'[deadpan] Gestern stand hier noch mein Gartenstuhl. Heute wohnt hier Uwe.',
'L4':'[deadpan] Uwe sagt, er wohnt schon immer hier. [suspicious] Uwe hat noch das Preisschild dran.',
'L5':'[deadpan] Ein Haus kam mal falsch rum. Familie Krause sagt, man gewöhnt sich dran.',
'L6':'[deadpan] Oma grüßt jetzt jeden Busch. Könnte ja morgen ein Nachbar sein.',
'L7':'[deadpan] Der Postbote hat gekündigt. [short pause] Am nächsten Morgen wurde er geliefert.',
'L8':'[curious, quieter] Aber wer macht das? Also blieb ich nachts wach. [proud] Als Busch.',
'L9':'[deadpan] Oma hat mich gegrüßt.',
'L10':'[whispering, tense] Drei Uhr nachts. Der Sand geht auf. [astonished] Und da kommen sie. Capybaras! Mit Helm!',
'L11':'[whispering, in awe] Hundert Stück. Kein Wort. Nur Mandarinen.',
'L12':'[whispering] Der Chef hat eine Liste. Lauter Namen. [realizing] Alles Leute, die gerade am Handy sitzen.',
'L13':'[whispering, slow, tense] Ganz unten ist noch eine Zeile frei. Er guckt auf die Liste. Er guckt auf mich. [long pause] Dann guckt er zu DIR.',
'L14':'[warm, amused] Dein Haus steht schon. Das Licht ist an. Uwe hat Kuchen gebacken.',
'L15':'[excited, friendly] Folg mir und schreib Hütte in die Kommentare! Dann bauen sie deins, auf muscheltal punkt de.',
'L16':'[deadpan, dry] Und schlaf lieber im Pyjama. Die klopfen nicht an.'}
O=sys.argv[1];Z=sys.argv[2].split(',') if len(sys.argv)>2 else list(T);S0=int(sys.argv[3]) if len(sys.argv)>3 else 10
def g(a):
  n,v=a;b={"text":T[n],"model_id":"eleven_v3","language_code":"de","seed":S0+v,"voice_settings":{"stability":0.0 if n in('L10','L13') else .5,"similarity_boost":.8,"style":.35,"use_speaker_boost":True}}
  r=subprocess.run(['curl','-sS','-m','60','https://api.elevenlabs.io/v1/text-to-speech/raYPS0b2ZPlIzZWkcD0G/with-timestamps?output_format=pcm_24000','-H','xi-api-key: proxy-injected','-H','content-type: application/json','-d',json.dumps(b)],capture_output=True,text=True).stdout
  try:d=json.loads(r)
  except Exception:return n,v,'FEHLER',r[:120]
  if 'audio_base64' not in d:return n,v,r[:200]
  open(f'{O}/{n}_{v}.pcm','wb').write(base64.b64decode(d['audio_base64']));subprocess.run(f'ffmpeg -y -loglevel error -f s16le -ar 24000 -ac 1 -i {O}/{n}_{v}.pcm {O}/{n}_{v}.wav',shell=True);return n,v,round(len(base64.b64decode(d['audio_base64']))/48000,2)
if __name__=='__main__':
  with ThreadPoolExecutor(4) as ex:
    for r in ex.map(g,[(n,v) for n in Z for v in range(3)]):print(r)
