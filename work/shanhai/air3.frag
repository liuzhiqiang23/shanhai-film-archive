#version 330
in vec2 uv;out vec4 frag;
uniform float tm,u,seed,travel;
uniform int mode;uniform float horizon;
uniform sampler2D ns,earth,clouds;
uniform sampler2DArray ridges;
float noise(vec2 a){return texture(ns,vec2(1.)-abs(mod(a,vec2(2.))-1.)).r;}
float hash(vec2 p){vec3 p3=fract(p.xyx*.1031);p3+=dot(p3,p3.yzx+33.33);return fract((p3.x+p3.y)*p3.z);}
vec3 space(vec2 p){
 vec2 s=p-vec2(u*.036,.04*seed);
 float a=noise(s*.34),b=noise(s*.67+1.1);
 vec3 sky=vec3(.007,.016,.035)+vec3(.048,.13,.17)*max(0.,a+b*.5-.52);
 for(int j=0;j<2;j++){
  vec2 q=s*(j==0?376.:142.);float r=hash(floor(q));
  sky+=step(.983,r)*smoothstep(.21,0.,length(fract(q)-.5))*(r-.98)*33.;
 }
 float fil=noise(s*.54+.04*noise(s*1.35));
 sky+=vec3(.18,.215,.33)*pow(fil,3.)*exp(-abs(p.y-.38*p.x+.134)*6.);
 vec2 center=mode==2?vec2(.48-u*.13,.04):mode==3?vec2(-.48+.12*u,.13):vec2(.3-u*.46,2.46);
 float rad=mode==2?.40+.031*u:mode==3?.73-u*.11:2.46-.26*u;
 if(tm>382.){center=vec2(.21-.22*u,.0);rad=.47-.17*u;}
 vec2 q=(p-center)/rad;
 float rho=length(q);float z=sqrt(max(0.,1.-dot(q,q)));
 vec3 n=vec3(q.x,-q.y,z);vec3 sun=normalize(vec3(-.92,.45,tm>355.?.62:.13));
 float light=max(.0,dot(n,sun));
 vec2 lon=vec2(atan(q.x,z)/6.283+.615+.004*tm,asin(clamp(q.y,-1.,1.))/3.14159+.5);
 vec3 al=texture(earth,lon).rgb;float cl=texture(clouds,lon+vec2(.0012*tm,0)).r;
 if(tm<347.)al=mix(al,vec3(1.,.83,.68)*dot(al,vec3(.34,.33,.33)),.7);
 vec3 col=(mix(al,vec3(.93,.96,1.),cl*.92)+.049)*pow(light,.72)+vec3(.008,.019,.033);
 col+=vec3(.16,.46,.91)*exp(-5.2*z)*(.15+light);
 float land=smoothstep(.015,.11,al.g-al.b+.035);
 float lights=pow(noise(lon*42.),7.)*noise(lon*355.);
 col+=vec3(1.,.58,.23)*land*lights*(1.-smoothstep(-.09,.11,dot(n,sun)))*2.9;
 col=mix(col,sky,smoothstep(.998,1.002,rho));
 col+=vec3(.17,.47,1.)*(.13+light)*exp(-max(0.,rho-1.)*47.)*smoothstep(.995,1.005,rho);
 vec2 star=p-center-vec2(-.91,-.413)*rad;
 return col+vec3(1.,.74,.47)*(.003/(length(star)+.001)+.16*exp(-abs(star.y)*130.-abs(star.x)*3.));
}
vec3 gorge(vec2 p){
 float warm=mode==6||mode==9?1.:mode==5?.61:0.;
 float water=max(0.,p.y-horizon);
 vec2 q=vec2(p.x,p.y-water*2.);
 float a=noise(vec2(p.x*.41,water*7.5)+tm*vec2(-.032,.08));
 float rip=noise(vec2(p.x*1.82,water*27.)-tm*vec2(.061,.16));
 q+=vec2(.083,.27)*water*(a-.5+.42*(rip-.5));
 float pan=travel*(u-.5);
 vec2 sun=vec2(-.54+sin(seed*1.7)*.31+pan*.21,-.236+.07*sin(seed));
 vec2 v=q*vec2(.27,.63)+vec2(.006*tm,seed*.061);
 float sky=noise(v)*.65+noise(2.74*v)*.26+.09*noise(v*7.);
 float l=length(q-sun);
 vec3 glow=mix(vec3(.91,.98,.98),vec3(1.,.63,.25),warm);
 vec3 haze=mix(vec3(.375,.625,.695),vec3(.88,.45,.23),warm);
 vec3 col=(.41+sky*.81+q.y*.43)*haze+glow*(.195/(.19+l)+.67*(1.-smoothstep(.044,.046,l)));
 for(int j=0;j<5;j++){
  float k=float(j)*.25;
  vec2 c=vec2(.5+.215*(q.x-pan*(.15+.8*k))+.173*sin(seed*.45+float(j)*.3),.46+(q.y+.041-.443*k)*.75);
  float val=texture(ridges,vec3(clamp(c,.001,.999),j)).r;
  vec3 base=mix(haze*.88,vec3(.014,.06,.079),k)*(.78+.39*val)+glow*val*.092;
  base+=glow*(.24-.20*k)*exp(-l*2.);
  float fog=noise(v*vec2(1.1,2.8)+vec2(k+.006*tm,k));
  base=mix(base,1.08*haze,.63*smoothstep(-.14,.22,q.y+(fog-.5)*.27)*(.93-.47*k));
  col=mix(col,base,smoothstep(.012,.084,val)*smoothstep(.0,.09,c.y));
 }
 float shafts=noise(vec2((q.x-sun.x)/(q.y+1.4)+tm*.003,.5));
 col+=glow*(.24*exp(-l*2.7)+.016/(.061+l))*shafts;
 col+=haze*(.074+sky*.17)*exp(-abs(q.y-horizon+.078)*10.);
 if(water>0.)col=col*vec3(.55,.79,.81)+glow*(.07*pow(rip,3.)+pow(.62*a+.38*rip,6.)*exp(-abs(p.x-sun.x)*4.)*2.2);
 if(mode==7)col*=vec3(.48,.70,.82);
 if(mode>=8)col*=mode==8?vec3(.16,.26,.34):vec3(.62,.47,.35);
 return col;
}
uniform sampler3D cum;
uniform int shot;
float density(vec3 p){
 vec3 s=p*vec3(.18,.34,.172)+vec3(.332,seed*.066,.12);
 float h=textureLod(cum,s,0.).r*.85+textureLod(cum,s*2.46,0.).r*.24;
 return clamp((h-.515)*2.3+.45-1.54*abs(p.y-.47),0.,1.);
}
vec3 skyRealm(vec2 p){
 float fire=shot>=190?1.:shot==163?.68:0.;
 float moon=shot==0||shot==169||shot==175?1.:0.;
 float dir=shot==169||shot==175?-1.:1.;
 vec2 sun=vec2((shot==134||shot==190?-.52:.57)-u*.184,-.205+.053*sin(seed));
 vec2 delta=p-sun;
 float l=length(delta);
 vec3 gold=mix(vec3(.94,1.,1.),vec3(1.2,.62,.24),fire);
 vec3 sky=mix(vec3(.044,.178,.295),vec3(.315,.157,.195),fire);
 vec3 haze=mix(vec3(.56,.812,.873),vec3(1.,.65,.38),fire);
 vec3 c=mix(sky,haze,smoothstep(-.52,.14,p.y));
 float high=noise(p*vec2(.34,.81)+vec2(.016*tm,.16*seed));
 c+=gold*(.11/(.14+l)+.21*high*high);
 c*=1.-.56*moon;
 c+=gold*(1.-smoothstep(.051,.054,l))*(.88-.48*moon);
 c+=gold*.054*exp(-abs(delta.y)*86.-abs(delta.x)*2.);
 if(shot==134||shot==163||shot==190||shot==0){
  for(int j=0;j<3;j++){
   float k=float(j)*.5;
   vec2 st=vec2(.4+.167*(p.x+u*dir*(.34+k*.71))+.116*sin(seed*3.4+k),.39+.87*(p.y-.095-.187*k));
   float z=texture(ridges,vec3(clamp(st,.001,.999),j)).r;
   vec3 m=mix(haze,sky,.451+.39*k)*(.76+.41*z-.44*moon);
   m+=.14*gold*exp(-l*4.);
   c=mix(c,m,smoothstep(.03,.14,z)*smoothstep(.0,.09,st.y));
  }
 }
 vec3 rd=normalize(vec3(p.x,p.y+.091,1.51));
 vec3 acc=vec3(0);float tr=1.;
 vec3 ray=vec3(dir*(u*1.51+.21*seed),.069*sin(tm*.78),.37*seed+.54*u);
 vec3 light=normalize(vec3(sun.x,-.79,.35));
 float r=hash(floor(gl_FragCoord.xy));
 for(int i=0;i<22;i++){
   float d=.36+.245*(float(i)+r);
   vec3 v=rd*d+ray;
   float fog=density(v);
   if(fog>.001){
    float shadow=density(v+light*.17);
    float edge=clamp(.41+(fog-shadow)*1.77,0.,1.);
    vec3 shade=mix(sky*.74+.13,haze*.72+gold*.34,edge);
    shade+=gold*(.37*edge+.067)*exp(-l*3.);
    shade*=1.-.48*moon;
    float alpha=1.-exp(-fog*.824);
    acc+=tr*shade*alpha;tr*=1.-alpha;
   }
   if(tr<.02)break;
 }
 return c*tr+acc;
}
vec3 chamber(vec2 p){
 vec2 q=vec2(p.x+.09*sin(seed)+.11*(u-.5),p.y);
 vec3 g=vec3(.073,.435,.508);
 float n=noise(p*vec2(.68,.31)+vec2(tm*.009,seed*.15));
 float mist=noise(p*vec2(1.11,.46)+.012*tm);
 float shafts=noise(vec2(.76*q.x/(q.y+1.53)+tm*.003,seed*.024));
 vec3 c=vec3(.024,.044,.059)+g*(.16+.29*n+.34*shafts)*(1.-smoothstep(.12,1.07,length(q*vec2(1.1,.69))));
 c+=vec3(.42,.72,.77)*exp(-length((q+vec2(.29,.46))*vec2(1.6,1.4))*2.99)*(.28+.54*shafts);
 if(p.y>horizon){
   float y=p.y-horizon;
   float rip=noise(p*vec2(1.6,17.)+vec2(.017,-.071)*tm);
   c*=.49+.28*rip;c+=vec3(.11,.29,.32)*pow(rip,4.)*exp(-abs(p.x+.19)*3.);
 }
 c+=g*mist*.26*exp(-abs(p.y-horizon)*16.);
 return c;
}


void main(){
 vec2 p=(uv-.5)*vec2(2.35294,1.);
 vec3 col;
 if(mode<=3)col=space(p);
 else if(shot==0 || (shot>=134 && shot<197))col=skyRealm(p);
 else if((shot>=78 && shot<=129)||shot==7||shot==39||shot==54||shot==60||shot==63)col=chamber(p);
 else if(mode<8)col=gorge(p);
 else{
  vec2 v=p*.31+vec2(.008*tm,seed*.1);
  float f=noise(v)*noise(v*1.7-.02*tm);vec3 g=mode==9?vec3(.84,.26,.062):vec3(.05,.49,.55);
  col=vec3(.009,.02,.032)+g*(.33*f+.24*exp(-length(p)*1.78))*(.3+noise(v*2.1));
  float h=length(p*vec2(.46,1.));
  col+=g*.085*exp(-h*2.);col=.53*col+gorge(p)*.78;
 }
 frag=vec4(col,1.);
}

