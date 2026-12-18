import bpy,sys,os
from pathlib import Path
from mathutils import Matrix,Vector,Quaternion
sys.path.insert(0,str(Path.cwd()))
from motion import *
from skiff import boat
bpy.ops.wm.read_factory_settings(use_empty=True)
context=bpy.context;scene=context.scene;root=scene.collection
conv=A([[1,0,0,0],[0,0,-1,0],[0,1,0,0],[0,0,0,1]])
def mx(m):return Matrix(conv@m@conv.T)
def vec(p):return Vector(conv[:3,:3]@A(p))
def attach(ob,group):
    group.objects.link(ob)
    return ob
art=bpy.data.materials.new('矿物色 · 绢与木')
art.use_nodes=True
nt=art.node_tree
vcol=nt.nodes.new('ShaderNodeVertexColor');vcol.layer_name='Colors'
nt.links.new(vcol.outputs[0],next(node for node in nt.nodes if node.type=='BSDF_PRINCIPLED').inputs[0])
def triangulate(name,v,i,group):
    mesh=bpy.data.meshes.new(name)
    mesh.from_pydata((v[:,:3]@conv[:3,:3].T).tolist(),[],i.reshape(-1,3).tolist())
    mesh.update()
    colors=v[:,6:9].copy()
    for k,key in [(30,'face'),(31,'people')]:
        z=v[:,9]==k
        if not np.any(z):continue
        im=bpy.data.images.load(os.path.abspath(key+'.png'))
        w,h=im.size
        data=np.empty(w*h*4,'f');im.pixels.foreach_get(data)
        pix=data.reshape(h,w,4)
        u=np.clip((v[z,10]*w).astype(int),0,w-1)
        d=np.clip(((1.-v[z,11])*h).astype(int),0,h-1)
        m=v[z,12:13]
        colors[z]=colors[z]*(1-m)+pix[d,u,:3]*m
        bpy.data.images.remove(im)
    coldata=mesh.color_attributes.new(name='Colors',type='BYTE_COLOR',domain='POINT')
    coldata.data.foreach_set('color_srgb',A(np.column_stack((np.clip(colors,0,1),np.ones(len(v))))).ravel())
    mesh.materials.append(art)
    mesh.polygons.foreach_set("use_smooth",np.ones(len(mesh.polygons),dtype=bool))
    mesh.normals_split_custom_set_from_vertices((v[:,3:6]@conv[:3,:3].T).tolist())
    ob=attach(bpy.data.objects.new(name,mesh),group)
    ob.data.vertices.foreach_get('co',colors.ravel())
    v[:,:3]=colors@conv[:3,:3]
    return ob
