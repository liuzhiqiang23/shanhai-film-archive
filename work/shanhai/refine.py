from pathlib import Path
def read(n):return Path(n).read_text(encoding='utf-8-sig')
def put(n,s):Path(n).write_text(s,encoding='utf-8')
s=read('half.py').replace('.5-.5*xy[1]', '.5+.5*xy[1]').replace('[0.,0.,-.46,1.]','[0.,0.,-.485 if obj!=D else -.386,1.]')
s=s.replace('(.341,-.34,-.049)','(.361,-.333,.078)').replace('(.72,.48),(-.03,-.51),(.25,.14)','(.95,.73),(-.15,-.69),(.56,.33)').replace('  if obj==H:','''  if start==90:
   focus=(.361,-.332,.078+.014*sin(t*1.25))
  if obj==H:''').replace('(.014','(.014')
s=s.replace('(.09,-.09),(0,-.064,.056)','(.12,-.04),(0,-.064,.023)').replace('(1.92,2.65)','(1.56,3.04)')
s=s.replace(' if mode>3 and plate',' if mode>3 and mode<9 and start not in [7,39,54,60,119,124,129,150,163,175] and plate')
s=s.replace('  for refl','  for refl').replace('pull=1.4*sin(j*2.31)','pull=1.22*sin(j*2.31)+(.95 if tag else 0.)')
s=s.replace('setp(pp,**common,ink=',"""blur=0.
 if mode>3 and not op==2:
  blur=6. if mode>=8 else 1.15
  if obj in (D,G,P):blur=min(8.,max(1.7,8.6-2.44*mix(dist,w)))
  if plate in ['hd','wit1','wit2','walkrock']:blur=max(3.6,blur)
 setp(pp,**common,blur=blur,ink=""")
s=s.replace("if start==197:gain=.60+.38*e","if start==197:gain=.84+.21*e")
s=s.replace("if tag in ['title','end','child','child2']:gain=.57","if tag in ['title','end','child','child2']:gain=.85")
s=s.replace('y=260 if isname else 117','y=260 if isname else 117').replace("  dr.line((xx,y-32", """  for i in range(96,0,-1):
   alpha=int(147*(1.-i/96)**2)
   dr.rounded_rectangle((xx-i,y-50-i*.58,xx+244+i,y+123+i*.58),radius=i,fill=(3,10,14,alpha))
  dr.line((xx,y-32""")
s=s.replace("  for i in range(96,0,-1):","  for i in range(96,0,-1) if isname else ():")
put('half.py',s)
s=read('finish.frag').replace('uniform float ink;', 'uniform float ink,blur;')
s=s.replace(' vec4 body=', ''' if(blur>.01){
    vec2 r=vec2(1./1920.,1./816.)*blur;
    vec2 z=vec2(.63,.78);
    for(int i=1;i<=16;i++){
     z=mat2(-.737,.676,-.676,-.737)*z;
     col+=texture(scene,uv+z*r*sqrt(float(i)*.0625)).rgb;
    }
    col/=17.;
 }
 vec4 body=''').replace('if(d.y>0.)','if(d.y>0.&&uv.y>.53)').replace('col*=1.-.62*exp','col*=1.-.58*exp')
s=s.replace(' if(fx==2 ||', ''' if(mode>3 && has!=2){
    float veil=texture(texnoise,uv*vec2(.45,1.78)+vec2(.012*tm,.01*seed)).r;
    vec3 light=mode==9?vec3(1.,.31,.047):mode==5?vec3(.95,.6,.31):vec3(.31,.64,.78);
    col+=light*(.04+.20*veil*veil)*exp(-abs(p.y-.265+.12*veil)*10.)*(1.-.74*body.a);
    if(mode==9){
     float f=texture(texnoise,uv*vec2(.62,1.7)-tm*.017).r;
     col+=vec3(1.,.405,.112)*(.25+f)*exp(-length((p-vec2(.21,-.128))*vec2(1.4,1.8))*2.8)*(1.-.91*body.a);
    }
 }
 if(fx==2 ||''')
put('finish.frag',s)
s=read('valley.frag').replace('(.015,.11','(.015,.11').replace('+.128-.435*k','+.041-.443*k').replace('haze*.77','haze*.88').replace('.69+.52*val','.78+.39*val').replace('glow*val*.114','glow*val*.092')
put('valley.frag',s)
s=read('bank.frag').replace(' if(k==1||k==4',' if(k==37)col=base*(.64+.47*l)*mix(vec3(.91,.91,1.),sun,warm);\n if(k==1||k==4')
put('bank.frag',s)

