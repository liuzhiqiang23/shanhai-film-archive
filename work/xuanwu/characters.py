import json,struct,subprocess as sp
from pathlib import Path
def convert(f):
 b=f.read_bytes();n=int.from_bytes(b[12:16],'little')
 m=json.loads(b[20:20+n]);raw=b[28+n:]
 active={'Body','Outfit_original','Skin_original','Hair'}
 m['animations']=[a for a in m['animations'] if a['name'] in ('Walk','Idle','Talk')]
 d={k:v for k,v in m.items() if k not in ('bufferViews','buffers','materials','accessors','images','textures','meshes')}
 for k in ('bufferViews','materials','accessors','images','textures','meshes'):d[k]=[]
 data=bytearray();lut={}
 def append(v):
  dest={'buffer':0,'byteOffset':len(data),'byteLength':len(v)}
  data.extend(v);data.extend(b'\x00'*(-len(data)%4))
  d['bufferViews'].append(dest);return len(d['bufferViews'])-1
 def buf(i):
  v=m['bufferViews'][i];o=v.get('byteOffset',0);return raw[o:o+v['byteLength']]
 def keep(k,i):
  if (k,i) in lut:return lut[k,i]
  a=m[k][i]
  if k=='meshes':
   names=a.get('extras',{}).get('targetNames',[])
   keys=['jawOpen','browInnerUp','mouthClose','mouthFunnel']
   keys.extend(q+side for q in ('eyeBlink','mouthSmile','eyeLookIn','eyeLookOut','eyeLookDown','eyeLookUp','cheekSquint','browOuterUp','mouthStretch') for side in ('Left','Right'))
   wanted=[i for i,n in enumerate(names) if n in keys and a['name']=='Mesh.002']
   if wanted:
    a['weights']=[0]*len(wanted)
    a['extras']['targetNames']=[names[i] for i in wanted]
   else:a.pop('weights',None);a.pop('extras',None)
   for p in a['primitives']:
    if wanted:p['targets']=[{'POSITION':keep('accessors',p['targets'][i]['POSITION'])} for i in wanted]
    else:p.pop('targets',None)
    p['attributes']={u:keep('accessors',v) for u,v in p['attributes'].items() if u not in ['TEXCOORD_1']}
    p['indices']=keep('accessors',p['indices'])
    p['material']=keep('materials',p['material'])
  if k=='materials':
   p=a['pbrMetallicRoughness']
   for dest,field in [(a,'normalTexture'),(p,'metallicRoughnessTexture')]:
    if field in dest:
     q=dest[field]
     q['index']=keep('textures',q['index'])
   if 'baseColorTexture' in p:
    c=p['baseColorTexture'];c['index']=keep('textures',c['index'])
   if a.get('alphaMode')=='BLEND':a.update(alphaMode='MASK',alphaCutoff=.4)
  if k=='textures':
   v=a['extensions']['EXT_texture_webp']
   v['source']=keep('images',v['source'])
  if k=='accessors':
   if 'sparse' in a:
    for name in ('indices','values'):
     q=a['sparse'][name]
     q['bufferView']=append(buf(q['bufferView']))
   if 'bufferView' in a:a['bufferView']=append(buf(a['bufferView']))
  if k=='images':
   size=384 if 'rough' in a['name'] else 768 if 'normal' in a['name'] or 'opacity' in a['name'] else 1024
   if '_head_color' in a['name']:
    a['bufferView']=append(buf(a['bufferView']))
   else:
    r=sp.run(['ffmpeg','-v','error','-i','pipe:0','-vf',f'scale={size}:-2','-frames:v','1','-c:v','libwebp','-quality','86','-f','webp','pipe:1'],input=buf(a['bufferView']),stdout=sp.PIPE,check=True)
    a['bufferView']=append(r.stdout)
  lut[k,i]=len(d[k]);d[k].append(a);return lut[k,i]
 for node in m['nodes']:
  if 'mesh' not in node:continue
  if node['name'] in active:
   node['mesh']=keep('meshes',node['mesh'])
  else:
   del node['mesh'];node.pop('skin',None)
 for sk in m['skins']:sk['inverseBindMatrices']=keep('accessors',sk['inverseBindMatrices'])
 for an in d['animations']:
  a=[];sa=[]
  for ch in an['channels']:
   t=ch['target'];name=m['nodes'][t['node']]['name']
   if t['path']=='weights' or not name.startswith('mixamorig') or t['path']=='scale' or t['path']=='translation' and 'Hips' not in name:continue
   if an['name']=='Talk' and not any(k in name for k in ('Arm','Spine','Shoulder','Hand')):continue
   sam=an['samplers'][ch['sampler']]
   for key in ['input','output']:sam[key]=keep('accessors',sam[key])
   ch['sampler']=len(sa);sa.append(sam);a.append(ch)
  an.update(channels=a,samplers=sa)
 d['buffers']=[dict(byteLength=len(data))]
 d['asset']['copyright']='Microsoft (2020), Rohit Biradar (2026). MIT. See NOTICE.txt'
 j=json.dumps(d,separators=(',',':')).encode();j+=b' '*(-len(j)%4)
 blob=struct.pack('<4sIIII',b'glTF',2,len(j)+len(data)+28,len(j),0x4e4f534a)+j+struct.pack('<II',len(data),0x004e4942)+data
 print(f.name,len(blob))
 Path('actors/'+f.stem.split('_')[0]+'.glb').write_bytes(blob)
Path('actors').mkdir(exist_ok=True)
for f in Path('../avatars').glob('*.glb'):convert(f)
