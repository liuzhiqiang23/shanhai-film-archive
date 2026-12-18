from pathlib import Path
import json,subprocess as sp
import numpy as np,cv2
from typefilm import Image,ImageDraw,ImageFont,song
cv2.setNumThreads(1)
def read(c,i):
    c.set(1,i)
    ok,v=c.read()
    assert ok and int(c.get(1))==i+1
    return Image.fromarray(v[:,:,::-1])
def check(name,frames,width):
    info=json.loads(sp.check_output(['ffprobe','-loglevel','error','-show_entries','stream=codec_name,width,height,start_time,duration,nb_frames,avg_frame_rate,pix_fmt,sample_rate','-of','json',name]))
    v,a=info['streams']
    print(name,v,a,flush=True)
    assert v['codec_name']=='h264' and v['width']==width and v['pix_fmt']=='yuv420p' and int(v['nb_frames'])==frames and v['avg_frame_rate']=='30/1'
    assert a['codec_name']=='aac' and a['sample_rate']=='48000' and abs(float(v['duration'])-float(a['duration']))<.034
    assert float(a['start_time'])==float(v['start_time'])==0.
    sp.run(['ffmpeg','-loglevel','error','-xerror','-threads','5','-i',name,'-f','null','-'],check=True)
    print('full decode ok',name,flush=True)
def clips():
    check('preview.mp4',606,1920)
    check('compare.mp4',342,1920)
    f=cv2.VideoCapture('film1080.mp4')
    before=cv2.VideoCapture('../portrait/HD.mp4')
    proof=Image.new('RGB',(1432,1620),'#102627')
    draw=ImageDraw.Draw(proof)
    for j,v in enumerate([before,f]):
        draw.text((360+712*j,48),['上一版','本次精修'][j],font=ImageFont.truetype(song,42),anchor='mm',fill='#f1e2c2')
        for n,(i,x,y) in enumerate([(491,837,555),(444,1212,764),(2315,982,573),(2352,317,463)]):
            frame=read(v,i)
            shot=frame.crop((x-312,y-167,x+312,y+167))
            proof.paste(shot.resize((700,374),Image.Resampling.LANCZOS),(10+j*712,89+n*382))
    proof.save('hands.jpg',quality=97,subsampling=0)
    contact=Image.new('RGB',(1440,9*240))
    for j,i in enumerate([396,410,428,445,457,478,486,500,510,2200,2211,2222,2223,2236,2247,2281,2288,2296,2300,2308,2315,2320,2328,2335,2347,2350,2359,2363,2365,2370,2376,2380,2388,2400,2412,2424]):
        x,y=(841,496) if i<600 else (620,489) if i<2260 else (964,513) if i<2340 else (929,477)
        contact.paste(read(f,i).crop((x-360,y-227,x+360,y+253)).resize((360,240),Image.Resampling.LANCZOS),((j%4)*360,(j//4)*240))
    contact.save('blink.jpg',quality=95)
    f.release();before.release()
def full():
    check('HD.mp4',4590,1920)
    check('wx.mp4',4590,1280)
    c=cv2.VideoCapture('HD.mp4');d=cv2.VideoCapture('wx.mp4')
    tile=Image.new('RGB',(1600,1125))
    for j,i in enumerate([95,464,618,1772,1870,2214,2294,2353,2877,3280,3455,3644,3760,3827,3880,3963,4051,4136,4222,4491]):
        h=np.array(read(c,i).resize((400,225),Image.Resampling.LANCZOS),dtype=float)
        w=np.array(read(d,i).resize((400,225),Image.Resampling.LANCZOS),dtype=float)
        assert h.std()>13 and np.abs(h-w).mean()<7,(i,h.std(),np.abs(h-w).mean())
        tile.paste(Image.fromarray(w.astype('uint8')),((j%4)*400,(j//4)*225))
    tile.save('whole.jpg',quality=94)
    print('same frames at 20 sample points')
if __name__=='__main__':
    import sys
    (clips if 'clips' in sys.argv else full)()


