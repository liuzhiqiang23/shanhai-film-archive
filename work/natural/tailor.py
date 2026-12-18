from pathlib import Path
p=Path("body.py")
s=p.read_text().replace('    cyl([0,1.37,0],[.015,1.60,0],.084,skin,.063,24,33)','    from neckline import neckbase\n    neckbase(role,skin,trim,fabric,follow)')
p.write_text(s)
p=Path("portraitmesh.py")
s=p.read_text().replace('A([0.,-.006,0.])','A([.008,-.014,0.])').replace('A([.003,-.016,0.])','A([.009,-.019,0.])')
s=s.replace('1.693-y)/.014','1.693-y)/.025').replace('        cr[0,:,3:6]=g[edge,3:6]','''        cr[0,:,3:6]=g[edge,3:6]
        cr[:,:,9:12]=g[edge,9:12]
        cr[:,:,12]=g[edge,12]*np.exp(-u*10.)
        cr[:,:,6:9]=g[edge,6:9]
        cr[:,:,1]-=.0048*np.sin(pi*u*2.)*smooth((-h-.042)/.062)*(1-u)**2''')
p.write_text(s)
p=Path('groom.py')
s=p.read_text().replace('count=260','count=128 if kid else 235').replace('.016+.008*np.sin','.014+.007*np.sin').replace('+.007*(ran()-.5)','+.004*(ran()-.5)').replace('.00011+.00023*ran()', '.000105+.000185*ran()').replace('(.013+.027*ran())','(.005+.018*ran())').replace('.0011+.0032*ran()', '.00074+.0017*ran()').replace('.00012+.00032*ran()', '.00011+.00024*ran()').replace('(.000079+.00014*ran())','(.000081+.000116*ran())').replace('mid-.015-low','mid-.011-low').replace('(.108 if beard else .058)','(.115 if beard else .059)').replace('(.59+.53*ran())','(.675+.32*ran())')
s=s.replace('            ribbons(path,widths,n,color,i)','''            if not old:
                color=.51*color+.49*self.face[i,None,6:9]
            else:
                color=.73*color+.27*self.face[i,None,6:9]
            ribbons(path,widths,n,color,i)''')
s=s.replace('    ribbons(path,.000105','    ribbons(path,.000105').replace("hexrgb('bbb09f' if old else '321c16')","hexrgb('ae9888' if old else ('805640' if kid else '41251c'))")
p.write_text(s)
p=Path('eyes3.py')
s=p.read_text().replace('-.086)','-.156)').replace('1.63453','1.63496').replace('(.014*cos(h))','(.0143*cos(h))')
p.write_text(s)
p=Path('material.glsl')
s=p.read_text().replace('    if(k==46)color=', '''    if(k==55){
        float jawShade=smoothstep(1.459,1.528,local.y);
        float front=1.-smoothstep(.61,1.99,abs(uv.x));
        color*=mix(vec3(.74,.67,.611),vec3(.39,.294,.24),jawShade*front);
        color*=.94+.09*N1(local.xy*.536+local.z*.63);
    }
    if(k==46)color=''').replace('vec3(.304,.252,.226)','vec3(.266,.203,.163)').replace('vec3(.068,.087,.095)','vec3(.034,.043,.051)').replace('vec3(.298,.354,.367)','vec3(.24,.275,.302)').replace('.064*exp(-77.', '.039*exp(-77.').replace('color+=vec3(.035,.028,.021)*sh*a','color+=vec3(.016,.012,.011)*sh*a')
s=s.replace('        float y=local.y+(role==1?.016:.006);','        float y=local.y+(role==1?.019:.014);')
p.write_text(s)
p=Path('film.py')
s=p.read_text().replace('mirror=fbo(SW','detailbuf=fbo(3840,2160,True,True) if not fast else surface\nmirror=fbo(SW')
s=s.replace('    for sign,buf in ((-1,mirror),(1,surface)):', '''    closeup=kw['shot'] in (2,13,14,20) and not fast
    renderTarget=detailbuf if closeup else surface
    uni(lens,hires=float(closeup),res=(3840,2160) if closeup else (SW,SH))
    for sign,buf in ((-1,mirror),(1,renderTarget)):''').replace('c=surface.color_attachments','c=renderTarget.color_attachments')
p.write_text(s)
p=Path("lens.glsl")
s=p.read_text().replace('uniform float focus','uniform float hires;\nuniform float focus').replace('    vec3 c=fr.rgb;','    vec3 c=hires>.5?textureLod(sceneTex,uv,1.).rgb:fr.rgb;')
p.write_text(s)
from body import *
for k in ['hero','child','woman','elder','farmer']:
    v,i=model(k)
    np.savez(k+'.npz',v=v,i=i)
