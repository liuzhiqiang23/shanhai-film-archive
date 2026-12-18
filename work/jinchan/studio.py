import bpy as b,os
from math import *
from mathutils import Vector as V
S=b.context.scene
for a in b.data.materials:
 if not a.use_nodes:continue
 t=a.node_tree;p=t.nodes.get('Principled BSDF')
 if not p:continue
 a.diffuse_color=p.inputs['Base Color'].default_value
 if not a.name.startswith(('桑','靛','麻')):continue
 p.inputs['Sheen Weight'].default_value=.19
 L=t.links.new;new=t.nodes.new
 bump=next(q for q in t.nodes if q.type=='BUMP')
 co=next(q for q in t.nodes if q.type=='TEX_COORD')
 m=new('ShaderNodeMath');m.operation='MULTIPLY';m.location=(-460,-920)
 for i in range(2):
  w=new('ShaderNodeTexWave');w.bands_direction='XZ'[i];w.inputs['Scale'].default_value=17;w.inputs['Distortion'].default_value=1.55;w.location=(-890,-550-500*i);L(co.outputs['Object'],w.inputs[0]);L(w.outputs[0],m.inputs[i])
 L(m.outputs[0],bump.inputs['Height']);bump.inputs['Distance'].default_value=.009
for area in b.context.screen.areas:
 if area.type=='VIEW_3D':
  v=area.spaces.active;v.region_3d.view_location=(0,0,4.9);v.region_3d.view_distance=16;v.region_3d.view_rotation=S.camera.rotation_euler.to_quaternion();v.shading.color_type='MATERIAL';v.overlay.show_overlays=False
b.ops.object.select_all(action='DESELECT')
print('VERTICES',sum(len(o.data.vertices) for o in S.objects if o.type=='MESH'),len(S.objects),flush=True)
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('JinChan.blend'))
p=b.context.preferences.addons['cycles'].preferences;p.compute_device_type='OPTIX'
for x in p.get_devices_for_type('OPTIX'):x.use=x.type=='OPTIX'
S.cycles.device='GPU';S.cycles.samples=22;S.render.use_persistent_data=True
for d,name in [(-22,'JinChan'),(0,'Front'),(153,'Back'),(27,'Clay')]:
 if name=='Clay':
  a=b.data.materials.new('陶泥');a.diffuse_color=(.37,.34,.31,1)
  for o in S.objects:
   if o.name!='无缝背景' and o.name!='Plane' and o.material_slots:o.material_slots[0].material=a
 t=radians(d);b.data.objects['无缝背景'].rotation_euler.z=t
 cam=S.camera;cam.location=(27*sin(t),-27*cos(t),6.54);cam.rotation_euler=(V((0,0,4.91))-cam.location).to_track_quat('-Z','Y').to_euler()
 S.render.filepath=os.path.abspath(name+'.png');b.ops.render.render(write_still=True)
