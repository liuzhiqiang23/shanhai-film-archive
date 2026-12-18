#version 330
in vec2 uv;out vec4 frag;
uniform sampler2D film,texnoise;
uniform float u,t;
uniform int sc;
uniform vec4 rect;
float noise(vec2 p){return texture(texnoise,fract(p)).r;}
float h(vec2 p){vec3 q=fract(p.xyx*vec3(.113,.169,.175));q+=dot(q,q.zyx+32.31);return fract((q.x+q.y)*q.z);}
vec3 fleck(vec2 p,float k,float ff,float gust){
 vec2 a=p*k+vec2(t*(.17+gust*2.3),t*.27)*ff;
 vec2 id=floor(a);float n=h(id);vec2 q=fract(a)-.5+.28*vec2(cos(t*.49+n*253.),sin(n*412.+t*.62));
 float s=.016+.033*n*n;
 float r=length(q*vec2(1.-gust*.65,1.));
 return vec3(1.,.78,.51)*step(.65,n)*(.44+.35*sin(t*1.5+n*42.))*exp(-r*r/s/s);
}
void main(){
 vec2 p=(uv-.5)*vec2(2.35294,1.);
 float w=u*u*(3.-2.*u)*.66+u*.34;
 vec2 uv0=vec2(rect.x+w*rect.z,rect.y+w*rect.w);
 float scale=sc==9?.82+.134*w:sc==13?.87+.106*w:sc==21?.98-.153*w:sc==53?.96-.09*w:sc==5?.93-.12*w:.978-.077*w;
 vec2 a=uv0+(uv-.5)*scale;
 a=clamp(a,.001,.999);
 vec3 c=texture(film,a).rgb;float d=length(p*vec2(.66,1.3));
 float gust=sc==13||sc==17||sc==21||sc==62?1.:0.;
 float n=noise(vec2(.14*t+.4*p.x,p.y*1.56));
 float v=noise(vec2(.044*t+p.x*.16,p.y*.78+n*.09));
 float glow=pow(max(0.,v*.72+n*.28),2.);
 if(gust>0.){
  float f=glow*smoothstep(-.41,.43,p.y);
  c=mix(c,vec3(.93,.666,.381),f*(sc==17?.77:.49));
  c+=vec3(1.,.63,.36)*.096*glow;
 }else{
  float shaft=.6*noise(vec2((p.x+.45*p.y+.04*t)*1.3,.11))+.4*noise(vec2(p.x*2.2+p.y,.25));
  c+=vec3(.18,.124,.059)*shaft*shaft*smoothstep(.38,-.33,p.y);
 }
 c+=fleck(p,7.,.87,gust)*.29+fleck(p,13.,1.31,gust)*.32+fleck(p,25.,1.79,gust)*.19;
 if(sc==5){
  float k=t-7.25;float phase=mod(k,.455);float r=length((a-vec2(.45,.40))*vec2(2.35,1.));
  c+=vec3(.96,.61,.25)*step(0.,k)*step(k,1.36)*exp(-abs(r-.035-phase*.89)*98.-phase*9.)*.36;
 }
 if(sc==165)c*=vec3(.84+.13*sin(4.*t),.96+.04*sin(4.*t),1.);
 c*=1.-.21*d*d;c+=vec3(.008,.012,.018)+.017*(h(uv*1842.+fract(t*4.3))-.5);
 frag=vec4(c,1.);
}
