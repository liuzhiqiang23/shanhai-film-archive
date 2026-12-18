import film,feature,movie,sys,subprocess,math
from film import A,np
old=film.setup
def track(t,j):
    tag,cam,aim,fov,F,ap,sz,center,kw,cast,pan=old(t,11)
    x=cast[-1][1][0,3]
    u=(t-60.30)/5
    angle=.61*(1-u)**2-.08*u
    cam=A([x+4.69*math.sin(angle),1.12-.17*u,4.69*math.cos(angle)])
    aim=A([x+.19,.895,0])
    return tag,cam,aim,26.6,float(np.linalg.norm(cam-aim)),ap,sz,center,kw,cast,pan
film.setup=track
movie.diss=[0.001]*len(movie.diss)
movie.lines=[]
movie.frame(60.30)
out=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','1920x1080','-r','30','-i','-','-vf','vflip,scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:v','libx264','-crf','15','-preset','fast','-movflags','+faststart','../../outputs/Code-Walk-5s.mp4'],stdin=subprocess.PIPE)
for i in range(150):
    out.stdin.write(feature.shot(1809+i).read(components=4))
out.stdin.close()
assert out.wait()==0
