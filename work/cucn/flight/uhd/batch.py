from pathlib import Path
import subprocess as sp,sys
d=Path('temp/uhd')
for _ in range(45):
 todo=[str(i) for i in [3,9,13,16,*range(35)] if not (d/f'full{i}.h264').exists()]
 if not todo:break
 for trial in range(3):
  with (d/'batches.log').open('ab') as f:
   r=sp.run([sys.executable,'-B','flight/uhd/render.py','render',*todo[:4]],stdout=f,stderr=f)
  if r.returncode==0:break
 else:sys.exit(1)
