from pathlib import Path
import sys
def read(s):return Path(s).read_text('utf-8-sig')
doors="""
 if(cut4==83){
   float off=1.25*smoothstep(.015,.91,u);
   vec2 v=vec2(abs(p.x)-off,p.y);
   float s=length(v);
   float n=.6*mist(1.24*v)+.26*mist(7.*v)+.14*mist(24.*v);
   vec3 gold=vec3(.86,.57,.26);
   vec3 rock=vec3(.065,.091,.1)*(.36+n);
   rock+=gold*(.44+.4*n)*(1.-smoothstep(.002,.004,abs(v.x-.041)));
   rock+=gold*(.31+.56*n)*(1.-smoothstep(.003,.006,abs(s-.44)));
   rock+=gold*.35*exp(-abs(s-.48)*140.);
   rock+=vec3(.09,.83,1.)*.75*exp(-abs(s-.216)*241.);
   rock+=vec3(.09,.83,1.)*.44*exp(-abs(s-.101)*207.);
   rock+=gold*.45*step(.56,fract(atan(v.y,v.x)*23.))*step(.34,s)*step(s,.36);
   col=mix(col,rock,smoothstep(-.001,.001,v.x));
   col+=vec3(.42,.84,.98)*(.32+.54*n)*exp(-abs(v.x)*94.);
   col+=vec3(.67,.89,1.)*exp(-abs(v.x)*8.)*.57*smoothstep(.0,.12,u);
 }
"""
Path('land4.frag').write_text(read('tone4.frag').replace(' frag=vec4(col,1.);',doors+' frag=vec4(col,1.);').replace('if(cut4==65){float d','if(cut4==65||cut4==69){float d').replace('.1+.43*d*d','.026+.29*d*d').replace('if(cut4==65||cut4==69||cut4==75)', 'if(cut4==75)').replace(',.62);',',.92);'),'utf8')
m=read('fourth.py').replace("'tone4.frag'","'land4.frag'").replace("def frame(j,i,shot,real):","mountain=jpg('plate4c.png')[473:928]\ndef frame(j,i,shot,real):")
m=m.replace(' if shot in [94,118]:place=3',""" if shot in (65,69,75,83):
  place=-1
  zoom={65:.907-.22*w,69:.50-.075*w,75:.4,83:.36}[shot]
  x=int((mountain.shape[1]-1070*zoom)*(.69+.12*u if shot==65 else .94-.28*u))
  y=int((455-455*zoom)*.53)
  mountainframe=cv.resize(mountain[y:y+int(455*zoom),x:x+int(1070*zoom)],(W,T),interpolation=cv.INTER_CUBIC)
  tex.write(cv.cvtColor(mountainframe,cv.COLOR_RGB2RGBA).tobytes())
 if shot in [94,118]:place=3""").replace('  vp,eye=camera','  if shot==65:focus=(0.,0.,-.21+.29*w);sh=-.81+.96*w;r=1.46+1.86*w\n  vp,eye=camera').replace("path=Path('parts4')","path=Path('retake4')")
exec(compile(m,'fourth.py','exec'))
