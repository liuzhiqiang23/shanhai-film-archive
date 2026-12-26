import * as T from 'three'
import roadNR from './maps/road-nxy-r.webp'
import brickNR from './maps/brick-nxy-r.webp'
import sodNR from './maps/grass-nxy-r.webp'
import pathNR from './maps/path-nxy-r.webp'
import roofNR from './maps/roof-nxy-r.webp'
import barkNR from './maps/bark-nxy-r.webp'
import limeNR from './maps/lime-nxy-r.webp'
import roofImg from './maps/roof.webp'
import barkImg from './maps/bark.webp'
import limeImg from './maps/lime.webp'

// Use metres, not the UVs of a unit box. Face tangents keep courses horizontal
// on rotated walls and tile courses perpendicular to the pitch of the roof.
export function surfaces(asset,climate,brickMap,roadMap,pathMap,fieldMap,mobile){
 const pavingLight=new T.Color()
 function finish(kind,albedo,packed,repeat,relief,paint,options={}){
  const m=new T.MeshStandardMaterial({side:T.DoubleSide,...options})
  const normals=asset(packed)
  normals.colorSpace=T.NoColorSpace
  normals.anisotropy=mobile?2:4
  const grain=kind==='sod'||kind==='road',wall=kind==='brick'||kind==='lime'
  m.customProgramCacheKey=()=>kind+'-surface'
  m.onBeforeCompile=sh=>{
   sh.uniforms.detail={value:albedo}
   sh.uniforms.nxyR={value:normals}
   sh.uniforms.stoneNoise={value:roadMap}
   sh.uniforms.pavingLight={value:pavingLight}
   sh.vertexShader='varying vec2 localUv;\n'+sh.vertexShader.replace('#include <project_vertex>','#include <project_vertex>\nlocalUv=uv;')
   sh.fragmentShader=`uniform sampler2D detail,nxyR,stoneNoise;
    uniform vec3 pavingLight;
    varying vec2 localUv;
   `+sh.fragmentShader.replace('#include <color_fragment>',`
    #include <color_fragment>
    vec3 N=normalize(wn);if(N.y<-.25)N=-N;
    vec3 S=abs(N.y)>.9999?vec3(1.,0.,0.):normalize(vec3(N.z,0.,-N.x));
    vec3 B=cross(N,S);
    vec2 metric=vec2(dot(wp,S),dot(wp,B));
    ${kind==='bark'?'metric=vec2(localUv.x,wp.y);':''}
    vec2 st=metric/vec2(${repeat});
    float rangeToEye=length(wp-cameraPosition);
    vec3 pigment=texture2D(detail,st).rgb;
    vec3 grain=texture2D(nxyR,st).rgb;
    ${grain?`
     // A second, offset patch breaks the grid without rotating the normals.
     vec2 blendUv=st*1.21+vec2(.387,.564);
     float weight=smoothstep(.025,.138,texture2D(stoneNoise,st*.273).r)*.9;
     pigment=mix(pigment,texture2D(detail,blendUv).rgb,weight);
     ${mobile?'':'grain=mix(grain,texture2D(nxyR,blendUv).rgb,weight);'}
    `:''}
    float grit=texture2D(stoneNoise,metric*vec2(.29,.19)).g;
    float wetness=rain*clamp(.74+(grit-.072)*3.,.28,1.);
    ${paint}
    ${wall?`
     float damp=(1.-smoothstep(.05,1.66+grit*5.,wp.y))*(1.+rain*.71);
     float streak=texture2D(stoneNoise,metric*vec2(.131,.019)).r;
     diffuseColor.rgb*=clamp(.9+1.37*streak,.76,1.12)*(1.-damp*.29);
     diffuseColor.rgb*=.91+.09*smoothstep(.0,.17,localUv.y);
    `:''}
    // PART_WEATHER
   `).replace('#include <roughnessmap_fragment>',`
    #include <roughnessmap_fragment>
    roughnessFactor=clamp(mix(grain.b*${kind==='brick'?'1.37':'1.0'},.29,wetness)+snow*.3,.27,1.);
   `).replace('#include <normal_fragment_maps>',`
    #include <normal_fragment_maps>
    vec2 relief=(grain.rg-vec2(${kind==='brick'?'.468':kind==='roof'?'.496,.521':'.5'}))*2.;
    relief*=${relief}*(1.-.7*snow)*(1.-smoothstep(74.,275.,rangeToEye));
    normal=normalize(normal+mat3(viewMatrix)*(S*relief.x+B*relief.y));
   `).replace('#include <opaque_fragment>',`
    // Broad grazing-angle sky sheen, without a second environment render.
    float nv=max(.0,dot(normal,normalize(vViewPosition)));
    outgoingLight+=pavingLight*pow(1.-min(1.,nv),4.)*pow(1.-roughnessFactor*.79,2.)*${kind==='sod'?'.06':'.32'};
    #include <opaque_fragment>
   `)
  }
  climate.coat(m,kind==='road'?'street':kind==='path'?'pave':'surface')
  return m
 }
 const masonry=finish('brick',brickMap,brickNR,'2.46,1.59','1.28',`
  float gray=dot(pigment,vec3(.87,1.1,.63));
  diffuseColor.rgb*=vec3(1.08,1.01,.91)*clamp(.043+gray*1.35,.06,.6)*(.72+grit*1.9);
  diffuseColor.rgb*=mix(vec3(.41,.49,.4),vec3(1.),smoothstep(1.3,3.3+grit*3.,wp.y));
 `)
 const limestone=finish('lime',asset(limeImg),limeNR,'1.53','2.63',`
  vec2 slab=metric/vec2(1.38,.665);
  vec2 lineWidth=max(fwidth(slab),vec2(.001));
  vec2 edge=abs(fract(slab+.5)-.5);
  vec2 seam=(1.-smoothstep(vec2(.002),lineWidth+.005,edge))*(1.-smoothstep(vec2(.007),vec2(.14),lineWidth));
  diffuseColor.rgb*=clamp(.66+.82*pigment.r+1.32*grit,.7,1.18)*(1.-.34*max(seam.x,seam.y));
 `)
 const terra=finish('roof',asset(roofImg),roofNR,'5.92,5.48','.82',`
  float iron=clamp(.18+pigment.r*8.1,.13,1.56);
  diffuseColor.rgb*=vec3(iron,.19+min(pigment.g*24.,1.61),.19+min(pigment.b*46.,1.69));
  diffuseColor.rgb*=.78+.21*smoothstep(.0,.16,localUv.y);
 `,{side:T.DoubleSide})
 const bark=finish('bark',asset(barkImg),barkNR,'1.,2.17','1.34',`
  diffuseColor.rgb*=clamp(.14+6.85*pigment.g,.12,1.68)*(.43+.56*smoothstep(.04,1.86,wp.y));
 `)
 const asphalt=finish('road',roadMap,roadNR,'6.24','1.36',`
  float dust=texture2D(detail,st.yx*.127).r;
  diffuseColor.rgb*=clamp(.096+pigment*4.23+dust*.85+grit*.95,.12,.97)*vec3(.86,.91,.99);
 `)
 const paving=finish('path',pathMap,pathNR,'3.6','1.58',`
  vec2 joints=st*3.;
  vec2 aa=max(fwidth(joints),vec2(.0001));
  vec2 grout=(1.-smoothstep(vec2(.002),.005+aa,abs(fract(joints+.5)-.5)))*(1.-smoothstep(vec2(.014),vec2(.145),aa));
  float block=fract(52.982*fract(dot(floor(joints),vec2(.06711,.005837))));
  float tone=mix(.94+.12*block,1.,smoothstep(.06,.42,max(aa.x,aa.y)));
  diffuseColor.rgb*=clamp(.135+pigment.rrr*3.34+grit*1.2,.25,1.12)*vec3(.935,.985,1.04)*tone*(1.-.247*max(grout.x,grout.y));
 `)
 const sodMat=finish('sod',fieldMap,sodNR,'4.92','1.55',`
  float tuft=texture2D(detail,st.yx*.092).r;
  float blade=texture2D(detail,st*3.7).g;
  diffuseColor.rgb*=clamp(.019+pigment.rrr*2.8+tuft*.96+blade*1.88,.18,1.05)*vec3(.79,.925,.855);
  diffuseColor.rgb*=mix(vec3(.83,.96,1.08),vec3(1.07,.98,.82),smoothstep(.058,.193,tuft));
 `)
 return {masonry,limestone,terra,bark,asphalt,paving,sodMat,pavingLight}
}



export function weatherCoat(rain,snow,clock,mobile){
 const wet={value:null},project={value:new T.Matrix4()},hasReflection={value:0}
 const common={rain,snow,clock,wet,project,hasReflection}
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
     float mask=smoothstep(.15,.62,N.y+patchy);
     if(wn.y<-.25 && abs(wn.y)<.75)mask*=.36;
     mask*=${road?'.28':pave?'.63':'1.'};
     diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.84,.925,.98)*(1.+patchy*.51),mask);
    }
   `)
   if(road||pave)sh.fragmentShader=sh.fragmentShader.replace('#include <opaque_fragment>',`
    if(rain>.5&&N.y>.8){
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

 return {coat,wet,project,hasReflection}
}
