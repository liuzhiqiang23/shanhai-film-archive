"""Bake CC0 Poly Haven tree LODs and pack textured near-field shrubs.
Run in the project folder. Dependencies: moderngl, numpy, Pillow.
Original glTF, .bin and textures are cached outside the published folder.
"""
import sys,json,math,struct,subprocess
from pathlib import Path
sys.path.insert(0,'../plantlibs')
import numpy as np
from PIL import Image
import moderngl as gl
root=Path('../botany')
dest=Path('maps')
def read(name):
    d=json.loads((root/(name+'_1k.gltf')).read_bytes())
    data=(root/(name+'.bin')).read_bytes()
    def array(i):
        a=d['accessors'][i]
        v=d['bufferViews'][a['bufferView']]
        n={'SCALAR':1,'VEC3':3,'VEC2':2}[a['type']]
        return np.frombuffer(data,{5126:'<f4',5125:'<u4',5123:'<u2'}[a['componentType']],a['count']*n,offset=v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,n)
    for j,m in enumerate(d['meshes']):
        for p in m['primitives']:
            a=p['attributes']
            mat=d['materials'][p['material']]
            k=mat['pbrMetallicRoughness']['baseColorTexture']
            uv=array(a['TEXCOORD_'+str(k.get('texCoord',0))]).copy()
            trans=k.get('extensions',{}).get('KHR_texture_transform')
            if trans:uv=uv*trans['scale']+trans['offset']
            yield j,mat['name'],array(a['POSITION']),array(a['NORMAL']),uv,array(p['indices']).ravel()
def shrub(name):
    # Preserve the original indexed UV layout; quantize by local bounds.
    out=bytearray()
    for j,_,p,n,uv,ix in read(name):
        if j>1:break
        lo,hi=p.min(axis=0),p.max(axis=0)
        h=float(hi[1]-lo[1])
        p=(p-[(hi[0]+lo[0])/2,lo[1],(hi[2]+lo[2])/2])/h
        out.extend(struct.pack('<II',len(p),len(ix)))
        out.extend(np.rint(np.column_stack((p*8192,n*32767,uv*16384))).astype('<i2').tobytes())
        out.extend(ix.astype('<u2').tobytes())
    (dest/(name+'.bin')).write_bytes(out)
    subprocess.run(['ffmpeg','-v','error','-y','-i',str(root/(name+'_diff_1k.jpg')),'-i',str(root/(name+'_alpha_1k.jpg')),'-filter_complex','[0:v]format=rgb24[a];[1:v]format=gray[b];[a][b]alphamerge,scale=768:768','-quality','84',str(dest/(name+'.webp'))],check=True)
def unit(a):
    return a/np.linalg.norm(a)
def view(ray,o,s):
    w=unit(np.array(ray))
    u=unit(np.cross([0,1,0],w))
    v=np.cross(w,u)
    R=np.array([u,v,-w])*2/s
    return np.vstack([np.column_stack((R,-R@o)),[0,0,0,1]]).T.astype('f4').tobytes()
