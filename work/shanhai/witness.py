import bpy as b,os,sys,math
from mathutils import Vector as V
s=b.context.scene;d=b.data
p=b.context.preferences.addons['cycles'].preferences;p.compute_device_type='OPTIX'
for a in p.get_devices_for_type('OPTIX'):a.use=a.type=='OPTIX'
s.render.use_persistent_data=True;s.cycles.device='GPU';s.cycles.samples=6
s.render.resolution_x=1280;s.render.resolution_y=544
s.world.color=(.012,.021,.037)
cam=s.camera;cam.animation_data_clear();cam.data.animation_data_clear();cam.data.lens=58
for o in s.objects:
 if o.type=='LIGHT':
  o.data.animation_data_clear();o.data.energy=2
 if o.type=='MESH' and o.data.shape_keys:
  o.data.shape_keys.animation_data_clear()
  for k in o.data.shape_keys.key_blocks:k.value=0
rig=d.objects['Rig']
def pos(k):return rig.matrix_world@rig.pose.bones['mixamorig:'+k].head
for z in ['Head','Neck','Hips']:print(z,pos(z),flush=True)
h=pos('Head');rig.animation_data_clear()
bones=[rig.pose.bones['mixamorig:'+x] for x in ['Head','Neck']]
for k in bones:k.rotation_mode='XYZ'
key=d.objects['key'];key.location=h+V((-.8,-.7,.37));key.rotation_euler=(h-key.location).to_track_quat('-Z','Y').to_euler();key.data.size=.66;key.data.energy=49
for n in range(336):
 j=n//168;u=n%168/167
 for i,o in enumerate(bones):
  o.rotation_euler.x=(-.22*u+.025*math.sin(9*u))*(1.-i*.55)
  o.rotation_euler.z=(.19*math.sin(5*u)-.24+(.51*u if j else 0))*(1.-i*.55)
  o.keyframe_insert('rotation_euler',frame=n+1)
 key.data.color=(.3,.71,1.) if not j else (1.,.42,.089);key.data.keyframe_insert('color',frame=n+1)
 dist=(4.1-u*.94) if not j else (2.35+u*2.2)
 focus=h+V((0,0,-.29 if not j else -.05))
 cam.location=focus+V((dist*(.19+.17*u),dist,.041+u*.19))
 target=focus+V((dist*(-.176 if j else .17),0,.016))
 cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.dof.focus_distance=dist+.06
 cam.data.keyframe_insert('dof.focus_distance',frame=n+1)
 for k in ('location','rotation_euler'):cam.keyframe_insert(k,frame=n+1)
s.frame_end=336;b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Witness.blend'))
for n in dict.fromkeys([0,110,180,310]+list(range(336))):
 s.frame_set(n+1);s.render.filepath=os.path.abspath('witness/%03d.png'%n);b.ops.render.render(write_still=True)
