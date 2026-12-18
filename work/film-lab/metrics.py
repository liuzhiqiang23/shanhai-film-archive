import cv2 as c,numpy as np
from pathlib import Path
def read(k,i):
 return c.imread(f'public/{k}{i}.png')
for k in ['base','up','plus']:
 ps=[];ss=[];dt=[]
 for i in range(1,37):
  a,b=read('ref',i),read(k,i)
  ps.append(c.PSNR(a,b))
  a,b=[c.cvtColor(x,c.COLOR_BGR2GRAY).astype('float32') for x in (a,b)]
  g=lambda x:c.GaussianBlur(x,(11,11),1.5)
  x,y=g(a),g(b)
  ss.append((((2*x*y+6.5025)*(2*(g(a*b)-x*y)+58.5225))/((x*x+y*y+6.5025)*(g(a*a)+g(b*b)-x*x-y*y+58.5225)))[5:-5,5:-5].mean())
  if i>1:dt.append(np.abs((a-b)-prev).mean())
  prev=a-b
 print(k,'PSNR SSIM delta-error',*[round(float(np.mean(v)),5) for v in (ps,ss,dt)])
 if k!='base':print('GPU max MiB,peak %',np.loadtxt(k+'-gpu.csv',delimiter=',').max(axis=0))
