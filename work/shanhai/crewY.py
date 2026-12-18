import bpy as b,sys,os,math
from pathlib import Path
from mathutils import Vector as V,Matrix
from math import sin,cos,pi,exp
s=b.context.scene;d=b.data;cam=s.camera
walk='Path' in b.data.filepath
rig=d.objects['Rig'];rig.data.pose_position='REST';s.frame_set(1)
s.render.use_persistent_data=True;s.cycles.samples=6 if walk else 7
s.render.resolution_x=1600;s.render.resolution_y=680
p=b.context.preferences.addons['cycles'].preferences;p.compute_device_type='OPTIX'
for x in p.get_devices_for_type('OPTIX'):x.use=x.type=='OPTIX'
s.cycles.device='GPU';s.render.film_transparent=True
def mat(name,c,m=.1,r=.4,lit=0):
 a=d.materials.new(name);a.use_nodes=True;tr=a.node_tree;q=tr.nodes.get('Principled BSDF');q.inputs[0].default_value=(*c,1);q.inputs['Metallic'].default_value=m;q.inputs['Roughness'].default_value=r
 if lit:q.inputs['Emission Color'].default_value=(*c,1);q.inputs['Emission Strength'].default_value=lit
 else:
  tex=tr.nodes.new('ShaderNodeTexNoise');tex.inputs['Scale'].default_value=145;tex.inputs['Detail'].default_value=3
  bump=tr.nodes.new('ShaderNodeBump');bump.inputs['Distance'].default_value=.00021;bump.inputs['Strength'].default_value=.37
  tr.links.new(tex.outputs[0],bump.inputs['Height']);tr.links.new(bump.outputs[0],q.inputs['Normal'])
 return a
black=mat('Carbon weave',(.018,.028,.041),.12,.56);coal=mat('Blue steel',(.051,.089,.119),.69,.32)
shell=mat('Pearl ceramic',(.35,.398,.39),.34,.31);alloy=mat('Titanium',(.23,.31,.34),.81,.32)
amber=mat('Hazard',(.94,.207,.032),.27,.3);ice=mat('Beacon',(.068,.83,1.),.14,.18,3.2)
gold=mat('Signal',(1.,.24,.016),.21,.3,2)
for k in ['Outfit_original','Skin_original','Top_tee','Skin_tee','Shoes','Trousers','Top_shirt','Skin_shirt']:
 o=d.objects[k];o.hide_render=k not in ['Shoes','Trousers','Skin_shirt','Top_shirt']
 if not o.hide_render:o.hide_viewport=False;o.data.materials.clear();o.data.materials.append(black)
for k in ['Body','Hair']:
 o=d.objects[k];p=o.data.materials[0].node_tree;bs=next(x for x in p.nodes if x.type=='BSDF_PRINCIPLED')
 if k=='Body':
  bs.inputs['Subsurface Weight'].default_value=.085;bs.inputs['Subsurface Scale'].default_value=.0018
  tex=p.nodes.new('ShaderNodeTexNoise');tex.inputs['Scale'].default_value=319
  bump=p.nodes.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.23;bump.inputs['Distance'].default_value=.00031
  if bs.inputs['Normal'].is_linked:p.links.new(bs.inputs['Normal'].links[0].from_socket,bump.inputs['Normal'])
  p.links.new(tex.outputs[0],bump.inputs['Height']);p.links.new(bump.outputs[0],bs.inputs['Normal'])
 else:bs.inputs['Roughness'].default_value=.64
def bone(k):return rig.pose.bones['mixamorig:'+k]
def pos(k):return rig.matrix_world@bone(k).head
root={}
def mount(k):
 if k in root:return root[k]
 o=d.objects.new('mount.'+k,None);s.collection.objects.link(o);o.parent=rig;o.parent_type='BONE';o.parent_bone='mixamorig:'+k
 b.context.view_layer.update();o.matrix_parent_inverse=o.matrix_world.inverted();root[k]=o
 return o
def part(k,m,edge=.005):
 o=b.context.object;o.data.materials.append(m);o.parent=mount(k)
 if edge:
  e=o.modifiers.new('Rolled rim','BEVEL');e.width=edge;e.segments=3
  f=o.modifiers.new('Normals','WEIGHTED_NORMAL')
 return o
def box(k,c,size,m,r=.008,rot=(0,0,0)):
 b.ops.mesh.primitive_cube_add(size=1,location=c)
 o=b.context.object;o.data.transform(Matrix.Diagonal((*size,1.)));o.rotation_euler=rot
 return part(k,m,r)
def pipe(k,a,z,r,m,r2=None,ratio=1):
 a,z=V(a),V(z);b.ops.mesh.primitive_cone_add(vertices=48,radius1=r,radius2=r if r2 is None else r2,depth=(z-a).length,location=(a+z)/2)
 o=b.context.object;o.rotation_euler=(z-a).to_track_quat('Z','Y').to_euler();o.data.transform(Matrix.Diagonal((1,ratio,1,1)))
 return part(k,m,min(.003,(z-a).length*.16))
