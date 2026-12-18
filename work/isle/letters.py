from typefilm import *
def write(i):
    f=Image.new('RGBA',(3840,2160))
    d=ImageDraw.Draw(f)
    def glyph(c,x,y,size=80,font=ink,color='#fff6de',w=0):
        face=ImageFont.truetype(str(font),round(size*2))
        l,t,r,b=d.textbbox((0,0),c,font=face)
        d.text((round(x*2-(l+r)*.5),round(y*2-(t+b)*.5)),c,fill=color,font=face,stroke_fill=color,stroke_width=w)
    def seal(x,y):
        x0=2*x;y0=2*y
        d.rounded_rectangle((x0-46,y0-91,x0+46,y0+91),radius=10,fill='#b93020')
        d.rounded_rectangle((x0-40,y0-85,x0+40,y0+85),radius=6,outline='#ffe7af',width=2)
        glyph('杨',x,y-18,38,kai,w=1)
        glyph('慎',x,y+18,38,kai,w=1)
    if i==0:
        for j,c in enumerate('西江月'):
            glyph(c,[383,373,385][j],[280,487,696][j],[216,234,247][j])
        for y,c in zip([549,618,672],'明杨慎'):glyph(c,211,y,43,song,'#ffe2ab',1)
        d.ellipse((415,1162,429,1176),fill='#d1371b')
        seal(211,773)
    elif i==9:
        for j,s in enumerate(poem[7:]):
            for k,c in enumerate(s):glyph(c,411-134*j,188+j*113+105*k,97,ink,w=1)
        seal(270,916)
    else:
        s=poem[i]
        for n,c in enumerate(s):glyph(c,960+(n-(len(s)-1)*.5)*99,905,91,hand,w=2)
        for a in [-1,1]:
            d.polygon([(1920+a*x*2,y*2) for x,y in [(15,973),(15,975),(112,974)]],fill='#d8be87')
        d.polygon([(1920,1934),(1934,1948),(1920,1962),(1906,1948)],fill='#e6492a')
    f=f.resize((1920,1080),Image.Resampling.LANCZOS)
    def shade(radius,ratio):
        s=Image.new('RGBA',f.size,(9,15,14,0))
        s.putalpha(f.getchannel('A').filter(ImageFilter.GaussianBlur(radius)).point(lambda a:min(234,a*ratio)))
        return s
    pic=Image.alpha_composite(Image.alpha_composite(shade(12,2.66),shade(2.84,1.53)),f)
    pic.save('verse%d.png'%i,compress_level=3)
for i in range(10):write(i)