def rig(role,name,loc,s,acts):
    asset=np.load('asset_'+role+'.npz')
    v,i=asset['v'],asset['i']
    group=bpy.data.collections.new(name);root.children.link(group)
    me=triangulate(name+' · 衣饰道具',v,i,group)
    if 'cues' in asset:
        me.shape_key_add(name='原形',from_mix=False)
        for q,k in enumerate(['open','round','smile','brows','blink']):
            sk=me.shape_key_add(name=['下颌开合','圆唇','颊肌微笑','提眉','眨眼'][q],from_mix=False)
            sk.slider_min=-1. if q in [1,2,3] else 0.
            sk.data.foreach_set('co',A(asset[k]@conv[:3,:3].T).ravel())
            for fi,val in enumerate(asset['cues'][:,q]):
                sk.value=float(val)
                sk.keyframe_insert(data_path='value',frame=fi+1)
    arm=bpy.data.armatures.new(name+' · 骨架')
    obj=attach(bpy.data.objects.new(name+' · 动作',arm),group)
    context.view_layer.objects.active=obj;obj.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT')
    pars=[-1,0,1,0,3,4,1,6,7,0,9,10,1,12,13,-1,15]
    for j,label in enumerate(bone):
        z=arm.edit_bones.new(label)
        z.head=vec(J[j])
        z.tail=vec(J[j+1] if j in (3,4,6,7,9,10,12,13) else J[j]+(X*.165 if j in (5,11) else U*(.622 if j==1 else .121)))
        if pars[j]>=0:z.parent=arm.edit_bones[bone[pars[j]]]
    bpy.ops.object.mode_set(mode='OBJECT')
    obj.show_in_front=False;obj.display_type='WIRE'
    arm.display_type='STICK'
    obj.hide_render=True
    for j,label in enumerate(bone):
        groupV=me.vertex_groups.new(name=label)
        weights=np.rint(60*((v[:,13]==j)*(1.-v[:,15])+(v[:,14]==j)*v[:,15])).astype('i')
        for k in np.unique(weights):
            if k>0:groupV.add(np.where(weights==k)[0].tolist(),float(k/60),'REPLACE')
    deform=me.modifiers.new('骨骼蒙皮','ARMATURE');deform.object=obj
    for ob in (obj,me):ob.location=vec(loc);ob.scale=(s,s,s)
    rests=[arm.bones[b].matrix_local.copy() for b in bone]
    inv=[r.inverted() for r in rests]
    B=[obj.pose.bones[b] for b in bone]
    obj['animation']=','.join(acts)
    print(role,len(v),len(i)//3,flush=True)

    for act in acts:
        if obj.animation_data:obj.animation_data.action=None
        prev=[None]*17
        for f in range(0,241,1):
            T=pose(role,act,f/30)
            T=[mx(m)@r for m,r in zip(T,rests)]
            for j,b in enumerate(B):
                p=pars[j]
                mat=inv[j]@(T[j] if p<0 else rests[p]@T[p].inverted()@T[j])
                pos,q,scale=mat.decompose()
                if prev[j]!=None and prev[j].dot(q)<0:q.negate()
                prev[j]=q.copy()
                for key,value in [('location',pos),('rotation_quaternion',q),('scale',scale)]:
                    setattr(b,key,value)
                    b.keyframe_insert(data_path=key,frame=f+1,group=bone[j])
        action=obj.animation_data.action
        action.name=name+' · '+act
        action.use_fake_user=True
    obj.select_set(False)
    scene.frame_set(1)
scene.render.fps=30;scene.frame_start=1;scene.frame_end=240
rig('hero','01 渔人',[.884,.242,0],1,['walk','rest','bow','gaze','row'])
rig('child','02 纸风车',[-1.69,0,-2.71],.676,['run'])
rig('elder','03 杖藜翁',[.034,0,-2.71],.95,['greet'])
rig('woman','04 采桑人',[1.4,0,-2.71],.936,['carry'])
rig('farmer','05 农人',[-3.27,0,-2.71],.97,['tend'])
v,i=boat()
sk=triangulate('06 乌篷船',v,i,root)

def point(o,p,t):
    o.location=vec(p);o.rotation_euler=(vec(t)-vec(p)).to_track_quat('-Z','Y').to_euler()
cam=attach(bpy.data.objects.new('镜头',bpy.data.cameras.new('镜头')),root)
cam.data.lens=45;point(cam,(3.93,3.64,8.5),(0,1,-.77));scene.camera=cam
light=bpy.data.lights.new('日光','SUN');light.energy=2.4;light.angle=.34
point(attach(bpy.data.objects.new('日光',light),root),(4,6,4),(0,0,0))
scene.world=bpy.data.worlds.new('天光');scene.world.color=(.45,.45,.45)
scene.frame_set(17)
for s in bpy.data.screens:
    for a in s.areas:
        if a.type=='VIEW_3D':
            space=a.spaces.active;space.overlay.show_overlays=False
            space.shading.type='SOLID';space.shading.color_type='VERTEX'
            space.shading.show_cavity=True;space.shading.cavity_type='BOTH'
            space.region_3d.view_rotation=cam.rotation_euler.to_quaternion()
            space.region_3d.view_location=vec([0,1,-.79]);space.region_3d.view_distance=7.
scene.render.resolution_x=1600;scene.render.resolution_y=900
scene['面部']='主角三人附五路表情形态键，按对白时间排列。身体动作另作展示。影片眼神和细节着色由专用渲染器完成。'
scene['说明']='溪山有路 · 人物与舟 / 播放 1–240 帧 / 在动作编辑器切换渔人动作。'
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('cast.blend'),compress=True)


