import bpy as b,sys,time
from pathlib import Path
s=b.context.scene
p=b.context.preferences.addons['cycles'].preferences;p.compute_device_type='OPTIX'
for x in p.get_devices_for_type('OPTIX'):x.use=x.type=='OPTIX'
s.cycles.device='GPU';s.render.use_persistent_data=True
final='final' in sys.argv
folder=Path('layers' if final else 'draft');folder.mkdir(exist_ok=True)
s.render.resolution_percentage=100 if final else 40
s.cycles.samples=7 if final else 3
start=time.time()
for f in (range(288) if final else range(0,288,12)):
 path=folder/f'{f:03}.png'
 if final and path.exists():continue
 s.frame_set(f+1);s.render.filepath=str(path.resolve())
 b.ops.render.render(write_still=True)
 print('FRAME',f,time.time()-start,flush=True)
