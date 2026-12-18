import bpy as b,numpy as np,gzip,json
dg=b.context.evaluated_depsgraph_get()
data={}
for o in b.context.scene.objects:
 if o.type not in ('MESH','CURVE','FONT') or o.name in ('Plane','无缝背景'):continue
 e=o.evaluated_get(dg);m=e.to_mesh();m.transform(e.matrix_world);m.calc_loop_triangles()
 v=np.empty(len(m.vertices)*3,'f');m.vertices.foreach_get('co',v)
 f=np.empty(len(m.loop_triangles)*3,'i');m.loop_triangles.foreach_get('vertices',f)
 a=o.active_material.name.split(' ')[0]
 data.setdefault(a,[]).append((v.reshape(-1,3),f))
 e.to_mesh_clear()
meta=[]
with gzip.open('model.gz','wb',compresslevel=4) as out:
 for a,pairs in data.items():
  v=np.vstack([v for v,f in pairs])[:,[0,2,1]];v[:,2]*=-1
  print(a,len(v),v.min(0),v.max(0))
  inds=[];i=0
  for pos,f in pairs:inds.append(f+i);i+=len(pos)
  f=np.concatenate(inds);meta.append([a,len(v),len(f)])
  out.write((v*3000).round().astype('<i2').tobytes());out.write(np.diff(f,prepend=0).astype('<i4').tobytes())
json.dump(meta,open('meta.json','w'))
