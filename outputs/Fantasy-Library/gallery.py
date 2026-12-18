import bpy as b, json,os,math,sys,traceback
from mathutils import Vector
from pathlib import Path
p=b.context.preferences.addons['cycles'].preferences
p.compute_device_type='OPTIX'
for x in p.get_devices_for_type('OPTIX'):x.use=x.type=='OPTIX'
def add(data):
 o=b.data.objects.new(data.name,data)
 b.context.scene.collection.objects.link(o)
 return o
def orient(o,pos):
 o.location=pos
 o.rotation_euler=(-Vector(pos)).to_track_quat('-Z','Y').to_euler()
def render(name):
 b.ops.wm.read_factory_settings(use_empty=True)
 s=b.context.scene
 b.ops.import_scene.gltf(filepath=str(Path('models',name+'.glb').resolve()))
 if name=='WingedDragon':
  for o in list(s.objects):
   if o.type in ('LIGHT','CAMERA') or o.name.startswith('Plane'):b.data.objects.remove(o,do_unlink=True)
 s.frame_set(1)
 dg=b.context.evaluated_depsgraph_get()
 v=[o.matrix_world @ Vector(x) for obj in s.objects if obj.type=='MESH' for o in [obj.evaluated_get(dg)] for x in o.bound_box]
 if name=='WingedDragon':
  v=[o.matrix_world@x.co for obj in s.objects if obj.type=='MESH' for o in [obj.evaluated_get(dg)] for x in o.data.vertices]
 a=Vector(tuple(map(min,zip(*v)))); c=Vector(tuple(map(max,zip(*v))))
 ctr=(a+c)/2
 data=dict(bones=sum(len(r.bones) for r in b.data.armatures),acts=[r.name for r in b.data.actions],verts=sum(len(o.vertices) for o in b.data.meshes),images=len(b.data.images))
 Path(name+'.json').write_text(json.dumps(data))
 print(name,data,flush=True)
 w=s.world=b.data.worlds.new('midnight')
 w.use_nodes=True
 t=w.node_tree
 m=t.nodes.new('ShaderNodeMixRGB')
 m.inputs[1].default_value=(.38,.45,.57,1)
 m.inputs[2].default_value=(.011,.02,.039,1)
 t.links.new(t.nodes.new('ShaderNodeLightPath').outputs['Is Camera Ray'],m.inputs[0])
 t.links.new(m.outputs[0],t.nodes.get('Background').inputs[0])
 cam=s.camera=add(b.data.cameras.new('Camera'))
 cam.data.type='ORTHO'
 ang={'Zenith':(1,-1.5,1),'Challenger':(1,-1.3,1),'Imperial':(1,-1.6,1)}.get(name,(.62,-1.5,.44))
 L=(c-a).length
 orient(cam,Vector(ang)*L*2)
 cam.location+=ctr
 cam.data.clip_end=100*L
 cam.data.clip_start=L*.001
 pts=[cam.rotation_euler.to_matrix().transposed()@(z-ctr) for z in v]
 cam.data.ortho_scale=(1.89 if name in ('StoneGolem','Werewolf') else 2.15)*max(max(abs(x.x),abs(x.y)*1.4) for x in pts)
 if name=="WingedDragon":cam.data.ortho_scale*=.36
 for pos,rgb,powr in [((-1.3,-1.4,1.7),(1,.83,.63),92),((1.4,-.5,.7),(.54,.77,1),43),((-.1,1.4,1.1),(.4,.78,1),135)]:
  l=add(b.data.lights.new('Light','AREA'))
  l.data.energy=powr*L*L;l.data.size=L*1.3;l.data.color=rgb
  orient(l,Vector(pos)*L);l.location+=ctr
 s.render.engine='CYCLES';s.cycles.device='GPU';s.cycles.samples=12;s.cycles.max_bounces=3;s.cycles.denoiser='OPTIX';s.cycles.use_denoising=True
 s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
 s.render.resolution_percentage=100;s.render.resolution_x=840;s.render.resolution_y=600
 s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=94
 s.render.filepath=str(Path('preview',name+'.jpg').resolve())
 b.ops.render.render(write_still=True)
for item in json.loads(Path('list.json').read_text(encoding='utf-8-sig')):
 name=item['file'][:-4]
 if '--' in sys.argv and name not in sys.argv[sys.argv.index('--')+1:]:continue
 try:render(name)
 except:traceback.print_exc()




