from pathlib import Path
p=Path('hall.js')
s=p.read_text(encoding='utf8').replace('let motes=',Path('temple.txt').read_text(encoding='utf-8-sig')+'\nlet motes=')
s=s.replace('o.userData.base=style(o.material,type)',"""o.userData.base=style(o.material,type)
 const depth=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking})
 depth.customProgramCacheKey=()=>type
 depth.onBeforeCompile=s=>{
 s.uniforms.phase=clock
 s.vertexShader=type.split(' ').map(x=>'#define '+x+'\\n').join('')+moveGLSL+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\\nidlePose(transformed);')
 }
 o.customDepthMaterial=depth""")
s=s.replace('let last=performance.now()','let shadowTime=0,last=performance.now()').replace('dust.rotation.y=','if(playing&&now-shadowTime>75){R.shadowMap.needsUpdate=true;shadowTime=now}dust.rotation.y=')
s=s.replace('smoothstep(2.27,2.44,v.z)','smoothstep(2.14,2.33,v.z)').replace('head=max(head,whisker);','head=max(head,smoothstep(2.13,2.33,v.z)*smoothstep(5.4,6.7,v.y));').replace('0x193135','0x112323').replace('0x111d21','0x10191c').replace('0x84deff,2.41','0x84deff,1.77')
s=s.replace('ctrl.maxDistance=Math.max(29,r+1)','ctrl.maxDistance=Math.max(29,25*Math.max(1,.93/cam.aspect))')
s=s.replace('let roof=scene.children.slice(startRoof);','let roof=scene.children.slice(startRoof);')
s=s.replace('let nav=',"style(stone,'BRASS');style(black,'BRASS');style(wood,'BRASS');let nav=")
s=s.replace("s.vertexShader=flags+moveGLSL","s.vertexShader=flags+(m===stone||m===black||m===wood?'void idlePose(inout vec3 v){}\\n':moveGLSL)").replace('m.customProgramCacheKey=()=>type',"m.customProgramCacheKey=()=>type+(m===stone||m===black||m===wood?'fixed':'')")
p.write_text(s,encoding='utf8')
