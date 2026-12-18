import os,sys
sys.path.insert(0,os.getcwd())
import cast,bpy as b,math
from math import pi,sin,cos
b.ops.wm.read_factory_settings(use_empty=True)
cast.cfg()
s,cam=cast.s,cast.cam
cast.lamps(2,True)
def ring(r,w,z,col,gold=False):
 b.ops.mesh.primitive_torus_add(major_segments=144,minor_segments=32,major_radius=r,minor_radius=w,location=(0,0,z))
 o=b.context.object;b.ops.object.shade_smooth()
 m=b.data.materials.new('Aurum' if gold else 'Jade');m.use_nodes=True
 t=m.node_tree;p=t.nodes['Principled BSDF'];p.inputs['Metallic'].default_value=.84 if gold else .26;p.inputs['Roughness'].default_value=.24
 tex=t.nodes.new('ShaderNodeTexNoise');tex.inputs['Scale'].default_value=6;tex.inputs['Detail'].default_value=7
 c=t.nodes.new('ShaderNodeValToRGB');c.color_ramp.elements[0].position=.28;c.color_ramp.elements[1].position=.7;c.color_ramp.elements[0].color=(*[a*.08 for a in col],1);c.color_ramp.elements[1].color=(*col,1)
 t.links.new(tex.outputs[0],c.inputs[0]);t.links.new(c.outputs[0],p.inputs[0])
 p.inputs['Emission Color'].default_value=(*col,1);p.inputs['Emission Strength'].default_value=.06
 o.data.materials.append(m)
 return o
gold=(1,.56,.14)
ring(.57,.26,0,(.09,.82,.58));ring(.835,.022,0,gold,True);ring(.31,.015,0,gold,True)
for r in [.49,.66]:ring(r,.009,.248,gold,True)
for i in range(36):
 a=i*pi/18;o=ring(.046,.007,.26,gold,True);o.location.xy=(.57*cos(a),.57*sin(a));o.rotation_euler.z=a;o.scale=(1.34,.69,1)
b.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=.22)
orb=b.context.object
m=b.data.materials.new('Core');m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs['Emission Color'].default_value=(.15,1,.79,1);p.inputs['Emission Strength'].default_value=5;orb.data.materials.append(m)
light=cast.obj(b.data.lights.new('Jade','POINT'));light.data.color=(.2,1,.7);light.data.shadow_soft_size=.22
for n in range(144):
 u=n/96 if n<96 else (n-96)/48
 a=.2+u*1.42;h=2.4+u*2.3 if n<96 else 3.6-u*1.12
 cast.aim(cam,(cos(a)*2.82,sin(a)*2.82,h))
 orb.hide_render=n<96;orb.location.z=1.38*(1-u)**2
 light.location=(0,0,orb.location.z+.3);light.data.energy=2+14*u if n<96 else 10+70*u**3
 cast.snap('jade',n)
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Jade.blend'))
