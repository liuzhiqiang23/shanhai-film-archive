import bpy as b, numpy as np, random as R,sys,os
from math import *
from mathutils import Vector as V
R.seed(9)
b.ops.wm.read_factory_settings(use_empty=True)
S=b.context.scene
def group(n):
 global C
 C=b.data.collections.new(n);S.collection.children.link(C)
def link(n,d):
 o=b.data.objects.new(n,d);C.objects.link(o);return o
def mat(n,c,d=None,r=.48,m=0,f=4,h= .028):
 a=b.data.materials.new(n);a.use_nodes=True
 t=a.node_tree;new=t.nodes.new;L=t.links.new;p=t.nodes.get('Principled BSDF')
 def color(x):return tuple((v/255)**2.2 for v in bytes.fromhex(x))+(1,)
 p.inputs['Base Color'].default_value=color(c);p.inputs['Roughness'].default_value=r;p.inputs['Metallic'].default_value=m
 if d:
  co=new('ShaderNodeTexCoord')
  def noise(k):
   j=new('ShaderNodeTexNoise');j.inputs['Scale'].default_value=k;j.inputs['Detail'].default_value=4;L(co.outputs['Object'],j.inputs[0]);return j.outputs[0]
  ramp=new('ShaderNodeValToRGB')
  for e,pos,col in zip(ramp.color_ramp.elements,[.28,.72],[c,d]):e.position=pos;e.color=color(col)
  L(noise(f),ramp.inputs[0]);L(ramp.outputs[0],p.inputs[0])
  bump=new('ShaderNodeBump');bump.inputs['Distance'].default_value=h;bump.inputs['Strength'].default_value=.55;L(noise(52),bump.inputs['Height']);L(bump.outputs[0],p.inputs['Normal'])
  for j,node in enumerate(t.nodes):node.location=(-300*(j%4+1),400*(j//4))
 return a
skin=mat('山赤 · 蟾皮','763d33','b86c52',.43,f=3)
belly=mat('蜜蜡 · 腹','bc8555','efd19a',f=3)
lip=mat('绛','733332','d47960')
dark=mat('暗','251016');eye=mat('漆','11090b',r=.105);iris=mat('琥珀','783109','ffcf50',.22,.42,25)
coat=mat('桑葚 · 袍','241c32','50364c',.78,f=7,h=.045)
pants=mat('靛','0d142b','394260',.7)
linen=mat('麻','a79587','e8d7bd',.76,f=10,h=.039)
gold=mat('鎏金','88512a','ffdd84',.32,.85,6,.005);bronze=mat('古铜','3a1c19','b57539',.4,.78)
red=mat('朱绳','52132b','c35352',.62);jade=mat('碧','093839','4cc4a1',.23,.24)
def mesh(n,v,faces,a):
 d=b.data.meshes.new(n);d.from_pydata(v,[],faces);d.update();d.materials.append(a);d.polygons.foreach_set('use_smooth',[True]*len(faces));return link(n,d)
def surface(n,a,fn,N=96,K=48,cap=True):
 v=[fn(i*tau/N,j/K) for j in range(K+1) for i in range(N)]
 faces=[(j*N+i,j*N+k,j*N+k+N,j*N+i+N) for j in range(K) for i in range(N) for k in [(i+1)%N]]
 if cap:faces.extend([tuple(reversed(range(N))),tuple(range(K*N,K*N+N))])
 return mesh(n,v,faces,a)
def ball(n,a,pos,sc,rot=0,N=40):
 x,y,z=sc
 o=surface(n,a,lambda u,t:(x*cos(u)*sin(.001+t*(pi-.002)),y*sin(u)*sin(.001+t*(pi-.002)),-z*cos(.001+t*(pi-.002))),N,N//2)
 o.location=pos;o.rotation_euler.y=rot;return o
def cord(a,r,pts,n='线',loop=False):
 d=b.data.curves.new(n,'CURVE');d.dimensions='3D';d.resolution_u=5;d.bevel_depth=r;d.bevel_resolution=3;d.use_fill_caps=True;d.materials.append(a)
 s=d.splines.new('BEZIER');s.bezier_points.add(len(pts)-1);s.use_cyclic_u=loop
 for p,q in zip(s.bezier_points,pts):
  p.co=q[:3];p.handle_left_type=p.handle_right_type='AUTO';p.radius=q[3] if len(q)>3 else 1
 return link(n,d)
def ring(a,r,x,y,z,w,h):
 return cord(a,r,[(x+w*cos(i*pi/8),y,z+h*sin(i*pi/8)) for i in range(16)],'包边',True)
def loft(n,a,rows,wr=lambda u,t:0,N=100,K=64,arc=pi):
 def fn(u,t):
  k=t*(len(rows)-1);i=min(len(rows)-2,int(k));l=k-i
  z,w,h,x,y=[q+.5*l*(r-p+l*(2*p-5*q+4*r-s+l*(3*(q-r)+s-p))) for p,q,r,s in zip(rows[max(0,i-1)],rows[i],rows[i+1],rows[min(i+2,len(rows)-1)])]
  j=wr(u,t);return x+(w+j)*sin(u),y-(h+j)*cos(u),z
 return surface(n,a,fn,N,K)
def fuse(n,size):
 b.ops.object.select_all(action='DESELECT')
 for o in list(C.objects):o.select_set(True)
 b.context.view_layer.objects.active=C.objects[0];b.ops.object.convert(target='MESH');b.ops.object.join();o=b.context.object;o.name=n
 o.data.remesh_voxel_size=size;b.ops.object.voxel_remesh()
 m=o.modifiers.new('润形','SMOOTH');m.factor=.68;m.iterations=6
 o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
group('01 | 躯干')
ball('腹',belly,(0,0,4.89),(2.62,2.02,2.55),N=100)
for s in (-1,1):
 ball('胸',belly,(s*1.03,-.54,6.73),(1.33,1.03,.738),s*.134)
 ball('肩',skin,(s*2,.05,6.72),(1.26,1.36,1.36))
group('02 | 头骨')
loft('蟾首',skin,[(6.67,.45,.54,0,-.3),(7,1.33,1.22,0,-.38),(7.95,1.93,1.77,0,-.31),(8.53,1.75,1.84,0,-.35),(9.15,1.31,1.35,0,-.3),(9.56,.62,.72,0,-.22),(9.61,.05,.05,0,-.2)])
for s in (-1,1):
 ball('眼眶',skin,(s*.89,-1.28,9.12),(.59,.61,.57),-s*.32)
 ball('颊',skin,(s*1.21,-1,8.56),(.63,.82,.69))
 ball('鼻',skin,(s*.34,-2,8.86),(.42,.35,.28))
 cord(skin,.16,[(s*.36,-2.16,8.92,.5),(s*.62,-1.94,9.23),(s*.98,-1.64,9.58),(s*1.23,-1.22,9.79,.22)])
fuse('山君 · 头',.029)
group('03 | 神态')
ball('喉囊',belly,(0,-1.09,7.72),(1.56,1.29,1.08),N=96)
for z,y,r,a in [(8.32,-2.24,.19,lip),(8.48,-2.34,.057,dark),(8.58,-2.27,.125,skin)]:
 cord(a,r,[(1.74*i,y+1.22*i*i,z-.32*i*i,1-.68*i**6) for i in np.linspace(-1,1,15)],'阔口')
for s in (-1,1):
 def line(a,r,*pts):return cord(a,r,[(s*x,*rest) for x,*rest in pts])
 x=s*.94
 ball('目',dark,(x,-1.742,9.19),(.304,.212,.245))
 ball('金瞳',iris,(x,-1.824,9.19),(.222,.167,.196))
 ball('横瞳',eye,(x,-1.976,9.19),(.151,.047,.078))
 line(skin,.086,(.53,-1.99,9,.51),(.75,-1.992,9.365),(1.07,-1.95,9.455),(1.32,-1.74,9.18,.55),(1.48,-1.49,9,.1))
 line(lip,.057,(.59,-1.92,9.12,.1),(.91,-1.94,8.96),(1.24,-1.8,9.07,.55),(1.49,-1.55,9.16,.1))
 ball('鼻孔',dark,(s*.4,-2.333,8.88),(.115,.028,.069),s*.52)
 line(skin,.058,(.2,-2.33,8.84,.2),(.31,-2.35,8.967),(.49,-2.31,8.95),(.57,-2.26,8.79,.2))
 line(lip,.088,(.65,-2.18,8.74,1.3),(1.14,-2.35,8.44),(1.4,-2.54,7.45,.69),(1.33,-2.61,6.13,.48),(.93,-2.52,5.66,.035))
 for j in range(2):
  w=.29+j*.21
  line(skin,.033,(w,-2.28,8.28),(w+.09,-2.39,7.91,.79),(w+.24,-2.36,7.57,.51),(w+.22,-2.29,7.31-j*.22,.03))

for s in (-1,1):
 group('04 | 臂掌 '+str(s))
 loft('前臂',skin,[(2.16,.34,.29,4.09*s,-.69),(2.58,.64,.49,4.14*s,-.64),(3.19,.64,.61,4.122*s,-.41),(3.94,.88,.86,3.989*s,-.15),(4.76,.87,.9,3.77*s,0),(5.66,.63,.65,3.56*s,0)])
 for j in range(3):
  x=3.83+j*.348
  cord(skin,.21,[(s*x,-.7,2.79,1.25),(s*x,-.92+j*.136,2.21),(s*(x-.04),-.915+j*.136,1.56+j*.15,.87),(s*(x-.219),-.8+j*.145,1.29+j*.106,.69)])
  ball('指',skin,(s*(x-.219),-.8+j*.145,1.29+j*.106),(.15,.15,.15))
 cord(skin,.251,[(s*3.935,-.54,3.07,1.33),(s*3.53,-.97,2.54),(s*3.185,-1.19,1.987,.82)])
 ball('拇',skin,(s*3.185,-1.19,1.987),(.212,.21,.21))
 fuse('臂掌',.026)
 group('05 | 蹼 '+str(s))
 ball('踝',skin,(s*1.73,0,.91),(.43,.47,.9))
 ball('蹼',skin,(s*1.77,-.27,.25),(.69,.94,.232))
 for j in range(3):
  x=s*(1.97+(j-1)*.842);y=-1.74+.43*(j-1)**2
  cord(skin,.196,[(s*1.71,-.13,.3,1.72),(.5*(x+1.71*s),y*.59,.218),(x,y,.2)])
  ball('趾',skin,(x,y,.213),(.334,.401,.211))
 ball('跟',skin,(s*1.77,.6,.268),(.345,.51,.259))
 fuse('三趾',.024)
 group('06 | 衣袖 '+str(s))
 ball('绔',pants,(s*1.51,0,2.127),(1.144,1.38,1.177),-s*.2)
 def sleeve(a,rows):
  o=loft('袖',a,[(z,w,w*1.085,0,0) for z,w in rows],lambda u,t:.044*sin(13*u+4*t+sin(u*5+t*5))+.024*sin(24*u-3*t),128)
  o.location=(s*3.704,0,4.925);o.rotation_euler.y=-s*.543
 sleeve(coat,[(-.03,1.029),(.62,1.15),(1.52,1.28),(2.28,1.14),(2.73,.69),(2.9,.13)])
 sleeve(linen,[(-.19,1.02),(-.15,1.264),(.014,1.297),(.132,1.214),(.273,1.27),(.466,1.2),(.5,1.09)])
group('07 | 开襟与披领')
def robe(u,t):
 a=.48+.21*sin(t*pi)-.108*cos(t*pi);u=a+u*(1-a/pi)
 w=2.79+.43*t+.15*sin(t*pi*3)+.046*sin(21*u+sin(6*t+7*u))+.03*sin(38*u+t*7)
 return w*sin(u),-(1.92+.37*sin(t*pi)+.05*sin(19*u+t*6))*cos(u),3.33+4.1*t-.56*t**5*cos(u)**2
def cloth(n,fn,a):
 o=surface(n,a,lambda u,t:fn(u*168/167,t),168,68,False)
 import bmesh
 bm=bmesh.new();bm.from_mesh(o.data);bm.faces.ensure_lookup_table()
 bmesh.ops.delete(bm,geom=list(bm.faces)[167::168],context='FACES_ONLY');bm.to_mesh(o.data);bm.free()
 o.modifiers.new('双面','SOLIDIFY').thickness=.044
 for u in [0,tau]:cord(a,.04,[fn(u,j/32) for j in range(33)])
cloth('夹袍',robe,coat)
def collar(u,t):
 a=.49+.6*t;u=a+u*(1-a/pi)
 j=.073*sin(t*18+cos(u*5))+.03*sin(t*41+sin(10*u))
 return (4.21-.89*t+j)*sin(u),-(2.59-.53*t+j)*cos(u),6.7+1.467*t-2.45*abs(cos(u))**5*(1-t*.81)+.089*sin(6*u)
cloth('披领',collar,coat)
loft('流苏袍',coat,[(1.299,2.172,1.66,0,0),(2.61,2.67,1.89,0,0),(3.66,2.781,1.74,0,0)],lambda u,t:(.084*sin(31*u+t)+.047*sin(56*u-4*t))*(1-t),300)
group('08 | 铜钱与绳结')
def rope(w,h,z,r,a,sag=0):
 for k in range(3):
  def point(u):
   v=64*u+k*tau/3
   return ((w+r*.53*cos(v))*sin(u),-(h+r*.53*cos(v))*cos(u),z+r*.53*sin(v)-sag*cos(u))
  cord(a,r*.53,[point(i*tau/512) for i in range(512)],'绞绳',True).data.resolution_u=2
rope(2.426,1.62,7.86,.113,red,.1)
for z in [3.29,3.62]:rope(2.825,2.061,z,.177,red,.24)
for z in [3.075,3.83]:rope(2.834,2.023,z,.052,linen,.24)
def cash(x,y,z,w,h):
 ball('钱',bronze,(x,y,z),(w,.095,h),N=64)
 ring(gold,.042,x,y-.047,z,w*.96,h*.96)
 ball('芯',gold,(x,y-.05,z),(w*.864,.073,h*.861))
 b.ops.mesh.primitive_cube_add(location=(x,y-.13,z));o=b.context.object;o.scale=(w*.37,.022,h*.3);o.data.materials.append(dark)
 for i in [-1,1]:
  cord(gold,.029,[(x+i*w*.37,y-.161,z+j*h*.31) for j in [-1,1]])
  cord(gold,.029,[(x+j*w*.37,y-.161,z+i*h*.31) for j in [-1,1]])
for s in [-1,1]:
 for i in range(3):cash(s*(2.224+.163*i),-1.23+.34*i,7.706+.078*i,.425,.421)
 line(red,.117,(1.426,-1.366,8.173),(1.91,-1.555,7.779),(2.223,-1.433,7.706))
 for i in range(4):
  u=.587+i*.248
  def belt(u,z):return (s*2.811*sin(u),-2.057*cos(u),z-.24*cos(u))
  for d in [-1,1]:cord(linen,.02,[belt(u,3.136),belt(u+.12*d,2.77),belt(u+.24*d,2.443)])
  if i in [0,2,4]:cord(linen,.021,[belt(u,2.465),belt(u,1.984),belt(u+.02,1.23)])
 for i in range(3):
  x=1.63+i*.12
  line(linen,.044,(x,-1.423,3.95),(x,-1.86,3.68),(x+.05,-1.93,3.14),(x+.1,-1.56,2.915))
for z in [1.53,1.72]:cord(linen,.025,[(x,-2.18+.23*x*x,z+.281*x*x) for x in np.linspace(-2.29,2.29,15)])
group('09 | 吞金兽')
cash(0,-2.113,3.179,1.044,1.472)
font=b.data.fonts.load('C:/Windows/Fonts/simhei.ttf')
for c,z in [('天',4.252),('下',2.064)]:
 d=b.data.curves.new(c,'FONT');d.font=font;d.body=c;d.align_x=d.align_y='CENTER';d.size=.45;d.extrude=.024;d.bevel_depth=.009;d.materials.append(gold);o=link(c,d);o.location=(0,-2.25,z);o.rotation_euler.x=pi/2
ball('兽',bronze,(0,-2.334,3.202),(.911,.339,.736))
for s in [-1,1]:
 ball('腮',gold,(s*.432,-2.548,2.986),(.466,.213,.431))
 ball('目',dark,(s*.413,-2.638,3.56),(.269,.123,.137),-s*.48)
 ball('宝',jade,(s*.413,-2.74,3.56),(.151,.07,.082),-s*.48)
 line(gold,.131,(0,-2.73,3.57),(.24,-2.736,3.68),(.57,-2.65,3.782),(.822,-2.61,3.968,.03))
 line(gold,.047,(0,-2.808,3.171),(.42,-2.768,3.27),(.76,-2.581,3.413),(1.11,-2.29,3.651,.09))
 ring(gold,.096,s*1.13,-2.231,3.26,.371,.671)
 line(red,.119,(.81,-2.02,3.56),(.979,-2.521,3.777),(.99,-2.569,3.086),(.917,-2.33,3))
 for x,y,z,r,a in [(1.133,-2.394,2.825,.358,gold),(.49,-2.756,2.952,.252,bronze)]:
  cord(a,.053,[(s*(x+r*t*cos(t*8)),y,z+r*t*sin(t*8),.38+.89*t) for t in np.linspace(.08,1,32)])
ball('鼻',gold,(0,-2.784,3.484),(.247,.142,.135))
ball('衔珠',jade,(0,-2.824,3.184),(.186,.11,.186))
ring(gold,.04,0,-2.861,3.184,.19,.19)
cord(gold,.123,[(0,-2.71,3.19),(0,-2.78,2.79),(0,-2.736,2.501,.36)])

if os.path.exists('detail.py'):exec(open('detail.py',encoding='utf-8-sig').read())
group('10 | 棚')
bg=loft('无缝背景',mat('石','353446'),[(-.01,8,8,0,0),(.16,10,10,0,0),(1.5,12,12,0,0),(4,13,13,0,0),(14,13.5,13.5,0,0),(24,14,14,0,0)],N=160,K=80)
import bmesh
bm=bmesh.new();bm.from_mesh(bg.data)
bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.calc_center_median().y<-.01 or f.calc_center_median().z>23.5],context='FACES_ONLY')
bm.to_mesh(bg.data);bm.free()
b.ops.mesh.primitive_plane_add(size=60,location=(0,0,-.009));b.context.object.data.materials.append(bg.data.materials[0])
S.world=b.data.worlds.new('墨');S.world.color=(.048,.046,.06)
def aim(o,pos,z=4.91):
 o.location=pos;o.rotation_euler=(V((0,0,z))-V(pos)).to_track_quat('-Z','Y').to_euler()
for pos,power,size,c in [((-6,-8,13),1910,6,(1,.81,.64)),((7,-6,7),849,5,(.69,.83,1)),((3,4,12),1990,4,(1,.69,.41)),((-7,4,7),1250,4,(.56,.76,1))]:
 d=b.data.lights.new('柔光','AREA');d.energy=power;d.shape='DISK';d.size=size;d.color=c;aim(link('柔光',d),pos)
cam=S.camera=link('镜头',b.data.cameras.new('肖像'));cam.data.lens=82
S.render.engine='CYCLES';S.cycles.use_denoising=True
p=b.context.preferences.addons['cycles'].preferences;p.compute_device_type='OPTIX'
for x in p.get_devices_for_type('OPTIX'):x.use=x.type=='OPTIX'
S.cycles.device='GPU';S.view_settings.look='AgX - Medium High Contrast'
def view(deg):
 t=radians(deg);aim(cam,(27*sin(t),-27*cos(t),6.54))
bg.rotation_euler.z=radians(-22);view(-22)
S.render.resolution_x=S.render.resolution_y=1600;S.render.resolution_percentage=100;S.cycles.samples=36
b.ops.file.pack_all();b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('JinChan.blend'))
S.render.resolution_percentage=45;S.cycles.samples=5
for d in [0,-22,153]:
 bg.rotation_euler.z=radians(d);view(d);S.render.filepath=os.path.abspath(f'test{d}.png');b.ops.render.render(write_still=True)
