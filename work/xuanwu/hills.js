import * as T from 'three'
import {scene,lite,snow,mesh} from './world.js'
import {x0,z0,width,height,step,elevation} from './data/hills.json'

// Mapzen Terrain Tiles (USGS). The lower slopes taper out beyond the
// easternmost mapped streets, whose decks share the park's local datum.
const S=T.MathUtils.smoothstep
const g=new T.PlaneGeometry(step*(width-1),step*(height-1),width-1,height-1)
g.rotateX(-Math.PI/2).translate(x0+step*(width-1)/2,0,z0+step*(height-1)/2)
const p=g.attributes.position,colors=new Float32Array(p.count*3)
let seed=10291
function rnd(){seed=Math.imul(seed,1664525)+1013904223|0;return (seed>>>0)/4294967296}
const c=new T.Color(),olive=new T.Color(0x61783e)
for(let i=0;i<p.count;i++){
 const x=p.getX(i),z=p.getZ(i),h=elevation[i]
 const edge=2610+430*(1-S(z,-2150,-1400))
 const blend=S(x,edge,edge+396)*S(z,-4800,-4300)*(1-S(z,4620,5180))*(1-S(x,9650,10592))
 const y=Math.max(0,h-22)*S(h,42,83)*blend
 p.setY(i,y-1)
 const patch=.38+.18*Math.sin(x*.017+Math.cos(z*.033))+.13*Math.cos(z*.021-x*.03)+.24*rnd()
 c.setHex(0x183d36).lerp(olive,patch).multiplyScalar(.69+S(h,45,379)*.44+rnd()*.19)
 c.toArray(colors,i*3)
}
g.setAttribute('color',new T.BufferAttribute(colors,3))
g.computeVertexNormals()
const m=new T.MeshLambertMaterial({vertexColors:true})
m.onBeforeCompile=sh=>{
 sh.uniforms.ice=snow
 sh.vertexShader=sh.vertexShader.replace('#include <fog_vertex>','#include <fog_vertex>\n vFogDepth*=.74;')
 sh.fragmentShader='uniform float ice;\n'+sh.fragmentShader.replace('#include <color_fragment>',
  '#include <color_fragment>\n diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.56,.63,.71),ice*.66);')
}
mesh(scene,g,m)
// Sample the same two triangles as the ground, so that crowns stay rooted
// on steep ridges. Vary their spacing separately from the park trees.
const geo=new T.IcosahedronGeometry(1,0)
geo.setAttribute('normal',geo.attributes.position.clone())
const tint=[]
for(let i=0;i<geo.attributes.position.count;i++){
 const t=.88+geo.attributes.position.getY(i)*.36
 tint.push(t,t,t)
}
geo.setAttribute('color',new T.Float32BufferAttribute(tint,3))
const eligible=[]
for(let i=0;i<p.count-width;i++)if(i%width<width-1&&p.getY(i)>9&&p.getX(i)<7700)eligible.push(i)
const count=lite?1:2,forest=new T.InstancedMesh(geo,m,count*eligible.length)
const tree=new T.Object3D()
let k=0
for(const i of eligible)for(let j=0;j<count;j++){
 const a=rnd(),b=rnd(),x=p.getX(i)+a*step,z=p.getZ(i)+b*step
 const n=a+b<=1?i:i+width+1,A=a+b<=1?a:1-a,B=a+b<=1?b:1-b,d=n===i?1:-1
 const y=(1-A-B)*p.getY(n)+A*p.getY(n+d)+B*p.getY(n+d*width)
 if(y<7)continue
 tree.position.set(x,y+2,z)
 tree.rotation.y=rnd()*Math.PI
 tree.scale.set(12+rnd()*12,6+rnd()*10,10+rnd()*13)
 tree.updateMatrix()
 forest.setMatrixAt(k,tree.matrix)
 forest.setColorAt(k++,c.fromArray(colors,n*3).multiplyScalar(.82+rnd()*.56))
}
forest.count=k
scene.add(forest)