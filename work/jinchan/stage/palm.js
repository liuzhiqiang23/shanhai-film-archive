 // continuous dorsal surface, thenar pad and carpal folds
 const warts=Array.from({length:72},()=>[rand()*tau,rand()*.82+.145,.012+.044*rand()**3])
 const rows=[[-.921,.04,.025,.014],[-.85,.38,.223,.027],[-.72,.585,.341,.04],[-.56,.654,.437,.035],[-.34,.67,.486,.018],[-.08,.624,.518,-.009],[.13,.587,.543,-.062],[.34,.586,.533,-.122],[.49,.451,.415,-.178],[.59,.09,.11,-.2]]
 const shape=new T.PlaneGeometry(1,1,120,104),attrP=shape.attributes.position
 function blendRow(t,k){
   let f=t*(rows.length-1),i=Math.min(rows.length-2,Math.floor(f)),r=f-i
   let a=rows[Math.max(0,i-1)][k],b=rows[i][k],c=rows[i+1][k],d=rows[Math.min(rows.length-1,i+2)][k]
   return b+.5*r*(c-a+r*(2*a-5*b+4*c-d+r*(3*(b-c)+d-a)))
 }
 for(let j=0;j<=104;j++)for(let i=0;i<=120;i++){
  let t=j/104,u=tau*i/120,y=blendRow(t,0),x=blendRow(t,1)*Math.sin(u),z=blendRow(t,2)*Math.cos(u)+blendRow(t,3)
  let back=Math.max(0,Math.cos(u)),lump=0
  for(let [a,b,r] of warts){
   let du=.59*Math.atan2(Math.sin(u-a),Math.cos(u-a)),dv=(t-b)*1.45
   lump+=r*.59*Math.exp(-(du*du+dv*dv)/(r*r*.68))
  }
  for(let q of [-.39,0,.39]){
   let r=x-q*(1-.19*(y+.56))
   z+=back*(.061*Math.exp(-r*r*49-(y+.582)**2*67)+.029*Math.exp(-r*r*92-(y+.34)**2*7))
  }
  for(let h of [.055,.106,.18])lump-=.014*Math.exp(-(((y-h+.042*Math.sin(3*u)+.009*Math.sin(11*u))*82)**2))
  let pad=Math.exp(-((x*side+.43)**2*12+(y+.39)**2*14))
  attrP.setXYZ(j*121+i,x+Math.sin(u)*lump-side*.094*pad,y,z+Math.cos(u)*lump-.049*pad)
 }
 shape.computeVertexNormals();attach(hand,shape,wristSkin)
 const thumbPad=oval(hand,wristSkin,-side*.41,-.385,-.055,.286,.394,.319)
 thumbPad.rotation.z=-side*.49

