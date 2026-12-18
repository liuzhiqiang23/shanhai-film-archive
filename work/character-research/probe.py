import bpy as b
from mathutils import Vector
s=b.context.scene
r=b.data.objects['Rig']
print([(x.name,tuple(round(i,2) for i in x.head)) for x in r.pose.bones if 'foot' in x.name.lower() or 'toe' in x.name.lower() or 'head' in x.name.lower()])
for f in range(0,30,4):
 s.frame_set(f)
 print(f,[(o.name,tuple(round(i,3) for i in o.matrix_world @ Vector(o.bound_box[0])),tuple(round(i,3) for i in o.matrix_world @ Vector(o.bound_box[6]))) for o in (b.data.objects['Body'],b.data.objects['Outfit_original'])])
print([(o.name,o.scale[:]) for o in b.data.objects if o.visible_get()])
p=b.context.preferences.addons['cycles'].preferences
print(p.get_devices_for_type('OPTIX')[:])
for t in [0,1,7,14.4,22,27,28.799]:
 s.frame_set(int(t),subframe=t-int(t))
 print(t,[tuple(round(i,4) for i in r.matrix_world@r.pose.bones['mixamorig:'+n].head) for n in ['Hips','Head','LeftFoot','RightFoot']])
for a in ['Body','Hair','Skin_original','Outfit_original']:
 o=b.data.objects[a];print(a,[(n.type,n.name) for n in o.active_material.node_tree.nodes])
