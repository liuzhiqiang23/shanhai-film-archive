from pathlib import Path
def read(f):return Path(f).read_text(encoding='utf-8-sig')
def put(f,s):Path(f).write_text(s,encoding='utf-8')
s=read('body.vert')
s=s[:s.index(' if(kind==0)')]+''' if(kind==0){
   int k=int(weights.x);float h=fract(weights.x);
   mat4 r=spine[k]*(1.-h)+spine[k+1]*h;
   p=(r*vec4(position,1.)).xyz;n=mat3(r)*normal;
 }
'''+s[s.index(' if(kind==1)'):]
put('motion3.vert',s.replace('uniform mat4 vp;','uniform mat4 vp,spine[33];'))
s=read('valley.frag').replace('void main()',read('skies.inc')+'\nvoid main()')
s=s.replace('else if(mode<8)col=gorge(p);','''else if(shot==0 || (shot>=134 && shot<197))col=skyRealm(p);
 else if((shot>=78 && shot<=129)||shot==7||shot==39||shot==54||shot==60||shot==63)col=chamber(p);
 else if(mode<8)col=gorge(p);''')
put('air3.frag',s)
s=read('bank.frag').replace('void main()', 'uniform int place;void main()').replace(' if(mirror<0.){',''' if(place==3||place==5){
    col*=place==3?vec3(.38,.62,.69):vec3(.65,.78,.96);
    if(k==46)col=base*.94;
    if(k==47)col=base*(.53+.44*b+.28*l);
    if(place==3 && k==1)col+=vec3(.042,.128,.14)*pow(l,4.)*a;
 }
 if(mirror<0.){''')
put('land3.frag',s)
s=read('finish.frag').replace('uniform vec3 foot;', 'uniform int shot;uniform sampler3D cum;uniform vec3 foot;')
s=s.replace(' col=mix(col,body.rgb,body.a);',''' if(shot>=134&&shot<197)body.rgb=mix(body.rgb*vec3(.93,.985,1.04),col,.084);
 if(shot==78||shot==104)body.rgb*=vec3(.81,.91,.96);
 col=mix(col,body.rgb,body.a);''')
s=s.replace(' if(mode>3 && has!=2){',''' if(shot>=134 && shot<197 && has!=2){
   float dir=shot==169||shot==175?-1.:1.;
   vec3 coord=vec3(p.x*.31+u*.64*dir,p.y*.64+.34,tm*.026);
   float f=.69*texture(cum,coord).r+.31*texture(cum,coord*2.47).r;
   float v=smoothstep(.17,.82,f)*smoothstep(-.27,.38,p.y+.43*(f-.41));
   float rise=shot==134?.86*(1.-smoothstep(.02,.31,u)):shot==169?.42*smoothstep(.7,.96,u):0.;
   float amt=(shot==163||shot==156||shot==140)?.36:.88;
   vec3 fog=shot>=190?vec3(.97,.72,.51):shot==169||shot==175?vec3(.32,.58,.72):vec3(.72,.877,.95);
   col=mix(col,fog*(.78+.28*f),min(.91,v*amt+rise*f));
 }
 if(shot>=78&&shot<=129){
   float m=texture(cum,vec3(.3*p.x+.012*tm,p.y+.1,.13*seed)).r;
   float r=mist(vec2(.72*p.x,24.*p.y+.08*tm));
   float level=shot==83?.443:foot.y-.5;
   if(shot==83||shot==78){
    vec2 q=vec2(p.x,6.*(p.y-level));
    float v=length(q)+.023*(r-.5);
    col*=1.-.42*exp(-12.*v*v);
    col+=vec3(.19,.47,.49)*smoothstep(-.08,.04,q.y)*exp(-v*3.8)*max(0.,cos(52.*v-3.*tm))*.43;
   }
   col=mix(col,vec3(.25,.48,.52),m*m*.46*smoothstep(.13,.45,p.y));
 }
 if(mode>3 && has!=2){''')
