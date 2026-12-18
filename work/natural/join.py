from pathlib import Path
p=Path('body.py')
s=p.read_text().replace('    rings([(.88,.145','    torso=rings([(.88,.145').replace('(1.409,.127,.218,0),(1.438,.099,.19,0),(1.45,.094,.147,0),(1.466,.067,.106,-.006),(1.478,.05,.062,-.008)','(1.409,.127,.218,0)')
s=s.replace('np.linspace(-pi,pi,161),np.linspace(0,1,31)','np.linspace(0,TAU,83),np.linspace(0,1,31)').replace('y=1.429+u*(.074-.013*np.cos(a)-.006*np.exp(-(a/.55)**2))','y=1.409+u*(.094-.016*np.cos(a)-.003*np.cos(2*a))')
s=s.replace('    grid(q,fabric,56,a,u)','''    q+=(torso[-1:]-q[0:1])*(1-u[:,:,None])**3
    grid(q,fabric,56,a,u)''')
p.write_text(s)
p=Path('material.glsl')
s=p.read_text().replace('float seam=abs(local.z-.612*(y-1.318));','float wrap=(y-1.318)*(.612-.35*smoothstep(1.409,1.512,y));\n            float seam=abs(local.z-wrap);').replace('float overlap=abs(local.z+.612*(y-1.318));','float overlap=abs(local.z+wrap);').replace('float w=min(overlap,seam);','float w=y<1.318?overlap:min(overlap,seam);').replace('float top=1.-smoothstep(1.477,1.482,y);','float top=1.-smoothstep(1.491,1.497,y);')
p.write_text(s)
from body import *
for k in ['hero','child','woman','elder','farmer']:
    v,i=model(k)
    np.savez(k+'.npz',v=v,i=i)
