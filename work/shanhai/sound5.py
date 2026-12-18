from pathlib import Path
import numpy as np, scipy.signal as sig, scipy.ndimage as nd, wave, shutil, subprocess as sp
P=Path('../../outputs');W=P/'Shanhai-V5-Audio';W.mkdir(exist_ok=True)
R=48000;N=R*200
def load(f):
 with wave.open(str(f)) as w:
  assert w.getframerate()==R and w.getnchannels()==2
  return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype('f').reshape(-1,2)/32768
def write(f,a):
 with wave.open(str(f),'wb') as w:
  w.setparams((2,2,R,0,'NONE','none'));w.writeframes(np.clip(a*32767,-32767,32767).astype('<i2').tobytes())
def filt(x,f,k):
 return sig.sosfilt(sig.butter(2,f,k,fs=R,output='sos'),x,axis=0).astype('f')
dry=load('speech4e.wav')
fx=load(P/'Shanhai-V4-Story.wav')-dry
music=np.zeros_like(dry)
def env(x,db):
 return np.interp(x,[a for a,b in db],[b for a,b in db]).astype('f')
def gain(d):return 10.**(d/20.)
def cue(track,key,src,t,d,level,fi,fo):
 start=round(t*R)
 a=pool[key][round(src*R):round(src*R)+round(d*R)].copy()
 x=np.arange(len(a))/R
 power=np.std(a,dtype='d')
 v=gain(level)/max(power,1e-4)
 mask=np.sin(np.pi*.5*np.clip(np.minimum(x/fi,(d-x)/fo),0,1)).astype('f')
 track[start:start+len(a)]+=a*(mask[:,None]*v)
pool={k:filt(load('music5'+k+'.wav'),38,'highpass') for k in 'abc'}
cue(music,'a',.1,0,14.25,-27,.84,2.24)
cue(music,'b',0,12.92,34.38,-24.4,1.25,2.7)
cue(music,'a',43.5,45,13.7,-27.6,2,1.1)
cue(music,'b',32.63,57.73,22.18,-24.7,.56,2.54)
cue(music,'a',25.5,84.33,35.05,-26.7,2.3,2.11)
cue(music,'a',58.51,121.67,10.42,-25.3,1.9,1.19)
cue(music,'a',102.36,131.31,31.42,-23.6,1.03,2.8)
cue(music,'a',145.8,161.22,12,-26.5,.94,2.95)
cue(music,'a',128.97,171.41,28.59,-24.7,2.7,1.4)
cue(fx,'c',0,73.75,4.52,-33,.88,1.35)
cue(fx,'c',38.51,82.63,6.55,-27,.38,2.1)
cue(fx,'c',31.65,102.96,5.2,-33,.8,1.26)
cue(fx,'c',25.65,126.84,5.86,-33,.55,1.36)
cue(fx,'c',45.31,133.24,5.45,-28,.6,1.72)
cue(fx,'c',51.13,187.33,5.7,-29,.31,1.48)
rng=np.random.default_rng(53)
def add(t,y):
 k=round(t*R);fx[k:k+len(y)]+=y
for t in (7.25,79.19,80.93):
 for i in range(3):
  x=np.arange(int(.48*R))/R
  y=np.zeros_like(x)
  for j,(f,a) in enumerate([(364,.06),(720,.12),(1170,.084),(2391,.027)]):
   f=f*(1. if t<79 else .437)*(1+i*.009)
   y+=np.sin(2*np.pi*x*f)*a*np.exp(-x*(29+j*5))
  y+=rng.standard_normal(len(x))*.084*np.exp(-x*330)
  y*=(1.-np.exp(-x*2900))
  add(t+i*.455,y[:,None]*np.array([.83,1.] if t>80 else [1.,.78]))
for t,d,f,r in [(29,6.6,128,.027),(64.1,4.8,185,.039),(82.3,2.93,94,.047),(129.35,5.8,2600,.016),(145.2,5,3180,.009),(154.63,6.18,2220,.014),(175.18,3.2,3950,.01)]:
 x=np.arange(round(R*d),dtype='f')/R
 y=filt(rng.standard_normal((len(x),2)),[f*.19,f],'bandpass')
 y*=r/y.std()
 pan=.42*np.cos(x/d*np.pi)
 add(t,y*np.column_stack([1+pan,1-pan])*np.sin(np.pi*x[:,None]/d)**1.7)
for start in [128.94,145.3,154.75]:
 for i in range(164):
  x=np.arange(5700)/R;freq=rng.uniform(400,2350);pan=rng.uniform(.19,.81)
  y=np.sin(6.283*freq*x*(1+x*1.44))*np.exp(-x*73.)*(1.-np.exp(-1000*x))
  add(start+rng.random()*4.,rng.uniform(.004,.021)*y[:,None]*np.array([pan,1-pan]))
for j in range(192):
 x=np.arange(2240)/R
 add(187.55+rng.random()*8.42,(rng.normal(size=len(x))*.035*np.exp(-x*rng.uniform(61,190)))[:,None]*rng.random((1,2)))
# Anticipate dialogue onsets and release between phrases.
power=np.std(dry.reshape(-1,960),axis=1)
speech=nd.gaussian_filter1d(nd.maximum_filter1d(np.clip(power/.056,0,1),size=37),sigma=9)
grid=np.arange(20000)*.01
level=env(grid,[(0,0),(5,0),(6.75,-15),(8.6,-15),(9.6,-2),(12,0),(13,6),(23,5),(25.8,0),(47,0),(50,-1),(58,-1),(72,0),(78,-7),(85,-3),(90,0),(114,0),(118,-8),(121,-9),(124,0),(130,-4),(134,2),(153,0),(157,2),(160,-1),(170,0),(181,0),(187,-2),(189,1),(195,4),(198,3),(200,-30)])
music-=.16*filt(music,[740,3750],'bandpass')
music*=np.repeat(gain(level-5.8*speech),480)[:,None]
fx*=np.repeat(gain(-2.7*speech),480)[:,None]
fx[-35000:]*=np.linspace(1,0,35000)[:,None]
dry*=.92
# Stereo-linked peak limiter
def mix(track):
 peak=np.max(abs(track.reshape(-1,960)),axis=1)
 lim=nd.gaussian_filter1d(np.minimum(1,.864/(.01+nd.maximum_filter1d(peak,size=13))),sigma=2)
 return track*np.repeat(lim,480)[:,None]
final=mix(dry+fx+music)
write(P/'Shanhai-V5-Story.wav',final)
write(W/'01-Dialogue.wav',dry)
write(W/'02-Score.wav',music)
write(W/'03-Foley.wav',fx)
shutil.copyfile(P/'Shanhai-V4-Story.srt',P/'Shanhai-V5-Story.srt')
for k,name in zip('abc',['Mountains','Flight','Cavern']):
 sp.run(['ffmpeg','-y','-v','error','-i','music5'+k+'.mp4','-vn','-c:a','copy',str(W/('Gemini-'+name+'.m4a'))],check=True)
for p in (dry,music,fx,final):print(20*np.log10(np.std(p)),np.abs(p).max())
