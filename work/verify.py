import numpy as np, cv2,sys
cap=cv2.VideoCapture(sys.argv[1],cv2.CAP_FFMPEG,[cv2.CAP_PROP_N_THREADS,3])
assert cap.isOpened()
prev=None
light=[]; darkness=[]; shifts=[]; i=0
while True:
    ok,fr=cap.read()
    if not ok:break
    if i==0: print('size',fr.shape,'fps',cap.get(cv2.CAP_PROP_FPS))
    tiny=cv2.resize(fr,(108,192),interpolation=cv2.INTER_AREA)
    b=cv2.cvtColor(tiny,cv2.COLOR_BGR2GRAY)
    light.append(np.mean(b))
    if i and i<1764:
        shifts.append(np.mean(cv2.absdiff(tiny,prev)))
        for k,side in enumerate([fr[1],fr[-2],fr[:,1],fr[:,-2]]):
            if side.mean()<6 or (side.max(axis=1)<7).mean()>.9:
                darkness.append([i,k,round(float(side.mean()),1)])
    prev=tiny
    i+=1
cap.release()
print('frames',i,'dark edges',len(darkness),darkness[:8],'brightness',round(min(light[:1764]),2),round(max(light),2))
print('max/mean/min frame difference',max(shifts),np.mean(shifts),min(shifts),'max pos',np.argmax(shifts))
print('duplicate frames',np.where(np.array(shifts)<.015)[0][:15])
print('shot light and frame difference as mean values')
for j in range(10):print(j,round(float(np.mean(light[j*180:(j+1)*180])),2),round(float(np.mean(shifts[j*180:(j+1)*180])),2))
