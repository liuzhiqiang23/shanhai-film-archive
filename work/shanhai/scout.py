import cv2,numpy as np,json,struct
from pathlib import Path
for name in ['ChineseDragon','Phoenix','StoneGolem','Imperial','WingedDragon','Werewolf']:
 print(name,len(list(Path(name+'B').glob('*.png'))))
 with open('../../outputs/Fantasy-Library/models/'+name+'.glb','rb') as f:
  f.seek(12);size=struct.unpack('<I',f.read(4))[0];f.read(4);d=json.loads(f.read(size))
  print(len(d['meshes']),str(d['nodes'][:2])[:240],str(d['materials'][:1])[:500]);print(str(d['meshes'][0]['primitives'][0])[:220])
  print([(a['min'],a['max']) for a in d['accessors'] if a.get('type')=='VEC3' and 'min' in a][:1])
def sample(n,j):
 a=cv2.imread('%sB/%03d.png'%(n,j),-1)
 if a is None:return np.zeros((162,384,3),np.uint8)
 return cv2.resize(a[:,:,:3],(384,162))
cv2.imwrite('scout.jpg',np.vstack([np.hstack([sample(n,j) for j in [0,55,100,142]]) for n in ['ChineseDragon','Phoenix','StoneGolem','Imperial']]))
import moderngl as gl
print(gl.create_context(standalone=True).info['GL_RENDERER'])
