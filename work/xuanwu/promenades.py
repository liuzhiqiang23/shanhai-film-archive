"""Derive straight walking loops on separated pieces of the mapped paths."""
from pathlib import Path
import json,sys
sys.path.append('../libs')
from shapely import Point,LineString,Polygon
from shapely.ops import unary_union
p=json.loads(Path('data/park.json').read_text('utf8'))
r=p['rings']
lake=Polygon(r[0],r[1:]).buffer(0)
reserved=unary_union([Point(x,z).buffer(w) for x,z,w in [
 (-636,-908,9),(-561,-422,8),(-670,-152,9),(-58,-654,9),(-219,220,9),(-564,-776,17),(-1188,-15,54)]]
 +[Polygon(l).buffer(1) for l,h,k in p['buildings'] if k]+[LineString(l).buffer(8) for l in p['walls']])
used=[LineString(l) for l,w,n in p['bridges'] if len(l)==2]
choices=[]
for bridge in [True,False]:
 for l,w,*name in p['bridges' if bridge else 'roads']:
  if bridge and len(l)==2 or not bridge and w>5:continue
  for a,b in zip(l,l[1:]):
   g=LineString([a,b])
   if g.length<(16 if bridge else 20):continue
   if not bridge and (g.distance(lake)>100 or g.distance(lake)<1.3):continue
   choices.append((bridge,g.length,g,3.7 if bridge else w))
items=[]
for bridge,L,g,w in sorted(choices,key=lambda item:(item[0],item[1]),reverse=True):
 if g.distance(reserved)<2.1:continue
 inset=3.8 if L>=23.5 else 1.8
 if 20<=L<23.5:inset=2.5
 line=LineString([g.interpolate(inset),g.interpolate(L-inset)])
 if line.length<15:continue
 # Allow a shorter separation at the turn into the footbridge.
 gap=1.85 if line.distance(Point(-659,-278))<2 else (3.1 if bridge else 4.5)
 if any(line.distance(v)<gap for v in used):continue
 used.append(line)
 items.append([list(line.coords),w,1.73 if bridge else 1.64+w*.006])
print(len(items),'routes',sum(y==1.73 for l,w,y in items),'on boardwalks')
print('shoreline clearance',min(round(LineString(l).distance(lake),1) for l,w,y in items if y<1.73))
print('paths near new viewpoints',[(l,w) for l,w,y in items if any(LineString(l).distance(Point(*t))<20 for t in [(-600,151),(-659,-278)])])
Path('data/proms.json').write_text(json.dumps(items,separators=(',',':')))
