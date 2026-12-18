from pathlib import Path
import time,sys,cv2,os,subprocess,math
import numpy as np
from PIL import Image
import moderngl as gl
from model import A,U,norm
from math import sin,cos,pi
from cut import times
from bisect import bisect_right
fast='fast' in sys.argv
W,H=(960,540) if fast else (1920,1080)
SW,SH=(1280,720) if fast else (2560,1440)
ctx=gl.create_context(standalone=True,require=330)
print(ctx.info['GL_RENDERER'],flush=True)
def file(k):return Path(k+'.glsl').read_text()
def prog(v,f,common=False):
    return ctx.program(vertex_shader='#version 330\n'+file(v),fragment_shader='#version 330\n'+(file('common')+'\n' if common else '')+file(f))
world=prog('vertex','material',True);sky=prog('fs','sky',True)
lens=prog('fs','lens');shadow=prog('vertex','depth')
def uni(g,**kw):
    for k,v in kw.items():
        if k not in g:continue
        if isinstance(v,np.ndarray):
            if v.ndim==2:g[k].write(A(v.T).tobytes())
            else:g[k].value=tuple(v.tolist())
        else:g[k].value=v
def quad(g):
    return ctx.vertex_array(g,[])
skyvao=quad(sky);lensvao=quad(lens)
for g in (world,sky):uni(g,noiseTex=0,shadowTex=1,reflected=2,scroll=4)
cubeData=cv2.imread('cube.png',-1)[::-1,:,::-1].astype('f')/65535
colorCube=ctx.texture3d((64,64,64),3,cubeData.astype('f2').tobytes(),dtype='f2')
colorCube.filter=gl.LINEAR,gl.LINEAR
uni(lens,sceneTex=3,res=(SW,SH),lut=7)
def tex(im):
    t=ctx.texture((im.shape[1],im.shape[0]),im.shape[2],im.tobytes(),alignment=1)
    t.filter=gl.LINEAR,gl.LINEAR
    return t
def field():
    rng=np.random.default_rng(712)
    out=np.empty((512,512,3),'u1')
    for k,j in enumerate((49,512,37)):
        if j==512:out[:,:,k]=rng.integers(0,256,(j,j),dtype='u1');continue
        x=rng.uniform(.035,.965,(j,j)).astype('f')
        c=cv2.resize(np.tile(x,(3,3)),(1536,1536),interpolation=cv2.INTER_CUBIC)
        out[:,:,k]=np.clip(c[512:1024,512:1024]*255,0,255)
    return out
noise=tex(field());noise.use(0)
def bitmap(name):
    t=tex(np.array(Image.open(name+'.png').convert('RGB')))
    t.build_mipmaps();t.repeat_x=False;t.repeat_y=False
    return t
panos=[bitmap(key) for key in ('dawn','grove','vale','village','snow','night')]
face=bitmap('face');people=bitmap('people')
face.use(5);people.use(6)
uni(world,faceTex=5,peopleTex=6)
uni(sky,rangeTex=8)
def fbo(w,h,half=False,dep=False):
    t=ctx.texture((w,h),4,dtype='f2' if half else 'f1');t.repeat_x=t.repeat_y=False
    t.filter=gl.LINEAR,gl.LINEAR
    return ctx.framebuffer([t],ctx.depth_renderbuffer((w,h)) if dep else None)
