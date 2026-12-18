import bpy, math,os,sys
from mathutils import Vector
from math import sin,cos,pi
s=bpy.context.scene
s.render.resolution_x=1920;s.render.resolution_y=1080
s.render.fps=30
s.frame_start=1;s.frame_end=84
s.render.use_persistent_data=True
p=bpy.context.preferences.addons['cycles'].preferences
for backend in ['OPTIX','CUDA']:
    try:
        p.compute_device_type=backend
        p.get_devices()
        if any(d.type==backend for d in p.devices):break
    except Exception:pass
for dev in p.devices:
    dev.use=dev.type==backend
    print(dev.name,dev.type,dev.use,flush=True)
s.cycles.device='GPU'
s.cycles.samples=10
s.cycles.denoiser='OPTIX'
s.cycles.denoising_use_gpu=True
s.render.image_settings.compression=14
s.cycles.use_denoising=True
s.cycles.max_bounces=3
s.cycles.use_animated_seed=False
s.render.image_settings.file_format='PNG'
s.render.filepath='//broll/'
cam=s.camera
water=bpy.data.materials['溪水']
water.node_tree.nodes.get('Texture Coordinate').object=None
plane=next(a for a in s.objects if a.type=='MESH' and a.active_material==water)
s.world.color=(.47,.59,.60)
# A fluted peach petal shaped in three dimensions.
mat=bpy.data.materials.new('桃红')
mat.use_nodes=True
shader=mat.node_tree.nodes.get('Principled BSDF')
shader.inputs[0].default_value=(.93,.301,.38,1)
shader.inputs['Subsurface Weight'].default_value=.14
shader.inputs['Subsurface Scale'].default_value=.001
def petal(n):
    vs=[];fs=[]
    for i in range(17):
        t=i/16
        for j in range(9):
            u=j/4-1
            vs.append((.045*(t-.5)-.003*t**6*math.exp(-16*u*u),u*.016*(.035+sin(pi*t)**.52)*(.7+.54*t),.005*u*u+.004*sin(3.8*t)+.001*u*sin(5*t)))
            if i*j:
                k=i*9+j
                fs.append((k-10,k-1,k,k-9))
    m=bpy.data.meshes.new('瓣');m.from_pydata(vs,[],fs);m.update();m.materials.append(mat)
    a=bpy.data.objects.new('桃花瓣',m);s.collection.objects.link(a)
    a.modifiers.new('厚度','SOLIDIFY').thickness=.00032
    return a
petals=[petal(i) for i in range(4)]
for f in range(1,85):
    u=(f-1)/83
    cam.location=(2.53+.46*u,-1.56+.23*u,.981+.187*u+.018*sin(u*6))
    target=Vector((1.983+.086*u,-.036+.154*u,.493-.017*u))
    cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler()
    cam.keyframe_insert('location',frame=f);cam.keyframe_insert('rotation_euler',frame=f)
    cam.data.dof.focus_distance=(Vector((2.06,-.28+.342*min(1,u*1.68),.54))-cam.location).length
    cam.data.dof.keyframe_insert('focus_distance',frame=f)
    plane.location.x=.96*u;plane.location.z=.007+.009*sin(u*4.85)
    plane.keyframe_insert('location',frame=f)
    for i,a in enumerate(petals):
        h=u-.26*i
        a.location=(1.72+h*.442+.076*sin(h*7+i*2)+.13*i,-.164+i*.234+.047*cos(h*9),.91-.594*h+.029*sin(h*10))
        a.rotation_euler=(h*7.7+i,.51*sin(8*h+i),4*h)
        a.keyframe_insert('location',frame=f);a.keyframe_insert('rotation_euler',frame=f)
s.frame_set(42)
if 'full' in sys.argv:
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('broll.blend'),compress=True)
for i in (range(1,85) if 'full' in sys.argv else [42,2,79]):
    s.frame_set(i)
    s.render.filepath=os.path.abspath('broll/%04d.png'%i)
    bpy.ops.render.render(write_still=True)
