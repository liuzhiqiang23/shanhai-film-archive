from pathlib import Path
p=Path('build4.py')
s=p.read_text(encoding='utf-8-sig').replace("if shot==65:mode=5","if shot==65:mode=6").replace("1.29,.84","1.53,1.08").replace('-.104,.113','-.104,.14').replace("if shot==115:", "if shot==115:")
s=s.replace("put('tone4.frag',q)", """q=q.replace("if(has==1)col=mix",'''if(cut4==35||cut4==94||cut4==118||cut4==168){
    float skin=smoothstep(.07,.24,over.r-over.b);
    over.rgb=mix(over.rgb,vec3(.82,.90,.98)*mix(over.rgb,vec3(dot(over.rgb,vec3(.32,.5,.18))),.34)+vec3(.024,.009,.012),skin);
  }
  if(has==1)col=mix''')
q=q.replace('if(foot.z>0.)','''if(cut4==65||cut4==69||cut4==75){
   col=mix(col,vec3(.95,.76,.52)*dot(col,vec3(.31,.56,.13)),.62);
   col+=vec3(.21,.126,.045)*smoothstep(.05,.42,p.y);
  }
  if(foot.z>0.)''')
put('tone4.frag',q)""")
p.write_text(s,encoding='utf-8')