surface=fbo(SW,SH,True,True)
detailbuf=fbo(3840,2160,True,True) if not fast else surface
mirror=fbo(SW//2,SH//2,True,True)
images=[fbo(W,H),fbo(W,H)]
out=fbo(W,H)
ss=1536 if fast else 3072
zbuf=ctx.depth_texture((ss,ss));zbuf.compare_func='<=';zbuf.repeat_x=zbuf.repeat_y=False
shade=ctx.framebuffer(depth_attachment=zbuf)
def look(cam,aim):
    f=norm(A(aim)-A(cam));r=norm(np.cross(f,U));a=np.cross(r,f)
    m=np.eye(4,dtype='f')
    m[:3,:3]=A([r,a,-f]);m[:3,3]=-m[:3,:3]@cam
    return m,f,r,a
def perspective(cam,aim,F):
    m,f,r,a=look(cam,aim)
    k=math.tan(math.radians(F*.5));ratio=16/9
    z=.127;end=210.
    pr=A([[1/(k*ratio),0,0,0],[0,1/k,0,0],[0,0,-(end+z)/(end-z),-2*z*end/(end-z)],[0,0,-1,0]])
    return pr@m,f,r*k*ratio,a*k
def sunmat(sun,pos,r):
    m,_,_,_=look(A(pos)+sun*79,A(pos))
    return np.diag(A([1/r,1/r,-1/82,1]))@m
from cut import setup
cache={}
motions={}
from acting import performance
from portraitmesh import Face
from look import gaze_at
faces={}
def load(tag,anim):
    if tag in cache:return cache[tag]
    if anim==0 and len([i for i in cache if i.startswith('mesh')])>=2:
        k=next(i for i in cache if i.startswith('mesh'))
        for ob in cache.pop(k):ob.release()
    data=np.load(tag.removeprefix('talk_')+'.npz')
    if anim==2:
        rig=Face(tag.removeprefix('talk_'),data['v'],data['i'])
        faces[tag]=rig
        v=ctx.buffer(rig.buffer.tobytes(),dynamic=True);i=ctx.buffer(rig.i.tobytes())
    else:
        v=ctx.buffer(data['v'].tobytes());i=ctx.buffer(data['i'].tobytes())
    data.close()
    if anim==2:
        va=ctx.vertex_array(world,[(v,'3f 3f 3f 4f 3f','p','normal','base','a','skin')],i)
        dep=ctx.vertex_array(shadow,[(v,'3f 24x 4f 3f','p','a','skin')],i)
    else:
        va=ctx.vertex_array(world,[(v,'3f 3f 3f 4f','p','normal','base','a')],i)
        dep=ctx.vertex_array(shadow,[(v,'3f 24x 4f','p','a')],i)
    cache[tag]=va,dep,v,i
    return cache[tag]
def render(t,j,fb):
    tag,cam,aim,fov,F,ap,sz,center,kw,cast,pan=setup(t,j)
    panos[pan].use(8);face.use(5);people.use(6);noise.use(0)
    draws=[]
    kw['blade']=(-300.,0.,0.)
    for key,root,act,offset in cast:
        if key.startswith('mesh') and not os.path.isfile(key+'.npz'):continue
        anim=0 if key.startswith('mesh') else (2 if act else 1)
        skin=None
        if act:
            if act not in motions:motions[act]=np.load(act+'.npy')
            frame=min(239.999,max(0.,offset)*30)
            lo=int(frame)
            bones=motions[act][lo]+(motions[act][lo+1]-motions[act][lo])*(frame-lo)
            if act in ('row','gaze'):
                p=root@bones[15]@A([0.,-2.51,.0,1.])
                top=root@bones[15]@A([0.,0.,0.,1.])
                entry=top+(p-top)*min(1.,top[1]/max(.01,top[1]-p[1]))
                kw['blade']=A([entry[0],p[1],entry[2]])
            skin=bones.transpose(0,2,1).copy().tobytes()
        blink=max(math.exp(-((offset-a)/.064)**2) for a in (.86,3.61,5.79,7.18))
        expr=(0.,0.,0.,0.);phones=(0.,0.,0.,0.);role=0
        free=int(key=='hero' and act in ('walk','rest'))
        if key=='hero' and act in ('gaze','rest','walk','row'):
            role=2
            t0=offset
            def pulse(a,b):return math.exp(-((t0-a)/b)**2)
            blink=max(pulse(a,.063 if t0<a else .096) for a in ((1.33,4.71,7.17) if act=='gaze' else (1.74,4.41,7.12)))
            if act=='gaze':
                expr=(.41*math.tanh((t0-1.21)*11)-.31*math.tanh((t0-3.97)*13),-.68*pulse(1.29,.72)+.33*math.tanh((t0-1.94)*8),-.34 if kw['night'] else .39*pulse(3.5,1.5),.51*pulse(2.34,.71)-.51*kw['night'])
                phones=(.085*pulse(2.58,.76)+.033,.075,0.,0.)
            else:
                expr=(.31*math.sin(t0*1.75),-.32+.19*math.cos(t0*1.25),-.16+.19*math.sin(t0*1.07),.135*math.sin(t0*1.28))
            if act=='gaze' or (kw['shot']==11 and act=='walk') or act=='rest':
                key='talk_hero'
                vao=load(key,anim)
                if act=='gaze':
                    bones,expr,faces[key].distance=gaze_at(t,'water',root,bones,expr,kw['boat'])
                    skin=bones.transpose(0,2,1).copy().tobytes()
                vao[2].write(faces[key].pose(phones,expr,blink).tobytes())
        if kw['shot'] in (13,14) and key in ('child','hero','elder'):
            bones,blink,expr,phones=performance(t,key,bones)
            bones,expr,dist=gaze_at(t,key,root,bones,expr,kw['boat'])
            skin=bones.transpose(0,2,1).copy().tobytes()
            role=['child','hero','elder'].index(key)+1
            key='talk_'+key
            vao=load(key,anim)
            faces[key].distance=dist
            vao[2].write(faces[key].pose(phones,expr,blink).tobytes())
        draws.append((load(key,anim),anim,skin,root,blink,expr,phones,role,free))
    def objects(g,dep):
        for vao,anim,skin,root,blink,expr,phones,role,free in draws:
            uni(g,freehand=free,anim=anim,root=root,blink=blink,expr=expr,phones=tuple(phones),role=role)
            if skin:g['bones'].write(skin)
            vao[dep].render()
    mat,f,r,a=perspective(cam,aim,fov)
    L=sunmat(kw['sun'],center,sz)
    shade.use();shade.clear(depth=1.);ctx.enable_only(gl.DEPTH_TEST)
    uni(shadow,vp=L,**kw);objects(shadow,1)
    zbuf.use(1)
    for g in (world,sky):uni(g,lightmat=L,**kw)
    closeup=kw['shot'] in (2,13,14,20) and not fast
    renderTarget=detailbuf if closeup else surface
    uni(lens,hires=float(closeup),res=(3840,2160) if closeup else (SW,SH))
    for sign,buf in ((-1,mirror),(1,renderTarget)):
        if sign==-1 and kw['weather']>.5:continue
        flip=A([1.,sign,1.])
        mv=mat@np.diag(A([1.,sign,1.,1.]))
        eye=cam*flip
        buf.use();buf.clear(depth=1.)
        ctx.enable_only(0)
        uni(sky,eye=eye,rightv=r*flip,front=f*flip,upv=a*flip,mirrored=(1-sign)*.5)
        if sign<0:panos[pan].use(2)
        else:mirror.color_attachments[0].use(2)
        skyvao.render(vertices=3)
        ctx.enable_only(gl.DEPTH_TEST)
        uni(world,vp=mv,eye=eye,mirrored=(1-sign)*.5)
        objects(world,0)
    ctx.enable_only(0)
    fb.use()
    c=renderTarget.color_attachments[0];c.use(3);c.build_mipmaps(0,5)
    colorCube.use(7)
    uni(lens,focus=F,aperture=ap,**kw)
    lensvao.render(vertices=3)
def save(fb,path):
    img=Image.frombytes('RGB',(W,H),fb.read(components=3,alignment=1)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
    img.save(path,quality=96,subsampling=0)
if __name__=='__main__' and sys.argv[1]=='see':
    start=time.monotonic()
    for arg in sys.argv[2:]:
        if arg=='fast':continue
        t=float(arg);j=bisect_right(times,t)-1
        render(t,j,images[0]);save(images[0],'t'+arg+'.jpg')
        print('shot',j,arg,'at',time.monotonic()-start,flush=True)
    sys.exit()

