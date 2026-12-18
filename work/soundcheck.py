import numpy as np, pathlib,warnings
from scipy.io import wavfile
warnings.filterwarnings('ignore')
for fn in sorted(pathlib.Path('wav').glob('*.wav'))+sorted(pathlib.Path('.').glob('Yunjian?.wav')):
    sr,x=wavfile.read(fn)
    x=x.astype(np.float32)
    if x.ndim>1: x=x.mean(1)
    x/=np.max(np.abs(x))
    i=np.where(abs(x)>.055)[0]
    n=len(x)//(sr//50)
    parts=np.where(np.max(abs(x[:n*(sr//50)].reshape(n,-1)),1)>.04)[0]
    gaps=[(round((parts[k]+1)/50,2),round(parts[k+1]/50,2)) for k in np.where(np.diff(parts)>8)[0]] if 'Yunjian' in fn.name else []
    v=x[:sr*3]
    sp=abs(np.fft.rfft(v*np.hanning(len(v)),sr*4))
    pk=np.argmax(sp[100:])+100
    print(fn.stem,round(len(x)/sr,1),round(i[0]/sr,3),round(i[-1]/sr,2),pk/4,'midi',round(69+12*np.log2(pk/1760),2),gaps)
