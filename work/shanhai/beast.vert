#version 330
uniform mat4 vp;
uniform float tm,u,fly;
uniform int kind;
in vec3 position,normal; in vec2 tex;
out vec3 pos,norm;out vec2 tc;
mat2 turn(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
void main(){
 vec3 p=position;vec3 n=normal;float t=tm;
 if(kind==0){
  float w=smoothstep(-.05,.15,p.z)*(1.-smoothstep(-.2,.01,p.y));
  mat2 r=turn(w*.22*sin(t*.91));
  p.xy=r*(p.xy-vec2(0,-.225))+vec2(0,-.225);n.xy=r*n.xy;
  r=turn(w*(.16*sin(t*1.44)+.049*cos(3.5*t)));
  p.yz=r*(p.yz-vec2(-.28,.07))+vec2(-.28,.07);n.yz=r*n.yz;
  p.x+=smoothstep(.04,.47,p.y)*.097*sin(t*1.62-p.y*4.);
  p.z+=.018*sin(1.65*t+p.y*6.)*smoothstep(-.31,.12,p.z);
  p.x+=fly*.06*sin(3.7*p.y+t*1.4);p.z+=fly*(.044*sin(t*1.84+5.*p.y)+.028);
 }
 if(kind==1){
  float s=sign(p.x);float w=smoothstep(.071,.181,abs(p.x))*smoothstep(-.235,-.089,p.z);
  float phase=tm*(1.35+fly*2.4)-abs(p.x)*1.45;
  float b=.43+.5*sin(phase);
  vec2 h=vec2(s*.074,.008);
  mat2 r=turn(-s*w*(.75+fly*.8)*b);
  p.xz=r*(p.xz-h)+h;n.xz=r*n.xz;
  r=turn(s*w*.45*b);p.xy=r*(p.xy-h)+h;n.xy=r*n.xy;
  r=turn(.21*sin(t*1.7)*smoothstep(.085,.22,p.z)*(1.-smoothstep(-.11,-.015,p.y)));
  p.yz=r*(p.yz-vec2(-.125,.1))+vec2(-.125,.1);n.yz=r*n.yz;
  p.x+=.035*sin(2.*t+p.z*5.)*(1.-smoothstep(-.46,-.1,p.z))*smoothstep(-.09,.24,p.y);
  p.z+=fly*.063*sin(phase+.7);float f=fly*(1.-smoothstep(-.38,-.16,p.z));p.y+=.19*f;p.z+=.15*f;
 }
 if(kind==2){
  float w=smoothstep(.254,.443,p.z)*(1.-smoothstep(.063,.151,abs(p.x)));
  mat2 r=turn(-w*.26*cos(t*.81));p.xy=r*p.xy;n.xy=r*n.xy;
  float a=smoothstep(.17,.357,abs(p.x))*(1.-smoothstep(.16,.29,p.z));
  r=turn(-a*(.12+.1*sin(t*1.25)+fly*1.04));p.yz=r*(p.yz-vec2(0,.251))+vec2(0,.251);n.yz=r*n.yz;
  p.z+=.006*sin(t*1.56)*smoothstep(-.03,.3,p.z);
 }
 pos=p;norm=n;tc=tex;
 gl_Position=vp*vec4(p,1);
}