def bake():
    ctx=gl.create_standalone_context()
    ctx.enable(gl.DEPTH_TEST)
    vs="""#version 330
    uniform mat4 vp,sun;
    in vec3 pos,norm;in vec2 uv;
    out vec3 N,light;out vec2 st;out vec3 w;
    void main(){
     gl_Position=vp*vec4(pos,1);N=norm;st=uv;w=pos;
     light=(sun*vec4(pos,1)).xyz*.5+.5;
    }"""
    fs="""#version 330
    uniform sampler2D pigment,mask;
    uniform sampler2DShadow depthTex;
    uniform int passId,green;
    uniform vec3 mid;
    uniform float height;
    in vec3 N,light,w;in vec2 st;
    out vec4 color;
    void main(){
     if(green==1&&texture(mask,st).r<.44)discard;
     if(passId==2 && (green!=1||length((w-mid)/height*vec3(.93,1.07,.96))>.306))discard;
     if(passId==0){color=vec4(1);return;}
     vec3 n=normalize(N);float sun=0.;
     for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++)
        sun+=texture(depthTex,light+vec3(float(i)*.00047,float(j)*.00047,-.0013))/9.;
     float top=clamp(w.y/height,0.,1.);
     float canopy=clamp(length((w-mid)*vec3(1.,.86,1.))/height*1.78,0.,1.);
     vec3 c=texture(pigment,st).rgb;
     if(green==1){
      float d=dot(c,vec3(.31,.57,.12));
      vec3 tint=mix(vec3(.63,.89,.58),vec3(1.1,1.21,.59),top*.49+sun*.51);
      c=mix(c,d*tint,.73);
      c*=.61+.32*top+.33*canopy+.15*n.y+.41*sun;
      c*=vec3(.97,1.13,.94);
     }else c*=.54+.42*sun+.18*top;
     color=vec4(c,1.);
    }"""
    prog=ctx.program(vertex_shader=vs,fragment_shader=fs)
    for k,i in [('pigment',0),('mask',1),('depthTex',2)]:prog[k]=i
    shadow=ctx.depth_texture((2048,2048))
    shadow.compare_func='<='
    depth=ctx.framebuffer(depth_attachment=shadow)
    N=512
    target=ctx.simple_framebuffer((N*3,N*4),components=4,samples=4)
    resolved=ctx.simple_framebuffer((N*3,N*4),components=4)
    target.use();target.clear(0,0,0,0,depth=1.)
    def tex(key,alpha=False):
        f=root/(key+('_alpha' if alpha else '_diff')+'_1k.jpg')
        im=Image.open(f).convert('L' if alpha else 'RGB')
        t=ctx.texture(im.size,1 if alpha else 3,im.tobytes())
        t.build_mipmaps()
        return t
    for j,name in enumerate(['island_tree_01','island_tree_02','tree_small_02']):
        print('Baking',name,flush=True)
        parts=[]
        for _,key,p,n,uv,ix in read(name):
            leaf='leaves'in key
            if leaf:
                center=(p.min(axis=0)+p.max(axis=0))*.5
                h=p[:,1].max()
                extent=p.max(axis=0)-p.min(axis=0)
                size=max(h,extent[0],extent[2])*1.045
            if key=='tree_small_02_branches':key='tree_small_02_branch'
            if key=='tree_small_02_trunk':key='tree_small_02'
            vb=ctx.buffer(np.column_stack((p,n,uv)).astype('f4').tobytes())
            ib=ctx.buffer(ix.astype('u4').tobytes())
            vao=ctx.vertex_array(prog,[(vb,'3f 3f 2f','pos','norm','uv')],ib)
            parts.append((vao,tex(key),tex(key,True) if leaf else None,vb,ib))
        def draw():
            for vao,t,a,*_ in parts:
                t.use(0)
                if a:a.use(1)
                prog['green']=int(a is not None)
                vao.render()
        sun=view([.38,1,.44],center,h*2.1)
        prog['mid']=tuple(center);prog['height']=float(h)
        prog['sun'].write(sun);prog['vp'].write(sun)
        prog['passId']=0
        depth.use();depth.clear(depth=1.)
        draw()
        target.use()
        shadow.use(2)
        prog['passId']=1
        for i,ray in enumerate([[.01,0,1],[1,0,.01],[.001,1,.015],[.48,.21,1]]):
            target.viewport=(N*j,N*(3-i),N,N)
            origin=center.copy()
            if i<2:origin[1]=size*.499
            frame=size
            if i==3:
                origin[1]=h*.764
                origin[0]+=h*.041
                frame=h*.705
                prog['mid']=tuple(origin);prog['passId']=2
            prog['vp'].write(view(ray,origin,frame))
            draw()
        for part in parts:
            for obj in part:
                if obj is not None:obj.release()
    ctx.copy_framebuffer(resolved,target)
    img=Image.frombytes('RGBA',resolved.size,resolved.read(components=4),'raw','RGBA',0,-1)
    img.save(dest/'canopies.webp',quality=88,method=5)
if __name__=='__main__':
    for tree in ['shrub_02','shrub_03']:shrub(tree)
    bake()
