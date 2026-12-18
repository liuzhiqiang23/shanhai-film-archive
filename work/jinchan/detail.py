group('11 | 皮肤与指甲')
for o in list(S.objects):
 if not o.name.startswith(('臂掌','山君','三趾')):continue
 verts=list(o.data.vertices)
 for v in R.sample(verts,1100):
  x,y,z=v.co
  if o.name.startswith('山君'):
   if y<-.9 and abs(x)<1.32 or z<7.6:continue
  elif o.name.startswith('臂掌'):
   if z<2.48 or z>5 or abs(x)<3.76:continue
  elif z<.48 or R.random()>.22:continue
  if R.random()>.42:continue
  w=.017+.079*R.random()**3
  q=ball('疣',skin,o.matrix_world @ (v.co-v.normal*w*.37),(w,w*.89,w*.69),N=12);q.rotation_euler=v.normal.to_track_quat('Z','Y').to_euler()
b.ops.object.select_all(action='DESELECT')
for o in C.objects:o.select_set(True)
b.context.view_layer.objects.active=C.objects[0];b.ops.object.join()
nail=mat('甲','89462f','dd9e6e',.385,f=12)
for s in [-1,1]:
 ball('甲',nail,(s*3.228,-1.387,2.054),(.139,.049,.161),-.63*s)
 for j in range(3):
  ball('甲',nail,(s*(3.721+j*.348),-1.013+j*.142,1.401+j*.106),(.103,.036,.122),-.55*s)
 for i in range(3):
  z=2.24+i*.053
  line(skin,.017,(3.39,-1.177,z+.093,.12),(3.477,-1.169,z+.02),(3.596,-1.084,z-.056,.1))
group('12 | 行囊')
for x,y,z,a in [(1.22,1.972,2.777,skin),(-1.889,1.691,2.78,belly)]:
 cord(linen,.05,[(x,y-.228,3.78),(x,y+.14,3.81),(x,y+.28,3.44),(x,y,2.913)])
 if x>0:
  loft('钱囊',a,[(1.61,.09,.09,x,y),(1.721,.392,.373,x,y),(2.13,.524,.54,x,y),(2.64,.226,.267,x,y),(2.87,.35,.333,x,y)],lambda u,t:.056*t*sin(11*u+t))
 else:
  ball('葫芦',a,(x,y,1.976),(.605,.61,.618))
  ball('葫芦',a,(x,y,2.665),(.424,.417,.42))
  ball('塞',bronze,(x,y,3.076),(.117,.117,.18))
 for h in [0,.078]:
  r=.261 if x>0 else .381
  cord(red,.056,[(x+r*cos(u),y+r*sin(u),2.618+h if x>0 else 2.357+h) for u in np.arange(0,tau,.36)],loop=True)
for s in [-1,1]:
 cord(red,.107,[(0,1.746,7.876),(.23*s,1.945,7.61),(.442*s,2.298,7.195)])
 for i in range(15):cord(red,.016,[(.442*s+R.uniform(-.065,.065),2.298,7.195),(.516*s+R.uniform(-.148,.148),2.44+R.uniform(-.072,.072),6.88+R.random()*.121)])
for x,y in [(-2.334,-1.532),(-1.967,-1.751)]:
 cord(linen,.033,[(x,y+.31,3.75),(x,y-.09,3.73),(x,y,3.16)])
 loft('锦鲤',lip,[(2.035,.023,.023,x,y),(2.4,.167,.122,x,y),(2.716,.139,.132,x,y),(2.951,.054,.05,x,y),(3.153,.178,.066,x,y)])
 ball('鱼眼',gold,(x+.039,y-.114,2.262),(.042,.036,.042))
 for i in range(4):
  cord(gold,.013,[(x-.115,y-.073,2.42+i*.079),(x,y-.129,2.366+i*.079),(x+.115,y-.073,2.42+i*.079)])
