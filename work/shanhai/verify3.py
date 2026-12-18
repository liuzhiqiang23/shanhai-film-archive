from pathlib import Path
import cv2 as cv, numpy as np, wave,subprocess as sp
from sequence import shots
out=Path('../../outputs')
master=out/'Shanhai-V3-200s-NoBGM.mp4'
srt=master.with_suffix('.srt').read_text(encoding='utf-8-sig').strip().split('\n\n')
ts=sorted([s[0] for s in shots if s[0]<200]+[63,200])
with wave.open(str(master.with_suffix('.wav')),'rb') as w:
 assert w.getnframes()==200*48000
 audio=np.frombuffer(w.readframes(200*48000),'<i2').reshape(-1,2).astype('f')/32768.
def secs(s):
 h,m,s=s.split(':')
 return 3600*int(h)+60*int(m)+float(s.replace(',','.'))
last=0
for i,row in enumerate(srt):
 n,t,m=row.splitlines()
 a,b=map(secs,t.split(' --> '))
 assert int(n)==i+1 and last<a<b<=200
 last=b
 au=audio[int(a*48000):int(b*48000)]
 assert np.std(au)>.032
print('cues verified',len(srt),'last',last,flush=True)
if not master.exists():quit()
v=sp.check_output(['ffmpeg','-v','error','-i',str(master),'-vf','scale=192:82:flags=area,format=gray','-an','-f','rawvideo','-'])
frames=np.frombuffer(v,'u1').reshape(-1,82,192)
assert len(frames)==4800
black=np.where(frames.mean((1,2))<6.)[0]
print('black intervals',[(int(l[0]),int(l[-1])) for l in np.split(black,np.where(np.diff(black)>1)[0]+1) if len(l)])
for a,b in zip(ts,ts[1:]):
 segment=frames[24*a:24*b].astype('f')
 change=np.abs(segment[2:]-segment[:-2]).mean((1,2))
 if change.max()>28 or change.mean()<.14:print('inspect',a,change.mean(),change.max())
print('moving image scan complete')
