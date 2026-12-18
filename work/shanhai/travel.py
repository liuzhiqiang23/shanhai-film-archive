import sys,os;sys.path.insert(0,os.getcwd())
from cast import *
import cast
from mathutils import Quaternion
import numpy as np
cfg()
s,cam,d=cast.s,cast.cam,cast.d
rig=d.objects['Rig']
def pos(key):return rig.matrix_world@rig.pose.bones['mixamorig:'+key].head
def area(x,c,p,r):
 o=obj(d.lights.new('key','AREA'));o.data.energy=p;o.data.size=r;o.data.color=c;aim(o,x,(0,0,1.5));return o
if 'face' in sys.argv:
 rig.animation_data.action=d.actions['Idle'];s.frame_set(1)
 bones=[rig.pose.bones['mixamorig:'+x] for x in ('Head','Neck')]
 base=[x.rotation_quaternion.copy() for x in bones]
 rig.animation_data_clear()
 b.context.view_layer.update()
 focus=pos('LeftEye').lerp(pos('RightEye'),.5)
 print('eye',focus,flush=True)
 s.cycles.samples=12
 s.world.color=(.08,.12,.19)
 area((-1.2,-1.4,2.4),(1,.68,.4),104,1.3)
 area((.75,.55,2.1),(.29,.74,1),145,.8)
 fill=area((.28,-.58,1.27),(.36,1,.88),4,.42)
 cam.data.lens=78
 cam.data.dof.use_dof=True;cam.data.dof.aperture_fstop=4
 def pulse(t,c,w):return math.exp(-((t-c)/w)**2)
 for n in range(120):
  t=n/24;u=t/5;f=n+1;v=t-1
  def g(c,w):return pulse(v,c,w)
  blink=pulse(t,.64,.073)+pulse(t,2.63,.086)+.78*pulse(t,4.25,.07)
  ease=.5-.5*cos(math.pi*min(1,max(0,(t-.4)/2.4)))
  for bone,q,wt in zip(bones,base,[.67,.33]):
   bone.rotation_quaternion=q@Quaternion((1,0,0),wt*(.136-.19*ease+.053*g(.53,.27)+.046*g(1.45,.21)))@Quaternion((0,1,0),wt*(-.14+.084*ease))
   bone.keyframe_insert('rotation_quaternion',frame=f)
  jaw=np.interp(v,[.21,.26,.322,.38,.52,.73,.83,.92,1.01,1.11,1.17,1.26,1.32,1.45,1.58],[0,0,.52,.39,0,0,.21,.08,.4,.21,.08,.47,.32,.17,0])
  for o in s.objects:
   if o.type!='MESH' or o.hide_render or not o.data.shape_keys:continue
   keys=o.data.shape_keys.key_blocks
   def setk(k,val):
    keys[k].value=float(min(1,max(0,val)));keys[k].keyframe_insert('value',frame=f)
   setk('jawOpen',jaw);setk('mouthPucker',.53*g(.804,.093)+.24*g(1.092,.062))
   setk('mouthFunnel',.3*g(.86,.115));setk('mouthClose',.75*g(.218,.05));setk('browInnerUp',.18+.33*g(.4,.61)+.09*ease)
   for side,j in [('Left',1),('Right',.88)]:
    setk('eyeBlink'+side,blink);setk('eyeLookDown'+side,.3*(1-ease));setk('eyeSquint'+side,.09+.12*ease)
    setk('mouthSmile'+side,j*(.19*ease+.085*g(1.24,.1)))
    setk('mouthPress'+side,.49*g(.215,.065));setk('mouthStretch'+side,.29*g(1.17,.071))
    setk('mouthLowerDown'+side,.27*jaw);setk('cheekSquint'+side,.13*ease*j)
  fill.data.energy=3+12*u*u;fill.data.keyframe_insert('energy',frame=f)
  aim(cam,focus+V((-.42+.31*u,-1.65+.39*u,.02)),focus+V((.049,-.01,-.046)))
  cam.data.dof.focus_distance=(cam.location-focus).length
  cam.data.dof.keyframe_insert('focus_distance',frame=f)
  cam.keyframe_insert('location',frame=f);cam.keyframe_insert('rotation_euler',frame=f)
 s.frame_start=1;s.frame_end=120;s.frame_set(32)
 b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Lin.blend'))
 for n in list(dict.fromkeys([32,54,0,119]+list(range(120)))):
  s.frame_set(n+1);snap('face',n)
else:
 random.seed(6)
 def slab(x,y,z,w,l,h,col):
  b.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=b.context.object;o.dimensions=(w,l,h);b.ops.object.transform_apply(location=False,rotation=False,scale=True)
  bevel=o.modifiers.new('edge','BEVEL');bevel.width=.012;bevel.segments=2
  m=d.materials.new('Basalt');m.diffuse_color=(*col,1);m.roughness=.35;o.data.materials.append(m)
 for j in range(-14,8):
  for i in range(-2,3):
   a=random.uniform(.064,.107);slab(i,j,-.089,.994,.994,.15,(a*.68,a*.78,a))
  if j%3==0:
   for sign in (1,):
    for w,h,z in [(.42,6,3),(.77,.24,.12),(.62,.15,.32)]:slab(sign*2.2,j,z,w,w,h,(.06,.075,.095))
 for j in [-6,-3,0,3]:
  area((3,j,3),(1,.54,.24),550,2)
 area((-3,-3,3),(.23,.56,1),450,4)
 s.world.color=(.088,.146,.22)
 for n in list(dict.fromkeys([24,100]+list(range(144)))):
  t=n/28.8;f=t%1*28.8;s.frame_set(int(f),subframe=f%1)
  rig.location=V((-.0564,-1.2127,0))*int(t)
  loc=V((.0564,1.2127,0))*(1-t)
  if n<72:aim(cam,loc+V((-1.13+n*.009,6.65-.006*n,1.39)),loc+V((.06,0,.92)))
  else:aim(cam,loc+V((-3.42+.009*(n-72),-.12-.013*(n-72),1.43)),loc+V((0,-.23,1.38)))
  if n==0:b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Path.blend'))
  snap('travel',n)