s=s.replace('if((mode>3 || fx>0)','if((mode>3 || fx>0) && shot<134')
put('tone3.frag',s)
s=read('half.py')
s=s.replace('from sequence import *','from sequence import *\nimport chainmotion').replace("import os,sys,math",'''shots.insert(next(i for i,s in enumerate(shots) if s[0]==66),(63,8,'',2,0,0,(0,0,0),0,0,0,0,'look',''))
import os,sys,math''')
for a,b in [('body.vert','motion3.vert'),('valley.frag','air3.frag'),('finish.frag','tone3.frag'),('bank.frag','land3.frag'),('halfparts','thirdparts'),('halftemp','thirdtemp'),('half%d','third%d'),('for j in range(3):\n path=PTH','for j in range(6):\n path=PTH'),('if n in [P,G]','if n in [P,G,D]'),("('travel',0,144,1)","('strideX',0,144,1)"),("('witness'","('pilotY'"),("table={'fleet':","table={'look':('pilotY',336,72,1),'fleet':")]:s=s.replace(a,b)
s=s.replace('skytex.append(rr)','''skytex.append(rr)
volume=ctx.texture3d((128,128,128),1,Path('assets/sky3.raw').read_bytes())
volume.use(13);setp(bg,cum=13);setp(pp,cum=13)''')
s=s.replace('common=dict(tm=t','common=dict(shot=start,tm=t')
a=s.index(' if mode>3 and mode<9');b=s.index(' stage.use()',a)
s=s[:a]+''' place={14:1,44:4,48:4,66:4,39:5,54:5,60:5,63:5,78:3,83:3,90:3,97:3,104:3,111:3,119:3,124:3,129:3}.get(start,-1)
 if place>=0:
  ctx.enable(gl.DEPTH_TEST)
  for refl in (-1.,1.):
   setp(bank,**common,place=place,pan=trav*(w-.5),horizon=horiz,mirror=refl,pull=1.44*sin(start*2.31)+(.95 if tag else 0.))
   banks[place].render()
  ctx.disable(gl.DEPTH_TEST)
''' +s[b:]
s=s.replace('  vp,eye=camera(r,a,h,focus,mix(shift,w))','''  sh=mix(shift,w)
  if obj==D:
   joints=chainmotion.update(bs,start,t,w)
   fx=0
   if start==134:r=3.18-.77*w;a=-1.82+.73*w;h=.03-.24*w;sh=-.88+.92*u;focus=(0,0,.021)
   if start==150:r=1.22-.23*w;a=1.27+.36*w;h=.17-.26*w;focus=joints[12+int(w*0)]+w*(joints[20]-joints[12])
   if start==169:r=2.87-.46*w;a=1.19+.69*w;h=.38-.45*w;sh=.98-1.88*u;focus=(0,0,.012)
   if start==175:r=1.28+.75*w;a=1.86+.89*w;h=-.14+.59*w;focus=(1-w)*joints[21]+w*joints[29];sh=-.02-.31*w
   if start==190:r=3.04-.58*w;a=-1.17-.41*w;h=-.23+.34*w;sh=-.88+1.64*u;focus=(0,0,.019)
   if start==156:r=1.69-.22*w;a=-.95+.39*w;sh=-.35
   if start==163:r=1.08-.26*w;focus=(0,-.283,.157)
  vp,eye=camera(r,a,h,focus,sh)''').replace('if obj in [G,P,D]','if obj in [G,P]').replace('  blur=6.','  blur=6.').replace(' setp(pp,**common,blur=',''' if obj==D and start in (134,169,190):blur=2.4
 if start==63:blur=11.
 setp(pp,**common,blur=''')
s=s.replace(' if a is None:raise RuntimeError((code,k))',""" if a is None and speed and code in ['wit1','wit2','look']:a=cv.imread('pilotY/%03d.png'%{'wit1':45,'wit2':257,'look':376}[code],-1)
 if a is None:raise RuntimeError((code,k))""")
s=s.replace('  for j in range(len(shots)-1):','''  order=sorted(range(len(shots)-1),key=lambda j:shots[j][-2] in ['wit1','wit2','look'])
  for j in order:''').replace('   if file.exists():continue','''   if file.exists():continue
   if shots[j][-2] in ['wit1','wit2','look']:
    while len(list(Path('pilotY').glob('*.png')))<408:time.sleep(2)''')
put('third.py',s)

