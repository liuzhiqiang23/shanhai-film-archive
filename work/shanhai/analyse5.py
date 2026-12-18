import numpy as np,wave,sys
from pathlib import Path
for n in 'abc':
 p=Path('music5'+n+'.wav')
 if not p.exists():continue
 w=wave.open(str(p));x=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype('f').reshape(-1,2).mean(1)/32768
 z=x[:len(x)//48000*48000].reshape(-1,48000)
 db=20*np.log10(z.std(1)+.000001)
 for k in range(0,len(db),10):print(n,k,' '.join('%d'%round(d) for d in db[k:k+10]))
