import bpy
for o in bpy.context.scene.objects:
 if not o.hide_render:print(o.name,o.type, (list(o.data.shape_keys.key_blocks.keys()) if o.type=='MESH' and o.data.shape_keys else '-'))
