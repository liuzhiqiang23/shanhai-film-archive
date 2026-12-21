from pathlib import Path
import json,sys,subprocess as sp
sys.path.insert(0,'flight/neutral')
from music_edit import timeline,titles
d=Path('temp/reel')
timeline.insert(next(k for k,v in enumerate(timeline) if v[0]==265),(261,35,3,'田径场亮灯'))
assert len(timeline)==36
def titles_for_master():
 labels=Path('temp/neutral/labels.ass').read_text('utf-8-sig')
 header=labels.split('Dialogue:')[0]
 lines=[line for line in labels.splitlines() if line.startswith('Dialogue:')][2:]
 top=r"""Dialogue: 1,0:00:00.15,0:00:02.53,Main,,0,0,0,,{\an5\pos(960,165)\fnSTXingkai\fs116\fsp20\1c&H292928&\bord0\shad0\fad(370,460)}云上校园
Dialogue: 1,0:00:00.30,0:00:02.48,Sub,,0,0,0,,{\an5\pos(954,254)\fs25\fsp10\1c&H323F75&\bord0\shad0\fad(300,400)}三维校园航拍
"""
 late='\n'.join(line for line in lines if '0:04:16.' in line).replace('0:04:16.','0:04:21.').replace('0:04:21.00','0:04:24.85').replace('校园夜色','田径场亮灯')
 assert '田径场亮灯' in late
 (d/'labels.ass').write_text(header+top+'\n'.join(lines)+'\n'+late+'\n','utf-8-sig')
 md=';FFMETADATA1\ntitle=云上校园 · 暮光四时\ncomment=三维校园虚拟航拍，周边部分街区为艺术创作。\n'
 for k,(t,i,n,name) in enumerate(timeline):
  stop=timeline[k+1][0] if k+1<len(timeline) else 314
  md+=f'[CHAPTER]\nTIMEBASE=1/1000\nSTART={t*1000}\nEND={stop*1000}\ntitle={name} · {titles[n]}\n'
 (d/'chapters.txt').write_text(md,'utf8')
 Path('film/Campus-Seasons-4K60.txt').write_text('云上校园 · 三维虚拟航拍    /    3840 × 2160    60 fps\n\n'+'\n'.join(f'{t//60:02d}:{t%60:02d}    {name}    ·    {titles[n]}' for t,i,n,name in timeline)+'\n\n部分周边街区为艺术创作。','utf-8-sig')
if __name__=='__main__':
 titles_for_master()
 import assemble as engine
 engine.timeline=timeline
 engine.d=d
 engine.shots=json.loads((d/'shots.json').read_text('utf8'))
 dest=Path('film/Campus-Seasons-4K60.mp4')
 for k in range(len(timeline)):
  if not engine.encode(k):raise FileNotFoundError(timeline[k])
 (d/'list.txt').write_text(''.join('file '+engine.cut(i).name+'\n' for _,i,_,_ in timeline),'ascii')
 sp.run(['ffmpeg','-v','error','-xerror','-y','-f','concat','-safe','0','-i',str(d/'list.txt'),'-i',str(engine.src),'-f','ffmetadata','-i',str(d/'chapters.txt'),'-map','0:v','-map','1:a','-map_chapters','2','-map_metadata','2','-c','copy','-tag:v','hvc1','-movflags','+faststart',str(d/'master.mp4')],check=True)
 m=engine.meta(d/'master.mp4')
 assert int(m['nb_frames'])==18840 and abs(float(m['duration'])-314)<.002,m
 (d/'master.mp4').replace(dest)
 print('done')
