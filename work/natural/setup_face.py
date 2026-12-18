from pathlib import Path
def read(name):return Path('../portrait/'+name).read_text('utf8')
def save(name,s):Path(name).write_text(s,'utf8')
s=read('film.py').replace('from portraitmesh import Face','from portraitmesh import Face\nfrom look import gaze_at')
s=s.replace('                vao[2].write','''                if act=='gaze':
                    bones,expr,faces[key].distance=gaze_at(t,'water',root,bones,expr,kw['boat'])
                    skin=bones.transpose(0,2,1).copy().tobytes()
                vao[2].write''').replace('            bones,blink,expr,phones=performance(t,key,bones)','''            bones,blink,expr,phones=performance(t,key,bones)
            bones,expr,dist=gaze_at(t,key,root,bones,expr,kw['boat'])''').replace('            vao=load(key,anim)\n            vao[2].write','            vao=load(key,anim)\n            faces[key].distance=dist\n            vao[2].write')
save('film.py',s)
s=read('cut.py').replace('1.587+.119*m','1.312+.099*m').replace('fov=16.94','fov=18.23')
save('cut.py',s)
s=read('portraitmesh.py').replace('from acting import Face as Old','from eyes3 import *').replace('        self.ids=None','        self.pt=sculpt_eyes(name,self.pt)\n        self.ids=None')
s=s[:s.index("        if name=='elder':")]+'''        i=i[142*160*6:]
        if name=='elder':
            beard=(v[:,9]==35)&(v[:,1]<1.548)&(v[:,0]>.06)
            i=i.reshape(-1,3)[~beard[i.reshape(-1,3)].any(axis=1)].ravel()
'''+s[s.index('        head=v[:,13]==2'):]
s=s.replace('self.rows*9','self.rows*41').replace('self.rows,9','self.rows,41')
s=s.replace('self.pose([0]*4,[0]*4)','''make_eyes(self)
        self.pose([0]*4,[0]*4)''').replace('1.685-y)/.016','1.693-y)/.014').replace('(y-1.51)/.027','(y-1.511)/.012')
s=s.replace('            seam=.31*pt[hi]+.69*pt[lo]','''            tarsus=np.sin(np.linspace(0,pi,9))**.73
            pt[hi,1]+=tarsus*(.0065*up-.00032+.00041*brow)
            pt[lo,1]+=tarsus*(.0022*up+.00021*grin)
            seam=.28*pt[hi]+.72*pt[lo]''')
s=s[:s.index('            eye[:,:,:3]')]+'''            lid(self,j,pt,hi,lo,eye,closure,gaze,up)
'''+s[s.index('        m=self.shell'):]
s=s.replace('        g[:,3:6]=normals(g[:,:3],faces)','''        g[:,3:6]=normals(g[:,:3],faces)
        # Blend the fine triangle shading with the neighbouring planes.
        g[:,3:6]=norm(.38*g[:,3:6]+.62*(sub@g[:468,3:6]))
''')
s=s.replace('self.buffer[self.at:,:3]', 'self.buffer[self.at:self.surface_end+1312,:3]')
save('portraitmesh.py',s)
