from pathlib import Path
def read(f):return Path(f).read_text(encoding='utf-8-sig')
def put(f,x):Path(f).write_text(x,encoding='utf-8')
p=read('third.py');p=p[:p.index("if __name__=='__main__'")]
p=p.replace("tone3.frag","tone4.frag").replace("motion3.vert","motion4.vert")
p=p.replace('def frame(j,i):','def frame(j,i,shot,real):').replace(' e=.5-.5*cos(u*pi)',""" if shot in [35,94,118,168]:
  plate='talk';obj='';tag=''
 if shot==31:angle=(1.47,-.82);elev=(.29,.64);shift=(.74,-.42);dist=(2.68,1.64)
 if shot==65:mode=6;angle=(-1.3,-.81);elev=(.13,-.14);shift=(-.71,.14);dist=(3.1,1.9)
 if shot==75:plate='wit1';obj=H
 if shot==79:plate='';angle=(.11,-.02);dist=(1.04,.71);elev=(1.29,1.56)
 if shot==85:plate='flowers'
 if shot==110:shift=.43;dist=(1.83,1.45);angle=(.31,-.21);plate='wit2'
 if shot==162:dist=(1.31,.93);angle=(.71,.24);elev=(.2,.13);focus=(0,-.061,.31)
 if shot==188:angle=(-1.86,-1.08);dist=(3.52,1.92);elev=(-.17,.07);hot=.56
 if shot==194:angle=(-.89,-.24);dist=(1.53,1.08);elev=(.14,.11);focus=(0,-.104,.14);hot=.42
 e=.5-.5*cos(u*pi)""")
p=p.replace("common=dict(shot=start","common=dict(cut4=shot,rt=real/24,shot=start").replace(" if place>=0:",""" if shot in [94,118]:place=3
 if shot==168:place=-1
 if place>=0:""")
p=p.replace(" if obj==H:focus=", " if obj==H:focus=")
p=p.replace("  ar,op=layerdata(plate,i,u);sz=", """  if plate=='talk':
   ar=cv.cvtColor(cv.imread(f'acting4/{real:04d}.png',-1),cv.COLOR_BGRA2RGBA);op=1
  else:ar,op=layerdata(plate,i,u)
  sz=""")
p=p[:p.index(' for l,r,line in cues:')]+""" subtitle('').use(9);heading('').use(10)
 black=1.;flash=0.
"""+p[p.index(' rain=ramp'):]
p=p.replace(" if start==83:gain=.86",""" if start==83:gain=.94
 if plate=='talk':gain=1.02;blur=10.
 if shot==65:gain=.95
 ink=0.
""")
p=p.replace(" if start==197:gain=.84+.21*e"," if start==197:gain=.77+.13*e")
p=p.replace("if code=='jade2':","if code=='jade2':").replace("1.-u*.45","1.-u*.65")
p+=read('v4tail.txt')
put('fourth.py',p.replace('rms[i]','rms[int(i)]'))
q=read('motion3.vert').replace('float s=sign(position.x),phase=tm*1.64;','float s=sign(position.x),phase=tm*.36;').replace('float b=.47+.42*sin(phase-.32);','float b=.34+.032*sin(phase-.32);').replace('turn(.11*sin(t*1.7)*weights.y)','turn(-.22*weights.y+.022*sin(t*1.3)*weights.y)').replace('.09*cos(t*1.13)','.025*cos(t*.62)').replace('.021*sin(2.*t','.006*sin(.8*t')
put('motion4.vert',q)
q=read('tone3.frag').replace('uniform int shot;', 'uniform int cut4;uniform float rt;uniform int shot;')
q=q.replace(' if(foot.z>0.){',""" if(cut4==35 || cut4==40){
  vec2 m=vec2(abs(p.x),p.y);
  float arch=abs(m.x-.79-.38*m.y);
  float bevel=smoothstep(.066,.061,arch);
  col=mix(col,vec3(.016,.032,.048)+vec3(.11,.21,.24)*exp(-abs(arch-.052)*300.),bevel);
  col+=vec3(.74,.27,.071)*exp(-abs(arch-.079)*240.)*smoothstep(.44,.4,abs(m.y));
  if(cut4==40){
    float d=length((p-vec2(.08,.0))*vec2(.91,1.));
    float a=atan(p.y,p.x-.08);
    col+=vec3(.28,.91,1.)*(.52*exp(-abs(d-.25)*380.)+.23*exp(-abs(d-.33)*180.)+.56*step(.66,fract(a*24.))*step(.29,d)*step(d,.302));
    col+=vec3(1.,.31,.04)*exp(-abs(p.y-.18*sin(p.x*3.+u))*312.)*smoothstep(.8,.52,m.x);
  }
 }
 if(foot.z>0.){""")
q=q.replace(' if(glow>0.)',""" if(cut4==79){
  float dt=min(abs(rt-79.19),abs(rt-80.93));
  float k=exp(-6.*mod(dt,.455))*step(dt,1.34);
  col+=vec3(.14,.56,.69)*k*exp(-abs(length(p)-.07-.75*mod(dt,.455))*88.);
 }
 if(cut4==65){float d=mist(uv*vec2(.76,1.4)+rt*vec2(.18,.06));col=mix(col,vec3(.82,.52,.27),.1+.43*d*d);}
 if(cut4==35){col+=vec3(.3,.066,.01)*exp(-abs(p.y+.14)*72.)*(.53+.45*sin(rt*6.));}
 if(cut4==188||cut4==194){col*=vec3(.96,.82,.7);col+=vec3(.22,.032,.008)*exp(-length(p)*4.)*(.7+.29*sin(rt*2.2));}
 if(glow>0.)""")
q=q.replace("if(has==1)col=mix",'''if(cut4==35||cut4==94||cut4==118||cut4==168){
    float skin=smoothstep(.07,.24,over.r-over.b);
    over.rgb=mix(over.rgb,vec3(.82,.90,.98)*mix(over.rgb,vec3(dot(over.rgb,vec3(.32,.5,.18))),.34)+vec3(.024,.009,.012),skin);
  }
  if(has==1)col=mix''')
q=q.replace('if(foot.z>0.)','''if(cut4==65||cut4==69||cut4==75){
   col=mix(col,vec3(.95,.76,.52)*dot(col,vec3(.31,.56,.13)),.62);
   col+=vec3(.21,.126,.045)*smoothstep(.05,.42,p.y);
  }
  if(foot.z>0.)''')
put('tone4.frag',q)


