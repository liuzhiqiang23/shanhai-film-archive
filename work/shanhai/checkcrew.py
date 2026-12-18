import bpy as b
s=b.context.scene
for o in s.objects:
 if o.type=='MESH' and (o.parent or 'Body' in o.name):print(o.name,o.hide_render,tuple(round(x,3) for x in o.dimensions),[m.name for m in o.data.materials])
r=b.data.objects['Rig']
for f in [1,13]:
 s.frame_set(f)
 for bo in r.pose.bones:
  if bo.name.split(':')[-1] in ['Head','Hips','Neck','LeftArm','LeftHand','LeftForeArm','Spine','Spine1','Spine2','LeftUpLeg','LeftLeg','LeftFoot','LeftEye','LeftToeBase']:
   print(bo.name,*(list(round(x,3) for x in r.matrix_world@p) for p in (bo.head,bo.tail)))
 print('frame',f,r.scale)

