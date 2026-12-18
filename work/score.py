import numpy as np
from scipy.io import wavfile
from scipy import signal,ndimage
from pathlib import Path
from functools import lru_cache
import warnings
warnings.filterwarnings('ignore')
rng=np.random.default_rng(3900)
sr=48000
N=sr*60
n=lambda s:round(s*sr)
tarr=lambda s:np.arange(n(s),dtype=np.float32)/sr
def filt(x,hz,mode='low',order=2):
    return signal.sosfilt(signal.butter(order,hz,btype=mode,fs=sr,output='sos'),x,axis=0).astype('f')
def rms(x): return np.sqrt(np.mean(x*x)+1e-14)
def peak(x):return np.max(np.abs(x))
def noise(t,band):
    y=filt(rng.standard_normal(len(t),dtype=np.float32),band,'band')
    return y/rms(y)
def fade(t,d=0.1,r=0.24):
    return np.sin(np.minimum(t/d,1.)*1.5708)**2*np.sin(np.minimum((t[-1]-t)/r,1.)*1.5708)**2
def empty():return np.zeros((N,2),'f')
music,voice,air=empty(),empty(),empty()
def put(x,time,pan=0,dst=music):
    pos=n(time)
    if pos<0: x=x[-pos:];pos=0
    v=dst[pos:pos+len(x)]
    if x.ndim==1: x=x[:,None]
    v+=x[:len(v)]*np.array([np.sqrt(1-pan),np.sqrt(1+pan)],'f')
def wavfileout(file,x): wavfile.write(file,sr,x.astype('f'))
@lru_cache(maxsize=18)
def sample(code):
    file=next(Path('wav').glob(code+'*.wav'))
    rate,x=wavfile.read(file)
    a=x.astype(np.float32)
    if a.ndim==2:a=a.mean(1)
    a=a/peak(a)
    start=np.where(np.abs(a)>.02)[0][0]
    a=a[max(0,start-round(.012*rate)):]
    return a,rate
def play(code,rate,duration,shape=None):
    x,fs=sample(code)
    t=tarr(duration)
    inds=t*fs*rate if shape is None else np.cumsum(shape*fs*rate/sr)
    a=np.interp(inds,np.arange(len(x)),x,right=0).astype('f')
    return a,t
