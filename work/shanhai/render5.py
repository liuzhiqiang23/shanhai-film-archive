from pathlib import Path
def read(n):return Path(n).read_text('utf-8-sig')
surface=read('surface.frag').replace(' frag=vec4(color,1.);',"""
 if(kind==0 && tm>=150. && tm<156.){
  float t=tm-150.;
  float f=texture(ns,vec2(.81*original.y-.16*t,original.z*3.7+.32*t)).r;
  float q=texture(ns,vec2(original.y*2.3+.35*t,original.x*1.29-.13*t)).r;
  float streak=pow(1.-abs(sin(9.*original.y+5.*f+4.*q-3.8*t)),4.);
  float shine=clamp(smoothstep(.2,2.,t)*(.23+streak+.4*q),0.,1.);
  color+=vec3(.028,.71,.96)*shine*(.36+.84*f)*smoothstep(-.06,.1,a.g-a.r);
 }
 frag=vec4(color,1.);""")
Path('surface5.frag').write_text(surface,'utf-8')
tone=read('last4.frag').replace('cut4==35||cut4==94||cut4==118||cut4==168','cut4==35||cut4==94||cut4==118||cut4==168||cut4==198')
tone=tone.replace('col+=.36*burst','col+=(has==1 ? (1.-.94*texture(layer,uv).a) : 1.)*(.36*burst').replace('burst(p*.72,5.);','burst(p*.72,5.));')
tone=tone.replace(' frag=vec4(col,1.);',"""
 if(cut4==198){col*=vec3(1.,.92,.87);col+=vec3(.23,.077,.014)*exp(-length(p-vec2(.78,.21))*3.)*(.93+.24*sin(rt*9.));}
 if(cut4==123){
  float hit=exp(-pow((rt-127.42)*4.,2.));
  col+=vec3(.34,.9,.9)*hit*exp(-3.22*length(p));
 }
 if(cut4==145){col*=vec3(.81,.96,1.)*(1.-.21*u);col+=vec3(.016,.14,.23)*smoothstep(.54,1.,u);}
 if(cut4==159){col=mix(col,vec3(.81,.94,1.),.48*(1.-smoothstep(0.,.18,u)));}
 if(cut4==194)col*=mix(vec3(1.),vec3(.46,.22,.17),smoothstep(.05,.85,u));
 frag=vec4(col,1.);""")
Path('tone5.frag').write_text(tone,'utf8')
s=read('fourth.py').replace("'tone4.frag'","'tone5.frag'").replace("'surface.frag'","'surface5.frag'").replace('acting4/','acting5/').replace('35,94,118,168','35,94,118,168,198').replace("path=Path('parts4')","path=Path('parts5')").replace('194:197,200:999','194:197,196:54,198:63,200:999').replace('155:181,162:97','155:181,159:181,162:97')
s=s.replace(' if shot==168:place=-1',' if shot in (168,198):place=-1').replace(' if shot==194:angle=',""" if shot==196:angle=(.61,.32);dist=(1.52,1.09);focus=(0.,.0,-.25);shift=.31
 if shot==198:mode=9
 if shot==194:angle=""")
s=s.replace('if start==150:r=1.23-.06*w','if start==150:r=1.19-.57*w')
s=s.replace(' if shot==65:gain=.95',""" if shot==65:gain=.95
 if shot in [35,94,118,168,198]:gain=.93;blur=13.""")
s=s.replace('  else:ar,op=layerdata(plate,i,u)',"""  elif shot==159:ar,op=layerdata('dr',i,.50+.333*u)
  elif shot==123:
   z=ramp((u-.29)/.58);z=z*z*(3.-2.*z)
   ar=cv.imread('jade/%03d.png'%int(46*z+14),-1)
   M=cv.getRotationMatrix2D((640,272),-16*z,.38-.105*z)
   M[0,2]-=225*(1.-z);M[1,2]+=308*(1-z)-66*z
   ar=cv.warpAffine(ar,M,(1280,544))
   ar[:,:,3]=(ar[:,:,3]*ramp((u-.25)*7.)*ramp((.98-u)*11.)).astype('u1')
   ar=cv.cvtColor(ar,cv.COLOR_BGRA2RGBA);op=1
  else:ar,op=layerdata(plate,i,u)""")
s=s.split("if __name__==")[0]
exec(s.replace(" if f.exists():return",""))
for k in [35,94,118,123,145,159,168,194,196,198]:
 if len(sys.argv)==1 or str(k) in sys.argv:encode(k,render4)

