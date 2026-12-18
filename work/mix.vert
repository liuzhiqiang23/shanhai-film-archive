#version 330
out vec2 v;
void main(){
    vec2 a=vec2((gl_VertexID==1)?2.:0.,(gl_VertexID==2)?2.:0.);
    v=a;
    gl_Position=vec4(a*2.-1.,0.,1.);
}
