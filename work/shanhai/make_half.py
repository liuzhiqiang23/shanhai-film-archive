from pathlib import Path
def read(n):return Path(n).read_text(encoding='utf-8-sig')
def put(n,s):Path(n).write_text(s,encoding='utf-8')
s=read('vista.frag')
s=s[:s.index('vec3 gorge')]+read('valley.inc')+s[s.index('void main()'):]
s=s.replace('uniform int mode;', 'uniform int mode;uniform float horizon;').replace('col+=g*.085*exp(-h*2.);','col+=g*.085*exp(-h*2.);col=.53*col+gorge(p)*.78;')
s=s.replace('vec2 center=', '''float fil=noise(s*.54+.04*noise(s*1.35));
 sky+=vec3(.18,.215,.33)*pow(fil,3.)*exp(-abs(p.y-.38*p.x+.134)*6.);
 vec2 center=''').replace('col=mix(col,sky,','''float land=smoothstep(.015,.11,al.g-al.b+.035);
 float lights=pow(noise(lon*42.),7.)*noise(lon*355.);
 col+=vec3(1.,.58,.23)*land*lights*(1.-smoothstep(-.09,.11,dot(n,sun)))*2.9;
 col=mix(col,sky,''')
put('valley.frag',s)
s=read('beast.vert')
put('body.vert',s[:s.index(' if(kind==1)')].replace('in vec3 position','in vec4 weights;in vec3 position')+read('pose.inc')+s[s.index(' pos=p;'):])
s=read('beast.frag').replace('uniform sampler2D albedo','uniform sampler2D ns,albedo').replace(' frag=vec4(color,1.);',''' if(kind>=3){
   vec2 g=pos.xz+vec2(.63,.24)*pos.y;
   float grime=texture(ns,g*(kind==4?.42:4.)).r;
   float grain=texture(ns,g*vec2(6.,36.)).r;
   color*=.65+.44*grime+.27*grain;
   color+=gold*pow(grime,4.)*rim*.48;
   if(kind==3)color+=ice*glint2*.28;
 }
 color+=mix(ice,gold,heat)*rim*.24*max(N.z+.33,0.);
 frag=vec4(color,1.);''')
put('surface.frag',s)
s=read('polish.frag').replace('uniform sampler2D scene','uniform sampler2D actor,scene').replace('uniform int fx','uniform vec3 foot;uniform float ink; uniform int fx')
s=s.replace(' if(has!=0){',''' vec4 body=texture(actor,uv);
 if(foot.z>0.){
   vec2 d=(uv-foot.xy)*vec2(2.353,1.)/foot.z;
   float rip=texture(texnoise,vec2(uv.x*2.,uv.y*12.+tm*.17)).r;
   if(d.y>0.){
      vec2 v=vec2(uv.x+(rip-.5)*.023,foot.y-(uv.y-foot.y)*1.17+.027*(rip-.5));
      vec4 ref=texture(actor,v);
      col=mix(col,ref.rgb*vec3(.51,.71,.79),ref.a*.45*exp(-d.y*5.));
   }
   col*=1.-.62*exp(-dot(d*d,vec2(9.,327.)));
 }
 col=mix(col,body.rgb,body.a);
 if(has!=0){''').replace(' col*=black;', ''' if(ink>0.){
   float a=texture(texnoise,uv*vec2(.92,2.1)+.13*uv.x).r;
   float b=texture(texnoise,uv*vec2(2.,14.)+.27*uv.x).r;
   float edge=uv.x*.72+uv.y*.28+.33*(a-.5)+.13*(b-.5);
   col=mix(col,vec3(.009,.022,.032),smoothstep(1.22-1.51*ink,1.27-1.51*ink,edge));
 }
 col*=black;''').replace('col+=.63*burst(p,12.)+.36*burst(p+1.3,26.)+.28*burst(p*.72,5.);','col+=.36*burst(p,12.)+.24*burst(p+1.3,26.)+.16*burst(p*.72,5.);')
put('finish.frag',s)
s=read('retake.py').replace("shots=[replacements.get(s[0],s) for s in shots]","""shots=[replacements.get(s[0],s) for s in shots if s[0]<200]+[(200,9)]
shots[-2]=(197,9,P,(1.92,2.65),(-1.29,-.72),(.09,-.09),(0,-.064,.056),-.10,0,.87,0,'','phoenix')""")
for a,b in [('vista.frag','valley.frag'),('beast.vert','body.vert'),('beast.frag','surface.frag'),('polish.frag','finish.frag'),('assets/ridge','assets/crag'),('long.wav','dialogue_fx.wav'),('heroPhoenix','v2heroPhoenix'),('400-t','200-t'),('view%d','half%d'),('retakes','halfparts'),('rtemp','halftemp'),('if start not in replacements:continue','if file.exists():continue'),("setp(bs,albedo","setp(bs,ns=0,albedo"),("setp(pp,scene","setp(pp,actor=11,scene")]:s=s.replace(a,b)
s=s.replace("models={}","""mask=ctx.texture((W,T),4);mask.repeat_x=mask.repeat_y=False
stage=ctx.framebuffer([mask],ctx.depth_renderbuffer((W,T)))
bank=ctx.program(vertex_shader=src('bank.vert'),fragment_shader=src('bank.frag'))
setp(bank,ns=0)
banks=[]
for j in range(3):
 path=PTH/f'shore{j}'
 banks.append(ctx.vertex_array(bank,[(ctx.buffer(path.with_suffix('.v').read_bytes()),'3f 3f 3f 4f','coord','normal','paint','tag')],ctx.buffer(path.with_suffix('.i').read_bytes())))
models={}""")
s=s.replace(' vao=ctx.vertex_array(bs,[',''' bind=ctx.buffer((PTH/(n+'.bind')).read_bytes()) if n in [P,G] else ctx.buffer(reserve=(PTH/(n+'.v')).stat().st_size//2)
 vao=ctx.vertex_array(bs,[(bind,'4f','weights'),''')
s=s.replace(' setp(bg,**common,travel=(-1 if j%2 else 1)*(.34 if obj else .52))',''' horiz=.124 if mode!=7 else .022
 trav=(-1 if j%2 else 1)*(.28 if obj else .49)
 setp(bg,**common,horizon=horiz,travel=trav)''').replace(' bva.render(vertices=3)',''' bva.render(vertices=3)
 if mode>3 and plate not in ['flowers','dr']:
  ctx.enable(gl.DEPTH_TEST)
  for refl in (-1.,1.):
   setp(bank,**common,pan=trav*(w-.5),horizon=horiz,mirror=refl,pull=1.4*sin(j*2.31))
   banks[(j//2)%3 if mode<8 else 2].render()
  ctx.disable(gl.DEPTH_TEST)
 stage.use();stage.clear()
 contact=(0.,0.,0.)''')
s=s.replace('  setp(bs,kind=', '''  if obj in [G,P,D] and r>1.65:
   xy=np.frombuffer(vp,'f').reshape(4,4).T@np.array([0.,0.,-.46,1.])
   contact=(.5+.5*xy[0]/xy[3],.5-.5*xy[1]/xy[3],1.93/r)
  setp(bs,kind=''').replace('tex.use(7)','tex.use(7);mask.use(11)').replace(' setp(pp,**common,has=', ''' ink=max(ramp(1.-abs(t-c)/.40) for c in (7,44,78,134,197))
 setp(pp,**common,ink=ink,foot=contact,has=''')
s=s.replace("(.376,-.29,.027)","(.341,-.34,-.049)")
put('half.py',s)

