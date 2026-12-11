"""Korrigiert geschätzte Wortzeiten von L10 (nach tts_de.py erneut ausführen)."""
import json
p='assets/voice/timings.json';t=json.load(open(p));L={x['id']:x for x in t['lines']}
ws=L['L10']['words']
win={0:(38.52,39.12),1:(39.22,40.4),2:(40.76,41.9),3:(41.95,43.3)}
for g,(a,b) in win.items():
  gw=[w for w in ws if w['group']==g];tot=sum(max(1,len(w['display'])) for w in gw);x=a
  for w in gw:
    d=(b-a)*max(1,len(w['display']))/tot;w['start']=round(x,3);w['end']=round(x+d,3);x+=d
json.dump(t,open(p,'w'),ensure_ascii=False,indent=1);print('ok')
