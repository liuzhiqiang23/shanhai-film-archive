#version 330
uniform vec3 eye,dir,rt,up,head,mid,tail;
uniform float tm,depth,zoom;
uniform sampler3D vol;
uniform sampler2DArray crags;
in vec2 uv;
layout(location=0)out vec4 back;
layout(location=1)out vec4 front;
const vec3 gold=vec3(1.,.67,.32);
const vec3 sun=vec3(-.861,.505,.071);
float sat(float a){return clamp(a,0.,1.);}
float noise(vec3 p){return textureLod(vol,p,0.).x;}
float skyNoise(vec3 p){return .65*noise(p)+.25*noise(p*3.5)+.1*noise(p*10.);}
vec3 sky(vec3 ray){
 float a=length(ray-sun),h=ray.z;
 float l=exp(-a*3.);
 vec3 horizon=vec3(.65,.78,.82)+vec3(.64,.18,.0)*l;
 vec3 color=mix(horizon,vec3(.042,.19,.33),smoothstep(-.05,.295,h));
 vec3 pt=ray*vec3(.56,.56,1.4)+vec3(0,.001*tm,.21);
 float high=skyNoise(pt+.08*noise(pt*.6));
 color=mix(color,vec3(.80,.83,.85)+gold*.4*l,smoothstep(.28,.82,high)*.72);
 color+=gold*(.48*l+.039/(.065+a)+.15*exp(-abs(ray.z-.07)*16.)*l);
 color+=vec3(1.,.94,.71)*(1.-smoothstep(.022,.0235,a))*2.;
 color+=gold*.18*exp(-abs(h-.071)*360.-abs(a)*6.);
 for(int j=0;j<5;j++){
   float k=float(j)*.25;
   float radius=35.-float(j)*7.;
   vec2 delta=eye.xy-vec2(0,-2.8);
   vec2 r=normalize(ray.xy);
   float t=dot(r,delta);
   float d=(sqrt(t*t+radius*radius-dot(delta,delta))-t)/length(ray.xy);
   vec3 pos=eye+ray*d;
   float theta=atan(pos.y+2.8,-pos.x);
   vec2 st=vec2(theta*.37+.37+float(j)*.233,.32+float(j)*.021-(pos.z/radius)*2.5);
   float g=textureLod(crags,vec3(st.x,clamp(st.y,.002,.998),j),.7).r;
   float face=textureLod(crags,vec3(st.x+.00066,clamp(st.y-.001,.002,.998),j),1.3).r;
   float rim=clamp(g-face,0.,.65);
   vec3 rock=mix(vec3(.38,.56,.65),vec3(.022,.093,.132),.25+.75*k)*(.62+.54*g);
   rock+=gold*(.13*g*g+.37*rim)+gold*l*(.57-.35*k);
   float fog=1.-smoothstep(-.12,.094,pos.z/radius+.06*noise(pos*.055));
   rock=mix(rock,horizon+gold*.33*l,.33*fog+.33*(1.-k)+.145);
   color=mix(color,rock,smoothstep(.004,.064,g)*(1.-smoothstep(.89,.999,st.y)));
 }
 return color;
}
float segment(vec3 p,vec3 a,vec3 b){
 vec3 d=b-a;return length(p-a-d*sat(dot(p-a,d)/dot(d,d)));
}
float density(vec3 p){
 vec3 v=(p+vec3(-tm*.038,tm*.024,.11))*vec3(.254,.254,.32);
 vec2 n=textureLod(vol,v,0.).rg;
 float d=.40*n.x+.13*n.y+.21*noise(v*2.41+n.y*.09)+.16*noise(v*6.25)+.10*noise(v*15.6);
 float gap=length(p.xy-vec2(.25,-2.14));
 float rise=.33*exp(-gap*gap*1.4)+.22*exp(-pow(abs(p.y+5.3),2.)*3.);
 return max(0.,(d-.5)*1.64+.31-.89*abs(p.z+.78-rise));
}
void main(){
 vec2 q=(uv-.5)*zoom*vec2(.7826087,.3326087);
 vec3 rd=normalize(dir+q.x*rt+q.y*up);
 float sunDist=length(rd-sun);
 float glow=exp(-sunDist*3.1);
 vec3 atm=sky(rd);
 float shaft=skyNoise(vec3(normalize((rd-sun).xy+vec2(.02,.03))*.8,tm*.012));
 atm+=gold*pow(shaft,3.)*.22*glow;
 float jitter=fract(52.982*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));
 vec3 A=vec3(0);float T=1.;
 float zcut=depth/dot(rd,dir);
 front=vec4(0.,0.,0.,1.);
 for(int i=0;i<STEPS;i++){
   float u=(float(i)+jitter)/float(STEPS);
   float z=.12+2.2*u+8.3*u*u;
   float dz=(2.2+16.6*u)/float(STEPS);
   vec3 p=eye+z*rd;
   if(p.z<1.45&&p.z> -1.95){
    float f=density(p);
     float arc=exp(-pow(abs((tm-3.65)*1.62),2.))+.88*exp(-pow(abs((tm-8.92)*1.66),2.))+.31*exp(-pow(abs((tm-0.05)*2.1),2.));
     if(arc>.003&&z<zcut){
      vec3 curl=p*vec3(.27,.34,.91)+vec3(.09*tm,0.,.074*tm);
      float n=skyNoise(curl+.088*noise(curl*1.4));
      float vein=abs(z-zcut*.76-.24*(n-.5));
      f+=arc*max(0.,n-.26)*1.68*exp(-vein*vein*4.9);
     }
    if(f>.001){
     float light=density(p+vec3(-.17,.10,.17))+.7*density(p+vec3(-.46,.27,.36));
     float tr=exp(-light*5.8);
     float dist=min(segment(p,head,mid),segment(p,mid,tail));
     float wake=1.-.83*exp(-dist*dist*18.);
     float b=1.-exp(-dz*f*mix(2.5,6.6,smoothstep(zcut-.2,zcut+.5,z))*wake);
     vec3 c=mix(vec3(.04,.13,.215),vec3(.34,.55,.65),sat(.76+p.z*.56-f*.5));
     c+=vec3(1.,.79,.55)*tr*(.42+.20*glow);
     c+=gold*(.10+tr*.19)*glow;
     vec3 shadow=p+vec3(-.55,.38,1.)*max(0.,head.z-p.z);
     float sd=min(segment(shadow,head,mid),segment(shadow,mid,tail));
     c*=1.-.32*exp(-sd*sd*13.)*smoothstep(.01,.35,head.z-p.z);
     c=mix(c,atm,smoothstep(4.,12.,z)*.44);
     A+=T*b*c;T*=1.-b;
    }
   }
   if(z<zcut)front=vec4(A,T);
   if(T<.012)break;
 }
 back=vec4(A+T*atm,1.);
}

