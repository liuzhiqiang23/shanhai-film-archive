import bpy as b,os,sys,numpy as np
from pathlib import Path
P=Path('assets');P.mkdir(exist_ok=True)
for name in ['ChineseDragon','Phoenix','StoneGolem','Imperial']:
 b.ops.wm.read_factory_settings(use_empty=True)
 b.ops.import_scene.gltf(filepath=str(Path('../../outputs/Fantasy-Library/models',name+'.glb').resolve()))
 o=next(x for x in b.context.scene.objects if x.type=='MESH')
 me=o.data
 print(name, o.matrix_world)
 def arr(seq,k,d,typ='f'):
  a=np.empty(len(seq)*d,typ);seq.foreach_get(k,a);return a.reshape(-1,d)
 pos=arr(me.vertices,'co',3);no=arr(me.vertices,'normal',3)
 mx=np.array(o.matrix_world,dtype='f')[:3,:3];pos=pos@mx.T;no=no@mx.T
 pos-=(pos.min(0)+pos.max(0))*.5;pos/=max(np.ptp(pos,axis=0));no/=np.maximum(1e-8,np.linalg.norm(no,axis=1,keepdims=True))
 print(pos.min(0),pos.max(0))
 ii=arr(me.loops,'vertex_index',1,'i').ravel()
 uv=arr(me.uv_layers.active.data,'uv',2)
 print(len(ii),len(pos),len(uv))
 vt=np.hstack((pos[ii],no[ii],uv))
 vt.tofile(P/(name+'.bin'))
 np.save(P/(name+'.npy'),pos)
 for i,n in enumerate([n for n in o.data.materials[0].node_tree.nodes if n.type=='TEX_IMAGE']):
  im=n.image;print('im',i,im.name,im.size[:],im.colorspace_settings.name)
  if im.packed_file:(P/(name+str(i)+'.png')).write_bytes(im.packed_file.data)
 
