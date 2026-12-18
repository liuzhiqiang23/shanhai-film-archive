from sequence import *
import chainmotion
replacements={
90:(90,8,G,(.88,.52),(-.15,-.44),(.49,.38),(.361,-.333,.078),-.21,0,0,.52,'','name'),
119:(119,8,G,(.8,.62),(-.04,.023),(.01,.03),(0,-.15,.197),0,2,0,.11,'jade2',''),
363:(363,7,'',2,0,0,(0,0,0),0,2,0,0,'rain','')}
shots=[replacements.get(s[0],s) for s in shots if s[0]<200]+[(200,9)]
shots[-2]=(197,9,P,(1.56,3.04),(-1.29,-.72),(.12,-.04),(0,-.064,.023),-.10,0,.87,0,'','phoenix')
shots.insert(next(i for i,s in enumerate(shots) if s[0]==66),(63,8,'',2,0,0,(0,0,0),0,0,0,0,'look',''))
import os,sys,math,time,subprocess as sp,cv2 as cv,numpy as np,moderngl as gl
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
from math import sin,cos,pi
cv.setNumThreads(2)
W=1920;T=816;speed='audit' in sys.argv
if speed:W,T=800,340
ctx=gl.create_context(standalone=True,require=330)
print(ctx.info['GL_RENDERER'],len(shots)-1,flush=True)
def src(n):return Path(n).read_text(encoding='utf-8-sig')
sq="""#version 330
out vec2 uv;
void main(){uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(uv*2.-1.,0.,1.);}
"""
def prog(v,f):
 pg=ctx.program(vertex_shader=v,fragment_shader=src(f));return pg,ctx.vertex_array(pg,[])
bg,bva=prog(sq,'air3.frag')
bs=ctx.program(vertex_shader=src('motion4.vert'),fragment_shader=src('surface.frag'))
pp,pva=prog(sq,'tone4.frag')
def setp(pr,**kv):
 for k,v in kv.items():
  if k in pr:pr[k].value=v
setp(bg,ns=0,earth=1,clouds=2,ridges=3)
setp(bs,inscription=12,ns=0,albedo=4,bump=5,rough=6)
setp(pp,actor=11,scene=7,layer=8,words=9,heading=10,texnoise=0)
def texture(a,mip=False):
 h,w=a.shape[:2];tx=ctx.texture((w,h),a.shape[2] if a.ndim==3 else 1,np.ascontiguousarray(a).tobytes(),alignment=1)
 if mip:tx.build_mipmaps()
 return tx
def jpg(f):return cv.cvtColor(cv.imread(str(f)),cv.COLOR_BGR2RGB)
skytex=[texture(cv.imread('assets/noise.png',0),True),texture(cv.resize(jpg('earth-earth_daymap.png'),(6144,3072),interpolation=cv.INTER_AREA),True),texture(cv.imread('earth-earthclouds.jpg',0),True)]
rr=ctx.texture_array((4096,1024,5),1,np.stack([cv.imread('assets/crag%d.png'%i,0) for i in range(5)]).tobytes())
skytex.append(rr)
volume=ctx.texture3d((128,128,128),1,Path('assets/sky3.raw').read_bytes())
volume.use(13);setp(bg,cum=13);setp(pp,cum=13)
tex=ctx.texture((W,T),4);tex.repeat_x=tex.repeat_y=False
world=ctx.framebuffer([tex],ctx.depth_renderbuffer((W,T)))
target=ctx.framebuffer([ctx.texture((W,T),4)])
PTH=Path('assets')
mask=ctx.texture((W,T),4);mask.repeat_x=mask.repeat_y=False
stage=ctx.framebuffer([mask],ctx.depth_renderbuffer((W,T)))
bank=ctx.program(vertex_shader=src('bank.vert'),fragment_shader=src('land3.frag'))
setp(bank,ns=0)
banks=[]
for j in range(6):
 path=PTH/f'shore{j}'
 banks.append(ctx.vertex_array(bank,[(ctx.buffer(path.with_suffix('.v').read_bytes()),'3f 3f 3f 4f','coord','normal','paint','tag')],ctx.buffer(path.with_suffix('.i').read_bytes())))
