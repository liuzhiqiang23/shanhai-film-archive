import * as T from 'three'
import {nightfall} from './skyline.js'
import {lakeLens} from './lens.js'
const cinematic=new URLSearchParams(location.search).has('film')
import {climate,pavingLight,park,scene,renderer,camera,clock,night,snow,wet,glow,turf,pavement,skyMap,V,mesh,lite,rand,lerp} from './world.js'
let hazeDensity=.0003
const sun=new T.DirectionalLight(),hemi=new T.HemisphereLight()
scene.add(sun,hemi,sun.target)
// Warm pools under the pavilion eaves and in front of the gate, fixed in world space.
const lights=[[-600.27,4.4,156.58,7,18],[-639,5.28,-913.6,12,62],[-631,5.1,-910,10,43],[-1175,8,-17.4,34,507],[-1179,17,-16,26,266]].map(([x,y,z,r,power])=>{
 const lamp=new T.PointLight(0xffb464,0,r,1.78)
 lamp.position.set(x,y,z);scene.add(lamp)
 return [lamp,power]
})
renderer.shadowMap.enabled=!lite
renderer.shadowMap.type=T.PCFShadowMap
sun.castShadow=!lite
const res=4096
sun.shadow.mapSize.set(res,res)
Object.assign(sun.shadow.camera,{near:1,far:570,left:-90,right:90,top:90,bottom:-90})
sun.shadow.camera.updateProjectionMatrix()
sun.shadow.bias=-.00022
sun.shadow.normalBias=.058
sun.shadow.autoUpdate=false
const anchor=new V(5000,0,0)
const uniforms={
 t:clock,dark:night,rain:wet,ice:snow,clouds:{value:skyMap},
 lightDir:{value:new V()},topSky:{value:new T.Color()},horizon:{value:new T.Color()},
 sunlight:{value:new T.Color()},depthColor:{value:new T.Color()}
}
scene.fog=new T.FogExp2(0xffddaa,.00032)
const palettes=[
 [0x337dbe,0xe2ece8,0xfff1d1,0x1a706a,0xe0f1ff,0xa9bb9f,2.66,1.83],
 [0x426497,0xffbf89,0xffb972,0x144653,0xffeadf,0x948790,2.77,1.58],
 [0x06152e,0x42577a,0xffd497,0x092138,0x7caae3,0x67558a,.46,.69]
]
export function atmosphere(time,weather){
 const [top,haze,light,deep,fill,ground,key,sky]=palettes[time]
 const cover=weather===1?.7:weather===2?.51:0
 night.value=+(time===2);snow.value=+(weather===2);wet.value=+(weather===1)
 nightfall()
 const gray=new T.Color(time===2?0x364160:weather===2?0xcddbea:0x899cae)
 uniforms.topSky.value.set(top).lerp(gray,cover)
 uniforms.horizon.value.set(haze).lerp(gray,cover)
 uniforms.sunlight.value.set(light)
 uniforms.depthColor.value.set(deep).lerp(gray,cover*.14)
 const dir=uniforms.lightDir.value.set(-.8,[.76,.115,.355][time],.51).normalize()
 for(const [lamp,power] of lights)lamp.intensity=power*[0,.24,1][time]
 anchor.x=5000
 sun.position.copy(dir).multiplyScalar(270)
 sun.color.set(time===2?0x95acff:light);sun.intensity=key*(1-cover)
 hemi.color.set(fill).lerp(gray,cover*.45);hemi.groundColor.set(ground);hemi.intensity=sky*(1+.23*cover)
 scene.fog.color.copy(uniforms.horizon.value)
 hazeDensity=[.000256,.000281,.000211][time]+cover*.00059
 glow.color.set(time===0?0xf6bd67:0xffcc81)
 turf.color.set(weather===2?0xfffbff:0x94ae66);pavingLight.copy(uniforms.horizon.value).multiplyScalar([.89,.62,.34][time])
 pavement.color.set(weather===2?0xe2e8ec:weather===1?0x706966:0x787f86)
}
const sky=mesh(scene,new T.SphereGeometry(11500,48,24),new T.ShaderMaterial({
 side:T.BackSide,depthWrite:false,uniforms,
 vertexShader:`varying vec3 ray;
 void main(){ray=position;gl_Position=projectionMatrix*viewMatrix*vec4(cameraPosition+position,1.);}`,
 fragmentShader:`varying vec3 ray;
 uniform vec3 topSky,horizon,lightDir,sunlight;
 uniform sampler2D clouds;
 uniform float t,dark,rain,ice;
 void main(){
 vec3 v=normalize(ray);
 float y=max(0.,v.y);
 vec2 uv=vec2(atan(v.z,v.x)*.159155+.5+t*.00048,asin(y)*.31831+.5);
 // Avoid a vertical mip seam at the longitude wrap.
 vec3 tex=textureLod(clouds,uv,.25).rgb;
 vec3 col=mix(horizon,topSky,1.-exp(-y*3.6));
 float veil=smoothstep(.19,.91,tex.r)*smoothstep(.0,.22,y);
 col=mix(col,mix(horizon,vec3(1.),.32),veil*(.74-.68*dark));
 float a=length(v-lightDir);
 float clear=1.-.95*rain-.82*ice;
 col+=sunlight*(.24*exp(-a*5.)+.69*exp(-a*21.))*clear;
 col=mix(col,vec3(1.,.95,.77),(1.-smoothstep(.015,.017,a))*clear);
 vec2 st=floor(uv*vec2(3900.,2000.));
 float star=fract(sin(dot(st,vec2(67.23,41.19)))*23546.);
 col+=dark*clear*step(.99943,star)*.55*smoothstep(.03,.4,y);
 gl_FragColor=vec4(col,1.);
 #include <colorspace_fragment>
 }`
}))
sky.renderOrder=-100
sky.frustumCulled=false
const mirror=new T.PerspectiveCamera(),target=new T.WebGLRenderTarget(800,450)
const transform=new T.Matrix4()
const biasMatrix=new T.Matrix4().set(.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1)
// A soft distance field follows the same surveyed outline as the islands.
function littoral(){
 const c=document.createElement('canvas'),n=lite?1024:2048
 c.width=c.height=n
 const g=c.getContext('2d')
 g.fillStyle='#000';g.fillRect(0,0,n,n)
 g.translate(n/2,n/2);g.scale(n/3584,n/3584)
 g.lineJoin=g.lineCap='round'
 g.beginPath()
 for(const ring of park.rings){
  g.moveTo(...ring[0])
  for(const v of ring)g.lineTo(...v)
  g.closePath()
 }
 for(let i=14;i>0;i--){
  const v=Math.round(255*(1-i/15)**1.71)
  g.lineWidth=2.9*i;g.strokeStyle='rgb('+v+','+v+','+v+')';g.stroke()
 }
 const tex=new T.CanvasTexture(c)
 tex.flipY=false
 return tex
}
const lake=mesh(scene,new T.PlaneGeometry(5800,5500),new T.ShaderMaterial({
 uniforms:{...uniforms,banks:{value:littoral()},reflection:{value:target.texture},mirrorPV:{value:transform},fogDensity:{value:.00041}},
 vertexShader:`varying vec3 pos;
 void main(){pos=(modelMatrix*vec4(position,1.)).xyz;gl_Position=projectionMatrix*viewMatrix*vec4(pos,1.);}`,
 fragmentShader:`
 varying vec3 pos;
 uniform mat4 mirrorPV;
 uniform sampler2D reflection,banks;
 uniform vec3 depthColor,horizon,sunlight,lightDir;
 uniform float t,dark,rain,fogDensity;
 float hash(vec2 p){
 vec3 a=fract(vec3(p.xyx)*.1031);
 a+=dot(a,a.yzx+33.33);
 return fract((a.x+a.y)*a.z);
 }
 float n(vec2 p){
 vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f);
 return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),mix(hash(i+vec2(0,1)),hash(i+1.),f.x),f.y);
 }
 void main(){
 vec3 view=normalize(cameraPosition-pos);
 float dist=length(cameraPosition-pos);
 vec2 p=pos.xz;
 float bank=texture2D(banks,p/3584.+.5).r;
 float s=1./(1.+dist*.004);
 float a=n(p*vec2(.78,3.4)+vec2(t*.31,t*.83))-.5;
 float b=n(p*vec2(2.8,6.9)-vec2(t*.92,t*.66))-.5;
 float footprint=length(fwidth(p));
 a*=1.-smoothstep(.28,1.89,footprint*3.);
 b*=1.-smoothstep(.32,2.4,footprint*6.);
 b+=.18*(n(p*vec2(6.,17.)+vec2(t*.33,t*2.))-.5)*(1.-smoothstep(8.,34.,dist));
 float c=n(p*vec2(.28,.75)+vec2(-t*.21,t*.49))-.5;
 c=mix(c,.35*(n(p*.084+vec2(t*.073,t*.18))-.5),smoothstep(.52,2.3,footprint));
 float swell=n(.034*p+t*.038);
 float distant=smoothstep(78.,530.,dist);
 vec2 delta=mix(vec2(a+b*.56,c+.66*b+.8*a),vec2(c,swell-.45)*.29,distant);
 float chop=n(p*.089+vec2(.029*t,.018*t));
 delta*=(.33+.61*s)*(.53+.72*chop)*(1.-bank*.46);
 delta+=vec2(sin(dot(p,vec2(2.2,3.1))+.8*t+3.*swell),cos(dot(p,vec2(-1.2,5.3))-.95*t+4.*a))*.028*s*(1.-smoothstep(.1,1.1,footprint));
 vec3 normal=normalize(vec3(delta.x*.22,1.,delta.y*.26));
 vec4 q=mirrorPV*vec4(pos,1.);
 vec2 uv=q.xy/q.w*.5+.5;
 vec2 reflected=clamp(uv+delta*vec2(.011,.035)*(1.+rain),.001,.999);
 vec3 env=texture2D(reflection,reflected).rgb;
 ${lite?'':`
 vec2 spread=vec2(.00046*(chop-.5),.0013+.0026*chop+.0021*rain)*(.57+.63*s);
 env=env*.34+(texture2D(reflection,reflected-spread).rgb+texture2D(reflection,reflected+spread).rgb)*.23+
 (texture2D(reflection,reflected-2.14*spread).rgb+texture2D(reflection,reflected+2.14*spread).rgb)*.1;
 `}
 float fresnel=pow(1.-clamp(dot(view,normal),0.,1.),3.);
 float floorLight=n(p*.74+delta*.33);
 vec3 water=mix(depthColor,vec3(.077,.235,.158)*(1.-dark*.87),bank*.64);
 water*=.72+.355*swell+.1*c+bank*(floorLight-.5)*.46;
 vec3 col=mix(water,env,.219+fresnel*.675-.097*bank);
 col*=1.-.36*bank*bank;
 col+=smoothstep(.74,.93,bank)*smoothstep(.53,.73,chop+.18*c)*vec3(.135,.157,.111)*(1.-dark*.94);
 float shine=max(0.,dot(reflect(-view,normal),lightDir));
 col+=sunlight*(pow(shine,530.)*1.39+pow(shine,85.)*.123)*(1.-rain*.86);
 col+=max(0.,b+a-.56)*.095*(1.-dark)*s;
 if(rain>.5){
 vec2 cell=p*2.2;
 float age=fract(t*1.45+hash(floor(cell)));
 float ring=abs(length(fract(cell)-.5)-age*.43);
 col+=.18*(1.-age)*(1.-smoothstep(.009,.04,ring))*s*s;
 }
 col=mix(col,horizon,1.-exp(-pow(dist*fogDensity*.8,2.)));
 gl_FragColor=vec4(col,1.);
 #include <colorspace_fragment>
 }`
}))
lake.rotation.x=-Math.PI/2
export function resize(){
 const w=innerWidth,h=innerHeight
 renderer.setPixelRatio(Math.min(Math.max(devicePixelRatio,!lite&&w*h<1600000?1.125:1),lite?1.65:2.15,Math.sqrt((lite?1900000:8300000)/(w*h))))
 renderer.setSize(w,h);camera.aspect=w/h
 camera.fov=w<h?66:49
 camera.updateProjectionMatrix()
 const ratio=!lite&&new URLSearchParams(location.search).get('quality')==='high'?renderer.getPixelRatio():Math.min(1.2,(cinematic?3072:lite?896:2560)/Math.max(w,h))
 target.setSize(Math.floor(w*ratio),Math.floor(h*ratio))
 renderer.domElement.dataset.reflection=target.width+'x'+target.height
}
const positions=new Float32Array((cinematic?8800:lite?1100:2800)*3)
for(let i=0;i<positions.length;i++)positions[i]=rand()*120-60
const weatherGeo=new T.BufferGeometry()
weatherGeo.setAttribute('position',new T.BufferAttribute(positions,3))
const flakes=new T.Points(weatherGeo,new T.ShaderMaterial({
 uniforms,depthWrite:false,transparent:true,
 vertexShader:`uniform float t,rain;
 void main(){
 vec3 p=position;
 p.y=mod(p.y-t*(1.5+rain*21.),90.)-45.;
 p.x+=sin(t+.3*p.z)*.83;
 vec4 view=viewMatrix*vec4(cameraPosition+p,1.);
 gl_Position=projectionMatrix*view;
 gl_PointSize=clamp((130.+rain*270.)/max(1.,-view.z),1.5,16.);
 }`,
 fragmentShader:`uniform float rain;
 void main(){
 vec2 p=gl_PointCoord-.5;
 p.x=(p.x+p.y*.21*rain)*(1.+rain*6.);
 gl_FragColor=vec4(.9,.96,1.,(1.-smoothstep(.1,.5,length(p)))*(.82-rain*.45));
 }`
}))
flakes.frustumCulled=false
scene.add(flakes)
const finish=lakeLens(renderer,camera,scene,renderer.domElement,lite,night,{rain:wet,snow})
const dir=new V()
const bulbs=[]
const haloGeometry=new T.BufferGeometry()
const halo=new T.Points(haloGeometry,new T.ShaderMaterial({
 transparent:true,depthWrite:false,blending:T.AdditiveBlending,uniforms:{dark:night},
 vertexShader:`void main(){
 vec4 p=modelViewMatrix*vec4(position,1.);
 p.z+=.49;
 gl_Position=projectionMatrix*p;
 gl_PointSize=clamp(2600./max(1.,-p.z),1.,146.);
 }`,
 fragmentShader:`uniform float dark;void main(){
 float d=length(gl_PointCoord-.5);
 gl_FragColor=vec4(1.,.44,.095,(.13+.72*dark)*(exp(-d*9.)-.012));
 }`
}))
function createHalos(){
 const m=new T.Matrix4(),v=new V()
 scene.updateMatrixWorld()
 scene.traverse(o=>{
  if(!o.isInstancedMesh||(o.material.name!=='eave-lantern'&&(o.material!==glow||o.count<12)))return
  for(let i=0;i<o.count;i++){
   o.getMatrixAt(i,m)
   v.setFromMatrixPosition(m.premultiply(o.matrixWorld))
   bulbs.push(v.x,v.y,v.z)
  }
 })
 haloGeometry.setAttribute('position',new T.Float32BufferAttribute(bulbs,3))
 scene.add(halo)
}
export function render(){
 if(!halo.parent)createHalos()
 camera.updateMatrixWorld()
 if(!lite&&camera.position.distanceToSquared(anchor)>(cinematic?5300:144)){
  anchor.copy(camera.position)
  sun.target.position.set(anchor.x,0,anchor.z)
  sun.position.copy(uniforms.lightDir.value).multiplyScalar(270).add(sun.target.position)
  sun.shadow.needsUpdate=true
 }
 scene.fog.density=hazeDensity/(1+Math.max(0,camera.position.y-80)*.00126)
 lake.material.uniforms.fogDensity.value=scene.fog.density
 lake.visible=flakes.visible=false
 mirror.copy(camera,false)
 mirror.position.y*=-1
 camera.getWorldDirection(dir);dir.y*=-1
 mirror.up.set(0,-1,0)
 mirror.lookAt(dir.add(mirror.position))
 mirror.updateMatrixWorld()
 transform.multiplyMatrices(mirror.projectionMatrix,mirror.matrixWorldInverse)
 climate.wet.value=null;climate.hasReflection.value=0
 renderer.setRenderTarget(target)
 renderer.render(scene,mirror)
 renderer.setRenderTarget(null)
 climate.project.value.multiplyMatrices(biasMatrix,transform)
 climate.wet.value=target.texture;climate.hasReflection.value=1
 lake.visible=true;flakes.visible=!!(wet.value||snow.value)
 finish()
}
