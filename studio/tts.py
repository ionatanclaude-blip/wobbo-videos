# python3 tts.py <slug> : records every sentence of S[slug] and stores the lengths in durs.json
from kokoro_onnx import Kokoro
import soundfile as sf,json,numpy as np,sys
from script import S
k=Kokoro('kokoro.onnx','voices.bin'); D=json.load(open('durs.json'))
for v in sys.argv[1:]:
    tot=0
    for sc,ss in S[v]:
        for i,s in enumerate(ss):
            a,sr=k.create(s,voice='af_heart',speed=1.1,lang='en-us'); m=np.where(np.abs(a)>.01)[0]; a=a[max(0,m[0]-600):m[-1]+1800]
            sf.write(f'voice/{v}_{sc}_{i}.wav',a,sr); D[f'{v}_{sc}_{i}']=len(a)/sr; tot+=len(a)/sr
    print(v,round(tot,1),'seconds of voice')
json.dump(D,open('durs.json','w'),indent=0)
