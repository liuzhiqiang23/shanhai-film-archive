import bpy, os, math, random
from mathutils import Vector
s=bpy.context.scene
boat=bpy.data.objects['06 乌篷船']
for ob in s.objects:
    if ob.type=='MESH' and ob!=boat: ob.hide_render=True
s.render.engine='CYCLES'
s.cycles.samples=10
s.cycles.use_denoising=True
s.cycles.max_bounces=4
s.view_settings.view_transform='AgX'
s.view_settings.look='AgX - Medium High Contrast'
s.render.resolution_x=1280
s.render.resolution_y=720
s.render.resolution_percentage=100
cam=s.camera
cam.location=(2.94,-1.64,1.02)
target=Vector((2.06,.015,.45))
cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.lens=54
cam.data.dof.focus_distance=(Vector((2.06,.06,.54))-cam.location).length
cam.data.dof.aperture_fstop=3.5
s.world.color=(.41,.51,.63)
bpy.ops.mesh.primitive_plane_add(size=100,location=(0,0,.006))
water=bpy.context.object
def mat(obj,name,color):
    m=bpy.data.materials.new(name)
    m.use_nodes=True
    obj.data.materials.append(m)
    m.node_tree.nodes.get('Principled BSDF').inputs[0].default_value=(*color,1)
    return m
wm=mat(water,'溪水',(.028,.127,.128))
def render(name):
    s.render.filepath=os.path.abspath('../'+name+'.png')
    bpy.ops.render.render(write_still=True)
import sys, numpy as np
sys.path[:0]=[os.path.abspath('..'),os.path.abspath('../../spring')]
from weave import boat as weave
v,i=weave()
mesh=bpy.data.meshes.new('船板与竹编')
mesh.from_pydata(v[:,[0,2,1]]*[1,-1,1],[],i.reshape(-1,3).tolist())
mesh.update()
colors=mesh.color_attributes.new(name='Colors',type='BYTE_COLOR',domain='POINT')
colors.data.foreach_set('color_srgb',np.column_stack((v[:,6:9],np.ones(len(v)))).astype('f').ravel())
mesh.materials.append(boat.data.materials[0])
mesh.polygons.foreach_set('use_smooth',np.ones(len(mesh.polygons),dtype=bool))
mesh.normals_split_custom_set_from_vertices((v[:,[3,5,4]]*[1,-1,1]).tolist())
boat.data=mesh
cam.data.dof.use_dof=True
sun=bpy.data.objects['日光']
sun.rotation_euler=Vector((.65,-.8,-.53)).to_track_quat('-Z','Y').to_euler()
sun.data.energy=5.1
sun.data.angle=.115
sun.data.color=(1,.745,.49)
wood=boat.data.materials[0]
for m in [wood,wm]:
    tree=m.node_tree
    new=tree.nodes.new
    wire=tree.links.new
    bs=tree.nodes.get('Principled BSDF')
    n=new('ShaderNodeTexNoise')
    n.inputs['Scale'].default_value=4 if m==wm else 9
    n.inputs['Detail'].default_value=5
    n.inputs['Distortion'].default_value=.34
    coord=new('ShaderNodeTexCoord')
    scale=new('ShaderNodeVectorMath')
    scale.operation='MULTIPLY'
    scale.inputs[1].default_value=(1.3,4,.6) if m==wm else (1.3,11,14)
    wire(coord.outputs['Object'],scale.inputs[0])
    wire(scale.outputs[0],n.inputs[0])
    bump=new('ShaderNodeBump')
    bump.inputs['Strength'].default_value=.32
    bump.inputs['Distance'].default_value=.047 if m==wm else .00078
    wire(n.outputs[0],bump.inputs['Height'])
    wire(bump.outputs[0],bs.inputs['Normal'])
    if m==wm:
        bs.inputs['Roughness'].default_value=.105
        bs.inputs['IOR'].default_value=1.333
    else:
        ramp=new('ShaderNodeValToRGB')
        ramp.color_ramp.elements[0].position=.31
        ramp.color_ramp.elements[0].color=(.21,.16,.105,1)
        ramp.color_ramp.elements[1].position=.68
        ramp.color_ramp.elements[1].color=(1.36,1.21,1.01,1)
        wire(n.outputs[0],ramp.inputs[0])
        mix=new('ShaderNodeMixRGB')
        mix.blend_type='MULTIPLY'
        mix.inputs[0].default_value=.96
        wire(bs.inputs[0].links[0].from_socket,mix.inputs[1])
        wire(ramp.outputs[0],mix.inputs[2])
        wire(mix.outputs[0],bs.inputs[0])
        wire(n.outputs[0],bs.inputs['Roughness'])
random.seed(37)
for i,(x,y,z) in enumerate([(1.98,-.32,.45),(2.13,.08,.547),(2.12,-.308,.5),(2.25,.04,.34),(1.83,-.12,.45),(2.035,.13,.55),(2.32,.64,.01),(1.95,.86,.01),(1.92,.89,.01),(1.65,.69,.01)]):
    if i<6:continue
    bpy.ops.mesh.primitive_uv_sphere_add(segments=18,ring_count=8,location=(x,y,z))
    petal=bpy.context.object
    petal.scale=(.021,.012,.002)
    petal.rotation_euler=(.14,.13,random.uniform(-2,2))
    mat(petal,'落英',(1,.374+random.uniform(-.08,.21),.45))
s.cycles.samples=24
s.render.filepath='//boat-closeup.png'
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('../closeup.blend'),compress=True)
render('woven2')
