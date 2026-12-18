from PIL import Image
from pathlib import Path
im=Image.new('RGB',(960,816),(53,82,93))
for i,name in enumerate(['ImperialB','StoneGolemB','ChineseDragonB','PhoenixB','face','walk']):
 p=sorted(Path(name).glob('*.png'))
 print(name,len(p))
 if not p:continue
 for j,x in enumerate([p[0],p[len(p)//2],p[-1]]):
  o=Image.open(x).resize((320,136));im.paste(o,(320*j,136*i),o)
im.save('gridb.jpg',quality=90)

