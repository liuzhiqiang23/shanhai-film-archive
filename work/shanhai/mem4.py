from fourth import *
pg,va=prog(sq,'memory4.frag')
setp(pg,film=1,texnoise=0)
skytex[0].use(0)
rects={0:('a',0,.496,.5,-.012,-.016),5:('a',1,.481,.5,.009,-.046),9:('a',0,.57,.43,-.054,.05),13:('b',0,.46,.47,.039,.03),17:('b',1,.502,.5,.027,-.011),21:('b',2,.5,.5,.066,.02),48:('a',2,.5,.5,-.037,-.04),53:('c',0,.5,.5,.017,.012),62:('c',1,.5,.5,-.011,-.023),165:('c',2,.5,.5,.023,.005)}
ends[165]=168
for k,(name,num,*rect) in rects.items():
 path=Path(f'plate4{name}.png')
 if not path.exists() or (len(sys.argv)>1 and str(k) not in sys.argv):continue
 pic=jpg(path);y,h=round(len(pic)*num/3),round(len(pic)/3)
 if name=='c':y,h=[(0,467),(467,467),(934,468)][num]
 area=pic[y+5:y+h-5];w=int(area.shape[0]*1920/816);x=(pic.shape[1]-w)//2
 tx=texture(area[:,x:x+w]);tx.use(1)
 def gen(k,i):
  target.use();setp(pg,sc=k,rect=tuple(rect),u=(i/24-k)/(ends[k]-k),t=i/24)
  va.render(vertices=3)
  return target.read(components=4,alignment=1)
 encode(k,gen);tx.release()
