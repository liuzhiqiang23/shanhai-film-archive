import film as f
import process
from film import *
from cut import easy
from typefilm import ink,kai,song,ImageDraw,ImageFont,ImageFilter
# Use a separate render pass for the model view.
clay="""
    if(studio>0.){
        vec3 lDir=normalize(vec3(-.37,.75,.55));
        float key=.22+.49*max(0.,dot(n,lDir))+.17*n.y;
        vec3 bis=normalize(V+lDir);
        float rim=pow(1.-abs(dot(n,V)),2.6);
        vec3 chalk=vec3(.746,.628,.493)*(.21+key)*(.42+.58*sh);
        chalk+=vec3(.084,.126,.149)*(.64+.45*n.y)+.12*pow(max(0.,dot(n,bis)),13.);
        chalk+=rim*vec3(.23,.298,.309);
        if(anim==0)chalk*=.65;
        if(k==35)chalk*=.63;
        if(k==30||k==31)chalk*=.27+1.02*dot(c,vec3(.3333));
        if(k==34)chalk*=.58+.45*c.x;
        if(k==32||k==36||k==56)chalk*=.76;
        if(studio==2.)chalk=mix(chalk,vec3(.04,.096,.103),.62);
        color=chalk;
    }
"""
vsrc='uniform float studio;\n'+file('vertex').replace('gl_Position=vp*vec4(q,1.);return;', 'gl_Position=vp*vec4(q,1.);if(studio==2.)gl_Position.z-=.000012;return;')
f.world=ctx.program(vertex_shader='#version 330\n'+vsrc,fragment_shader='#version 330\nuniform float studio;\n'+file('common')+file('material').replace('frag=vec4(color,z);',clay+'frag=vec4(color,z);'))
uni(f.world,noiseTex=0,shadowTex=1,scroll=4,faceTex=5,peopleTex=6)
back="""
    if(studio>.5){
        vec2 pos=vec2(uv.x-.54,uv.y-.52);
        float w=exp(-dot(pos,pos)*3.)*.176;
        float q=fbm(uv*.142);
        vec3 ink=vec3(.033,.058,.071)*(1.+q*.25)+w*vec3(.36,.59,.63);
        if(ray.y<-.0001 && fullBoat>.5){
            float d=-eye.y/ray.y;
            vec3 p=eye+ray*d-boat;
            float ao=exp(-.146*p.x*p.x-1.33*p.z*p.z);
            float shine=exp(-.062*p.x*p.x-.22*p.z*p.z);
            ink+=vec3(.038,.061,.068)*shine;
            ink*=1.-.85*ao;
        }
        frag=vec4(ink,170.);return;
    }
"""
f.sky=ctx.program(vertex_shader='#version 330\n'+file('fs'),fragment_shader='#version 330\nuniform float studio,fullBoat;\n'+file('common')+file('sky').replace('    float hr=.5',back+'    float hr=.5'))
f.skyvao=quad(f.sky)
uni(f.sky,rangeTex=8,noiseTex=0,shadowTex=1,reflected=2)
import inspect
code=inspect.getsource(f.render).replace('        objects(world,0)','''        objects(world,0)
        if kw.get('fullBoat',0) and kw.get('studio',0):
            ctx.wireframe=True
            uni(world,studio=2.)
            objects(world,0)
            ctx.wireframe=False''')
code=code.replace('vao[dep].render()',"""if 'limit' in kw:vao[dep].render(vertices=kw['limit'])
            else:vao[dep].render()""")
exec(code,vars(f))
cutpoints=[0,4.6,8.3,12.1,15.27,17.91,20.57,24.]
dur=[0,.27,.23,.67,.65,.78,.9,0]
shots=[1,2,4,9,15,18,21]
def stage(t,j):
    global is_clay
    if t<0:return process.prefix(t,list(setup(8.,1)))
    u=(t-cutpoints[j])/(cutpoints[j+1]-cutpoints[j])
    h=t-cutpoints[j]
    base=[7.31+4.86*u,13.2+3.38*u,25.72+3.33*u,48.6+4.21*u,81.92+3.26*u,96.51+2.77*u,112.86+5.37*u][j]
    z=list(setup(base,shots[j]))
    kw=z[8]
    boat=kw['boat']
    kw.update(studio=float(is_clay),fullBoat=float(j==0))
    if j==0:
        theta=-.93+1.33*u
        d=8.47-.86*u
        z[1]=boat+A([d*sin(theta),3.61-2.39*u,d*cos(theta)])
        z[2]=boat+A([-.41+.76*u,.948,.01])
        z[3]=26.6;z[4]=np.linalg.norm(z[1]-z[2]);z[5]=1.64
        kw['pan']=(.19+.265*u,.831,.69,1.12)
        z[10]=0
    if j==1:
        theta=1.37-.99*u
        z[1]=boat+A([.94+1.37*cos(theta),1.939-.21*u,1.37*sin(theta)])
        z[2]=boat+A([1.052,1.767,.031])
        z[3]=26.5;z[4]=np.linalg.norm(z[1]-z[2]);z[5]=8.63
    if j==2:
        z[1]=boat+A([-4.43+.81*u,2.35-.66*u,5.13+.65*u])
        z[2]=boat+A([.46,1.17,.0])
        z[3]=33.1;z[4]=np.linalg.norm(z[1]-z[2]);z[5]=2.4
    if j==3:
        z[1]=A([-4.231+3.35*u,1.64+2.81*u,4.1-2.64*u])
        z[2]=A([.35,1.7,-5.98]);z[4]=np.linalg.norm(z[1]-z[2])
        kw['pan']=(.479+.048*u,.495,.682+.025*u,.956+.028*u)
    if j==6:
        z[1]=boat+A([-5.88,2.49+1.12*u,11.51+6.44*u])
        z[2]=boat+A([-.25,2.74+1.69*u,.16])
        z[4]=np.linalg.norm(z[1]-z[2])
        kw['pan']=(.551+.016*u,.795,.779+.05*u,1.247+.094*u)
    if is_clay:
        if j in [0,1]:z[9]=z[9][1:]
        kw['sun']=norm(A([-.28,.8,.62]));kw['weather']=1.
    return z
