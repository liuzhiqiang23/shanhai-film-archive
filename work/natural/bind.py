from cage import *
def bind(self):
    at=np.cumsum([self.at,sub.shape[0],self.nape*37,self.rows*11,self.rows*41,self.rows*41,1312])
    face,cranium,mouth,left,right,lids=[self.buffer[a:b] for a,b in zip(at,at[1:])]
    self.face=face
    self.cr=cranium.reshape(self.nape,37,16)
    self.shell=mouth.reshape(self.rows,11,16)
    self.eyes=[g.reshape(self.rows,41,16) for g in (left,right)]
    self.lids=lids.reshape(4,8,41,16)
