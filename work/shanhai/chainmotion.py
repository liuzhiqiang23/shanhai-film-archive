import numpy as np
from math import sin,cos,pi
rest=np.load('assets/spinelink.npy')
def update(bs,start,t,w):
 # Integrate rotations on equal arc-length intervals from the neck to the tail.
 f=np.linspace(0,1,33);phase=t*1.94-7.6*f
 intensity={134:.85,150:.68,156:.32,163:.31,169:1.,175:.84,190:.96}[start]
 yaw=intensity*(.69*np.sin(phase+.62)+.14*np.sin(phase*2.11))
 tilt=intensity*(.276*np.sin(phase-.68)+.068*np.sin(phase*2.))
 if start in (134,169,175,190,150):
  # Reduce the parked neck and tail bends so the spine length goes into forward flight.
  ang=np.arctan2(np.gradient(rest[:,2]),np.gradient(rest[:,1]))
  pitch=-np.clip(ang,-1.44,1.61)*.41*np.clip(f*14.,0,1)
  tilt+=pitch
  yaw*=.89
  yaw+=.13*np.sin(phase*1.38+.58)
 twist=intensity*.26*np.sin(phase+.12)
 rz=np.sin(yaw);cz=np.cos(yaw);cx=np.cos(tilt);rx=np.sin(tilt);cy=np.cos(twist);ry=np.sin(twist)
 rot=np.array([[cz*cy-rz*rx*ry,-rz*cx,cz*ry+rz*rx*cy],[rz*cy+cz*rx*ry,cz*cx,rz*ry-cz*rx*cy],[-cx*ry,rx,cx*cy]]).transpose(2,0,1)
 joints=np.zeros_like(rest);joints[0]=rest[0]
 joints[1:]=rest[0]+np.cumsum(np.einsum('bij,bj->bi',.5*(rot[1:]+rot[:-1]),np.diff(rest,axis=0)),axis=0)
 if start in (134,169,190):
  joints-=.81*(joints.mean(0)-rest.mean(0))
  joints[:,2]+=.039*sin(t*1.84)+(.11 if start!=169 else .15)*(w-.5)
 elif start in (150,175):
  anchor=16 if start==150 else 25
  joints-=joints[anchor]-rest[anchor]
 else:joints[:,2]+=.014*sin(1.62*t)
 mats=np.repeat(np.eye(4)[None],33,axis=0)
 mats[:,:3,:3]=rot
 mats[:,:3,3]=joints-np.einsum('bij,bj->bi',rot,rest)
 bs['spine'].write(mats.transpose(0,2,1).astype('f').tobytes())
 return joints

