"""Additional four-shot study, from the campus root."""
from render import patch,read
from pathlib import Path
import json,subprocess as sp,sys
d=Path('temp/seasons')
def put(f,s):(d/f).write_text(s,'utf8')
def src(name):return read('temp/uhd/'+name)
d.mkdir(exist_ok=True)
shots=[
 ['校园全景',6,0,0,[-75,10,-53,1410,.987,1.12],[-47,9,93,710,1.48,.635]],
 ['林荫道',5,0,1,[52,2.3,263.6,24,1.57,.045],[31,2.7,263.6,24,1.57,.011]],
 ['图书馆',5,0,1,[-306,13,286,112,1.8,.23],[-303,11.3,286,72,1.545,.106]],
 ['体育场',6,0,2,[-4,1,-471,244,1.19,1.015],[-4,3,-471,166,1.75,.752]]]
put('shots.json',json.dumps(shots,ensure_ascii=False))
put('run.cjs',patch(src('run.cjs'),('temp/uhd/','temp/seasons/'),('../../flight/neutral/shots.json','./shots.json'),('skyMat.uniforms.glide.value=u','''skyMat.uniforms.glide.value=u
 canvas.wipe=name==='校园全景'?u:1
 const on=name==='体育场'?T.MathUtils.smoothstep(u,.035,.27):0
 for(let b of banks)b.intensity=on*10600
 bankFace.color.setRGB(.4+on*8,.44+on*8.5,.51+on*9.1)
 for(let gl of halos)gl.material.opacity=.21*on''')))
put('lens.js',patch(src('lens.js'),('const uniforms={picture','const wipe={value:1};const uniforms={wipe,picture'),('uniform float dusk,rain,snow;', 'uniform float dusk,rain,snow,wipe;'),('clip.set(camera.near','wipe.value=canvas.wipe??1;clip.set(camera.near'),('gl_FragColor=vec4(c,1.);', '''if(wipe<.9){
     float ax=linearDepth(p+vec2(size.x,0.))-z;
     float bx=z-linearDepth(p-vec2(size.x,0.));
     float ay=linearDepth(p+vec2(0.,size.y))-z;
     float by=z-linearDepth(p-vec2(0.,size.y));
     vec3 N=normalize(vec3(abs(ax)<abs(bx)?ax:bx,abs(ay)<abs(by)?ay:by,z*size.y*.71));
     float contact=0.;
     vec2 turn=vec2(1.,0.);
     for(int k=0;k<14;k++){
      float rad=2.+float(k)*1.5;
      float dz=z-linearDepth(p+size*turn*rad);
      contact+=smoothstep(1.1,12.,dz)*(1.-smoothstep(33.,68.,dz));
      turn=mat2(-.7374,.6755,-.6755,-.7374)*turn;
     }
     float diffuse=.51+.35*dot(N,vec3(-.37,.61,.694));
     vec3 stone=vec3(.97,.963,.93)*diffuse*(1.-.052*contact)*(.67+.33*min(1.,L));
     float sweep=(wipe-.22)*2.43-p.x*.84-(1.-p.y)*.16;
     c=mix(stone,c,smoothstep(-.055,.055,sweep))+vec3(1.,.684,.282)*(.51*exp(-abs(sweep)*60.)+.65*exp(-abs(sweep)*525.));
   }
   gl_FragColor=vec4(c,1.);''')))
extra="""
 const banks=[],halos=[],bankFace=new T.MeshBasicMaterial({color:0xffffff})
 for(let i of [-1,1])for(let j of [-1,1]){
  const u=i*50,v=j*47,a=.438
  const x=-4+u*cos(a)+v*sin(a),z=-471-u*sin(a)+v*cos(a)
  const bank=new T.SpotLight(0xe4f3ff,0,123,1.17,.76,2)
  bank.position.set(x,29,z);bank.target.position.set(-4+v*.77*sin(a),0,-471+v*.77*cos(a));scene.add(bank,bank.target);banks.push(bank)
  const gl=new T.Sprite(new T.SpriteMaterial({map:shadowTex,blending:T.AdditiveBlending,transparent:true,opacity:0,depthWrite:false,color:0xc3eaff}))
  gl.scale.set(17,15,1);gl.position.set(x,30,z);scene.add(gl);halos.push(gl)
  pole(x,15,z,.285,30,0x6d7983); pole(x,1.25,z,.59,2.5,0xb4b8b7)
  let dir=atan2(-u,-v)
  A(u,29.5,v,7.9,3.7,.42,0x46535b,white,dir)
  for(let y=-1;y<2;y++)for(let l=-3;l<=3;l++){
    const off=l*1.09
    A(u+off*cos(dir)+.39*sin(dir),29.5+y*1.14,v-off*sin(dir)+.39*cos(dir),.95,.96,.19,0xffffff,bankFace,dir,-.22)
  }
 }
 for(let q of [-1,1]){
   for(let j=0;j<=18;j++)A(-3.66+j*.407,1.38,q*54.14,.039,2.39,.033,0xe9edec)
   for(let j=0;j<8;j++)A(0,.27+j*.32,q*54.14,7.32,.033,.034,0xe9edec)
 }
 for(let row=0;row<9;row++)for(let k=-34;k<=34;k++)if(abs(k)%19>1){
  let v=k*.66,x=-47-row
  A(x,1.21+row*.43,v,.53,.16,.58,(k+row)%4?0x376889:0xaeccdc)
  A(x-.24,1.41+row*.43,v,.09,.4,.58,(k+row)%4?0x376889:0xaeccdc)
 }
"""
put('scene.js',patch(src('scene.js'),("'./temp/uhd/lens.js'","'./temp/seasons/lens.js'"),('stadium()\nfunction court','stadium()\n'+extra+'\nfunction court'),('i%2?0x569d5d:0x509151)','i%2?0x77a254:0x639447,sodMat)'),('c=shade??pick(foliage),a=rnd()*PI', """c=shade??pick(foliage),a=rnd()*PI
 if(!shade&&y===0){
  let patch=.5+.27*sin(x*.064+z*.016)+.15*cos(.46*z)+.17*sin(28.4*a)
  if(patch>.55)c=patch>.78?0xa64d21:patch>.669?0xcb7b22:0xbba637
  r*=.88+.18*sin(a*11.)+.089
 }"""),('0xffa55c,3.14','0xffc27b,3.37'),('0xf3cecf,1.13','0xffeadf,1.47'),('0x8c9fc7','0x9fb5d4'),('0,.13,.27','0,.115,.225')))
if __name__=='__main__':sp.run(['node',str(d/'run.cjs'),*sys.argv[1:]],check=True)
