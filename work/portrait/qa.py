import sys,cv2,numpy as np,subprocess,json
from lines import lines
from cut import times
cv2.setNumThreads(2)
assert all(0<=a<b<=120 and b<=(lines[k+1][0] if k+1<len(lines) else 120) for k,(a,b,_,_) in enumerate(lines))
for f in sys.argv[1:]:
    info=json.loads(subprocess.check_output(['ffprobe','-v','error','-print_format','json','-show_streams',f]))
    for s in info['streams']:print(s['codec_name'],s.get('width'),s.get('height'),s.get('channels'),s['duration'],s['nb_frames'],flush=True)
    cap=cv2.VideoCapture(f,cv2.CAP_FFMPEG,[cv2.CAP_PROP_N_THREADS,4])
    assert cap.isOpened()
    short=f=='inspect.mp4'
    length=570 if short else 3600
    assert cap.get(cv2.CAP_PROP_FPS)==30 and abs(float(info['streams'][1]['duration'])-length/30)<.05
    prev=None;diff=[];brightness=[];motion=[];i=0
    capture=[1.4,3.5,5.3,6.2,7.3,8.1,9.4,10.2,11,13,16.7,18] if short else [3.8,9,13.2,15,20,26.9,32,37.6,42,46.1,50,56.5,61.8,68.9,74.3,77,79.7,83,89.5,94,98,102.5,109.1,115.7]
    capture=[round(q*30) for q in capture]
    while True:
        ok,fr=cap.read()
        if not ok:break
        if i in capture and f!='share.mp4':
            cv2.imwrite(('i' if short else 'm')+str(capture.index(i))+'.jpg',cv2.resize(fr,(800,450),interpolation=cv2.INTER_AREA))
        tiny=cv2.cvtColor(cv2.resize(fr,(320,180),interpolation=cv2.INTER_LINEAR),cv2.COLOR_BGR2GRAY)
        brightness.append(tiny.mean())
        if i>0:
            diff.append(cv2.absdiff(tiny,prev).mean())
            if i%5==1:
                pts=cv2.goodFeaturesToTrack(prev[:146],130,.015,5)
                if pts is not None:
                    q,ok,err=cv2.calcOpticalFlowPyrLK(prev,tiny,pts,None,winSize=(17,17),maxLevel=2)
                    dist=np.linalg.norm(q-pts,axis=2)[(ok==1)&(err<18)]
                    if len(dist):motion.append((i,np.median(dist),np.percentile(dist,90)))
        prev=tiny;i+=1
    cap.release()
    print(f,i,'min brightness exc fades',round(min(brightness[12:-59]),2),'repeats',sum(np.array(diff[10:-59])<.012),'highest frame changes',np.argsort(diff)[-6:]+1,'motion in pixels/frame',np.round(np.percentile(np.array(motion)[:,1:],(10,50,90),axis=0),3),flush=True)
    assert i==length
    assert min(brightness[12:-59])>9
    if not short:
        print('shot p90 motion median',np.round([np.median([d for t,_,d in motion if t/30>a+.27 and t/30<b-.27]) for a,b in zip(times,times[1:])],3))
