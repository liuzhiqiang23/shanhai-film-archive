import bpy as b,os
p=b.context.preferences.addons['cycles'].preferences
p.compute_device_type='OPTIX'
for x in p.get_devices_for_type('OPTIX'):
 x.use=x.type=='OPTIX'
 print('device',x.name,x.use,flush=True)
s=b.context.scene;s.cycles.device='GPU';s.render.use_persistent_data=True
for i in range(120,144):
 s.frame_set(i+1);s.render.filepath=os.path.abspath(f'detail/{i:03}.png');b.ops.render.render(write_still=True)

