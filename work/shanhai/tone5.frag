#version 330
uniform sampler2D actor,scene,layer,words,heading,texnoise;
uniform float tm,u,seed,exposure,black,caption,flash,heat,rain,glow,energy;
uniform int cut4;uniform float rt;uniform int shot;uniform sampler3D cum;uniform vec3 foot;uniform float ink,blur; uniform int fx,has,mode;
in vec2 uv;out vec4 frag;
float mist(vec2 p){return texture(texnoise,1.-abs(mod(p,2.)-1.)).r;}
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
 if(blur>.01){
    vec2 r=vec2(1./1920.,1./816.)*blur;
    vec2 z=vec2(.63,.78);
    for(int i=1;i<=16;i++){
     z=mat2(-.737,.676,-.676,-.737)*z;
     col+=texture(scene,uv+z*r*sqrt(float(i)*.0625)).rgb;
    }
    col/=17.;
 }
 vec4 body=texture(actor,uv);
 if(cut4==35 || cut4==40){
  vec2 m=vec2(abs(p.x),p.y);
  float arch=abs(m.x-.79-.38*m.y);
  float bevel=smoothstep(.066,.061,arch);
  col=mix(col,vec3(.016,.032,.048)+vec3(.11,.21,.24)*exp(-abs(arch-.052)*300.),bevel);
  col+=vec3(.74,.27,.071)*exp(-abs(arch-.079)*240.)*smoothstep(.44,.4,abs(m.y));
  if(cut4==40){
    float d=length((p-vec2(.08,.0))*vec2(.91,1.));
    float a=atan(p.y,p.x-.08);
    col+=vec3(.28,.91,1.)*(.52*exp(-abs(d-.25)*380.)+.23*exp(-abs(d-.33)*180.)+.56*step(.66,fract(a*24.))*step(.29,d)*step(d,.302));
    col+=vec3(1.,.31,.04)*exp(-abs(p.y-.18*sin(p.x*3.+u))*312.)*smoothstep(.8,.52,m.x);
  }
 }
 if(cut4==65||cut4==69||cut4==75){
   col=mix(col,vec3(.95,.76,.52)*dot(col,vec3(.31,.56,.13)),.62);
   col+=vec3(.21,.126,.045)*smoothstep(.05,.42,p.y);
  }
  if(foot.z>0.){
   vec2 d=(uv-foot.xy)*vec2(2.353,1.)/foot.z;
   float rip=texture(texnoise,vec2(uv.x*2.,uv.y*12.+tm*.17)).r;
   if(d.y>0.&&uv.y>.53){
      vec2 v=vec2(uv.x+(rip-.5)*.023,foot.y-(uv.y-foot.y)*1.17+.027*(rip-.5));
      vec4 ref=texture(actor,v);
      col=mix(col,ref.rgb*vec3(.51,.71,.79),ref.a*.45*exp(-d.y*5.));
   }
   col*=1.-.58*exp(-dot(d*d,vec2(9.,327.)));
 }
 if(shot>=134&&shot<197)body.rgb=mix(body.rgb*vec3(.93,.985,1.04),col,.084);
 if(shot==78||shot==104)body.rgb*=vec3(.81,.91,.96);
 col=mix(col,body.rgb,body.a);
 if(has!=0){
  vec4 over=texture(layer,uv);
  if(cut4==35||cut4==94||cut4==118||cut4==168||cut4==198){
    float skin=smoothstep(.07,.24,over.r-over.b);
    over.rgb=mix(over.rgb,vec3(.82,.90,.98)*mix(over.rgb,vec3(dot(over.rgb,vec3(.32,.5,.18))),.34)+vec3(.024,.009,.012),skin);
  }
  if(has==1)col=mix(col,over.rgb,over.a);
  if(has==2)col=over.rgb;
  if(has==3)col=mix(col,over.rgb*(.81+.18*uv.y),over.a);
 }
 if(shot>=134 && shot<197 && has!=2){
   float dir=shot==169||shot==175?-1.:1.;
   vec3 coord=vec3(p.x*.31+u*.64*dir,p.y*.64+.34,tm*.026);
   float f=.69*texture(cum,coord).r+.31*texture(cum,coord*2.47).r;
   float v=smoothstep(.17,.82,f)*smoothstep(-.27,.38,p.y+.43*(f-.41));
   float rise=shot==134?.86*(1.-smoothstep(.02,.31,u)):shot==169?.42*smoothstep(.7,.96,u):0.;
   float amt=(shot==163||shot==156||shot==140)?.36:.88;
   vec3 fog=shot>=190?vec3(.97,.72,.51):shot==169||shot==175?vec3(.32,.58,.72):vec3(.72,.877,.95);
   col=mix(col,fog*(.78+.28*f),min(.91,v*amt+rise*f));
 }
 if(shot>=78&&shot<=129){
   float m=texture(cum,vec3(.3*p.x+.012*tm,p.y+.1,.13*seed)).r;
   float r=mist(vec2(.72*p.x,24.*p.y+.08*tm));
   float level=shot==83?.443:foot.y-.5;
   if(shot==83||shot==78){
    vec2 q=vec2(p.x,6.*(p.y-level));
    float v=length(q)+.023*(r-.5);
    col*=1.-.42*exp(-12.*v*v);
    col+=vec3(.19,.47,.49)*smoothstep(-.08,.04,q.y)*exp(-v*3.8)*max(0.,cos(52.*v-3.*tm))*.43;
   }
   col=mix(col,vec3(.25,.48,.52),m*m*.46*smoothstep(.13,.45,p.y));
 }
 if(mode>3 && has!=2){
    float veil=mist(uv*vec2(.45,1.78)+vec2(.012*tm,.01*seed));
    vec3 light=mode==9?vec3(1.,.31,.047):mode==5?vec3(.95,.6,.31):vec3(.31,.64,.78);
    col+=light*(.04+.20*veil*veil)*exp(-abs(p.y-.265+.12*veil)*10.)*(1.-.74*body.a);
    if(mode==9){
     float f=mist(uv*vec2(.62,1.7)-tm*.017);
     col+=vec3(1.,.405,.112)*(.25+f)*exp(-length((p-vec2(.21,-.128))*vec2(1.4,1.8))*2.8)*(1.-.91*body.a);
    }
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
 if((mode>3 || fx>0) && shot<134 && !(tm>312. && tm<317.))col+=(has==1 ? (1.-.94*texture(layer,uv).a) : 1.)*(.36*burst(p,12.)+.24*burst(p+1.3,26.)+.16*burst(p*.72,5.));
 if(rain>0.){
  for(int i=0;i<3;i++){
   vec2 z=p*vec2(109.+41.*i,8.+3.*i)+vec2(14.,-14.)*tm*(1.+i*.21);
   float a=hash(floor(z));
   col+=vec3(.54,.8,.97)*rain*step(.69,a)*smoothstep(.10,.0,abs(fract(z.x)-.5))*smoothstep(.38,.01,abs(fract(z.y)-.5))*.37;
  }
 }
 if(cut4==79){
  float dt=min(abs(rt-79.19),abs(rt-80.93));
  float k=exp(-6.*mod(dt,.455))*step(dt,1.34);
  col+=vec3(.14,.56,.69)*k*exp(-abs(length(p)-.07-.75*mod(dt,.455))*88.);
 }
 if(cut4==65){float d=mist(uv*vec2(.76,1.4)+rt*vec2(.18,.06));col=mix(col,vec3(.82,.52,.27),.1+.43*d*d);}
 if(cut4==35){col+=vec3(.17,.042,.01)*exp(-abs(p.y+.38)*82.)*(.53+.45*sin(rt*6.));}
 if(cut4==188||cut4==194){col*=vec3(.96,.82,.7);col+=vec3(.22,.032,.008)*exp(-length(p)*4.)*(.7+.29*sin(rt*2.2));}
 if(glow>0.)col+=mix(vec3(.06,.35,.41),vec3(1.,.34,.04),heat)*glow*.014/(.03+length(vec2(p.x+.31,p.y+.04)));
 vec3 vign=vec3(1.-.26*dot(p*vec2(.78,1.48),p*vec2(.78,1.48)));
 col=clamp((col-.04)*1.105*exposure,.0,2.);
 col=mix(col,vec3(dot(col,vec3(.27,.61,.12))),.065);
 col=col*vign+vec3(.009,.016,.026);
 col+=.015*(hash(uv*vec2(1920,816)+fract(tm*8.21))-.5);
 col+=flash*vec3(1.,.9,.73);
 vec4 hd=texture(heading,uv);col=mix(col,hd.rgb,hd.a);
 if(ink>0.){
   float a=texture(texnoise,uv*vec2(.92,2.1)+.13*uv.x).r;
   float b=texture(texnoise,uv*vec2(2.,14.)+.27*uv.x).r;
   float edge=uv.x*.72+uv.y*.28+.33*(a-.5)+.13*(b-.5);
   col=mix(col,vec3(.009,.022,.032),smoothstep(1.22-1.51*ink,1.27-1.51*ink,edge));
 }
 col*=black;
 if(caption>0.){
  float ty=(uv.y-.816)*6.;
  if(ty>=0.&&ty<=1.){
   vec4 line=texture(words,vec2(uv.x,ty));
   col*=1.-.49*sin(ty*3.14159)*caption;
   col=mix(col,line.rgb,line.a*caption);
  }
 }

 if(cut4==198){col*=vec3(1.,.92,.87);col+=vec3(.23,.077,.014)*exp(-length(p-vec2(.78,.21))*3.)*(.93+.24*sin(rt*9.));}
 if(cut4==123){
  float hit=exp(-pow((rt-127.42)*4.,2.));
  col+=vec3(.34,.9,.9)*hit*exp(-3.22*length(p));
 }
 if(cut4==145){col*=vec3(.81,.96,1.)*(1.-.21*u);col+=vec3(.016,.14,.23)*smoothstep(.54,1.,u);}
 if(cut4==159){col=mix(col,vec3(.81,.94,1.),.48*(1.-smoothstep(0.,.18,u)));}
 if(cut4==194)col*=mix(vec3(1.),vec3(.46,.22,.17),smoothstep(.05,.85,u));
 frag=vec4(col,1.);
}

