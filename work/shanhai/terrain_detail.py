import bpy as b,os,random,math,sys
s=b.context.scene;d=b.data
s.cycles.samples=12
s.world.mist_settings.start=5;s.world.mist_settings.depth=125
for n in s.node_tree.nodes:
 if n.type=='MIX_RGB':n.inputs[2].default_value=(.56,.79,.88,1)
for m in d.materials:
 if m.name not in ['Basalt','Cedar','Branch','River']:continue
 m.use_nodes=True;t=m.node_tree;new=t.nodes.new;link=t.links.new
 p=t.nodes['Principled BSDF']
 tex=new('ShaderNodeTexCoord')
 def noise(scale,det,rough):
  n=new('ShaderNodeTexNoise')
  n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=det;n.inputs['Roughness'].default_value=rough
  link(tex.outputs['Object'],n.inputs[0]);return n.outputs[0]
 if m.name=='River':
  bump=new('ShaderNodeBump');link(noise(7,4,.52),bump.inputs['Height']);bump.inputs['Strength'].default_value=.35;bump.inputs['Distance'].default_value=.018
  link(bump.outputs[0],p.inputs['Normal']);p.inputs['Roughness'].default_value=.083
  continue
 c=m.diffuse_color[:3]
 a=noise(1.5 if m.name=='Basalt' else 9,8,.71)
 color=new('ShaderNodeValToRGB');link(a,color.inputs[0]);r=color.color_ramp
 r.elements[0].position=.31;r.elements[0].color=tuple(v*.135 for v in c)+(1,)
 r.elements[1].position=.69;r.elements[1].color=tuple(v*1.78 for v in c)+(1,)
 r.elements.new(.51).color=tuple(v*.52 for v in c)+(1,)
 link(color.outputs[0],p.inputs[0])
 bump=new('ShaderNodeBump');link(a,bump.inputs['Height']);bump.inputs['Strength'].default_value=.73;bump.inputs['Distance'].default_value=.21
 link(bump.outputs[0],p.inputs['Normal']);p.inputs['Roughness'].default_value=.65
for o in s.objects:
 if o.type=='LIGHT':o.data.energy=9;o.data.angle=.14
s.world.color=(.28,.46,.57)
s.view_settings.exposure=.22
s.render.use_persistent_data=True
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Gorge-detail.blend'))
frames=[60,147,0,119,210]
if 'renderall' in sys.argv:frames+=list(range(120))+list(range(144,216))
for i in dict.fromkeys(frames):
 s.frame_set(i+1);s.render.filepath=os.path.abspath(f'detail/{i:03}.png');b.ops.render.render(write_still=True)
