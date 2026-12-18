#version 330
in vec2 local;
in vec4 tint;
out vec4 frag;
void main(){
    float q=dot(local,local);
    float glow=(.77*exp(-13.*q)+.23*exp(-3.9*q));
    frag=vec4(tint.rgb,tint.a*glow);
}
