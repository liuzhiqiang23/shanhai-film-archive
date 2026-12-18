#version 330
in vec3 pos,norm;in vec2 tc;out vec4 frag;
uniform sampler2D albedo,bump,rough;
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
 frag=vec4(color,1.);
}
