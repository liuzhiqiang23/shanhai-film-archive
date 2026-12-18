from textlist import words
lines=[(.73,3.12,0,'那天，我在江上打鱼。'),(3.12,6.25,-1,'水面上，漂来一瓣桃花。')]
starts=[0,7.68,17.98,21.92,25.48,30.92,36.31,40.96,44.84,48.46,54.17,60.93,66.45,70.03,73.55,81.76,87.0,92.88,100.09,106.85,112.56]
for i,(a,b,t) in enumerate(words[1:],1):
    if i==14:
        lines.append((71.62,73.26,23,words[14][2]))
        lines.extend([(73.34,75.54,14,'爷爷，来客人啦！'),(75.75,77.95,21,'老人家，我迷路了。'),(78.02,81.13,22,'来，回家，吃口热饭。')])
    elif i==18:
        lines.extend([(99.88,102.34,18,'我记下了每一道水弯。'),(102.34,105.67,-2,'再来时，却找不着路了。')])
    else:
        lines.append((starts[i]-.31,{1:12.32,2:21.54,11:66.07,12:69.64,13:71.56,17:98.52,20:117.78}.get(i,b),i,t))
starts+=[75.99,78.28,71.86]
def clock(s):
    m=round(s*1000)
    return '00:%02d:%02d,%03d'%(m//60000,m//1000%60,m%1000)
if __name__=='__main__':
    from typefilm import Image,ImageDraw,ImageFont,ImageFilter,ink,song,hand,kai
    with open('spring.srt','w',encoding='utf-8-sig') as f:
        for i,(a,b,j,t) in enumerate(lines):
            print(i+1,clock(a)+' --> '+clock(b),t,'',sep='\n',file=f)
    def render(i,t):
        title=i is None
        dim=(1920,1080 if title else 216)
        im=Image.new('RGBA',tuple(x*2 for x in dim))
        d=ImageDraw.Draw(im)
        def glyph(c,x,y,font,size,w=1,color='#fff4dc'):
            f=ImageFont.truetype(str(font),size*2)
            l,a,r,b=d.textbbox((0,0),c,font=f)
            d.text((round(x*2-(l+r)/2),round(y*2-(a+b)/2)),c,font=f,fill=color,stroke_width=w,stroke_fill=color)
        if title:
            for n,c in enumerate(t):
                glyph(c,[325,321,315,327][n],221+n*183,ink,[176,179,181,194][n],1)
            d.rounded_rectangle([239,1371,327,1541],radius=9,fill='#b32918')
            d.rounded_rectangle([244,1376,322,1536],radius=7,outline='#ffdb96',width=2)
            for n,c in enumerate('桃源'):glyph(c,142,709+38*n,kai,36,1)
            for n,c in enumerate('富春山居'):glyph(c,142,446+53*n,song,36,0,'#ffe8b4')
        else:
            spoken=i in (0,-1,-2,14,21,22,18)
            glyph(t,960,84,kai if spoken else hand,56 if spoken else 68,2,'#fffdf0' if spoken else '#fff3d9')
        im=im.resize(dim,Image.Resampling.LANCZOS)
        pic=Image.new('RGBA',dim)
        for r,k in [(13,3.3),(2.7,1.68)]:
            sh=Image.new('RGBA',dim,(13,13,12,0))
            sh.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(r)).point(lambda a:min(242,a*k)))
            pic.alpha_composite(sh)
        pic.alpha_composite(im)
        pic.save('cap'+str(i)+'.png')
    render(None,'溪山有路')
    for a,b,i,t in lines:render(i,t)
