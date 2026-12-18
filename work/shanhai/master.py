import cv2 as cv,numpy as np,os,sys,subprocess,math
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
from functools import lru_cache
cv.setNumThreads(2)
W,H=1280,544
Y,X=np.mgrid[:H,:W].astype('f')
vg=np.clip(1.07-.25*((X-640)/640)**2-.12*((Y-272)/272)**2,.65,1)[:,:,None]
shade=(1-.57*np.exp(-((Y-490)/62)**2))[:,:,None]
haze=np.clip((Y-275)/270,0,1)[:,:,None]**2
def read(name,k):
 path=Path(f'{name}/{k:03}.png')
 if name in ('portrait','detail'):
  import time
  for _ in range(180):
   if path.exists() and time.time()-path.stat().st_mtime>.4:break
   time.sleep(2)
 a=cv.imread(str(path),-1)
 if a is None:raise ValueError(path)
 return a
def over(a,b):
 alpha=b[:,:,3:4].astype('f')/255
 return (a*(1-alpha)+b[:,:,:3]*alpha).astype('uint8')
def tint(a,k):return np.clip(a.astype('f')*np.array(k,'f'),0,255).astype('uint8')
def soft(a,r=5):return cv.resize(cv.GaussianBlur(cv.resize(a,(320,136)),(0,0),r),(W,H))
ash=cv.imread('ash.png')
def pan(t):return cv.getRectSubPix(ash,(W,H),(750+95*math.sin(t*.4),410+63*math.cos(t*.39)))
def letters(txt,y,size,col=(255,248,226),x=640,anchor='mm',font='simsun.ttc'):
 im=Image.new('RGBA',(W,H));dr=ImageDraw.Draw(im);dr.text((x,y),txt,font=ImageFont.truetype('C:/Windows/Fonts/'+font,size),fill=col,anchor=anchor,stroke_width=1,stroke_fill=(12,13,16,155))
 return np.array(im)[:,:,[2,1,0,3]].copy()
def sec(x):return int(x[3:5])*60+float(x[6:].replace(',','.'))
subs=[]
for z in Path('story.srt').read_text(encoding='utf-8-sig').strip().split('\n\n'):
 _,span,txt=z.splitlines()
 subs.append((*map(sec,span.split(' --> ')),letters(txt,486,34,font='msyh.ttc')))
title=letters('山 海 遗 梦',230,116,(252,219,158),font='STKAITI.TTF')
title+=letters('最  后  的  守  山  人',340,29,(245,226,194))
cv.line(title,(478,302),(802,302),(109,156,193,190),1)
place=letters('2186   /   地 球 近 地 轨 道',80,23,(218,221,220),74,'lm')
rng=np.random.default_rng(22)
pts=rng.random((640,4)).tolist()
def fx(im,t,rain=False):
 f=np.zeros_like(im)
 for x,y,v,q in pts[:620 if rain else 85]:
  a=int((x*W+t*(-94 if rain else 20+24*v)+13*math.sin(y*17+t))%W);b=int((y*H+t*((380+v*440) if rain else (26+33*v)))%H)
  if rain:cv.line(f,(a,b),(a-2,b+int(v*22+6)),(110,101,99),1,cv.LINE_AA)
  else:cv.ellipse(f,(a,b),(int(q*6)+1,int(q*2)+1),t*126+360*v,0,360,(142,140,212),-1,cv.LINE_AA)
 return cv.addWeighted(im,1,f,.37 if rain else .59,0)
def flash(a,t):
 for c,w in [(16,.37),(46,.19),(53,.28)]:
  if abs(t-c)<w*2.5:a=cv.addWeighted(a,1,a,0,185*math.exp(-((t-c)/w)**2))
 return a
def clip(n,idx):return cv.imread(f'{n}/{idx:03}.jpg')
def frame(i):
 t=i/24
 if t<6:
  bg=cv.imread(f'orbit/0_{i:03}.jpg')
  a=over(bg,read('ImperialB',i))
  if .7<t<5:a=over(a,place)
 elif t<12:
  n=i-144
  bg=tint(soft(read('gorge',n)[:,:,:3],3),[.84,.71,.63]);a=over(bg,read('travel',n))
 elif t<16 or 44<=t<46:
  n=i-288 if t<16 else i-1056+96
  a=over(pan(t),read('jade',n))
  a=cv.addWeighted(a,.9,soft(cv.subtract(a,(110,110,110,0)),8),.6,0)
 elif t<21:
  a=fx(read('detail',i-384)[:,:,:3].copy(),t)
 elif t<28:
  n=i-504
  bg=soft(read('gorge',120+round(n*.56))[:,:,:3],1.1)
  k=1+.48*max(0,1-n/134)**1.45
  giant=cv.warpAffine(read('StoneGolemB',n),cv.getRotationMatrix2D((640,58),0,k),(W,H),flags=cv.INTER_CUBIC)
  a=over(tint(bg,[.89,.78,.62]),giant)
  a=fx((a*(1-haze*.97)+bg*(haze*.97)).astype('uint8'),t)
 elif t<35:a=clip('dr',i-672+63)
 elif t<39:
  n=i-840
  a=over(cv.imread(f'orbit/1_{n:03}.jpg'),read('ImperialB',143-n))
 elif t<44:
  n=i-936
  bg=soft(read('gorge',n)[:,:,:3],7)
  a=over(tint(bg,[.64,.51,.38]),read('portrait',n))
  a=tint(a,[.98,.91,.91])
 elif t<54.75:
  a=clip('ph',i-1104)
  if t>53:
   u=(t-53)/1.75
   a=cv.addWeighted(a,1-u*u, tint(read('detail',i-1272+120)[:,:,:3],[1.03,1,.9]),u*u,0)
   a=fx(a,t,True)
 elif t<57:a=fx(tint(read('detail',i-1272+120)[:,:,:3],[1.03,1,.9]),t,True)
 elif t<61:a=cv.imread(f'orbit/2_{i-1368:03}.jpg')
 else:
  a=tint(pan(t),[.42,.34,.22]);a=over(a,title)
 a=flash(a,t)
 fade=min(1,t*1.6,(65-t)*1.24,min(1,abs(t-61)*2.6))
 a=np.clip((a.astype('f')-10)*1.09*vg*fade+3,0,255).astype('uint8')
 for l,r,x in subs:
  if l<=t<r:a=over((a*shade).astype('uint8'),x)
 return a
if __name__=='__main__':
 if 'qa' in sys.argv:
  cv.imwrite('qa.jpg',np.vstack([np.hstack([cv.resize(frame(int(t*24)),(320,136)) for t in row]) for row in [[2,7,10,13],[18,21.1,23.8,26],[28.2,32,34.8,36],[40.3,44.7,47,49],[52.4,54,58,63]]]))
 else:
  p=subprocess.Popen('ffmpeg -loglevel error -y -f rawvideo -pixel_format bgr24 -video_size 1280x544 -framerate 24 -i - -i mix.wav -vf pad=1280:720:0:88,scale=out_color_matrix=bt709,format=yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -crf 15 -preset fast -c:a aac -b:a 256k -movflags +faststart Shanhai-master.mp4'.split(),stdin=subprocess.PIPE)
  for i in range(1560):
   if i%120==0:print(i,flush=True)
   p.stdin.write(frame(i).tobytes())
  p.stdin.close();assert not p.wait()



