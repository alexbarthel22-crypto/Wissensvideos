exec(open(HIER+'/gemein.py').read());EXPO=.05
tag(-2.6,.6,4.0);insel()
MI=os.environ.get('MI','lach,auf,lach,auf').split(',');W_=os.environ.get('WER','f1,m1,f2,m2').split(',');HC=dict(f1='#6b3518',f2='#f2cf72',f3='#1c120d',m1='#3a2214',m2='#1c120d',m3='#b5502a');SK=dict(f1='#f3c4a0',f2='#f3c4a0',f3='#a86a42',m1='#f0b98d',m2='#7a4a2c',m3='#f3c4a0')
for k,w in enumerate(W_):
    x=(-.36,.36)[k%2];J=human(None,SK[w],HC[w],('#ff4f86','#3fb5f0','#ffd23f','#22b0a4')[k],long=w[0]=='f',wer=w)
    for i in(-1,0,1):key(J['root'],i,T(x*.78,-52+(k<2)*.4,1.18+(k<2)*.62,0,0,.0*x));mimik(J['F'],i,1.6-J['F']['ph'],MI[k],{'auf':.75}.get(MI[k],1.),.9,(0,0),.006)
fahrt(lambda u:((0,-55.2,2.95),(0,-52,2.86)),66)
