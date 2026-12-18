from portraitmesh import *
from acting import performance
for role in ('hero','child','elder','woman','farmer'):
    data=np.load(role+'.npz')
    rig=Face(role,data['v'],data['i'])
    v=rig.buffer.copy()
    i=rig.i.reshape(-1,3)
    i=i[~(v[i,9]==47).any(axis=1)]
    keep,inv=np.unique(i.ravel(),return_inverse=True)
    tags=v[:,9]
    eye=tags==51
    v[eye,6:9]=np.where(np.linalg.norm(v[eye,10:12],axis=1)[:,None]>.47,A([.605,.563,.505]),A([.15,.091,.049]))
    v[tags==46,6:9]=A([.26,.066,.04])
    shirt=tags==56
    y=v[:,1];z=v[:,2];w=np.clip((y-1.409)/.103,0,1)
    g=(y-1.318)*(.612-.35*w*w*(3-2*w))
    tape=(v[:,0]>.004)&shirt&(y<1.486)&((abs(z+g)<.023)|((y>1.318)&(abs(z-g)<.023)))
    v[tape,6:9]=.55*v[tape,6:9]+.45*A([.98,.896,.72])
    shapes={}
    if role in ['hero','child','elder']:
        for k,p,e,b in [('open',[1,0,0,0],[0]*4,0),('round',[0,1,0,0],[0]*4,0),('smile',[0]*4,[0,0,1,0],0),('brows',[0]*4,[0,0,0,1],0),('blink',[0]*4,[0]*4,1)]:
            shapes[k]=rig.pose(p,e,b)[keep,:3].copy()
        cues=[]
        for t in np.arange(240)/30+73.2:
            _,b,e,p=performance(t,role,np.tile(np.eye(4,dtype='f'),(17,1,1)))
            cues.append([p[0],p[1],e[2],e[3],b])
        shapes['cues']=A(cues)
    np.savez('asset_'+role+'.npz',v=v[keep],i=inv.astype('u4'),**shapes)
s=Path('workshop.py').read_text('utf8')
s=s.replace('v,i=model(role)',"""asset=np.load('asset_'+role+'.npz')
    v,i=asset['v'],asset['i']""")
s=s.replace("    arm=bpy.data.armatures.new", """    if 'cues' in asset:
        me.shape_key_add(name='原形',from_mix=False)
        for q,k in enumerate(['open','round','smile','brows','blink']):
            sk=me.shape_key_add(name=['下颌开合','圆唇','颊肌微笑','提眉','眨眼'][q],from_mix=False)
            sk.slider_min=-1. if q in [1,2,3] else 0.
            sk.data.foreach_set('co',A(asset[k]@conv[:3,:3].T).ravel())
            for fi,val in enumerate(asset['cues'][:,q]):
                sk.value=float(val)
                sk.keyframe_insert(data_path='value',frame=fi+1)
    arm=bpy.data.armatures.new""")
s=s[:s.index('        # Bake evaluated')]+s[s.index('    obj.select_set(False)'):]
s=s.replace("    np.savez(role+'.npz',v=v,i=i)",'').replace("np.savez('skiff.npz',v=v,i=i)",'').replace("craft.blend","cast.blend")
s=s.replace("scene['说明']","scene['面部']='主角三人附五路表情形态键，按对白时间排列。身体动作另作展示。影片眼神和细节着色由专用渲染器完成。'\nscene['说明']")
s=s.replace("nt.nodes.get('Principled BSDF')","next(node for node in nt.nodes if node.type=='BSDF_PRINCIPLED')")
Path('studio.py').write_text(s,'utf8')
