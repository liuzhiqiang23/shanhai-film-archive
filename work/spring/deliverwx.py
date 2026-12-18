import subprocess as sp,hashlib,numpy as np
from pathlib import Path
from shutil import copyfile
def mono(path):
    a=sp.check_output(['ffmpeg','-v','error','-i',path,'-vn','-ac','1','-ar','16000','-f','f32le','-'])
    return np.frombuffer(a,'f')
def digest(path):
    with open(path,'rb') as f:return hashlib.file_digest(f,'sha256').digest()
for name,old,out in [('wx720.mp4','small.mp4','微信分享版-720p'),('wx1080.mp4','revised.mp4','高清版-1080p')]:
    sound=mono(name)
    orig=mono(old)
    n=120*16000
    check=np.corrcoef(sound[:n],orig[:n])[0,1]
    print(name,'duration',len(sound)/16000,'correlation',check,'tail audio RMS',np.round(np.sqrt(np.mean(sound[n:n+33*16000].reshape(33,-1)**2,axis=1)),3))
    assert abs(len(sound)/16000-153)<.03 and check>.99
    dest=Path('../../outputs')/('溪山有路-含建模渲染花絮-'+out+'.mp4')
    copyfile(name,dest)
    assert digest(dest)==digest(name)
    print(dest,dest.stat().st_size)

