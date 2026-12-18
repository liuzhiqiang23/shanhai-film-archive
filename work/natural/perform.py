from pathlib import Path
exec(Path('refine.py').read_text(encoding='utf8').split("fix('body.py'")[0])
fix('vertex.glsl',('uniform int anim;','uniform int anim,freehand;'),
('            o*=bones','''            if((k==47&&freehand==0)||(k==48&&freehand==1)){gl_Position=vec4(-3.,-3.,0.,1.);return;}
            // Tide through the skirt, shoulder and wrist, bound to actual garment pieces.
            if(k==32||k==36){
                float hem=(1.-smoothstep(.57,.945,p.y))*step(.34,p.y)*step(0.,.5-skin.x);
                float phase=p.z*11.+p.x*4.+time*4.16;
                float gust=.73*sin(phase)+.27*sin(phase*1.9+.61*time);
                q.x-=hem*(.019+.016*gust);
                q.z+=hem*.025*sin(phase*.79);
                q.y+=hem*.009*gust;
                float loose=step(.135,abs(p.z))*smoothstep(.86,1.,p.y)*(1.-smoothstep(1.02,1.39,p.y));
                q.z+=loose*.006*sin(time*4.31+p.y*16.);
                q.x+=smoothstep(1.1,1.31,p.y)*.0036*sin(time*1.847+.12);
            }
            if(k==4&&skin.x==2.&&p.y<1.478&&p.x>.105){
                q.z+=.014*sin(time*4.3+.77)*smoothstep(0.,.045,1.478-p.y);
            }
            o*=bones'''))
