from PIL import Image, ImageFont, ImageDraw
from pathlib import Path
import os
img=Image.new('RGB',(1340,1120),'#0b2227')
d=ImageDraw.Draw(img)
for i,p in enumerate([Path(os.getenv('LOCALAPPDATA'),'Microsoft/Windows/Fonts',f) for f in ['禹卫书法行书简体.ttf','书体坊米芾体.ttf','yyb.ttf']]+[Path('C:/Windows/Fonts',f) for f in ['STXINGKA.TTF','STKAITI.TTF','simkai.ttf','STZHONGS.TTF']]):
    font=ImageFont.truetype(str(p),77)
    d.text((12,i*158),'西江月   道德三皇五帝   明·杨慎',font=font,fill='#fce9b9')
    d.text((14,i*158+83),'功名夏后商周 七雄五霸斗春秋 顷刻兴亡过手 青史几行名姓 北邙无数荒丘 前人田地后人收 说甚龙争虎斗',font=ImageFont.truetype(str(p),24),fill='#eee2ce')
    print(font.getname())
img.save('fonts.png')
