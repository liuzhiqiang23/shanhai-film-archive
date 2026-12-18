let focus='',keepVisible=new Map(),savedCamera=null
const slider=$('#position'),detail=$('#detail'),timeText=$('#timeText')
function exitDetail(){
 if(!focus)return
 focus=''
 for(let [o,visible] of keepVisible)o.visible=visible
 keepVisible.clear()
 for(let o of flaskCopies)o.visible=false
 ctrl.maxPolarAngle=1.56;ctrl.minDistance=2;ctrl.enablePan=true
 $('#review').hidden=true;document.body.classList.remove('macro')
 detail.textContent='手部细看';detail.classList.remove('on')
 R.shadowMap.needsUpdate=true
 stop();active='';queued='';age=0
 if(!playing)$('#idle').click()
 preset(0,true);actBtns.forEach(o=>o.classList.remove('on'))
}
function inspectGrip(kind){
 if(focus)exitDetail()
 voice.pause();stop();select(-1);queued='';active=kind;focus=kind
 const flask=kind==='flask'
 age=flask?3.38:1.91
 if(playing)$('#idle').click()
 slider.max=flask?6.99:4.59;slider.value=age;$('#review').hidden=false
 document.body.classList.add('macro')
 detail.classList.add('on');detail.textContent='返回全身'
 actBtns.forEach(o=>o.classList.toggle('on',o.dataset.act===kind))
 for(let o of [...scene.children,...surfaceParts]){
   if(o.isLight||o===root||o===bar||o.parent===bar||o.parent===token||o.parent===rig[flask?-1:1].hand||o===token)continue
   if(!keepVisible.has(o))keepVisible.set(o,o.visible)
   o.visible=false
 }
 keepVisible.set(bar,bar.visible);bar.visible=flask
 for(let o of flaskCopies)o.visible=flask
 ctrl.maxPolarAngle=pi-.01;ctrl.minDistance=1.1;ctrl.enablePan=false
 animate(0);root.updateMatrixWorld(true)
 ctrl.target.copy(detailPoint())
 cam.position.copy(ctrl.target).add((flask?new V(-3.15,.44,4.69):new V(.52,.75,4.42)).multiplyScalar(Math.max(1,.78/cam.aspect)))
 ctrl.update();R.shadowMap.needsUpdate=true
}
function detailPoint(){
 if(focus==='flask')return bar.position.clone().add(new V(0,-.5,0))
 return token.getWorldPosition(new V()).lerp(rig[1].hand.getWorldPosition(new V()),.33)
}
function follow(){
 root.updateMatrixWorld(true)
 let target=detailPoint()
 cam.position.add(target.clone().sub(ctrl.target));ctrl.target.copy(target)
 slider.value=age;timeText.textContent=age.toFixed(2)+' 秒'
}
detail.onclick=()=>focus?exitDetail():inspectGrip(active==='coin'?'coin':'flask')
slider.oninput=()=>{if(playing)$('#idle').click();age=+slider.value;R.shadowMap.needsUpdate=true}
$('#switch').onclick=()=>inspectGrip(focus==='flask'?'coin':'flask')
$('#playback').onclick=()=>{if(age>=+slider.max-.02)age=0;$('#idle').click()}

