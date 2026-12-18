import bpy as b,numpy as np,math,os,sys,json
from mathutils import Vector as V,Matrix as M
from math import sin,cos,pi,exp
from pathlib import Path
s=b.context.scene;d=b.data;b.context.preferences.filepaths.save_version=0
o=next(i for i in s.objects if i.type=='MESH')
print(o.matrix_world,flush=True)
o.shape_key_clear();o.parent=None;o.matrix_world=M.Identity(4)
for i in list(s.objects):
 if i!=o:d.objects.remove(i,do_unlink=True)
R=np.load('../shanhai/assets/spinelink.npy')
legs=np.load('legs.npy')
names=['Skull']+['Spine.%02d'%j for j in range(1,32)]+[part+'.'+side+'.'+segment for side in ['R','L'] for part in ['Fore','Hind'] for segment in ['Upper','Paw']]
parents=[-1]+list(range(31))+[7,32,21,34,7,36,21,38]
b.ops.object.armature_add(enter_editmode=True)
arm=b.context.object;arm.name='Azure • River of Heaven';arm.show_in_front=True;arm.data.display_type='STICK'
ed=arm.data.edit_bones;ed.remove(ed[0])
for i,n in enumerate(names):
 a=ed.new(n)
 if i<32:a.head=R[i];a.tail=R[i+1]
 else:a.head,a.tail=legs[(i-32)//2,i%2:i%2+2]
 if i:a.parent=ed[names[parents[i]]];a.use_connect=i<32 or i%2==1
b.ops.object.mode_set(mode='OBJECT')
o.vertex_groups.clear()
W=np.load('weights.npy')
assert len(W)==len(o.data.vertices)
for j,n in enumerate(names):
 vg=o.vertex_groups.new(name=n)
 w=np.rint(W[:,j]*512).astype(int)
 for val in np.unique(w):
  if val:vg.add(np.flatnonzero(w==val).tolist(),float(val)/512,'REPLACE')
mod=o.modifiers.new('Spine • arc length','ARMATURE');mod.object=arm;mod.use_deform_preserve_volume=True
o.parent=arm
pb=[arm.pose.bones[n] for n in names]
B=[a.bone.matrix_local.to_3x3() for a in pb]
def rot(a,ax):return M.Rotation(float(a),3,ax)
def aim(cam,eye,tar,tilt=0):
 cam.location=eye;cam.rotation_mode='QUATERNION';cam.rotation_quaternion=(V(tar)-V(eye)).to_track_quat('-Z','Y')@rot(tilt,'Z').to_quaternion()
def lamp(pos,power,col,size):
 b.ops.object.light_add(type='AREA');a=b.context.object;a.data.shape='DISK';a.data.size=size;a.data.energy=power;a.data.color=col
 aim(a,pos,(0,0,0));return a
lights=[lamp((-1.7,1.35,1.05),295,(1,.60,.25),.95),lamp((.9,-1.4,1.36),43,(1,.845,.64),1.5),lamp((.68,-.12,-1.05),18,(.22,.6,1.),1.8)]
b.ops.object.camera_add();cam=s.camera=b.context.object;cam.data.lens=46;cam.data.clip_start=.01;cam.data.dof.use_dof=False
s.world.color=(.20,.32,.44);s.render.fps=24;s.frame_end=288
s.render.resolution_x=1920;s.render.resolution_y=816
s.cycles.samples=6;s.cycles.max_bounces=3;s.cycles.use_denoising=True;s.cycles.denoiser='OPTIX';s.cycles.device='GPU'
s.render.use_persistent_data=True;s.render.film_transparent=True;s.view_settings.exposure=-.28
def gauss(t,x,w):return exp(-((t-x)/w)**2)
def course(t):return .70*sin(1.56*t-.55)+.17*sin(.86*t+1.4)
def alt(t):return .14*cos(1.39*t+.4)+.13*sin(.63*t-.9)+.11
def pos(t):return V((-.265*cos(1.56*t-.55)-.108*cos(.86*t+1.4),-.52*t,alt(t)))
def animate(f):
 t=f/24.;h=pos(t);r=[];joints=[h]
 for i in range(32):
  u=i/32;v=t-i*.084;dy,dz=(R[i+1]-R[i])[1:];rest=math.atan2(dz,dy)
  phase=v*1.56-.55
  yaw=course(v)*(.84+.55*u)+.12*sin(phase*1.72+.14)*u
  bank=-.30*cos(phase)+.08*sin(v*2.31)
  pitch=.30*sin(1.39*v+.4)-.125*cos(.63*v-.9)+.19*sin(phase+.82)+.11*sin(2.7*v)*u
  flex=.25+.42*exp(-i*.36)+.03*u
  delta=pitch*(.56 if i==0 else 1)-rest*(1-flex)
  if i==0:delta=.035+.12*sin(t*1.39+.1)
  r.append(rot(yaw,'Z')@rot(bank,'Y')@rot(delta,'X'))
  joints.append(joints[-1]+r[-1]@V(R[i+1]-R[i]))
 for k in range(4):
  side=1 if k>=2 else -1;hind=k%2
  cycle=t*1.64+side*1.28-hind*1.84
  r.append(r[parents[32+k*2]]@rot(-.14+.17*cos(cycle),'X')@rot(.11*side*sin(cycle),'Y'))
  r.append(r[-1]@rot(.21*sin(cycle-.7),'X')@rot(side*.13*cos(cycle),'Z'))
 for i,a in enumerate(pb):
  rr=r[i] if not i else r[parents[i]].transposed()@r[i]
  q=(B[i].transposed()@rr@B[i]).to_quaternion()
  if q.dot(a.rotation_quaternion)<0:q.negate()
  a.rotation_quaternion=q;a.keyframe_insert('rotation_quaternion',frame=f+1)
 pb[0].location=B[0].transposed()@(h-V(R[0]));pb[0].keyframe_insert('location',frame=f+1)
 for l,offset in zip(lights,[(-1.7,1.35,1.05),(.9,-1.4,1.36),(.68,-.12,-1.05)]):
  l.location=h+V(offset)+V((0,.39,-.09));l.keyframe_insert('location',frame=f+1)
 j=np.array(joints)
 close=gauss(t,6.65,1.91)
 focus=V(j.mean(0))*.68+h*.32+V((0,.155,-.045))
 focus=focus.lerp(h+V((0,.056,.006)),close*.96)
 a=1.46-1.06*gauss(t,6.35,2.14)-.29*cos(t*.60+.13)
 el=.026+.69*gauss(t,2.85,1.52)-.055*close+.33*gauss(t,9.7,1.34)-.055*cos(t*.96)
 dist=3.84-.67*sin(pi*t/12)-1.38*close+.53*gauss(t,4.23,.81)+.16*gauss(t,2.48,.84)+.24*gauss(t,9.9,1.3)
 eye=focus+dist*V((cos(el)*sin(a),-cos(el)*cos(a),sin(el)))
 aim(cam,eye,focus,.05*sin(t*1.13))
 for key in ['location','rotation_quaternion']:cam.keyframe_insert(key,frame=f+1)
 return [list(eye),list(focus),list(cam.rotation_quaternion@V((1,0,0))),list(cam.rotation_quaternion@V((0,1,0))),list(h),list(joints[12]),list(joints[23])]
data=[animate(f) for f in range(288)]
np.save('cam.npy',data)
s.frame_set(1);s.render.image_settings.color_mode='RGBA';s.render.image_settings.file_format='PNG';s.render.image_settings.compression=5
s.render.resolution_percentage=100
b.context.view_layer.update()
b.ops.file.pack_all()
b.ops.wm.save_as_mainfile(filepath=str(Path('AzureFlight.blend').resolve()))
print('RIG OK',len(pb),s.frame_end,flush=True)
exec(Path('frames.py').read_text(encoding='utf-8-sig'))


