from pathlib import Path
s=Path("chainmotion.py").read_text().replace(" twist=intensity", """ if start in (134,169,175,190,150):
  # Reduce the parked neck and tail bends so the spine length goes into forward flight.
  ang=np.arctan2(np.gradient(rest[:,2]),np.gradient(rest[:,1]))
  pitch=-np.clip(ang,-1.44,1.61)*.41*np.clip(f*14.,0,1)
  tilt+=pitch
  yaw*=.89
  yaw+=.13*np.sin(phase*1.38+.58)
 twist=intensity""").replace("joints-=.61*(joints.mean(0)-rest.mean(0))","joints-=.81*(joints.mean(0)-rest.mean(0))")
Path("chainmotion.py").write_text(s)
s=Path("third.py").read_text(encoding="utf-8-sig").replace("if start==134:r=3.18-.77*w","if start==134:r=3.04-.72*w").replace("sh=-.88+.92*u","sh=-.79+.88*u").replace("r=1.22-.23*w","r=1.23-.06*w").replace("r=1.54+.94*w","r=1.81+.84*w").replace("if start==190:r=3.04-.58*w","if start==190:r=3.19-.53*w").replace("   if 'early'", "   if 'late' in sys.argv and start<134:continue\n   if 'early'")
s=s.replace("['wit1','wit2','look']:\n    while","['wit1','wit2','look']:\n    while")
Path('third.py').write_text(s)
s=Path('track3.py').read_text(encoding='utf-8-sig')
Path('flightqa.py').write_text(s.split('contact3([134')[0]+"contact3([134,150,169,175,190],'flightX')")

