from pathlib import Path
a=Path('movie.py').read_text(encoding='utf-8-sig')
a=a.replace('from sequence import *',"""from sequence import *
replacements={
90:(90,8,G,(.91,.62),(.7,.16),(.34,.05),(.356,-.321,-.064),-.21,0,0,.52,'','name'),
119:(119,8,G,(.8,.62),(-.04,.023),(.01,.03),(0,-.15,.197),0,2,0,.11,'jade2',''),
363:(363,7,'',2,0,0,(0,0,0),0,2,0,0,'rain','')}
shots=[replacements.get(s[0],s) for s in shots]""")
a=a.replace("return cv.cvtColor(a,cv.COLOR_BGRA2RGBA","""if code=='rain':
  ov=cv.imread('jade/%03d.png'%int(u*95),-1)
  ov=cv.warpAffine(ov,cv.getRotationMatrix2D((640,272),0,.54+.14*u),(1280,544))
  v=ov[:,:,3:4].astype('f')/255*ramp((1-u)*4)
  a[:,:,:3]=a[:,:,:3]*(1-v)+ov[:,:,:3]*v
 if code=='jade2':
  mat=cv.getRotationMatrix2D((640,272),0,1.-u*.45)
  mat[0,2]-=260*(1-u)**2
  a=cv.warpAffine(a,mat,(1280,544))
 return cv.cvtColor(a,cv.COLOR_BGRA2RGBA""").replace("Path('parts')","Path('retakes')").replace("if file.exists():continue","if start not in replacements:continue").replace("'part.mp4'","'rtemp.mp4'")
Path('retake.py').write_text(a,encoding='utf8')
