from pathlib import Path
import numpy as np,scipy.signal as sig,subprocess as sp,wave
src=Path("orchestra.py").read_text(encoding='utf-8-sig')
exec(src[src.index('R=48000'):src.index('def note')].replace('R*400','R*200'))
exec(src[src.index('def ts'):src.index('subs=[]')])
ns=Path('no_score.py').read_text(encoding='utf-8-sig')
exec(ns[ns.index('def thud'):ns.index('for st in')])
dest=Path('../../outputs/Shanhai-V4-Story')
rows=[s.split(' ',2) for s in Path('play4.txt').read_text(encoding='utf-8-sig').splitlines() if s]
names=dict(林='林远',石='石灵',龙='青龙',父='爸爸',童='小林远',台='方舟')
cues=[];mouth=np.zeros((4800,2))
for j,(start,k,txt) in enumerate(rows):
 t=float(start);limit=float(rows[j+1][0]) if j+1<len(rows) else 199.86
 def decode(rate):
  return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',f'voice4/{start}.mp3','-af',f'atempo={rate}','-ar','48000','-ac','1','-f','s16le','-']),'<i2')/32768
 def trim(a):
  z=np.flatnonzero(abs(a)>.004);return a[max(0,z[0]-2300):z[-1]+3000]
 a=trim(decode(1));r=max(1,len(a)/R/(limit-t-.31))
 if r>1:a=trim(decode(r))
 end=t+len(a)/R
 print(start,k,round(r,2),round(end,3),flush=True);assert end<limit
 if k=='台':
  a=filt(a,[215,5250],'bandpass');wind(t-.09,.17,.009,4900,'highpass',-.26)
 if k=='石':a=filt(a,4200,'lowpass')
 a=np.tanh(filt(a,84,'highpass')*.28/np.std(a))*.64
 add(t,a)
 for i in range(1,9):add(t+.053*i,a*(.135 if k in '石龙' else .041)*.77**i,.5*(-1)**i)
 if k=='林':
  for f in range(int(t*24),int(end*24)):
   v=a[max(0,round((f/24-t)*R)):max(0,round((f/24-t)*R)+2000)]
   if len(v)<80:continue
   freq=abs(np.fft.rfft(v*np.hanning(len(v)),n=2048))
   mouth[f]=[min(1,np.std(v)*3.9),min(1,freq[9:23].sum()/(freq[8:85].sum()+.01)*1.4)]
 cues.append((t,min(limit-.08,max(t+2.2,end+.26)),names[k],txt))
np.save('mouth4.npy',mouth)
dest.with_suffix('.srt').write_text(''.join(f'{i+1}\n{ts(t)} --> {ts(e)}\n【{n}】{s}\n\n' for i,(t,e,n,s) in enumerate(cues)),encoding='utf-8-sig')
Path('cue4.txt').write_text('\n'.join(f'{t:.3f} {e:.3f} {n}|{s}' for t,e,n,s in cues),encoding='utf-8')
def save(p,x):
 with wave.open(str(p),'wb') as w:
  w.setparams((2,2,R,0,'NONE','none'));w.writeframes((np.tanh(x*1.12)*31000).astype('<i2').tobytes())
save('speech4.wav',A)
for st,p in [(7.25,-.28),(79.19,-.26),(80.93,.32)]:
 for j in range(3):
  t=st+.455*j;wind(t,.062,.055,2320,p=p);thud(t,134 if st<80 else 98,.36,.19,p);thud(t+.018,278,.16,.046,p)
for t in range(0,200,6):wind(t,9,.004 if t<12 else .011,380 if t<84 else 645,p=.38*sin(t) if False else .24*np.sin(t))
for t in [13,17,21,26,31,34,39,57,62,66,82,85,90,96,101,124,128,132,136,148,155,169,177,187,190,197]:
 wind(t-1.2,3.2,.023,188);thud(t,46,1.4,.113)
for t in (13,21,33,58,62,65,82,85,132,174,187):
 wind(t-1,2.65,.016,1600,'lowpass',.32);wind(t-1.5,2.9,.027,112,p=-.31)
for t in np.arange(69.25,75,.595):wind(t,.19,.033,820);thud(t,79,.28,.092)
for t in [90,92,94,100,104,125]:wind(t,.49,.038,390);thud(t+.15,48,.88,.149)
for t in [127,128,129,130,131,132,133,134,135]:
 for j in [0,.21]:thud(t+j,56,.55,.173 if j==0 else .066)
for t in [87,90,103,130,132,134,145,148,152,156,161,166]:
 for j in range(4):drip(t+rng.uniform(0,2.5),rng.uniform(-.7,.7))
for t in [31,58,60,62,64]:
 u=seq(.15);add(t,.049*np.sin(2*np.pi*995*u)*np.sin(np.pi*u/.15)**2)
A[-16800:]*=np.linspace(1,0,16800)[:,None]
save(dest.with_suffix('.wav'),A)
