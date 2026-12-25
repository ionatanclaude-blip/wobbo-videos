#!/bin/bash
# ./build.sh <slug>          full Short -> out/<slug>.mp4 (voice must exist: python3 tts.py <slug>)
# ./build.sh <slug> sheet    only a preview sheet -> out/<slug>_sheet.jpg
set -e
python3 - "$1" "$2" <<'P'
import sys,importlib
v,m=sys.argv[1],sys.argv[2]
import shorts as s, numpy as np, cv2
importlib.import_module('ep_'+v); L=[x for x in s.SC if x[0].startswith(v+'_')]
if m=='sheet':
    T=[cv2.resize(s.render(n,f,d,1080,1920,d*q),(270,480),interpolation=cv2.INTER_AREA) for n,f,d,c in L for q in(.08,.3,.55,.8,.97)]
    while len(T)%10: T.append(T[0]*0)
    cv2.imwrite(f'out/{v}_sheet.jpg',np.vstack([np.hstack(T[i:i+10]) for i in range(0,len(T),10)])[:,:,::-1])
else:
    for n,f,d,c in L: s.render(n,f,d,1080,1920); print(n,round(d,2),flush=True)
P
[ "$2" = sheet ] && exit 0
python3 audio.py "$1"; cd out
ffmpeg -y -loglevel error -f concat -safe 0 -i "$1.txt" -c copy "v_$1.mp4"
ffmpeg -y -loglevel error -i "v_$1.mp4" -i "$1.wav" -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.2:LRA=11 -ar 48000 -c:a aac -b:a 256k -movflags +faststart "$1.mp4"
ffprobe -v error -show_entries stream=codec_type,duration -of csv=p=0 "$1.mp4"; ffmpeg -i "$1.mp4" -af ebur128 -f null - 2>&1 | grep -E "^ +I:" | tail -1
