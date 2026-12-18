from third import *
def contact3(starts,file):
 rows=[]
 for start in starts:
  j=next(j for j,s in enumerate(shots) if s[0]==start)
  row=[]
  for f in [.08,.30,.57,.88]:
   n=round((start+(shots[j+1][0]-start)*f)*24)
   im=np.frombuffer(frame(j,n),'u1').reshape(T,W,4)
   row.append(cv.resize(im[:,:,[2,1,0]],(420,179)))
  rows.append(np.hstack(row))
 cv.imwrite(file+'.jpg',np.vstack(rows))
contact3([134,150,156,163,169,175,190],'dragon3')
contact3([48,63,78,83,104],'man3')
