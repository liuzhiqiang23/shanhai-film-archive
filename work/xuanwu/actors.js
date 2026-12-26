import * as T from 'three'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
import {clone} from 'three/addons/utils/SkeletonUtils.js'
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js'
import hannah from './actors/hannah.glb'
import mei from './actors/mei.glb'
import ethan from './actors/ethan.glb'
import leo from './actors/leo.glb'
import carlos from './actors/carlos.glb'
import emma from './actors/emma.glb'

const V=T.Vector3,Q=T.Quaternion,loader=new GLTFLoader()
function aim(b,child,goal){
 b.updateWorldMatrix(true,false)
 const p=b.getWorldPosition(new V()),start=child.getWorldPosition(new V()).sub(p).normalize()
 const q=new Q().setFromUnitVectors(start,goal.clone().sub(p).normalize())
 b.quaternion.copy(b.parent.getWorldQuaternion(new Q()).invert().multiply(q).multiply(b.getWorldQuaternion(new Q())))
 b.updateWorldMatrix(false,true)
}
async function load(src){
 const str=atob(src.slice(src.indexOf(',')+1)),bytes=new Uint8Array(str.length)
 for(let i=0;i<str.length;i++)bytes[i]=str.charCodeAt(i)
 let {scene,animations}=await loader.parseAsync(bytes.buffer,'')
 const walk=animations.find(c=>c.name==='Walk'),idle=animations.find(c=>c.name==='Idle')
 let stride=1.32
 for(let clip of [walk,idle]){
  let hips=clip.tracks.find(v=>v.name.endsWith('Hips.position'))
  let v=hips.values,l=v.length
  if(clip===walk){
   stride=v[l-1]-v[2]
   let dx=v[l-3]-v[0],x=v[0],z=v[2]
   for(let i=0;i<l;i+=3){
    let p=hips.times[i/3]/walk.duration
    v[i]-=x+dx*p;v[i+2]-=z+stride*p
   }
  }
 }
 scene.traverse(o=>{
  if(!o.isMesh)return
  o.frustumCulled=false;o.receiveShadow=true
  let m=o.material
  if(m.name.endsWith('opacity')){m.alphaTest=.27;m.side=T.DoubleSide;m.alphaToCoverage=true;m.transparent=false;m.depthWrite=true}
  if(m.map)m.map.anisotropy=4
  if(m.normalMap)m.normalScale.multiplyScalar(.78)
  m.roughness=m.name.endsWith('_head')?.63:.90
 })
 const skin=scene.getObjectByName('Body').geometry
 const neutral=new T.BufferGeometry()
 neutral.index=skin.index
 neutral.attributes={...skin.attributes}
 return {skin,neutral,scene,walk,idle,stride,talk:animations.find(c=>c.name==='Talk')}
}
function actor(data,id){
 const root=clone(data.scene),mixer=new T.AnimationMixer(root)
 const bone=name=>root.getObjectByName('mixamorig'+name)
 const pelvis=bone('Hips'),spine=bone('Spine2'),neck=bone('Neck')
 const winter={value:0},jacket={value:new T.Color()}
 const face=root.getObjectByName('Body')
 const outfits=[]
 root.traverse(o=>{
  if(!o.isMesh)return
  o.material=o.material.clone()
  if(o.material.name.endsWith('_head')){
   o.material.customProgramCacheKey=()=> 'porcelain'
   o.material.onBeforeCompile=sh=>{
    sh.fragmentShader=sh.fragmentShader.replace('#include <opaque_fragment>',`
     vec3 skin=diffuseColor.rgb;
     float flesh=smoothstep(.013,.099,skin.r-skin.b);
     float contour=pow(1.-clamp(dot(normal,normalize(vViewPosition)),0.,1.),2.);
     outgoingLight+=skin*hemisphereLights[0].skyColor*(flesh*vec3(.089,.061,.056)+contour*vec3(.19,.097,.063));
     #include <opaque_fragment>
    `)
   }
  }
  if(o.name.startsWith('Outfit')){
   outfits.push(o.material)
   o.material.customProgramCacheKey=()=> 'outfit-'+o.material.name
   o.material.onBeforeCompile=sh=>{
    Object.assign(sh.uniforms,{winter,jacket})
    sh.vertexShader='uniform float winter; varying vec3 restPose;\n'+sh.vertexShader.replace('#include <begin_vertex>',`
     #include <begin_vertex>
     restPose=position;
     float sleeve=smoothstep(.09,.21,position.y)*(1.-smoothstep(1.41,1.52,position.y));
     transformed+=normal*(winter*.012*sleeve);
    `)
    sh.fragmentShader='uniform float winter; uniform vec3 jacket; varying vec3 restPose;\n'+sh.fragmentShader.replace('#include <color_fragment>',`
     #include <color_fragment>
     vec3 dye=diffuseColor.rgb;
     float y0=restPose.y;
     float yarn=dot(dye,vec3(.30,.55,.15));
     float clothMask=${o.material.name.startsWith('f003')?'smoothstep(.012,.048,dye.b-dye.g)':o.material.name.startsWith('f006')?'smoothstep(.018,.06,dye.g-dye.r)*(1.-smoothstep(.0,.045,dye.b-dye.g))':o.material.name.startsWith('m002')?'(1.-smoothstep(.075,.16,dye.r-dye.g))': '1.-smoothstep(.004,.032,dye.r-dye.b)'};
     float level=${o.material.name.startsWith('m002')?'1.57':o.material.name.startsWith('f006')?'3.4':o.material.name.startsWith('m013')?'8.6':'6.1'};
     clothMask*=smoothstep(.655,.81,y0);
     ${/^(f001|m011)/.test(o.material.name)?'clothMask=0.;':''}
     diffuseColor.rgb=mix(dye,jacket*min(yarn*level,1.67),clothMask);
     if(winter>.5){
      float y=restPose.y;
      float cloth=.84+.21*length(diffuseColor.rgb);
      vec3 hue=y<.907?vec3(.052,.077,.109):jacket;
      if(y>.9&&abs(restPose.x)<.004)hue*=.41;
      hue*=.937+.07*smoothstep(.0,.07,fract(y*10.3));
      hue*=.84+.22*min(1.,3.*yarn)+.043*sin(121.*y+sin(restPose.x*45.)*3.);
      hue*=1.-.25*exp(-abs(sin(14.*y))*12.);
      float mask=smoothstep(.096,.184,y)*(1.-smoothstep(1.372,1.48,y)*(1.-smoothstep(.061,.115,abs(restPose.x))));
      diffuseColor.rgb=mix(diffuseColor.rgb,hue*cloth,mask);
     }
    `)
   }
  }
 })
 const frame=new T.Group()
 frame.add(root)
 const walk=mixer.clipAction(data.walk),idle=mixer.clipAction(data.idle),talk=mixer.clipAction(data.talk)
 const limbs=['Left','Right'].map((side,i)=>({
  upper:bone(side+'UpLeg'),shin:bone(side+'Leg'),foot:bone(side+'Foot'),toe:bone(side+'ToeBase'),
  arm:bone(side+'Arm'),elbow:bone(side+'ForeArm'),hand:bone(side+'Hand'),s:i===0?1:-1
 }))
  // Draw a single translucent footprint from the moving joints, avoiding repeated dark blending at elbows.
 const canvas=document.createElement('canvas')
 canvas.width=canvas.height=160
 const g=canvas.getContext('2d'),map=new T.CanvasTexture(canvas)
 map.generateMipmaps=false;map.minFilter=T.LinearFilter
 const drop=new T.Mesh(new T.PlaneGeometry(5.2,5.2),new T.MeshBasicMaterial({map,color:0x16243a,transparent:true,opacity:.39,depthWrite:false}))
 drop.rotation.x=-Math.PI/2
 frame.add(drop)
 const torso=bone('Spine'),head=bone('Head')
 const gripBones=['Index','Middle','Ring','Pinky','Thumb'].map(f=>[1,2,3].map(n=>bone('RightHand'+f+n)))
 function grip(b){
  // The handle runs from the little finger to the index finger, across the palm.
  const forward=new V(.026,.205,.96).normalize(),up=new V(0,1,0)
  const inward=up.clone().cross(forward).normalize()
  const knuckle=forward.clone().cross(inward)
  b.hand.quaternion.copy(b.hand.parent.getWorldQuaternion(new Q()).invert().multiply(new Q().setFromRotationMatrix(new T.Matrix4().makeBasis(forward,inward,knuckle))))
  for(const [j,row] of gripBones.entries()){
   if(j===4){row[1].rotateZ(.25);row[2].rotateZ(.46);continue}
   for(let i=0;i<3;i++)row[i].rotation.set(0,(j-1.5)*.031,[1.21,1.27,.91][i]+.031*j)
  }
  b.hand.updateWorldMatrix(false,true)
  return b.hand.localToWorld(new V(.081,.034,-.006))
 }
 function groundShade(a,light,distance){
  drop.visible=distance<37
  if(!drop.visible)return
  let dx=[.92,1.87,.16][light],dz=[-.57,-1.2,-.1][light]
  let u=dx*Math.cos(a)-dz*Math.sin(a),v=dx*Math.sin(a)+dz*Math.cos(a)
  frame.updateMatrixWorld(true)
  let back=frame.matrixWorld.clone().invert()
  g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,160,160)
  g.setTransform(30,0,0,30,80+u*22,80+v*22)
  g.lineCap='round';g.strokeStyle='#fff'
  function plot(b){
   const w=b.getWorldPosition(new V()).applyMatrix4(back)
   return [w.x-w.y*u,w.z-w.y*v]
  }
  function path(b,c,r){g.lineWidth=r;g.beginPath();g.moveTo(...plot(b));g.lineTo(...plot(c));g.stroke()}
  path(pelvis,spine,.356);path(spine,neck,.265);path(neck,head,.193)
  let [x,z]=plot(head);g.lineWidth=.209;g.beginPath();g.moveTo(x,z);g.lineTo(x-u*.153,z-v*.153);g.stroke()
  for(let b of limbs){
   path(b.upper,b.shin,.144);path(b.shin,b.foot,.114);path(b.foot,b.toe,.104)
   path(b.arm,b.elbow,.107);path(b.elbow,b.hand,.084)
  }
  drop.position.set(-u*.733,.01,-v*.733)
  map.needsUpdate=true
 }

 const pack=new T.Group(),fabric=new T.MeshStandardMaterial({color:[0x24384b,0x714539,0x39382e,0x585368][id%4],roughness:.92})
 function pocket(w,h,d,y,z,r,m){let o=new T.Mesh(new RoundedBoxGeometry(w,h,d,2,r),m);o.position.set(0,y,z);pack.add(o)}
 pocket(.297,.404,.158,0,-.182,.063,fabric)
 pocket(.249,.17,.082,-.079,-.251,.034,fabric)
 pocket(.185,.007,.009,-.028,-.293,.002,new T.MeshStandardMaterial({color:0xb39579}))
 for(let a of [-1,1]){
  let path=new T.CatmullRomCurve3([[.079,.18,-.136],[.115,.205,-.036],[.128,.186,.081],[.137,.1,.134],[.151,-.054,.117],[.169,-.146,-.035],[.125,-.147,-.179]].map(([x,y,z])=>new V(a*x,y,z)))
  pack.add(new T.Mesh(new T.TubeGeometry(path,22,.016,6,false),fabric))
 }
 frame.add(pack)
 const hood=new T.Group(),canopy=new T.MeshStandardMaterial({side:T.DoubleSide,roughness:.54})
 const rim=new T.MeshStandardMaterial({color:0x3e4143,roughness:.35})
 const profile=[new T.Vector2(.523,-.01),new T.Vector2(.47,.083),new T.Vector2(.386,.153),new T.Vector2(.225,.192),new T.Vector2(.001,.222)]
 const skin=new T.LatheGeometry(profile,10)
 const cover=new T.Mesh(skin,canopy)
 const ribs=[]
 for(let i=0;i<10;i++)for(let j=1;j<profile.length;j++)for(let n of [j-1,j]){
  let v=profile[n],a=i*Math.PI/5
  ribs.push(Math.sin(a)*v.x,v.y-.004,Math.cos(a)*v.x)
 }
 const ribGeo=new T.BufferGeometry()
 ribGeo.setAttribute('position',new T.Float32BufferAttribute(ribs,3))
 hood.add(new T.LineSegments(ribGeo,new T.LineBasicMaterial({color:0x26323a})))
 hood.add(cover)
 const shaft=new T.Mesh(new T.CylinderGeometry(.008,.008,1,7),rim)
 hood.add(shaft)
 const hook=new T.Mesh(new T.CylinderGeometry(.017,.017,.177,8),rim)
 hood.add(hook)
 const stud=new T.Mesh(new T.CylinderGeometry(.008,.015,.068,8),rim)
 stud.position.y=.238;hood.add(stud)
 frame.add(hood)
 const scarf=new T.Mesh(new T.TorusGeometry(.094,.037,12,28),new T.MeshStandardMaterial({color:[0xb99560,0xc8b6a3,0x626677,0x913c38][id%4]}))
 scarf.rotation.x=Math.PI/2+.14
 scarf.scale.set(1,1.005,1.43)
 frame.add(scarf)
 walk.play();idle.play();talk.play()
 function pose(x,y,z,a,h,p,t,light,distance,weather){
  const m=p.motion,weight=m?.blend||0
  face.geometry=distance>15?data.neutral:data.skin
  for(let m of outfits)m.color.set(0xffffff)
  fabric.color.set(p.bag)
  scarf.material.color.set([0xb99560,0xc8b6a3,0x626677,0x913c38][p.serial%4])
  winter.value=+(weather===2)
  jacket.value.set(p.shirt)
  scarf.visible=!!winter.value
  hood.visible=!!(m||p.pair)&&weather===1
  // The animation phase belongs to the walker, not to a temporarily assigned mesh.
  walk.setEffectiveWeight(weight)
  const turn=p.chat?T.MathUtils.smoothstep((p.serial%2?1:-1)*(Math.sin(t*.93)+.32*Math.sin(1.81*t)),.02,.64):0
  const gesture=(.11+.63*turn)*(p.chat&&weather!==1?1:0)
  talk.setEffectiveWeight(gesture)
  talk.time=(t*.89+p.phase*data.talk.duration)%data.talk.duration
  idle.setEffectiveWeight(1-weight-gesture)
  walk.time=((m?.dist||0)/(data.stride*h)+p.phase)%1*data.walk.duration
  idle.time=(t+p.phase*data.idle.duration)%data.idle.duration
  mixer.update(0)
  const phase=p.phase*5.6
  if(face?.morphTargetInfluences&&distance<15){
   const pulse=(t+phase)%(2.84+1.68*p.phase)
   const blink=Math.exp(-((pulse-.32)**2)*393)
   const smile=.105+.093*Math.sin(t*.86+phase)+(p.chat?.26:0)
   const gaze=.154*Math.tanh(3*Math.sin(t*1.13+phase)+.9*Math.sin(3.9*t))*(p.chat?.43:1)
   const nod=.059*(Math.sin(t*1.71+phase)+.41)+(p.tilt||0)*.86
   const jaw=turn*(.105+.083*Math.sin(17*t+phase)+.046*Math.cos(26*t))*(.72+.28*Math.cos(4.47*t))
   const shapes=face.morphTargetDictionary,weights=face.morphTargetInfluences
   for(const side of ['Left','Right']){
    weights[shapes['eyeBlink'+side]]=blink
    weights[shapes['mouthSmile'+side]]=smile*(1.-jaw)
    const q=(side==='Left'?1:-1)*gaze
    weights[shapes['eyeLookIn'+side]]=Math.max(0,-q)
    weights[shapes['eyeLookOut'+side]]=Math.max(0,q)
    weights[shapes['eyeLookDown'+side]]=Math.max(0,nod)
    weights[shapes['eyeLookUp'+side]]=Math.max(0,-nod)
    weights[shapes['cheekSquint'+side]]=.32*smile+.05*blink
    weights[shapes['browOuterUp'+side]]=.12*turn+.046*(1+Math.cos(t*2.89+phase))
    weights[shapes['mouthStretch'+side]]=turn*.069*(1+Math.sin(12*t+phase))
   }
   weights[shapes.browInnerUp]=.07+.06*Math.cos(t*.72+phase)
   weights[shapes.jawOpen]=Math.max(0,jaw)
   weights[shapes.mouthFunnel]=.105*turn*(1+Math.cos(14*t+phase))
   weights[shapes.mouthClose]=.123*turn*Math.max(0,Math.cos(18*t+phase))
  }
  // Solve in character space before applying the path's world transform.
  frame.position.set(0,0,0);frame.rotation.set(0,0,0);frame.scale.setScalar(1);root.position.set(0,0,0)
  frame.updateMatrixWorld(true)
  if(p.sit){
   pelvis.position.set(0,.534/h,.044)
   spine.rotateZ(.065);neck.rotateZ(.065)
   root.updateMatrixWorld(true)
   for(const b of limbs){
    let s=Math.sign(b.upper.getWorldPosition(new V()).x)
    aim(b.upper,b.shin,new V(.126*s,.517/h,.458))
    aim(b.shin,b.foot,new V(.135*s,.104,.49))
    let tip=b.foot.getWorldPosition(new V()).add(new V(0,-.05,.166))
    aim(b.foot,b.toe,tip)
    aim(b.arm,b.elbow,new V(.233*s,.688/h,.211))
    aim(b.elbow,b.hand,new V(.109*s,.645/h,.446))
   }
  }
  if(m){
   // Look into bends and check the crossing while waiting.
   const [x1,z1]=m.route.sample(m.s+1.25)
   const turn=Math.sin(Math.atan2(x1-m.x,z1-m.z)-a)
   const glance=Math.sin(t*.68+phase)*(.24-.148*weight)+.14*Math.sin(.31*t+phase)**7
   neck.rotateOnWorldAxis(new V(0,1,0).applyQuaternion(neck.parent.getWorldQuaternion(new Q()).invert()),.26*turn+glance)
   root.updateMatrixWorld(true)
  }
  if(!m)neck.rotateOnWorldAxis(new V(0,1,0).applyQuaternion(neck.parent.getWorldQuaternion(new Q()).invert()),Math.sin(t*.71+phase)*(p.chat?.066:.18)+(p.look||0))
  if(p.chat){
   const axis=new V(1,0,0).applyQuaternion(neck.parent.getWorldQuaternion(new Q()).invert())
   neck.rotateOnWorldAxis(axis,(1.-turn)*.072*Math.sin(t*5.13+phase)*Math.sin(t*1.42)**4+(p.tilt||0))
   root.updateMatrixWorld(true)
  }
  if(hood.visible){
   const b=limbs[1],arm=b.arm.getWorldPosition(new V())
   let side=Math.sign(arm.x)
   aim(b.arm,b.elbow,new V(.245*side,arm.y-.281,.135))
   aim(b.elbow,b.hand,new V(.202*side,arm.y-.114,.311))
   const hand=grip(b)
   let tip=head.getWorldPosition(new V())
   tip.set(tip.x+.124*side,tip.y+.391,tip.z+.245)
   let axis=tip.clone().sub(hand),length=axis.length()
   hood.position.copy(tip)
   hood.quaternion.setFromUnitVectors(new V(0,1,0),axis.normalize())
   shaft.scale.y=length+.209;shaft.position.y=(.21-length)*.5
   hook.position.y=-length
   canopy.color.set([0x476e86,0x99422e,0xc49242,0x274b4f,0x696185][p.serial%5])
  }
  let low=1
  for(let b of limbs){
   low=Math.min(low,b.foot.getWorldPosition(new V()).y-.085,b.toe.getWorldPosition(new V()).y-.038)
  }
  root.position.y=T.MathUtils.clamp(-low,-.072,.087)
  if(scarf.visible){
   scarf.position.copy(neck.getWorldPosition(new V()))
   scarf.position.y+=root.position.y-.044
  }
  if(hood.visible)hood.position.y+=root.position.y
  pack.visible=p.pack&&!p.sit&&p.span>0
  if(pack.visible){
   pack.position.copy(spine.getWorldPosition(new V()))
   pack.position.z-=.015;pack.position.y-=.006;pack.rotation.set(.088,.044*weight*Math.sin(walk.time*5.236),.02*weight*Math.cos(walk.time*5.236))
  }
  groundShade(a,light,distance)
  frame.scale.setScalar(h);frame.position.set(x,y+.008,z);frame.rotation.y=a;frame.visible=true
  frame.updateMatrixWorld(true)
 }
 return {frame,pose}
}
export function students(scene,cam){
 const pools=[],src=[mei,ethan,hannah,leo,emma,carlos]
 let used=0
 Promise.all(src.map(load)).then(models=>{
  models.forEach(data=>pools.push({data,actors:[],count:0}))
  document.querySelector('canvas').dataset.actors='ready'
 }).catch(e=>console.error(e))
 return {
  begin(){used=0;for(let pool of pools){pool.count=0;for(let a of pool.actors)a.frame.visible=false}},
  draw(p,x,y,z,a,h,t,light,weather){
   if(!pools.length||used>=26)return false
   const d=(cam.position.x-x)**2+(cam.position.z-z)**2+(cam.position.y-y)**2
   if(d>65*65||d<.13)return false
   let pool=pools[p.model??(p.serial%pools.length)],i=pool.count++
   if(!pool.actors[i]){
    let item=actor(pool.data,i*5+1)
    pool.actors.push(item);scene.add(item.frame)
   }
   pool.actors[i].pose(x,y,z,a,h,p,t,light,Math.sqrt(d),weather)
   used++
   return true
  }
 }
}
