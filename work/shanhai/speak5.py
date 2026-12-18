from pathlib import Path
exec(Path('speak4.py').read_text('utf-8-sig').split('angles=')[0].replace("acting4","acting5").replace("mouth4.npy","mouth4e.npy").replace("1.27","1.12"))
from mathutils import Matrix
mm=np.vstack([mm,mm[-1]])
s.render.resolution_x=1600;s.render.resolution_y=680
s.cycles.samples=10
s.world.color=(.024,.045,.073)
obj=d.objects['Body']
if not any(m.type=='SUBSURF' for m in obj.modifiers):
 m=obj.modifiers.new('Portrait surface','SUBSURF');m.levels=1;m.render_levels=1
bs=next(x for x in obj.data.materials[0].node_tree.nodes if x.type=='BSDF_PRINCIPLED')
bs.inputs['Subsurface Weight'].default_value=.12
bs.inputs['Subsurface Scale'].default_value=.00135
bs.inputs['Specular IOR Level'].default_value=.24
def sm(x):
 x=min(1,max(0,x));return x*x*(3.-2.*x)
angles=[(35,40,-.91,-1.28,.146,.095),(94,98,.78,-1.4,.065,-.098),(118,123,-.67,-.99,.12,.064),(168,173,-1.02,-1.12,.118,.09),(198,200,-.49,-.94,.135,.065)]
samples=[(j,int(r*24)) for j,r in enumerate([36.63,95.6,120.12,170.75,198.5])]+[(2,2918),(4,4797)]
frames=[(j,t) for j in [2,4,3,1,0] for t in range(angles[j][0]*24,angles[j][1]*24)]
for j,t in (samples if 'test' in sys.argv else frames):
 path=Path(f'acting5/{t:04d}.png')
 if path.exists():continue
 a,z,x,y,h,side=angles[j];u=(t/24-a)/(z-a);sec=t/24-a
 f=[41+34*u,59+42*sm(u*1.5),58+19*sm((u-.47)*2.7),76+23*sm(u*2.),49+19*u][j]
 s.frame_set(int(f),subframe=f%1)
 def beat(a,b):return sm((sec-a)/(b-a))
 sad=beat(.35,1.78)-beat(2.36,3.45)
 nod=[.058*(beat(.78,1.24)-beat(1.24,1.92)),.058*beat(2.4,3.8),.041+.184*sad-.066*beat(2.43,3.19),.063*(beat(2.4,2.83)-beat(2.83,3.45)),.216-.26*beat(.46,1.63)][j]
 gaze=[.07,.01,.64*(beat(.28,.8)-beat(2.18,2.5)),0,.72*(1-beat(.39,.72))][j]
 for bone,fraction in [('Neck',.29),('Head',.71)]:
  q=rig.pose.bones['mixamorig:'+bone]
  m=rig.matrix_world@q.matrix;o=m.translation.copy()
  m=Matrix.Rotation((nod+.005*sin(4.7*sec))*fraction,4,'X')@m;m.translation=o
  q.matrix=rig.matrix_world.inverted()@m;b.context.view_layer.update()
 s.view_settings.exposure=[-1.59,-1.42,-1.38,-1.54,-1.56][j]
 head=pos('Head')
 def light(n,loc,col,power,size):
  o=d.objects[n];o.data.animation_data_clear();o.animation_data_clear()
  o.data.energy=power;o.data.color=col;o.data.size=size;point(o,head+V(loc),head+V((0,-.048,.044)))
 warm=(1.,.66,.41);cold=(.18,.62,1.)
 light('key',(.52 if j!=1 else -.48,-.51,.36),warm if j in (0,4) else (.79,.87,1.),35 if j!=4 else 21+7*sin(u*4),.53)
 light('key.001',(.26,.22,.04),cold,7,.35)
 light('key.002',(-.17,-.48,-.24),cold,1.8 if j!=4 else 4+.4*sin(11*sec),.37)
 light('Area',(-.46,.34,.36),cold,21,.54)
 light('Area.001',(.34,.45,.08),warm,13,.35)
 light('Area.002',(-.6,-.9,.28),(.88,.69,.56),9,.61)
 v,q=np.average(mm[t-1:t+2],axis=0,weights=[.16,.59,.25]);v=float(v);q=float(q)
 blink=sum(exp(-((sec-h)/.069)**2) for h in [[.38,3.94],[.89,3.63],[1.89,2.077,4.52],[.61,2.37],[.52]][j])
 if j==2:blink=max(blink,.91*(beat(1.81,1.91)-beat(2.04,2.18)))
 for name in ['Body','Hair']:
  keys=d.objects[name].data.shape_keys.key_blocks
  def setk(key,val):
   if key in keys:keys[key].value=float(min(.99,max(0.,val)))
  setk('jawOpen',v*(.31+.22*q));setk('mouthFunnel',v*q**2*.34);setk('mouthPucker',v*q*.18);setk('mouthClose',.07*(1-v))
  setk('browInnerUp',[.08,.31,.24+.31*sad,.14,.29][j]+.08*v)
  for k in ['Left','Right']:
   for fn,g in [('eyeBlink',blink),('eyeLookUp',[.07,.14,.06,.16,.05][j]*(1-gaze)),('eyeLookDown',gaze),('eyeSquint',.12+.09*sin(u*4)+.075*(j==2)),('mouthStretch',.25*(1-q)*v),('mouthLowerDown',.19*v),('mouthPress',(.21 if j in (2,4) else .07)*(1-v)),('mouthFrown',.15*sad if j==2 else 0),('browDown',[.16,.08,.13,.32,.23][j]),('browOuterUp',.13*v)]:setk(fn+k,g)
 focus=head+V((0,-.045,.056));point(cam,head+V((x+.054*u,y+.084*u,h+.007*sin(4*u))),focus+V((side,0.,-.006)))
 cam.data.dof.focus_distance=(cam.location-focus).length-.039;cam.data.dof.aperture_fstop=4.8
 b.context.view_layer.update();s.render.filepath=os.path.abspath(path);b.ops.render.render(write_still=True)

