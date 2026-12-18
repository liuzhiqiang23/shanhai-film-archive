from pathlib import Path
s=Path('../portrait/body.py').read_text('utf8')
s=s[:s.index("        if (role=='elder' and j==1)")] + """        from handcraft import shape
        if role=='hero':
            shape(p,skin,47,s,False,role)
            shape(p,skin,48,s,True,role)
        else:
            free=(role=='elder' and j==1) or (role in ['child','woman'] and j==0)
            shape(p,skin,33,s,not free,role)
        follow(i+5)
""" + s[s.index('def model(name):'):]
Path('body.py').write_text(s,'utf8')
from body import *
for k in ['hero','child','woman','elder','farmer']:
    v,i=model(k)
    print(k,v.shape,len(i),flush=True)
    np.savez(k+'.npz',v=v,i=i)
