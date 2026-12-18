from pathlib import Path
import json,subprocess,numpy as np
def read(p):return Path(p).read_text(encoding='utf-8-sig')
def write(p,s):Path(p).write_text(s,encoding='utf8')
s=read('base.js')
s=s.replace('let lids=[]',read('bones.txt')+'\nlet lids=[]').replace('[name,n,l]','[name,n,l,tags]').replace('register(mesh(g,m),name)','register(skin(g,m,tags),name)').replace('o=mesh(g,mat(0x9e4937,.04,.5))','o=skin(g,mat(0x9e4937,.04,.5),[[\'lid\',g.attributes.position.count]])').replace("if(name==='瓶')","if(name==='lid'){a=b=chest}else if(name==='瓶')")
s=s.replace('uniform float phase;', 'uniform float phase;uniform vec4 act;uniform vec2 look;').replace('s.uniforms.phase=clock','s.uniforms.act=signals;s.uniforms.look=gaze;s.uniforms.phase=clock').replace('float turn=.072','float turn=act.z+.072').replace('float nod=.036','float nod=act.y+.036').replace('v.x+=.028','v.x+=.047*look.x+.024').replace('v.y+=.011','v.y+=.034*look.y+.011').replace('v.x+=arm*','v.z+=act.x*(.32*throat+.19*belly*smoothstep(.7,1.95,v.z));v.x+=act.x*.052*throat*v.x;v.x+=arm*')
s=s.replace('seconds=(seconds+dt)%12','seconds=(seconds+dt)%24\n perform(dt)').replace('5.67,6.12,10.45','5.67,6.12,10.45,13.12,16.93,19.5,22.74').replace('e.currentTarget.textContent=playing?',"""if(active==='talk'){if(playing)voice.play().catch(()=>{});else voice.pause()};e.currentTarget.textContent=playing?""")
s=s.replace('let shadowTime=','let shadowTime=').replace('animate(Math.max(0,(now-last)/1000))','animate(Math.min(.16,Math.max(0,(now-last)/1000)))')
write('hall.js',s)
h=read('base.html')
h=h.replace('</style>',"""section{position:fixed;left:3.5%;top:43%;display:grid;gap:8px}section button{background:#091819cb;border-color:#d8b77465;padding:9px 17px}#note{position:fixed;bottom:20%;width:100%;text-align:center;font:24px KaiTi,serif;color:white;text-shadow:0 2px 4px black,0 1px 9px black}
@media(max-width:680px),(max-height:510px){section{display:flex;top:auto;left:0;width:100%;bottom:15%;justify-content:center;gap:4px}section button{font-size:12px;padding:7px 10px}#note{bottom:23%;font-size:18px}}@media(max-height:510px){section{bottom:1%;left:1%;width:auto}footer{justify-items:end;padding-right:2%}}
</style>""").replace('<footer>',"""<section><button data-act="coin">观钱</button><button data-act="puff">鼓气</button><button data-act="flask">取壶</button><button data-act="walk">踱步</button><button data-act="talk">听他说</button></section><div id="note"></div><footer>""").replace('右键平移','点选金蟾互动').replace('const meta=', 'const speech64="__VOICE__",envelope=__ENV__,meta=')
write('template.html',h)
v=np.frombuffer(subprocess.check_output(['ffmpeg','-loglevel','error','-i','line.mp3','-f','f32le','-ar','8000','-ac','1','-']),dtype='float32')
r=np.sqrt(np.mean(v[:len(v)//160*160].reshape(-1,160)**2,axis=1))
write('env.json',json.dumps((np.minimum(1,(r/np.percentile(r,95))**.64)*255).astype(int).tolist()))
write('build.cjs',read('base.cjs').replace(".replace('__META__'",".replace('__VOICE__',fs.readFileSync('line.mp3').toString('base64')).replace('__ENV__',read('env.json')).replace('__META__'"))
