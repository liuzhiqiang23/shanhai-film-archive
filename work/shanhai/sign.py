from pathlib import Path
def patch(f,*sets):
 s=Path(f).read_text(encoding='utf-8-sig')
 for a,b in sets:
  assert a in s,a
  s=s.replace(a,b)
 Path(f).write_text(s,encoding='utf-8')
patch('body.vert',('out vec3 pos','out vec3 original;out vec3 pos'),('pos=p;','original=position;pos=p;'))
patch('surface.frag',('in vec3 pos','uniform sampler2D inscription;in vec3 original;in vec3 pos'),(' frag=vec4(color',''' if(kind==2 && original.x>.28 && original.z<.0){
  vec2 st=vec2((original.x-.347)/.087,(-original.z-.089)/.048)+.5;
  if(all(greaterThan(st,vec2(0.)))&&all(lessThan(st,vec2(1.)))){
   float m=texture(inscription,st).r;
   float b=texture(inscription,st+vec2(.006,.024)).r;
   color=mix(color,vec3(.036,.063,.067),.91*m)+.64*gold*max(0.,b-m);
   color+=vec3(.12,.86,.91)*m*smoothstep(91.4,94.,tm)*(1.-smoothstep(96.,97.,tm));
  }
 }
 frag=vec4(color'''))
patch('half.py',('setp(bs,ns=0','setp(bs,inscription=12,ns=0'),('def plate_title(tag):',"""sig=Image.new('L',(512,256))
ImageDraw.Draw(sig).text((256,123),'林川',font=font('STKAITI.TTF',246),anchor='mm',fill=255,stroke_width=4)
glyph=texture(np.asarray(sig),True)
glyph.use(12)
def plate_title(tag):"""),('  for i in range(96,0,-1) if isname else ():','  for i in range(164,0,-1) if isname else ():'),('alpha=int(147*(1.-i/96)**2)','alpha=int(79*(1.-i/164)**2)'),('(.95,.73),(-.15,-.69),(.56,.33)','(.88,.52),(-.15,-.44),(.49,.38)'),('(.361,-.332,.078+.014*sin(t*1.25))','(.36,-.33,.077-.014*sin(t*1.25))'),('if obj in [G,P,D] and r>1.65','if obj in [G,P,D] and r>1.4'))
patch('finish.frag',('float hash(vec2 p)', '''float mist(vec2 p){return texture(texnoise,1.-abs(mod(p,2.)-1.)).r;}
float hash(vec2 p)'''),('texture(texnoise,uv*vec2(.62,1.7)-tm*.017).r','mist(uv*vec2(.62,1.7)-tm*.017)'),('texture(texnoise,uv*vec2(.45,1.78)+vec2(.012*tm,.01*seed)).r','mist(uv*vec2(.45,1.78)+vec2(.012*tm,.01*seed))'),('col=mix(col,body.rgb,body.a);','''col=mix(col,body.rgb,body.a);'''))

