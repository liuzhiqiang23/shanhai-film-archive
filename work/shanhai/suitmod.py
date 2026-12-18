from pathlib import Path
s=Path('suit.py').read_text(encoding='utf-8-sig').replace("if not walk:\n s.world", """if not walk:
 for n in range(168):
  s.frame_set(n+1)
  if n==0:track=[]
  track.append((cam.location.copy(),cam.rotation_euler.copy(),cam.data.dof.focus_distance))
 cam.animation_data_clear();cam.data.animation_data_clear()
 s.world""").replace("  if n>=168:","  if n<168:cam.location,cam.rotation_euler,cam.data.dof.focus_distance=track[n]\n  if n>=168:").replace("dir='stride3' if walk else 'pilot3'","dir='strideX' if walk else 'pilotX'").replace('range(N)',"range(N)").replace("if Path(f'{dir}/{n:03}.png').exists():continue","if Path(f'{dir}/{n:03}.png').exists() or (not walk and 0<=n<168 and n%2==1):continue").replace(' s.render.filepath=os.path.abspath',' b.context.view_layer.update()\n s.render.filepath=os.path.abspath')
s=s.replace("rig.data.pose_position='POSE'", """for sign,side in [(-1,'Right'),(1,'Left')]:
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
rig.data.pose_position='POSE'""")
s=s.replace('(.47,.55,.56)','(.35,.398,.39)').replace('if n%2==1','if n%2==1').replace(' or (not walk and 0<=n<168 and n%2==1)','')
s=s.replace("if walk else [45,257,376]","if walk else [376,257,45]").replace('s.cycles.samples=7 if walk else 9','s.cycles.samples=6 if walk else 7')
Path('crew.py').write_text(s,encoding='utf-8')
