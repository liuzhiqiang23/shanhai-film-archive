import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io.wavfile import write
fs=48000
t=np.arange(12*fs)/fs
rng=np.random.default_rng(724)
def env(a,w):return np.exp(-((t-a)/w)**2)
def wind(lo,hi):
 a=sosfilt(butter(3,[lo,hi],fs=fs,btype='bandpass',output='sos'),rng.standard_normal(len(t)))
 return a/(a.std()+1e-8)
swell=env(3.68,.52)+env(8.87,.46)+.54*env(.33,.69)
low=wind(28,91)*(.16+.23*swell+.25*env(6.26,.9))
f=50+6*np.sin(t*3.7)+13*env(5.9,.4)-9*env(6.85,.35)+wind(1,17)*1.1
phase=np.cumsum(f)*2*np.pi/fs
breath=sum(np.sin(phase*i+.38*np.sin(3*t+i))/i**.8 for i in range(1,16))
breath=np.tanh(breath*(1+.16*wind(20,65)))*(.54*env(6.28,.52)+.26*env(6.95,.65))
stereo=[]
for side in (-1,1):
 air=wind(137,560)*(.054+.09*swell+.14*env(6.4,.95))+wind(800,4320)*(.014+.038*swell+.011*np.sin(t*2+side))
 gust=sum((wind(88,400)*.16+wind(500,1450)*.044)*env(x+side*.15,w) for x,w in [(1.48,.36),(4.53,.45),(7.56,.35),(10.44,.6)])
 roar=breath*(1+.19*side*np.sin(3*t))
 for z in [.096,.18,.31,.56,.87]:roar=roar+np.roll(breath,int(fs*(z+.009*side)))*.21*np.exp(-z*1.55)
 stereo.append((air+gust+low+roar)*np.minimum(1,t*3)*np.minimum(1,(12-t)*1.4))
a=np.column_stack(stereo)
a=np.tanh(a*.74)
write('Wind.wav',fs,(a*28700).astype('int16'))
