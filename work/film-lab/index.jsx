import React from "react";
import {Composition,registerRoot,AbsoluteFill,useCurrentFrame,Img,staticFile} from "remotion";
import {Vector3,PerspectiveCamera} from "three";
function Orbit(){
 const f=useCurrentFrame(), cam=new PerspectiveCamera(35,1,.1,20);
 cam.position.set(0,0,4);cam.updateMatrixWorld();
 const pts=Array.from({length:54},(_,i)=>{
 const t=2*Math.PI*i/54+f*.025;
 return new Vector3(Math.cos(t),.46*Math.sin(t),Math.sin(t)).project(cam);
 });
 return <svg width="94" height="94" viewBox="-1 -1 2 2">{pts.map((p,i)=><circle key={i} cx={p.x} cy={p.y} r={i===0?.085:.022} fill={i===0?'white':'#8adfc5'}/>)}</svg>
}
function Test(){
 const f=useCurrentFrame(),n=f<36?f+1:Math.min(36,1+Math.floor((f-36)/3)),zoom=f>=36;
 return <AbsoluteFill style={{background:'#07181c',color:'#f2ede2',fontFamily:'Microsoft YaHei',padding:'0 36px'}}>
 <div style={{height:144,display:'flex',alignItems:'center',gap:26}}><Orbit/><b style={{fontSize:46}}>山海遗梦　·　青龙细节测试</b><span style={{marginLeft:'auto',fontSize:25,color:'#98dbca'}}>{zoom?'局部放大  2×    /    ⅓ 速':'全幅对照    /    原速'}　　 {String(n).padStart(2,'0')} / 36</span></div>
 <div style={{display:'grid',gridTemplateColumns:'1fr 1fr',gap:12}}>{[['ref','高清参照'],['base','常规放大  ·  Lanczos'],['up','AI 快速  ·  AnimeVideo v3'],['plus','AI 精细  ·  x4plus']].map(([key,label])=><div key={key} style={{position:'relative',height:412,overflow:'hidden',background:'#11282e'}}><Img src={staticFile(key+n+'.png')} style={{width:'100%',height:'100%',objectFit:'cover',objectPosition:'50% 36%',transform:zoom?'scale(2)':'none',transformOrigin:'53% 40%'}}/><div style={{position:'absolute',left:16,bottom:14,background:'#021014dd',padding:'7px 18px',fontSize:24,color:key==='ref'?'#a6f6d1':'white'}}>{label}</div></div>)}</div>
 <div style={{fontSize:24,marginTop:32,color:'#afc7c9'}}>对照区域  960 × 768　　　其余三格均从 480 × 384 恢复　　　观察龙眼、金色眉须边缘和运动时的纹理变化</div>
 <div style={{position:'absolute',bottom:0,left:0,height:5,width:(f+1)/144*100+'%',background:'#89dabc'}}/>
 </AbsoluteFill>
}
registerRoot(()=> <Composition id="Dragon" component={Test} width={1920} height={1080} fps={24} durationInFrames={144}/>);
