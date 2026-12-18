#version 330
uniform mat4 vp;
uniform float tm,u,fly;
uniform int kind;
in vec4 weights;in vec3 position,normal; in vec2 tex;
out vec3 original;out vec3 pos,norm;out vec2 tc;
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
  float s=sign(position.x),phase=tm*1.64;
  float b=.47+.42*sin(phase-.32);
  vec2 h=vec2(s*.087,.024);
  mat2 r=turn(-s*weights.x*(.62+.41*fly)*b);
  p.xz=r*(p.xz-h)+h;n.xz=r*n.xz;
  r=turn(s*weights.x*.18*b);p.xy=r*(p.xy-h)+h;n.xy=r*n.xy;
  r=turn(.11*sin(t*1.7)*weights.y);
  p.yz=r*(p.yz-vec2(-.132,.101))+vec2(-.132,.101);n.yz=r*n.yz;
  r=turn(.09*cos(t*1.13)*weights.y);
  p.xy=r*(p.xy-vec2(0.,-.14))+vec2(0.,-.14);n.xy=r*n.xy;
  p.x+=.021*sin(2.*t+position.z*5.)*weights.z;
  p.z+=.009*sin(phase+.7);
 }
 if(kind==2){
  mat2 r=turn(-weights.w*.181*cos(t*.81));p.xy=r*p.xy;n.xy=r*n.xy;
  r=turn(-weights.z*.124*fly);
  p.yz=r*(p.yz-vec2(-.063,-.044))+vec2(-.063,-.044);n.yz=r*n.yz;
  r=turn(-weights.y*(.115+.69*fly));
  p.yz=r*(p.yz-vec2(.008,.142))+vec2(.008,.142);n.yz=r*n.yz;
  r=turn(-weights.x*(.078+.043*sin(t*1.25)+.64*fly));
  p.yz=r*(p.yz-vec2(0,.322))+vec2(0,.322);n.yz=r*n.yz;
 }
 original=position;pos=p;norm=n;tc=tex;
 gl_Position=vp*vec4(p,1);
}