f.setup=stage
def lettering(txt,stamp):
    img=Image.new('RGBA',(1920,1080));d=ImageDraw.Draw(img)
    def char(c,x,y,font,sz,color):
        ff=ImageFont.truetype(str(font),sz)
        l,a,r,b=d.textbbox((0,0),c,ff)
        d.text((x-(l+r)/2,y-(a+b)/2),c,font=ff,fill=color)
    for i,c in enumerate(txt):char(c,173,232+129*i,ink,132,'#fff0ce')
    y=252+129*len(txt)
    d.rounded_rectangle((144,y-55,200,y+55),6,fill='#ad3122')
    d.rounded_rectangle((147,y-52,197,y+52),4,outline='#ffe2aa',width=2)
    for i,c in enumerate(stamp):char(c,172,y-24+48*i,kai,42,'#fff4dc')
    base=Image.new('RGBA',img.size,(9,22,24,0))
    base.putalpha(img.getchannel('A').filter(ImageFilter.GaussianBlur(9)).point(lambda a:min(255,a*2.45)))
    base.alpha_composite(img)
    return tex(np.asarray(base))
titles=[lettering('造境','花絮'),lettering('溪山有路','终篇')]
shader=prog('fs','epimix');mixquad=quad(shader)
uni(shader,pic=9,raw=10,noiseTex=0,words=11)
rigtex=ctx.texture((1920,1080),4)
uni(shader,rig=12)
def layer(t,j,fb):
    global is_clay
    is_clay=False
    f.render(t,j,images[0])
    u=(t-cutpoints[j])/(cutpoints[j+1]-cutpoints[j])
    h=t-cutpoints[j]
    x=easy(.26,.81,u) if j<=2 else 1.
    if t<0:x=1.
    if x<1.:
        is_clay=True
        f.render(t,j,images[1])
    images[0].color_attachments[0].use(9);images[1].color_attachments[0].use(10)
    titles[int(j==6)].use(11)
    title=easy(20.97,22.04,t)
    rig=0.
    if t<0:
        process.label(int(t>=-4.5)).use(11)
        title=1.
        if t>=-4.5:
            rigtex.write(process.pose_overlay(stage(t,j),t).tobytes())
            rig=easy(-4.45,-3.77,t)*(1-easy(-1.41,-.34,t))
    elif j in [0,1,2]:
        process.label(j+2).use(11)
        title=easy(.1,.57,h)*(1-easy(1.4,2.28,h))
    rigtex.use(12)
    uni(shader,rigAmount=rig)
    fb.use()
    uni(shader,title=title,t=t,x=x,line=float(j==1))
    mixquad.render(vertices=3)
layers=[fbo(W,H),fbo(W,H)]
finish=prog('fs','epicut');vf=quad(finish)
uni(finish,pic=9,other=10)
def frame(t):
    if t<0:
        layer(t,0,layers[0])
        layers[0].color_attachments[0].use(9);layers[1].color_attachments[0].use(10)
        out.use();uni(finish,w=0.,fade=easy(-9,-8.53,t)*easy(0,.26,abs(t+4.5))*easy(0,.31,-t))
        vf.render(vertices=3);return
    idx=bisect_right(cutpoints,t)-1
    if idx and t-cutpoints[idx]<.5*dur[idx]:idx-=1
    layer(t,idx,layers[0])
    w=0
    if idx<6:
        w=easy(-.5*dur[idx+1],.5*dur[idx+1],t-cutpoints[idx+1])
        if w>0:layer(t,idx+1,layers[1])
    layers[0].color_attachments[0].use(9);layers[1].color_attachments[0].use(10)
    out.use();uni(finish,w=w,fade=easy(0,.62,t)*easy(0,1.13,24.-t))
    vf.render(vertices=3)
if __name__=='__main__':
    if 'encode' in sys.argv:
        options=['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','1920x1080','-r','30','-i','pipe:0','-vf','vflip,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:v','libx264','-crf','15.5','-preset','medium','-threads','7','-profile:v','high','-level','4.2','-g','60','-maxrate','24M','-bufsize','42M','-x264-params','aq-mode=3:deblock=-1,-1','-an','tail.mp4']
        p=subprocess.Popen(options,stdin=subprocess.PIPE)
        for i in range(-270,720):
            frame(i/30)
            p.stdin.write(out.read(components=4))
            if i%90==0:print(i,flush=True)
        p.stdin.close();assert p.wait()==0
    else:
        for v in sys.argv[1:]:
            if v=='fast':continue
            frame(float(v));save(out,'e'+v+'.jpg')

