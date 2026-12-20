"""Synthesize original stereo location ambience. No sampled music."""
from edit import end,base,timeline
import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
sr=48000
rng=np.random.default_rng(7671)
r=rng.uniform
audio=np.zeros((end*sr,2),np.float32)
def time(d):return np.arange(round(sr*d))/sr
def noise(t,lo,hi):
    y=sosfilt(butter(2,[lo,hi],btype='bandpass',fs=sr,output='sos'),rng.standard_normal(len(t)))
    return y/np.std(y)
def add(at,x,pan=0):
    j=round(sr*at)
    n=min(len(x),len(audio)-j)
    if n<=0:return
    if np.ndim(pan):pan=pan[:n]
    audio[j:j+n,0]+=x[:n]*np.sqrt(.5-.48*pan)
    audio[j:j+n,1]+=x[:n]*np.sqrt(.5+.48*pan)
def env(t,d,edge):return np.sin(np.clip(np.minimum(t,d-t)/edge,0,1)*np.pi/2)**2
def phase(f):return np.cumsum(f)*(2*np.pi/sr)
def bird(at,p):
    f=r(1850,3100)
    for j in range(rng.integers(2,5)):
        d=r(.11,.235)
        t=time(d);x=t/d
        a=phase(f*(1+.12*np.sin(x*4.3+j*.16)+.015*np.sin(127*t)-.18*x))
        y=np.sin(x*np.pi)**1.65*(np.sin(a)+.14*np.sin(2*a))
        vol=r(.009,.03)
        add(at,y*vol,p)
        add(at+.105,y*vol*.151,-.5*p)
        at+=d+r(.051,.133)
for start,i,n,name in timeline:
    d=next((t for t,_,_,_ in timeline if t>start),end)-start
    if i in [1,2,6,7,8,19,20,22,23,24,25,29,33,18]:
        for _ in range(2 if i in [6,7,24,25] else 1):bird(start+r(.5,d-1.8),r(-.86,.86))
    if i in [1,26,11,12,30,31,13,34,32,33]:
        for k in range(2):
            t=time(5.7)
            x=(t-2.85)*r(1,1.53)
            a=phase(r(67,100)*(1-.061*np.tanh(x)))
            p=np.tanh(x*.8)*(-1)**k
            add(start+r(.05,d-4),(.009*noise(t,100,850)+.007*noise(t,660,4100)+.014*np.sin(a)+.006*np.sin(a*2.02))*env(t,5.7,.7)/(1+x*x)**.62,p)
    if i in [6,25,9]:
        for k in range(d):
            t=time(1.6)
            add(start+k,(noise(t,190,1600)+.4*noise(t,1800,7000))*.004*np.sin(np.pi*t/1.6)**2,r(-.9,.9))
        for k in range(d*6):
            t=time(.073)
            a=phase(r(420,1720)*(1+3*t))
            add(start+r(0,d),np.sin(a)*env(t,.073,.003)*np.exp(-85*t)*r(.006,.027),r(-1,1))
# Overlap two independent wind fields and a broad distant city bed.
for j in range(0,end,6):
    t=time(12)
    gain=np.interp(j+t,[0,54,67,116,147,185,194,218,253,263,272,303,314],[.83,1,.8,.9,1.08,.8,1.25,1.15,1,.74,.45,.56,.91])
    for side in [-.73,.73]:
        pulse=1+.18*np.sin(t*1.7+r(0,6))+.07*np.sin(5*t)
        add(j,(noise(t,62,245)*.011+noise(t,210,1060)*.005+noise(t,1400,4500)*.0019)*pulse*gain*np.sin(np.pi*t/12),side)
# Pavement rain, irregular transients and distant thunder.
for j in range(186,255,4):
    t=time(8)
    for side in [-.89,.89]:
        bed=noise(t,380,4000)+.63*noise(t,3900,9500)
        add(j,bed*.0127*np.sin(np.pi*t/8)*env(j+t-186,71,3.5),side)
for k in range(3150):
    at=r(188,255)
    t=time(.06)
    add(at,r(.007,.057)*np.exp(-t*r(71,234))*np.sin(phase(r(780,4900)*(1+t*4)))*env(t,.06,.0015),r(-1,1))
for at in (191,217):
    t=time(9)
    add(at,noise(t,43,111)*.022*env(t,9,.64)*np.exp(-.36*t)*(1+.26*np.cos(4*t)),r(-.36,.36))
for at in (108.6,112,294,298.3):
    t=time(7)
    for freq,loud in [(245,.015),(493,.018),(589,.005),(734,.008),(1001,.003),(1377,.002)]:
        y=np.sin(t*freq*2*np.pi)*loud*np.exp(-t*(.63+freq/2900))*env(t,7,.022)
        add(at,y,.07)
        add(at+.19,.28*y,-.6)
audio[:sr*3]*=np.linspace(0,1,sr*3)[:,None]
audio[-sr*3:]*=np.linspace(1,0,sr*3)[:,None]
audio*=min(3.1,.795/np.max(abs(audio)))
print('peak',np.max(abs(audio)),'rms',np.mean(audio**2)**.5)
wavfile.write(base/'ambience.wav',sr,(audio*32767).astype('int16'))