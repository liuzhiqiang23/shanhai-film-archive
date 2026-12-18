import os,sys
sys.path.insert(0,os.getcwd())
import cast,bpy as b,numpy as np,random,math
from mathutils import Vector as V
from math import sin,cos,pi
b.ops.wm.read_factory_settings(use_empty=True);cast.cfg()
d,s,cam=cast.d,cast.s,cast.cam
s.render.film_transparent=False;s.cycles.samples=8;s.cycles.max_bounces=3
r=random.Random(74);U=r.uniform
def mat(name,c):
 m=d.materials.new(name);m.diffuse_color=(*c,1);return m
rock=mat('Basalt',(.09,.135,.15));moss=mat('Cedar',(.08,.19,.125));wood=mat('Branch',(.069,.031,.026))
pink=[mat('Petal',c) for c in [(.68,.126,.15),(.99,.26,.22),(.93,.48,.39),(.38,.055,.094)]]
def mesh(name,v,f,colors,indices):
 me=d.meshes.new(name);me.from_pydata(v,[],f)
 for m in colors:me.materials.append(m)
 me.polygons.foreach_set('material_index',np.array(indices,dtype='i'))
 me.polygons.foreach_set('use_smooth',np.ones(len(f),dtype=bool))
 return cast.obj(me)
for j in range(110):
 y=U(4,145);w=U(4,16);x=r.choice([-1,1])*(w+U(4,53));h=U(8,52)*min(1,y/45)
 if j<22:y=U(91,168);x=U(-52,52);h=U(26,70)
 v=[];f=[];idx=[];R=48
 a1=U(0,6);a2=U(0,6);lean=U(-.29,.29)
 for k in range(33):
  z=k/32
  for i in range(R):
   a=i*2*pi/R;rad=w*(1.13-.53*z+.11*sin(a*5+a1)+.072*sin(a*11+z)+.09*sin(a*3+a2+z*3)+U(-.05,.05))*max(.01,1-z**11)**.5
   v.append((x+rad*cos(a)+h*z*lean,y+rad*sin(a),z*h*(1+.04*sin(3*a+a2)*(1-z))+U(-.22,.22)-1.5))
   if k:
    p=k*R+i;q=k*R+(i+1)%R;f.append((p-R,q-R,q,p));idx.append(int(k>29 or r.random()<.14))
 mesh('Peak',v,f,[rock,moss],idx)
def cluster(x,y,z,w,h,m,sub=1):
 b.ops.mesh.primitive_ico_sphere_add(subdivisions=sub,radius=1)
 o=b.context.object;o.location=(x,y,z);o.scale=(w,w*.92,h);o.data.materials.append(m);return o
def tree(k):
 v=[];f=[];idx=[]
 def branch(p,q,w,n):
  a=(q-p).normalized();m=a.orthogonal().normalized();l=a.cross(m);j=len(v)
  for end,scale in [(p,1),(q,.66)]:
   for i in range(6):v.append(end+w*scale*(m*cos(i*pi/3)+l*sin(i*pi/3)))
  for i in range(6):f.append((j+i,j+(i+1)%6,j+6+(i+1)%6,j+6+i));idx.append(0)
  if n:
   for i in range(3):
    az=U(0,6.28);branch(q,q+(a*.47+V((cos(az)*.61,sin(az)*.61,U(.12,.65))))*(.32+n*.19),w*.56,n-1)
  else:
   for _ in range(49):
    u=q+V((U(-.36,.36),U(-.34,.34),U(-.2,.28)));t=U(.017,.062);j=len(v)
    axis=V((U(-1,1),U(-1,1),U(-.68,1))).normalized()
    side=axis.orthogonal().normalized();up=side.cross(axis)
    for l in range(5):
     a=l*2*pi/5
     q1=(side*cos(a)+up*sin(a));q2=(up*cos(a)-side*sin(a))
     v.extend([u,u+t*(q1*.76+q2*.48+axis*.27),u+t*(q1+axis*.34),u+t*(q1*.76-q2*.48+axis*.27)])
    col=r.randrange(1,5)
    for a1 in range(5):f.append(tuple(j+a1*4+k for k in range(4)));idx.append(col)
 branch(V((0,0,0)),V((.23,0,1.16)),.145,4)
 return mesh('Peach',v,f,[wood]+pink,idx)
trees=[tree(i) for i in range(3)]
for i in range(120):
 y=U(-3,63);x=r.choice([-1,1])*(U(6.7,10)+1.7*sin(y*.23));w=U(1.8,3.4)
 v=cluster(x,y,-.31,w,w*.38,moss if i%3 else rock,2)
 o=trees[i] if i<3 else cast.obj(trees[i%3].data)
 o.location=(x,y,w*.26-.49);o.rotation_euler.z=U(0,6);o.scale=(U(.65,1.3),)*3
b.ops.mesh.primitive_plane_add(size=500)
m=mat('River',(.015,.18,.2));b.context.object.data.materials.append(m);m.use_nodes=True
t=m.node_tree;p=t.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(.016,.117,.12,1);p.inputs['Metallic'].default_value=.48;p.inputs['Roughness'].default_value=.16
noise=t.nodes.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=790
bp=t.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.21;bp.inputs['Distance'].default_value=.082;t.links.new(noise.outputs[0],bp.inputs['Height']);t.links.new(bp.outputs[0],p.inputs['Normal'])
s.world.color=(.46,.68,.83)
sun=cast.obj(d.lights.new('Sun','SUN'));sun.data.energy=6;sun.data.angle=.08;sun.data.color=(1,.74,.49);cast.aim(sun,(-8,4,9))
s.view_layers[0].use_pass_mist=True;s.world.mist_settings.start=2;s.world.mist_settings.depth=92;s.world.mist_settings.falloff='LINEAR'
s.use_nodes=True;t=s.node_tree;t.nodes.clear();inp=t.nodes.new('CompositorNodeRLayers');mix=t.nodes.new('CompositorNodeMixRGB');mix.inputs[2].default_value=(.65,.85,.94,1);out=t.nodes.new('CompositorNodeComposite')
t.links.new(inp.outputs['Mist'],mix.inputs[0]);t.links.new(inp.outputs['Image'],mix.inputs[1]);t.links.new(mix.outputs[0],out.inputs[0])
cam.data.lens=26
for n in [0,119,120,215]:
 u=n/119 if n<120 else (n-120)/95
 cast.aim(cam,(-1+2*u,1+12*u,2.4+5*u) if n<120 else (.82-1.6*u,16+7*u,1.24+.73*u),(0,29,4.9 if n<120 else 2.3))
 cam.keyframe_insert('location',frame=n+1);cam.keyframe_insert('rotation_euler',frame=n+1)
for fc in cam.animation_data.action.fcurves:
 for k in fc.keyframe_points:k.interpolation='LINEAR'
s.frame_end=216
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
