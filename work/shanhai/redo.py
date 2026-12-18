import bpy as b,os,sys
from pathlib import Path
s=b.context.scene
p=b.context.preferences.addons['cycles'].preferences
p.compute_device_type='OPTIX'
for x in p.get_devices_for_type('OPTIX'):x.use=x.type=='OPTIX'
name=Path(b.data.filepath).stem
s.render.use_persistent_data=True
Path(name+'B').mkdir(exist_ok=True)
if name=='StoneGolem':
 rig=next(o for o in s.objects if o.type=='ARMATURE')
 a=rig.animation_data.action
 print(a.frame_range,flush=True)
 rig.animation_data.action=None
 strip=rig.animation_data.nla_tracks.new().strips.new('March',1,a)
 strip.scale=84/(a.frame_range[1]-a.frame_range[0]);strip.repeat=2
 b.ops.wm.save_as_mainfile(filepath=os.path.abspath(name+'B.blend'))
for n in range(s.frame_end):
 s.frame_set(n+1)
 s.render.filepath=os.path.abspath(f'{name}B/{n:03}.png')
 b.ops.render.render(write_still=True)

