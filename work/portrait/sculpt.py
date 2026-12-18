from pathlib import Path
p=Path('portraitmesh.py')
s=p.read_text().replace('norm(np.cross(da,db))','norm(np.cross(db,da))').replace('-.096*np.sin(pi*u*.5)','-.096*np.sin(pi*u*.5)+.018*top*np.sin(pi*u*1.5)*(1-u)').replace('1.695-y)/.021','1.689-y)/.017')
s=s.replace('gaze*.265+(.048 if not j else -.048)','gaze*.215+(.133 if not j else -.133)').replace('1.6348)/.014-up*.197','1.635)/.014-up*.155')
s=s.replace('v[n:,0]-=.011','''t=np.tile(np.repeat(np.linspace(0,1,15),6),740)
            spread=np.repeat(np.random.default_rng(289).uniform(0,1,740),90)
            v[n:,0]-=.009+.012*(1.-t)**4*spread
            v[n:,1]+=.007*(1.-t)**4-.014*t*spread
            v[n:,2]*=1.195-.292*t+.078*np.sin(5*t+spread*6.)
            v[n:,6:9]*=(.66+.29*spread+.157*t)[:,None]''')
s=s.replace('        self.rows=13','''        collar=np.isin(v[:,9],[32,36])&(v[:,13]==1)&(v[:,1]>1.422)
        b=smooth((v[collar,1]-1.422)/.081)
        v[collar,0]-=b*(.021+.029*smooth(abs(v[collar,2])/.094))
        v[collar,2]*=1.-.214*b
        if name=='child':
            v[throat,2]*=.835
            v[throat,0]*=.864
        self.rows=13''')
s=s.replace('        self.pose([0]*4,[0]*4)','''        self.at=int(at[0])
        self.pivot=U*1.634
        self.scale=A([1.,1.,1.024])
        self.shift=A([0.,-.006,0.])
        if name=='child':
            self.scale=A([1.16,1.12,1.16])
            self.shift=A([.003,-.027,0.])
        self.buffer[head.nonzero()[0],:3]=(v[head,:3]-self.pivot)*self.scale+self.pivot+self.shift
        self.pose([0]*4,[0]*4)''')
s=s.replace('        return self.buffer','''        self.buffer[self.at:,:3]=(self.buffer[self.at:,:3]-self.pivot)*self.scale+self.pivot+self.shift
        return self.buffer''')
s=s.replace('self.beard-A','self.beard+self.shift-A')
p.write_text(s)
p=Path('material.glsl')
s=p.read_text().replace('if(role>0&&k==33)color*=.79;','''if(k==33&&local.y>1.34){
        color*=.79;
        color*=.61+.39*smoothstep(1.504,1.58,local.y);
    }
    if(k==30||k==31||k==33){
        float y=local.y+(role==1?.027:.006);
        float hatshade=smoothstep(1.642,1.723,y);
        color*=1.-.322*hatshade;
        if(k==30||k==31)color*=.87+.13*smoothstep(.019,.064,local.x);
    }''').replace('.386,.437,r','.421,.488,r').replace('vec3(.661,.556,.488)','vec3(.443,.38,.327)').replace('vec3(.62,.76,.83)','vec3(.421,.52,.563)').replace('(.94*alight+.116*dlight)','(.81*alight+.094*dlight)').replace('    if(role>0&&k==31)color*=vec3(.92,.878,.874);','')
p.write_text(s)
