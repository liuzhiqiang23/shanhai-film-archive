#version 330
in vec2 v;
uniform sampler2D prev,nxt,writing,cloud;
uniform float t,blend,t0,t1;
uniform int scene,idx;
out vec4 frag;
float ss(float a,float b,float x){return smoothstep(a,b,x);}
float gran(vec2 co){return fract(52.982*fract(dot(co, vec2(.06711056,.00583715))));}
float fog(vec2 p){return texture(cloud,p).r*.56+texture(cloud,p*2.6).g*.26+texture(cloud,p*5.8).b*.13+texture(cloud,p*14.7).r*.05;}
void main(){
    vec2 dv=v-.5;
    float x=v.x,y=v.y;
    vec3 c=texture(prev,v).rgb;
    if(blend>0.){
        vec2 p=v*vec2(.32,.555)+vec2(scene*.14,.23);
        float n=fog(p);
        float edge=(scene==9?(.77-y):((scene==3||scene==7)?x-.5:y-.5));
        float sw=(n-.49)*.77+edge*.36;
        float r=ss(-.36,.36,(blend-.5)*1.89+sw);
        vec3 b=texture(nxt,v).rgb;
        float a=4.*r*(1.-r);
        c=mix(c,b,r);
        if (scene==4||scene==8||scene==1)
            c+=vec3(.129,.081,.036)*a*(.66+1.3*n);
        else if (scene==6||scene==7)
            c=mix(c,vec3(.95,.875,.71),a*.41);
        else c=mix(c,vec3(.028,.083,.086),a*.29);
    }
    c*=1.005-.55*dot(dv*vec2(.87,1.19),dv);
    c=(c-.39)*1.034+.39;
    c+=vec3(.003,.009,.012);
    float elapsed=t-t0,remaining=t1-t;
    bool title=idx==0;
    bool end=idx==9;
    float alpha=ss(0.16,.61,elapsed)*ss(.43,1.06,remaining);
    if(end)alpha=ss(.43,1.38,elapsed)*ss(.36,1.27,remaining);
    if(title)alpha=ss(.11,.62,elapsed)*ss(.43,1.06,remaining);
    if(alpha>.0001){
        vec2 tc=v;
        float where,begin;
        float n=texture(cloud,v*vec2(1.8,3.2)).b-.5;
        float speed=ss(.17,1.23,elapsed);
        if(title){
            tc.y-=.006*(1.-speed);
            where=(tc.y-.128)*3.34;
            begin=elapsed-.081;
            if(tc.x<.155 && tc.y>.289){where=2.10+(tc.y-.32)*3.37;begin=elapsed;}
            c*=1.-.155*alpha*(1.-ss(.22,.515,x));
        }else if(end){
            tc.y-=.004*(1.-speed);
            where=(tc.y-.11)*1.59+(tc.x<.236?1.55:.55);
            begin=elapsed;
            c*=1.-.43*alpha*(1.-ss(.23,.475,x));
        }else{
            tc.y-=.009*(1.-speed);
            where=(tc.x-.11)*1.145+.396;
            begin=elapsed;
            float shadow=exp(-pow(abs((y-.762)*7.99),2.));
            c*=1.-.47*alpha*shadow;
            if(idx==7||idx==8)c*=1.-.24*shadow*alpha;
        }
        float reveal=ss(-.20,.24,begin-where+.14*n);
        if(!title&&!end){
            reveal=mix(ss(.36,1.02,elapsed)*.58,1.,reveal);
            if(tc.y>.791)reveal=ss(1.05,1.65,elapsed);
        }
        vec4 font=texture(writing,tc);
        float sparkle=exp(-pow(abs((where-begin+.22)*3.),2.));
        vec3 ink=font.rgb*vec3(1.,1.-.043*n,.967-.054*n);
        ink+=vec3(.2,.147,.052)*sparkle*font.rgb;
        if((title||end)&&tc.x<.218)ink*=.965+.072*n;
        c=mix(c,ink,font.a*alpha*reveal);
    }
    c+=.0105*(gran(gl_FragCoord.xy+floor(t*24.)*.47)-.5);
    c*=mix(.75,1.,ss(0.,.68,t))*ss(0.,1.23,60.-t);
    frag=vec4(clamp(c,0.,1.),1.);
}
