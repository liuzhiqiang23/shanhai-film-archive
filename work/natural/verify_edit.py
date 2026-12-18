import cv2, numpy as np, subprocess,sys
cv2.setNumThreads(2)
def cap(f):
    return cv2.VideoCapture(f+'.mp4',cv2.CAP_FFMPEG,[cv2.CAP_PROP_N_THREADS,3])
def timestamps(f,n):
    p=subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts','-of','csv=p=0',f+'.mp4'])
    a=np.sort(np.fromstring(p.decode(),sep=' '))
    print(f,len(a),a[0],a[-1],np.unique(np.diff(a)),flush=True)
    assert len(a)==n and np.max(abs(a-a[0]-np.arange(n)*512))==0
def read(c):
    ok,frame=c.read()
    assert ok
    return frame
def at(c,i):
    c.set(cv2.CAP_PROP_POS_FRAMES,i)
    return read(c)
if 'lite' in sys.argv:
    timestamps('lite',3600)
    sys.exit()
timestamps('revised',3600)
timestamps('moment',635)
v=cap('revised');old=cap('feature')
for i in (1680,2502,2588,3473):
    print(i,cv2.absdiff(at(v,i),at(old,i)).max())
a=cap('inspect')
v.set(cv2.CAP_PROP_POS_FRAMES,1804)
a.set(cv2.CAP_PROP_POS_FRAMES,150)
e=[]
for i in range(165):
    ref=read(a);f=read(v)
    e.append(cv2.PSNR(ref[:830],f[:830]))
print('tracking PSNR',np.round(np.percentile(e,[0,50,100]),3))
z=cap('moment')
frames=[]
for i in range(635):
    f=read(z)
    if i in (3,90,164,174,278,355,403,437,463,481,503,511,529,547,574,608):
        frames.append(cv2.resize(f,(446,251),interpolation=cv2.INTER_AREA))
assert not z.read()[0]
cv2.imwrite('strip.jpg',np.vstack([np.hstack(frames[j:j+4]) for j in range(0,16,4)]),[1,95])

