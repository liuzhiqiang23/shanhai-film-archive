#version 330
in vec2 a;
uniform sampler2D relief;
uniform float t,u;
uniform int scene;
uniform vec4 lens;
uniform vec2 motion;
uniform float ratio;
out vec2 st;
out float z;
float sm(float a,float b,float p){return smoothstep(a,b,p);}
float range(float a,float b,float k,float p){return sm(a-k,a,p)*(1.-sm(b,b+k,p));}
float sq(float x){return x*x;}
void main(){
    st=a; z=textureLod(relief,a,0.).r;
    vec2 offset=vec2(0.);
    float x=a.x,y=a.y;
    float mv=(u-.5)*2.;
    float wave=sin(t*2.31-8.*x+3.*y)+.33*sin(t*3.29-16.*x+10.*y);
    if (scene==0 || scene==9){
        float boat=range(.48,.735,.039,x)*range(.693,.738,.019,y);
        offset.y+=boat*(.0013*sin(2.6*t)+.0006*sin(4.5*t)+.006*(x-.58)*cos(2.*t));
        offset.x+=boat*(-.0026*mv);
        offset.x+=.0035*wave*sm(.84,1.,z);
    }else if(scene==1){
        float ribbon=sm(.736,.95,x)*range(.307,.468,.066,y);
        offset.y+=(.009*sin(5.*t-23.*x)+.004*sin(8.*t-43.*x))*ribbon;
        offset.x+=.005*ribbon*wave;
    }else if(scene==2){
        float silk=sm(.63,.935,x)*(1.-sm(.137,.313,y));
        offset.x+=silk*.009*sin(4.75*t-29.*y-3.*x);
        offset.y+=silk*.008*cos(4.*t-24.*y);
    }else if(scene==3){
        float pennant=sm(.05,.55,x)*(1.-sm(.24,.35,y))*sm(.01,.36,z);
        offset.y+=pennant*(.013*sin(5.75*t-14.*x-15.*y)+.006*sin(8.*t-26.*x));
        offset.x+=pennant*.008*cos(6.*t-26.*x);
        float horse=range(.367,.645,.08,y)*sm(.23,.6,z);
        offset.y+=.003*horse*(sin(18.*t+x*5.)+.27*cos(36.*t));
        offset.y+=(.0011*sin(18.*t)+.0004*sin(9.*t));
    }else if(scene==4){
        float fray=range(.05,.36,.09,x)*sm(.67,.9,z)*range(.09,.24,.07,y);
        offset.x+=.007*fray*sin(t*3.-22.*y-4.*x);
    }else if(scene==5){
        float flame=exp(-sq((x-.294)/.026)-sq((y-.068)/.035));
        offset.x+=flame*.005*(sin(8.*t)+.56*cos(17.*t));
        offset.y+=flame*.0035*sin(17.*t+.5*cos(12.*t));
    }else if(scene==6){
        float f=sm(.54,.77,y)*(.15+.85*sm(.0,.8,z))*(1.-sm(.96,1.,y));
        offset.x+=f*.011*wave;
        offset.y+=f*.0027*cos(2.2*t-12.*x);
    }else if(scene==7){
        float f=sm(.2,.69,z)*sm(.545,.76,y)*(1.-sm(.93,1.04,y));
        offset.x+=.014*f*wave;
        offset.y+=.0047*f*cos(1.82*t-14.*x);
        offset.x+=.0024*sin(t*1.7-y*6.)*sm(.52,.85,z)*(1.-sm(.17,.38,y));
    }else{
        float sky=1.-sm(.4,.64,y);
        offset.x+=sky*.006*mv*z*(1.-2.*sm(.45,.62,x));
        offset.y+=sky*.005*mv*z;
    }
    float depth=1./(1.+z*1.4);
    vec3 world=vec3((a+offset-.5)*vec2(1.,ratio)*depth,depth);
    world.xy+=motion*mv*.0095;
    world.z-=lens.w*mv*.010;
    vec2 pos=(world.xy/world.z/vec2(1.,ratio)+lens.yz)*lens.x;
    gl_Position=vec4(pos*2.*world.z,world.z*(world.z*1.3-.92),world.z);
}
