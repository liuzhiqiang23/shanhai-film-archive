"""Run after sound.py. Supply the selected 30-second original track as music.wav, stereo float 48 kHz."""
import numpy as np
from scipy.io import wavfile
from pathlib import Path
b=Path('temp/neutral')
r,x=wavfile.read(b/'music.wav')
sr,amb=wavfile.read(b/'ambience.wav')
assert r==sr==48000 and len(x)>=29*r and x.dtype==np.float32
n=len(amb)
song=np.zeros((n,2),np.float32)
song[:29*r]=x[:29*r]
# Five phrases between joins, with a cosine overlap in the steady section.
step=1143018
lo,hi=4*r,5*r
weight=(.5-.5*np.cos(np.linspace(0,np.pi,hi-lo)))[:,None]
for off in range(step,n,step):
 a=off+lo
 if a>=n:break
 end=min(off+hi,n)
 w=weight[:end-a]
 song[a:end]=song[a:end]*(1-w)+x[lo:lo+end-a]*w
 if end<n:song[end:min(n,off+29*r)]=x[hi:min(n-off,29*r)]
t=np.arange(n)/r
g=np.interp(t,[0,.45,52,58,67,74,114,119,178,185,190,209,216,249,256,263,270,292,301,305,310,314],[0,1,1,.86,.86,1,1,.94,1.03,1,.8,.8,.93,.93,1,.96,.81,.81,1,1,1,0])
# Give bird calls, passing cars, rain, lake and bells room above the continuous score.
from scipy.ndimage import gaussian_filter1d
bed=amb.astype('f')/32768
detail=np.diff(bed[:,0],prepend=0)
activity=np.sqrt(np.mean(detail.reshape(-1,480)**2,axis=1))
duck=gaussian_filter1d(np.clip((activity-.003)/.016,0,1),32)
g*=1-.30*np.interp(t,np.arange(len(duck))*.01,duck)
for start,stop in [(20,39),(56,74),(108,116),(116,132),(177,187),(187,214),(248,256),(293,301)]:
 g*=np.interp(t,[start-1.6,start+.3,stop-.5,stop+1.6],[1,.86,.86,1])
song*=g[:,None]*.295
y=song+bed*1.20
y*=min(1,.92/np.abs(y).max())
print('length, peak, minimum 1s music rms',n/r,np.abs(y).max(),np.sqrt(np.mean(song.reshape(-1,r*2)**2,axis=1)).min())
wavfile.write(b/'nature.wav',r,y)
