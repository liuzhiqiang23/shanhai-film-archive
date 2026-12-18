const face={value:new T.Vector4()}
const syllables=[
// start, vowel, end, openness, rounding, width
[.14,.316,.476,.77,.04,.31],[.459,.615,.84,.48,.82,-.27],
[1.18,1.31,1.47,.94,.06,.08],[1.46,1.62,1.82,.46,0,.66],
[2.78,2.91,3.05,.28,0,.83],[3.03,3.24,3.43,.41,0,.57],
[3.69,3.84,4,.55,.32,.05],[3.97,4.13,4.28,.43,.84,-.21],[4.27,4.44,4.61,.61,.08,.54],[4.55,4.722,4.86,.28,0,.78],
[5.13,5.29,5.54,.85,0,.08],[5.49,5.65,5.78,.41,.39,0],[5.73,5.86,6,.3,.03,.74],[5.97,6.092,6.29,.7,.33,.16],[6.23,6.46,6.71,.84,.23,.07]]
function diction(dt,time,isTalking,volume,effort){
 let open=0,round=0,wide=0
 if(isTalking)for(let [a,b,c,h,r,w] of syllables){
  let f=smooth(a-.055,b,time)*smooth(c+.081,b,time)
  open+=f*h;round+=f*r;wide+=f*w
 }
 const closed=isTalking?smooth(1.059,1.111,time)*smooth(1.202,1.148,time):0
 const target=new T.Vector4((.73*open+.27*volume)*(1-closed),round,wide-.28*closed,effort+.31*open)
 if(playing)face.value.lerp(target,1-Math.exp(-dt*28))
 return face.value.x
}
// Structural and bending springs on a circular hem proxy, damped cuff followers
const fabric=[]
function fabricPatch(g,start,end,kind){
 let a=g.attributes.position,base=a.array.slice(start*3,end*3)
 let n=kind==='流苏袍'?40:16,offset=new Float32Array(n),speed=offset.slice(),acc=offset.slice()
 let side=base[0]>0?1:-1,hem=kind==='流苏袍',lastPos=null,lastV=new V()
 let map=[]
 for(let i=0;i<base.length;i+=3){
  let x=base[i],y=base[i+1],z=base[i+2],u=((Math.atan2(hem?x:x-side*3.76,z)/tau+1)%1)*n
  let w=hem?smooth(3.04,1.34,y):smooth(6.6,4.72,y-.56*side*(x-side*3.7))
  if(w>.001)map.push([i,Math.floor(u),u%1,w])
 }
 fabric.push((dt)=>{
  if(!playing||dt<.00001)return
  dt=Math.min(.06,dt)
  let p=(hem?hip:rig[side].fore).getWorldPosition(new V())
  let vel=p.clone().sub(lastPos||p).divideScalar(dt),force=vel.clone().sub(lastV).divideScalar(dt).clampLength(0,21)
  lastV=vel;lastPos=p
  let sub=Math.ceil(dt*120),h=dt/sub
  for(let k=0;k<sub;k++){
   for(let j=0;j<n;j++){
    let ang=j*tau/n,c=Math.cos(ang),s=Math.sin(ang)
    let lap=offset[(j+n-1)%n]+offset[(j+1)%n]-2*offset[j]
    let bend=offset[(j+n-2)%n]+offset[(j+2)%n]-2*offset[j]
    let inertia=-.84*(force.x*s+force.z*c)-force.y*.18
    let leg=hem?Math.max(0,c)*Math.max(0,rig[s<0?-1:1].foot.getWorldPosition(new V()).z-p.z)*19:0
    acc[j]=inertia+leg+lap*155+bend*21-(hem?65:93)*offset[j]-8*speed[j]-(hem?1.1:2)
   }
   for(let j=0;j<n;j++){speed[j]+=acc[j]*h;offset[j]=T.MathUtils.clamp(offset[j]+speed[j]*h,hem?-.076:-.06,hem?.23:.118)}
  }
  for(let [i,j,u,w] of map){
   let d=(offset[j]*(1-u)+offset[(j+1)%n]*u)*w,ang=tau*(j+u)/n
   a.setXYZ(start+i/3,base[i]+d*Math.sin(ang),base[i+1]+.34*d,base[i+2]+d*Math.cos(ang))
  }
  a.needsUpdate=true
 })
}
