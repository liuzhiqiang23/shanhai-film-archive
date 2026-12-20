import * as T from 'three'
import {Reflector} from 'three/addons/objects/Reflector.js'

// Project the street-level view onto wet paving. A separate low resolution pass
// keeps the reflection in the same world space as the cars and facades.
export function weatherSystem(scene,cam,renderer,mobile){
 const rain={value:0},snow={value:0},clock={value:0},wet={value:null}
 const project={value:new T.Matrix4()},hasReflection={value:0}
 const common={rain,snow,clock,wet,project,hasReflection}
 let mirror=null,prev=-1,oldPose=new T.Matrix4()
 function update(t,mode,lake){
  rain.value=+(mode===1);snow.value=+(mode===2);clock.value=t
  const enabled=rain.value&&cam.position.y<95&&cam.position.y>.28&&renderer.extensions.has('EXT_color_buffer_float')
  hasReflection.value=0
  if(enabled){
   if(!mirror){
    mirror=new Reflector(new T.PlaneGeometry(1,1),{textureWidth:mobile?384:640,textureHeight:mobile?320:384,multisample:0,clipBias:.00008})
    mirror.rotation.x=-Math.PI/2;mirror.position.y=.207;mirror.updateMatrixWorld()
   }
   cam.updateMatrixWorld()
   const moving=!oldPose.equals(cam.matrixWorld)
   if((moving&&(!mobile||t-prev>.036))||t-prev>(mobile?.088:.064)||prev===-1){
    oldPose.copy(cam.matrixWorld)
    const show=lake?.visible
    if(lake)lake.visible=false
    flakes.visible=streaks.visible=false
    wet.value=null
    mirror.onBeforeRender(renderer,scene,cam)
    project.value.copy(mirror.material.uniforms.textureMatrix.value).multiply(mirror.matrixWorld.clone().invert())
    wet.value=mirror.getRenderTarget().texture
    if(lake)lake.visible=show
    prev=t
   }
   hasReflection.value=1
  }else prev=-1
  flakes.visible=!!snow.value;streaks.visible=!!rain.value
  for(const o of [flakes,streaks])if(o.visible){
   o.position.copy(cam.position)
   let u=o.material.uniforms
   u.sizing.value=renderer.getPixelRatio()*Math.min(1.4,innerHeight/760)
   u.height.value=Math.min(4.7,1+cam.position.y*.009)
  }
 }
 function coat(mat,kind){
  const first=mat.onBeforeCompile,cache=mat.customProgramCacheKey()
  const road=kind==='street',pave=kind==='pave',leaf=kind==='leaf'
  mat.customProgramCacheKey=()=>cache+'-weather-'+kind
  mat.onBeforeCompile=function(sh,r){
   first.call(this,sh,r)
   Object.assign(sh.uniforms,common)
   sh.vertexShader='varying vec3 wp,wn;\n'+sh.vertexShader.replace('#include <project_vertex>',`
    #include <project_vertex>
    vec4 wp4=vec4(transformed,1.);
    vec3 norm=normal;
    #ifdef USE_INSTANCING
     wp4=instanceMatrix*wp4;norm=mat3(instanceMatrix)*norm;
    #endif
    wp=(modelMatrix*wp4).xyz;
    wn=normalize(mat3(modelMatrix)*norm);
   `)
   const point=sh.fragmentShader.includes("// PART_WEATHER")?"// PART_WEATHER":"#include <color_fragment>"
   sh.fragmentShader=`varying vec3 wp,wn;uniform float rain,snow,clock,hasReflection;
    uniform sampler2D wet;uniform mat4 project;
    float grains(vec2 p){return fract(52.982*fract(dot(p,vec2(.06711,.005837))));}
   `+sh.fragmentShader.replace(point,`
    ${point}
    if(rain>.5)diffuseColor.rgb*= ${road?'.47':pave?'.64':'.84'};
    if(snow>.5){
     float patchy=sin(wp.x*.49+sin(wp.z))*.054+.048*sin(wp.z*1.41+wp.x*.76)+.049*grains(floor(wp.xz*18.));
     float mask=${leaf?'clamp(.43+wn.y*.32+patchy*1.56,.14,.91)':'smoothstep(.15,.62,wn.y+patchy)'};
     ${road?`float lane=abs(wp.x-292.);
      float tire=min(abs(abs(lane-3.49)-.78),abs(abs(lane-8.09)-.78));
      mask*=lane<11.?mix(.07,.55,smoothstep(.17,.63,tire+patchy)):.24+patchy;
     `:pave?'mask*=.59+patchy;':''}
     diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.84,.925,.98)*(1.+patchy*.51),mask);
    }
   `)
   if(road||pave)sh.fragmentShader=sh.fragmentShader.replace('#include <opaque_fragment>',`
    if(rain>.5&&wn.y>.8){
     vec2 q=wp.xz*.29;
     float pools=smoothstep(.026,.115,texture2D(stoneNoise,q*.42).r+grit*.22);
     vec3 v=normalize(cameraPosition-wp);
     float f=pow(1.-max(0.,v.y),2.);
     vec3 sky=pavingLight*.69;
     vec2 noise=(grain.rg-.5)*.72;
     vec2 cell=mat2(.91,.41,-.41,.91)*wp.xz*1.71;
     float seed=grains(floor(cell)),age=fract(clock*1.6+seed*28.);
     vec2 off=fract(cell)-.24-.52*vec2(seed,fract(seed*45.));
     float ring=(1.-smoothstep(.0,.09,abs(length(off)-age*.239)))*(1.-age)*max(0.,1.-distance(wp,cameraPosition)/45.);
     if(hasReflection>.5){
      vec4 st=project*vec4(wp,1.);
      vec2 uv=st.xy/st.w+noise*(.054-.04*pools)+off*.055*ring;
      vec2 texel=1./vec2(textureSize(wet,0));
      vec2 offset=texel*(.72+(1.-pools)*2.);
      uv=clamp(uv,vec2(.008),vec2(.992));
      sky=texture2D(wet,uv).rgb;
      ${mobile?'':`sky=.42*sky+.145*(texture2D(wet,uv+offset).rgb+texture2D(wet,uv-offset).rgb+
       texture2D(wet,uv+vec2(-offset.x,offset.y)).rgb+texture2D(wet,uv+vec2(offset.x,-offset.y)).rgb);`}

     }
     outgoingLight=mix(outgoingLight,sky,(.043+.32*pools+.29*f)*${pave?'.53':'1.'});
     outgoingLight+=vec3(.058*ring);
    }
    #include <opaque_fragment>
   `)
  }
 }
 function particles(snowing,count){
  const g=new T.BufferGeometry(),pts=[],id=[],life=[]
  for(let i=0;i<count;i++){
   const x=Math.random(),z=Math.random(),y=Math.random(),q=Math.random()
   for(let j=0;j<(snowing?1:2);j++){pts.push(x,y,z);id.push(j);life.push(q)}
  }
  g.setAttribute('position',new T.Float32BufferAttribute(pts,3))
  g.setAttribute('endpoint',new T.Float32BufferAttribute(id,1))
  g.setAttribute('p',new T.Float32BufferAttribute(life,1))
  const mat=new T.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{clock,sizing:{value:1},height:{value:1}},
   vertexShader:`
    uniform float clock,sizing,height;
    attribute float endpoint,p;
    varying float shade;
    void main(){
     vec3 extent=vec3(52.,32.,52.)*height;
     vec3 point=position*extent;
     ${snowing?`point+=vec3(clock*.69+sin(clock*1.45+p*212.)*.33,-clock*(.83+p*.93),cos(clock*.62+p*211.)*.86);`:
     `point+=vec3(1.2,-11.-p*6.,.68)*clock;`}
     point=mod(point-cameraPosition+extent*.5,extent)-extent*.5;
     point+=vec3(.027,-.204,.018)*endpoint*(1.+p*.86);
     vec4 eye=viewMatrix*vec4(point+cameraPosition,1.);
     gl_Position=projectionMatrix*eye;
     float d=length(point);
     shade=(1.-smoothstep(13.,26.,d/height))*smoothstep(.18,1.5,d)*smoothstep(.12,.58,point.y+cameraPosition.y);
     shade*=(.156+.52*p)*${snowing?'.94':'.36'};
     gl_PointSize=sizing*clamp((31.+28.*p)*height/max(1.,d),1.35,8.);
    }`,
   fragmentShader:`varying float shade;
    void main(){
     float a=shade;
     ${snowing?'a*=1.-smoothstep(.12,.51,length(gl_PointCoord-.5));':''}
     gl_FragColor=vec4(.88,.938,1.,a);
    }`})
  const o=snowing?new T.Points(g,mat):new T.LineSegments(g,mat)
  scene.add(o);o.frustumCulled=false;o.visible=false;o.renderOrder=11
  return o
 }
 const flakes=particles(true,mobile?9200:15500),streaks=particles(false,mobile?9700:16700)
 return {update,coat,rain,snow,clock}
}
