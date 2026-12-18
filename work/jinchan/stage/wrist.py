from pathlib import Path
def read(p):return Path(p).read_text(encoding='utf-8-sig')
s=read('pose.js')
s=s.replace('const surfaceParts=[]','const wrists=[],surfaceParts=[]')
i=s.index(' const rows=[[-.921')
s=s[:i]+read('continuous.txt')+s[s.index(' function blendRow',i):]
s=s.replace('j<=104','j<=192').replace('j/104','j/192')
s=s.replace('for(let [a,b,r] of warts){','''if(y>.12)for(let [a,b,r] of bumps){
   let du=.79*Math.atan2(Math.sin(u-a),Math.cos(u-a)),dv=y-b
   lump+=r*.65*Math.exp(-(du*du+dv*dv)/(r*r*.76))*smooth(.14,.29,y)
  }
  for(let [a,b,r] of warts){''')
s=s.replace('shape.computeVertexNormals();attach(hand,shape,wristSkin)',read('bend.txt'))
s=s.replace('for(let fn of fingers)', 'for(let fn of wrists)fn()\n for(let fn of fingers)')
s=s.replace('if(label===\'甲\' ||(label===\'臂掌\'||label===\'疣\'&&Math.abs(verts[j*3])>3)&&y<2.97)',"if(label==='甲'||label==='臂掌'||(label==='疣'&&Math.abs(verts[j*3])>3&&y<5.83))")
s=s.replace("s.vertexShader=flags+(m===stone", "s.vertexShader=flags+(type.includes('BRIDGE')?'attribute vec3 bindPoint;\\n':'')+(type.includes('BRIDGE')||m===stone")
s=s.replace("place=position;restN=normal;idlePose(transformed);')","place=position;restN=normal;idlePose(transformed);')\n  if(type.includes('BRIDGE'))s.vertexShader=s.vertexShader.replace('place=position;','place=bindPoint;')")
s=s.replace('R.shadowMap.autoUpdate=false','R.shadowMap.autoUpdate=true').replace('if(playing&&now-shadowTime>75){R.shadowMap.needsUpdate=true;shadowTime=now}','').replace('let shadowTime=0,last','let last')
s=s.replace('key.shadow.normalBias=.027;key.shadow.bias=-.0001','key.shadow.normalBias=.035;key.shadow.bias=-.00024;key.shadow.radius=2')
s=s.replace('shiny?.26:.61','shiny?.36:.64')
s=s.replace('float det=dot(dx,r1);','''float det=dot(dx,r1);
 heightV*=.52;''')
s=s.replace('vec3 fine=tex(p*.155);','vec3 fine=tex(p*.094);').replace('tex(p*.25).b','tex(p*.145).b').replace('vec3(.013,.36,.27)','vec3(.012,.14,.11)')
s=s.replace('new T.PerspectiveCamera(39,1,.06,100)','new T.PerspectiveCamera(39,1,.18,90)')
s=s.replace('normal=normalize(normal-sign(det)*(dFdx(heightV)*r1+dFdy(heightV)*r2)/max(abs(det),.0000001));','''vec3 perturb=sign(det)*(dFdx(heightV)*r1+dFdy(heightV)*r2)/max(abs(det),.0000001);
 normal=normalize(normal-perturb/max(1.,length(perturb)*3.4));''')
s=s.replace('R.setPixelRatio(Math.min(devicePixelRatio,1.5))','R.setPixelRatio(Math.max(1,Math.min(1.55,Math.max(devicePixelRatio,1.25),1840/innerWidth)))')
s=s.replace('let u=i*2.4,r=8+Math.random()*4','let u=i*2.4,r=8+Math.random()*4')
s=s.replace('const angle=upAxis.angleTo(axis),pivot=new V().crossVectors(upAxis,axis).normalize()','')
Path('hall.js').write_text(s,encoding='utf8')

