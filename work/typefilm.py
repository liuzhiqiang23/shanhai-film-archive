from PIL import Image,ImageDraw,ImageFont,ImageFilter
from pathlib import Path
import os
SIZE=(1080,1920)
poem=['西江月','道德三皇五帝','功名夏后商周','七雄五霸斗春秋','顷刻兴亡过手','青史几行名姓','北邙无数荒丘','前人田地后人收','说甚龙争虎斗']
times=[0.,6.,11.25,16.5,22.5,28.5,34.5,40.5,47.25,54.,60.]
dur=[0.,1.6,1.1,.82,1.05,1.68,1.65,1.72,1.7,2.25,0]
ink=Path(os.getenv('LOCALAPPDATA'),'Microsoft/Windows/Fonts/禹卫书法行书简体.ttf')
hand='C:/Windows/Fonts/STXINGKA.TTF'
song='C:/Windows/Fonts/STZHONGS.TTF'
kai='C:/Windows/Fonts/STKAITI.TTF'
K=2
def make(i):
    frame=Image.new('RGBA',(1080*K,1920*K))
    d=ImageDraw.Draw(frame)
    white=(255,246,217,255)
    gold=(255,221,158,255)
    def glyph(x,y,ch,face,sz,col,w=0):
        f=ImageFont.truetype(str(face),round(sz*K))
        l,t,r,b=d.textbbox((0,0),ch,font=f)
        d.text((round(x*K-(l+r)/2),round(y*K-(t+b)/2)),ch,fill=col,font=f,stroke_width=round(w*K),stroke_fill=col)
    def seal(x,y,size=46):
        c=(174,46,26,255)
        a=round(size*K*.545)
        b=round(size*K*1.045)
        d.rounded_rectangle((x*K-a,y*K-b,x*K+a,y*K+b),radius=6*K,fill=c)
        d.rounded_rectangle((x*K-a+3*K,y*K-b+3*K,x*K+a-3*K,y*K+b-3*K),radius=4*K,outline=(253,216,152,245),width=round(K*1.2))
        glyph(x,y-size*.43,'杨',kai,size*.92,white,1)
        glyph(x,y+size*.43,'慎',kai,size*.92,white,1)
    if i==0:
        for c,x,y,sz in zip('西江月',[303,285,298],[377,580,796],[233,255,263]):
            glyph(x,y,c,ink,sz,white)
        for y,c in zip([672,752,817],'明杨慎'):
            glyph(115,y,c,song,49,gold,.5)
        d.ellipse((111*K,709*K,119*K,717*K),fill=(215,76,43,255))
        seal(115,936,49)
    elif i==9:
        for j,txt in enumerate(poem[-2:]):
            for k,c in enumerate(txt):
                glyph(327-j*131,261+j*115+k*119,c,ink,104,white)
        seal(191,1149,43)
    else:
        s=poem[i]
        advance=124 if len(s)==6 else 119
        sz=116 if len(s)==6 else 112
        y=1446
        for n,c in enumerate(s):
            glyph(540+(n-(len(s)-1)/2)*advance,y,c,hand,sz,white,1)
        # very fine, tapering ornament
        for sign in [-1,1]:
            d.polygon([(K*(540+sign*x),K*(y+v)) for x,v in [(19,96),(19,98),(127,97)]],fill=(245,207,143,203))
        d.polygon([(540*K,(y+89)*K),(549*K,(y+97)*K),(540*K,(y+105)*K),(531*K,(y+97)*K)],fill=(228,85,49,250))
    box=frame.getbbox()
    left,top,right,bottom=[max(0,int(a/K)+b) for a,b in zip(box,[-64,-64,64,64])]
    cropped=frame.crop((left*K,top*K,right*K,bottom*K)).resize((right-left,bottom-top),Image.Resampling.LANCZOS)
    a=cropped.getchannel('A')
    sh=Image.new('RGBA',cropped.size,(8,13,12,0))
    sh.putalpha(a.filter(ImageFilter.GaussianBlur(12)).point(lambda v:min(226,v*2.4)))
    sh2=Image.new('RGBA',cropped.size,(5,8,7,0))
    sh2.putalpha(a.filter(ImageFilter.GaussianBlur(3.1)).point(lambda v:min(220,v*1.65)))
    result=Image.alpha_composite(Image.alpha_composite(sh,sh2),cropped)
    out=Image.new('RGBA',SIZE)
    out.paste(result,(left,top))
    out.save('type%d.png'%i,compress_level=2)
if __name__=='__main__':
    for i in range(10): make(i)
