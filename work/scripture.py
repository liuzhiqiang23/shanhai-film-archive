from PIL import Image,ImageFont,ImageDraw
from pathlib import Path
import os,random
font=ImageFont.truetype('C:/Windows/Fonts/STXINGKA.TTF',151)
im=Image.new('RGBA',(4*220,1840))
d=ImageDraw.Draw(im)
rng=random.Random(1999)
for i,s in enumerate(['顷刻兴亡过手','七雄五霸斗春秋','功名夏后商周','道德三皇五帝']):
    for j,c in enumerate(s):
        x=round((i+.5)*220+rng.uniform(-12,9))
        y=round((j+.59)*244+rng.uniform(-9,9))
        l,t,r,b=d.textbbox((0,0),c,font=font)
        d.text((x-(l+r)//2,y-(t+b)//2),c,font=font,fill='#ffffff',stroke_width=1)
im.save('scroll.png')
