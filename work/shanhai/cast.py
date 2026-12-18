import bpy as b,os,sys,math,random
from mathutils import Vector as V
from pathlib import Path
from math import sin,cos
def cfg():
 global s,cam,d
 s=b.context.scene;d=b.data
 p=b.context.preferences.addons['cycles'].preferences
 p.compute_device_type='OPTIX'
 for x in p.get_devices_for_type('OPTIX'):x.use=x.type=='OPTIX'
 s.render.engine='CYCLES';s.cycles.device='GPU';s.cycles.samples=5;s.cycles.max_bounces=2;s.cycles.use_adaptive_sampling=False;s.cycles.denoiser='OPTIX';s.cycles.use_denoising=True
 s.render.use_persistent_data=True;s.render.film_transparent=True
 s.render.resolution_percentage=100;s.render.resolution_x=1280;s.render.resolution_y=544;s.render.fps=24
 s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.image_settings.compression=12
 s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
 s.world=d.worlds.new('Twilight');s.world.color=(.19,.26,.35)
 cam=s.camera=obj(d.cameras.new('Dolly'));cam.data.lens=50
def obj(data):
 o=b.data.objects.new(data.name,data);s.collection.objects.link(o);return o
def aim(o,pos,target=(0,0,0)):
 o.location=pos;o.rotation_euler=(V(target)-V(pos)).to_track_quat('-Z','Y').to_euler()
def lamps(L,hot=False):
 for pos,rgb,pw in [((-1.3,-1.4,1.7),(1,.65,.34),63),((1.4,-.5,.7),(.32,.69,1),22),((-.1,1.4,1.1),(1,.32,.05) if hot else (.34,.88,1),180)]:
  l=obj(d.lights.new('Light','AREA'));l.data.energy=pw*L*L;l.data.size=L*.85;l.data.color=rgb;aim(l,V(pos)*L)
def snap(name,n):
 Path(name).mkdir(exist_ok=True)
 s.render.filepath=os.path.abspath(f'{name}/{n:03}.png')
 b.ops.render.render(write_still=True)
def build(name,N):
 b.ops.wm.read_factory_settings(use_empty=True)
 cfg()
 b.ops.import_scene.gltf(filepath=str(Path('../../outputs/Fantasy-Library/models',name+'.glb').resolve()))
 root=d.objects.new('Pivot',None);s.collection.objects.link(root)
 for o in list(s.objects):
  if o.type=='ARMATURE':
   o.animation_data.action=d.actions['walk'];print('walk',o.animation_data.action.frame_range,flush=True)
  if o!=root and o!=cam and not o.parent:o.parent=root
 s.frame_set(1)
 dg=b.context.evaluated_depsgraph_get()
 verts=[o.matrix_world@V(x) for ob in s.objects if ob.type=='MESH' for o in [ob.evaluated_get(dg)] for x in o.bound_box]
 a=V(tuple(map(min,zip(*verts))));z=V(tuple(map(max,zip(*verts))))
 L=max(z-a);root.location=-(a+z)/2
 if name=='Imperial':
  for x,y,h,q in [(1.04,.9,.18,.44),(-1.1,.6,.22,.36),(.83,1.4,-.23,.27),(-.65,1.5,-.26,.3)]:
   for ob in list(s.objects):
    if ob.type=='MESH' and ob.parent:
     o=ob.copy();s.collection.objects.link(o);o.parent=None
     b.context.view_layer.update();m=ob.matrix_world.copy();m.translation=m.translation*q+V((x,y,h))*L;m.col[0]*=q;m.col[1]*=q;m.col[2]*=q;o.matrix_world=m
 lamps(L,name=='Phoenix')
 cam.data.clip_start=.001*L;cam.data.clip_end=100*L
 for n in list(dict.fromkeys([N//2,0,N-1]+list(range(N)))):
  u=n/N
  if name=='StoneGolem':
   r=d.actions['walk'].frame_range;f=r[0]+(r[1]-r[0])*(u*2%1);s.frame_set(int(f),subframe=f%1)
   ang=.64-.55*u;dist=3.38-1.93*u;h=-.56;v=.03+.24*u
  if name=='ChineseDragon':ang=-.45+1.48*u;dist=1.28+2.28*u;h=.63-.85*u;v=.12*(1-u)
  if name=='Phoenix':ang=.65-1.15*u;dist=3.1-1.54*u;h=-.26+.83*u;v=.04*u
  if name=='Imperial':ang=-1.45+2.3*u;dist=3.65-1.96*u;h=.45+.53*sin(4*u);v=.01
  aim(cam,V((dist*sin(ang),-dist*cos(ang),h))*L,V((0,0,v))*L)
  cam.keyframe_insert('location',frame=n+1);cam.keyframe_insert('rotation_euler',frame=n+1)
  if n==N-1 and n>0:pass
  snap(name,n)
  if n==N-2:s.frame_end=N;b.ops.wm.save_as_mainfile(filepath=os.path.abspath(name+'.blend'))
if __name__=='__main__':
 for name in sys.argv[sys.argv.index('--')+1:]:build(name,{'Imperial':144,'StoneGolem':168,'ChineseDragon':168,'Phoenix':168}[name])
