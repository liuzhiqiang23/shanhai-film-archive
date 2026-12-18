from scipy.io import wavfile
import numpy as np,cv2
from lines import starts
graphs=[]
for i in (14,21,22):
    r,x=wavfile.read('vo%d.wav'%i)
    nz=np.flatnonzero(abs(x)>250)
    x=x[nz[0]-4800:nz[-1]+4800].astype('f')
    print(r,starts[i],(len(x)-9600)/r)
    x=np.pad(x,(960,960))
    amp=abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(x,1920)[::120]*np.hanning(1920),axis=1))
    pic=np.clip((np.log10(amp[:,:200]+1.)-3)*66.,0,255).astype('uint8')
    panel=np.zeros((250,1300,3),np.uint8)
    panel[:200,:len(pic)]=cv2.applyColorMap(pic.T[::-1].copy(),cv2.COLORMAP_INFERNO)
    for t in np.arange(0,len(pic),40):
        panel[:200,t,1]=135
        cv2.putText(panel,str(round(t/400-.1,1)),(t,221),0,.45,(240,250,250),1,cv2.LINE_AA)
    graphs.append(panel)
cv2.imwrite('wave.png',np.vstack(graphs))
