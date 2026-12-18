from film import *
from cut import diss,easy
from lines import lines
grade=prog('fs','final')
gquad=quad(grade)
uni(grade,detail=13,pic1=9,pic2=10,letters=11,noiseTex=0,title=12)
cards={i:tex(np.array(Image.open('cap%s.png'%i))) for i in [None]+[v[2] for v in lines]}
paint=ctx.texture((1920,1080),4)
paint.filter=gl.LINEAR,gl.LINEAR
def frame(t,poster=False):
    idx=bisect_right(times,t)-1
    if idx>0 and t-times[idx]<diss[idx]*.5:idx-=1
    m=0
    i=round(t*30)
    extra=0
    if 294<=i<378 and not poster:
        extra=1
        im=cv2.imread('../cinema/broll/%04d.png'%(i-293))
        paint.write(cv2.cvtColor(im,cv2.COLOR_BGR2RGBA).tobytes())
    else:
        render(t,idx,images[0])
    if 525<=i<750 and not poster:
        extra=2
        im=cv2.imread('../cinema/calligraphy/frame_%06d.png'%(i-524),-1)
        paint.write(cv2.cvtColor(im,cv2.COLOR_BGRA2RGBA).tobytes())
    paint.use(13)
    if idx+1<len(diss):
        m=(t-times[idx+1])/diss[idx+1]+.5
        if m>0:render(t,idx+1,images[1])
    out.use();ctx.enable_only(0)
    images[0].color_attachments[0].use(9);images[1].color_attachments[0].use(10)
    a=0.
    cards[None].use(12)
    for l,r,j,s in lines:
        if l<=t<=r:
            a=easy(0,.219,t-l)*easy(0,.234,r-t)
            cards[j].use(11);break
    if extra==2:a=0.
    uni(grade,insert=extra,scene=idx+1,mixT=m,caption=0. if poster else a,opening=1. if poster else easy(.15,1.01,t)*easy(5.73,6.76,6.76-t+5.73),t=t)
    gquad.render(vertices=3)
def encode():
    t0=time.monotonic()
    opts=['ffmpeg','-hide_banner','-loglevel','error','-nostats','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r','30','-i','pipe:0','-i','dialog.wav','-map','0:v','-map','1:a','-vf','vflip,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:v','libx264','-crf','15.5','-preset','medium','-threads','7','-profile:v','high','-level','4.2','-g','60','-maxrate','24M','-bufsize','42M','-x264-params','aq-mode=3:deblock=-1,-1','-c:a','aac','-b:a','256k','-ar','48000','-ac','2','-metadata','title=溪山有路 · 富春桃源','-metadata:s:a:0','language=zho','-movflags','+faststart','feature.mp4']
    updating='update' in sys.argv
    if updating:
        opts=opts[:opts.index('dialog.wav')-1]+opts[opts.index('-vf'):opts.index('-c:a')]+['-an','patch.mp4']
    if 'seam' in sys.argv:opts[-1]='seam.mp4'
    proc=subprocess.Popen(opts,stdin=subprocess.PIPE,bufsize=0)
    with open('patch.log' if updating else 'status.log','w') as log:
        for i in (range(1681,1721 if "seam" in sys.argv else 2502) if updating else range(3600)):
            frame(i/30)
            proc.stdin.write(out.read(components=4,alignment=1))
            if i%150==0:
                print(i,round(time.monotonic()-t0,2),file=log,flush=True)
    proc.stdin.close()
    if proc.wait():raise RuntimeError('failed encoding')
    print('final',time.monotonic()-t0,flush=True)
if __name__=='__main__':
    if sys.argv[1]=='encode':encode()
    else:
        for s in sys.argv[2:]:
            if s=='fast':continue
            frame(float(s),sys.argv[1]=='cover')
            save(out,('p' if sys.argv[1]=='cover' else 's')+s+'.jpg')
