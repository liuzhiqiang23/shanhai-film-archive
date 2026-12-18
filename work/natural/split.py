from pathlib import Path
from typefilm import Image,ImageDraw,ImageFont,song,kai,ink
import subprocess as sp
import numpy as np,cv2
cv2.setNumThreads(2)
a=cv2.VideoCapture('../portrait/HD.mp4')
b=cv2.VideoCapture('film1080.mp4')
assert a.isOpened() and b.isOpened()
cuts=[(385,519,846,445,'江上 · 抬眼'),(2197,2255,625,463,'童声 · 招呼'),(2278,2340,949,447,'渔人 · 问路'),(2345,2433,929,422,'老者 · 回应')]
def layer(label):
    img=Image.new('RGB',(1920,1080),'#102627')
    d=ImageDraw.Draw(img)
    for x,txt in [(482,'上一版'),(1438,'本次精修')]:
        d.text((x,58),txt,font=ImageFont.truetype(song,49),fill='#f1e2c2',anchor='mm')
        d.line((x-260,58,x-147,58),fill='#857356',width=2)
        d.line((x+147,58,x+260,58),fill='#857356',width=2)
    d.text((960,1010),label,font=ImageFont.truetype(kai,48),anchor='mm',fill='#efdfbf')
    return np.array(img)[:,:,::-1].copy()
audio=''
for j,(start,end,*_) in enumerate(cuts):
    audio+=f'[1:a]atrim=start_sample={start*1600}:end_sample={end*1600},asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st={(end-start)/30-.065:.5f}:d=0.065[a{j}];'
audio+='[a0][a1][a2][a3]concat=n=4:v=0:a=1[voice]'
p=sp.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-s','1920x1080','-pix_fmt','bgr24','-r','30','-i','pipe:0','-i','soundplus.wav','-filter_complex',audio,'-map','0:v','-map','[voice]','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:v','libx264','-crf','15','-preset','fast','-threads','6','-c:a','aac','-b:a','192k','-movflags','+faststart','compare.mp4'],stdin=sp.PIPE)
proof=[]
for j,(start,end,cx,cy,txt) in enumerate(cuts):
    base=layer(txt)
    for video in (a,b):video.set(1,start)
    for i in range(start,end):
        for x,video in ((17,a),(973,b)):
            ok,f=video.read()
            assert ok and round(video.get(1))==i+1
            base[109:937,x:x+930]=f[cy-414:cy+414,cx-465:cx+465]
        if i in (470,2229,2283,2352):
            proof.append(np.hstack([base[237:891,x+95:x+835] for x in (17,973)]))
        p.stdin.write(base.tobytes())
p.stdin.close()
assert p.wait()==0 and len(proof)==4
out=Image.new('RGB',(1504,2744),'#102627')
d=ImageDraw.Draw(out)
for x,label in [(377,'上一版'),(1127,'本次精修')]:
    d.text((x,46),label,font=ImageFont.truetype(song,43),fill='#f1e2c2',anchor='mm')
for j,img in enumerate(proof):
    for k,x in enumerate((8,756)):
        out.paste(Image.fromarray(img[:,k*740:k*740+740,::-1]),(x,94+662*j))
out.save('match.jpg',quality=96,subsampling=0)
print('Comparison done',sum(b-a for a,b,*_ in cuts))
