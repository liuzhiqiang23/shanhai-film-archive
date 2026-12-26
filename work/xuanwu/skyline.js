import * as T from 'three'
import district from './data/district.json'
import {park,scene,mat,Surface,eachLine,tile,tau,night,group,batch,block,beam,ball,glow,skyMap,wet,snow} from './world.js'

// A separate seed keeps changes to the city from rearranging the park.
let seed=3207
function roll(){seed=Math.imul(1664525,seed)+1013904223|0;return (seed>>>0)/4294967296}
const eaves=new Surface(),city=new Surface(),roofs=new Surface(),fittings=group(scene),facades=[]
const warm=new T.MeshBasicMaterial(),cool=new T.MeshBasicMaterial()
export function nightfall(){
 warm.color.set(night.value?0xffc773:0x808c8b)
 cool.color.set(night.value?0x88dfff:0x68818b)
}
const trim=0x7f9197,dark=0x30434e
function section(pts,lo,top,style,roof=true){
 if(roof)roofs.cap(pts,[],top,.1)
 eachLine(pts.concat([pts[0]]),(x,z,u,v,l)=>{
  const bays=Math.max(1,Math.round(l/(style>.55?2.22:3.21)))
  for(let i=0;i<4;i++)facades.push(style,bays,lo,top)
  city.quad([x,lo,z],[u,lo,v],[u,top,v],[x,top,z],bays,Math.max(1,Math.round((top-lo)/(style>.55?4.12:3.27))))
 })
}
const center=p=>[0,1].map(i=>p.reduce((s,q)=>s+q[i],0)/p.length)
function inset(p,f){
 const [x,z]=center(p)
 return p.map(([u,v])=>[x+(u-x)*f,z+(v-z)*f])
}
// Lake-facing pair on Zhongyang Road. Retain the two surveyed footprints
// and vary the stepped top, mullions and plant screens inside them.
function towers(pts,y,z){
 const setback=z< -250?.886:.928
 const wing=inset(pts,setback),top=inset(pts,.753)
 const ledge=(shape,dy,h,d,m)=>{
  eachLine(shape.concat([shape[0]]),(x,z,u,v,l,a)=>{
   block(fittings,m,(x+u)/2,dy,(z+v)/2,l+.45,h,d,a)
  })
 }
 section(pts,1.55,19,.447)
 section(pts,19,y-18,.957)
 section(wing,y-18,y-5,.957)
 section(top,y-5,y,.84)
 for(let dy=20;dy<y-18;dy+=12){
  ledge(pts,dy,1.06,1.24,0xc9d5db)
  if((dy-20)%48===0)ledge(pts,dy+1.38,1.68,1.17,dark)
 }
 for(const [ring,h] of [[pts,y-18],[wing,y-5],[top,y]]){
  ledge(ring,h-.9,2,1.31,0xb2c0c6)
  ledge(ring,h+.14,.61,1.59,cool)
 }
 eachLine(pts.concat([pts[0]]),(x,z,u,v,l,a)=>{
  const n=Math.ceil(l/7.3)
  for(let j=0;j<n;j++){
   const s=j/n,w=j?.58:1.34
   block(fittings,j?trim:cool,x+(u-x)*s,(y+1)/2,z+(v-z)*s,w,y-37,1.51,a)
  }
 })
}
function building(pts,h,local,distant=false){
 const y=1.61+h,[x,z]=center(pts)
 if(!local&&!distant&&h===180&&x< -1500&&z<0)return towers(pts,y,z)
 let style=local?.032:h>92?.44+roll()*.54:.075+roll()*(h>45?.838:.465)
 if(!distant&&z< -630&&h>115)style=x> -1500?.887:x< -1635?.475:.63
 const r=Math.min(...pts.map(([u,v])=>Math.hypot(x-u,z-v)))
 const tall=h>67&&r>8
 const cut=tall&&roll()>.56?Math.floor(h*(.024+roll()*.084)):0
 const body=y-cut
 section(pts,1.53,body,style)
 if(local){
   eachLine(pts.concat([pts[0]]),(x,z,u,v,l,a)=>{
    if(l<.84)return
    const n=Math.max(1,Math.round(l/3.27))
    for(let i=0;i<n;i++){
     const px=x+(u-x)*i/n,pz=z+(v-z)*i/n
     block(fittings,0x4f3124,px,1.6+h/2,pz,.185,h+.04,.185,a)
     for(let step=1;step<4;step++){
      const r=step/(n*4)
      block(fittings,0x65463a,px+(u-x)*r,1.6+h*.53,pz+(v-z)*r,.055,h*.61,.088,a)
     }
    }
    for(const dy of [.17,.8,.85,.971])
     block(fittings,dy<.2?0xada698:0x59392d,(x+u)*.5,1.6+h*dy,(z+v)*.5,l,.12,.24,a)
   })
   const inner=inset(pts,.52),outer=inset(pts,1.063)
   const h1=y+Math.min(2.35,.227*r)
   eaves.cap(inner,[],h1,.12)
   for(let i=0;i<pts.length;i++){
    const j=(i+1)%pts.length
    const edge=(p,h)=>[p[0],h,p[1]]
    eaves.quad(edge(outer[i],y+.04),edge(outer[j],y+.04),edge(inner[j],h1),edge(inner[i],h1))
    beam(fittings,dark,edge(outer[i],y+.04),edge(outer[j],y+.04),.25)
    beam(fittings,dark,edge(outer[i],y+.04),edge(inner[i],h1),.19)
   }
   return
 }
 if(!tall&&h<22)return
 if(!distant&&h>115&&z< -630){
  const porcelain=x> -1500
  const rib=porcelain?0xabc2c6:0x536773
  const step=porcelain?7.89:13.67
  eachLine(pts.concat([pts[0]]),(x,z,u,v,l,a)=>{
   for(let dy=14;dy<body-3;dy+=step)
    block(fittings,rib,(x+u)/2,dy,(z+v)/2,l+.32,porcelain?.93:1.67,1.03,a)
   if(l>5&&porcelain)block(fittings,cool,x,body*.5,z,1.28,body,1.11,a)
  })
 }
 const crown=cut?inset(pts,.67+roll()*.23):pts
 if(cut)section(crown,body,y,style)
 if(tall){
  section(inset(pts,1.008),body-2.1,body+.2,.13,false)
  if(!distant&&h>78&&pts.length<=10){
   const podium=8+(r%7)
   for(const level of [podium,body-5.17])eachLine(pts.concat([pts[0]]),(x,z,u,v,l,a)=>{
    block(fittings,level===podium?trim:dark,(x+u)/2,level,(z+v)/2,l+.8,1.56,1.36,a)
   })
   const terrace=inset(crown,.56)
   section(terrace,y,y+3.63,.35)
   eachLine(terrace.concat([terrace[0]]),(x,z,u,v,l,a)=>{
    for(let j=0;j<4;j++)block(fittings,trim,(x+u)/2,y+j+.45,(z+v)/2,l+.57,.42,.86,a)
   })
  }
  if(!distant){
   const rib=style>.66?trim:dark
   eachLine(pts.concat([pts[0]]),(x,z,u,v,l,a)=>{
    if(l<3.2)return
    const num=Math.ceil(l/(style>.73?10:16))
    for(let j=0;j<num;j++)block(fittings,rib,x+(u-x)*j/num,(body+1.5)*.5,z+(v-z)*j/num,.96,body-1.3,.96,a)
    for(let n=1;n<Math.floor(h/43);n++)block(fittings,dark,(x+u)/2,body-n*38,(z+v)/2,l,1.47,1.12,a)
    block(fittings,style>.57?cool:warm,(x+u)/2,body-.68,(z+v)/2,l,1.43,1.3,a)
   })
  }
 }
 if(r>5&&pts.length<15){
  const u=Math.min(19,r*.58),H=tall?4+roll()*9:1.87
  block(fittings,trim,x,y+H*.5,z,u,H,u*.78)
  if(tall){
   block(fittings,dark,x,y+H*.84,z,u+.51,1.65,u*.78+.52)
   if(style>.67)beam(fittings,dark,[x,y+H,z],[x,y+H+5+roll()*14,z],.77)
  }
 }
}
for(const list of park.buildings)building(...list)
// Inferred residential infill is kept separate from surveyed data.
for(const [pts,h] of district){
 const [x,z]=center(pts)
 const s=.5+.5*Math.sin(x*3.3+z)
 section(pts,1.53,h+1.61,h>43?.54+s*.22:.12+s*.31)
 section(inset(pts,.77),h+1.61,h+3.22,.175)
 for(let i=-1;i<2;i++)block(fittings,dark,x+i*9,h+3.44,z,2.82,1.65,3.42)
}
// Beyond the mapped blocks, align ensembles to a street grid. Keep the east
// open toward Zijinshan and drop the average roofline behind the city wall.
for(let i=-59;i<=27;i++)for(let j=-55;j<=58;j++){
 const a=.207,s=Math.sin(a),c=Math.cos(a)
 const x=(i*c-j*s)*84,z=(j*c+i*s)*84
 const r=Math.hypot(x,z)
 if(r<2360||r>4950||Math.abs(x)<2170&&Math.abs(z)<2240||x>1725||x>1100&&z>-1980||roll()<.21)continue
 const k=Math.exp(-((x+2140)**2+(z-2160)**2)/970000)+.66*Math.exp(-((x+2600)**2+(z+890)**2)/610000)+.57*Math.exp(-((x+400)**2+(z-3300)**2)/630000)
 const avenue=.5+.5*Math.sin(i*.64+j*.29+Math.sin(j*.39))
 const gap=1-.69*Math.exp(-((x+2770)**2+(z-300)**2)/530000)
 const h=9+roll()*21+roll()**2.17*(26+204*k)*(.48+.67*avenue)*gap
 const w=12+roll()*16,d=12+roll()*13,edge=roll()>.4?w*.34:.02
 const tier=roll()
 const tower=tier>.88&&h>65?Array.from({length:10},(_,p)=>[w*Math.cos(p*tau/10),d*Math.sin(p*tau/10)]):tier<.41?[[-w,-d],[w,-d],[w,d],[-w,d]]:[[-w+edge,-d],[w,-d],[w,d-edge],[w-edge,d],[-w,d],[-w,-d+edge]]
 const layout=(pts)=>pts.map(([u,v])=>[x+u*c-v*s,z+u*s+v*c])
 building(layout(tower),h,0,true)
 if(tier>.71&&h>81)section(layout(inset(tower,.67)),h+1.6,h+5+8*tier,.682)
 if(h>71)building(layout([[-w,28],[w,28],[w,36],[-w,36]]),15,0,true)
}
// Zifeng: chamfered triangular plan, two wrapping wings, recessed atrium,
// alternating mechanical levels and a tapered, illuminated spire.
const base=[[-45,-20],[-27,-41],[30,-39],[44,-18],[29,13],[5,46],[-11,42],[-37,7]]
const site=(u,v)=>[-1635+.84*u+.543*v,1074+.543*u-.84*v]
function frame(outline,lo,hi,style,levels){
 const shape=outline.map(([u,v])=>site(u,v))
 section(shape,lo,hi,style)
 eachLine(shape.concat([shape[0]]),(x,z,u,v,l,a)=>{
  for(const y of levels){
   block(fittings,dark,(x+u)/2,y,(z+v)/2,l+.5,3.8,1.48,a)
   block(fittings,cyan(y),(x+u)/2,y+1.9,(z+v)/2,l+.62,1.08,1.95,a)
  }
  const n=Math.ceil(l/4.25)
  for(let j=lo+7;j<hi-2;j+=14.8)block(fittings,0x3e5665,(x+u)/2,j,(z+v)/2,l+.41,.95,1.22,a)
  for(let i=0;i<n;i++)block(fittings,i===0?cool:trim,x+(u-x)*i/n,(lo+hi)*.5,z+(v-z)*i/n,i===0?1.8:.49,hi-lo,i===0?1.8:.63,a)
 })
}
function cyan(y){return y>310?cool:trim}
frame(inset(base,1.24),1.56,28,.47,[26])
frame(base,28,179,.78,[62,119,176])
frame([[-42,-13],[-26,-38],[28,-36],[38,-17],[14,26],[-8,42],[-32,12]],179,251,.82,[212,248])
frame([[-34,-11],[-26,-36],[24,-34],[34,-14],[15,24],[-9,31]],251,319,.81,[278,316])
frame([[-27,-17],[-20,-33],[19,-32],[24,-12],[12,11],[-11,15]],319,362,.89,[330,346,359])
frame([[-14,-24],[12,-24],[7,1],[-8,6]],362,379,.69,[376])
for(const [u,v,lo,top] of [[-10,44,29,179],[5,46,29,179],[-8,42,179,251],[-9,31,251,319],[12,11,319,362]]){
 const [x,z]=site(u,v)
 block(fittings,warm,x,(lo+top)/2,z,3.1,top-lo,3.1)
}
const [mx,mz]=site(0,-12)
for(const [lo,hi,d] of [[377,392,8.4],[392,407,5],[407,429,3.65],[429,450,2.4]])
 beam(fittings,cool,[mx,lo,mz],[mx,hi,mz],d)
