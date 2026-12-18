from pathlib import Path
import subprocess as sp,sys
def read(n):return Path(n).read_text('utf-8-sig')
def rev(n):
 return read(n).replace('Shanhai-V4-','Shanhai-V5-').replace('story4.','story5.').replace('mp4story.log','mp5story.log').replace('cue4e.txt','cue5.txt')
cue=read('cue4e.txt').replace('119.000 121.944 林远|我爸去世了。我来替他交班。','119.000 120.230 林远|我爸去世了。\n120.570 122.245 林远|我来替他交班。')
Path('cue5.txt').write_text(cue,'utf-8')
def tc(x):
 x=round(float(x)*1000)
 return f'00:{x//60000:02}:{x//1000%60:02},{x%1000:03}'
out=[]
for i,l in enumerate(cue.splitlines()):
 a,b,r=l.split(' ',2);n,w=r.split('|')
 out.append(f'{i+1}\n{tc(a)} --> {tc(b)}\n【{n}】{w}\n\n')
Path('../../outputs/Shanhai-V5-Story.srt').write_text(''.join(out),'utf-8-sig')
j=rev('join4.py').replace("'parts4','retake4'","'parts4','retake4','parts5'").replace("cuts=sorted(shots);assert len(cuts)==46","shots.pop(197)\ncuts=sorted(shots);assert len(cuts)==48").replace('len(cc)==44','len(cc)==45').replace('info(197,199.68','info(196,197.99').replace('(194,199)','(194,198)').replace('st=199:d=1','st=199.18:d=0.79')
Path('join5.py').write_text(j,'utf-8')
Path('verify5.py').write_text(rev('verify4.py'),'utf-8')
Path('proof5.py').write_text(rev('proof4.py').replace('auditfinal4','auditfinal5').replace('2,19,24,37,54,67,96,105,138,166,192,198','2,19,24,37,54,67,83.84,105,120.01,137,148,157,166,192,197,198.97'),'utf-8')
for f in ['join5.py','verify5.py','proof5.py']:
 print(f,flush=True);sp.run([sys.executable,'-u',f],check=True)
