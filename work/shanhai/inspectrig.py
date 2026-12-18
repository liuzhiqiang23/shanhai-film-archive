import bpy as b
r=b.data.objects['Rig']
print([a.name for a in b.data.actions])
print([(x.name,tuple(r.matrix_world@x.head)) for x in r.pose.bones if any(y in x.name for y in ['Head','Eye','Neck'])])
