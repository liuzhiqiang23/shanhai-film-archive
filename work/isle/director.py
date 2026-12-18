from film import *
from model import grid_ix
maincut='pure' not in sys.argv
grade=prog('fs','grade')
gquad=quad(grade)
uni(grade,pic1=9,pic2=10,letters=11,noiseTex=0)
script=[tex(np.array(Image.open('verse%d.png'%i))) for i in range(10)]
pic=prog('portrait','close');motes=prog('sparks','sparkfrag')
sparks=quad(motes)
me=np.stack(np.meshgrid(np.linspace(0.,1.,449),np.linspace(0.,1.,253)),axis=-1)
portrait=ctx.vertex_array(pic,[(ctx.buffer(A(me).tobytes()),'2f','coord')],ctx.buffer(grid_ix(253,449).tobytes()))
uni(pic,relief=6,colorMap=7,noiseTex=0)
pbuf=fbo(W,H,False,True)
voices={1:'king',3:'horse',7:'grain'}
closeups={}
for j,i in voices.items():
    plate=tex(np.array(Image.open(i+'.png').convert('RGB')))
    plate.build_mipmaps()
    dep=cv2.imread(i+'d.png',cv2.IMREAD_UNCHANGED).astype('f')/65535.
    dep=cv2.GaussianBlur(dep,(0,0),3.7 if j!=3 else 5.)
    h,w=dep.shape
    z=ctx.texture((w,h),1,dep.tobytes(),dtype='f4')
    z.filter=gl.LINEAR,gl.LINEAR
    z.repeat_x=z.repeat_y=False
    closeups[j]=plate,z,(plate.height/plate.width)*16./9.
cuts=[(0.,0,0.),(6.,1,.99),(8.04,11,.61),(11.25,2,.74),(16.50,3,.47),(18.78,13,.295),(21.38,3,.27),(22.5,4,.92),(28.50,5,1.28),(34.5,6,1.39),(40.50,7,1.131),(43.11,17,.66),(47.25,8,1.42),(54.,9,1.62)]
if not maincut:cuts=[i for i in cuts if i[1]<10 and i[0]!=21.38]
def draw(t,inx,fb):
    a,j,d=cuts[inx]
    if j<10:
        render(t,j,fb)
    else:
        j-=10
        u=(t-a+.5*d)/(cuts[inx+1][0]-a+.5*d+.5*cuts[inx+1][2])
        u=.55*u+.45*u*u*(3.-2.*u)
        plate,z,ratio=closeups[j]
        plate.use(7);z.use(6)
        ctx.enable_only(gl.DEPTH_TEST)
        pbuf.use();pbuf.clear(depth=1.)
        uni(pic,ratio=ratio,t=t-a,u=u,scene=j)
        portrait.render()
        ctx.enable_only(gl.BLEND)
        ctx.blend_func=gl.SRC_ALPHA,gl.ONE
        uni(motes,time=t-a,scene=j)
        sparks.render(vertices=6,instances=66 if j==1 else (217 if j==3 else 86))
        ctx.enable_only(0)
        ctx.copy_framebuffer(fb,pbuf)
def frame(t):
    j=bisect_right(times,t)-1
    idx=bisect_right([s[0] for s in cuts],t)-1
    if idx>0 and (t-cuts[idx][0])<cuts[idx][2]*.5:idx-=1
    m=0
    dest=-1
    draw(t,idx,images[0])
    if idx+1<len(cuts):
        a,b,d=cuts[idx+1]
        m=(t-a)/d+.5
        if m>0.:
            draw(t,idx+1,images[1]);dest=b
    out.use()
    ctx.enable_only(0)
    images[0].color_attachments[0].use(9)
    images[1].color_attachments[0].use(10)
    script[j].use(11)
    uni(grade,shot=j,scene=dest,mixT=m,et=t-times[j],leftT=times[j+1]-t,t=t)
    gquad.render(vertices=3)
def encode():
    fps=30
    hd='wide.mp4' if maincut else 'pure.mp4'
    t0=time.monotonic()
    opts=['ffmpeg','-hide_banner','-loglevel','error','-nostats','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r',str(fps),'-i','pipe:0','-i','../master.wav','-map','0:v:0','-map','1:a:0','-vf','vflip,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:v','libx264','-crf','15.5','-preset','medium','-threads','7','-profile:v','high','-level','4.2','-g','60','-maxrate','24M','-bufsize','42M','-x264-params','aq-mode=3:deblock=-1,-1','-c:a','aac','-b:a','256k','-ar','48000','-ac','2','-metadata','title=西江月·道德三皇五帝','-metadata','artist=明 · 杨慎','-metadata:s:a:0','language=zho','-movflags','+faststart',hd]
    proc=subprocess.Popen(opts,stdin=subprocess.PIPE,bufsize=0)
    for i in range(60*fps):
        frame(i/fps)
        proc.stdin.write(out.read(components=4,alignment=1))
        if i%90==0:print(i,'elapsed',round(time.monotonic()-t0,2),flush=True)
    proc.stdin.close()
    if proc.wait():raise RuntimeError('failed encoding')
    print('final',hd,time.monotonic()-t0,flush=True)
if __name__=='__main__':
    if sys.argv[1]=='encode':encode()
    else:
        for i in sys.argv[2:]:
            if i in ['fast','pure']:continue
            frame(float(i))
            save(out,'s'+i+'.jpg')
