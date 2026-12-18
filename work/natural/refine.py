from pathlib import Path
def fix(name,*changes):
    path=Path(name)
    s=path.read_text('utf8')
    for a,b in changes:
        assert a in s,a
        s=s.replace(a,b)
    path.write_text(s,'utf8')
fix('body.py',
('    ang,q=np.meshgrid','''    if fold>.01 and len(rows)>3:
        # More rings at the waist, bent elbows and knee.
        my=np.linspace(0,len(rows)-1,4*len(rows)-3)
        y,r,w,dx=[np.interp(my,np.arange(len(rows)),k[:,0])[:,None] for k in (y,r,w,dx)]
        m=max(m,83)
    ang,q=np.meshgrid'''),
('    a=np.stack([p+dx','''    if fold>.01:
        waves=7*ang+1.71*np.sin(ang*2+q*8)+q*5
        tension=ang*3+q*39+.69*np.cos(ang*5+q*8)
        f+=fold*(.38*np.sin(waves)-.22*np.exp(-6*(1-np.cos(waves)))+.244*np.sin(tension)*np.exp(-((q-.36)/.29)**2))
    a=np.stack([p+dx'''),
('(.9,.072,.073,0),(.97,.09,.084,0),(1.031,.106,.091,0),(1.075,.124,.115,0),(1.14,.126,.119,0),(1.24,.111,.108,0),(1.335,.114,.116,0),(1.4,.112,.106,0),(1.446,.087,.083,0),(1.457,.058,.047,0),(1.461,.003,.003,0)','(.9,.072,.073,0),(.957,.086,.078,0),(.981,.094,.081,.006),(1.031,.101,.085,.002),(1.055,.094,.086,-.008),(1.085,.112,.096,-.012),(1.118,.097,.096,-.006),(1.14,.105,.093,0),(1.24,.098,.091,0),(1.335,.105,.088,0),(1.39,.106,.081,0),(1.424,.084,.069,0),(1.439,.056,.042,0),(1.445,.003,.003,0)'),
('follow(i+4,i+3,.992,1.19)','''follow(i+4,i+3,.977,1.178)
        f=groups[-1]
        shoulder=np.concatenate(M.polys[-1:])[:,1]
        top=shoulder>1.31
        f[top,0]=i+3;f[top,1]=1
        f[top,2]=np.clip((shoulder[top]-1.31)/.165,0,.91)**1.55'''),
("    for i in range(88):","""    for j in range(33):
        r=.054+j*.00875
        a=np.linspace(0,TAU,265)
        p=np.stack([r*np.cos(a),f(r)+.0012+.00165*np.sin(44*a+j*pi),r*np.sin(a)],axis=-1)
        line(p,.00115,fade('a26e38',rnd(.68,1.23)),4,5)
    for i in range(88):"""),
('    for i in range(97):','    for i in range(182):'),
('np.linspace(.0015,.003,22)','np.linspace(.00055,.00186,22)'),
('    if ischild:x-=', '''    # Lid margins, nasolabial slope, philtrum and raised lip volumes.
    front=np.maximum(b,0)**2
    x+=front*(.0038*g(-.001,.04,.0095,.022)+.0021*g(-.011,.041,.004,.023)-.0016*g(.01,.04,.003,.026)
        -.0028*g(-.084,.041,.018,.006)-.0018*g(-.067,0,.008,.004)+.0019*g(-.071,.007,.009,.004)
        -.002*g(-.057,.012,.003,.006)+.0017*g(-.094,.0,.006,.019))
    if ischild:x-='''),
('        # Cylindrical grip', '''        if role=='hero':
            # In walking shots the renderer uncurls the hand by blending to this alternative mesh.
            palm_start=len(M.polys)
            oval(p-U*.037,(.041,.064,.023),skin,47,24)
            for digit in range(4):
                k=(digit-1.5)
                root=p+X*k*.019-U*.075
                d=.079-.013*abs(k-.35)
                tip=root-U*d+X*(.004*k+.007)-Z*s*(.027-.004*k)
                mid=root-U*d*.52-Z*s*.004
                line([root,mid,tip+U*.013+Z*s*.014,tip],[.011,.010,.0089,.0078],skin,47,12)
                oval(tip,[.0079,.008,.0078],skin,47,12)
                oval(tip+U*.005+Z*s*.0062,[.0056,.008,.0021],fade(skin,1.15),47,9)
            arc([p+X*.018-U*.014,p+X*.049-U*.034,p+X*.063-U*.059-Z*s*.02,p+X*.056-U*.086-Z*s*.034],[.016,.010],skin,47)
            follow(i+5)
        grip_start=len(M.polys)
        # Cylindrical grip'''),
('        follow(i+5)\ndef model', '''        if role=='hero':
            for part in M.polys[grip_start:]:part[:,9]=48
        follow(i+5)
def model'''))
fix('motion.py',
('headYaw=.14*sin(2*t);headPitch=.044*cos(2*t)','''headYaw=.14*sin(2*t);headPitch=.044*cos(2*t)
    roll=.009*sin(t*2.3)
    breath=.5*sin(t*1.85+.67)+.28*sin(t*1.44)'''),
('H+=Z*(.027*sin(ph-.11))','''H+=Z*(.022*sin(ph-.11)) + X*(.006*sin(2*ph-.59))
        roll=.024*sin(ph-.4)+.009*cos(2.61*t)
        H[1]+=.0046*sin(ph+.25)'''),
('.091*sin(t*1.48)+.096','.072*sin(t*1.48)+.038-.23*exp(-((t-2.17)/.65)**2)+.21*exp(-((t-4.54)/.81)**2)'),
('-.11+.032*cos(ph*2.)','-.088+.021*cos(ph*2.)'),
('pull=cos(q);deep=sin(q)','pull=cos(q+.106*sin(q-.38));deep=sin(q+.106*sin(q-.38))'),
('tilt=.106+.206*pull*intensity','tilt=.087+.159*cos(q-.19)*intensity+.018*deep'),
('turn=.13+.128*pull*intensity','turn=.132+.156*cos(q+.113)*intensity'),
('headPitch=-.051+.086*pull','headPitch=-.016+.074*cos(q-.46)'),
('else .28+.56*sin(t*.97-1.95)','else -.075+.696*easy(1.06,2.82,t)-.21*easy(4.04,5.6,t)'),
('-.119-.114*sin(t*1.31-1.9)','-.054+.162*exp(-((t-1.41)/.64)**2)-.071*easy(2.,3.52,t)'),
('tilt=.053+.461*exp(-((t-2.18)/.86)**2);headPitch=.99*tilt','tilt=.051+.382*exp(-((t-2.09)/.795)**2);headPitch=.068+.304*exp(-((t-2.07)/.714)**2)'),
('    B=ry(turn)@rz(tilt)','''    tilt+=.011*breath
    B=ry(turn)@rz(tilt)'''),
('    T[2]=matrix(ry(headYaw)@rz(headPitch),H+B@(neck-hip),neck)','''    cr,sr=cos(roll),sin(roll)
    lean=A([[1,0,0],[0,cr,-sr],[0,sr,cr]])
    T[2]=matrix(ry(headYaw)@rz(headPitch+.008*breath)@lean,H+B@(neck-hip)+U*.004*breath,neck)'''),
('w=sh+A([.176+.311*a,-.526+.644*a,.093-.124*a+.039*a*sin(6*t)])','w=sh+A([.149+.281*a,-.526+.649*a+.034*a*sin(4.6*t),.078+.137*a+.055*a*sin(4.38*t)])'),
('Rhand=rz(-a*2.34)@ry(1.31*a)','Rhand=ry(-.78*a)@rz(-a*(2.61+.16*sin(4.43*t)))'),
('(.461 if run else .291)*s*cos(ph-.298)','(.448 if run else .303)*s*cos(ph-.245)+.024*sin(2*ph+.31)'),
('(-.433 if run else -.606)*cos(h),.069*s','(-.433 if run else -.617)*cos(h),(.057+.014*sin(ph+.35))*s'),
('Rhand=rz(-h-(1.3 if run else .274))','Rhand=rz(-.85*h-(1.3 if run else .129)-.041*sin(ph-.91))@ry(-.155*s)'))
