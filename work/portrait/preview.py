from film import *
from motion import *
import film
fn=film.setup
def stage(t,j):
    if j==0:return fn(t+12.71,2)
    if j==2 and t>=15.3:return fn(t-15.3+40.43,7)
    if j==2:return fn(t-10.5+35.63,6)
    u=(t-5.)/5.5
    z=list(fn(60.19+u*5.24,11))
    x=.85*(t-7.75)
    z[1]=A([x+1.66-2.07*u,1.016+.17*sin(u*3.14),4.56-.116*u]);z[2]=A([x+.27,.899,.0]);z[3]=26.97;z[4]=np.linalg.norm(z[1]-z[2]);z[5]=4.2
    z[9][-1]=('hero',matrix(I,X*x,X*0),'walk',t-5.+.266667)
    return z
film.setup=stage
proc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r','30','-i','pipe:0','-i','short.wav','-vf','vflip,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,fade=in:d=0.28,fade=out:st=18.28:d=0.72','-c:v','libx264','-preset','fast','-crf','16','-threads','4','-c:a','aac','-b:a','192k','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart','inspect.mp4'],stdin=subprocess.PIPE)
for i in range(570):
    t=i/30
    render(t,0 if t<5 else (1 if t<10.5 else 2),images[0])
    proc.stdin.write(images[0].read(components=4))
proc.stdin.close()
assert proc.wait()==0