def tube(k,a,z,r,m):
 p=d.curves.new('seal','CURVE');p.dimensions='3D';p.bevel_depth=r;p.bevel_resolution=3
 sp=p.splines.new('BEZIER');sp.bezier_points.add(len(a)-1)
 for pt,v in zip(sp.bezier_points,a):pt.co=v;pt.handle_left_type='AUTO';pt.handle_right_type='AUTO'
 o=d.objects.new('seal',p);s.collection.objects.link(o);o.parent=mount(k);o.data.materials.append(m)
ch='Spine2'
def ring(z,r,w,m,y=.013):
 pipe(ch,(0,y,z),(0,y,z+w),r,m,ratio=.87)
for z,r,w,m in [(1.427,.157,.064,black),(1.479,.141,.035,shell),(1.514,.134,.01,coal),(1.523,.13,.004,ice),(1.527,.124,.014,alloy),(1.54,.112,.022,black)]:ring(z,r,w,m)
box(ch,(0,.012,1.339),(.394,.299,.266),coal,.071)
box(ch,(0,.177,1.311),(.307,.114,.364),black,.039)
box(ch,(0,.237,1.319),(.248,.05,.326),shell,.029)
box(ch,(0,.262,1.314),(.156,.02,.271),coal,.015)
box(ch,(0,.277,1.284),(.082,.009,.14),black,.004)
for j in range(9):box(ch,(0,.284,1.232+j*.013),(.068,.008,.005),ice if j<6 else alloy,.001)
for j in range(3):
 box('Spine1',(0,-.115,1.119+j*.042),(.262,.061,.047),alloy if j==2 else coal,.015)
box(ch,(0,-.146,1.35),(.285,.057,.166),shell,.03)
box(ch,(0,-.18,1.37),(.113,.02,.057),black)
for j in range(3):box(ch,(-.032+j*.03,-.193,1.37),(.019,.006,.008),ice if j!=2 else gold,.002)
pipe('Spine',(0,.003,.969),(0,.003,1.03),.186,black,ratio=.81)
box('Spine',(0,-.141,1.),(.11,.04,.054),alloy)
for sign,side in [(-1,'Right'),(1,'Left')]:
 def x(a):return a*sign
 a,f,h,l,t=[side+z for z in ('Arm','ForeArm','Hand','Leg','UpLeg')]
 for k,bk,lo,hi,r1,r2,m in [(a,f,.04,.52,.097,.076,shell),(a,f,.5,.565,.08,.078,amber),(a,f,.565,.76,.077,.069,coal),(f,h,.12,.77,.074,.055,coal),(f,h,.24,.68,.072,.061,shell),(f,h,.77,.88,.057,.053,amber),(l,side+'Foot',.12,.75,.079,.061,coal),(l,side+'Foot',.23,.65,.078,.069,shell),(t,l,.44,.55,.098,.096,coal)]:
  pipe(k,pos(k).lerp(pos(bk),lo),pos(k).lerp(pos(bk),hi),r1,m,r2)
 box(l,pos(l)+V((0,-.069,.004)),(.123,.055,.137),shell,.026)
 box(t,pos(t).lerp(pos(l),.44)+V((x(.089),0,0)),(.052,.129,.182),black,.015)
 box(t,pos(t).lerp(pos(l),.44)+V((x(.115),0,.033)),(.015,.12,.051),amber)
 box(ch,(x(.194),.011,1.428),(.146,.233,.109),shell,.043,(0,x(.24),0))
 box(ch,(x(.15),-.122,1.349),(.051,.065,.238),black,.018,(0,x(.14),0))
 box(ch,(x(.15),-.156,1.33),(.045,.02,.046),amber)
 pipe(ch,(x(.134),.2,1.17),(x(.134),.2,1.455),.043,alloy)
 for z in [1.19,1.39,1.425]:pipe(ch,(x(.134),.2,z),(x(.134),.2,z+.017),.045,amber if z==1.39 else black)
 tube(ch,[(x(.112),.197,1.436),(x(.143),.111,1.507),(x(.152),.015,1.507),(x(.145),-.131,1.412)],0,.015,black)
 tube(ch,[(x(.127),.197,1.437),(x(.16),.111,1.503),(x(.169),.015,1.503),(x(.16),-.131,1.412)],0,.004,amber)
 for start,end,r,m in [(.073,.095,.047,black),(.093,.105,.039,shell),(.105,.109,.029,coal),(.109,.11,.019,ice),(.11,.112,.015,black)]:
  pipe('Head',(x(start),.003,1.658),(x(end),.003,1.658),r,m)
 if sign==-1:tube('Head',[(-.103,.003,1.651),(-.105,-.052,1.604),(-.048,-.115,1.612)],0,.004,coal)
