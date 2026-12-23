import sys,json
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8')
import soundfile as sf,subprocess;subprocess.run(['ffmpeg','-y','-loglevel','error','-i',sys.argv[1],'-ar','16000','-ac','1','/tmp/w16.wav']);A=sf.read('/tmp/w16.wav',dtype='float32')[0]
r=[]
for s in m.transcribe(A,language='de',word_timestamps=True,beam_size=5,condition_on_previous_text=False)[0]:
    for w in s.words:r.append((round(w.start,2),round(w.end,2),w.word.strip()))
json.dump(r,open(sys.argv[2],'w'),ensure_ascii=False)
print(' '.join(f'{c}@{a}' for a,b,c in r))
