from pathlib import Path
import json,numpy as np,subprocess
def read(p):return Path(p).read_text(encoding='utf-8-sig')
def write(p,s):Path(p).write_text(s,encoding='utf8')
s=read('checked.js')
s=s[:s.index(' oval(hand,wristSkin')]+read('palm.js')+s[s.index(' for(let k=0;k<4;k++){',s.index(' oval(hand,wristSkin')):]
s=s.replace('-.921,.04,.025','-.921,.0001,.0001').replace('.59,.09,.11','.59,.0001,.0001')
s=s.replace('0x9f5743,.02,.54','0x96503c,.02,.59').replace('0xbd7951,.08,.4','0xab674b,.045,.39')
s=s.replace('1,1,20,32','1,1,28,64').replace('j<=32;j++){\n    let u=j/32','j<=64;j++){\n    let u=j/64').replace('i<=20;i++){\n     let angle=i*pi/10','i<=28;i++){\n     let angle=i*pi/14').replace('attr.setXYZ(j*21+i','attr.setXYZ(j*29+i')
s=s.replace('rad-=.009*Math.exp(-(((t-.73)*65)**2))','''rad+=.012*Math.exp(-(((t-.49)*13)**2))+.006*Math.exp(-(((t-.76)*24)**2))
    for(let c of [.37,.417,.61,.656,.71])rad-=.0085*Math.exp(-(((t-c)*76)**2))''').replace('if(j===25)','if(j===51)')
s=s.replace('0,0,0,.107,.143,.038','0,0,0,.104,.129,.025').replace('rad-.012','rad-.008')
s=s.replace('let outward=other.clone()', 'let outward=other.clone()')
s=s.replace('if(thumb)outward.copy(across).negate()',"""if(thumb)outward.copy(across).negate()
      if(k===0&&side===1)outward.lerp(across,coin*.79).normalize()""")
s=s.replace('v.z-=(side<0','v.z-=(side<0')
s=s.replace('let angle=i*pi/14,r=p.clone().addScaledVector(across,Math.cos(angle)*rad).addScaledVector(other,Math.sin(angle)*rad)', '''let angle=i*pi/14
     let corr=1+.016*Math.sin(3*angle+u*11)+.009*Math.sin(7*angle-13*u)
     let r=p.clone().addScaledVector(across,Math.cos(angle)*rad*corr*.97).addScaledVector(other,Math.sin(angle)*rad*corr)''')
s=s.replace('wristSkin,"SKIN"','wristSkin,"SKIN HAND"').replace(' #elif defined(CLOTH)',''' #ifdef HAND
 float y=p.y+.018*sin(11.*p.x)+.013*sin(17.*p.z)+.002*mid;
 float crease=0.;
 for(int i=0;i<3;i++){
  float v=float(i);
  crease+=exp(-pow(abs((y+.55+v*.036+.048*cos(p.x*8.))*160.),2.));
  crease+=exp(-pow(abs((y+1.13+v*.038+.041*sin(p.x*9.))*180.),2.));
 }
 diffuseColor.rgb*=1.-.25*crease+.19*big+.09*grainV;
 heightV+=.002*grainV-.005*crease;
 #endif
 #elif defined(CLOTH)''')
s=s.replace('let pos=0,parts=[]','let flaskCopies=[],pos=0,parts=[]')
s=s.replace(' register(skin(g,m,tags),name)',""" const sk=skin(g,m,tags)
 register(sk,name)
 if(tags.some(t=>t[0]==='瓶')){
  let geo=new T.BufferGeometry()
  for(let a of Object.keys(g.attributes))geo.setAttribute(a,g.attributes[a])
  geo.setIndex(Array.from(index).filter(i=>g.attributes.skinIndex.getX(i)===bottle.idx))
  let obj=put(new T.SkinnedMesh(geo,m));obj.bindMode=T.DetachedBindMode;obj.bind(skeleton,new T.Matrix4());obj.frustumCulled=false;obj.visible=false
  obj.userData=sk.userData;flaskCopies.push(obj)
 }""")