fix('film.py',
('uni(lens,sceneTex=3,res=(SW,SH))','''cubeData=cv2.imread('cube.png',-1)[::-1,:,::-1].astype('f')/65535
colorCube=ctx.texture3d((64,64,64),3,cubeData.astype('f2').tobytes(),dtype='f2')
colorCube.filter=gl.LINEAR,gl.LINEAR
uni(lens,sceneTex=3,res=(SW,SH),lut=7)'''),
('frame=min(240,int(round(max(.0,offset)*30)))\n            bones=motions[act][frame]','''frame=min(239.999,max(0.,offset)*30)
            lo=int(frame)
            bones=motions[act][lo]+(motions[act][lo+1]-motions[act][lo])*(frame-lo)'''),
("        if j in (13,14) and key in ('child','hero','elder'):", """        free=int(key=='hero' and act in ('walk','rest'))
        if key=='hero' and act in ('gaze','rest','walk','row'):
            role=2
            t0=offset
            def pulse(a,b):return math.exp(-((t0-a)/b)**2)
            blink=max(pulse(a,.063 if t0<a else .096) for a in ((1.33,4.71,7.17) if act=='gaze' else (1.74,4.41,7.12)))
            if act=='gaze':
                expr=(.41*math.tanh((t0-1.21)*11)-.31*math.tanh((t0-3.97)*13),-.68*pulse(1.29,.72)+.33*math.tanh((t0-1.94)*8),-.34 if kw['night'] else .39*pulse(3.5,1.5),.51*pulse(2.34,.71)-.51*kw['night'])
                phones=(.085*pulse(2.58,.76)+.033,.075,0.,0.)
            else:
                expr=(.31*math.sin(t0*1.75),-.32+.19*math.cos(t0*1.25),-.16+.19*math.sin(t0*1.07),.135*math.sin(t0*1.28))
            if act=='gaze' or (kw['shot']==11 and act=='walk') or act=='rest':
                key='talk_hero'
                vao=load(key,anim)
                vao[2].write(faces[key].pose(phones,expr).tobytes())
        if kw['shot'] in (13,14) and key in ('child','hero','elder'):"""),
('root,blink,expr,phones,role))','root,blink,expr,phones,role,free))'),
('root,blink,expr,phones,role in draws:','root,blink,expr,phones,role,free in draws:'),
('uni(g,anim=anim,root=root','uni(g,freehand=free,anim=anim,root=root'),
('    uni(lens,focus=F','    colorCube.use(7)\n    uni(lens,shot=kw["shot"],focus=F'))
fix('acting.py',
('    arr=np.nan_to_num(curves[key](t))','''    # Integrate coarticulation over the shutter window, preserving consonant closures.
    q=np.nan_to_num(curves[key](t+np.array([-.032,0.,.026])))
    arr=q[0]*.21+q[1]*.58+q[2]*.21
    if q[1,0]<.029:arr[0]=q[1,0]
    if key=='elder':
        grin*=.77
        arr[0]*=.90
    if key=='child':arr[0]*=.91
    if key=='hero':
        up+=.06*sin(7*t)
        grin*=.68
        arr[0]*=1.09
    blink=min(1.,blink*1.12)
    gaze+=.034*sin(8.7*t)+.021*sin(13.1*t)'''),
('self.drop=np.clip','''self.orbit=f*np.exp(-(((y-1.628)/.008)**2+((abs(z)-.039)/.021)**2))
        self.nose=f*np.exp(-(((y-1.587)/.01)**2+((abs(z)-.017)/.012)**2))
        self.sides=f*np.exp(-(((y-1.569)/.032)**2+((abs(z)-.043)/.029)**2))
        self.drop=np.clip'''),
('        x-=move*.205','''        x-=move*(.19+.18*a)
        z+=.0018*self.drop*(.51*grin-.48*a)
        y+=self.orbit*(.0025*grin+.0011*brow)
        z+=self.nose*(.00117*a+.00146*grin)*np.sign(self.along)
        x-=self.sides*(.00186*a+.00114*r)
        y+=self.sides*.00164*grin
        x+=self.lift*(.00128*max(0.,r)+.0008*a)
        y+=self.corner*.0013*np.sign(self.along)*(grin-.29*brow)'''),
('self.corner*(.0039*grin','self.corner*(.0043*grin'),
('hair[:,0]-=amount*.128','hair[:,0]-=amount*.128+.0018*grin'))
fix('material.glsl',
('float close=min(1.,blink+max(0.,expr.z)*.12);','float close=min(1.,blink*(leftEye?1.:.956)+max(0.,expr.z)*.075);'),
('vec2(.24,.235)','vec2(.335,.245)'),
('    a+=.16*','''    a*=1.-.054*eye*max(0.,1.-length(e*vec2(.82,.51)));
    a+=.31*'''),
('    return a;','''    a+=vec3(.115,.114,.101)*exp(-122.*dot(e+delta/radius-vec2(-.072,.23),e+delta/radius-vec2(-.072,.23)))*(1.-close);
    return a;'''),
('    bool flesh=(k==30||k==31||k==33);','    bool flesh=(k==30||k==31||k==33||k==47||k==48);'),
('        spec=.047;', '''        vec2 skinUV=local.zy*vec2(6.,4.7)+local.x*.64;
        vec3 pores=texture(noiseTex,skinUV).gbr-.5;
        c*=.94+.061*N1(skinUV*.23)+.053*pores.x;
        float flush=exp(-pow((abs(local.z)-.052)*41.,2.)-pow((local.y-1.604)*37.,2.));
        c*=mix(vec3(1.),vec3(1.035,.938,.926),flush);
        n=normalize(n+pores*.048);
        spec=.055;'''),
('        spec=.057;', '''        vec2 loom=vec2(local.x+local.z*.841,local.y+.08*local.x);
        vec2 th=loom*vec2(1739.,1963.);
        float band=.5+.5*cos(loom.x*173.+3.4*sin(loom.y*26.7+local.z*7.)+N1(loom*.77)*1.8);
        float weave=cos(th.x+sin(th.y))*sin(th.y)*(1.-smoothstep(.61,2.,length(fwidth(th))));
        float fleck=ns(loom*1.37);
        c*=.84+.112*band+.086*weave+.128*fleck;
        n=normalize(n+vec3(.044*band,.026*weave,.083*(fleck-.5)));
        spec=.015;'''),
('        c*=.80+.31*N1(p.xz*.44+p.y*.032)+ns(st*.12)*.18;', '''        vec2 wood=anim==0?vec2(p.x+p.z,p.y):vec2(local.x+.24*local.z,local.y+.242*local.z);
        vec2 grain=wood*vec2(.32,3.35)+.043*N1(wood*.58);
        float fiber=fbm(grain);
        float age=ns(grain*.234);
        float stain=1.-smoothstep(.013,.147,p.y+.034*fiber);
        c*=.596+.548*fiber+.18*age;
        if(anim==1)c*=1.-.37*stain;
        n=normalize(n+vec3(.02,.088*(fiber-.49),.032*(age-.5)));
        spec=.048+.107*stain;'''),
('    if(anim>0){','''    if(anim>0){'''),
('if(flesh)l=alight*vec3(1.02,.926,.866)*(1.12+.24*n.y)+dlight*(.063+.696*sh)*(.137+.636*diff);','''if(flesh){
            float broad=smoothstep(-.44,1.,dot(sun,n));
            float back=pow(1.-clamp(dot(n,V),0.,1.),2.);
            vec3 bounce=vec3(.29,.135,.079)*(1.-n.y)*(.42+.58*sh)*(1.-night);
            l=alight*vec3(1.05,.939,.896)*(.89+.46*n.y)+bounce+dlight*(.074+.685*sh)*(.073+.78*broad);
            l+=vec3(.58,.168,.07)*back*max(.0,-dot(sun,n))*(1.-night);
        }'''),
('        l+=.22*r*fogSun;','        l+=.092*r*fogSun;'),
('if(role>0&&k==33)color*=.71;', 'if(role>0&&k==33)color*=.79;'),
('    color+=spec*sh*dlight*pow(h,27.)+.014*alight;', '''    color+=spec*sh*dlight*pow(h,37.)+.006*alight;
    if(flesh)color+=vec3(.021,.016,.013)*pow(max(dot(n,normalize(V+vec3(-.56,.52,.71))),0.),31.)*(1.-night);
    if(k==26){
        float worn=fbm(p.xz*.194)+.22*ns(p.xz*.131);
        color*=.627+.48*worn+.11*sin(p.z*15.+worn*7.);
    }'''))
