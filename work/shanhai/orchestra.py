import numpy as np,scipy.signal as sig,subprocess as sp,wave
from voices_long import lines
from pathlib import Path
R=48000;rng=np.random.default_rng(306)
A=np.zeros((R*400,2),'f')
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
subs=[];last=0
for i,(st,c,text) in enumerate(lines()):
 t=float(st)
 raw=sp.check_output(['ffmpeg','-v','error','-i','8.wav' if st=='313' else 'voices/'+st+'.mp3','-ar','48000','-ac','1','-f','s16le','-'])
 a=np.frombuffer(raw,'<i2')/32768
 nz=np.flatnonzero(abs(a)>.005);a=a[:nz[-1]+3300]
 assert t>last,(t,last)
 last=t+len(a)/R
 if c=='台' or (c=='父' and t>200):
  a=filt(a,[260,4400],'bandpass')
  wind(t-.16,.38,.018,3800,'highpass',.25);wind(last-.06,.22,.012,4500,'highpass',-.25)
  if c=='台':note(t-.17,84,.24,.036,0,'bell')
 a=filt(a,80,'highpass')
 a=np.tanh(a*.31/np.std(a))*.57
 add(t,a)
 if c in ['石','龙']:
  y=sig.resample_poly(a,117,100)
  add(t+.012,y*.22)
 for j in range(1,11):add(t+.078*j,a*(.142 if c in ['石','龙','童'] else .062)*.74**j,.5*(-1)**j)
 print(t,c,round(last,2),flush=True)
 start=t+max(0,nz[0]/R-.16);end=min(399,max(t+2.35,last+.23))
 subs.append((start,end,text))
Path('long.srt').write_text(''.join(f'{j+1}\n{ts(t)} --> {ts(end)}\n{text}\n\n' for j,(t,end,text) in enumerate(subs)),encoding='utf-8-sig')
Path('cue.txt').write_text('\n'.join(f'{t:.3f} {end:.3f} {line}' for t,end,line in subs),encoding='utf-8')
for bar in range(80):
 t=bar*5;root=[38,34,41,36,38,33,34,36][bar%8]
 if 228<=t<275:root=[38,41,34,36][bar%4]
 if t>=345:root=[41,36,38,34][bar%4]
 charge=320<=t<355
 quiet=t<15 or 225<=t<274 or 297<=t<317 or 365<=t<383
 if t in [310,315,375]:continue
 gain=.012 if quiet else (.041 if charge else .026)
 for j,offset in enumerate([0,7,12,15 if root in [33,38] else 16,26]):
  note(t+.09*j,root+offset,6.9,gain*(1 if j<3 else .56),.26*(-1)**j)
 if t<20 or quiet:continue
 if 20<=t<=67 or 82<=t<=136 or 200<=t<=224 or 275<=t<297 or charge:
  for j in range(8 if charge else 4):
   x=t+j*(.625 if charge else 1.25)
   note(x,root+[12,19,24,19,12,24,31,19][j],2.6,.025 if not charge else .042,.39*(-1)**j,'pluck')
   if j%2==0:note(x,31,1.4,.074 if not charge else .123,0,'hit')
 if bar%2==0:wind(max(0,t-2.5),9,.013,148)
for st,mel in [(0,[74,69,65]),(15,[65,69,72,74]),(36,[62,69,74]),(63,[74,69,65]),(74,[77,76,74,69,65]),(103,[65,69,72,74]),(129,[50,57,62]),(144,[62,69,74,77,76]),(175,[74,72,69,67,65,62]),(199,[74,69,65]),(230,[74,69,65]),(251,[65,69,72,74]),(275,[62,65,69,74]),(300,[74,69,65]),(319,[62,65,69,74,77,81,84,86]),(343,[74,77,79,81,84,86]),(356,[86,81,77]),(380,[65,69,74,77,76,74]),(394,[74,69,65])]:
 for j,m in enumerate(mel):
  x=st+j*(.73 if 310<st<355 else 1.05)
  note(x,m,4,.055,.28*(-1)**j,'bell' if st in [0,63,199,230,300,356,394] else 'pluck')
  if st in [74,144,175,275,319,343,380]:note(x+.15,m-12,1.69,.039,-.32,'air')
for st in [12,64,365.6]:
 for j in range(3):
  t=st+j*.56;note(t,54+3*j,.58,.16,-.33+j*.25,'hit');wind(t,.052,.062,2800);note(t,81-j*2,1.5,.046,.34,'bell')
for t in [19,39,54,72,82,96,110,119,128,137,145,158,174,192,200,216,225,232,275,291,305,319,325,330,335,341,346,355,364,383,391]:
 note(t,29,2.9,.15,0,'hit');wind(t-1.2,2.65,.033,125)
for st in [82,126,134,151,193,200,323,332,339]:
 for j in range(8):note(st+j*.11,30+j*2,3,.023,.45*(-1)**j,'bow')
for t in np.arange(46.3,52,.60):wind(t,.21,.045,520)
for t in np.arange(84,91,1.75):wind(t,.65,.069,168);note(t+.25,29,2,.16,0,'hit')
for t in [128,129.5,131,132.5,134,211,213,215,318,319,320,321,322]:
 for j in (0,.21):note(t+j,35,1,.12 if j==0 else .063,0,'hit')
for t in np.arange(322,354,1.68):
 wind(t,.97,.037,355,'lowpass',.31*np.sin(t));wind(t,.9,.012,1650)
for t in [74,76,78,80,152,156,173,175,189,345,350,354,362,367,371,373,380,385,390,395]:
 for j in range(5):
  u=seq(.23);f=rng.uniform(550,1750);add(t+j*.27,np.sin(2*np.pi*f*(u-.64*u*u))*np.sin(np.pi*u/.23)**2*.012,rng.uniform(-.82,.82))
for t in range(343,399,3):
 for pan in [-.65,.65]:wind(t,5.95,.012 if t>352 else .006,1790,'highpass',pan)
for t in [366,368.5,372.3]:note(t,83,2,.092,0,'bell')
for i in range(0,len(A),R*5):
 a=A[i:i+R*5];a[:]=np.tanh(a*1.35)*.9
A[-R*3:]*=np.linspace(1,0,R*3)[:,None]
with wave.open('long.wav','w') as w:
 w.setparams((2,2,R,0,'NONE','none'));w.writeframes((32767*A).astype('<i2').tobytes())
