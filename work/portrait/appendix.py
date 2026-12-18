import subprocess as sp, json,cv2,numpy as np,hashlib
from pathlib import Path
cv2.setNumThreads(3)
def packets(f,k):
    lines=sp.check_output(['ffprobe','-v','error','-select_streams',k,'-show_packets','-show_entries','packet=pts,data_hash','-show_data_hash','sha256','-of','csv=p=0',f]).decode()
    return [s for s in lines.splitlines() if 'SHA256:' in s]
def make(first,tail,bit,dest):
    Path('attach.txt').write_text(f"file '{first}'\nduration 120.000000\nfile '{tail}'\n")
    sp.run(['ffmpeg','-v','error','-y','-f','concat','-auto_convert','0','-itsoffset','-0.021333','-safe','0','-i','attach.txt','-i','dialog.wav','-i','end.wav','-filter_complex','[1:a][2:a]concat=n=2:v=0:a=1[m]','-map','0:v','-map','[m]','-c:v','copy','-c:a','aac','-b:a',bit,'-ar','48000','-ac','2','-metadata','title=溪山有路 · 富春桃源｜片尾附造境花絮','-metadata:s:a:0','language=zho','-movflags','+faststart',dest],check=True)
def check(first,dest):
    data=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',dest]))['streams']
    print(dest,Path(dest).stat().st_size,[(s['codec_name'],s['duration'],s.get('width'),s.get('height'),s['nb_frames']) for s in data],flush=True)
    assert all(abs(float(s['duration'])-153)<.015 for s in data)
    p=packets(dest,'v')
    assert np.array_equal(np.sort([int(s.split(',')[0]) for s in p]),np.arange(4590)*512)
    for k in ('v','a'):
        a=packets(first,k);b=p if k=='v' else packets(dest,k)
        diff=[i for i,x in enumerate(a) if x!=b[i]]
        print(k,'changed packets',len(diff),'of',len(a),diff[:6],flush=True)
    cv=cv2.VideoCapture(dest,cv2.CAP_FFMPEG,[cv2.CAP_PROP_N_THREADS,4])
    n=0;art=[];motion=[];prev=None
    while True:
        ok,frame=cv.read()
        if not ok:break
        if n>=3590:
            small=cv2.resize(frame,(312,176))
            if prev is not None and n>3604:motion.append(cv2.absdiff(small,prev).mean())
            prev=small
            if n-3600 in [24,55,89,122,157,218,283,342,385,434,467,492,543,581,607,679,763,841,916,952]:
                art.append(cv2.resize(frame,(392,221),interpolation=cv2.INTER_AREA))
        n+=1
    print(n,'minimum interframe motion',min(motion),flush=True)
    assert n==4590
    cv2.imwrite(dest+'.jpg',np.vstack([np.hstack(art[i:i+4]) for i in range(0,len(art),4)]),[1,96])
for first,tail,bit,dest in [('small.mp4','tail720.mp4','160k','wx720.mp4'),('revised.mp4','tail.mp4','256k','wx1080.mp4')]:
    make(first,tail,bit,dest)
    check(first,dest)

