import numpy as np, wave,scipy.signal as sig
from voice import lines
from pathlib import Path
rng=np.random.default_rng(73)
R=48000;dur=65
mix=np.zeros((R*dur,2))
def add(start,a,pan=0):
 i=round(start*R);n=min(len(mix)-i,len(a));mix[i:i+n]+=a[:n,None]*np.array([1-pan,1+pan])
def noise(start,d,f,amp,kind='lowpass',pan=0):
 t=np.arange(round(R*d))/R
 a=sig.sosfilt(sig.butter(3,f,kind,fs=R,output='sos'),rng.normal(size=len(t)))
 add(start,a/np.std(a)*amp*np.sin(np.pi*t/d)**1.4,pan)
def note(start,d,m,amp,attack=.9,pan=0,pluck=False):
 t=np.arange(round(R*d))/R
 f=440*2**((m-69)/12);p=2*np.pi*f*t
 a=(np.sin(p)+.34*np.sin(2.002*p)+.2*np.sin(3.009*p)+.23*np.sin(.998*p))*(1-np.exp(-t/attack))*(1-np.exp((t-d)/.4))
 if pluck:a=(a+.21*np.sin(p*5.012)*np.exp(-t*5))*np.exp(-t*1.39)
 add(start,a*amp,pan)
for j,(st,end,ch) in enumerate([(0,6,[38,45,52,57]),(6,12,[34,41,50,57]),(12,16,[36,43,50,55]),(16,21,[41,48,57,64]),(21,28,[31,38,46,57]),(28,35,[38,45,53,60]),(35,39,[33,40,52,58]),(40,44,[50,57]),(44,46,[36,43,50]),(46,49,[34,41,50,53,60]),(49,53,[36,43,52,55,62]),(53,57,[41,48,57,64]),(57,61,[36,43,55,62]),(61,65,[38,45,53,57])]):
 for k,m in enumerate(ch):note(st,end-st+1.1,m,(.013 if st==40 else .029 if st<45 else .035),.85,(k%2-.5)*.55)
for st in [0,5.85,11.85,15.94,21,23.98,27.92,34.95,44,46,49,52.92,57,61]:
 t=np.arange(2*R)/R
 add(st,.125*np.sin(2*np.pi*(41*t-4*np.exp(-23*t)))*np.exp(-3.4*t))
 noise(max(0,st-1.4),2.8,160,.027)
for st,notes in [(2,[74,69,65]),(12,[62,69,74,76]),(16,[77,76,74,69,72]),(28,[62,65,69,72,74]),(40,[74]),(46,[62,69,74,77,81,84,81,77]),(53,[77,76,74,69]),(57,[69,72,74]),(61,[62,69,74])]:
 for k,m in enumerate(notes):note(st+.68*k,4,m,.058,.008,.29*(-1)**k,True)
for t in np.arange(6.3,12,.6):noise(t,.2,390,.046)
for t in [0,32,44,50]:noise(t,8,480,.011,pan=.3)
for p in [-.46,.46]:noise(51.6,8,2200,.009,'highpass',p)
for t in [16,17.6,19.5,54.2]:
 x=np.arange(16000)/R;add(t,.014*np.sin(2*np.pi*(1780*x+260*x*x+15*np.sin(x*26)))*np.sin(np.pi*x*3)**2,.54)
def ts(t):
 x=round(t*1000);return f'00:{x//60000:02}:{x//1000%60:02},{x%1000:03}'
subs=''
lines.append((31.96,'凤凰醒了，雨就回来了。','Yunjian'))
for j,i in enumerate([0,1,2,3,4,5,6,12,7,8,9,10,11]):
 t,line,v=lines[i]
 if i==9:t=45.83
 if i==10:t=53
 with wave.open('prophecy.wav' if i==12 else f'{i}.wav') as w:x=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768
 x=x[:np.where(abs(x)>.002)[0][-1]+2300]
 x=sig.sosfilt(sig.butter(2,85,'highpass',fs=R,output='sos'),x)
 x=.52*np.tanh(x*.36/np.std(x))
 add(t,x)
 for z in range(1,9):
  add(t+z*.074,x*(.16 if i in [4,5] else .065)*.72**z,.42*(-1)**z)
 subs+=f'{j+1}\n{ts(t+.13)} --> {ts(t+max(len(x)/R+.26,2.16))}\n{line}\n\n'
Path('story.srt').write_text(subs,encoding='utf-8-sig')
with wave.open('mix.wav','w') as w:
 w.setparams((2,2,R,0,'NONE','none'));w.writeframes((np.tanh(mix*1.42)*31000*np.minimum(1,np.arange(len(mix),0,-1)[:,None]/68000)).astype('<i2').tobytes())

