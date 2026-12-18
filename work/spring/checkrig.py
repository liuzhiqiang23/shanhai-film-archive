import bpy
s=bpy.context.scene
actors=[x for x in s.objects if x.type=='ARMATURE']
print([o.name for o in actors])
print([a.name for a in bpy.data.actions])
print(len(actors),sum(len(o.data.vertices) for o in s.objects if o.type=='MESH'))
assert len(actors)==5 and len(bpy.data.actions)==9
def pose(i):
    s.frame_set(i)
    return [tuple(o.pose.bones['Head'].head) for o in actors]
assert all(p!=q for p,q in zip(pose(1),pose(51)))
print('animated heads ok')
