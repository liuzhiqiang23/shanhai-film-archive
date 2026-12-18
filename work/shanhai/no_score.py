from pathlib import Path
s=Path('orchestra.py').read_text(encoding='utf-8-sig')
s=s[:s.index('def note(')]+s[s.index('def ts('):]
s=s.replace("  if c=='台':note(t-.17,84,.24,.036,0,'bell')","")
s=s[:s.index("Path('long.srt')")]+"""
def thud(t,f,d,g,p=0):
 u=seq(d);x=np.exp(-u*9/d)*np.sin(6.2831853*(f*u-.8*np.exp(-u*70)))
 add(t,g*x*np.minimum(1,u*580),p)
def drip(t,p):
 u=seq(.23);add(t,.092*np.sin(6.2831853*(510*u+1160*u*u))*(1-np.exp(-420*u))*np.exp(-u*27),p)
 wind(t,.045,.035,3150,'lowpass',p)
for st in (12,64):
 for j in range(3):
  t=st+.56*j
  wind(t,.066,.064,2300);thud(t,131,.4,.198);thud(t+.018,251,.18,.057)
for t in [73,82,96,119,128,137,158,192,200,216,225,232,275,291,319,325,330,335,341,346,355,364,383]:
 wind(t-1.22,2.73,.022,174)
for t in np.arange(48.3,54,.60):wind(t,.23,.045,530)
for t in np.arange(84,91,1.75):wind(t,.65,.069,168);thud(t+.24,46,1.1,.18)
for t in [128,129.5,131,132.5,134,211,213,215,318,319,320,321,322]:
 for j in (0,.21):thud(t+j,53,.7,.15 if j==0 else .07)
for t in np.arange(322,354,1.68):
 wind(t,.97,.037,355,'lowpass',.31*np.sin(t));wind(t,.9,.012,1650)
for t in range(0,392,7):
 wind(t,9,.0038 if t<55 or 230<t<276 else .0065,460,'lowpass',.25*np.sin(t))
for t in range(343,398,3):
 for pan in [-.65,.65]:wind(t,5.95,.012 if t>352 else .006,1790,'highpass',pan)
for t in (365.1,368.65,372.3):drip(t,.25*np.sin(t))
for t in (74,77,79,150,152,154,172,177,184,345,349,354,375,380,386,390):
 for j in range(4):drip(t+rng.uniform(0,2.7),rng.uniform(-.7,.7))
"""+s[s.index('for i in range(0,len(A)'):]
s=s.replace('long.wav','dialogue_fx.wav')
exec(compile(s,'dialogue_and_sound.py','exec'))
