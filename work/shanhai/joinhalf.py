import subprocess as sp,time,json,cv2 as cv,numpy as np
from sequence import shots
from pathlib import Path
out=Path('../../outputs')
basename='Shanhai-V2-200s-NoBGM'
master=out/(basename+'.mp4')
mobile=out/(basename+'-mobile.mp4')
def stream(p):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream=duration,codec_name,nb_frames,width,height,avg_frame_rate,start_time,sample_rate','-of','json',str(p)]))['streams']
def validate(f):
 data=stream(f)
 print(str(f),data,f.stat().st_size,flush=True)
 assert len(data)==2 and data[0]['nb_frames']=='4800' and data[0]['avg_frame_rate']=='24/1'
 assert all(abs(float(s['duration'])-200)<.028 for s in data)
 sp.run(['ffmpeg','-v','error','-xerror','-i',str(f),'-f','null','-'],check=True)
def run(s):
 sp.run(('ffmpeg -v error -y '+s).split(),check=True)
def notes():
 srt=Path('long.srt').read_text(encoding='utf-8-sig').strip().split('\n\n')[:28]
 assert srt[-1].startswith('28\n') and '你抬头看' in srt[-1]
 (out/(basename+'.srt')).write_text('\n\n'.join(srt)+'\n',encoding='utf-8-sig')
 c=(out/'Shanhai-400s-credits.md').read_text(encoding='utf-8-sig')
 c=c[:c.index('| 03′17')].replace('长片版   06′40″','前半段试映版   03′20″')+'''| 03′17″ | 凤凰初现，试映至此。 |

## 试映版本

- 宽银幕版 1920 × 816，手机版 1280 × 720 含上下黑边，均为 24 帧每秒，32 个镜头，28 条中文字幕。画面已有字幕，单独的 SRT 供剪辑时校对。
- 保留合成对白和环境音效，不含背景音乐。另附 48 kHz 双声道 WAV，剪辑时使用这条音轨请将原视频静音。
- 用《溪山有路》的部分建模函数生成了新湖岸、楼阁、草木等。地貌、水面反射与运动景深在 OpenGL 中绘制。石灵采用骨骼动画和分关节权重，凤凰按网格连接关系区分头颈和翼面。部分人物和特写使用本片已有的 Blender 素材。03′01″ 至 03′10″ 含基于模型参考图生成的 Gemini 画面。部分镜头源宽 1280 像素。
- 工作目录 work/shanhai，主入口 half.py 和 joinhalf.py。仅渲染到第 4800 帧。

'''+c[c.index('## 来源与署名'):]
 (out/(basename+'-credits.md')).write_text(c.replace('配乐与环境音为程序合成。','环境音效由程序合成。'),encoding='utf-8')
notes()
wav=out/(basename+'.wav')
run(f'-i dialogue_fx.wav -t 200 -af afade=t=out:st=199.05:d=0.95 -c:a pcm_s16le {wav}')
ts=[s[0] for s in shots if s[0]<200]+[200]
listing=[]
for a,b in zip(ts,ts[1:]):
 p=Path(f'halfparts/{a:03}.mp4')
 for _ in range(400):
  if p.exists():break
  time.sleep(1)
 data=stream(p)[0]
 assert int(data['nb_frames'])==24*(b-a) and abs(float(data['duration'])-(b-a))<.01,(a,data)
 listing.append(f"file '{p.as_posix()}'\nduration {b-a}\n")
 print(a,b,flush=True)
Path('half.ffconcat').write_text(''.join(listing))
run(f'-f concat -safe 0 -i half.ffconcat -i {wav} -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart {master}')
validate(master)
run(f'-i {master} -vf scale=1280:544:flags=lanczos,pad=1280:720:0:88 -c:v h264_nvenc -preset p5 -rc vbr -cq 21 -b:v 3100k -maxrate 6000k -bufsize 8800k -c:a copy -movflags +faststart {mobile}')
validate(mobile)
cap=cv.VideoCapture(str(master))
def shot(t,w):
 cap.set(cv.CAP_PROP_POS_FRAMES,round(24*t))
 ok,im=cap.read();assert ok
 return cv.resize(im,(w,round(w*816/1920)),interpolation=cv.INTER_AREA)
def sheet(times,w,n,dst):
 frames=[shot(t,w) for t in times]
 grid=np.vstack([np.hstack(frames[i:i+n]) for i in range(0,len(times),n)])
 cv.imwrite(str(dst),grid,[cv.IMWRITE_JPEG_QUALITY,94])
sheet([18.7,26.8,45.8,80.6,94.6,146.7,185.,198.75],800,2,out/(basename+'-frames.jpg'))
sheet([a+(b-a)*.61 for a,b in zip(ts,ts[1:])],320,4,'audit-half.jpg')
sheet([90.4,92.6,94.6,96.75,197.5,198,198.7,199.1],520,2,'audit-pose.jpg')
cap.release()
print('DONE')
