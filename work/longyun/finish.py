from pathlib import Path
import subprocess as sp,cv2 as cv,numpy as np
def run(*cmd):sp.run(cmd,check=True)
for name,n in [('flight.mp4',288),('middle.mp4',119)]:
 cap=cv.VideoCapture(name)
 assert cap.isOpened() and int(cap.get(cv.CAP_PROP_FRAME_COUNT))==n
 cap.release()
out='../../outputs/Azure-Flight.mp4'
run('ffmpeg','-nostdin','-v','error','-y','-i','flight.mp4','-i','middle.mp4','-i','Wind.wav','-filter_complex','[0:v]split[a][b];[a]trim=end_frame=32,setpts=PTS-STARTPTS[x];[b]trim=start_frame=151,setpts=PTS-STARTPTS[y];[x][1:v][y]concat=n=3:v=1:a=0,fps=24[out]','-map','[out]','-map','2:a','-c:v','libx264','-preset','fast','-crf','15','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movflags','+faststart',out)
run('ffprobe','-v','error','-show_entries','stream=codec_name,width,height,duration,nb_frames,r_frame_rate','-of','csv=p=0',out)
run('ffmpeg','-v','error','-xerror','-i',out,'-f','null','-')
cap=cv.VideoCapture(out)
ims=[];prev=None;changes=[]
while True:
 ok,a=cap.read()
 if not ok:break
 f=int(cap.get(cv.CAP_PROP_POS_FRAMES))-1
 if f in (8,31,40,64,90,102,123,143,151,171,198,221,249,262,285):
  ims.append(cv.resize(a,(426,181),interpolation=cv.INTER_AREA))
 if f==123:cv.imwrite('poster.jpg',a,[cv.IMWRITE_JPEG_QUALITY,95])
 b=cv.resize(a,(320,136),interpolation=cv.INTER_AREA)
 if prev is not None:changes.append(cv.absdiff(prev,b).mean())
 prev=b
print('frame differences',len(changes),np.min(changes),np.max(changes),np.argmax(changes),'cut boundaries',changes[31],changes[150])
assert len(changes)==287
cv.imwrite('final-sheet.jpg',np.vstack([np.hstack(ims[i:i+3]) for i in range(0,len(ims),3)]))
