import os,sys,math,time,subprocess,struct
from pathlib import Path
import cv2, numpy as np
from PIL import Image
import moderngl as gl
from typefilm import times,dur
from bisect import bisect_right
preview='check' in sys.argv
test='proof' in sys.argv
W,H=(540,960) if test else (1080,1920)
FPS=15 if test else 30
ctx=gl.create_context(standalone=True,require=330)
print(ctx.info['GL_RENDERER'],W,H,flush=True)
def pg(name):
    return ctx.program(vertex_shader=Path(name+'.vert').read_text(),fragment_shader=Path(name+'.frag').read_text())
world,lights,bird,compositor=[pg(i) for i in ['stage','drift','wing','mix']]
def grid():
    sw,sh=190,337
    s=np.linspace(0,1,sw,dtype='f')
    a=np.linspace(0,1,sh,dtype='f')
    vs=np.stack(np.meshgrid(s,a),axis=2)
    face=np.array([0,sw,1,1,sw,sw+1],np.uint32)
    bi=np.arange(sw*sh,dtype=np.uint32).reshape(sh,sw)[:-1,:-1].reshape(-1,1)
    ids=(bi+face).flatten()
    return ctx.vertex_array(world,[(ctx.buffer(vs.tobytes()),'2f','a')],ctx.buffer(ids.tobytes()))
mesh=grid()
motes=ctx.vertex_array(lights,[])
post=ctx.vertex_array(compositor,[])
def wings():
    vs=[]
    for sign in (-1,1):
        profile=[(.0,-.14,.124,.02),(.17,-.185,.143,-.025),(.47,-.18,.17,-.037),(.68,-.148,.176,-.012),(.85,-.054,.163,.008),(1.08,.24,.24,.031)]
        for j in range(1,len(profile)):
            x,p,q,z=profile[j-1]
            xx,r,s,zz=profile[j]
            a,b=(sign*x,p,z),(sign*x,q,z)
            c,d=(sign*xx,r,zz),(sign*xx,s,zz)
            vs.extend((a,b,c,b,d,c))
    vs.extend([(-.105,.108,.03),(0,-.43,.023),(.11,.108,.03),(-.155,.479,.01),(0,.042,.02),(.155,.479,.01)])
    return ctx.vertex_array(bird,[(ctx.buffer(np.array(vs,'f').tobytes()),'3f','wing')])
birds=wings()
def texture(im,dep=False):
    h,w=im.shape[:2]
    tex=ctx.texture((w,h),1 if dep else im.shape[2],im.tobytes(),alignment=1,dtype='f4' if dep else 'f1')
    tex.repeat_x=tex.repeat_y=False
    tex.filter=gl.LINEAR,gl.LINEAR
    return tex
# Precomputed correlated 3D noise slices for light, fog, and the ink transitions
rng=np.random.default_rng(932)
raw=rng.normal(.49,.26,(62,62,3)).astype(np.float32)
px=cv2.resize(np.tile(raw,(3,3,1)),(1536,1536),interpolation=cv2.INTER_CUBIC)
cloud=texture(np.clip(px[512:1024,512:1024]*255,0,255).astype(np.uint8))
cloud.repeat_x=cloud.repeat_y=True
cloud.use(2)
del raw,px
def load_plate(i):
    k=0 if i==9 else i
    img=np.array(Image.open('shot%d.png'%k).convert('RGB'))
    ratio=img.shape[0]/img.shape[1]*W/H
    dep=cv2.imread('depth%d.png'%k,cv2.IMREAD_UNCHANGED).astype('f')/65535
    dep=cv2.GaussianBlur(dep,(0,0),3.1)
    tx=texture(img)
    tx.build_mipmaps()
    tx.filter=gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR
    glyph=texture(np.array(Image.open('type%d.png'%i).convert('RGBA')))
    return tx,texture(dep,True),glyph,ratio
def framebuf(depth=True):
    col=ctx.texture((W,H),4)
    col.filter=gl.LINEAR,gl.LINEAR
    return ctx.framebuffer([col],ctx.depth_renderbuffer((W,H)) if depth else None)
fb1,fb2,full=framebuf(),framebuf(),framebuf(False)
def uniform(shader,**kw):
    for n,v in kw.items():
        if n in shader:shader[n].value=v
uniform(world,plate=0,relief=1,cloud=2,scroll=6)
inkmap=texture(np.array(Image.open('scroll.png').convert('RGBA')))
inkmap.use(6)
uniform(compositor,prev=3,nxt=4,writing=5,cloud=2)
# Separate paths for dolly distance, lateral movement, and field of view.
camera=[
(1.045,1.175, .011,.018,-.016,-.002, .38,-.19,.78),
(1.195,1.062,-.069,.016, .002,-.015,-.83,-.22,-1.03),
(1.165,1.099, .053,-.023,-.025,.020, .96,-.33,-.56),
(1.07,1.288, .008,-.009,-.017,.018,-.74, .33,1.31),
(1.29,1.073,-.042,.012,.001,.004, .63,.21,-.97),
(1.101,1.232, .023,.037,-.056,.091,-.97,.09,.27),
(1.17,1.086,-.047,.016, .022,-.012,1.15,-.19,-.36),
(1.21,1.062, .041,-.037,.005,.011,-.94,.22,-.98),
(1.082,1.313, .014,-.010,-.023,.080, .21,-.44,1.46),
(1.199,1.038, -.033,-.019,.002,-.002,-.26, .09,-.72)]
cache={}
def ensure(num):
    if num not in cache:cache[num]=load_plate(num)
