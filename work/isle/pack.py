from film import field
import gzip,json,base64
import numpy as np
from pathlib import Path
from struct import pack
from io import BytesIO
from PIL import Image
def b64(b):return base64.b64encode(b).decode('ascii')
def img(p,fmt):
    s=BytesIO()
    p.save(s,fmt,quality=93)
    return 'data:image/'+fmt+';base64,'+b64(s.getvalue())
d=np.load('mesh0.npz')
v=d['v'].astype('f2')
e=d['i'].astype('u4')
data=gzip.compress(pack('<I',e.size)+e.tobytes()+v.tobytes(),compresslevel=5)
src={x:Path(x+'.glsl').read_text() for x in ['fs','vertex','sky','common','material','lens','depth']}
src['vertex']=src['vertex'].replace('q.y=q.y-.53*time+sin(p.x+time)*.28;','q.y=q.y*.16+mod(12.2+a.w*1.981-.53*time,12.2)+sin(p.x+time)*.28-1.7;').replace('time*1.94','(mod(time+8.,25.)-8.)*1.94').replace('-time*.12','-(mod(time+8.,25.)-8.)*.12')
src['noise']=img(Image.fromarray(field()),'png')
src['mountain']=img(Image.open('mountain.png').convert('RGB'),'jpeg')
template=Path('isle.html').read_text(encoding='utf8')
text=template.replace('@ASSETS@',json.dumps(src)).replace('@MODEL@',json.dumps(b64(data))).replace('@NARRATION@',b64(Path('reading.m4a').read_bytes()))
Path('lake.html').write_text(text,encoding='utf8')
print('bytes',len(text))
