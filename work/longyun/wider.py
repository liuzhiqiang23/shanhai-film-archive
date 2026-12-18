import numpy as np,cv2 as cv,moderngl as gl,time,subprocess as sp,sys,os
from pathlib import Path
final='final' in sys.argv
large=final or 'test' in sys.argv
w,h=(1920,816) if large else (768,326)
sx,sy=(1440,612) if large else (640,272)
cv.setNumThreads(2)
ctx=gl.create_context(standalone=True,require=330)
print(ctx.info['GL_RENDERER'],flush=True)
def quad(filename):
 v="""#version 330
 out vec2 uv;
 void main(){uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(uv*2.-1.,0.,1.);}"""
 p=ctx.program(vertex_shader=v,fragment_shader=Path(filename).read_text(encoding='utf-8-sig').replace('STEPS','86' if large else '41'))
 return p,ctx.vertex_array(p,[])
bg,cloud=quad('wide.frag')
col,mix=quad('mix.frag')
vol=ctx.texture3d((128,128,128),2,Path('mist.vol').read_bytes());vol.use(0)
mount=ctx.texture_array((4096,1024,5),1,np.stack([cv.imread('../shanhai/assets/crag%d.png'%i,0) for i in range(5)]).tobytes());mount.build_mipmaps();mount.use(1)
bg['vol']=0;bg['crags']=1
color=ctx.texture((sx,sy),4,dtype='f2');mist=ctx.texture((sx,sy),4,dtype='f2')
for x in [color,mist]:x.repeat_x=x.repeat_y=False
fbo=ctx.framebuffer([color,mist])
screen=ctx.simple_framebuffer((w,h),components=3)
color.use(2);mist.use(3)
model=ctx.texture((w,h),4);model.repeat_x=model.repeat_y=False
col['background']=2;col['veil']=3;col['model']=4
data=np.load('cam.npy')
import json
air=json.load(open('air2.json'))
start=time.time()
if final:
 proc=sp.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r','24','-i','-','-c:v','libx264','-preset','fast','-crf','15','-threads','5','-pix_fmt','yuv420p','-movflags','faststart','middle.mp4'],stdin=sp.PIPE)
Path('sky').mkdir(exist_ok=True)
for i in (range(32,151) if final else ([0,48,96] if large else range(0,288,12))):
 eye,focus,rt,up,head,mid,tail=data[i]
 dist=np.linalg.norm(focus-eye)
 direction=(focus-eye)/dist
 for k,x in dict(eye=eye,dir=direction,rt=rt,up=up,head=head,mid=mid,tail=tail).items():bg[k].value=tuple(x)
 bell=lambda f,c,r:np.cos(min(1,abs(f-c)/r)*np.pi/2)**2
 zoom=1+.22*bell(i,64,33)+.17*bell(i,102,32)+.174*bell(i,125,26)
 bg['zoom']=zoom
 bg['tm']=i/24;bg['depth']=dist
 fbo.use();cloud.render(vertices=3)
 layer=Path('wider' if large else 'draft')/f'{i:03}.png'
 while not layer.exists():time.sleep(.5)
 img=cv.imread(str(layer),-1)
 if img is None:time.sleep(.5);img=cv.imread(str(layer),-1)
 assert img.shape==(h,w,4),img.shape
 model.write(img.tobytes());model.build_mipmaps();model.use(4)
 sun=np.array([-.861,.505,.071]);col['sunpos'].value=tuple(.5+np.array([rt@sun,up@sun])/np.array([.7826087,.3326087])/zoom/max(.01,direction@sun))
 col['tm']=i/24
 screen.use();mix.render(vertices=3)
 out=np.frombuffer(screen.read(components=3,alignment=1),np.uint8).reshape(h,w,3)[::-1].copy()
 glow=cv.GaussianBlur(cv.resize(np.maximum(out,203)-203,(w//4,h//4)),(0,0),4)
 out=cv.addWeighted(out,1,cv.resize(glow,(w,h)),.32,0)
 if final:
  flecks=np.zeros_like(out)
  for x,y,r,l in air[i]:
   cv.circle(flecks,(round(x),round(y)),max(1,round(r)),(95*l,170*l,208*l),-1,cv.LINE_AA)
  out=cv.add(out,cv.GaussianBlur(flecks,(9,9),1.45))
  proc.stdin.write(out.tobytes())
 else:cv.imwrite(f'sky/{i:03}.png',out)
 if i%12==0:print(i,time.time()-start,flush=True)
if final:
 proc.stdin.close();assert proc.wait()==0

