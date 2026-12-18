#version 330
uniform mat4 vp,spine[33];
uniform float tm,u,fly;
uniform int kind;
in vec4 weights;in vec3 position,normal; in vec2 tex;
out vec3 original;out vec3 pos,norm;out vec2 tc;
mat2 turn(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
void main(){
 vec3 p=position;vec3 n=normal;float t=tm;
 if(kind==0){
   int k=int(weights.x);float h=fract(weights.x);
   mat4 r=spine[k]*(1.-h)+spine[k+1]*h;
   p=(r*vec4(position,1.)).xyz;n=mat3(r)*normal;
 }
 if(kind==1){
  float s=sign(position.x),phase=tm*.36;
  float b=.34+.032*sin(phase-.32);
  vec2 h=vec2(s*.087,.024);
  mat2 r=turn(-s*weights.x*(.62+.41*fly)*b);
  p.xz=r*(p.xz-h)+h;n.xz=r*n.xz;
  r=turn(s*weights.x*.18*b);p.xy=r*(p.xy-h)+h;n.xy=r*n.xy;
  r=turn(-.22*weights.y+.022*sin(t*1.3)*weights.y);
  p.yz=r*(p.yz-vec2(-.132,.101))+vec2(-.132,.101);n.yz=r*n.yz;
  r=turn(.025*cos(t*.62)*weights.y);
  p.xy=r*(p.xy-vec2(0.,-.14))+vec2(0.,-.14);n.xy=r*n.xy;
  p.x+=.006*sin(.8*t+position.z*5.)*weights.z;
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
