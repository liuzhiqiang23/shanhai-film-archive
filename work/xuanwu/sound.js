const el=s=>document.querySelector(s)
const panel=el('#mix'),knobs=Array.from(panel.querySelectorAll('input[type=range]'))
let ctx,channels,master,weather=0,time=1,media,url,mute=false
function setVolume(){
 if(!ctx)return
 const levels=[.32,.4,.115,1]
 knobs.forEach((k,i)=>channels[i].gain.setTargetAtTime(levels[i]*k.value/100,ctx.currentTime,.12))
 master.gain.setTargetAtTime(mute||document.hidden?0:.86,ctx.currentTime,.13)
 el('#mute').textContent=mute?'开启声音':'静音'
 el('#sound').setAttribute('aria-pressed',!mute)
}
function channel(to){
 const node=ctx.createGain()
 node.connect(to);return node
}
function noise(){
 const n=ctx.createBuffer(1,ctx.sampleRate*13,ctx.sampleRate)
 const data=n.getChannelData(0)
 for(let i=0;i<data.length;i++)data[i]=Math.random()*2-1
 return n
}
function wash(dest,type,hz,rate,depth,pan){
 const src=ctx.createBufferSource(),filter=ctx.createBiquadFilter(),pos=ctx.createStereoPanner(),amp=channel(pos)
 pos.pan.value=pan;pos.connect(dest)
 src.buffer=noise();src.loop=true
 filter.type=type;filter.frequency.value=hz;filter.Q.value=.74
 src.connect(filter).connect(amp);src.start()
 const wave=ctx.createOscillator(),strength=channel(amp.gain)
 wave.frequency.value=rate;strength.gain.value=depth;wave.connect(strength);wave.start()
 return amp
}
function callBird(){
 const start=ctx.currentTime,pan=Math.random()*1.6-.8
 const hz=1950+Math.random()*1360
 if(!mute&&!document.hidden&&time!==2&&weather!==1)for(let i=0;i<3;i++){
  const t=start+i*.19,src=ctx.createOscillator(),pos=ctx.createStereoPanner(),volume=channel(pos)
  pos.pan.value=pan;pos.connect(channels[2])
  src.frequency.setValueAtTime(hz*.75,t)
  src.frequency.exponentialRampToValueAtTime(hz*(1.3-i*.1),t+.048)
  src.frequency.exponentialRampToValueAtTime(hz*.82,t+.137)
  volume.gain.setValueAtTime(0,t);volume.gain.linearRampToValueAtTime(.44,t+.02)
  volume.gain.exponentialRampToValueAtTime(.001,t+.14)
  src.connect(volume);src.start(t);src.stop(t+.16)
 }
 setTimeout(callBird,3700+Math.random()*8800)
}
let rain
function start(){
 if(ctx){ctx.resume();return}
 ctx=new AudioContext()
 master=channel(ctx.destination);master.gain.value=0
 channels=knobs.map(()=>channel(master))
 wash(channels[0],'bandpass',680,.27,.89,-.56)
 wash(channels[0],'bandpass',1560,.36,.78,.64)
 wash(channels[0],'lowpass',490,.18,.77,.04)
 wash(channels[1],'lowpass',245,.072,.84,-.28)
 wash(channels[1],'bandpass',398,.133,.83,.61)
 rain=channel(channels[0]);rain.gain.value=weather===1?.76:0
 wash(rain,'highpass',1800,.06,.24,0)
 setVolume();callBird()
}
export function soundscape(t,w){
 time=t;weather=w
 if(rain)rain.gain.setTargetAtTime(w===1?.76:0,ctx.currentTime,.28)
}
knobs.forEach(k=>k.oninput=setVolume)
el('#sound').onclick=()=>{start();panel.hidden=!panel.hidden}
el('#close').onclick=()=>panel.hidden=true
el('#mute').onclick=()=>{mute=!mute;setVolume()}
document.addEventListener('visibilitychange',setVolume)
el('input[type=file]').onchange=async e=>{
 const f=e.target.files[0]
 if(!f)return
 start()
 if(!media){
  media=new Audio()
  media.loop=true
  ctx.createMediaElementSource(media).connect(channels[3])
 }
 media.pause()
 if(url)URL.revokeObjectURL(url)
 url=URL.createObjectURL(f);media.src=url
 try{
  await media.play()
  mute=false;setVolume()
  el('#message').textContent='正在循环播放 · '+f.name
 }catch{el('#message').textContent='无法播放这个文件，请换用 MP3、AAC 或含音轨的 MP4。'}
}
