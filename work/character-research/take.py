import bpy as b,sys,os,math
from mathutils import Vector
from math import sin,cos
s=b.context.scene
d=b.data
p=b.context.preferences.addons['cycles'].preferences
p.compute_device_type='OPTIX'
for dev in p.get_devices_for_type('OPTIX'): dev.use=dev.type=='OPTIX'
s.render.engine='CYCLES'
s.cycles.device='GPU'
s.cycles.samples=10
s.cycles.use_denoising=True
s.cycles.max_bounces=3
s.cycles.use_adaptive_sampling=False
s.render.use_persistent_data=True
s.render.resolution_percentage=100
s.render.resolution_x=1600
s.render.resolution_y=900
s.render.image_settings.file_format='PNG'
s.render.image_settings.color_mode='RGB'
s.render.image_settings.compression=10
s.view_settings.view_transform='AgX'
s.view_settings.look='AgX - Medium High Contrast'
s.world=d.worlds.new('Studio')
s.world.color=(.24,.285,.34)
s.cycles.denoiser='OPTIX'
s.render.resolution_x=1280
s.render.resolution_y=720
s.cycles.samples=7
s.render.image_settings.color_depth='8'
s.view_settings.exposure=-0.52
w=s.world
w.use_nodes=True
nt=w.node_tree
lp=nt.nodes.new('ShaderNodeLightPath')
mix=nt.nodes.new('ShaderNodeMixRGB')
mix.inputs[1].default_value=(.24,.285,.34,1)
mix.inputs[2].default_value=(.019,.035,.047,1)
nt.links.new(lp.outputs['Is Camera Ray'],mix.inputs[0])
nt.links.new(mix.outputs[0],nt.nodes.get('Background').inputs[0])
def obj(name,data):
 o=d.objects.new(name,data)
 s.collection.objects.link(o)
 return o
cam=obj('Dolly',d.cameras.new('Portrait'))
s.camera=cam
cam.data.lens=66
def aim(o,v):
 o.rotation_euler=(Vector(v)-o.location).to_track_quat('-Z','Y').to_euler()
rig=obj('Track',None)
def light(loc,target,color,power,size):
 a=obj('Softbox',d.lights.new('Soft','AREA'))
 a.parent=rig
 a.location=loc
 a.data.energy=power
 a.data.color=color
 a.data.shape='DISK'
 a.data.size=size
 aim(a,target)
light((-2,-2.5,3.8),(0,0,1),(1,.79,.60),365,2.4)
light((2,.9,3.1),(0,0,1),(.58,.8,1),485,1.7)
light((1,-3,1.9),(0,0,1.6),(.9,.93,1),95,2.8)
light((-2,1,4),(-4,3,0),(.32,.55,.78),460,4)
dist=math.hypot(1.2127,.0564)
def plane(name,sz,col,z):
 b.ops.mesh.primitive_plane_add(size=sz,location=(0,0,z))
 o=b.context.object
 m=d.materials.new(name)
 m.diffuse_color=(*col,1)
 m.roughness=.62
 o.data.materials.append(m)
 return o
plane('Slate',300,(.072,.11,.13),-.016)
for j in range(-12,14):
 o=plane('Joint',1,(.034,.06,.075),-.0157)
 o.scale=(26,.007,1)
 o.rotation_euler.z=-math.atan(.0564/1.2127)
 o.location.xy=Vector((.0564,1.2127))*j*.5
for n in map(int,sys.argv[sys.argv.index('--')+1:]):
 shot=n//36
 t=n%36/36
 f=t*28.8
 s.frame_set(int(f),subframe=f-int(f))
 rig.location=(.0564*(1-t),1.2127*(1-t),0)
 a=[.64,-1.49,-.32][shot]
 dist=[7.2,7.3,3.35][shot]
 cam.location=rig.location+Vector((sin(a)*dist,-cos(a)*dist,[1.29,1.10,1.6][shot]))
 aim(cam,rig.location+Vector((0,-.12,[.88,.89,1.35][shot])))
 s.render.filepath=os.path.abspath('take/%03d.png'%n)
 b.ops.render.render(write_still=True)

