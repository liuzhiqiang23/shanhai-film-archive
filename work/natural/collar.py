from pathlib import Path
p=Path('portraitmesh.py')
s=p.read_text()
s=s[:s.index('        collar=')]+s[s.index("        if name=='child':"):]
p.write_text(s)
p=Path('neckline.py')
s=p.read_text().split('    # Collared')[0].replace('fade(skin,1.04)',"fade(skin,1.015)*A([.96,1.135,1.285])")
s=s.replace('(.0034*stern','(.004*stern').replace('(.054,','.055,')
p.write_text(s)
p=Path('body.py')
s=p.read_text().replace('(1.473,.093,.107,0),(1.485,.072,.084,0)','(1.45,.094,.147,0),(1.466,.067,.106,-.006),(1.478,.05,.062,-.008)')
i=s.index('    for sig in [-1,1]:',s.index('def clothing'))
j=s.index('    for p in [0.,.019,.083]:',i)
s=s[:i]+'''    # A wrap collar flaring over both shoulders and into a crossed placket.
    narrow=.88 if role=='child' else .95 if role=='woman' else 1.
    a,u=np.meshgrid(np.linspace(-pi,pi,161),np.linspace(0,1,31))
    y=1.429+u*(.074-.013*np.cos(a)-.006*np.exp(-(a/.55)**2))
    x=-.009*u+(.136*(1-u)**1.56+.064*narrow*(1-(1-u)**1.56))*np.cos(a)
    z=(.209*(1-u)**1.77+.065*narrow*(1-(1-u)**1.77))*np.sin(a)
    q=np.stack([x,y,z],-1)
    grid(q,fabric,32,a,u)
    offset=.0018*np.stack([np.cos(a),np.zeros_like(a),np.sin(a)],-1)
    grid((q+offset)[-6:],trim,32,a[-6:],u[-6:])
    grid((q+offset*1.76)[-4:-1],edge,32,a[-4:-1],u[-4:-1])
    for sig in [-1,1]:
        a,t=np.meshgrid(np.linspace(-1,1,15),np.linspace(0.,1.,72))
        y=1.468-t*.39+a*.014*sig
        z=(.062-t*.222)*sig+a*.029
        width=np.interp(y,[1.07,1.27,1.38,1.409,1.43,1.451,1.466,1.485],[.179,.183,.208,.218,.207,.145,.097,.066])
        radii=np.interp(y,[1.07,1.27,1.38,1.409,1.43,1.451,1.466,1.485],[.147,.151,.154,.142,.14,.106,.082,.059])
        x=radii*np.sqrt(1.-np.minimum(.97,(z/width)**2))+.009-sig*.006
        stop=np.clip((y-1.444)/.032,0,1)
        x-=.039*stop**1.6
        b=np.stack([x,y,z],-1)
        grid(b,trim,32,a,t)
        grid(b[:,3:12,:]+X*.0023,edge,36,(a[:,3:12]+1.)*.5,t[:,3:12])
        line(b[:,0],.002,trim,32);line(b[:,-1],.002,trim,32)
''' + s[j:]
p.write_text(s)
p=Path('material.glsl')
s=p.read_text().replace('vec3(.74,.67,.611),vec3(.39,.294,.24)','vec3(.65,.664,.651),vec3(.284,.238,.202)').replace('.94+.09*N1(local.xy*.536+local.z*.63)', '.82+.166*N1(local.xy*1.65+local.z*.85)+.105*ns(local.zy*.76)')
s=s.replace('        float jawShade=smoothstep(1.459,1.528,local.y);','''        float jawShade=smoothstep(1.476,1.517,local.y);
        color*=1.-.28*(1.-smoothstep(1.469,1.497,local.y));
        color*=1.+.087*sin(abs(uv.x)*9.-local.y*64.);''')
s=s.replace('color*=.87;','color*=.87;').replace('float glint=exp(-570.', 'float glint=exp(-388.').replace('vec3(.24,.275,.302)','vec3(.37,.37,.36)').replace('vec3(.266,.203,.163)','vec3(.291,.243,.209)')
p.write_text(s)
from body import *
for k in ['hero','child','woman','elder','farmer']:
    v,i=model(k)
    np.savez(k+'.npz',v=v,i=i)
