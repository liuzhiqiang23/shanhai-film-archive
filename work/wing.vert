#version 330
uniform float t;
uniform int scene;
uniform vec3 form;
uniform float seed;
in vec3 wing;
out float shade;
void main(){
    float ts=t;
    float id=seed;
    float hz=2.27+.43*sin(4.7*id);
    float p=6.28*hz*ts+2.1*id;
    float glide=smoothstep(-.5,.45,sin(t*2.0+id));
    float flap=mix(.14,.84,glide);
    float a=abs(wing.x);
    float angle=flap*sin(p-.74*a)+.105;
    float bend=.13*sin(p-.95*a-.34)*flap*smoothstep(.24,1.,a);
    vec3 v=vec3(wing.x*(cos(angle)+.046),wing.y+(.12+.074*sin(p-.4))*a,-a*sin(angle)+bend+wing.z);
    float yaw=.49+.23*sin(t+id);
    float roll=.22*cos(.91*t+id*3.)-.07;
    float zz=v.z*cos(roll)+v.x*sin(roll);
    float xx=v.x*cos(roll)-v.z*sin(roll);
    float x0=(scene==6?.29:.139)*ts+form.x;
    float y0=form.y-((scene==6)?.017:.008)*ts+sin(id+t)*.006;
    float scale=form.z*(.96+.115*sin(t*.9+id));
    vec2 d=vec2(xx*sin(yaw)-v.y*cos(yaw), zz+.21*(v.y*sin(yaw)+xx*cos(yaw))+.027*sin(p));
    shade=.62+.22*sin(yaw+id*.5);
    gl_Position=vec4(2.*(vec2(x0,y0)+scale*d/vec2(1080.,1920.))-1.,0.,1.);
}
