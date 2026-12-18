#version 330
uniform float t,u;
uniform int scene;
out vec2 local;
out vec4 tint;
vec2 verts[6]=vec2[6](vec2(-1,-1),vec2(1,-1),vec2(-1,1),vec2(-1,1),vec2(1,-1),vec2(1,1));
float rand(float i){return fract(sin(i*57.21317+52.71)*7831.1309);}
void main(){
    float id=float(gl_InstanceID)+float(scene)*225.;
    float a=rand(id+.17),b=rand(id+.36),c=rand(id+.59),d=rand(id+.76);
    float dist=1.+4.*d;
    float phase=a*6.2832;
    bool ember=scene==4;
    bool grain=scene==6||scene==7;
    bool gale=scene==3||scene==8;
    float speed=(ember?.37:(grain?.15:(gale?.32:.077)))/dist;
    float life=fract(b+speed*t*.69);
    float y=ember?1.05-life*1.22:1.28*fract(b-t*speed*.28)-.14;
    float x=1.5*fract(a+t*speed*(ember?.3:(gale?.78:.60)))-.25;
    if(grain){y=.26+.83*fract(b-speed*t*.32);}
    if(scene==3){y=.25+.85*fract(b-speed*t*.59);}
    x+=sin(phase+t*1.55+2.*b)*.085/dist;
    y+=cos(phase+t*1.8+4.*a)*.052/dist;
    local=verts[gl_VertexID];
    float size=((ember?8.6:(grain?7.1:5.6))+4.*c)/dist;
    float ang=phase+(grain?1.85:.65)*t;
    vec2 ratio=grain?vec2(1.83,.46+.34*sin(t*4.+phase)):(ember?vec2(.65,1.2):vec2(1.));
    vec2 xy=mat2(cos(ang),-sin(ang),sin(ang),cos(ang))*(local*ratio*size);
    vec2 p=vec2(x,y)+xy/vec2(1080.,1920.);
    float alpha=(.5+.5*sin(t*2.41+phase))*.6+.4;
    if(ember)alpha*=smoothstep(0.,.4,life)*(1.-smoothstep(.67,1.,life));
    if(scene==0||scene==9)alpha*=.43;
    tint=vec4(ember?vec3(1.,.37+.42*a,.115):mix(vec3(1.,.64,.28),vec3(1.,.98,.78),c),alpha*(.6+.38*b));
    gl_Position=vec4(p*2.-1.,0.,1.);
}
