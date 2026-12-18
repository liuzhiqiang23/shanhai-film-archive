from movie import *
cv2.setNumThreads(2)
four=cv2.VideoWriter_fourcc(*'mp4v')
preview=cv2.VideoWriter('actiontest.mp4',four,30,(W,H))
assert preview.isOpened()
idx=0
for start,end in [(7.24,9.76),(60.14,62.9),(72.67,81.31)]:
    for i in range(round(30*start),round(30*end)):
        frame(i/30)
        view=np.frombuffer(out.read(components=3),np.uint8).reshape(H,W,3)[::-1,:,::-1]
        preview.write(view)
        if i>=2200 and i%4==0:
            x,y=((350,186) if i<2257 else (480,205) if i<2342 else (440,202))
            cv2.imwrite('act%d.jpg'%i,view[y-106:y+110,x-163:x+165])
        idx+=1
preview.release()
print(idx)
