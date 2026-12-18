from pathlib import Path
import cv2,numpy as np
from typefilm import Image,ImageDraw,ImageFont,song,kai
cv2.setNumThreads(2)
def get(c,i):
    c.set(cv2.CAP_PROP_POS_FRAMES,i)
    ok,pic=c.read()
    assert ok and abs(c.get(cv2.CAP_PROP_POS_FRAMES)-i-1)<.1
    return Image.fromarray(cv2.cvtColor(pic,cv2.COLOR_BGR2RGB))
old=cv2.VideoCapture(str(next(Path('../../outputs').glob('溪山有路-含建模渲染花絮-高清版-1080p.mp4'))))
new=cv2.VideoCapture('HD.mp4')
print('duration frames',new.get(7))
sheet=Image.new('RGB',(1456,1624),'#142423')
d=ImageDraw.Draw(sheet)
for i,c in enumerate([old,new]):
    x=16+i*720
    d.text((x+350,52),['原版','重建版'][i],font=ImageFont.truetype(song,39),anchor='mm',fill='#ffe9c0')
    for j,(frame,cx,cy) in enumerate([(466,832,407),(2229,645,419),(2283,987,408),(2363,909,405)]):
        a=get(c,frame)
        a=a.crop((cx-424,cy-226,cx+424,cy+226)).resize((704,375),Image.Resampling.LANCZOS)
        sheet.paste(a,(x,88+383*j))
sheet.save('match.jpg',quality=96,subsampling=0)
thumb=Image.new('RGB',(1200,1125))
for i,frame in enumerate([2475,2685,2822,2930,3091,3281,3485,3650,3783,3892,3998,4050,4156,4330,4500]):
    im=get(new,frame)
    thumb.paste(im.resize((400,225),Image.Resampling.LANCZOS),(i%3*400,i//3*225))
thumb.save('endcheck.jpg',quality=93)
new.release();old.release()
for filename in ['preview.mp4','HD.mp4','wx.mp4']:
    c=cv2.VideoCapture(filename)
    n=int(c.get(7))
    print(filename,n)
    assert n==(606 if filename.startswith('pre') else 4590)
    for i in ([0,141,292,358,457,568] if n==606 else [95,1870,2220,2294,2365,3750,4510]):
        frame=np.array(get(c,i))
        assert frame.std()>15
    c.release()
