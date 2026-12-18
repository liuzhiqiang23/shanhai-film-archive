from pathlib import Path
def read(s):return Path(s).read_text('utf-8-sig')
s=read('land4.frag').replace(' frag=vec4(col,1.);',"""
 if(cut4==194){
 float a=smoothstep(0.,1.,u);
 col*=vec3(1.-.64*a,1.-.72*a,1.-.56*a);
 col+=vec3(.65,.19,.025)*exp(-7.*length(p-vec2(.0,.08)))*(.66+.29*cos(rt*12.))*(1.-a);
 }
 frag=vec4(col,1.);""")
Path('end4.frag').write_text(s,'utf8')
m=read('fourth.py').replace("'tone4.frag'","'end4.frag'").replace("path=Path('parts4')","path=Path('retake4')").replace(' if shot in [94,118]:place=3',""" if shot==83:
  place=-1
  n=int(109*u)
  tx=cv.imread('detail/%03d.png'%n)
  tex.write(cv.cvtColor(cv.resize(tx,(W,T)),cv.COLOR_BGR2RGBA).tobytes())
 if shot in [94,118]:place=3""").replace(' if shot==194:angle=',""" if shot==197:angle=(.52,.16);dist=(1.39,.93);focus=(0.,.0,-.25);shift=.31
 if shot==194:angle=""").replace('194:197,200:999','194:197,197:54,200:999').replace(' if f.exists():return','')
exec(compile(m,'fourth.py','exec'))
