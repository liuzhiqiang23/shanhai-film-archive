from pathlib import Path
p=Path('film.py')
s=p.read_text().replace('from acting import Face,performance','from acting import performance\nfrom portraitmesh import Face').replace("if tag.startswith('talk_'):",'if anim==2:').replace('Face(tag[5:],',"Face(tag.removeprefix('talk_'),").replace('.pose(phones,expr)', '.pose(phones,expr,blink)')
p.write_text(s)
p=Path('movie.py')
p.write_text(p.read_text('utf8').replace("'broll/","'../cinema/broll/").replace("'calligraphy/","'../cinema/calligraphy/"),'utf8')
p=Path('material.glsl')
s=p.read_text()
s=s[:s.index('vec3 sampleHead')]+s[s.index('uniform vec3 boat;'):]
s=s[:s.index('        vec3 a=vec3(0.);')]+'''
        vec3 a=k==30?texture(faceTex,uv).rgb:texture(peopleTex,uv).rgb;
        a=mix(a,c,.095);
'''+s[s.index('        c=mix(c,a*vec3'):]
s=s.replace('    if(k==50){','''
    if(k==51){
        float r=length(uv);
        float theta=atan(uv.y,uv.x);
        float fiber=.47+.27*sin(61.*theta+6.*r)+.21*cos(101.*theta-3.*r);
        vec3 brown=vec3(.088,.034,.012)*(.64+.47*fiber)*(1.-smoothstep(.28,.41,r)*.92);
        brown=mix(vec3(.005,.004,.004),brown,smoothstep(.176,.238,r));
        vec3 white=vec3(.661,.556,.488)*(.97-.42*smoothstep(.49,1.,r));
        vec3 orb=mix(brown,white,smoothstep(.386,.437,r));
        color=orb*(.94*alight+.116*dlight)*(.57+.41*smoothstep(.0,.16,tag.w))*(1.-.71*smoothstep(.49,.97,tag.w));
        color+=(vec3(.62,.76,.83)*exp(-520.*dot(uv-vec2(-.133,.121),uv-vec2(-.133,.121)))+.087*exp(-68.*dot(uv-vec2(.1,.115),uv-vec2(.1,.115))))*(1.-.76*night);
    }
    if(k==50){''')
p.write_text(s)
