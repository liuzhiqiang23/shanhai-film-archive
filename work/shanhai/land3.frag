#version 330
in vec3 p,N,base;in vec4 info;out vec4 frag;
uniform sampler2D ns;
uniform float tm,mirror,seed;uniform int mode;
uniform int place;void main(){
 if(p.y<0.)discard;
 int k=int(info.x+.1);
 vec2 f=info.yz*2.-1.;
 if((k==2||k==37||k==38||k==41)&&dot(f,f)>.97)discard;
 if(k==3&&abs(f.x)>.56-.44*f.y)discard;
 vec3 n=normalize(N);
 if(n.z<-.15)n=-n;
 float a=texture(ns,p.xy*.38+p.z*.23).r;
 float b=texture(ns,p.zy*1.36+p.x*.7).r;
 float l=max(0.,dot(n,normalize(vec3(.94,1.,-.28))));
 float warm=mode==5?.62:mode==6||mode==9?1.:0.;
 vec3 sky=mix(vec3(.36,.62,.69),vec3(.91,.47,.21),warm);
 vec3 sun=mix(vec3(.98,.93,.72),vec3(1.3,.63,.26),warm);
 vec3 col=base*(.59*sky+sun*(.16+1.06*l)*(.48+.68*a));
 if(k==37)col=base*(.64+.47*l)*mix(vec3(.91,.91,1.),sun,warm);
 if(k==1||k==4||k==45)col*=.48+.68*a+.47*b;
 if(k==1)col=mix(col,col*vec3(.46,.91,.31),smoothstep(.62,.88,b*n.y));
 if(k==44)col=base*1.5;
 if(k==13||k==38)col=base*1.14;
 col*=.64+.36*smoothstep(.0,.59,p.y);
 float fog=smoothstep(1.,29.,2.-p.z)*.76;
 col=mix(col,sky*.74,fog);
 if(mode>=8)col*=.36;
 if(mode==7)col*=vec3(.62,.82,.94);
 if(place==3||place==5){
    col*=place==3?vec3(.38,.62,.69):vec3(.65,.78,.96);
    if(k==46)col=base*.94;
    if(k==47)col=base*(.53+.44*b+.28*l);
    if(place==3 && k==1)col+=vec3(.042,.128,.14)*pow(l,4.)*a;
 }
 if(mirror<0.){
    float r=texture(ns,vec2(gl_FragCoord.x*.001,gl_FragCoord.y*.026+tm*.028)).r;
    col=mix(col*.71,sky*.34,.18+.53*r);
 }
 frag=vec4(col,1.);
}
