import * as T from 'three'
import {scene,texture,mat,lite,clock,snow} from './world.js'
import image from './maps/canopies.webp'
import shrub from './maps/shrub_02.bin'
import frond from './maps/shrub_03.bin'
import green from './maps/shrub_02.webp'
import fern from './maps/shrub_03.webp'

export const canopy=texture(image)
canopy.anisotropy=4
export function cell(geo,col,row){
 const uv=geo.attributes.uv
 for(let i=0;i<uv.count;i++)uv.setXY(i,(col+.006+.988*uv.getX(i))/3,(3-row+.006+.988*uv.getY(i))/4)
 return geo
}
// Indexed botanical meshes. Propagate wind by height to keep the lower
// leaves anchored. Protect mobile fill rate by limiting the viewing radius.
const patches=[]
export function cullPlants(eye){
 const radius=lite?52:86
 for(const [mesh,x,z] of patches)mesh.visible=(eye.x-x)**2+(eye.z-z)**2+eye.y**2<radius*radius
}
export function understory(places){
 const t=new T.Object3D(),color=new T.Color()
 for(const [i,binary,map] of [[0,shrub,green],[1,frond,fern]]){
  const v=new DataView(binary.buffer,binary.byteOffset,binary.byteLength)
  const tex=texture(map)
  tex.flipY=false;tex.anisotropy=4
  const m=mat(0xffffff,tex)
  m.alphaTest=.39;m.alphaToCoverage=!lite
  m.onBeforeCompile=sh=>{
   sh.uniforms.breeze=clock;sh.uniforms.frost=snow
   sh.vertexShader='uniform float breeze,frost;varying float shoot;\n'+sh.vertexShader.replace('#include <begin_vertex>',`
    #include <begin_vertex>
    vec3 base=instanceMatrix[3].xyz;
    shoot=position.y;
    transformed.x+=.065*shoot*shoot*sin(breeze*1.79+dot(base.xz,vec2(.7,.38)));
    transformed.y*=1.-.37*frost;
   `)
   sh.fragmentShader='varying float shoot;uniform float frost;\n'+sh.fragmentShader.replace('#include <map_fragment>',`
    #include <map_fragment>
    diffuseColor.rgb*=vec3(.74,1.04,.75)*(.44+shoot*.92);
    diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.58,.64,.71),frost*smoothstep(.42,1.,shoot));
   `).replace('#include <opaque_fragment>',`
    outgoingLight+=diffuseColor.rgb*hemisphereLights[0].skyColor*.081*shoot;
    #include <opaque_fragment>
   `)
  }
  let off=0
  for(let j=0;j<2;j++){
   const n=v.getUint32(off,true),ni=v.getUint32(off+4,true)
   off+=8
   const a=new Int16Array(binary.buffer,binary.byteOffset+off,n*8)
   off+=n*16
   const g=new T.BufferGeometry()
   const data=Float32Array.from(a,(v,k)=>v/(k%8<3?8192:k%8<6?32767:16384))
   const attrs=new T.InterleavedBuffer(data,8)
   for(const [key,l,start] of [['position',3,0],['normal',3,3],['uv',2,6]])g.setAttribute(key,new T.InterleavedBufferAttribute(attrs,l,start))
   g.setIndex(new T.BufferAttribute(new Uint16Array(binary.buffer,binary.byteOffset+off,ni),1))
   off+=2*ni
   const tiles=new Map()
   for(const [ix,pt] of places.entries()){
    if(pt[4]!==i||pt[5]!==j||(lite&&ix%3))continue
    const id=Math.floor(pt[0]/34)*10000+Math.floor(pt[1]/34)
    if(!tiles.has(id))tiles.set(id,[])
    tiles.get(id).push(pt)
   }
   for(const list of tiles.values()){
   const pack=new T.InstancedMesh(g,m,list.length)
   list.forEach(([x,z,h,r],idx)=>{
    t.position.set(x,1.577,z);t.scale.set(h*(i?1.44:1.03),h,h*(i?1.42:1.06));t.rotation.y=r;t.updateMatrix()
    pack.setMatrixAt(idx,t.matrix)
    pack.setColorAt(idx,color.setRGB(.78+.32*Math.sin(x),.9+.26*Math.sin(z),.85+.22*Math.sin(x-z)))
   })
   pack.receiveShadow=true;scene.add(pack)
   patches.push([pack,Math.floor(list[0][0]/34)*34+17,Math.floor(list[0][1]/34)*34+17])
   }
  }
 }
}
