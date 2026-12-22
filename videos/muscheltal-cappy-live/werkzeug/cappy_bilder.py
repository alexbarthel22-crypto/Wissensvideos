"""rendert alle Haltungen: cappy_bilder.py <ausgabe> <render.cjs-Ordner>"""
import sys,json,os,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from regie import *
O=sys.argv[1];os.makedirs(O,exist_ok=True);U=[]
for i in range(N):
    b=bild(i)
    if b not in U:U.append(b)
J=[dict(aus=f'{O}/{name(b)}',w=860,h=960,acc=5,brille=2,breite=3.0,zy=1.30,zx=0,yaw=b[0],kopf=b[1],mund=b[2],lid=b[3]) for b in U if not os.path.exists(f'{O}/{name(b)}')]
if len(sys.argv)>3:J=J[int(sys.argv[3])::2]   # zwei Läufe gleichzeitig: 0 und 1
print(len(J),flush=True)
for k in range(0,len(J),12):subprocess.run(['node','render.cjs',json.dumps(J[k:k+12])],cwd=sys.argv[2],check=True)
print('FERTIG')
