from pathlib import Path
s=Path('../portrait/material.glsl').read_text()
s=s.replace('k==47||k==48','k==47||k==48||k==52||k==55')
s=s[:s.index('        a=mix(a,c,.095);')]+'''
        vec2 texel=k==30?vec2(.0026):vec2(.0012,.0036);
        vec3 broad=.25*((k==30?textureLod(faceTex,uv+texel,3.):textureLod(peopleTex,uv+texel,3.)).rgb+
            (k==30?textureLod(faceTex,uv-texel,3.):textureLod(peopleTex,uv-texel,3.)).rgb+
            (k==30?textureLod(faceTex,uv+texel*vec2(1.,-1.),3.):textureLod(peopleTex,uv+texel*vec2(1.,-1.),3.)).rgb+
            (k==30?textureLod(faceTex,uv+texel*vec2(-1.,1.),3.):textureLod(peopleTex,uv+texel*vec2(-1.,1.),3.)).rgb);
        a+=.36*clamp(a-broad,vec3(-.108),vec3(.093));
        vec2 skinUV=uv*(k==30?vec2(1.42):vec2(6.17,2.06));
        float coarse=texture(noiseTex,skinUV*.124).r-.5;
        vec3 pores=texture(noiseTex,skinUV).gbr-.5;
        float grain=ns(skinUV*.23)-.5;
        float flush=exp(-pow(abs(abs(local.z)-.052)*46.,2.)-pow(abs(local.y-1.598)*39.,2.));
        c=mix(c,a*vec3(.986,1.031,1.061),tag.w);
        c*=1.+.076*coarse+.049*grain+.048*pores.x;
        c*=mix(vec3(1.),vec3(1.042,.957,.94),flush);
        c*=1.-.088*smoothstep(.61,.76,N1(skinUV*.48))*.8;
        n=normalize(n+pores*.072+.042*(texture(noiseTex,skinUV*.36).brg-.5));
        spec=.025;
    }else if(k==52){
        float margin=1.-smoothstep(.0,.34,uv.y);
        c*=vec3(1.04,.973,.983)*(.89+.14*uv.y);
        c*=1.-(.34+.38*tag.w)*margin;
        c*=1.-.156*exp(-152.*(uv.y-.85)*(uv.y-.85))*tag.w;
        spec=.018;
'''+s[s.index('    }else if(k==46){'):]
s=s.replace('    float diff=max','''    if(flesh&&z<3.7){
        vec3 q=(lightmat*vec4(p,1.)).xyz*.5+.5;
        vec2 tx=vec2(1.)/vec2(textureSize(shadowTex,0));
        float sum=0.;
        for(int j=0;j<20;j++){
            float a=float(j)*2.39996;
            vec2 d=vec2(cos(a),sin(a))*sqrt(float(j)+.3);
            sum+=texture(shadowTex,vec3(q.xy+tx*d*1.42,q.z-.000115));
        }
        sh=.15*sh+.85*sum*.05;
    }
    float diff=max''')
s=s.replace('vec3 bounce=vec3(.29,.135,.079)','vec3 bounce=vec3(.172,.114,.088)').replace('(.89+.46*n.y)','(.903+.405*n.y)').replace('(.074+.685*sh)*(.073+.78*broad)','(.092+.542*sh)*(.085+.787*broad)').replace('vec3(.58,.168,.07)','vec3(.33,.107,.058)')
s=s.replace('    if(k==30||k==31||k==33){','    if(k==30||k==31||k==33||k==52){')
s=s[:s.index('    if(k==51){')]+'''
    if(k==51){
        float r=length(uv);
        float theta=atan(uv.y,uv.x);
        float fibers=.5+.22*sin(56.*theta+6.*r)+.19*cos(119.*theta+13.*r)+.077*sin(163.*theta);
        vec3 brown=vec3(.095,.043,.022)*(.72+.46*fibers)*(1.-smoothstep(.336,.443,r)*.82);
        brown=mix(vec3(.009,.005,.005),brown,smoothstep(.163,.244,r));
        vec3 white=vec3(.304,.252,.226)*(1.-.52*smoothstep(.47,1.,r));
        vec3 orb=mix(brown,white,smoothstep(.394,.476,r));
        float wet=tag.w;
        float occlusion=.91-.54*smoothstep(.49,1.,wet)-.29*(1.-smoothstep(0.,.19,wet));
        color=orb*(.96*alight+.096*dlight)*occlusion;
        vec3 reflectedSky=reflect(-V,n);
        float soft=smoothstep(.09,.68,reflectedSky.y);
        vec2 catchPos=uv-vec2(-.158+.048*V.z,.128+.026*V.y);
        float glint=exp(-570.*dot(catchPos,catchPos));
        color+=(vec3(.068,.087,.095)*soft+vec3(.298,.354,.367)*glint+.064*exp(-77.*dot(catchPos,catchPos))+.068*exp(-940.*pow(abs(wet-.121),2.)))*(1.-.78*night)*(1.-smoothstep(.79,.96,wet));
    }
'''+s[s.index('    if(k==48||k==47'):]
s=s.replace('if(flesh)color+=vec3(.021,.016,.013)','if(flesh)color+=vec3(.027,.022,.019)')
Path('material.glsl').write_text(s)