for j in range(6):box(ch,(-.036+j*.014,.276,1.415),(.007,.009,.043),amber if j==1 else alloy,.001,(0,-.26,0))
for sign,side in [(-1,'Right'),(1,'Left')]:
 k=side+'Arm';a=pos(k);v=pos(side+'ForeArm')
 for q,r,m in [(.148,.096,coal),(.174,.096,alloy),(.403,.0865,alloy),(.449,.084,coal)]:
  pipe(k,a.lerp(v,q),a.lerp(v,q+.017),r,m)
 for j in range(4):
  box(ch,(sign*.095,.266,1.36+j*.013),(.024,.008,.007),alloy,.002)
 for z in [1.196,1.443]:
  pipe(ch,(sign*.088,.261,z),(sign*.088,.267,z),.008,black)
 for z in [1.09,1.148]:
  box('Spine1',(sign*.139,.068,z),(.051,.106,.046),coal,.009)
 for z in [1.20,1.23,1.26,1.29]:
  box(ch,(sign*.097,.264,z),(.016,.01,.016),amber if z==1.2 else coal,.003)
for j in range(7):
 box(ch,(.094-j*.008,.266,1.41),(.004,.005,.034),coal,.0009,(0,-.35,0))
rig.data.pose_position='POSE';s.frame_set(1);b.context.view_layer.update()
def point(o,a,t):o.location=a;o.rotation_euler=(V(t)-V(a)).to_track_quat('-Z','Y').to_euler()
def lamp(a,c,power,r):
 b.ops.object.light_add(type='AREA',location=a);l=b.context.object;l.data.color=c;l.data.energy=power;l.data.size=r;point(l,a,pos('Neck'));return l
if not walk:
 for n in range(168):
  s.frame_set(n+1)
  if n==0:track=[]
  track.append((cam.location.copy(),cam.rotation_euler.copy(),cam.data.dof.focus_distance))
 cam.animation_data_clear();cam.data.animation_data_clear()
 s.world.color=(.09,.147,.21);lamp((-.85,.72,2.38),(.33,.77,1),36,1.06);lamp((.83,.78,1.98),(1,.56,.29),21,.79)
 lamp((-1.1,-1.3,2.27),(1,.68,.45),53,1.31)
dir='strideX' if walk else 'pilotY'
Path(dir).mkdir(exist_ok=True)
N=144 if walk else 408
b.ops.wm.save_as_mainfile(filepath=os.path.abspath(dir+'.blend'))
test=[22,87,136] if walk else [376,257,45,77,59,245,369]
for n in dict.fromkeys(test+(list(range(N)) if 'all' in sys.argv else [])):
 if Path(f'{dir}/{n:03}.png').exists():continue
 if walk:
  t=n/28.8;f=t%1*28.8;s.frame_set(int(f),subframe=f%1)
  rig.location=V((-.0564,-1.2127,0))*int(t)
  loc=V((.0564,1.2127,0))*(1-t)
  if n<72:point(cam,loc+V((-1.13+n*.009,6.65-.006*n,1.39)),loc+V((.06,0,.92)))
  else:point(cam,loc+V((-3.42+.009*(n-72),-.12-.013*(n-72),1.43)),loc+V((0,-.23,1.38)))
 elif n<336:
  s.view_settings.exposure=-.39
  s.frame_set(n+1)
  if n<168:cam.location,cam.rotation_euler,cam.data.dof.focus_distance=track[n]
  if n>=168:
   u=(n-168)/167;h=pos('Head');dist=2.96+.94*u
   point(cam,h+V((-dist*(.59-.26*u),dist*.84,.17)),h+V((-.17*dist,.10,-.153)))
   cam.data.dof.focus_distance=dist
 else:
  s.view_settings.exposure=-1.4;u=(n-336)/71;s.frame_set(1+int(149*u))
  h=pos('Head')
  for o in s.objects:
   if o.type=='MESH' and o.data.shape_keys and not o.hide_render:
    keys=o.data.shape_keys.key_blocks
    for side in ('Right','Left'):
     for k,v in [('eyeBlink',exp(-((u-.32)/.027)**2)),('eyeLookUp',.04+.26*u),('eyeSquint',.14),('browOuterUp',.14*u)]:
      if k+side in keys:keys[k+side].value=v
    if 'browInnerUp' in keys:keys['browInnerUp'].value=.19*u
  focus=h+V((0,-.024,.053))
  point(cam,h+V((-1.17+.23*u,-1.28+.1*u,.104)),focus+V((.076,0.,0)))
  cam.data.dof.focus_distance=(cam.location-focus).length-.055;cam.data.dof.aperture_fstop=6
 b.context.view_layer.update()
 s.render.filepath=os.path.abspath(f'{dir}/{n:03}.png');b.ops.render.render(write_still=True)


