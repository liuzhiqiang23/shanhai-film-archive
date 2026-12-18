import bpy as b
s=b.context.scene
d=b.data
rig=d.objects['Rig']
for o in s.objects:
 if o.type=='LIGHT':print('LIGHT',o.name,tuple(o.location),o.data.energy,tuple(o.data.color),o.data.type,o.data.size if o.data.type=='AREA' else 0)
 if o.type=='MESH' and o.data.shape_keys and not o.hide_render:print('MESH',o.name,len(o.data.vertices),len(o.data.shape_keys.key_blocks),o.data.shape_keys.animation_data)
print('WORLD',s.world.use_nodes,s.world.color,s.view_settings.view_transform,s.camera.data.lens)
for k in (1,36,67,92,126,150):
 s.frame_set(k)
 for n in ('Head','Neck'):
  p=rig.pose.bones['mixamorig:'+n];print(k,n,p.rotation_mode,p.rotation_quaternion,p.matrix.to_euler(),rig.matrix_world@p.head,rig.matrix_world@p.tail)
print('MATS',[(o.name,[a.name for a in o.data.materials]) for o in s.objects if o.type=='MESH' and not o.hide_render and not o.parent or o.name=='Body'])

