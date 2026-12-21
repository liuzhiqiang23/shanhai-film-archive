from pathlib import Path
import subprocess as sp
d=Path('temp/uhd')
def run(*a):sp.run(['ffmpeg','-y','-v','error','-xerror',*map(str,a)],check=True)
from scipy.io import wavfile
import numpy as np
r,amb=wavfile.read('temp/neutral/ambience.wav',mmap=True)
rate,music=wavfile.read('temp/neutral/music.wav')
assert r==rate==48000
y=music[:30*r].copy()*.265
k=0
for t,n in ((39,8),(177,8),(247,8),(283,6)):
 a=amb[t*r:(t+n)*r].astype('f')/32768*1.22
 ramp=np.linspace(0,1,12000)[:,None]
 a[:12000]*=ramp
 a[-12000:]*=ramp[::-1]
 y[k*r:(k+n)*r]+=a
 k+=n
y[:12000]*=ramp
y[-r:]*=np.linspace(1,0,r)[:,None]
wavfile.write(d/'sample.wav',r,y)
L=[]
for i,n in ((3,8),(9,8),(13,8),(16,6)):
 p=d/f'trailer{i}.mp4'
 run('-i',d/f'v{i}.mp4','-frames:v',n*60,'-c:v','copy',p)
 L.append('file '+p.name+'\n')
(d/'sample.txt').write_text(''.join(L),'ascii')
run('-f','concat','-safe',0,'-i',d/'sample.txt','-i',d/'sample.wav','-map','0:v','-map','1:a','-c:v','copy','-tag:v','hvc1','-c:a','aac','-b:a','256k','-movflags','+faststart','film/Campus-Flight-UHD60-Sample.mp4')