def scene_render(frame,i,t):
    tex,rel,_,ratio=cache[i]
    frame.use()
    frame.clear(.01,.009,.01,1.,depth=1.)
    ctx.enable_only(gl.DEPTH_TEST)
    tex.use(0);rel.use(1);cloud.use(2);inkmap.use(6)
    d=times[i+1]-times[i]
    b=t-times[i]+dur[i]/2
    u=min(1.,max(0.,b/(d+(dur[i]+dur[i+1])/2)))
    u=u*.59+.41*u*u*(3-2*u)
    zoom1,zoom2,x1,y1,x2,y2,mx,my,delta=camera[i]
    lift=.0075*max(0.,1.-t/2.6)**2 if i==0 else 0.
    lens=(zoom1*(1-u)+zoom2*u,x1*(1-u)+x2*u,y1*(1-u)+y2*u-lift,delta)
    uniform(world,scene=i,t=t,u=u,lens=lens,motion=(mx,my),ratio=ratio)
    mesh.render(gl.TRIANGLES)
    ctx.enable_only(gl.BLEND)
    ctx.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
    if i in [1,6,9]:
        if i==6:
            forms=[(-.20,.318,24),(-.25,.296,17),(-.36,.339,23),(-.41,.316,20),(-.52,.350,15),(-.62,.338,19),(-.71,.322,20)]
        elif i==1:
            forms=[(-.093,.27,11),(-.155,.249,10),(-.214,.262,10)]
        else:
            forms=[(.095,.372,13),(.039,.354,9),(-.019,.369,12),(-.112,.382,9)]
        for j,form in enumerate(forms):
            uniform(bird,scene=i,t=b,seed=float(j),form=form)
            birds.render(gl.TRIANGLES)
    ctx.blend_func=gl.SRC_ALPHA,gl.ONE
    uniform(lights,scene=i,t=t,u=u)
    motes.render(gl.TRIANGLES,vertices=6,instances=[44,141,159,246,325,79,65,125,222,38][i])
    ctx.disable(gl.BLEND)
def render(t):
    i=min(bisect_right(times,t)-1,9)
    idx=i
    r=0
    if i>0 and t-times[i]<dur[i]/2: i-=1
    if i<9 and times[i+1]-t<dur[i+1]/2:
        r=(t-times[i+1])/dur[i+1]+.5
    need=[i]+([i+1] if r>0 else [])
    for k in list(cache):
        if k not in need:
            for tex in cache.pop(k)[:3]:tex.release()
    for k in need:ensure(k)
    scene_render(fb1,i,t)
    if r>0:scene_render(fb2,i+1,t)
    full.use()
    ctx.enable_only(0)
    fb1.color_attachments[0].use(3)
    fb2.color_attachments[0].use(4)
    cache[idx][2].use(5)
    cloud.use(2)
    uniform(compositor,blend=r,t=t,scene=i+1,idx=idx,t0=times[idx],t1=times[idx+1])
    post.render(gl.TRIANGLES,vertices=3)
def still(t,name):
    render(t)
    raw=full.read(components=3,alignment=1)
    Image.frombytes('RGB',(W,H),raw).save(name,quality=98,subsampling=0)
if preview:
    for j,t in enumerate([3.8,8.8,14.3,19.65,25.7,31.8,37.7,44.75,51.1,57.7]):
        still(t,'screen%d.jpg'%j)
    for j,t in enumerate([.66,1.55,6.,11.26,16.45,22.5,28.5,34.5,40.5,47.25,54.,55.67]):
        still(t,'change%02d.jpg'%j)
    sys.exit()
start=time.perf_counter()
path='proof.mp4' if test else 'picture.mp4'
opening='opening' in sys.argv
if opening:path='intro_hd.mp4'
codec=['-c:v','libx264','-crf','17','-preset','veryfast','-threads','5'] if test else ['-c:v','libx264','-crf','15','-preset','medium','-threads','8','-profile:v','high','-level','4.2','-g','60','-maxrate','23M','-bufsize','44M','-x264-params','aq-mode=3:deblock=-1,-1']
cmd=['ffmpeg','-hide_banner','-nostats','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r',str(FPS),'-i','pipe:0','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709']+codec+[path]
enc=subprocess.Popen(cmd,stdin=subprocess.PIPE,bufsize=0)
for frame in range((4 if opening else 60)*FPS):
    render(frame/FPS)
    data=full.read(alignment=1,components=4)
    enc.stdin.write(data)
    if frame%(FPS*3)==0:
        print('frame',frame,'of',FPS*60,'elapsed',round(time.perf_counter()-start,2),flush=True)
enc.stdin.close()
if enc.wait():raise RuntimeError('encoding failed')
print('encoded',path,'in',time.perf_counter()-start,flush=True)
