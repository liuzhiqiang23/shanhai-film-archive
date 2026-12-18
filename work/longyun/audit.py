from pathlib import Path
exec(Path('verify.py').read_text(encoding='utf-8-sig'))
from bpy_extras.object_utils import world_to_camera_view
s=bpy.context.scene
arm=next(o for o in s.objects if o.type=='ARMATURE')
out={}
for f in [27,64,98,124,144,180,221,260]:
 s.frame_set(f+1)
 def pt(v):
  p=world_to_camera_view(s,s.camera,arm.matrix_world@v)
  return [round(p.x*1920,1),round((1-p.y)*816,1)]
 out[f]=[[pt(p.head),pt(p.tail),p.name] for p in arm.pose.bones]
Path('joints.json').write_text(json.dumps(out))
