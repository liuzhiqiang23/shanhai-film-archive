from director import *
for idx,(a,j,d) in enumerate(cuts):
    if j<10:continue
    secs=np.arange(a-d*.5,cuts[idx+1][0]+cuts[idx+1][2]/2,.03333)
    missing=0
    for t in secs:
        draw(t,idx,images[0])
        pix=np.frombuffer(pbuf.read(components=4,alignment=1),dtype=np.uint8).reshape(H,W,4)
        missing+=int((pix[:,:,3]<190).sum())
    print(j,'frames',len(secs),'unfilled',missing)
    assert not missing

