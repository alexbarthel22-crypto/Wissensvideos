import json,subprocess,base64,sys
from concurrent.futures import ThreadPoolExecutor
T={'e1':"Und Platz eins geht an… ha… haa… [sneezes] Hatschi! [giggles] Sorry. War safe der Sand.",'e2':"Tom baut hier gerade… [hiccups] hicks! …ein richtig stabiles… [hiccups] hicks! Haus!",'e3':"[yawns] Ich mach nur ganz kurz die Augen zu… [snores softly] [gasps] [excited] Bin wach! Bin wach!"}
def g(n):
  r=subprocess.run(['curl','-sS','-m','45','-X','POST','https://api.elevenlabs.io/v1/text-to-speech/CoFoB7a7PXA8RBsMHbua/with-timestamps?output_format=pcm_24000','-H','xi-api-key: dummy','-H','content-type: application/json','-d',json.dumps({"text":T[n],"model_id":"eleven_v3","language_code":"de"})],capture_output=True,text=True).stdout
  d=json.loads(r)
  if 'audio_base64' not in d: return n,r[:200]
  open(n+'.pcm','wb').write(base64.b64decode(d['audio_base64'])); a=d['alignment']; w=[];cur='';t0=0
  for c,s,e in zip(a['characters'],a['character_start_times_seconds'],a['character_end_times_seconds']):
    if c==' ':
      if cur: w.append((cur,round(t0,2),round(e,2)));cur=''
    else:
      if not cur:t0=s
      cur+=c
  w.append((cur,round(t0,2),round(e,2))); json.dump(w,open(n+'.json','w')); return n,w
with ThreadPoolExecutor(3) as ex:
  for r in ex.map(g,T): print(r)
