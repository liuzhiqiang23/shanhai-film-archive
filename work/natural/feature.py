import movie
from movie import *
cv2.setNumThreads(2)
# Integrate independent scene samples within a 150 degree shutter in motion shots.
resolve=ctx.program(vertex_shader='#version 330\n'+file('fs'),fragment_shader='''#version 330
in vec2 uv;
uniform sampler2D earlier,later;
out vec4 color;
void main(){
    vec3 a=texture(earlier,uv).rgb,b=texture(later,uv).rgb;
    color=vec4(sqrt(.5*(a*a+b*b)),1.);
}''')
uni(resolve,earlier=14,later=15)
other=fbo(W,H)
merged=fbo(W,H)
rs=quad(resolve)
def shot(i):
    sec=i/30
    moving=(210<=i<293 or 380<=i<524 or 530<=i<1040 or 1070<=i<1322 or 1610<=i<2440 or 2595<=i<2990 or 3020<=i<3190)
    if moving and i not in [1804,1969,2194,2257,2277,2342]:
        movie.frame(sec-.00374)
        ctx.copy_framebuffer(other,out)
        movie.frame(sec+.00374)
        merged.use()
        other.color_attachments[0].use(14);out.color_attachments[0].use(15)
        rs.render(vertices=3)
        return merged
    movie.frame(sec)
    return out
if __name__=='__main__':
    begin=time.monotonic()
    lo=int(sys.argv[1]);hi=int(sys.argv[2])
    dest=sys.argv[3]
    proc=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-nostats','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r','30','-i','pipe:0','-vf','vflip,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:v','libx264','-crf','15.5','-preset','medium','-threads','7','-profile:v','high','-level','4.2','-g','60','-maxrate','24M','-bufsize','42M','-x264-params','aq-mode=3:deblock=-1,-1','-an',dest],stdin=subprocess.PIPE,bufsize=0)
    for i in range(lo,hi):
        fb=shot(i)
        if i in [95,241,338,466,620,821,991,1105,1244,1382,1500,1650,1780,1870,2023,2220,2294,2365,2475,2685,2822,2930,3091,3281,3485]:save(fb,'still%d.jpg'%i)
        proc.stdin.write(fb.read(components=4))
        if (i-lo)%90==0:print(i,round(time.monotonic()-begin,2),flush=True)
    proc.stdin.close()
    assert proc.wait()==0
    print('completed',hi-lo,'frames',time.monotonic()-begin,flush=True)
