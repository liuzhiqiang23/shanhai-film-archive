#version 330
uniform sampler2D scene,layer,words,heading,texnoise;
uniform float tm,u,seed,exposure,black,caption,flash,heat,rain,glow,energy;
uniform int fx,has,mode;
in vec2 uv;out vec4 frag;
float hash(vec2 p){vec3 p3=fract(p.xyx*.1031);p3+=dot(p3,p3.yzx+33.33);return fract((p3.x+p3.y)*p3.z);}
vec3 burst(vec2 p,float k){
 float t=tm;vec2 q=p*k+vec2(.31*t,.45*t)*(.75+.8*heat);
 vec2 id=floor(q);
 float r=hash(id);
 vec2 z=fract(q)-.5+.31*sin(vec2(r*93.,r*133.)+t*vec2(1.12,.48));
 float a=length(z*vec2(1.4+.53*sin(r*43.+t*2.),1.));
 float l=pow(max(0.,1.-a*12.),2.)+smoothstep(.038,.016,a);
 return mix(vec3(.52,.89,1.),vec3(1.,.47,.11),heat)*l*max(0.,r-.51)*1.7;
}
void main(){
 vec2 p=(uv-.5)*vec2(2.35294,1.);
 vec3 col=texture(scene,uv).rgb;
 if(has!=0){
  vec4 over=texture(layer,uv);
  if(has==1)col=mix(col,over.rgb,over.a);
  if(has==2)col=over.rgb;
  if(has==3)col=mix(col,over.rgb*(.81+.18*uv.y),over.a);
 }
 if(fx==2 || fx==4 || fx==5){
  float t=tm;
  vec2 a=p-vec2(.04,.08);
  float r=length(a*vec2(.78,1.));float phi=atan(a.y,a.x);
  float w=texture(texnoise,vec2(.47+.1*sin(phi+.3*t),.29+.12*cos(phi+.3*t))+.024*t).r;
  vec3 g=mix(vec3(.14,.89,1.),vec3(1.,.42,.1),heat);
  if(fx==2){
   float amt=fract((tm+.12)*1.78);float d=abs(r-.34*amt);
   col+=g*(.23*exp(-d*165.)+.11*exp(-d*32.))*(1.-amt);
  }
  if(fx==4){
   float y=.16*sin(p.x*4.+t*1.5)+.24*cos(t*1.1+p.x*3.1);
   float d=abs(p.y-y-.032*w);
   col+=g*(.42*exp(-d*100.)+.17*exp(-d*12.))*(.3+w);
   col+=g*.29*exp(-abs(p.y-y+.053*w)*135.);
  }
  if(fx==5){
   vec2 v=vec2(p.x,.15+p.y)*vec2(1.,1.8);
   float d=abs(length(v)-.69+.08*sin(tm*2.)+.032*w);
   col+=g*(.57*exp(-d*142.)+.34*exp(-d*24.))*w;
  }
 }
 if(fx==6){
  vec2 j=vec2(p.x+.40,p.y);float k=step(abs(j.x),.51);
  float h=.002+(.01+.12*energy)*(.65+.34*cos(j.x*23.))*(.36+.64*hash(vec2(floor(j.x*125.),floor(tm*14.))));
  col+=vec3(.29,.96,.9)*k*step(abs(j.y),h)*step(.42,fract(j.x*125.))*.8;
  col+=vec3(.22,.6,.63)*exp(-abs(j.y)*28.)*k*.35;
 }
 if((mode>3 || fx>0) && !(tm>312. && tm<317.))col+=.63*burst(p,12.)+.36*burst(p+1.3,26.)+.28*burst(p*.72,5.);
 if(rain>0.){
  for(int i=0;i<3;i++){
   vec2 z=p*vec2(109.+41.*i,8.+3.*i)+vec2(14.,-14.)*tm*(1.+i*.21);
   float a=hash(floor(z));
   col+=vec3(.54,.8,.97)*rain*step(.69,a)*smoothstep(.10,.0,abs(fract(z.x)-.5))*smoothstep(.38,.01,abs(fract(z.y)-.5))*.37;
  }
 }
 if(glow>0.)col+=mix(vec3(.06,.35,.41),vec3(1.,.34,.04),heat)*glow*.014/(.03+length(vec2(p.x+.31,p.y+.04)));
 vec3 vign=vec3(1.-.26*dot(p*vec2(.78,1.48),p*vec2(.78,1.48)));
 col=clamp((col-.04)*1.105*exposure,.0,2.);
 col=mix(col,vec3(dot(col,vec3(.27,.61,.12))),.065);
 col=col*vign+vec3(.009,.016,.026);
 col+=.015*(hash(uv*vec2(1920,816)+fract(tm*8.21))-.5);
 col+=flash*vec3(1.,.9,.73);
 vec4 hd=texture(heading,uv);col=mix(col,hd.rgb,hd.a);
 col*=black;
 if(caption>0.){
  float ty=(uv.y-.816)*6.;
  if(ty>=0.&&ty<=1.){
   vec4 line=texture(words,vec2(uv.x,ty));
   col*=1.-.49*sin(ty*3.14159)*caption;
   col=mix(col,line.rgb,line.a*caption);
  }
 }
 frag=vec4(col,1.);
}

