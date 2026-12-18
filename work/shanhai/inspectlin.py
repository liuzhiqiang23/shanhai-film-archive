import bpy as b
s=b.context.scene
for o in s.objects:
 if o.type=='MESH':print('piece',o.name, len(o.data.vertices),[m.name for m in o.data.materials],o.hide_render)
 if o.type=='LIGHT':print('light',o.name, o.location, o.data.energy)
for m in b.data.materials:
 if m.use_nodes:
  print(m.name,[(n.name, n.image.name if n.type=='TEX_IMAGE' and n.image else '') for n in m.node_tree.nodes][:12])
