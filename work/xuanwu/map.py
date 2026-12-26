"""Preprocess OSM map extract into local metres (X east, Z south)."""
import json, sys, random, re
import xml.etree.ElementTree as ET
from pathlib import Path
sys.path.append('../libs')
from shapely import Polygon, Point, LineString, box, contains_xy, prepare
from shapely.ops import unary_union
from shapely.geometry import mapping
rng=random.Random(663)
osm=ET.parse('../lake.osm').getroot()
nodes={n.get('id'):(round((float(n.get('lon'))-118.795)*94320,1),
                    round((32.0725-float(n.get('lat')))*110900,1)) for n in osm.findall('node')}
ways={w.get('id'):[nodes[p.get('ref')] for p in w.findall('nd')] for w in osm.findall('way')}
rings=[ways[m.get('ref')] for m in osm.find("relation[@id='2138994']").findall('member')]
lake=Polygon(rings[0],rings[1:]).buffer(0)
print('Lake surface m2',round(lake.area))
walls=[]; roads=[]; buildings=[]; parks=[]; bridges=[]
avoid=[]
def tags(w):
    return {t.get('k'):t.get('v') for t in w.findall('tag')}
wall_zone=unary_union([LineString(ways[w.get('id')]).buffer(9) for w in osm.findall('way') if tags(w).get('barrier')=='city_wall'])
for way in osm.findall('way'):
    pts=ways[way.get('id')]
    t=tags(way)
    name=t.get('name','')
    if t.get('barrier')=='city_wall' and name and len(pts)>2:
        walls.append(pts)
        avoid.append(LineString(pts).buffer(7))
    if t.get('building') and len(pts)>3 and pts[0]==pts[-1]:
        poly=Polygon(pts).buffer(0)
        if poly.area<26 or poly.geom_type!='Polygon':continue
        cx,cz=poly.centroid.coords[0]
        if abs(cx)>2100 or abs(cz)>2150 or name in ['紫峰大厦','鸡鸣寺','南京站','玄武门']:continue
        if -552<cx<-225 and 885<cz<1110 or poly.intersects(wall_zone):continue
        if -655<cx<-604 and -306<cz<-260:continue
        if poly.intersection(lake).area>poly.area*.15:continue
        historic=Polygon(rings[0]).contains(poly.centroid)
        h=float((re.findall(r'[\d.]+',t.get('height','')) or [0])[0])
        levels=float((re.findall(r'[\d.]+',t.get('building:levels','')) or [0])[0])
        height=h or levels*3.3 or (rng.choice([4,6,8,12]) if historic else rng.choice([10,16,20,23,34,46,65]))
        if not h and not levels:
            if historic:height=min(height,5)
            if -770<cx<610 and 850<cz<1360:height=min(height,11)
            if -1240<cx<-1090 and abs(cz)<230:height=min(height,8)
        buildings.append([list(poly.simplify(.65).exterior.coords)[:-1],round(height,1),int(historic)])
        avoid.append(poly.buffer(2))
    if 'highway' in t and 'tunnel' not in t and t.get('area')!='yes':
        k=t['highway']
        width={'primary':12,'trunk':12,'secondary':10,'tertiary':8,'motorway':11,'service':5,'residential':6}.get(k,3.4)
        line=LineString(pts).simplify(.48)
        if not line.length or line.length>6000: continue
        if max(abs(v) for v in line.bounds)>3200:continue
        if 'bridge' in t and (line.distance(lake)<4 or '桥' in name and abs(line.centroid.x)<1000) and line.length>=6:
            bridges.append([list(line.coords),max(width,5),name])
        else: roads.append([list(line.coords),width])
        avoid.append(line.buffer(width*.5+1.4,quad_segs=2))
        if name in ['玄武门','玄武路'] or -1120<line.centroid.x<-935 and -100<line.centroid.y<60:print('gate',name,line.bounds)
    if (t.get('leisure')=='park' or t.get('natural') in ('wood','scrub')) and len(pts)>3 and pts[0]==pts[-1]:
        parks.append(Polygon(pts).buffer(0))
