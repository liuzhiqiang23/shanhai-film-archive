import subprocess as sp,json,shutil,time,os
from pathlib import Path
from sequence import *
out=Path('../../outputs')
master=out/'Shanhai-400s.mp4'
def call(s):sp.run(s.split(),check=True)
def media(path):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream=duration,codec_name,nb_frames,width,height,avg_frame_rate,start_time','-of','json',str(path)]))['streams']
def video(part):
 p=Path(('retakes' if part in [90,119,363] else 'parts')+'/%03d.mp4'%part)
 return p
def test(p,N):
 data=media(p)
 print(p,data,flush=True)
 assert int(data[0]['nb_frames'])==N*24 and abs(float(data[1]['duration'])-N)<.05 and abs(float(data[0]['duration'])-N)<.05
 assert data[0]['avg_frame_rate']=='24/1'
 call(f'ffmpeg -v error -xerror -i {p} -f null -')
if __name__=='__main__':
 listing=''
 for j,s in enumerate(shots[:-1]):
  f=video(s[0])
  for _ in range(240):
   if f.exists():break
   time.sleep(1)
  length=shots[j+1][0]-s[0]
  dat=media(f)[0]
  assert int(dat['nb_frames'])==length*24 and float(dat['duration'])==length,(s[0],dat)
  listing+=f"file '{f.as_posix()}'\nduration {length}\n"
 Path('reel.ffconcat').write_text(listing)
 call(f'ffmpeg -v error -y -f concat -safe 0 -i reel.ffconcat -i long.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart {master}')
 test(master,400)
 shutil.copyfile('long.srt',out/'Shanhai-400s.srt')
 print('Main feature decoded',flush=True)
 share=out/'Shanhai-mobile.mp4'
 call(f'ffmpeg -v error -y -i {master} -vf scale=1280:544:flags=lanczos,pad=1280:720:0:88 -c:v h264_nvenc -preset p5 -rc vbr -cq 22 -b:v 2500k -maxrate 4300k -bufsize 6500k -c:a aac -b:a 160k -movflags +faststart {share}')
 test(share,400)
