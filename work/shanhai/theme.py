import numpy as np,scipy.signal as sig,subprocess as sp,wave
from voices_long import lines
from pathlib import Path
R=48000;rng=np.random.default_rng(306)
A=np.zeros((R*60,2),'f')
def add(t,x,p=0):
 i=round(t*R);n=min(len(x),len(A)-i)
 if n>0:A[i:i+n]+=x[:n,None]*np.array([1-p,1+p],dtype='f')
def seq(d):return np.arange(round(d*R))/R
def filt(x,f,k):return sig.sosfilt(sig.butter(3,f,k,fs=R,output='sos'),x)
def wind(t,d,a,f,kind='lowpass',p=0):
 u=seq(d);x=filt(rng.normal(size=len(u)),f,kind);add(t,x/np.std(x)*a*np.sin(np.pi*u/d)**1.7,p)
def note(t,n,d,a,p=0,style='bow'):
 u=seq(d);k=2*np.pi*440*2**((n-69)/12)
 v=k*u+.052*np.sin(32*u)
 if style=='bow':
  y=sum(np.sin(v*(1+j*.0018)+p*.12*j) for j in [-1,0,1])/3+.27*np.sin(2*v)+.13*np.sin(3*v)+.055*np.sin(4*v)
  y*=np.sin(np.pi*u/d)**.92
 elif style=='pluck':
  y=(np.sin(v)+.38*np.sin(2.01*v)+.18*np.sin(3*v)+.09*np.sin(4.1*v))*np.exp(-1.52*u)*(1-np.exp(-280*u))
 elif style=='bell':
  y=sum(np.sin(v*j)*g*np.exp(-u*h) for j,g,h in [(1,1,.77),(2.73,.33,1.7),(3.01,.27,.59),(5.46,.17,2.9)])*(1-np.exp(-340*u))
 elif style=='hit':
  y=np.sin(v-11*np.exp(-34*u))*np.exp(-3.8*u)*(1-np.exp(-1000*u))
 else:
  y=(np.sin(v+.22*np.sin(28*u))+.16*np.sin(2*v))*(1-np.exp(-9*u))*np.sin(np.pi*u/d)**.8
 y*=a*np.minimum(1,(d-u)*5);add(t,y,p)
 if style in ['bell','pluck','air']:
  for j in range(1,6):add(t+.217*j,y*.23*.65**j,p*(-1)**j)
def ts(t):
 v=round(t*1000);return f'00:{v//60000:02}:{v//1000%60:02},{v%1000:03}'

for j,r in enumerate([38,34,36,38,41,36,38,34,36,41,38,38]):
 t=j*5
 for k in [0,7,12,19,24]:note(t,r+k,6.7,.047,k*.025-.35,'bow')
 for i in range(8):
  note(t+i*.625,r+[12,19,24,26,24,19,12,19][i],2.5,.079,.24*(-1)**i,'pluck')
  if i%2==0:note(t+i*.625,31,1,.145,0,'hit')
for st in [0,6,12,18,24,34,40,46,56]:
 note(st,30,2,.24,0,'hit');wind(max(0,st-1),2.6,.052,137)
 for i,m in enumerate([62,69,74,77,76,74]):
  note(st+i*.7,m,3,.07,.18,'air' if st>=18 else 'bell')
for t in range(2,60,4):wind(t,5,.012,520)
for i in range(0,len(A),R*5):
 a=A[i:i+R*5];a[:]=np.tanh(a*1.35)*.9
A[-R*3:]*=np.linspace(1,0,R*3)[:,None]
with wave.open('legends.wav','w') as w:
 w.setparams((2,2,R,0,'NONE','none'));w.writeframes((32767*A).astype('<i2').tobytes())
