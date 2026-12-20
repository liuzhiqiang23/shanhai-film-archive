// Local coordinates in metres. Keep the main corridors continuous at junctions.
export function campusRoads({road,path,loop}) {
 const {sin,cos,hypot,min}=Math
 // Short quadratic fillets on the inside of corners, retaining the two tangent points.
 function bend(p,r){
  let out=[p[0]]
  for(let i=1;i<p.length-1;i++){
   const [x,z]=p[i],ends=[p[i-1],p[i+1]].map(([u,v])=>{
    let f=min(.44,r/hypot(u-x,v-z))
    return [(u-x)*f,(v-z)*f]
   })
   for(let k=0;k<=6;k++){
    let t=k/6
    out.push([0,1].map(j=>[x,z][j]+ends[0][j]*(1-t)**2+ends[1][j]*t*t))
   }
  }
  return [...out,p[p.length-1]]
 }
 const main=(p,w=9,r=14)=>road(r?bend(p,r):p,w,0x7d8485,true)
 // A loop around the long lawn. Foot traffic can cross it without walking in the road.
 main([[-222,254],[205,254]])
 main([[-235,322],[205,322]])
 main([[205,238],[205,342]])
 main([[-82,322],[-82,454]],8)
 main([[-82,254],[-81,110]],7)
 main([[205,342],[231,425],[231,454],[-82,454],[-115,477],[-214,477],[-251,446],[-251,380],[-235,322],[-222,254],[-224,191],[-249,99]],8,24)
 main([[-82,454],[-82,547],[190,547],[219,518],[231,437]],7,18)
 main([[60,454],[60,547]],6)
 // Library service loop, outside the projecting wings and steps.
 main([[-224,191],[-297,175],[-425,175],[-425,371],[-393,388],[-251,388]],7,24)
 main([[-249,99],[-281,108],[-298,175]],6)
 path([[-222,254],[-276,254],[-276,242],[-285,242]])
 path([[-235,322],[-277,322],[-277,338],[-284,338]])
 path([[-284,288],[-228,288]],4)
 path([[-270,181],[-270,254]])
 path([[-269,322],[-269,388]])
 // Southwest quiet garden, with two loop walks and a paved link to the teaching courts.
 path(bend([[-340,388],[-340,480],[-316,520],[-238,536],[-140,526],[-82,504]],22),3.6)
 path(bend([[-251,422],[-291,444],[-300,482],[-271,511],[-238,536]],17))
 path(bend([[-182,477],[-206,504],[-238,536]],12))
 path([[-82,363],[-52.8,363]])
 path([[180.75,378],[216,378]])
 path([[188,454],[188,547]])
 path([[231,425],[244,378],[266,352]])
 path([[205,236],[232,222],[266,207]])
 // Split entry lanes end either side of the gate. Do not run a road through the sign.
 for(let z of [258,318])main([[205,z],[292,z]],7.2)
 // East spine, avoiding the shoreline and the eastern ends of the residences.
 main([[205,238],[214,190],[239,101],[249,56],[249,-409.7]],9,13)
 main([[292,-179.5],[161,-179.5]],7.2)
 main([[292,-409.7],[194,-409.7],[121,-407],[85,-397],[52,-375],[-10,-346],[-96,-324],[-154,-315]],9,14)
 main([[-154,-315],[-173,-267],[-215,-175],[-249,-57],[-249,99]],9,25)
 // Paired carriageways meet two landscaped roundabouts between labs and dorms.
 for(let [x,r] of [[-81,11],[64,14]])road(loop(x,99,r,48),6.5)
 for(let z of [92,106]){
  main([[-249,z],[-90,z]],5.6)
  main([[-72,z],[52,z]],5.6)
  main([[76,z],[z===92?241:238,z]],5.6)
 }
 for(let x of [56,72]){
  main([[x,-85],[x,88]],5.6)
  main([[x,110],[x,254]],5.6)
 }
 // Activity centre, inner belt, residential lanes and enclosed sports fields.
 road(loop(63,-183,98,112),8.6,0x7d8485,true)
 main([[161,-409.7],[161,92]],7)
 main([[-247,-59],[-158,-59],[-38,-60],[56,-61],[161,-61]],7)
 main([[-158,-177],[-158,92]],7)
 main([[-214,-177],[-35,-177]],7)
 main([[-35,-177],[-35,-103],[-42,-60],[-60,10],[-69,58],[-81,88]],7,11)
 main([[72,-13],[161,-13]],6)
 main([[55,-281],[55,-377]],6)
 main([[70,-281],[70,-388]],6)
 path([[-49,-177],[-49,-282],[-29,-318],[-16,-345]])
 path([[-169,-248],[-49,-248]])
 path([[-157,-309],[-35,-309]])
 path([[-168,-248],[-158,-223],[-158,-177]])
 path([[-35,-114],[-7,-114]])
 for(let z of [-339,-281,-211,-115,-48,19])path([[161,z],[249,z]],3.2)
 path([[102,-273],[102,-269],[161,-269]])
 path([[70,-387],[161,-387]])
 path([[-249,11],[-61,11]])
 path([[-62,12],[56,12]])
 path([[56,15],[89,15]])
 path([[56,53],[89,53]])
 // The two waterside walks have both a direct link and a longer garden route.
 path([[-161,181],[-186,177],[-224,191]])
 path(bend([[-151,132],[-151,119],[-125,106]],8))
 path([[-107,239.6],[-107,254]])
 path([[140,161],[130,161]])
 path([[182,176.6],[182,186]])
 path([[198.4,133.7],[230,134]])
 path([[-82,236],[205,236]],4)
 path([[91,106],[91,236]])
 path([[130,106],[130,138],[130,181],[143,186],[190,186],[190,236]])
 path([[190,202],[212,202]])
 path([[141,222.6],[141,254]],4)
 for(let x of [-43,-14,15])path([[x,230],[x,254]],3.5)
 path([[-175,322],[-175,343],[-139,360],[-137,376.6]])
 path(bend([[-227,333],[-236,374],[-227,424],[-203,450],[-179,477]],11))
 path([[-227,333],[-227,322]])
 path([[-85,11],[-85,88]])

 // Links to the west sports green and the stadium concourse.
 path(bend([[-154,-315],[-159,-373],[-125,-422],[-91,-447]],14))
 path([[-91,-447],[-65,-447],[-61,-441.5]])
 path([[-158,-369],[-108,-353],[-73,-329]])
 path([[-36,-60],[-36,11]])
 // Rotated northern grid uses the same frame as the apartments and stadium.
 function grid(u,v){return [u*cos(.436)+v*sin(.436),v*cos(.436)-u*sin(.436)]}
 main([grid(264,-317),grid(264,-537),grid(505,-537),[253,-704],[249,-409.7]],7,10)
 main([grid(354,-537),grid(354,-326),[190,-410]],7,10)
 main([grid(264,-477),grid(498,-477)],7)
 main([grid(354,-437),grid(480,-437)],6.2)
 path([grid(264,-400),grid(354,-400)])
 path([grid(354,-391.7),grid(459,-391.7)])
 path([grid(424,-477),grid(424,-537)])
 path([grid(264,-319),grid(150,-319),grid(105,-351),grid(105,-491),grid(143,-536),grid(264,-536)],3.6)
 path([grid(105,-426),grid(131,-426)])
 path([grid(261,-424),grid(240,-424)])
 path([grid(197,-319),grid(197,-344)])
 path([grid(142,-322),[-46,-337]])
}
