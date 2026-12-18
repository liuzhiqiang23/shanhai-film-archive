#version 330
in vec2 uv;out vec4 frag;
uniform float tm,u,seed,travel;
uniform int mode;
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
 col=mix(col,sky,smoothstep(.998,1.002,rho));
 col+=vec3(.17,.47,1.)*(.13+light)*exp(-max(0.,rho-1.)*47.)*smoothstep(.995,1.005,rho);
 vec2 star=p-center-vec2(-.91,-.413)*rad;
 return col+vec3(1.,.74,.47)*(.003/(length(star)+.001)+.16*exp(-abs(star.y)*130.-abs(star.x)*3.));
}
vec3 gorge(vec2 p){
 float warm=mode==6?1.:mode==5?.55:0.;
 float horizon=mode==7?-.03:.22;
 float water=max(0.,p.y-horizon);
 vec2 q=vec2(p.x,p.y-water*2.);
 float a=noise(vec2(p.x*.25,water*3.5)+tm*vec2(-.03,.007));
 q.y+=water*(a-.5)*.4;
 q.x+=water*(a-.5)*.088;
 float pan=travel*(u-.5);
 vec2 sun=vec2(-.51+sin(seed*1.7)*.31+pan*.21,-.236+.07*sin(seed));
 float sky=noise(q*vec2(.23,.52)+vec2(.005*tm,seed*.061));
 float l=length((q-sun)*vec2(.92,1.));
 vec3 glow=mix(vec3(.4,.78,.94),vec3(1.,.6,.21),warm);
 vec3 haze=mix(vec3(.33,.59,.67),vec3(.78,.4,.211),warm);
 vec3 col=(.44+sky*.75+q.y*.36)*haze+glow*(.27/(.17+l)+.7*smoothstep(.078,.075,l));
 for(int j=0;j<5;j++){
  float k=float(j)*.25;
  vec2 coord=vec2(.5+.195*(q.x-pan*(.15+.8*k))+.18*sin(seed*.45+float(j)*.3),.53+(q.y+.12-.35*k)*.64);
  float val=texture(ridges,vec3(clamp(coord,.001,.999),j)).r;
  val*=.89+.25*sky;vec3 base=mix(haze*(.79-k*.66),vec3(.012,.055,.059),.15+.37*k)*(.65+.60*val);
  base+=glow*(.24-.19*k)*exp(-l*2.)+haze*max(0.,q.y+.15)*(.58-k*.32);
  col=mix(col,base,smoothstep(.015,.09,val)*smoothstep(-.025,.12,coord.y));
 }
 col+=glow*(.16*exp(-l*2.7)+.019/(.062+l))*noise(vec2((q.x-sun.x)/(q.y+1.4)+tm*.001,.5));
 col+=haze*(.12+sky*.16)*exp(-abs(q.y-.12)*10.);
 if(water>0.)col=col*vec3(.57,.76,.79)+glow*pow(a,6.)*exp(-abs(p.x-sun.x)*4.)*1.5;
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
  col+=g*.085*exp(-h*2.);
 }
 frag=vec4(col,1.);
}

