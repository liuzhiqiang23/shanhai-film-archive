#version 330
uniform sampler2D background,veil,model;
uniform float tm;
uniform vec2 sunpos;
in vec2 uv;out vec4 frag;
void main(){
 vec3 bg=texture(background,uv).rgb;
 vec4 fog=texture(veil,uv);
 vec4 dragon=texture(model,vec2(uv.x,1.-uv.y));
 vec3 rgb=dragon.bgr;
 vec2 delta=(uv-sunpos)*vec2(1.,.425);
 float glow=exp(-length(delta)*3.8);
 float edge=1.-textureLod(model,vec2(uv.x,1.-uv.y),3.).a;
 vec3 light=vec3(1.,.66,.32);
 rgb=rgb*vec3(.92,1.,1.07)+vec3(.015,.041,.063);
 rgb+=light*glow*(.13+.38*edge);
 vec3 color=mix(bg,rgb*fog.a+fog.rgb,dragon.a);
 color+=light*.047*glow;
 color+=light*.016*glow*exp(-abs(uv.y-sunpos.y)*77.);
 color*=1.-.38*dot(uv-.5,uv-.5);
 color=mix(vec3(dot(color,vec3(.27,.62,.11))),color,1.07);
 color=(color-.42)*1.09+.41;
 color=min(color,.82)+.18*(1.-exp(-max(vec3(0),color-.82)*5.55));
 color+=.014*(fract(52.982*fract(dot(gl_FragCoord.xy+tm*2.,vec2(.06711056,.00583715))))-.5);
 frag=vec4(color.bgr,1.);
}
