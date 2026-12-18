import subprocess as sp,json
from pathlib import Path
from fractions import Fraction
import cv2 as cv,numpy as np
movie=Path("Shanhai-master.mp4")
out=Path("../../outputs")
def probe(p):
 return json.loads(sp.check_output(['ffprobe','-loglevel','error','-show_streams','-of','json',str(p)]))['streams']
def check(p,n):
 v,a=probe(p)
 print(p.name,v['width'],v['height'],v['nb_frames'],v['duration'],a['sample_rate'],a['channels'],a['duration'],flush=True)
 assert v['codec_name']=='h264' and (v['width'],v['height'])==(1280,720) and v['nb_frames']==str(n) and Fraction(v['r_frame_rate'])==24
 assert abs(float(a['duration'])-n/24)<.05 and a['codec_name']=='aac'
 sp.run(['ffmpeg','-v','error','-xerror','-i',str(p),'-f','null','-'],check=True)
check(movie,1560)
assert (out/'Shanhai-65s.srt').read_bytes()==Path('story.srt').read_bytes()
assert len(Path('story.srt').read_text(encoding='utf-8-sig').strip().split('\n\n'))==13
v=cv.VideoCapture(str(movie))
frames={}
sample=[2,7.9,10.6,13.8,17.8,22.45,30.8,34.7,36.7,40.35,41.27,44.5,47.2,49,51.8,54.9,58.5,63]
for t in sample:
 v.set(1,round(t*24));ok,a=v.read();assert ok
 frames[t]=cv.resize(a[88:632],(420,179),interpolation=cv.INTER_AREA)
v.release()
cv.imwrite(str(out/'Shanhai-shots.jpg'),np.vstack([np.hstack([frames[k] for k in sample[j:j+3]]) for j in range(0,len(sample),3)]),[1,95])
for start,dur,name in [(39,5,'Lin-Dialogue'),(6,6,'Lin-Walk')]:
 dst=out/(name+'.mp4')
 sp.run(['ffmpeg','-y','-v','error','-ss',str(start),'-i',str(movie),'-t',str(dur),'-c:v','libx264','-crf','14','-c:a','aac','-b:a','224k','-movflags','+faststart',str(dst)],check=True)
 check(dst,dur*24)
print('verified',movie.stat().st_size)

