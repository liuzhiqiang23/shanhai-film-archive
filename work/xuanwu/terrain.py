"""Resample elevations in metres to the local Xuanwu coordinate system.
Mapzen via AWS Terrain Tiles. Global GMTED2010 and SRTM courtesy USGS.
https://github.com/tilezen/joerd/blob/master/docs/attribution.md
"""
import numpy as np, requests, io, json
from PIL import Image
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from math import pi
def pix(x,z):
    lon,lat=118.795+x/94320,32.0725-z/110900
    return (lon+180)/360*2**20-.5,(1-np.arcsinh(np.tan(lat*pi/180))/pi)*2**19-.5
x0,z0,dx,cols,rows=1376,-4800,32,289,313
X,Y=pix(x0+np.arange(cols)*dx,z0+np.arange(rows)*dx)
xs=range(int(X.min()/256),int((X.max()+1)/256)+1)
ys=range(int(Y.min()/256),int((Y.max()+1)/256)+1)
def get(tile):
    x,y=tile
    url=f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/12/{x}/{y}.png'
    cache=Path('../terrain-cache')/f'{x}-{y}.png'
    if not cache.is_file():
        cache.parent.mkdir(exist_ok=True)
        r=requests.get(url,timeout=25)
        r.raise_for_status()
        assert r.content[:4]==b'\x89PNG'
        cache.write_bytes(r.content)
    a=np.array(Image.open(cache))[:,:,:3].astype(float)
    assert a.shape==(256,256,3)
    return tile,a[:,:,0]*256+a[:,:,1]+a[:,:,2]/256-32768
with ThreadPoolExecutor(4) as pool:
    maps=dict(pool.map(get,[(x,y) for y in ys for x in xs]))
grid=np.block([[maps[x,y] for x in xs] for y in ys])
X,Y=np.meshgrid(X-xs[0]*256,Y-ys[0]*256)
u,v=np.int32(X),np.int32(Y)
a,b=X-u,Y-v
e=(1-b)*((1-a)*grid[v,u]+a*grid[v,u+1])+b*((1-a)*grid[v+1,u]+a*grid[v+1,u+1])
i,j=np.unravel_index(np.argmax(e),e.shape)
print('height range',e.min(),e.max(),'peak',x0+j*dx,z0+i*dx,'tiles',list(maps))
assert 395<e.max()<520 and 3000<x0+j*dx<8000
Path('data/hills.json').write_text(json.dumps(dict(x0=x0,z0=z0,step=dx,width=cols,height=rows,elevation=e.round().astype(int).ravel().tolist()),separators=(',',':')))