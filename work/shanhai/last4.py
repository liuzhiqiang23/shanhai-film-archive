from pathlib import Path
def read(n):return Path(n).read_text('utf-8-sig')
Path('last4.frag').write_text(read('tone4.frag').replace('abs(p.y+.14)*72.','abs(p.y+.38)*82.').replace('vec3(.3,.066,.01)','vec3(.17,.042,.01)'),'utf8')
m=read('fourth.py').replace("'tone4.frag'","'last4.frag'").replace("path=Path('parts4')","path=Path('retake4')").replace(' if f.exists():return','')
exec(compile(m,'fourth.py','exec'))
