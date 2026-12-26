import {surfaces,weatherCoat} from './surfaces.js'
import * as T from 'three'
import park from './data/park.json'
import grass from './maps/grass.webp'
import path from './maps/path.webp'
import tiles from './maps/roof.webp'
import brick from './maps/brick.webp'
import road from './maps/road.webp'
import clouds from './maps/sky.webp'

export const scene=new T.Scene(), V=T.Vector3, pi=Math.PI, tau=2*pi
export const lerp=T.MathUtils.lerp, clamp=T.MathUtils.clamp
export const small=matchMedia('(max-width: 760px), (pointer:coarse)').matches
export const params=new URLSearchParams(location.search)
export const lite=params.get('quality')==='lite'||(small&&params.get('quality')!=='high')
export const renderer=new T.WebGLRenderer({antialias:!lite,alpha:false,powerPreference:'high-performance'})
document.querySelector('main').append(renderer.domElement)
export const camera=new T.PerspectiveCamera(48,1,.26,15500)
let seed=921765
export function rand(){seed=Math.imul(1664525,seed)+1013904223|0;return (seed>>>0)/4294967296}
export const pick=a=>a[Math.floor(rand()*a.length)]
export const clock={value:0},night={value:0},snow={value:0},wet={value:0}
export const glow=new T.MeshBasicMaterial({color:0xffc473})
export function texture(url,scale=1){
 const tex=new T.TextureLoader().load(url)
 tex.colorSpace=T.SRGBColorSpace
 tex.wrapS=tex.wrapT=T.RepeatWrapping
 tex.repeat.setScalar(scale)
 tex.anisotropy=lite?4:16
 return tex
}
export function mat(color,map){
 return new T.MeshLambertMaterial({color,map:map||null,side:T.DoubleSide})
}
export function mesh(parent,geo,material,x=0,y=0,z=0){
 const item=new T.Mesh(geo,material)
 parent.add(item);item.position.set(x,y,z);return item
}
export function group(parent,x=0,y=0,z=0,angle=0){
 const g=new T.Group()
 parent.add(g);g.position.set(x,y,z);g.rotation.y=angle
 return g
}
const cube=new T.BoxGeometry(),round=new T.CylinderGeometry(.5,.5,1,12),orb=new T.SphereGeometry(.5,10,7)
const materials=new Map()
function form(parent,shape,color,x,y,z,w,h,d,yaw=0){
 if(!color.isMaterial&&!materials.has(color))materials.set(color,mat(color))
 const item=mesh(parent,shape,color.isMaterial?color:materials.get(color),x,y,z)
 item.rotation.y=yaw;item.scale.set(w,h,d)
 return item
}
export const block=(g,...args)=>form(g,cube,...args)
export const ball=(g,...args)=>form(g,orb,...args)
export const cyl=(g,color,x,y,z,d,h)=>form(g,round,color,x,y,z,d,h,d)
export function beam(g,color,a,b,d){
 const v=new V(...a),w=new V(...b),m=v.clone().lerp(w,.5)
 const it=cyl(g,color,m.x,m.y,m.z,d,v.distanceTo(w))
 it.quaternion.setFromUnitVectors(new V(0,1,0),w.sub(v).normalize())
 return it
}
// Group repeated parts by geometry/material so balusters and latticework share draw calls.
export function batch(g){
 g.updateWorldMatrix(true,true)
 const inv=g.matrixWorld.clone().invert(),all=new Map()
 g.traverse(o=>{
  if(!o.isMesh)return
  const key=o.geometry.id+':'+o.material.id
  if(!all.has(key))all.set(key,{geo:o.geometry,m:o.material,poses:[]})
  all.get(key).poses.push(o.matrixWorld.clone().premultiply(inv))
 })
 g.clear()
 for(const {geo,m,poses} of all.values()){
  const pack=new T.InstancedMesh(geo,m,poses.length)
  poses.forEach((a,i)=>pack.setMatrixAt(i,a))
  g.add(pack)
 }
}
export class Surface{
 constructor(){this.points=[];this.tex=[];this.index=[]}
 quad(a,b,c,d,u=1,v=1){
  const i=this.points.length/3
  this.points.push(...a,...b,...c,...d)
  this.tex.push(0,0,u,0,u,v,0,v)
  this.index.push(i,i+1,i+2,i,i+2,i+3)
 }
 cap(outline,holes,y,scale=1){
  const loop=p=>p.map(([x,z])=>new T.Vector2(x,z))
  const rim=loop(outline),cuts=holes.map(loop)
  const idx=T.ShapeUtils.triangulateShape(rim,cuts),k=this.points.length/3
  for(const p of [rim,...cuts])for(const v of p){this.points.push(v.x,y,v.y);this.tex.push(v.x*scale,v.y*scale)}
  for(const [a,b,c] of idx)this.index.push(k+a,k+c,k+b)
 }
 draw(m,g=scene){
  const geo=new T.BufferGeometry()
  geo.setAttribute('position',new T.Float32BufferAttribute(this.points,3))
  geo.setAttribute('uv',new T.Float32BufferAttribute(this.tex,2))
  geo.setIndex(this.index);geo.computeVertexNormals()
  return mesh(g,geo,m)
 }
}
export const climate=weatherCoat(wet,snow,clock,lite)
export const {asphalt:pavement,paving:stone,sodMat:turf,masonry,limestone,terra:tile,bark,pavingLight}=surfaces(texture,climate,texture(brick),texture(road),texture(path),texture(grass),lite)
tile.color.set(0x5a746c);stone.color.set(0xd2c5b1);bark.color.set(0x554637)
limestone.color.set(0xded8c4)
export const skyMap=texture(clouds)

export function eachLine(line,fn){
 for(let i=1;i<line.length;i++){
  const [x,z]=line[i-1],[u,v]=line[i],l=Math.hypot(u-x,v-z)
  if(l>.01)fn(x,z,u,v,l,Math.atan2(z-v,u-x),i)
 }
}
export {park}
