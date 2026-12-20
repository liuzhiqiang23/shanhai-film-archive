import * as T from 'three'

// Keep each leaf card bowed and fade in low-frequency wind at its outer tips.
export function canopyCard(mobile){
 const g=new T.PlaneGeometry(1,1,mobile?2:3,mobile?2:3)
 const pos=g.attributes.position
 for(let i=0;i<pos.count;i++){
  const x=pos.getX(i),y=pos.getY(i)
  pos.setZ(i,.123-.48*x*x-.56*y*y)
 }
 g.computeVertexNormals()
 return g
}
export function canopyLight(material,climate){
 material.customProgramCacheKey=()=>'bower'
 material.onBeforeCompile=sh=>{
  sh.uniforms.tWind=climate.clock
  sh.vertexShader='uniform float tWind; varying float sunTip;\n'+sh.vertexShader.replace('#include <begin_vertex>',`
   #include <begin_vertex>
   vec3 point=instanceMatrix[3].xyz;
   float a=point.x*.82+point.z*.48;
   float gust=sin(a+tWind*1.4)+.38*sin(a*2.46+tWind*2.6);
   float amp=dot(position.xy,position.xy)*.056;
   transformed.xy+=amp*gust*vec2(.63,.42);
   sunTip=smoothstep(.17,.92,uv.y)*.74+.26*uv.x;
  `)
  sh.fragmentShader='varying float sunTip;\n'+sh.fragmentShader.replace('#include <opaque_fragment>',`
   float backLight=1.-max(.0,dot(normal,normalize(vViewPosition)));
   outgoingLight=outgoingLight*(.74+.39*sunTip)+diffuseColor.rgb*vec3(.69,.83,.52)*(.08+.145*sunTip+.055*backLight)*hemisphereLights[0].skyColor;
   #include <opaque_fragment>
  `)
 }
}

// Instanced ribbons grow only on the lawn side of the promenade. The low
// meshes use a separate seed so they never affect traffic or planting layout.
export function lawnEdges(scene,cam,climate,mobile){
 let seed=5437322
 const rand=()=>((seed=seed*16807%2147483647)/2147483647)
 const g=new T.BufferGeometry(),p=[],colors=[],idx=[]
 for(let i=0;i<10;i++){
  const a=rand()*Math.PI*2,x=rand()*.23-.115,z=rand()*.23-.115,dx=Math.sin(a),dz=Math.cos(a)
  const w=.005+.009*rand(),h=.046+.101*rand(),arch=.019+.04*rand()
  let n=p.length/3
  for(const [t,s] of [[0,-1],[0,1],[.62,-.65],[.62,.65],[1,0]]){
   p.push(x+s*w*dx+t*t*arch*dz,h*t,z+s*w*dz-t*t*arch*dx)
   colors.push(.24+t*.75,.34+t*.72,.26+t*.47)
  }
  idx.push(n,n+1,n+2,n+1,n+3,n+2,n+2,n+3,n+4)
 }
 g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('color',new T.Float32BufferAttribute(colors,3))
 g.setAttribute('normal',new T.Float32BufferAttribute(Array.from({length:p.length},(_,i)=>i%3===1?1:0),3));g.setIndex(idx)
 const mat=new T.MeshLambertMaterial({side:T.DoubleSide,vertexColors:true})
 mat.onBeforeCompile=sh=>{
  sh.uniforms.wind=climate.clock
  sh.uniforms.frost=climate.snow
  sh.vertexShader='uniform float wind,frost;\n'+sh.vertexShader.replace('#include <begin_vertex>',`
   #include <begin_vertex>
   vec3 blade=instanceMatrix[3].xyz;
   transformed.y*=1.-smoothstep(13.,31.,length(blade-cameraPosition));
   transformed.x+=transformed.y*transformed.y*2.*sin(wind*1.91+blade.x*3.+blade.z);
  `)
  sh.fragmentShader='uniform float frost;\n'+sh.fragmentShader.replace('#include <normal_fragment_begin>','#include <normal_fragment_begin>\nnormal*=faceDirection;').replace('#include <color_fragment>','#include <color_fragment>\ndiffuseColor.rgb=mix(diffuseColor.rgb,vec3(.68,.77,.86),frost*.86);')
 }
 const groups=[],obj=new T.Object3D(),tint=new T.Color()
 const benches=[-197,-161,-119,-48,4,37,91,137,170]
 for(let x=-208;x<192;x+=16){
  const count=mobile?270:810,o=new T.InstancedMesh(g,mat,count)
  o.count=0
  for(let i=0;i<count;i++){
   let u=x+rand()*16,z=266.04+rand()**2*3.35
   if(Math.abs(u+82)<4||Math.abs(u-64)<10||Math.abs(u-188)<4||benches.some(b=>Math.abs(u-b)<1.9&&z<268.8))continue
   obj.position.set(u,.122,z);obj.scale.setScalar((.51+.55*rand())*(1.-.55*(z-266)/3.4))
   obj.rotation.y=rand()*6.28;obj.updateMatrix()
   o.setMatrixAt(o.count,obj.matrix);o.setColorAt(o.count++,tint.setHSL(.186+.082*rand(),.31+.27*rand(),.157+.132*rand()))
  }
  o.receiveShadow=true;scene.add(o);groups.push([x+8,o])
 }
 return ()=>{for(const [x,o] of groups)o.visible=Math.abs(cam.position.x-x)<42&&Math.abs(cam.position.z-267)<34&&cam.position.y<31}
}
