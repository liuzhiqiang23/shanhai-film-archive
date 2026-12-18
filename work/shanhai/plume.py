import bpy as b,os,sys,math,numpy as np
from pathlib import Path
from mathutils import Vector as V
from math import sin,cos,pi
def turn(p,center,angle,i,j):
 x=p[:,i]-center[0];y=p[:,j]-center[1]
 p[:,i]=center[0]+np.cos(angle)*x-np.sin(angle)*y;p[:,j]=center[1]+np.sin(angle)*x+np.cos(angle)*y
def ease(p):q=np.clip(p,0,1);return q*q*(3-2*q)
for name in ['Phoenix']:
 b.ops.wm.read_factory_settings(use_empty=True)
 s=b.context.scene;d=b.data
 p=b.context.preferences.addons['cycles'].preferences;p.compute_device_type='OPTIX'
 for x in p.get_devices_for_type('OPTIX'):x.use=x.type=='OPTIX'
 s.render.engine='CYCLES';s.cycles.device='GPU';s.cycles.samples=7;s.cycles.max_bounces=3;s.cycles.use_adaptive_sampling=False;s.cycles.denoiser='OPTIX';s.cycles.use_denoising=True
 s.render.use_persistent_data=True;s.render.film_transparent=True
 s.render.resolution_percentage=100;s.render.resolution_x=1920;s.render.resolution_y=816;s.render.fps=24
 s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.image_settings.compression=8
 s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
 s.world=d.worlds.new('Twilight');s.world.color=(.16,.21,.26)
 b.ops.import_scene.gltf(filepath=str(Path('../../outputs/Fantasy-Library/models',name+'.glb').resolve()))
 o=next(x for x in s.objects if x.type=='MESH');pp=np.load('assets/'+name+'.npy');o.data.vertices.foreach_set('co',pp.ravel());o.data.update()
 dragon=name=='ChineseDragon'
 o.shape_key_add(name='Rest')
 X,Y,Z=pp.T
 def shape(label,P,fun):
  k=o.shape_key_add(name=label);k.data.foreach_set('co',P.ravel());k.slider_min=-1;k.slider_max=1
  for f in range(0,242,3):
   k.value=fun(f/24);k.keyframe_insert('value',frame=f+1)
 if dragon:
  w=ease((Z+.065)/.19)*ease((.015-Y)/.20)
  q=pp.copy();turn(q,(0,-.20),w*.36,0,1);shape('Listen',q,lambda t:.53*sin(.81*t-.8))
  q=pp.copy();turn(q,(-.23,.026),w*.29,1,2);shape('Nod',q,lambda t:.44*cos(1.44*t)+.15*sin(3*t))
  q=pp.copy();q[:,0]+=.071*ease((Y-.05)/.36);shape('Tail',q,lambda t:sin(1.5*t))
 else:
  for sign in [-1,1]:
   w=np.load('assets/Phoenix-bind.npy')[:,0]*(X*sign>0)
   q=pp.copy();turn(q,(sign*.08,.012),-.48*sign*w,0,2);turn(q,(sign*.08,.01),sign*.18*w,0,1)
   shape('Wing'+str(sign),q,lambda t:.42+.48*sin(1.28*t+.12*sign))
  w=np.load('assets/Phoenix-bind.npy')[:,1]
  q=pp.copy();turn(q,(-.12,.1),.19*w,1,2);shape('Crown',q,lambda t:.56*sin(1.7*t))
 def aim(o,a,t):
  o.location=a;o.rotation_euler=(V(t)-V(a)).to_track_quat('-Z','Y').to_euler()
 for pos,c,pow,sz in [((.69,-1,.88),(1,.78,.50),23,.73),((-.75,-.38,.27),(.32,.66,1),9,.68),((-.5,.42,.85),(.34,.88,1) if dragon else (1,.28,.035),65,.43),((.37,.55,-.08),(1,.51,.17),34,.38)]:
  b.ops.object.light_add(type='AREA');l=b.context.object;l.data.energy=pow;l.data.size=sz;l.data.color=c;aim(l,pos,(0,-.2,.12))
 b.ops.object.camera_add();cam=s.camera=b.context.object;cam.data.lens=58;cam.data.clip_start=.005;cam.data.dof.use_dof=True;cam.data.dof.aperture_fstop=12
 for i in range(240):
  u=i/239
  if dragon:
   a=.97-1.6*u;focus=V((.036*sin(.81*i/24-.8),-.31,.12-.013*cos(1.44*i/24)));r=1.39-.64*sin(u*pi*.85)
  else:
   a=-.62+1.57*u;focus=V((-.055,-.145,.246-.065*u));r=.93+1.65*u**1.4
  aim(cam,focus+V((r*sin(a),-r*cos(a),r*(.19-.34*u))),focus)
  cam.data.dof.focus_distance=r-.056
  cam.data.keyframe_insert('dof.focus_distance',frame=i+1)
  for k in ['location','rotation_euler']:cam.keyframe_insert(k,frame=i+1)
 s.frame_end=240;s.frame_set(1)
 b.ops.wm.save_as_mainfile(filepath=os.path.abspath(name+'-V2.blend'))
 for n in dict.fromkeys([0,105,239]+list(range(240))):
  s.frame_set(n+1);s.render.filepath=os.path.abspath('v2hero'+name+f'/{n:03}.png');b.ops.render.render(write_still=True)


