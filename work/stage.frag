#version 330
uniform sampler2D plate,cloud,scroll;
uniform float t,u;
uniform int scene;
in vec2 st;
in float z;
out vec4 frag;
float sm(float a,float b,float v){return smoothstep(a,b,v);}
float sq(float x){return x*x;}
float ga(float v,float x,float rad){return exp(-sq((v-x)/rad));}
float hash2(vec2 co){return texture(cloud,co).r;}
float fog(vec2 p){return texture(cloud,p).r*.64+texture(cloud,p*2.33).g*.26+texture(cloud,p*5.317).b*.10;}
float blob(vec2 p,vec2 ctr,vec2 r){vec2 d=(p-ctr)/r;return exp(-dot(d,d));}
float phase(float t){return sin(1.67*t)+.52*sin(t*4.03+.6)+.31*cos(t*10.761);}
void main(){
    float x=st.x,y=st.y;
    vec2 v=st;
    vec2 space=st*vec2(.285,.505);
    float h=fog(space*.82+vec2(-t*.011,t*.0041)+vec2(.41*scene,.037));
    float f=fog(space*vec2(1.,2.4)+vec2(-t*.020,.007*t));
    float ripple=0.,shine=0.;
    if(scene==0 || scene==9){
        float water=sm(.635,.665,y)*(1.-sm(.73,.925,z));
        float avoidBoat=1.-sm(.022,.028,abs(y-.714));
        water*=1.-avoidBoat*sm(.42,.466,x)*(1.-sm(.72,.78,x));
        vec3 rip=texture(cloud,vec2(.41*x+sin(y*152.+t*2.)*.012,.90*y-.025*t)*vec2(2.4,26.)).rgb-.5;
        float moving=sin(1457.*y+27.*x+t*4.)+.6*cos(792.*y-49.*x+3.5*t);
        v+=water*vec2(.011*rip.r+.0019*moving,.0042*rip.b+.00044*moving);
        ripple=water*(.21*moving+.51*rip.g);
        shine=water*pow(max(0.,rip.r*2.7+.26*moving),3.)*ga(x,.625,.104);
    }else if(scene==4){
        float water=sm(.68,.773,y)*(1.-sm(.46,.65,z))*ga(x,.61,.15);
        v.y+=water*.0012*(sin(y*970.+t*6.+x*50.)+.4*sin(1200.*y+t*4.));
    }
    vec3 c=texture(plate,v).rgb;
    if(scene==0||scene==9){
        c*=vec3(.90,.97,1.01);
        c+=ripple*vec3(1.,.7,.36)*pow(c.r,3.)*.87+shine*vec3(.85,.57,.22)*.42;
        float moon=blob(v,vec2(.651,.23),vec2(.216,.122));
        c+=vec3(.86,.62,.3)*moon*(.096+.029*phase(t));
        float mist=(.5*h+.5*f)*(ga(y,.509,.086)+.57*ga(y,.612,.033))*(1.-sm(.05,.34,z));
        c+=mix(vec3(.017,.029,.032),vec3(.24,.33,.32),h)*mist*1.15;
        float l=blob(v,vec2(.5,.709),vec2(.048,.027));
        c+=vec3(1.,.39,.04)*l*(.31+.063*phase(2.*t));
        c+=vec3(.035,.062,.071)*ga(y,.67,.043)*sm(.42,.68,f);
        if(scene==9) c*=mix(vec3(.98,.95,.89),vec3(.91,.99,1.07),u);
    }else if(scene==1 || scene==2 || scene==7){
        vec2 s=scene==1?vec2(.175,.152):(scene==2?vec2(.662,.113):vec2(.251,.072));
        vec2 d=(st-s)*vec2(1.,1.77);
        float ang=(d.y>0.)?atan(d.x,d.y):0.;
        float shaft=hash2(vec2(.147*ang+.021*sin(.57*t),.302+.003*t));
        float ray=sm(0.,.32,d.y)*(1.-sm(.3,1.22,d.y))*(.7+h*.4)*(.18+.92*shaft);
        ray*=1.-sm(.06,.5,z);
        float gain=.5+.5*sin(t*1.83+h*2.);
        float glow=exp(-dot(d,d)*6.2);
        vec3 gold=vec3(1.,.745,.407);
        c+=gold*(.083*ray+.051*glow*gain+.054*h*(1.-z))*(1.-c.g*.68);
        c+=gold*glow*.057*gain;
        if(scene==1){
            c+=vec3(.23,.214,.17)*sm(.38,.80,f)*ga(y,.528,.12)*(1.-sm(.02,.19,z));
            c*=1.-.11*sm(.05,.56,z);
        }else if(scene==2){
            float s=.73-y;
            float xx=x-(.67+.042*sin(s*23.-t*2.)+.018*cos(33.*s-t*3.2));
            c+=vec3(.195,.193,.18)*ga(xx,0.,.012+.21*abs(s))*ga(s,.088,.065)*sm(0.,.05,s)*(.6+h);
        }else{
            c+=gold*.084*ga(y,.162,.21)*sm(.35,.76,h);
            c*=1.+.081*sm(.47,.8,z)*sin(2.*t-7.*x+y*10.);
        }
    }else if(scene==3){
        float dust=fog(space*vec2(1.,.71)+vec2(-t*.038,t*.052));
        float mask=sm(.24,.76,y)*(1.-sm(.54,.9,z))+.38*ga(y,.61,.089);
        c=mix(c,vec3(.98,.68,.34),(.042+.31*sm(.38,.72,dust))*mask);
        c+=vec3(1.,.66,.28)*.17*blob(v,vec2(.885,.245),vec2(.39,.226))*(.78+.37*sin(4.*t));
        c.r+=.036*sm(.10,.45,c.r-c.g);
    }else if(scene==4){
        float plume=fog(space*1.83+vec2(t*.017,t*.064));
        float plumeMask=sm(.04,.25,y)*(1.-sm(.343,.445,y))*(1.-sm(.07,.39,z));
        c=mix(c,vec3(.125,.106,.089),.45*plumeMask*sm(.32,.73,plume));
        c+=vec3(.36,.132,.025)*blob(v,vec2(.623,.428),vec2(.39,.13))*(.36+.17*phase(2.4*t));
        c+=vec3(.158,.159,.15)*ga(y,.58,.067)*sm(.38,.73,f);
        c*=1.-.19*sm(.12,.92,u);
    }else if(scene==5){
        vec2 pt=v*vec2(941.,1672.);
        vec2 start[5]=vec2[5](vec2(151,651),vec2(238,618),vec2(329,587),vec2(407,562),vec2(489,532));
        vec2 stop[5]=vec2[5](vec2(524,1127),vec2(648,1078),vec2(773,1029),vec2(880,990),vec2(980,950));
        float col=-1.,down=0.;
        float ahead=0.,dd=0.;
        for(int i=0;i<5;i++){
            float fy=(pt.y-start[i].y)/(stop[i].y-start[i].y);
            float xx=mix(start[i].x,stop[i].x,fy);
            if(i>0&&pt.x>=ahead&&pt.x<xx){
                float a=(pt.x-ahead)/(xx-ahead);
                col=(float(i-1)+a)*.25;
                down=mix(dd,fy,a);
            }
            ahead=xx; dd=fy;
        }
        vec2 uv=vec2(col,(down-.043)*1.147);
        vec4 w=texture(scroll,uv);
        float reveal=smoothstep(-.11,.17,(u-.053)*5.84-(3.-floor(col*4.)+uv.y)+.11*(h-.5));
        float mask=sm(0.,.01,col)*(1.-sm(.99,1.,col))*sm(.0,.02,uv.y)*(1.-sm(.98,1.,uv.y));
        float nib=pt.x-618.-(780.-pt.y)*.447;
        mask*=1.-(1.-sm(778.,782.,pt.y))*(1.-sm(0.,3.,abs(nib)-(781.-pt.y)*.18));
        c*=1.-w.a*mask*reveal*(.736+.145*h);
        float l=blob(v,vec2(.291,.078),vec2(.15,.09));
        float flash=.42*sin(11.*t+.32*cos(21.*t))+.45*sin(7.1*t)+.4*sin(4.5*t+.42*cos(t));
        c*=vec3(1.02,1.00,.98)*(.955+.054*flash+.075*sin(2.7*t+3.*x))*(1.-.065*sm(.77,.96,z));
        c+=vec3(1.,.56,.12)*l*(.24+.111*flash);
        c+=vec3(1.,.74,.41)*blob(v,vec2(.65,.484),vec2(.25,.16))*(.09+.073*sin(3.6*t));
    }else if(scene==6){
        float m=ga(y,.445,.123)*(1.-sm(.071,.35,z))*sm(.22,.73,f);
        c=mix(c,vec3(.75,.797,.798),m*.42);
        c*=vec3(.915,.969,1.018);
        c+=vec3(.93,.75,.47)*ga(y,.363,.075)*ga(x,.25,.29)*(.087+.08*sin(t*.7));
    }else if(scene==8){
        vec2 ds=(st-vec2(.537,.36))*vec2(1.,1.777);
        float angle=atan(ds.y,ds.x);
        float smoke=fog(space*1.17+vec2(-.029*t,.042*t));
        float fmask=(1.-sm(.28,.72,z))*sm(.09,.42,length(ds))*(1.-sm(.52,.79,y));
        c=mix(c,vec3(.78,.625,.455),sm(.32,.8,smoke)*fmask*.41);
        float beam=texture(cloud,vec2(.15*cos(angle+.25*t),.153*sin(angle+.25*t))).g;
        c+=vec3(1.,.68,.28)*exp(-dot(ds,ds)*6.)*(.06+.12*beam+.055*sin(3.47*t));
        c+=vec3(.246,.222,.18)*ga(y,.71,.109)*h;
        c*=1.-.14*sm(.65,.98,u);
    }
    frag=vec4(c,1.);
}
