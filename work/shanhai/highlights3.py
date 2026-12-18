from pathlib import Path
import cv2 as cv, numpy as np,subprocess as sp,time,wave,json
from sequence import shots
ts=sorted([s[0] for s in shots if s[0]<200]+[63,200])
dest=Path('../../outputs/Shanhai-V3-33s.mp4')
cuts=[(46.875,52.875),(63.5,66),(80.75,86.25),(135,141.75),(171.25,178.25),(191.75,197)]
with wave.open('dialogue_fx.wav','rb') as r:
 a=np.frombuffer(r.readframes(9600000),'<i2').reshape(-1,2)
 audio=[]
 for t,e in cuts:
  v=a[round(t*48000):round(e*48000)].astype('f');v[:2000]*=np.linspace(0,1,2000)[:,None];v[-2000:]*=np.linspace(1,0,2000)[:,None]
  audio.append(v)
with wave.open('clip3.wav','wb') as w:
 w.setparams((2,2,48000,0,'NONE','none'));w.writeframes(np.vstack(audio).astype('<i2').tobytes())
for t,e in cuts:
 for k,start in enumerate(ts[:-1]):
  if t<ts[k+1] and start<e:
   for z in range(360):
    if Path(f'thirdparts/{start:03}.mp4').exists():break
    time.sleep(1)
p=sp.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1600x680 -framerate 24 -i - -i clip3.wav -vf scale=out_color_matrix=bt709,format=yuv420p -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:v h264_nvenc -preset p5 -cq 17 -b:v 8000k -c:a aac -b:a 224k -movflags +faststart'.split()+[str(dest)],stdin=sp.PIPE)
count=0
for t,e in cuts:
 for k,start in enumerate(ts[:-1]):
  if t>=ts[k+1] or start>=e:continue
  cap=cv.VideoCapture(f'thirdparts/{start:03}.mp4')
  pos=round(24*(max(start,t)-start));cap.set(cv.CAP_PROP_POS_FRAMES,pos)
  for j in range(pos,round(24*(min(e,ts[k+1])-start))):
   ok,im=cap.read();assert ok
   p.stdin.write(cv.resize(im,(1600,680),interpolation=cv.INTER_AREA).tobytes());count+=1
  cap.release()
 print(t,e,count,flush=True)
p.stdin.close();assert not p.wait() and count==792
sp.run(['ffmpeg','-v','error','-xerror','-i',str(dest),'-f','null','-'],check=True)
print(dest.stat().st_size,'DONE')