fix('lens.glsl',('uniform sampler2D sceneTex;', 'uniform sampler2D sceneTex;\nuniform sampler3D lut;\nuniform int shot;'),
('float blr=min(22.', 'float blr=min(24.'),
('for(int i=0;i<10;i++)','for(int i=0;i<16;i++)'),('sqrt(float(i)*.1)','sqrt(float(i)*.0625)'),('value*.1,','value*.0625,'),
('halo1*(.28+.69*night+.24*heat)+b5*(.068+.142*night)','halo1*(.135+.46*night+.144*heat)+b5*(.029+.117*night)'),
('    c=pow(max','''    vec3 raw=c;
    c=pow(max'''),
('    frag=vec4(c,1.);','''    vec3 logIndex=pow(clamp(raw*(.193+.069*night),0.,1.),vec3(.3333333));
    vec3 grade=texture(lut,(logIndex*63.+.5)/64.).rgb;
    c=mix(c,grade,.77-.19*night);
    float luma=dot(c,vec3(.2126,.7152,.0722));
    c=mix(vec3(luma),c,.922+.12*night);
    c+=mix(vec3(-.013,.004,.012),vec3(.026,.009,-.013),smoothstep(.145,.78,luma))*(1.-night);
    c=(c-.36)*1.038+.355;
    frag=vec4(c,1.);'''))
fix('cut.py',('fov=18.3;ap=7.7','fov=17.35;ap=10.4'),('fov=17.5;ap=10.8','fov=16.47;ap=13.6'),('fov=15.93;ap=11.6','fov=15.8;ap=13.1'),('1.514-.117*nod','1.514-.094*nod'),('if autumn:alight', '''if j==14:
        sun=norm(A([.68,.65,-.68] if t>=78.067 else [.52,.38,-.67]))
        alight=A([.65,.714,.756]);dlight=A([2.17,1.65,1.055])
    if j==13:sun=norm(A([.68,.84,-.75]))
    if autumn:alight'''))
fix('process.py',('316,406,406','316,len(steps)-1,len(steps)-1'))
