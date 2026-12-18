from pathlib import Path
exec(Path('refine.py').read_text('utf8').split("fix('body.py'")[0])
fix('film.py',("kw['blade']=p[:3]","""top=root@bones[15]@A([0.,0.,0.,1.])
                entry=top+(p-top)*min(1.,top[1]/max(.01,top[1]-p[1]))
                kw['blade']=A([entry[0],p[1],entry[2]])"""))
fix('vertex.glsl',('    if(k==11){','''    if(k==49){
        q.z+=a.z*.144*sin(time*2.87+p.x*3.+a.z*4.);
        q.y+=a.z*a.z*.038*sin(time*2.13+p.x*4.);
    }
    if(k==11){'''))
fix('sky.glsl',('    bool gorge=shot','''    float wake=0.;
    if(boat.x>-70.){
        vec2 oar=q-blade.xz;
        float aft=max(0.,-oar.x);
        float arc=length(vec2(oar.x*.72,oar.y))+.048*sin(8.31*q.y+time);
        float crest=sin(arc*34.-time*8.1+.17*a.x);
        float annulus=exp(-abs(oar.y)*2.88-.72*aft)*smoothstep(.24,-.52,oar.x);
        wake=pressure*(.38*pow(max(0.,crest),6.)*exp(-radial*1.96)+.34*annulus*smoothstep(.19,.43,b.x+a.y*.49));
        normal+=annulus*.26*pressure*vec2(d.x,crest);
        float runner=abs(rell.y)-.56+.027*rell.x*rell.x;
        float g=exp(-abs(runner)*5.34)*smoothstep(-3.2,-1.6,rell.x)*(1.-smoothstep(1.5,2.64,rell.x));
        wake+=.12*g*smoothstep(.02,.36,a.x+d.x*.3);
        normal+=.13*g*vec2(sin(rell.x*7.+time*6.),cos(runner*31.-time*7.));
    }
    bool gorge=shot'''.replace('smoothstep(.24,-.52,oar.x)','(1.-smoothstep(-.52,.24,oar.x))')),
('    l=mix(l,heavens','''    l+=wake*mix(vec3(.533,.664,.611),vec3(.104,.147,.196),night);
    l=mix(l,heavens'''))
fix('material.glsl',('        if(flesh){','''        if(flesh){'''),
('    if(k==26){','''    if(k==49) color*=.72+.18*fbm(uv*1.72)+.09*abs(dot(V,n));
    if(k==26){'''),
('    color=foggy(color,p,z);','''    if(shot>=10&&shot<=16){
        vec2 drift=p.xz*.024+vec2(.0018*time,-.00071*time)+.006*p.y;
        float dapple=.71+.29*smoothstep(.36,.67,fbm(drift));
        color*=mix(dapple,1.,flesh?.73:.15);
    }
    color=foggy(color,p,z);'''))
fix('cut.py',('cam=[1.34-.236*m,1.542-.067*m,1.317+.22*m];aim=[-.626,1.488,.052];fov=15.8','cam=[1.47-.236*m,1.542-.067*m,1.423+.22*m];aim=[-.633,1.457,.132];fov=16.4'),
('fov=16.47;ap=13.6','fov=16.94;ap=13.6'))
fix('acting.py',('count=390','count=740'),('.00071+.00116*ran()', '.00044+.00089*ran()'),('.54+.39*ran()+.119*depth+.035*r','.48+.38*ran()+.135*depth+.072*r'),
('grin*=.68','grin*=1.09'),('self.corner*(.0043*grin','self.corner*(.0051*grin'))
fix('final.glsl',('uniform int scene;', '''uniform int scene,insert;
uniform sampler2D detail;'''),
('    if(opening>.0){','''    if(insert==1){
        vec3 raw=texture(detail,v).rgb;
        c=raw*vec3(1.,1.003,.984)+vec3(.007,.014,.016);
    }
    if(insert==2){
        vec4 seal=texture(detail,v);
        c=mix(c,seal.rgb,seal.a);
    }
    if(opening>.0){'''))
fix('movie.py',('uni(grade,pic1=9','''uni(grade,detail=13,pic1=9'''),
('def frame(t,poster=False):','''paint=ctx.texture((1920,1080),4)
paint.filter=gl.LINEAR,gl.LINEAR
def frame(t,poster=False):'''),
('    render(t,idx,images[0])','''    i=round(t*30)
    extra=0
    if 294<=i<378 and not poster:
        extra=1
        im=cv2.imread('broll/%04d.png'%(i-293))
        paint.write(cv2.cvtColor(im,cv2.COLOR_BGR2RGBA).tobytes())
    else:
        render(t,idx,images[0])
    if 525<=i<750 and not poster:
        extra=2
        im=cv2.imread('calligraphy/frame_%06d.png'%(i-524),-1)
        paint.write(cv2.cvtColor(im,cv2.COLOR_BGRA2RGBA).tobytes())
    paint.use(13)'''),
('    uni(grade,scene=idx+1','    if extra==2:a=0.\n    uni(grade,insert=extra,scene=idx+1'),
("'mix.wav'","'dialog.wav'"))
