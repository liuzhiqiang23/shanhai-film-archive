import bpy as b,sys,os
from mathutils import Vector
s=b.context.scene;d=b.data
s.render.use_persistent_data=True;s.cycles.samples=24
s.camera.data.lens=76
key=d.objects['key'];key.location=(-1.52,-.6,2.56)
key.rotation_euler=(Vector((0,0,1.57))-key.location).to_track_quat('-Z','Y').to_euler()
key.data.energy=77;key.data.size=1.02;key.data.color=(1,.65,.41)
d.objects['key.001'].data.energy=75
s.world.color=(.13,.14,.19);d.objects['key.002'].data.color=(.55,.76,1)
for k in ['Body','Hair','Outfit_original']:
 o=d.objects[k]
 if k!='Hair':sub=o.modifiers.new('Surface','SUBSURF');sub.levels=1;sub.render_levels=1
 m=o.data.materials[0];t=m.node_tree;new=t.nodes.new;link=t.links.new
 p=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED')
 tc=new('ShaderNodeTexCoord')
 n=new('ShaderNodeTexNoise');link(tc.outputs['Generated'],n.inputs[0])
 n.inputs['Scale'].default_value=430 if k=='Body' else 185;n.inputs['Detail'].default_value=4;n.inputs['Roughness'].default_value=.58
 bump=new('ShaderNodeBump');link(n.outputs[0],bump.inputs['Height']);bump.inputs['Strength'].default_value=.28;bump.inputs['Distance'].default_value=.00029
 if p.inputs['Normal'].is_linked:link(p.inputs['Normal'].links[0].from_socket,bump.inputs['Normal'])
 link(bump.outputs[0],p.inputs['Normal'])
 if k=='Body':
  p.inputs['Subsurface Weight'].default_value=.07;p.inputs['Subsurface Scale'].default_value=.002
  p.inputs['Specular IOR Level'].default_value=.32
  hue=new('ShaderNodeHueSaturation');hue.inputs['Saturation'].default_value=1.02
  link(p.inputs[0].links[0].from_socket,hue.inputs['Color']);link(hue.outputs[0],p.inputs[0])
 if k=='Hair':
  p.inputs['Roughness'].default_value=.76; p.inputs['Specular IOR Level'].default_value=.12
s.frame_set(33)
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Lin-detail.blend'))
for i in dict.fromkeys([32,67,119,0]+(list(range(120)) if 'all' in sys.argv else [])):
 s.frame_set(i+1);s.render.filepath=os.path.abspath(f'portrait/{i:03}.png');b.ops.render.render(write_still=True)

