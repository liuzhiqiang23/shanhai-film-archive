from pathlib import Path
import sys, subprocess as sp, json,time
sys.path.insert(0,'flight/neutral')
from music_edit import timeline,shots,end,parts
d=Path('temp/uhd')
src=Path('film/Campus-Flight-Music-HD.mp4')
out=Path('film/Campus-Flight-UHD60.mp4')
def raw(i):return d/f'full{i}.h264'
def cut(i):return d/f'v{i}.mp4'
def meta(f):
 return json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_streams','-of','json',str(f)]))['streams'][0]
def encode(k):
 t,i,n,_=timeline[k]
 j=timeline[k-1][1]
 transition=n>0 and i==parts[n][0]
 seconds=(timeline[k+1][0] if k+1<len(timeline) else end)-t
 if cut(i).exists():return True
 if not raw(i).exists() or transition and not raw(j).exists():return False
 def inp(idx):return ['-threads','4','-framerate','60','-f','h264','-i',str(raw(idx))]
 cmd=['ffmpeg','-hide_banner','-v','error','-xerror','-y','-filter_complex_threads','5']+inp(i)
 graph='[0:v]settb=1/60,setpts=N,format=yuv420p'
 if transition:
  cmd+=inp(j)
  graph+=f'[new];[1:v]trim=start_frame={(shots[j][1]-1)*60},settb=1/60,setpts=N,format=yuv420p[old];[old][new]xfade=duration=1:offset=0'
 grade=['1.043:0.001:1.043','1.025:-0.007:1.064','1.035:0.021:1.06','1.024:0.018:1.04','1.039:0.004:1.018','1.043:0.002:1.04'][n]
 graph+=f',eq={grade},zscale=matrixin=170m:matrix=709,format=yuv420p,setpts=PTS+{t}/TB,ass={d.as_posix() if (d/"labels.ass").exists() else "temp/neutral"}/labels.ass,setpts=PTS-STARTPTS'
 if i==0:graph+=',fade=t=in:d=0.32' if d.name=='reel' else ',fade=t=in:d=1.35'
 if i==18:graph+=',fade=t=out:st=10:d=2'
 graph+=',format=yuv420p[v]'
 tmp=d/'encoding.mp4'
 cmd+=['-filter_complex',graph,'-map','[v]','-frames:v',str(seconds*60),'-r','60','-an','-c:v','hevc_nvenc','-profile:v','main10','-highbitdepth','1','-preset','p7','-tune','hq','-multipass','fullres','-rc','vbr','-b:v','118M' if d.name=='reel' else '110M','-maxrate','175M','-bufsize','220M','-spatial-aq','1','-aq-strength','5','-temporal-aq','1','-g','120','-bf','3','-tag:v','hvc1','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-progress',str(d/'state.txt'),str(tmp)]
 print('encoding',i,t,seconds,flush=True)
 sp.run(cmd,check=True)
 m=meta(tmp)
 assert (int(m['nb_frames']),m['width'],m['height'],m['avg_frame_rate'],m['pix_fmt'])==(seconds*60,3840,2160,'60/1','yuv420p10le'),m
 tmp.replace(cut(i))
 print('verified',i,m['bit_rate'],flush=True)
 return True
if __name__=='__main__':
 while True:
  remaining=[k for k in sorted(range(len(timeline)),key=lambda x:timeline[x][1] not in [3,9,13,16]) if not encode(k)]
  if not remaining:break
  time.sleep(5)
 (d/'list.txt').write_text(''.join('file '+cut(i).name+'\n' for _,i,_,_ in timeline),'ascii')
 sp.run(['ffmpeg','-v','error','-xerror','-y','-f','concat','-safe','0','-i',str(d/'list.txt'),'-i',str(src),'-map','0:v','-map','1:a','-map_chapters','1','-map_metadata','1','-c','copy','-tag:v','hvc1','-movflags','+faststart',str(d/'master.mp4')],check=True)
 m=meta(d/'master.mp4')
 assert int(m['nb_frames'])==18840 and abs(float(m['duration'])-314)<.002,m
 (d/'master.mp4').replace(out)
 print('done')
