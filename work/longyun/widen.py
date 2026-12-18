import bpy as b, sys, math
from pathlib import Path
s=b.context.scene;camera=s.camera
def bell(f,c,r):return max(0,math.cos(min(1,abs(f-c)/r)*math.pi*.5))**2
for f in range(288):
 camera.data.lens=46/(1+.22*bell(f,64,33)+.17*bell(f,102,32)+.174*bell(f,125,26))
 camera.data.keyframe_insert('lens',frame=f+1)
s.frame_set(1)
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(Path('Flight.blend').resolve()))
exec(Path('frames.py').read_text(encoding='utf-8-sig').replace("range(288)","range(32,151)").replace("'layers'","'wider'"))
