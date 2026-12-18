import bpy as b, numpy as np,os,sys
from mathutils import Vector as V
from math import sin,cos,exp
from pathlib import Path
s=b.context.scene;d=b.data;cam=s.camera;rig=d.objects['Rig']
p=b.context.preferences.addons['cycles'].preferences;p.compute_device_type='OPTIX'
for x in p.get_devices_for_type('OPTIX'):x.use=x.type=='OPTIX'
s.cycles.device='GPU';s.render.use_persistent_data=True;s.cycles.samples=8;s.render.resolution_x=1536;s.render.resolution_y=652
s.render.image_settings.compression=8
Path('acting4').mkdir(exist_ok=True)
def point(o,a,t):o.location=a;o.rotation_euler=(V(t)-V(a)).to_track_quat('-Z','Y').to_euler()
def pos(k):return rig.matrix_world@rig.pose.bones['mixamorig:'+k].head
mm=np.load('mouth4.npy')
for o in s.objects:
 if o.type=='MESH' and o.data.shape_keys and o.name=='Body':print('KEYS',list(o.data.shape_keys.key_blocks.keys()),flush=True)
 if o.type=='LIGHT' and o.name=='key':o.data.animation_data_clear()
for name in ['Hair','Body']:
 obj=d.objects[name];bs=next(x for x in obj.data.materials[0].node_tree.nodes if x.type=='BSDF_PRINCIPLED')
 if name=='Body':
  bs.inputs['Specular IOR Level'].default_value=.29
  nodes=obj.data.materials[0].node_tree;hue=nodes.nodes.new('ShaderNodeHueSaturation');hue.inputs['Saturation'].default_value=1.27
  if bs.inputs[0].is_linked:nodes.links.new(bs.inputs[0].links[0].from_socket,hue.inputs['Color']);nodes.links.new(hue.outputs[0],bs.inputs[0])
 else:bs.inputs['Specular IOR Level'].default_value=.19
angles=[(35,40,-1.02,-1.18,.098,.09),(94,98,.65,-1.6,.01,-.11),(118,123,-.76,-1.11,.23,.084),(168,173,-1.32,-.87,-.07,.092)]
frames=[(j,t) for j,(a,z,*_) in enumerate(angles) for t in range(a*24,z*24)]
for j,t in [(0,878),(1,2309),(2,2886),(3,4070)]+frames:
 path=Path(f'acting4/{t:04d}.png')
 if path.exists():continue
 a,z,x,y,h,side=angles[j];u=(t/24-a)/(z-a);s.frame_set(1+int([32+59*u,58+97*u,128-107*u,84+79*u][j]))
 s.view_settings.exposure=[-1.57,-1.32,-1.36,-1.42][j]
 d.objects['key'].data.color=[(1,.48,.18),(.29,.75,1),(.39,.84,1),(.81,.86,1)][j]
 v,q=np.average(mm[t-1:t+2],axis=0,weights=[.18,.55,.27]);v=float(v);q=float(q)
 for o in s.objects:
  if o.type=='MESH' and o.data.shape_keys and not o.hide_render:
   keys=o.data.shape_keys.key_blocks
   def setk(key,val):
    if key in keys:keys[key].value=float(val)
   setk('jawOpen',v*(.23+.23*q));setk('mouthFunnel',v*q**2*.38);setk('mouthPucker',v*q*.14);setk('mouthClose',.063*(1-v))
   setk('browInnerUp',.38 if j==2 else .15+.12*v)
   for k in ['Left','Right']:
    for f,g in [('eyeBlink',exp(-((u-[.62,.26,.16,.68][j])/.023)**2)),('eyeLookUp',.03+(.36*u if j!=2 else .03)),('eyeLookDown',.31*u if j==2 else 0),('eyeSquint',.13+.12*sin(u*4)),('mouthStretch',.23*(1-q)*v),('mouthLowerDown',.18*v),('browDown',.26 if j==3 else .04),('browOuterUp',.14*v)]:setk(f+k,g)
 head=pos('Head');focus=head+V((0,-.028,.052))
 point(cam,head+V((x+.15*u,y+.11*u,h+.03*sin(4*u))),focus+V((side,0.,-.012)))
 cam.data.dof.focus_distance=(cam.location-focus).length-.049;cam.data.dof.aperture_fstop=5.6
 b.context.view_layer.update();s.render.filepath=os.path.abspath(path);b.ops.render.render(write_still=True)