s=s.replace('function run(action){','''function run(action){
 if(focus){if(action==='coin'||action==='flask'){inspectGrip(action);return}exitDetail()}''')
s=s.replace(' if(playing)age+=dt',' if(playing)age+=dt\n if(focus&&age>=+slider.max){age=+slider.max;if(playing)$("#idle").click()}')
s=s.replace('function preset(i,instant=false){','function preset(i,instant=false){\n if(focus)exitDetail()')
s=s.replace('window.onresize=resize;',read('inspect.js')+'\nwindow.onresize=resize;')
s=s.replace('parts.concat(surfaceParts)','parts.concat(surfaceParts,flaskCopies)').replace('dust.rotation.y=now','if(focus)follow();dust.rotation.y=now')
s=s.replace('o.visible=o.position.x*','o.visible=!focus&&o.position.x*').replace('o.visible=cam.position.y','o.visible=!focus&&cam.position.y')
s=s.replace("if(!press||","if(focus||!press||").replace('R.domElement.ondblclick=e=>{let ray','R.domElement.ondblclick=e=>{if(focus)return;let ray')
s=s.replace("if(action==='talk')preset(1)","if(action==='talk')preset(1)").replace('utter<2.72','utter<2.49').replace('utter<3.67','utter<3.49').replace('talk:8.15','talk:7.38')
s=s.replace('const closed=isTalking?smooth(1.059,1.111,time)*smooth(1.202,1.148,time)','const closed=isTalking?smooth(1.14,1.196,time)*smooth(1.29,1.233,time)')
i=s.index('[.14,.316');j=s.index('function diction',i)
s=s[:i]+"""[.216,.366,.511,.77,.04,.31],[.487,.618,.825,.52,.82,-.27],
[1.24,1.38,1.51,.94,.06,.08],[1.48,1.614,1.751,.48,0,.66],
[2.51,2.62,2.78,.28,0,.83],[2.76,2.913,3.104,.41,0,.57],
[3.53,3.64,3.77,.55,.32,.05],[3.72,3.86,3.986,.43,.84,-.21],[3.97,4.13,4.28,.61,.08,.54],[4.26,4.41,4.56,.28,0,.78],
[4.876,5.043,5.241,.85,0,.08],[5.21,5.36,5.47,.41,.39,0],[5.44,5.536,5.65,.3,.03,.74],[5.62,5.763,5.91,.7,.33,.16],[5.89,6.088,6.29,.84,.23,.07]]
"""+s[j:]
write('hall.js',s)
v=np.frombuffer(subprocess.check_output(['ffmpeg','-loglevel','error','-i','river.mp3','-f','f32le','-ar','8000','-ac','1','-']),dtype='float32')
r=np.sqrt(np.mean(v[:len(v)//160*160].reshape(-1,160)**2,axis=1))
write('env.json',json.dumps((np.minimum(1,(r/np.percentile(r,95))**.64)*255).astype(int).tolist()))
write('build.cjs',read('build-old.cjs').replace('line.mp3','river.mp3'))
h=read('normal.html').replace('<aside>','<aside><button id="detail">手部细看</button>').replace('<footer>','''<footer><div id="review" hidden><button id="switch">切换道具</button><button id="playback">播放 / 暂停</button><input aria-label="动作时间" type="range" min="0" max="7" step=".01" id="position"><span id="timeText"></span></div>''').replace('</style>',"""#review{pointer-events:auto;display:flex;align-items:center;gap:7px;background:#041518ee;padding:5px 14px;border-radius:30px;border:1px solid #d8b77465}#review[hidden],.macro nav,.macro section,.macro footer>span,.macro #idle{display:none}#position{width:min(32vw,340px);accent-color:#ddb66d}#timeText{min-width:53px}#detail{color:#ffe1a4;border-color:#99744c}#detail.on{color:#211403}
@media(max-width:650px){#review{gap:1px;padding:5px}#review button{padding:7px 6px}#position{width:25vw}#timeText{font-size:10px}}
</style>""")
write('template.html',h)
