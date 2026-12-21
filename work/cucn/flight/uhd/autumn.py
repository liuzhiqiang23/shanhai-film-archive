from pathlib import Path
import numpy as np
from scipy.io import wavfile
import subprocess as sp, json, shutil
d=Path('temp/seasons')
b=Path('temp/neutral')
s=Path('film/Campus-Autumn-UHD60.mp4')
sr,amb=wavfile.read(b/'ambience.wav',mmap=True)
r,m=wavfile.read(b/'music.wav')
assert r==sr==48000
y=m[:22*r].copy()*.265
for a,z,t in [(0,6,10),(6,11,120),(11,16,132),(16,22,258)]:
 dur=(z-a)*r
 t0=np.linspace(0,z-a,dur)
 v=np.interp(t0,[0,.33,z-a-.4,z-a],[0,1,1,0])
 y[a*r:z*r]+=amb[t*r:t*r+dur].astype('f')/32768*1.32*v[:,None]
y*=np.interp(np.arange(len(y))/r,[0,.3,20.6,22],[0,1,1,0])[:,None]
y*=min(1,.85/np.abs(y).max())
wavfile.write(d/'sound.wav',r,y)
header=(b/'labels.ass').read_text('utf-8-sig').split('Dialogue:')[0]
labels=header+r"""Dialogue: 1,0:00:00.10,0:00:02.14,Main,,0,0,0,,{\an5\pos(958,165)\fnSTXingkai\fs108\fsp21\1c&H292928&\bord0\shad0\fad(270,390)}秋光入夜
Dialogue: 1,0:00:00.22,0:00:02.08,Sub,,0,0,0,,{\an5\pos(955,246)\fs23\fsp10\1c&H323F75&\bord0\shad0\fad(260,350)}云上校园
"""
for a,z,title,subtitle in [(6,11,'林荫道','秋日'),(11,16,'图书馆','薄暮'),(16,22,'田径场','入夜')]:
 labels+=f'Dialogue: 1,0:00:{a:02d}.50,0:00:{z-1:02d}.40,Main,,0,0,0,,'+r'{\an7\pos(104,881)\fs59\fsp7\fad(500,600)\shad1.2\blur0.65}'+title+'\n'
 labels+=f'Dialogue: 1,0:00:{a:02d}.38,0:00:{z-1:02d}.40,Sub,,0,0,0,,'+r'{\an7\pos(108,841)\fs28\fsp7\fad(470,600)\shad1.2\blur0.5}'+subtitle+'\n'
(d/'autumn.ass').write_text(labels,'utf-8-sig')
with (d/'reel.h264').open('wb') as dst:
 for i in range(4):
  with (d/f'full{i}.h264').open('rb') as f:shutil.copyfileobj(f,dst,4*1024**2)
sp.run(['ffmpeg','-y','-v','error','-xerror','-filter_threads','5','-threads','4','-framerate','60','-f','h264','-i',str(d/'reel.h264'),'-i',str(d/'sound.wav'),'-vf','settb=1/60,setpts=N,eq=1.055:0.001:1.054,zscale=matrixin=170m:matrix=709,format=yuv420p,ass=temp/seasons/autumn.ass,fade=t=out:st=21.15:d=0.85','-r','60','-c:v','hevc_nvenc','-profile:v','main10','-highbitdepth','1','-preset','p7','-tune','hq','-multipass','fullres','-rc','vbr','-b:v','115M','-maxrate','180M','-bufsize','220M','-spatial-aq','1','-aq-strength','5','-temporal-aq','1','-g','120','-bf','3','-tag:v','hvc1','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','aac','-b:a','256k','-metadata','title=秋光入夜 · 云上校园','-movflags','+faststart','-progress',str(d/'enc.txt'),str(s)],check=True)
v=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(s)]))['streams'][0]
assert (v['width'],v['height'],v['avg_frame_rate'],v['nb_frames'])==(3840,2160,'60/1','1320')
sp.run(['ffmpeg','-y','-v','error','-xerror','-threads','5','-i',str(s),'-vf',"select='eq(n,60)+eq(n,155)+eq(n,285)+eq(n,485)+eq(n,805)+eq(n,1170)',scale=680:-2,tile=2x3",'-frames:v','1','-q:v','2',str(s.with_suffix('.jpg'))],check=True)
print(v['bit_rate'],v['nb_frames'])
