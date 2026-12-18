#version 330
in vec3 coord,normal,paint; in vec4 tag;
out vec3 p,N,base;out vec4 info;
uniform float tm,u,seed,pan,horizon,mirror,pull;
uniform int mode;
void main(){
 p=coord;info=tag;N=normal;base=paint;int k=int(tag.x+.1);
 if(k==13){
   p.x+=u*10.;p.y+=abs(tag.y)*sin(tm*7.+tag.w*1.51)*.97+.22*sin(tm*.96+tag.w);
 }
 if(k==38){
   p.y-=.36*(u-.5)*6.;p.x+=.15*sin(tm*2.+tag.w)+u*2.2;p.z+=.37*sin(tm+tag.w);
 }
 if(k==2||k==37||k==3||k==41)p.x+=.024*sin(tm*1.87+p.z*1.47+p.x*2.)*min(1.,p.y)+.012*tag.z*sin(tm*3.3+p.x*2.2);
 if(k==6)p.y+=.012*sin(p.z*5.+tm*2.);
 float d=8.-p.z+pull+(.5-u)*.81;
 float y=p.y*mirror;
 vec2 q=vec2((p.x+pan*7.2)/d*1.16,horizon+(1.15-y)*1.16/d);
 if(mirror<0.){
    q.x+=.005*sin(q.y*284.+tm*2.)+.003*sin(q.y*541.-tm*3.);
    q.y+=.002*cos(p.x*6.+tm*2.1);
 }
 gl_Position=vec4(q*vec2(.85,2.)*d,d-.001,d);
}