models={}
for i,n in enumerate([D,P,G,F,H,C,A]):
 bind=ctx.buffer((PTH/(n+'.bind')).read_bytes()) if n in [P,G,D] else ctx.buffer(reserve=(PTH/(n+'.v')).stat().st_size//2)
 vao=ctx.vertex_array(bs,[(bind,'4f','weights'),(ctx.buffer((PTH/(n+'.v')).read_bytes()),'3f 3f 2f','position','normal','tex')],ctx.buffer((PTH/(n+'.i')).read_bytes()))
 ts=[]
 for k in ([0,2,1] if i<3 else [0]):
  pic=jpg(PTH/(n+str(k)+'.png' if i<4 else 'metal.png'))
  ts.append(texture(pic[::-1],i<4))
 if i>=4:ts[0].filter=(gl.NEAREST,gl.NEAREST)
 models[n]=(i,vao,ts)
def unit(a):return a/np.linalg.norm(a)
def camera(r,a,h,focus,shift):
 q=np.array(focus);eye=q+r*np.array([sin(a)*cos(h),-cos(a)*cos(h),sin(h)])
 z=unit(q-eye);x=unit(np.cross(z,[0.,0.,1.]));y=np.cross(z,x)
 m=np.eye(4);m[:3,:3]=np.stack([x,y,-z]);m[:3,3]=-m[:3,:3]@eye
 proj=np.array([[1.64,0,-shift,0],[0,1.64*2.35294,0,0],[0,0,-1.0004,-.010002],[0,0,-1,0]])
 return (proj@m).T.astype('f').tobytes(),tuple(eye)
@lru_cache(30)
def font(f,size):return ImageFont.truetype('C:/Windows/Fonts/'+f,size)
def text(dr,xy,msg,size,c=(251,240,219),f='msyh.ttc',an='mm',stroke=0):
 dr.text(xy,msg,font=font(f,size),fill=c,anchor=an,stroke_width=stroke,stroke_fill=(5,10,17,204))
sig=Image.new('L',(512,256))
ImageDraw.Draw(sig).text((256,123),'林川',font=font('STKAITI.TTF',246),anchor='mm',fill=255,stroke_width=4)
glyph=texture(np.asarray(sig),True)
glyph.use(12)
def plate_title(tag):
 im=Image.new('RGBA',(1920,816));dr=ImageDraw.Draw(im)
 gold=(252,218,153);blue=(161,226,232)
 info={'orbit':('2186   /   06   /   17','地球近地轨道    ·    撤离日'),'alert':('ARK   07    /    GROUND','地面呼叫     林远'),'road':('47 KM     /    NORTH','栖霞山    ·    旧观测站'),'power':('RETURN   /   01','返航电池    剩余一枚'),'stone':('守  门  者','石    灵'),'dragon':('掌  水  者','青    龙'),'phoenix':('司  火  者','凤    凰'),'name':('06    /    17','值班人      林  川'),'last':('GROUND   /   LOST','接驳艇    ·    信号微弱'),'rain':('ARK   07    /    OBSERVATION','地表温度下降中'),'return':('ARK   07     /     HOME','返  航')}
 if tag in ('title','end'):
  text(dr,(960,320),'山 海 遗 梦',145,gold,'STKAITI.TTF',stroke=2)
  dr.line((735,432,1185,432),fill=gold,width=1)
  text(dr,(960,492),'最  后  的  守  山  人',42,(255,246,221),'simsun.ttc',stroke=1)
 elif tag=='credits':
  text(dr,(960,190),'山 海 遗 梦',74,gold,'STKAITI.TTF')
  for j,line in enumerate(['最后的守山人     /     终','三维场景与动画     Blender   ·   OpenGL      /      生成影像     Gemini','模型     Grab3D   ·   Quaternius   ·   Microsoft Rocketbox   ·   Avatar Studio','地球纹理     Solar System Scope   /   CC BY 4.0     ·     NASA','本片含 AI 生成画面及合成语音']):
   text(dr,(960,302+j*78),line,30 if j else 37,(212,222,218))
 elif tag in ('child','child2'):
  text(dr,(960,320),'父 亲 的 录 音 带' if tag=='child' else '录 音 带    ·    六 月 十 七 日',44,gold,'simsun.ttc',stroke=1)
 elif tag in ('record','record2'):
  text(dr,(232,231),'观 测 站   /   夜 班 记 录',34,blue,'msyh.ttc','lm')
  text(dr,(232,285),'06  /  17      林 川     ·     '+('01' if tag=='record' else '02'),29,gold,'msyh.ttc','lm')
  dr.line((232,502,1010,502),fill=(126,174,184,180),width=1)
 elif tag:
  a,b=info[tag];isname=tag in ['stone','dragon','phoenix']
  xx=1480 if tag in ['dragon','power','name'] else 140
  y=260 if isname else 117
  for i in range(164,0,-1) if isname else ():
   alpha=int(79*(1.-i/164)**2)
   dr.rounded_rectangle((xx-i,y-50-i*.58,xx+244+i,y+123+i*.58),radius=i,fill=(3,10,14,alpha))
  dr.line((xx,y-32,xx,y+74),fill=gold,width=3)
  text(dr,(xx+29,y-6),a,27,gold if isname else blue,'msyh.ttc','lm',1)
  text(dr,(xx+27,y+61),b,62 if isname else 36,(254,243,219),'STKAITI.TTF' if isname else 'msyh.ttc','lm',1)
 return texture(np.asarray(im))
@lru_cache(3)
def heading(tag):return plate_title(tag)
@lru_cache(4)
def subtitle(line):
 im=Image.new('RGBA',(1920,136));dr=ImageDraw.Draw(im)
 text(dr,(960,68),line,46,(255,250,237),'msyh.ttc',stroke=2)
 return texture(np.asarray(im))
cues=[(float(a),float(b),c) for a,b,c in [l.split(' ',2) for l in src('cue.txt').splitlines()]]
audio=np.memmap('dialogue_fx.wav',dtype='<i2',offset=44,mode='r').reshape(9600,4000)
rms=np.minimum(1,np.std(audio[:,::10].astype('f'),axis=1)/7400)
def ramp(v):return max(0.,min(1.,v))
def mix(a,u):return a[0]+(a[1]-a[0])*u if isinstance(a,tuple) else a
def layerdata(code,n,u):
 table={'look':('pilotY',336,72,1),'fleet':('ImperialB',0,120,1),'jade':('jade',0,96,1),'travel':('strideX',0,144,1),'wit1':('pilotY',0,168,1),'wit2':('pilotY',168,168,1),'flowers':('detail',0,120,2),'land':('detail',120,96,2),'rain':('detail',120,96,2),'walkrock':('StoneGolemB',0,168,1),'jade2':('jade',18,78,1),'jade3':('jade',0,95,1),'jade4':('jade',34,62,1),'hd':('heroChineseDragon',0,240,3),'hp':('v2heroPhoenix',0,240,3),'portrait':('portrait',0,120,3),'ph':('ph',0,216,2),'dr':('dr',0,216,2),'core':('jade',96,48,1)}
 name,first,N,op=table[code];k=min(N-1,int(u*N))
 if code=='jade3':k=N-1-k
 ext='.jpg' if code in ['dr','ph'] else '.png'
 a=cv.imread(name+'/%03d'%(first+k)+ext,-1)
 if a is None and speed and code in ['wit1','wit2','look']:a=cv.imread('pilotY/%03d.png'%{'wit1':45,'wit2':257,'look':376}[code],-1)
 if a is None:raise RuntimeError((code,k))
 if code.startswith('jade') or code=='core':
  scale={'jade':.85,'jade2':.63,'jade3':.55,'jade4':.75,'core':.94}[code];a=cv.warpAffine(a,cv.getRotationMatrix2D((640,272),0,scale),(1280,544))
 if code=='walkrock':a=cv.warpAffine(a,cv.getRotationMatrix2D((640,57),0,1+.54*(1-u)**1.75),(1280,544))
 if code=='rain':
  ov=cv.imread('jade/%03d.png'%int(u*95),-1)
  ov=cv.warpAffine(ov,cv.getRotationMatrix2D((640,272),0,.54+.14*u),(1280,544))
  v=ov[:,:,3:4].astype('f')/255*ramp((1-u)*4)
  a[:,:,:3]=a[:,:,:3]*(1-v)+ov[:,:,:3]*v
 if code=='jade2':
  mat=cv.getRotationMatrix2D((640,272),0,1.-u*.65)
  mat[0,2]-=260*(1-u)**2
  a=cv.warpAffine(a,mat,(1280,544))
 return cv.cvtColor(a,cv.COLOR_BGRA2RGBA if a.shape[2]==4 else cv.COLOR_BGR2RGBA),op
lt={};blank=texture(np.zeros((1,1,4),'u1'))
def frame(j,i,shot,real):
 start,mode,obj,dist,angle,elev,focus,shift,fx,hot,fly,plate,tag=shots[j]
 end=shots[j+1][0];du=(end-start)*24;t=i/24;u=(i-24*start)/du
 if shot in [35,94,118,168]:
  plate='talk';obj='';tag=''
 if shot==31:angle=(1.47,-.82);elev=(.29,.64);shift=(.74,-.42);dist=(2.68,1.64)
 if shot==65:mode=6;angle=(-1.3,-.81);elev=(.13,-.14);shift=(-.71,.14);dist=(3.1,1.9)
 if shot==75:plate='wit1';obj=H
 if shot==79:plate='';angle=(.11,-.02);dist=(1.04,.71);elev=(1.29,1.56)
 if shot==85:plate='flowers'
 if shot==110:shift=.43;dist=(1.83,1.45);angle=(.31,-.21);plate='wit2'
 if shot==162:dist=(1.31,.93);angle=(.71,.24);elev=(.2,.13);focus=(0,-.061,.31)
 if shot==188:angle=(-1.86,-1.08);dist=(3.52,1.92);elev=(-.17,.07);hot=.56
 if shot==194:angle=(-.89,-.24);dist=(1.53,1.08);elev=(.14,.11);focus=(0,-.104,.14);hot=.42
 e=.5-.5*cos(u*pi);w=.55*e+.45*u
 common=dict(cut4=shot,rt=real/24,shot=start,tm=t,u=u,seed=float(j+5),mode=mode)
 world.use();world.clear();ctx.disable(gl.DEPTH_TEST)
 for k,tx in enumerate(skytex):tx.use(k)
 horiz=.124 if mode!=7 else .022
 trav=(-1 if j%2 else 1)*(.28 if obj else .49)
 setp(bg,**common,horizon=horiz,travel=trav)
 bva.render(vertices=3)
 place={14:1,44:4,48:4,66:4,39:5,54:5,60:5,63:5,78:3,83:3,90:3,97:3,104:3,111:3,119:3,124:3,129:3}.get(start,-1)
 if shot in [94,118]:place=3
 if shot==168:place=-1
 if place>=0:
  ctx.enable(gl.DEPTH_TEST)
  for refl in (-1.,1.):
   setp(bank,**common,place=place,pan=trav*(w-.5),horizon=horiz,mirror=refl,pull=1.44*sin(start*2.31)+(.95 if tag else 0.))
   banks[place].render()
  ctx.disable(gl.DEPTH_TEST)
 stage.use();stage.clear()
 contact=(0.,0.,0.)
 if obj:
  idx,vao,xx=models[obj]
  for unitno,tx in enumerate(xx):tx.use(4+unitno)
  r=mix(dist,w);a=mix(angle,w);h=mix(elev,w)
  if start==90:
   focus=(.36,-.33,.077-.014*sin(t*1.25))
  if obj==H:focus=(focus[0],focus[1]-2.5+5*u,focus[2])
  sh=mix(shift,w)
  if obj==D:
   joints=chainmotion.update(bs,start,t,w)
   fx=0
   if start==134:r=3.04-.72*w;a=-1.82+.73*w;h=.03-.24*w;sh=-.79+.88*u;focus=(0,0,.021)
   if start==150:r=1.23-.06*w;a=1.27+.36*w;h=.17-.26*w;focus=joints[12+int(w*0)]+w*(joints[20]-joints[12])
   if start==169:r=2.87-.32*w;a=1.19+.69*w;h=.38-.45*w;sh=.80-1.56*u;focus=(0,0,.012)
   if start==175:r=2.02+.75*w;a=1.86+.47*w;h=-.14+.59*w;focus=(1-w)*joints[21]+w*joints[29];sh=-.02-.31*w
   if start==190:r=3.19-.53*w;a=-1.17-.41*w;h=-.23+.34*w;sh=-.77+1.44*u;focus=(0,0,.019)
   if start==156:r=1.69-.22*w;a=-.95+.39*w;sh=-.35
   if start==163:r=1.08-.26*w;focus=(0,-.283,.157)
  vp,eye=camera(r,a,h,focus,sh)
  if obj in [G,P] and r>1.4:
   xy=np.frombuffer(vp,'f').reshape(4,4).T@np.array([0.,0.,-.485 if obj!=D else -.386,1.])
   contact=(.5+.5*xy[0]/xy[3],.5+.5*xy[1]/xy[3],1.93/r)
  setp(bs,kind=idx,eye=eye,tm=t,u=u,heat=float(hot),fly=float(mix(fly,w)))
  bs['vp'].write(vp);ctx.enable(gl.DEPTH_TEST);vao.render();ctx.disable(gl.DEPTH_TEST)
 op=0
 if plate:
  if plate=='talk':
   ar=cv.cvtColor(cv.imread(f'acting4/{real:04d}.png',-1),cv.COLOR_BGRA2RGBA);op=1
  else:ar,op=layerdata(plate,i,u)
  sz=(ar.shape[1],ar.shape[0])
  if sz not in lt:lt[sz]=ctx.texture(sz,4)
  lt[sz].write(ar.tobytes());lt[sz].use(8)
 else:blank.use(8)
 target.use();tex.use(7);mask.use(11)
 ca=0;sub=''
 subtitle('').use(9);heading('').use(10)
 black=1.;flash=0.
 rain=ramp((t-352)/7)*ramp((390-t)/4) if mode>3 else 0
 glow=.75 if fx in [2,4,5] else .06
 gain=.77 if mode==8 and not obj else .86 if mode==9 else 1.
 if plate in ['hd','hp','portrait']:gain=.94
 if start==197:gain=.77+.13*e
 if start==351:gain=1.25
 if tag in ['title','end','child','child2']:gain=.85
 ink=max(ramp(1.-abs(t-c)/.40) for c in (7,44,78,134,197))
 blur=0.
 if mode>3 and not op==2:
  blur=6. if mode>=8 else 1.15
  if obj in (D,G,P):blur=min(8.,max(1.7,8.6-2.44*mix(dist,w)))
  if plate in ['hd','wit1','wit2','walkrock']:blur=max(3.6,blur)
 if obj==D and start in (134,169,190):blur=2.4
 if start==63:blur=11.
 if start==48:blur=4.5
 if start==83:gain=.94
 if plate=='talk':gain=1.02;blur=10.
 if shot==65:gain=.95
 ink=0.

 setp(pp,**common,blur=blur,ink=ink,foot=contact,has=op,fx=fx,heat=float(hot),energy=float(rms[int(i)]),exposure=gain,black=black,caption=float(ca),flash=float(flash),rain=rain,glow=glow)
 pva.render(vertices=3)
 return target.read(components=4,alignment=1)

edit={0:-1,5:-2,9:-3,13:-4,17:-5,21:-6,26:28,31:33,35:63,40:21,44:39,48:-7,53:-8,58:54,62:-9,65:33,69:48,75:66,79:7,83:44,85:73,90:83,94:63,98:111,103:90,108:97,110:104,115:39,118:63,123:119,128:129,131:124,134:134,140:140,145:150,150:169,155:181,162:97,168:63,173:163,178:190,183:156,188:197,194:197,200:999}
def render4(k,n):
 j=next(j for j,row in enumerate(shots) if row[0]==edit[k])
 du=ends[k]-k
 u=(n/24-k)/du
 v=(shots[j+1][0]-edit[k])*24
 return frame(j,edit[k]*24+u*v,k,n)
ends=dict(zip(edit,list(edit)[1:]))
def encode(k,fn):
 path=Path('parts4');path.mkdir(exist_ok=True)
 f=path/f'{k:03}.mp4'
 if f.exists():return
 tmp=path/f'tmp{k}.mp4'
 opts='ffmpeg -v error -y -f rawvideo -s 1920x816 -pix_fmt rgba -r 24 -i - -an -vf scale=out_color_matrix=bt709,format=yuv420p -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:v h264_nvenc -preset p4 -cq 15 -b:v 15M -maxrate 32M -bufsize 40M -g 48'.split()
 p=sp.Popen(opts+[str(tmp)],stdin=sp.PIPE)
 for n in range(k*24,ends[k]*24):
  p.stdin.write(fn(k,n))
 p.stdin.close();assert not p.wait();tmp.replace(f)
 print(k,ends[k],round(time.perf_counter()-tic,2),flush=True)
tic=time.perf_counter()
if __name__=='__main__':
 ks=[k for k in ends if edit[k]>=0]
 if speed:
  buf=[]
  for k in ks:
   n=(k+ends[k])*12
   a=np.frombuffer(render4(k,n),'u1').reshape(T,W,4)
   im=cv.resize(a[:,:,[2,1,0]],(360,153));cv.putText(im,str(k),(8,20),0,.6,(255,255,255));buf.append(im)
  while len(buf)%4:buf.append(np.zeros_like(buf[0]))
  cv.imwrite('frames4.jpg',np.vstack([np.hstack(buf[z:z+4]) for z in range(0,len(buf),4)]))
 else:
  for k in ks:
   if len(sys.argv)>1 and str(k) not in sys.argv:continue
   encode(k,render4)

