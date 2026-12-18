const surfaceParts=[],fingers=[],wristSkin=mat(0x9f5743,.02,.54),horn=mat(0xbd7951,.08,.4)
function attach(parent,g,m,x=0,y=0,z=0){
 const o=new T.Mesh(g,m);parent.add(o);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true
 o.userData.base=m;o.userData.plaster=clay;surfaceParts.push(o);return o
}
const sphere=new T.SphereGeometry(1,32,22)
function oval(p,m,x,y,z,a,b,c){let o=attach(p,sphere,m,x,y,z);o.scale.set(a,b,c);return o}
for(const side of [-1,1]){
 let hand=rig[side].hand
 oval(hand,wristSkin,0,-.18,-.025,.675,.665,.555)
 oval(hand,wristSkin,0,-.48,-.013,.637,.456,.39)
 oval(hand,wristSkin,-side*.4,-.36,-.09,.306,.418,.34)
 let band=attach(hand,new T.TorusGeometry(.586,.091,12,60),mat(0x562c20),0,.036,-.04)
 band.rotation.x=pi/2;band.scale.y=.956
 for(let y of [-.024,.112]){let b=attach(hand,new T.TorusGeometry(.641,.023,10,64),gold,0,y,-.04);b.rotation.x=pi/2;b.scale.y=.949}
 for(let k=0;k<4;k++){
  let g=new T.PlaneGeometry(1,1,20,32),o=attach(hand,g,wristSkin),nail=oval(hand,horn,0,0,0,.107,.143,.038)
  o.frustumCulled=false
  let x=(k-1)*.391,thumb=k===3,L=[1.62,1.73,1.52,1.28][k]
  let loose=thumb?[[-.39,-.21,-.03],[-.59,-.45,.018],[-.723,-.72,.117],[-.834,-1,.178],[-.88,-1.21,.226]]:
    [[x,-.39,.025],[x*1.025,-.78,.113],[x*1.039,-1.068,.098],[x*1.04,-L+.212,.012],[x*.978,-L,-.098]]
  let closed=thumb?[[-.38,-.19,-.17],[-.528,-.48,-.337],[-.50,-.72,-.376],[-.424,-.928,-.343],[-.314,-1.092,-.286]]:
    [[x,-.423,.192],[x,-.79,.32],[x,-1.138,.341],[x,-1.383,.154],[x,-1.369,-.118]]
  let pinch=thumb?[[-.399,-.215,-.02],[-.59,-.542,.109],[-.743,-.768,.209],[-.757,-1.036,.257],[-.718,-1.292,.27]]:
    k===0?[[-.35,-.396,.1],[-.334,-.677,.121],[-.29,-.905,.217],[-.289,-1.12,.251],[-.322,-1.305,.27]]:
    [[x,-.396,.1],[x,-.763,.17],[x,-1.02,.06],[x,-1.23,-.167],[x,-1.23,-.426]]
  let pts=loose.map(a=>new V(...a)),curve=new T.CatmullRomCurve3(pts)
  const attr=g.attributes.position
  fingers.push((grip,coin,time)=>{
   for(let j=0;j<5;j++){
    let v=pts[j].set(...loose[j])
    v.z-=(.042+.058*Math.sin(time*1.88+k*.39+side))*j*j/16
    v.lerp(new V(...closed[j]),grip).lerp(new V(...pinch[j]),coin);v.x*=side
   }
   let across=new V(side,0,0)
   for(let j=0;j<=32;j++){
    let u=j/32,t=Math.min(1,u/.84),p=curve.getPoint(t),d=curve.getTangent(t)
    across.addScaledVector(d,-across.dot(d)).normalize()
    let other=new V().crossVectors(d,across).normalize()
    let rad=(thumb?.234:.211)-t*(thumb?.073:.055)+.008*Math.cos(t*8*pi)
    rad-=.009*Math.exp(-(((t-.73)*65)**2))
    if(j===25){
      let outward=other.clone().multiplyScalar(side)
      if(thumb)outward.copy(across).negate()
      nail.position.copy(p).addScaledVector(outward,rad-.012)
      nail.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(new V().crossVectors(d,outward),d,outward))
    }
    if(u>.84){let a=(u-.84)*pi/.32;p.addScaledVector(d,rad*Math.sin(a));rad*=Math.cos(a)}
    for(let i=0;i<=20;i++){
     let angle=i*pi/10,r=p.clone().addScaledVector(across,Math.cos(angle)*rad).addScaledVector(other,Math.sin(angle)*rad)
     if(grip>.01&&side===-1){
      let dist=Math.hypot(r.y+1.065,r.z)
      if(dist<.134){let a=Math.atan2(r.z,r.y+1.065);r.y=-1.065+.134*Math.cos(a);r.z=.134*Math.sin(a)}
     }
     if(coin>.01&&side===1&&Math.hypot(r.y+1.553,r.z-.27)<.445){
       r.x=thumb?Math.min(-.565,r.x):Math.max(-.475,r.x)
     }
     attr.setXYZ(j*21+i,r.x,r.y,r.z)
    }
   }
   attr.needsUpdate=true;g.computeVertexNormals()
  })
 }
}
let token=new T.Group();rig[1].hand.add(token)
token.position.set(-.52,-1.553,.27);token.rotation.y=pi/2
let metal=attach(token,coinG,gold,0,0,-.025);metal.rotation.x=pi/2;metal.scale.setScalar(1.38)
for(let z of [-.032,.032])attach(token,new T.TorusGeometry(.381,.012,8,52),gold,0,0,z)
const bar=new T.Group();scene.add(bar)
attach(bar,new T.CylinderGeometry(.133,.133,1.46,36),mat(0x572316),0,0,0).rotation.z=pi/2
for(let s of [-1,1]){
 attach(bar,new T.CylinderGeometry(.16,.16,.104,24),gold,.694*s,0,0).rotation.z=pi/2
 let arch=new T.CatmullRomCurve3([new V(.709*s,0,0),new V(.733*s,-.42,0),new V(.55*s,-.739,0),new V(.22*s,-.843,0)])
 attach(bar,new T.TubeGeometry(arch,28,.039,10,false),gold)
}
attach(bar,new T.CylinderGeometry(.284,.246,.14,28),gold,0,-.865,0)
const grab=new V(0,-1.065,0),rack=new V(-3.11,2.18,-1.77)
function setGrip(get,lift,hold,t){
 let {upper,fore,hand}=rig[-1]
 let target=hip.localToWorld(rack.clone().sub(hip.userData.origin))
 let swing=Math.sin(pi*lift)
 target.x+=.24*lift-1.93*swing
 target.z+=4.96*lift
 target.y+=2.17*lift+.113*swing
 let wrist=target.clone().sub(grab)
 if(get>0){
   let shoulder=upper.getWorldPosition(new V()),direction=wrist.clone().sub(shoulder)
   let l1=fore.position.length(),l2=hand.position.length(),distance=Math.min(direction.length(),l1+l2-.001)
   direction.normalize()
   let len=(distance*distance+l1*l1-l2*l2)/(2*distance)
   let pole=new V(-1.05,-.4,-.49)
   pole.addScaledVector(direction,-direction.dot(pole)).normalize()
   let elbow=shoulder.clone().addScaledVector(direction,len).addScaledVector(pole,Math.sqrt(Math.max(0,l1*l1-len*len)))
   function point(b,local,end){
     let dir=b.parent.worldToLocal(end.clone()).sub(b.position).normalize()
     b.quaternion.slerp(new T.Quaternion().setFromUnitVectors(local.clone().normalize(),dir),get)
     b.updateWorldMatrix(true,true)
   }
   point(upper,fore.position,elbow);point(fore,hand.position,wrist)
   hand.quaternion.slerp(fore.getWorldQuaternion(new T.Quaternion()).invert(),get)
   hand.updateWorldMatrix(true,true)
 }
 bar.position.copy(target).lerp(hand.localToWorld(grab.clone()),hold)
 bottle.position.copy(hip.worldToLocal(bar.position.clone().add(new V(0,-1.305,0))))
 bottle.rotation.set(0,0,0)
}

