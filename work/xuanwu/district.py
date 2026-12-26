"""Fill the unmapped blocks west of the wall without changing surveyed outlines."""
import json, random, math, sys
from pathlib import Path
sys.path.append('../libs')
from shapely import Polygon, Point, STRtree, LineString

park=json.loads(Path('data/park.json').read_bytes())
obstacles=[LineString(line).buffer(w/2+2.0) for line,w in park['roads']]
obstacles.extend(Polygon(poly).buffer(4.) for poly,h,k in park['buildings'])
obstacles.extend(LineString(line).buffer(32.) for line in park['walls'])
obstacles.extend([Polygon(park['rings'][0]).buffer(18),Point(-1635,1074).buffer(107)])
idx=STRtree(obstacles)
rng=random.Random(8502)
blocks=[]
out=[]
for j in range(-16,20):
 for i in range(-11,13):
    angle=.10 if i<0 else -.04
    a,b=math.cos(angle),math.sin(angle)
    z=400+34*j*a+61*i*b
    x=-1795+61*i*a-34*j*b
    if not(-2173<x<-1370 and -19<z<960) or rng.random()<.21: continue
    tall=rng.random()<.11 and x < -1640
    w=rng.uniform(13,18) if tall else rng.uniform(15,25)
    d=rng.uniform(8,12) if tall else rng.uniform(5,9)
    q=[[round(x+u*a-v*b,1),round(z+u*b+v*a,1)] for u,v in [(-w,-d),(w,-d),(w,d),(-w,d)]]
    footprint=Polygon(q)
    if len(idx.query(footprint,predicate='intersects')) or any(f.intersects(footprint) for f in blocks):continue
    blocks.append(footprint)
    floors=rng.randrange(14,27) if tall else rng.choice([4,5,6,6,7,7,8,9])
    out.append([q,round(floors*3.2,1)])
print('Inferred blocks clear of mapped roads, wall, water and buildings:',len(out))
Path('data/district.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