def touch(x):
    # Match power in a short window near the attack.
    L=int(sr*.054)
    y=x[:len(x)//L*L].reshape(-1,L)
    return max(np.percentile(np.sqrt((y*y).mean(axis=1)),100),.025)
keys={'h':{38:'KSHarp_D2',45:'KSHarp_A2',48:'KSHarp_C3',52:'KSHarp_E3',55:'KSHarp_G3',62:'KSHarp_D4',69:'KSHarp_A4',72:'KSHarp_C5'},
'c':{36:'susvib_C1',43:'susvib_G1',50:'susvib_D2',57:'susvib_A2',60:'susvib_C3'},
'v':{55:'VlnEns_susVib_G2',62:'VlnEns_susVib_D3',69:'VlnEns_susVib_A3',72:'VlnEns_susVib_C4'},
'f':{60:'LDFlute_expvib_C3',64:'LDFlute_expvib_E3',69:'LDFlute_expvib_A3',72:'LDFlute_expvib_C4'},
's':{43:'spic_G1',50:'spic_D2'}}
def note(kind,when,midi,duration,vol,pan,bend=0):
    dur=duration
    base=min(keys[kind],key=lambda b:abs(midi-b))
    code=keys[kind][base]
    diff=midi-base+dict(c=.008,h=.079,v=.01,s=0,f=.02)[kind]+rng.normal(0,.011)
    t=tarr(dur)
    pitch=1+0*t
    if kind=='f':
        pitch*=2**((-bend*np.exp(-t/.065)-.15*np.maximum((t-dur+.22)/.22,0))/12)
        if dur<.65:code=code.replace('expvib','susNV')
    if kind=='h':
        pitch*=2**((.12*np.exp(-t/.075)+bend*(np.exp(-((t-.53)/.16)**2))+.056*np.sin(t*28)*np.exp(-((t-.72)/.5)**2))/12)
    a,t=play(code,2**(diff/12),dur,pitch)
    if kind=='h':
        # Short, bright, slightly inharmonic attack over the plucked string.
        f=440.*2**((midi-69)/12)
        ph=2*np.pi*f*np.cumsum(pitch)/sr
        for h,s in [(1,.16),(2,.095),(3,.085),(4,.07),(5,.051),(6,.032),(8,.027),(11,.018)]:
            a+=s*np.cos(h*ph*(1+.000072*h*h))*np.exp(-t*(1.4+.48*h))
        a+=.027*noise(t,[1900,6100])*np.exp(-t*68)
        a*=fade(t,.003,min(.5,dur*.35))*np.exp(-.48*t)
    if kind in ['c','v']:
        a*=fade(t,min(.7,dur*.26),min(1.15,dur*.33))*(.78+.22*np.sin(t/dur*np.pi))
    if kind=='f':
        a+=.012*noise(t,[1250,6100])
        a*=fade(t,min(.125,dur*.26),min(.32,dur*.38))*(.9+.1*np.cos(5*t/dur))
    if kind=='s': a*=fade(t,.003,dur*.35)
    put(a*(vol/touch(a)),when,pan)
def blow(items):
    for when,midi,dur,vol,bend in items:note('f',when,midi,dur,vol,-.23,bend)
def qin(items):
    for t,m,v,*b in items:
        note('h',t,m,3.3 if m<60 else 2.45,v,rng.uniform(.08,.34),b[0] if b else 0.)
def chord(when,dur,bass,mid,top,vol):
    for kind,m,p,rel,offset in [('c',bass,.15,1.,-.28),('c',mid,-.42,.68,-.1),('v',top,-.13,.51,.12),('v',top+.025,.49,.26,.31)]:
        note(kind,when+offset,m,dur+.82,vol*rel,p)
    t=tarr(dur+.84)
    ph=2*np.pi*440*2**((bass-81)/12)*t
    put((np.sin(ph)+.25*np.sin(2*ph))*fade(t,.53,.97)*vol*.77,when-.22)
def hit(t,vol=1,high=False):
    a=rng.choice(['EthnicLargeSticks_hit_f','EthnicLargeSticks_hit_mf']) if high else 'EthnicLargeMallet_hit_ff'
    x,z=play(a,(1.01 if high else .79)*rng.uniform(.97,1.02),1.48)
    put(x*vol*.168/touch(x)*fade(z,.001,.33),t,rng.uniform(-.34,.34))
    if not high:
        x,z=play('BDrumNewhit_v6' if vol>.65 else 'BDrumNewhit_v3',rng.uniform(.69,.81),2.7)
        put(x*.163*vol/touch(x)*fade(z,.001,.47),t+.008)
        y=np.sin(2*np.pi*(45*z+2.25*(1.-np.exp(-z*26))))
        put(y*vol*.225*fade(z,.013,.3)*np.exp(-4.2*z),t+.018)
def chime(when,vol):
    a,t=play('gong',1.017,4.)
    put(a*fade(t,.014,1.36)*vol/touch(a),when,-.19)
    t=tarr(5.3)
    for j,v in enumerate([1,2.004,2.71,4.29,5.66,7.32,8.17]):
        put(np.sin(2*np.pi*146.83*v*t)*np.exp(-(.85+j*.33)*t)*fade(t,.012,.55)*vol*.95/(1+.53*j),when+.035,.34)
# Water theme, 80 bpm. The upper voice answers each spoken line.
chime(.12,.052)
qin([(.35,50,.15,.5),(.87,57,.065),(1.18,62,.066),(3.98,69,.108,.46),(4.62,67,.061),(4.99,65,.082),(5.4,62,.045)])
chord(.38,5.6,38,45,62,.035)
chord(5.87,5.52,38,50,57,.060)
chord(11.08,5.35,36,43,55,.057)
blow([(4.49,69,1.79,.052,1.25),(6.08,72,.39,.045,.31),(6.36,69,1.14,.039,.41),(9.04,67,.57,.053,1.13),(9.5,65,.62,.060,.15),(10.01,62,1.59,.069,.7),(13.97,60,.57,.048,.2),(14.42,62,1.49,.066,1.7)])
qin([(6,38,.125),(6.11,50,.085,.6),(8.25,45,.08),(9,50,.12),(9.74,57,.088),(10.14,60,.06),(10.53,62,.066),(11.24,43,.10),(11.32,55,.076),(12.75,48,.09),(13.86,55,.1,.8),(14.26,60,.107),(14.98,67,.084),(15.4,65,.059),(15.7,62,.086)])
# A procession that breaks into hoofbeats.
for t,v in [(5.99,.49),(8.99,.24),(11.23,.65),(12.74,.28),(14.24,.46),(15.75,.55),(16.50,.97),(17.99,.78),(19.51,.89),(20.99,.76),(21.74,.58),(22.48,1.02)]:
    hit(t,v)
for t,v in [(13.85,.13),(15.36,.2),(16.12,.29),(16.31,.21),(17.07,.43),(17.24,.38),(17.62,.18),(18.59,.47),(18.76,.33),(19.10,.24),(19.84,.22),(20.06,.39),(20.23,.44),(20.62,.25),(21.20,.37),(21.54,.4),(21.93,.49),(22.13,.31),(22.31,.42)]: hit(t,v,True)
chord(16.35,3.06,38,45,65,.081)
chord(19.37,3.06,34,41,62,.09)
for j in range(16):
    k=[38,50,45,50,38,50,45,50,41,50,46,50,43,53,46,53][j]
    note('s',16.48+j*.375+rng.normal(0,.009),k,.74,.068 if j%2 else .095,(-1)**j*.32)
blow([(18.84,69,.64,.055,1),(19.36,72,.78,.066,0),(19.99,74,1.72,.067,1.3),(21.53,72,.59,.053,.35),(21.98,69,.83,.06,.22)])
chime(22.54,.106)
chord(22.52,5.13,38,45,57,.064)
qin([(22.5,38,.16),(22.57,50,.132),(24.73,57,.073,.74),(26.11,65,.089),(26.72,62,.083),(27.54,57,.062)])
# A nearly empty desk, then a distant flute.
qin([(28.58,45,.104),(28.76,52,.070),(30.75,57,.063,.86),(31.54,60,.078),(32.26,62,.093,.56),(33.7,55,.061),(34.49,43,.116),(35.7,50,.07),(37.14,55,.086,.84),(38.68,57,.073),(39.05,60,.061),(39.77,62,.081)])
chord(29.3,5.2,45,52,60,.03)
chord(34.22,6.19,43,50,58,.049)
blow([(32.05,65,.48,.044,.5),(32.44,62,1.24,.057,1.23),(33.55,60,1.08,.041,.63),(36.85,57,.45,.047,.6),(37.19,60,.85,.062,.25),(37.93,62,1.39,.066,.72),(39.15,60,1.16,.061,.15)])
# Daylight, and return to the same river.
chord(40.43,3.55,41,48,57,.058)
chord(43.84,3.51,36,43,60,.055)
qin([(40.52,41,.117),(40.61,53,.086),(41.22,60,.07),(42.01,65,.095,.47),(43.56,57,.061),(43.96,60,.094),(44.34,62,.082),(44.61,65,.096),(45.58,67,.073,.61),(46.27,69,.091)])
blow([(40.24,65,1.57,.063,1.55),(41.64,67,.65,.046,.31),(42.14,69,1.31,.048,.86),(44.36,72,.49,.056,.62),(44.73,69,.94,.069,.36),(45.57,67,1.16,.063,.53),(46.6,65,.71,.053,.25)])
for j,m in enumerate([50,53,55,57,60,62,65,67,69,72,74]):
    qin([(46.48+.065*j,m,.026+.005*j)])
chord(47.18,3.0,34,41,65,.071)
chord(50.08,3.43,36,43,67,.077)
for t,v in [(47.23,.74),(48.72,.33),(50.23,.56),(51.76,.4),(53.21,.56)]:hit(t,v)
qin([(47.27,46,.118),(48.76,53,.074),(49.49,58,.089),(50.26,43,.116),(51.78,55,.076),(52.48,60,.091),(53.22,67,.089)])
chime(53.92,.046)
chord(53.83,4.84,38,45,62,.044)
blow([(51.75,67,.73,.043,1.08),(52.31,69,.96,.068,.4),(53.12,72,.45,.049,.28),(53.43,69,.78,.068,.18),(54.07,65,.7,.064,.38),(54.64,67,.51,.061,.53),(55.04,62,2.08,.072,1.0)])
qin([(53.97,38,.122),(54.07,50,.085),(55.48,57,.059),(56.32,62,.08,.42),(57.41,50,.073),(57.49,62,.062)])
print('music',rms(music),peak(music),flush=True)
