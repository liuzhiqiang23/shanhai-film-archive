from pathlib import Path
import subprocess as sp,sys
from PIL import Image, ImageFont, ImageDraw
import numpy as np
from scipy.io import wavfile
d=Path('temp/uhd')
b=Path('temp/neutral')
if not (b/'ambience.wav').exists():sp.run([sys.executable,'-B','flight/neutral/sound.py'],check=True)
r,bg=wavfile.read(b/'music.wav')
rate,amb=wavfile.read(b/'ambience.wav',mmap=True)
assert r==rate==48000
data=[(3,39,1,'教学区','1.043:0.001:1.043',1800,1040),(9,177,1.5,'湖畔日落','1.025:-0.007:1.064',2100,1210),(13,247,1,'校门夜雨','1.024:0.018:1.04',1870,1160),(16,283,1,'雪中长阶','1.039:0.004:1.018',1920,970)]
song=bg[:30*r].copy()*.265
length=int(r*7.5)
for n,(i,t,ss,name,grade,x,y) in enumerate(data):
 start=int((t+ss)*r)
 a=amb[start:start+length].astype('f')/32768*1.22
 fade=np.linspace(0,1,12000)[:,None]
 a[:12000]*=fade
 a[-12000:]*=fade[::-1]
 song[n*length:(n+1)*length]+=a
song[:12000]*=fade
song[-48000:]*=np.linspace(1,0,48000)[:,None]
wavfile.write(d/'compare.wav',r,song)
def font(size,bold=False):
 return ImageFont.truetype('C:/Windows/Fonts/msyh'+('bd' if bold else '')+'.ttc',size)
for n,(i,t,ss,name,grade,x,y) in enumerate(data):
 bar=Image.new('RGB',(1920,120),'#101a20')
 g=ImageDraw.Draw(bar)
 for left,txt,sub,c in [(0,'1080P   /   30 FPS','原版','#d8e1e6'),(960,'4K   /   60 FPS','新版','#93efd0')]:
  g.rectangle((left+40,35,left+46,85),fill=c)
  g.text((left+70,58),txt,font=font(36,True),fill=c,anchor='lm')
  g.text((left+430,58),sub+'   ·   '+name,font=font(30),fill='white',anchor='lm')
  g.text((left+905,58),'0'+str(n+1)+'   /   04',font=font(24),fill='#a6bdc6',anchor='rm')
 bar.save(d/f'bar{i}.png')
 f=d/f'ab{i}.mp4'
 if f.exists() and f.stat().st_size>0:continue
 filters=f'[0:v]crop=480:480:{(x-480)//2}:{(y-480)//2},scale=960:960:flags=lanczos,fps=60,setpts=N/(60*TB)[a];[1:v]trim=start_frame={int(ss*60)},crop=960:960:{x-480}:{y-480},eq={grade},scale=in_color_matrix=bt601:out_color_matrix=bt709,setpts=N/(60*TB)[b];[a][b]hstack,drawbox=x=959:y=0:w=2:h=960:color=white@0.62:t=fill[ab];[ab][2:v]vstack,format=yuv420p[v]'
 sp.run(['ffmpeg','-v','error','-y','-filter_complex_threads','3','-threads','2','-ss',str(t+ss),'-t','7.6','-i','film/Campus-Flight-Music-HD.mp4','-threads','3','-framerate','60','-f','h264','-i',str(d/f'full{i}.h264'),'-loop','1','-framerate','60','-t','7.5','-i',str(d/f'bar{i}.png'),'-filter_complex',filters,'-map','[v]','-frames:v','450','-r','60','-c:v','libx264','-threads','3','-preset','veryfast','-crf','14','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',str(f)],check=True)
 print(i,flush=True)
(d/'ab.txt').write_text(''.join(f'file ab{i}.mp4\n' for i,*_ in data),'ascii')
sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(d/'ab.txt'),'-i',str(d/'compare.wav'),'-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart','film/Campus-Flight-UHD60-Compare.mp4'],check=True)

