from pathlib import Path
p=Path('body.py')
s=p.read_text()
s=s.replace('],fabric,32,m=81,fold=.059)','],fabric,56,m=81,fold=.059)').replace('grid(q,fabric,32,a,u)','grid(q,fabric,56,a,u)')
s=s[:s.index('    for sig in [-1,1]:',s.index('def clothing'))]+s[s.index('    for p in [0.,.019,.083]:',s.index('def clothing')):]
s=s.replace('.136*(1-u)**1.56','.125*(1-u)**1.56').replace('.209*(1-u)**1.77','.19*(1-u)**1.77')
p.write_text(s)
p=Path('material.glsl')
s=p.read_text().replace('}else if(k==32||k==36){','''}else if(k==32||k==36||k==56){
        if(k==56&&local.x>.004){
            float y=local.y;
            float seam=abs(local.z-.612*(y-1.318));
            float overlap=abs(local.z+.612*(y-1.318));
            float w=min(overlap,seam);
            float top=1.-smoothstep(1.477,1.482,y);
            float border=1.-smoothstep(.021,.0225,w);
            vec3 lining=mix(vec3(.774,.672,.503),vec3(.983,.901,.71),smoothstep(.012,.014,w));
            lining=mix(lining,C*1.49,.51*(1.-smoothstep(.009,.012,w)));
            lining*=.94+.046*sin((w+.00013*sin(680.*y))*1158.);
            c=mix(c,lining,border*top);
            c*=1.-.35*exp(-230.*abs(overlap-.023))-.24*exp(-200.*abs(w-.025));
            spec=.017;
        }''')
s=s.replace('vec3(.65,.664,.651),vec3(.284,.238,.202)','vec3(.763,.661,.568),vec3(.376,.255,.201)').replace('if(k==32||k==36)chalk','if(k==32||k==36||k==56)chalk')
s=s.replace('smoothstep(.394,.476,r)','smoothstep(.41,.48,r)').replace('smoothstep(.163,.244,r)','smoothstep(.181,.265,r)').replace('(.96*alight+.096*dlight)','(.86*alight+.087*dlight)').replace('float occlusion=.91','float occlusion=.87')
p.write_text(s)
p=Path('eyes3.py')
s=p.read_text().replace('1.63496','1.63476').replace('1.145+.19*v','1.14+.118*v').replace('(.847-.149*v)','(.838-.19*v)').replace('.0143*cos(h)','.0145*cos(h)').replace('1.634-.00136*v-.00026*v**2','1.634-.00102*v-.00058*v**2+.00026*np.sin(3*v)')
p.write_text(s)
p=Path('neckline.py')
s=p.read_text().replace('.0048*stern','.0058*stern').replace('.053,.049,.047','.054,.049,.044')
p.write_text(s)
p=Path('look.py')
s=p.read_text().replace('.25+.57*ease(x-1.01)-.236*ease(x-3.54)','.21+.45*ease(x-1.01)-.25*ease(x-3.54)').replace('-.61-.88*beat(x-.79,.56)+.67*ease(x-1.74)','-.61-.88*beat(x-.79,.56)+.836*ease(x-1.74)')
p.write_text(s)
p=Path('vertex.glsl')
s=p.read_text().replace('if(k==32||k==36){','if(k==32||k==36||k==56){')
p.write_text(s)
p=Path('epilogue.py')
p.write_text(p.read_text('utf8').replace('if(k==32||k==36)chalk','if(k==32||k==36||k==56)chalk'),'utf8')
from body import *
for k in ['hero','child','woman','elder','farmer']:
    v,i=model(k)
    np.savez(k+'.npz',v=v,i=i)
