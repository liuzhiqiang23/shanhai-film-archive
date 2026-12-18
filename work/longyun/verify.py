from pathlib import Path
import importlib.util,sys,json,bpy
p=Path('../film-lab/.venv/Lib/site-packages/blender_mcp/bundled/addon.py').resolve()
spec=importlib.util.spec_from_file_location("labaddon",p)
a=importlib.util.module_from_spec(spec)
sys.modules[spec.name]=a
spec.loader.exec_module(a)
s=a.BlenderMCPServer()
data=s.get_scene_info()
data['rigs']={o.name:len(o.data.bones) for o in bpy.context.scene.objects if o.type=='ARMATURE'}
data['shapes']={o.name:len(o.data.shape_keys.key_blocks) for o in bpy.context.scene.objects if o.type=='MESH' and o.data.shape_keys}
data['vertices']=sum(len(o.data.vertices) for o in bpy.context.scene.objects if o.type=='MESH')
Path(Path(bpy.data.filepath).stem+'.json').write_text(json.dumps(data,indent=2))
print(data['rigs'],data['vertices']);o=next(o for o in bpy.context.scene.objects if o.type=='MESH');print(len(o.vertex_groups),sum(not v.groups[:] for v in o.data.vertices),len(bpy.data.images),[i.name for i in bpy.data.images if i.packed_file]);print([m.type for m in o.modifiers])

