import * as T from 'three'

// One scene pass. Reuse its depth for contact shading rather than drawing the
// full campus again. Smaller devices keep the native multisampled canvas.
export function lakeLens(renderer,camera,scene,canvas,mobile,dusk,weather){
 const direct=()=>renderer.render(scene,camera)
 const options=new URLSearchParams(location.search)
 const gl=renderer.getContext()
 const use=options.get('quality')
 if(use==='lite'||(mobile&&use!=='high')||!renderer.extensions.has('EXT_color_buffer_float')){
  canvas.dataset.quality='lite'
  return direct
 }
 const depth=new T.DepthTexture(1,1,T.UnsignedIntType)
 const counts=gl.getInternalformatParameter(gl.RENDERBUFFER,gl.RGBA16F,gl.SAMPLES)
 const msaa=counts.includes(4)?4:counts.includes(2)?2:0
 const image=new T.WebGLRenderTarget(1,1,{depthTexture:depth,type:T.HalfFloatType,samples:msaa})
 const spread=()=>new T.WebGLRenderTarget(1,1,{depthBuffer:false,type:T.HalfFloatType})
 const shine=spread(),blur=spread(),bloom=spread()
 const screen=new T.OrthographicCamera(-1,1,1,-1,0,2),quad=new T.Mesh(new T.PlaneGeometry(2,2),null)
 quad.frustumCulled=false
 const size=new T.Vector2(),inv=new T.Vector2(),clip=new T.Vector2()
 const uniforms={picture:{value:image.texture},distanceMap:{value:depth},size:{value:inv},clip:{value:clip},glow:{value:bloom.texture},dusk,rain:weather.rain,snow:weather.snow}
 function pass(source,body){
  return new T.ShaderMaterial({
   uniforms:{...uniforms,source:{value:source.texture}},depthTest:false,depthWrite:false,
   vertexShader:'varying vec2 p;void main(){p=uv;gl_Position=vec4(position.xy,0.,1.);}',
   fragmentShader:`varying vec2 p;
    uniform vec2 size,clip;
    uniform float dusk,rain,snow;
    uniform sampler2D source,picture,distanceMap,glow;
    ${body}`})
 }
 const bright=pass(image,`
  void main(){
   vec3 color=vec3(0.);
   for(int i=0;i<4;i++){
    vec2 delta=vec2(float(i%2),float(i/2))*2.-1.;
    vec3 c=texture2D(source,p+delta*size).rgb;
    float L=dot(c,vec3(.3,.59,.11));
    color+=min(c,vec3(3.))*smoothstep(.54-.26*dusk,1.02-.2*dusk,L)*.25;
   }
   gl_FragColor=vec4(color,1.);
  }`)
 function gaussian(source,axis){return pass(source,`
  void main(){
   vec2 a=vec2(${axis})*size*6.;
   vec3 col=texture2D(source,p).rgb*.163;
   for(int j=1;j<=5;j++){
    float d=float(j);
    col+=(texture2D(source,p+a*d).rgb+texture2D(source,p-a*d).rgb)*.162*exp(-.079*d*d);
   }
   gl_FragColor=vec4(col,1.);
  }`)}
 const xBlur=gaussian(shine,'1.,0.'),yBlur=gaussian(blur,'0.,1.')
 const finish=pass(image,`
  float linearDepth(vec2 uv){
   float z=textureLod(distanceMap,uv,0.).x;
   return clip.x/(1.-z*(1.-clip.x/clip.y));
  }
  float horizon(vec2 uv,float z,float r,float reach){
   float delta=z-linearDepth(uv);
   return delta*inversesqrt(delta*delta+r*r)*(1.-smoothstep(reach*.38,reach,abs(delta)));
  }
  float occlusion(float z){
   if(z>560.)return 1.;
   float unit=z*size.y*.708;
   float reach=clamp(.67+.019*z,.75,5.);
   float pixels=clamp(reach/unit,4.,62.);
   float sum=0.;
   vec2 dir=vec2(.981,.194);
   for(int i=0;i<16;i++){
    float t=(float(i)+.45)/16.;
    vec2 stepPx=round(dir*(1.+pixels*t*t*.91));
    vec2 off=stepPx*size;
    float r=length(stepPx)*unit;
    float a=horizon(p+off,z,r,reach);
    float b=horizon(p-off,z,r,reach);
    sum+=max(0.,a+b-.084);
    dir=mat2(.36236,.93204,-.93204,.36236)*dir;
   }
   return 1.-min(.50,sum*.079)*(1.-smoothstep(220.,560.,z));
  }
  void main(){
   vec3 c=texture2D(picture,p).rgb;
   vec2 o=size*1.29;
   vec3 rim=.25*(texture2D(picture,p+o).rgb+texture2D(picture,p-o).rgb+
     texture2D(picture,p+vec2(o.x,-o.y)).rgb+texture2D(picture,p+vec2(-o.x,o.y)).rgb);
   c+=clamp(c-rim,-c*.27,vec3(.11))*.24;
   float z=linearDepth(p);
   float ao=occlusion(z);
   float L=dot(c,vec3(.2126,.7152,.0722));
   c*=mix(ao,1.,smoothstep(.53,1.38,L));
   // Cool indirect light and a soft warm shoulder keep limestone and lamps legible.
   float a=smoothstep(.013,.43,L);
   c*=mix(vec3(.88,.99,1.12),vec3(1.042,1.,.955),a);
   float gray=dot(c,vec3(.22,.68,.10));
   c=mix(vec3(gray),c,1.05+.035*rain);
   vec2 v=p-.5;
   c*=1.025-.41*dot(v,v);
   c+=texture2D(glow,p).rgb*(.092+.19*dusk+rain*.057);
   c=pow(max(c,vec3(.0)),vec3(1.045))*(1.155+.04*snow);
   vec3 head=max(c-.57,vec3(0.));
   c=min(c,vec3(.57))+head/(1.+head*1.60);
   c+=vec3(.001,.002,.004);
   gl_FragColor=vec4(c,1.);
   #include <colorspace_fragment>
  }`)
 function full(mat,target){
  quad.material=mat
  renderer.setRenderTarget(target)
  renderer.render(quad,screen)
 }
 let active=true
 canvas.dataset.quality='high'
 canvas.dataset.samples=msaa
 return ()=>{
  if(!active)return direct()
  renderer.getDrawingBufferSize(size)
  if(image.width!==size.x||image.height!==size.y){
   image.setSize(size.x,size.y)
   inv.set(1/size.x,1/size.y)
   for(const target of [shine,blur,bloom])target.setSize(Math.ceil(size.x/4),Math.ceil(size.y/4))
   renderer.setRenderTarget(image)
   if(gl.checkFramebufferStatus(gl.FRAMEBUFFER)!==gl.FRAMEBUFFER_COMPLETE){
    renderer.setRenderTarget(null);active=false;canvas.dataset.quality='lite'
    for(const t of [image,shine,blur,bloom])t.dispose()
    return direct()
   }
  }
  clip.set(camera.near,camera.far)
  renderer.setRenderTarget(image);renderer.render(scene,camera)
  full(bright,shine);full(xBlur,blur);full(yBlur,bloom);full(finish,null)
 }
}
