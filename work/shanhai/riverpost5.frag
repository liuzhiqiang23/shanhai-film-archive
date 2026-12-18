#version 330
uniform sampler2D land,ns;
uniform float time,progress;
in vec2 uv;out vec4 frag;
float noise(vec2 v){return texture(ns,1.-abs(mod(v,2.)-1.)).r;}
void main(){
 vec2 q=uv-.5;
 vec3 col=texture(land,uv).rgb;
 vec3 bloom=vec3(0.);
 vec2 b=vec2(.41,.91);
 for(int i=1;i<19;i++){
 b=mat2(.676,.736,-.736,.676)*b;
 bloom+=max(vec3(0.),texture(land,uv+vec2(.0012,.0028)*b*i).rgb-.56);
 }
 float shafts=noise(vec2((uv.x+.34*uv.y)*.51+.029*time,.26));
 col+=.053*bloom+vec3(.44,.29,.12)*exp(-length((q-vec2(.29,-.53))*vec2(2.4,1.))*2.44)*(.47+1.6*shafts);
 col=vec3(.68,.78,.86)*pow(col,vec3(1.34));col*=1.-.72*dot(q,q);col=mix(col,vec3(.74,.94,1.),smoothstep(.83,1.1,progress)*.73);
 frag=vec4(col,1.);
}

