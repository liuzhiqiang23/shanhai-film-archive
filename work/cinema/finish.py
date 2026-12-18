from pathlib import Path
exec(Path('refine.py').read_text('utf8').split("fix('body.py'")[0])
fix('material.glsl',
('    float mask=(1.-smoothstep(1.02,1.42,length(e*vec2(.95,.625))))*max(shut,smoothstep(.68,.94,close));','''    float mask=(1.-smoothstep(1.07,1.52,length(e*vec2(.96,.71))))*max(shut,smoothstep(.52,.88,close));
    mask*=smoothstep(.12,.48,close);'''),
('    a=mix(a,skin*vec3(1.,.94,.93)*(.94-.59*seam),mask);','''    vec3 bare=sampleHead(uv+vec2(0.,radius.y*(1.98-e.y))/size);
    skin=mix(skin,bare,.31);
    a=mix(a,skin*vec3(1.,.94,.93)*(.97-.47*seam),mask);'''),
('    if(k==49) color','''    if(k==50){
        float plaster=fbm(p.xy*.147)+.15*ns(p.xy*.37);
        color*=.754+.31*plaster-.38*(1.-smoothstep(.24,1.58,p.y+plaster*.531));
    }
    if(k==49) color'''))
fix('hamlet.py',('1.76],[w*.32,2.48,3.48],wall)','1.76],[w*.32,2.48,3.48],wall,50)'),
('    for s in [-1,1]:','''    for s in [-1,1]:
        for row in range(18):
            b=row/18.
            box([x+s*(w-.175),y+2.45+1.302*b**1.55,z-1.83],[.22,.153,4.29*(1-b)],wall,50)'''),
('    for i in range(9):\n        x=rnd(-.49', '''    for side in [-1.,1.]:
        for i in range(6):
            bush(A([side*(i*.381+.32),.082,-8.81+rnd(-.5,.23)]),rnd(.36,.78),olive,169)
    for i in range(9):
        x=rnd(-.49'''))
fix('movie.py',('    idx=bisect_right(times,t)-1','    idx=bisect_right(times,t)-1'),('    if extra==2:a=0.','    if extra==2:a=0.'))
fix('process.py',("    skiff.finish=lambda:None","    skiff.finish=lambda:None"))
fix('epilogue.py',('for i in range(-270,720):','for i in range(-270,720):'))