ball(fittings,glow,mx,450,mz,3.3,3.3,3.3)
eaves.draw(tile)
batch(fittings)
const windows=mat(0xffffff)
windows.onBeforeCompile=s=>{
 Object.assign(s.uniforms,{darkness:night,panorama:{value:skyMap},rainy:wet,ice:snow})
 s.vertexShader='attribute vec4 style;varying vec4 tower;varying vec2 cell; varying vec3 wp;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\ncell=uv;wp=position;tower=style;')
 s.fragmentShader=`
 uniform float darkness,rainy,ice;
 uniform sampler2D panorama;
 varying vec4 tower;
 varying vec2 cell;
 varying vec3 wp;
 float hashCity(vec2 p){
  vec3 q=fract(p.xyx*vec3(.1031,.103,.0973));
  q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);
 }
 float band(float f,float width,float filterWidth){
  return mix(1.-smoothstep(width-filterWidth,width+filterWidth,abs(fract(f+.5)-.5)),2.*width,smoothstep(.18,.52,filterWidth));
 }
 `+s.fragmentShader.replace('#include <color_fragment>',`
 float style=tower.x;
 float ht=(wp.y-tower.z)/(tower.w-tower.z);
 float glass=step(.55,style), hue=fract(style*11.47);
 vec2 aa=max(fwidth(cell)*.5,vec2(.002));
 vec2 bay=floor(cell);
 float rnd=hashCity(bay+floor(style*1091.));
 float floorTint=hashCity(vec2(bay.y,floor(style*257.)));
 float wing=hashCity(vec2(floor(cell.x*.24),style*41.));
 float distant=smoothstep(.23,.87,max(aa.x,aa.y));
 float jamb=band(cell.x,mix(.14,.032,glass),aa.x);
 float slab=band(cell.y+.03,mix(.185,.093,glass),aa.y);
 float edge=min(cell.x,tower.y-cell.x);
 float frame=max(1.-smoothstep(.14,.36,edge),band(cell.x*.25,.028,aa.x*.25));
 float twin=1.-step(.00001,abs(style-.957));
 float pane=(1.-jamb)*(1.-slab)*(1.-frame*.81);
 float blind=mix(step(.76,rnd)*step(fract(cell.y),.19+.48*wing),.096,distant);
 float beamEdge=band(cell.x*.125,.019,aa.x*.125);
 vec3 ray=normalize(wp-cameraPosition);
 vec3 N=normalize(cross(dFdx(wp),dFdy(wp)));
 vec3 r=reflect(ray,N);
 vec2 coords=vec2(atan(r.z,r.x)*.159155+.5,.5+abs(r.y)*.23);
 vec3 clouds=texture2D(panorama,coords).rgb;
 float shine=.19+.81*pow(1.-abs(dot(N,ray)),2.);
 float vein=sin(coords.x*184.+sin(coords.x*69.))*.04;
 float lift=smoothstep(.01,.32,abs(ray.y)+vein+ht*.09);
 vec3 glassTint=mix(vec3(.026,.056,.096),vec3(.135,.254,.306),hue);
 vec3 glazing=mix(glassTint,vec3(.39,.55,.62),lift*(.41+.52*shine));
 vec2 district=vec2(floor(coords.x*228.),floor(style*713.));
 float roof=.02+.093*hashCity(district)+.032*hashCity(floor(district*.16667));
 float opening=smoothstep(roof-.015,roof+.016,r.y+.087*ht);
 glazing=mix(glazing,vec3(.029,.163,.253)*(.72+.83*lift),twin);
 glazing*=(.6+wing*.42+.42*mix(rnd,.5,distant)+floorTint*.105)*(.56+.59*opening);
 glazing+=vec3(.11,.098,.072)*blind;
 glazing+=vec3(.062,.087,.115)*clouds*(.54+.46*lift)*glass;
 vec3 walls=mix(vec3(.206,.239,.26),vec3(.72,.655,.551),hue);
 walls=mix(walls,mix(vec3(.063,.081,.108),vec3(.32,.41,.43),hue),glass);
 float rim=band(cell.y*.16667,.023,aa.y*.16667);
 walls*=1.-.49*rim;
 walls=mix(walls,vec3(.41,.555,.65),twin*.84);
 float sill=band(cell.y-.18,.037,aa.y);
 walls*=1.-.46*sill*(1.-glass);
 walls+=beamEdge*glass*.109;
 walls+=vec3(.143)*frame;
 diffuseColor.rgb=mix(walls,glazing,pane);
 diffuseColor.rgb*=.65+.35*smoothstep(2.,36.,wp.y);
 if(style<.04){
  float panel=band(cell.y,.23,aa.y);
  diffuseColor.rgb=mix(vec3(.044,.089,.088),vec3(.817,.766,.657),panel);
  pane=1.-panel;
 }
 float lamp=mix(step(.919-.47*floorTint,rnd),.24+.08*wing,distant);
 lamp*=.75+.25*wing;
 float crown=glass*smoothstep(.87,.993,ht)*(1.-step(.82,hue));
 vec3 daylight=(.015+.18*shine)*(.54+lift)*mix(vec3(.22,.364,.49),clouds,.63)*(1.-darkness)*(.95-.32*rainy);
 vec3 indoor=mix(vec3(.99,.53,.19),vec3(.48,.73,.98),step(.69,floorTint))*(.85+.47*wing);
 vec3 room=(daylight*(.58+.52*opening)+indoor*lamp*darkness*(.74+.87*rnd)*(1.-.67*blind))*pane;
 room+=darkness*crown*(.053+.19*beamEdge)*mix(vec3(.21,.54,1.),vec3(1.,.48,.19),step(.65,hue));
 room+=darkness*.11*vec3(.29,.64,1.)*twin*(1.-slab);
 `).replace('#include <emissivemap_fragment>','#include <emissivemap_fragment>\n totalEmissiveRadiance+=room;')
}
city.draw(windows).geometry.setAttribute('style',new T.Float32BufferAttribute(facades,4))
roofs.draw(mat(0x798383))
