from pathlib import Path
s=Path('range.cjs').read_text(encoding='utf-8-sig')
s=s.replace("let worst=[]","let worst=[],count=0").replace("let hi=[0,0]","let bad=0,low=9,hi=[0,0]").replace('if(a>hi',"""let g=hand.children[2].geometry,arr=g.attributes.position.array
 for(let j=40;j<100;j++){
 let i=j*121*3,dy=g.attributes.bindPoint.getY(j*121),u=T.MathUtils.clamp((dy+.48)/.96,0,1)
 let dir=new V(0,1,0).lerp(axis,u).normalize()
 for(let k=i;k<i+363;k+=3){
 let dif=(arr[k+363]-arr[k])*dir.x+(arr[k+364]-arr[k+1])*dir.y+(arr[k+365]-arr[k+2])*dir.z
 if(dif<0)bad++;low=Math.min(low,dif);count++
 }}
 if(a>hi""").replace('ats,log','bad,low,count').replace('j<n*12','j<n*8').replace('seconds=j/12','seconds=j/8')
Path('fold.cjs').write_text(s,encoding='utf8')

