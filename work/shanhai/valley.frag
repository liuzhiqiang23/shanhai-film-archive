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
void main(){
 vec2 p=(uv-.5)*vec2(2.35294,1.);
 vec3 col;
 if(mode<=3)col=space(p);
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

