"""Larger autumn edition. Keep all 35 stops and add a night pitch insert."""
import sys,subprocess as sp,json
from pathlib import Path
from study import shots as study,patch,read
d=Path('temp/reel');d.mkdir(exist_ok=True)
def put(name,s):(d/name).write_text(s,'utf8')
def src(name):return read('temp/seasons/'+name)
shots=json.loads(read('flight/neutral/shots.json'))
shots[0][4]=study[0][4]
shots[0][5]=[-63,7,105,540,1.61,.495]
shots[7][4:]=[[56,2.3,263.6,25,1.57,.05],[22,2.7,263.6,24,1.57,.008]]
shots[8][4:]=[[-307,13,286,124,1.89,.273],[-304,12,286,64,1.49,.088]]
shots[25][4:]=[[-126,1.1,222,19.0,.67,.264],[-126,.9,222,12.7,.24,.153]]
shots[14][1]=5
shots[14][5]=[50,15,-150,327,2.63,.405]
shots.append(['夜间球场',5,0,2,*study[3][4:]])
put('shots.json',json.dumps(shots,ensure_ascii=False))
put('run.cjs',patch(src('run.cjs'),('temp/seasons/','temp/reel/'),("name==='体育场'?","name==='夜间球场'?"),("name==='校园全景'?u:1","name==='校园全景'?Math.min(1,1.76*u):1"),("for(let b of banks)b.intensity=on*10600","for(let b of banks){b.visible=name==='夜间球场';b.intensity=on*10600}"),("now=shotsTime[name]","now=name==='夜间球场'?144:shotsTime[name]")))
put('lens.js',src('lens.js'))
put('scene.js',patch(src('scene.js'),("'./temp/seasons/lens.js'","'./temp/reel/lens.js'"),("'./nature.js'","'./temp/reel/nature.js'"),('mobile?.072:.032','mobile?.072:.012'),('const lawnMat=sodMat','const lawnMat=sodMat'),('if(!rich){','if(!rich){'),('r*2.87,h*1.05','r*(2.68+.33*cos(a*9.)),h*(1.02+.064*sin(a*8.))'),('m===sprigs[0]','m!==sprigs[2]'),('0,.115,.225','0,.13,.263'),('0x95ace2,.59','0x95ace2,.67'),('0xd5e5e7,0x70b3e3','0xc9e4ed,0x6eafe1'),('0xffc27b,3.37','0xffc27b,3.13'),('0,.24,.92','0,.31,1.06')))
put('nature.js',patch(read('nature.js'),('270:810','270:1740'),('13.,31.','18.,39.'),('(.74+.39*sunTip)','(.71+.46*sunTip)'),('(.08+.145*sunTip+.055*backLight)','(.099+.18*sunTip+.088*backLight)')))
todo=[0,7,8,35,14]+[i for i in range(35) if i not in [0,7,8,14]]
while True:
 remaining=[i for i in todo if not (d/f'full{i}.h264').exists()]
 if not remaining:break
 for trial in range(3):
  proc=sp.run(['node',str(d/'run.cjs'),'render',*map(str,remaining[:5])])
  if proc.returncode==0:break
 else:sys.exit(1)
