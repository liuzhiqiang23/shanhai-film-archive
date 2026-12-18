#version 330
uniform sampler2D inscription;in vec3 original;in vec3 pos,norm;in vec2 tc;out vec4 frag;
uniform sampler2D ns,albedo,bump,rough;
uniform int kind;
uniform vec3 eye;
uniform float tm,u,heat;
void main(){
 vec3 N=normalize(norm);vec3 v=normalize(eye-pos);
 vec3 a=texture(albedo,tc).rgb;float metal=.26;
 if(kind<3){
  vec3 dx=dFdx(pos),dy=dFdy(pos);vec2 x=dFdx(tc),y=dFdy(tc);
  vec3 T=normalize(dx*y.y-dy*x.y);vec3 B=normalize(dy*x.x-dx*y.x);
  vec3 f=texture(bump,tc).rgb*2.-1.;
  N=normalize(N+.78*(T*f.x+B*f.y));
  metal=texture(rough,tc).b;
 }
 if(dot(N,v)<0.)N=-N;
 vec3 key=normalize(vec3(-.84+.3*sin(tm*.4),-.72,.95));
 float rim=pow(1.-max(dot(N,v),0.),3.);
 vec3 fill=normalize(vec3(.75,-.38,.17));
 vec3 back=normalize(vec3(.5,.98,.51));
 float light=max(dot(key,N),0.);
 vec3 gold=vec3(1.,.67,.33),ice=vec3(.33,.79,1.);
 vec3 color=a*(vec3(.17,.22,.265)+vec3(1.,.81,.60)*light*.88+ice*.42*max(dot(fill,N),0.));
 float glint=pow(max(dot(normalize(v+key),N),0.),44.);
 float glint2=pow(max(dot(normalize(v+back),N),0.),28.);
 color+=mix(vec3(1.),a,metal)*glint*(.16+metal*.52);
 color+=mix(ice,gold,heat)*(.25+metal*.45)*(glint2+rim*max(0.,dot(N,back)));
 color+=mix(ice,gold,heat)*rim*.16+a*.27*max(dot(N,back),0.);
 if(kind==1)color+=heat*a*vec3(.38,.21,.14)*(.7+.3*sin(4.*tm));
 if(kind==2)color+=ice*smoothstep(.16,.26,a.g-a.r)*(.47+.35*sin(4.*tm));
 if(kind>=4){
  if(tc.x>.5&&tc.x<.7)color+=a*(.9+.27*sin(tm*3.));
  color*=.89+.11*sin(272.*pos.z+20.*sin(pos.y*3.7)+sin(pos.x*50.));
  if(kind==4)color=mix(color,vec3(.19,.33,.34),smoothstep(2.,15.,length(eye-pos)));
  if(kind==5 && tm>=319.&&tc.x>.5&&tc.x<.6)color=mix(color,vec3(.088,.15,.15),u);
 }
 if(kind==3)color+=ice*rim*.18;
 if(kind>=3){
   vec2 g=pos.xz+vec2(.63,.24)*pos.y;
   float grime=texture(ns,g*(kind==4?.42:4.)).r;
   float grain=texture(ns,g*vec2(6.,36.)).r;
   color*=.65+.44*grime+.27*grain;
   color+=gold*pow(grime,4.)*rim*.48;
   if(kind==3)color+=ice*glint2*.28;
 }
 color+=mix(ice,gold,heat)*rim*.24*max(N.z+.33,0.);
 if(kind==2 && original.x>.28 && original.z<.0){
  vec2 st=vec2((original.x-.348)/.059,(-original.z-.070)/.033)+.5;
  if(all(greaterThan(st,vec2(0.)))&&all(lessThan(st,vec2(1.)))){
   float m=texture(inscription,st).r;
   float b=texture(inscription,st+vec2(.006,.024)).r;
   color=mix(color,vec3(.036,.063,.067),.91*m)+.64*gold*max(0.,b-m);
   color+=vec3(.16,.68,.72)*m*smoothstep(91.4,94.,tm)*(1.-smoothstep(96.,97.,tm));
  }
 }

 if(kind==0 && tm>=150. && tm<156.){
  float t=tm-150.;
  float f=texture(ns,vec2(.81*original.y-.16*t,original.z*3.7+.32*t)).r;
  float q=texture(ns,vec2(original.y*2.3+.35*t,original.x*1.29-.13*t)).r;
  float streak=pow(1.-abs(sin(9.*original.y+5.*f+4.*q-3.8*t)),4.);
  float shine=clamp(smoothstep(.2,2.,t)*(.23+streak+.4*q),0.,1.);
  color+=vec3(.028,.71,.96)*shine*(.36+.84*f)*smoothstep(-.06,.1,a.g-a.r);
 }
 frag=vec4(color,1.);
}

