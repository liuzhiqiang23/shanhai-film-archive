from pathlib import Path
m=Path('mix4.py').read_text('utf-8-sig').replace('voice4/','voice4e/').replace('play4.txt','play4e.txt').replace("台='方舟'","台='方舟',旁='旁白'").replace('mouth4.npy','mouth4e.npy').replace('cue4.txt','cue4e.txt').replace('speech4.wav','speech4e.wav')
m=m.replace(' add(t,a)\n',""" phase=np.linspace(0,1,len(a))
 if k=='父':a*=1.01-(.24 if t>40 else .13)*phase
 if k=='旁':a*=.94+.05*np.sin(phase*np.pi)
 if k=='林':
  if t in (44,69.4,71.3,119):a*=.95-.16*phase+.09*np.sin(phase*9.)
  if t in (76.2,131,135.6,169):a*=1.03+.08*np.sin(phase*6.)
  if t==76.2:
   for j2 in range(1,5):add(t+.19*j2,a*.15*.52**(j2-1),.6*(-1)**j2)
 if k=='台':a*=1.06
 add(t,a)
""").replace('if k in \'石龙\' else .041','if k in \'石龙\' else .006 if k==\'旁\' else .041')
m=m.replace('A[-16800:]',"""for j in [197.18,197.59,198.55]:
 u=seq(.105);add(j,.038*np.sin(2*np.pi*809*u)*np.sin(np.pi*u/.105)**2)
wind(83.,2.,.036,265)
wind(83.,2.36,.019,1440)
thud(84.72,63,.67,.12)
A[-16800:]""",1)
m=m.replace('a=trim(decode(1))','a=trim(decode(1.095 if t==4.5 else 1))').replace(' end=t+len(a)/R',' if t==4.5:t=4.11\n end=t+len(a)/R')
exec(m)
