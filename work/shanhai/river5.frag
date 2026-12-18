#version 330
uniform sampler2D ns;
uniform vec3 eye;
uniform float time;
uniform int water;
in vec3 p;in vec3 N;in vec3 d;
out vec4 frag;
float noise(vec2 v){return texture(ns,1.-abs(mod(v,2.)-1.)).r;}
float river(float y){return sin(.25*y+1.)*3.5+sin(.63*y-.57)*.82;}
void main(){
 float r=length(p-eye);
 vec3 l=normalize(vec3(.47,1.,.8)),v=normalize(eye-p);
 vec3 sky=vec3(.72,.875,.884),sun=vec3(1.15,.87,.50);
 float haze=exp(-.051*max(0.,r-3.));
 vec3 q=p*.48+vec3(.021*time,0.,0.);
 float m=noise(.078*q.xy+vec2(.1,.3));
 float a=noise(.49*q.xy+q.z*.11);
 float b=noise(q.yz*.82+q.x*.31);
 float c=noise(q.xy*2.84);
 vec3 col;
 if(water==0){
  vec3 n=normalize(N+vec3(a-.5,b-.5,c-.5)*.65);
  float lit=clamp(dot(n,l),0.,1.)*d.x;
  vec3 stone=mix(vec3(.095,.143,.149),vec3(.46,.43,.32),.46+.38*d.y+.12*a);
  float forest=smoothstep(.14,.61,n.z+.81*(a-.51)-.07*p.z);
  vec3 moss=mix(vec3(.013,.09,.068),vec3(.17,.318,.146),smoothstep(.18,.87,.63*b+.56*c));
  vec3 al=mix(stone,moss,forest);
  float ao=.53+.47*smoothstep(-.01,.5,p.z);
  col=al*(vec3(.33,.49,.62)+sun*(1.18*lit+.22*d.x))*(.43+.61*a+.54*c)*ao;
  col+=vec3(.058,.19,.165)*exp(-4.*abs(d.z));
 }else{
  float dist=p.x-river(p.y);
  vec2 st=vec2(dist,p.y+1.2*time);
  float rip=noise(st*vec2(.51,.122));
  float f=noise((st+vec2(.07*rip,time*.6))*vec2(2.2,.37));
  float curl=noise(vec2(st.x*.43,st.y*1.39)+f*.042);
  vec3 n=normalize(vec3((f-.5)*.32,(curl-.5)*.53,1.));
  float spec=pow(max(0.,dot(n,normalize(v+l))),111.);
  float edge=smoothstep(.52,1.56,abs(dist)+.33*(a-.5));
  col=mix(vec3(.017,.19,.23),vec3(.052,.61,.61),.6*rip+.44*f);
  col+=vec3(.15,.52,.5)*pow(f,3.);
  col+=sky*pow(1.-max(dot(v,n),0.),3.3)*.89+sun*spec*2.6;
  col+=vec3(.57,1.,.96)*smoothstep(.65,.93,.54*curl+.42*f+.26*edge);
  float lum=abs(dist-.26*sin(p.y*1.8+time*2.)-.48*(f-.5));
  col+=vec3(.24,.81,.86)*(.15+.78*pow(.5+.5*cos(.97*st.y+time),7.))*exp(-lum*4.);
 }
 float fog=.48*smoothstep(.16,.8,m+.4*a)*exp(-max(p.z,0.)*.84)*smoothstep(4.,25.,r);
 col=mix(sky,col,haze*(1.-fog));
 frag=vec4(col,1.);
}

