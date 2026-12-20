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
  const m=new T.MeshStandardMaterial(options)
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
    vec3 N=normalize(wn);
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
  vec3 clay=pigment*vec3(6.65,9.6,10.9);
  diffuseColor.rgb*=clamp(.20+clay,vec3(.18),vec3(1.8,2.,2.4));
  diffuseColor.rgb*=vec3(.85,1.06,1.14);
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


// Project the view ray into a shallow room behind each pane. Window identity
// comes from the instance transform so blinds and lights stay put during orbit.
export function glazing(m,clouds,dusk,climate,fieldMap){
 m.customProgramCacheKey=()=>'campus-windows'
 m.onBeforeCompile=sh=>{
  Object.assign(sh.uniforms,{clouds:{value:clouds},dusk,rain:climate.rain,snow:climate.snow,canopy:{value:fieldMap}})
  const common='varying vec3 wPoint,wNormal; varying vec2 pane,panels; varying float unitSeed;\n'
  sh.vertexShader=common+sh.vertexShader.replace('#include <project_vertex>',`
   #include <project_vertex>
   mat4 facade=modelMatrix*instanceMatrix;
   wPoint=(facade*vec4(transformed,1.)).xyz;
   wNormal=normalize(mat3(facade)*normal);
   vec2 meters=vec2(length(facade[0].xyz),length(facade[1].xyz));
   panels=max(vec2(1.),floor(meters/vec2(3.52,4.15)+.44));
   pane=uv*panels;
   unitSeed=fract(dot(facade[3].xyz,vec3(.8771,.2395,.6337)));
  `)
  sh.fragmentShader=common+`
   uniform sampler2D clouds,canopy;
   uniform float dusk,rain,snow;
   float fitted(float width,float value,float aa){
    return 1.-smoothstep(max(0.,width-aa*.47),width+aa*.57,abs(value));
   }
  `+sh.fragmentShader.replace('#include <color_fragment>',`
   #include <color_fragment>
   vec3 eye=normalize(wPoint-cameraPosition),n=normalize(wNormal);
   vec3 right=vec3(n.z,0.,-n.x);
   vec3 R=reflect(eye,n);
   float angle=clamp(abs(dot(eye,n)),.001,1.);
   vec2 cell=floor(pane),p=fract(pane);
   float id=fract(31.739*fract(unitSeed+dot(cell,vec2(.3117,.9533))));
   float shade=fract(41.237*id);
   vec2 aa=max(fwidth(pane),vec2(.0001));
   float nearFade=1.-smoothstep(.028,.164,max(aa.x,aa.y));
   vec2 border=min(p,1.-p);
   float edge=max(fitted(.021,border.x,aa.x),fitted(.022,border.y,aa.y));
   float divider=max(fitted(.009,p.x-.50,aa.x),fitted(.009,p.y-.77,aa.y));
   float frame=max(edge,divider)*nearFade;
   float reveal=smoothstep(.008,.081,min(border.x,border.y));
   // Intersect a unit box in window space. All depths are measured inward.
   vec2 slope=vec2(dot(right,eye),eye.y)*vec2(1.07,.89)/max(.062,angle);
   vec2 hits=(step(vec2(0.),slope)-p)/(slope+mix(vec2(-.0001),vec2(.0001),step(vec2(0.),slope)));
   float depth=min(1.,min(hits.x,hits.y));
   vec2 back=p+depth*slope;
   float ceiling=step(.999,back.y),flooring=1.-step(.001,back.y);
   float wall=step(.999,depth);
   float recess=mix(1.,.51,depth)*mix(.9,1.,reveal);
   float cove=max(fitted(.027,back.y-.929,aa.y),fitted(.045,back.y-.11,aa.y));
   float board=fitted(.26,back.x-.55,aa.x)*fitted(.157,back.y-.55,aa.y)*wall;
   float lightStrip=ceiling*fitted(.215,back.x-.5,aa.x)*fitted(.055,fract(depth*2.)-.5,aa.y*2.);
   float room=(.45+.46*ceiling-.21*flooring+.17*wall-.11*cove-.25*board)*recess;
   float rail=.91-.54*pow(shade,2.);
   float blind=smoothstep(rail-aa.y,rail+aa.y,p.y)*(1.-step(.89,id));
   float slats=cos(p.y*173.)*(1.-smoothstep(.009,.04,aa.y));
   room=mix(room,.56+.24*shade+.098*slats,blind);
   room=mix(.36,room,nearFade);
   // Reflect the current sky and a soft foliage horizon on the outer surface.
   vec2 env=vec2(atan(R.z,R.x)/6.283185+.5,.5+asin(clamp(R.y,-1.,1.))*.31831);
   vec3 C=texture2D(clouds,env).rgb;
   float haze=max(rain,snow);
   vec3 skyColor=mix(vec3(.39,.55,.69),C*vec3(.83,.99,1.06),smoothstep(.0,.36,R.y));
   skyColor=mix(skyColor,vec3(.32,.41,.5)*(.64+.4*C.g),haze);
   float evening=dusk*(1.-dusk)*4.;
   skyColor=mix(skyColor,vec3(.74,.384,.19)+.35*skyColor,evening*(1.-smoothstep(.04,.36,R.y)));
   vec2 landscape=(wPoint.xz+R.xz*55.)*.035;
   float treeline=texture2D(canopy,landscape).r;
   float skyline=smoothstep(-.056,.027,R.y+wPoint.y*.014-.133-treeline*.41);
   vec3 outside=mix(vec3(.021,.041,.046)+vec3(.13,.173,.116)*treeline,skyColor,skyline);
   float fresnel=.16+.46*pow(1.-angle,3.);
   vec3 tint=mix(vec3(.75,.863,.99),diffuseColor.rgb,.29);
   vec3 paneReflection=outside*tint*fresnel*(1.-dusk*.879)*(.87+.25*id);
   float falloff=1.-.52*frame;
   vec3 litRoom=mix(vec3(1.,.604,.276),vec3(1.,.821,.63),id)*(.71+.49*shade);
   float lamp=length(totalEmissiveRadiance)*.78;
   totalEmissiveRadiance=(paneReflection+lamp*litRoom*(room+lightStrip*1.22*(1.-blind)))*(1.-frame)*(.61+.39*reveal);
   diffuseColor.rgb=mix(diffuseColor.rgb*(.113+.55*room)*falloff,vec3(.103,.126,.146)*(.44+.56*reveal),frame);
  `)
 }
 return m
}