print('walls',list(map(len,walls)))
for w in walls:print(w[0],w[-1])
for x in bridges:print(x[2],x[0][0],x[0][-1])
reserves=[(-636,-908,13),(-625,-932,14),(-1188,-12,39),(-410,1000,20),(-1635,1074,55),(-338,-1776,156),(-561,-422,18),(-670,-152,11),(-58,-654,11),(-219,220,14),(-564,-776,18)]
avoid.extend(Point(x,z).buffer(r) for x,z,r in reserves)
islands=unary_union([Polygon(p).buffer(0) for p in rings[1:]])
avoid.append(LineString([(-1242,-4),(-1102,-34)]).buffer(18))
green=unary_union([*parks,islands,lake.buffer(113),box(-1355,485,-604,1115),box(-450,911,634,1234),box(-1540,-1515,-1240,521),box(420,-1400,1260,-591),box(-550,934,-290,1240),box(700,820,1080,1200)]).difference(lake.buffer(2)).difference(unary_union(avoid))
prepare(green)
# Preserve walking connections. Short stretches over water are timber walkways with supports.
from shapely import STRtree
newroads=[]
for pts,w in roads:
    path=LineString(pts)
    if w>4 or path.intersection(lake).length<3:
        newroads.append((pts,w))
        continue
    for over,geom in [(True,path.intersection(lake)),(False,path.difference(lake))]:
        for part in getattr(geom,'geoms',[geom]):
            if part.length<.5:continue
            if over:bridges.append([list(part.coords),3.7,'栈道'])
            else:newroads.append((list(part.coords),w))
roads=newroads
# Trim intersecting footprints to the walkable edge, including service roads.
lanes=[LineString(u).buffer(w*.5+.38,quad_segs=3) for u,w in roads]
idx=STRtree(lanes)
clean=[]
for pts,h,k in buildings:
    b=Polygon(pts).buffer(0)
    x,z=b.centroid.coords[0]
    if abs(x+338)<65 and abs(z+1776)<60 or abs(x+1635)<40 and abs(z-1074)<43:continue
    if b.distance(lake)<.6:b=b.difference(lake.buffer(.6))
    for i in idx.query(b):
        b=b.difference(lanes[i])
    for part in getattr(b,'geoms',[b]):
        if part.area>=23 and not part.interiors:clean.append((list(part.exterior.coords)[:-1],h,k))
buildings=clean
trees=[]
sakura=Polygon(rings[3])
for _ in range(74800):
    x=rng.randrange(-1450,1470);z=rng.randrange(-1760,1270)
    if contains_xy(green,x,z):
        shore=lake.distance(Point(x,z))<13
        kind=2 if contains_xy(sakura,x,z) and rng.random()<.77 else 1 if shore and rng.random()<.49 else rng.choice([0,0,0,3,0,0,1,4,0,3,0,0])
        trees.append([x,z,rng.randint(70,142) if kind!=2 else rng.randint(52,85),kind])
# Densify the two approaches to the flower bridges without covering the path.
for cx,cz,r in [(-658,-295,46),(-706,-324,40),(-637,-513,45),(-609,-566,43),(-634,-915,36)]:
    for _ in range(120):
        x,z=cx+rng.randrange(-r,r),cz+rng.randrange(-r,r)
        if contains_xy(green,x,z) and not any(abs(x-u)<5 and abs(z-v)<5 for u,v,*_ in trees):
            trees.append([x,z,rng.randint(53,83),2 if rng.random()<.82 else 1])
# Keep a clear route through both open archways and the paved forecourt.
trees=[p for p in trees if not (abs(p[0]+1187)<46 and abs(p[1]+15)<25) and not (-644<p[0]<-626 and -944<p[1]<-908)]
print(len(trees),len(buildings),len(roads))
Path('data/park.json').write_text(json.dumps(dict(rings=rings,roads=roads,bridges=bridges,walls=walls,buildings=buildings,trees=trees),ensure_ascii=False,separators=(',',':')),encoding='utf8')
