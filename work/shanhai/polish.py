from pathlib import Path
def sub(f,pairs):
 p=Path(f);x=p.read_text('utf-8-sig')
 for a,b in pairs:
  assert a in x,a
  x=x.replace(a,b)
 p.write_text(x,'utf-8')
sub('vista.frag',[('texture(ns,a).r','texture(ns,vec2(1.)-abs(mod(a,vec2(2.))-1.)).r'),('(.58+.72*val)','(.65+.60*val)'),('val=texture(ridges','val=texture(ridges'),('vec3 base=mix','val*=.89+.25*sky;vec3 base=mix'),('-.39*k','-.36*k')] if False else [('texture(ns,a).r','texture(ns,vec2(1.)-abs(mod(a,vec2(2.))-1.)).r'),('(.58+.72*val)','(.65+.60*val)'),('vec3 base=mix','val*=.89+.25*sky;vec3 base=mix')])
sub('beast.vert',[('turn(a*(.12','turn(-a*(.12'),('p.z+=fly*.063*sin(phase+.7);','p.z+=fly*.063*sin(phase+.7);float f=fly*(1.-smoothstep(-.38,-.16,p.z));p.y+=.19*f;p.z+=.15*f;')])
sub('movie.py',[('gain=.47+.33*e','gain=.60+.38*e'),("if tag in ['title'","if start==351:gain=1.25\n if tag in ['title'")])
sub('sequence.py',[('(-1.87,-1.10)','(-1.87,-1.10)'),('1.05,.57','1.05,.67'),('1.3,1.8','1.3,1.8') ] if False else [('1.05,.57','1.05,.67'),('1.23,2.06','1.87,2.56'),('(.68,1.4)','(.94,1.48)'),('(.79,1.91)','(.91,2.12)'),('(.328','(.328')] if False else [('1.05,.57','1.05,.67'),('1.23,2.06','1.87,2.56'),('(.68,1.4)','(.94,1.48)'),('(.79,1.91)','(.91,2.12)'),('-.328,-.054,-.093','-.328,-.107,-.146'),('(.74,1.12)','(.89,1.12)'),('1.59,2.61','1.89,2.61'),('1.68),(-.71','2.09),(-.71'),('3.54,2.28','3.15,2.31'),('(.68,.43)','(.72,.51)'),('1.41,.76','1.47,.94'),('(.31,-.32,.082)','(.32,-.32,.067)'),('1.65,2.54','1.89,2.72'),('2.14,2.98','2.24,2.84')])
