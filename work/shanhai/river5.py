from pathlib import Path
import sys
module=Path('fourth.py').read_text('utf-8-sig').replace("Path('parts4')","Path('parts5')").split("if __name__==")[0]
exec(module)
def valley(x):return np.sin(.25*x+1)*3.5+np.sin(.63*x-.57)*.82
def mesh(n,m):
 idx=np.arange(n*m,dtype='i').reshape(n,m)[:-1,:-1,None]
 return ctx.buffer((idx+np.array([0,1,m,m,1,m+1],'i')).tobytes())
n=1152;m=1080
X,Y=np.meshgrid(np.linspace(-29,29,m,dtype='f'),np.linspace(-3,65,n,dtype='f'))
rng=np.random.default_rng(150)
def terrain(seed):
 return cv.resize(rng.standard_normal((seed,seed),dtype='f'),(m,n),interpolation=cv.INTER_CUBIC)
z0=terrain(8)*.85+terrain(19)*.45+terrain(41)*.18+terrain(79)*.1+terrain(144)*.065+terrain(284)*.038+terrain(652)*.023
bank=abs(X-valley(Y))-(1.15+.24*np.sin(Y*1.1))-.34*z0
wall=.67+.34*np.sin(.83*X+Y*.32)+.25*np.sin(.69*Y-.16*X)+.4*z0
h=bank*.20+np.maximum(bank-.42,0)**.8*np.maximum(.09,wall)
h=h.clip(-.45,18)
h+=np.exp(-((bank-.23)*3.1)**2)*(.07*terrain(280)+.041*terrain(500))
h+=np.maximum(0,h*.15+.12)*(terrain(622)*.09+terrain(971)*.046)
shadow=h.copy()
for i in range(1,176,4):
 shadow=np.maximum(shadow,np.roll(h,(-i,-int(i*.47)),axis=(0,1))-i*.042)
dy,dx=np.gradient(h,.059,.054)
basis=np.stack((X,Y,h,dx,dy,np.exp(-.86*(shadow-h)),z0,bank),axis=-1).astype('f')
vs="""#version 330
in vec3 pos;in vec2 slope;in vec3 detail;
out vec3 p;out vec3 N;out vec3 d;uniform vec3 eye;uniform vec3 look;uniform float time;
void main(){
 p=pos;N=normalize(vec3(-slope,1.));d=detail;
 vec3 z=normalize(look-eye);vec3 x=normalize(cross(z,vec3(0.,0.,1.)));vec3 y=cross(z,x);
 vec3 q=p-eye;float r=dot(q,z);
 gl_Position=vec4(1.24*dot(q,x),-2.918*dot(q,y),1.0003*r-.06,r);
}"""
pg=ctx.program(vertex_shader=vs,fragment_shader=src('river5.frag'))
def vao(p):
 return ctx.vertex_array(pg,[(ctx.buffer(p.tobytes()),'3f 2f 3f','pos','slope','detail')],mesh(*p.shape[:2]))
hills=vao(basis)
water=vao(np.array([[[-60,y,0,0,0,0,0,0],[60,y,0,0,0,0,0,0]]for y in [-8,82]],'f'))
skytex[0].use(0)
screen,quad=prog(sq,'riverpost5.frag')
def draw(k,i):
 t=i/24-k;u=t/(ends[k]-k)
 eye=(float(valley(1+5*u)*.66-.53),.5+5*u,10.2-3.9*u)
 look=(float(valley(11+5*u)*.75+.46),10.+4*u,0.)
 world.use();world.clear(.91,.87,.72,1);ctx.enable(gl.DEPTH_TEST)
 setp(pg,eye=eye,look=look,time=t,ns=0,water=0)
 hills.render()
 setp(pg,water=1)
 water.render();ctx.disable(gl.DEPTH_TEST)
 target.use();tex.use(1)
 setp(screen,land=1,ns=0,time=t,progress=u)
 quad.render(vertices=3)
 return target.read(components=4,alignment=1)
ends[155]=159
if 'test' in sys.argv:
 a=[cv.resize(np.frombuffer(draw(155,155*24+i),'u1').reshape(T,W,4)[:,:,[2,1,0]],(840,357),interpolation=3) for i in [2,46,92]]
 cv.imwrite('river5.jpg',np.vstack(a))
else:encode(155,draw)

