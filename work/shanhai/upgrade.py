from pathlib import Path
def read(f):return Path(f).read_text(encoding='utf-8-sig')
s=read('bodyweights.py').replace('  w[:,3]*=1-w[:,0]','  w[:,3]*=1-w[:,0]\n  w[:,:3]*=ease((Z[:,None]+.36)/.125)')
Path('weights2.py').write_text(s)
s=read('jewelFilm.py').replace("'ChineseDragon','Phoenix'","'Phoenix'").replace('ease((sign*X-.075)/.12)*ease((Z+.23)/.15)',"np.load('assets/Phoenix-bind.npy')[:,0]*(X*sign>0)").replace('ease((Z-.087)/.14)*ease((-Y+.02)/.12)',"np.load('assets/Phoenix-bind.npy')[:,1]").replace('-.65*sign','-.48*sign').replace('sign*.38','sign*.18').replace('),.3*w','),.19*w').replace('-Hero.blend','-V2.blend').replace("'hero'+name","'v2hero'+name")
Path('plume.py').write_text(s)

