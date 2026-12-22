import json,sys
P=dict(w=1080,h=760,sitz=1,acc=5,yaw=-0.28,zx=1.27,zy=2.12,breite=5)
V=(0,.18,.36,.55,.75,1)
A=[dict(P,aus=f'q{i}.png',mund=v,brille=2) for i,v in enumerate(V)]+[dict(P,aus='ql.png',brille=2,lid=1)]
B=[dict(P,aus=f'w{i}.png',mund=v,brille=1,kopf=.05) for i,v in enumerate(V)]
print(json.dumps((A,B)[int(sys.argv[1])]))
