import bpy as b,numpy as np
from pathlib import Path
b.ops.wm.read_factory_settings(use_empty=True)
b.ops.import_scene.gltf(filepath=str(Path('../../outputs/Fantasy-Library/models/StoneGolem.glb').resolve()))
o=next(x for x in b.context.scene.objects if x.type=='MESH');rig=next(x for x in b.context.scene.objects if x.type=='ARMATURE')
v=np.array([o.matrix_world@x.co for x in o.data.vertices])
c=(v.min(0)+v.max(0))/2;d=np.ptp(v,axis=0).max()
for i,a in enumerate(o.vertex_groups):print(i,a.name, np.round((np.array(rig.matrix_world@rig.data.bones[a.name].head_local)-c)/d,4))
w=np.zeros((len(v),len(o.vertex_groups)),np.float32)
for x in o.data.vertices:
 for g in x.groups:w[x.index,g.group]=g.weight
np.save('assets/Gbone.npy',w)
