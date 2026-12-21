from pathlib import Path
import subprocess as sp,sys
d=Path('temp/uhd')
def patch(s,*pairs):
 for a,b in pairs:
  assert a in s,a
  s=s.replace(a,b)
 return s
def read(f):return Path(f).read_text('utf8')
def put(f,s):(d/f).write_text(s,'utf8')
put('lens.js',patch(read('lens.js'),('i<9;i++','i<18;i++'),('.45)/9.','.45)/18.'),('3.,32.','5.,70.'),('sum*.122','sum*.075'),('154.,560.','230.,560.'),('*.32;','*.36;'),('.91+.04*rain','1.01+.04*rain'),('.105+.29*dusk+rain*.064','.085+.32*dusk+rain*.082'),('1.085','1.13'),('1.12+.048*snow','1.21+.056*snow'),('c+=vec3(.0028,.0048,.0076);','''c+=vec3(.0016,.003,.0052);
   c*=mix(vec3(.96,1.,1.034),vec3(1.035,1.01,.97),smoothstep(.04,.68,L));
   c+=vec3(.018,.036,.05)*smoothstep(65.,510.,z)*(1.-smoothstep(800.,1600.,z))*(1.-dusk);''')))
put('weather.js',patch(read('weather.js'),('384:640','384:2048'),('320:384','320:1152'),('1.35,8.','1.85,14.')))
put('surfaces.js',patch(read('surfaces.js').replace("'./maps/","'../../maps/"),('mobile?2:4','mobile?2:16'),('74.,275.','105.,385.'),('relief*=', 'relief*=1.18*'),('.29,wetness','.19,wetness'),('float damp=', '''float runoff=texture2D(stoneNoise,metric*vec2(.29,.034)).g;
     diffuseColor.rgb*=clamp(.94+runoff*1.12,.92,1.16);
     float damp='''),('    // PART_WEATHER','''    float patina=texture2D(stoneNoise,metric*.043+vec2(.56,.15)).r;
    diffuseColor.rgb*=clamp(.90+patina*1.45,.89,1.15);
    // PART_WEATHER'''),('.16+.46*pow','.205+.55*pow'),('room=mix(.36,room,nearFade);','''float curtain=(1.-smoothstep(.06,.24,abs(p.x-.5)-.22))*.0+smoothstep(.29,.34,abs(p.x-.5))*(1.-step(.32,id))*(1.-blind);
   room=mix(room,.5+.11*cos(p.x*69.)*(1.-smoothstep(.02,.09,aa.x)),curtain);
   room=mix(.36,room,nearFade);'''.replace('(1.-smoothstep(.06,.24,abs(p.x-.5)-.22))*.0+',''))))
s=read('campus.js')
for f in ['surfaces','weather','lens']:s=s.replace("'./"+f+".js'","'./temp/uhd/"+f+".js'")
put('scene.js',patch(s,('2450000','8294400'),('2048:4096','2048:8192'),('54,r*.84','86,r*1.14'),('384:768','384:2048'),('min(6,ren.capabilities','min(16,ren.capabilities'),('min(8,ren.capabilities','min(16,ren.capabilities'),('0xffefd5,2.75,0xd7edff,1.24','0xffe9cc,3.02,0xc9e7ff,1.15'),('0xffaf67,2.87','0xffa55c,3.14'),('0,.112,.194','0,.13,.27'),('.285+.476*f','.36+.47*f'),('spec*1.71','spec*2.2'),('864,[1170,491,1020]','864,[960,245,1020]'),('sun.shadow.radius=2.4','sun.shadow.radius=3.6'),('rain?.42:.53','rain?.51:.66')))
import json
data=json.loads(read('flight/neutral/shots.json'))
s=patch(read('flight/neutral/fly.cjs'),('./shots.json','../../flight/neutral/shots.json'),('fps=30','fps=60'),('temp/neutral/','temp/uhd/'),("'campus.js'","'temp/uhd/scene.js'"),('preview?960:1920','3840'),('64002a','640034'),('38000000','155000000'),('let fd',"""if(!await p.evaluate(()=>{const c=document.querySelector('canvas');return c.width===3840&&c.height===2160&&c.dataset.quality==='high'}))throw Error('UHD unavailable')
 let fd"""),("dir+'shot'","dir+'full'"),("if(take.length","if(fs.existsSync(dir+'full'+i+'.h264'))continue; if(take.length"),('if(err)throw err','if(k%180===0) console.log(shot[0],k);if(err)throw err'),("m.type()==='error'","['log','error'].includes(m.type())"),('if(init){weather=w;', 'if(init){now=shotsTime[name];weather=w;'),('window.stage=',"const shotsTime="+str({v[0]:sum(x[1] for x in data[:i]) for i,v in enumerate(data)})+";window.stage="),('if(preview){','if(errors.length)throw Error(errors.join().slice(0,900));if(preview){'),('bitrate:155000000',"bitrateMode:'quantizer'"),('keyFrame:k','avc:{quantizer:16},keyFrame:k'),('k/(frames-1)','k/(frames-1)'))
s=s[:s.index(" await p.exposeFunction")]+"""
 const token=require('crypto').randomUUID()
 const server=new (require('ws').WebSocketServer)({host:'127.0.0.1',port:0,path:'/'+token})
 await new Promise(ok=>server.once('listening',ok))
 server.on('connection',c=>c.on('message',(data,binary)=>{if(binary)fs.writeSync(fd,data);else c.send('ok')}))
 await p.evaluate(async u=>{window.sock=new WebSocket(u);await new Promise(ok=>sock.onopen=ok)},'ws://127.0.0.1:'+server.address().port+'/'+token)
 """+s[s.index('let take='):]
s=s[:s.index("let raw=")]+"""sock.send(a);count++
    """+s[s.index('},error:e=>'):]
s=patch(s,('if(pending.length>=12)await Promise.all(pending.splice(0))','while(sock.bufferedAmount>16000000)await new Promise(ok=>setTimeout(ok,5))'),('await Promise.all(pending);',"await new Promise(ok=>{sock.onmessage=ok;sock.send('done')});"))
s=s.replace('})()','})().then(()=>process.exit(0))')
put('run.cjs',s)
if __name__=='__main__':sp.run(['node','temp/uhd/run.cjs',*sys.argv[1:]],check=True)
