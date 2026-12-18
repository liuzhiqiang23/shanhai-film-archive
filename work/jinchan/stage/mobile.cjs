const fs=require('fs'),read=n=>fs.readFileSync(n,'utf8')
let source=read('hall.js')
function edit(a,b){if(!source.includes(a))throw Error(a);source=source.replace(a,b)}
edit('async function start(){',`async function start(){
const mobile=matchMedia('(pointer:coarse)').matches || innerWidth<700
if(!document.fullscreenEnabled)$('#full').hidden=true
if(mobile)$('footer>span').textContent='单指旋转　·　双指缩放　·　轻触金蟾互动'`)
edit('mapSize.set(2048,2048)','mapSize.setScalar(mobile?1024:2048)')
edit('R.setPixelRatio(Math.max','R.setPixelRatio(mobile?Math.min(1.65,devicePixelRatio,Math.sqrt(900000/(innerWidth*innerHeight))):Math.max')
edit('press=[e.clientX,e.clientY]',"clearTimeout(clickDelay);press=e.isPrimary?[e.clientX,e.clientY]:null")
edit('if(focus||!press','if(!e.isPrimary||focus||!press')
edit('if(focus)return;let ray','clearTimeout(clickDelay);if(focus)return;let ray')
edit('r*=Math.max(1,.93/cam.aspect)',"r*=Math.max(mobile&&cam.aspect>1?1.18:1,(mobile&&i===0?.85:.93)/cam.aspect)")
edit('function resize(){cam.aspect',`function resize(){
if(focus)cam.position.sub(ctrl.target).multiplyScalar(Math.max(1,.78*innerHeight/innerWidth)/Math.max(1,.78/cam.aspect)).add(ctrl.target)
cam.aspect`)
edit('msg.remove()',`R.domElement.addEventListener('webglcontextlost',()=>location.reload(),{once:true})
msg.remove()`.replace('()=>location.reload()', '()=>fallback()'))
edit("start().catch(e=>{msg.textContent='无法开启三维场景，请使用支持 WebGL 2 的新版浏览器。';console.error(e)})",`function fallback(){
  document.body.classList.add('fallback')
  $('main').append(msg)
  msg.textContent='当前仅显示预览图。请用新版系统浏览器打开，体验三维互动。'
}
start().catch(e=>{fallback();console.error(e)})`)
const js=require('../../film-lab/node_modules/esbuild').buildSync({stdin:{contents:source,resolveDir:process.cwd()},bundle:true,minify:true,write:false}).outputFiles[0].text
let css=`
body{overscroll-behavior:none;user-select:none;-webkit-user-select:none}
button{touch-action:manipulation;white-space:nowrap}
.fallback canvas,.fallback aside,.fallback footer,.fallback section,.fallback #note{display:none}
.fallback,#loading{background:#071719 url(data:image/jpeg;base64,${fs.readFileSync('phone-cover.jpg').toString('base64')}) center/contain no-repeat}
#loading{top:0;inset:0;display:grid;align-content:end;padding:0 20px 7vh;line-height:1.8;text-shadow:0 1px 5px #000;letter-spacing:.08em}
@media(orientation:portrait) and (max-width:700px){
header,aside{top:max(14px,env(safe-area-inset-top))}
h1{font-size:28px;margin:6px 0}
aside button{font-size:12px;min-height:35px}
footer{bottom:max(12px,env(safe-area-inset-bottom));gap:7px}
section{left:50%;transform:translateX(-50%);bottom:calc(max(12px,env(safe-area-inset-bottom)) + 80px)}
nav,section,#review{width:min(94vw,410px)}
section button,nav button{flex:1;padding:0;min-height:39px;font-size:13px}
#review{justify-content:space-around}#review button{min-height:40px}
#note{bottom:calc(max(12px,env(safe-area-inset-bottom)) + 130px)}
.macro header{display:none}
}
@media(orientation:landscape) and (max-height:540px){
aside{grid-template-columns:1fr;top:10px;right:max(10px,env(safe-area-inset-right));gap:3px}
aside button,section button{padding:7px 9px;font-size:12px}
section{display:grid;left:max(10px,env(safe-area-inset-left));bottom:12px;gap:4px}
footer{justify-items:center;padding:0;bottom:max(6px,env(safe-area-inset-bottom))}
footer>span,header div,small{display:none}
header{top:4px;left:max(10px,env(safe-area-inset-left))}
#note{bottom:16%}h1{font-size:23px}
}
`
let html=read('template.html').replace('<title>','<link rel=icon href=data:,><title>').replace('user-scalable=no','viewport-fit=cover,user-scalable=no').replace('</style>',css+'</style>').replace('__VOICE__',fs.readFileSync('river.mp3').toString('base64')).replace('__ENV__',read('env.json')).replace('__META__',read('meta.json')).replace('__DATA__',fs.readFileSync('model.gz').toString('base64')).replace('__JS__',()=>js)
fs.writeFileSync('../../../outputs/JinChan-Mobile.html',html)
fs.writeFileSync('index.html.gz',require('zlib').gzipSync(html,{level:9}))



