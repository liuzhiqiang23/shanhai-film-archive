import React from 'react'
import {registerRoot,Composition,AbsoluteFill,Img,staticFile} from 'remotion'
import joints from './joints.json'
const Rig=()=> <AbsoluteFill style={{fontFamily:'Microsoft YaHei',background:'#07171e',color:'white',padding:'0px 44px'}}>
<div style={{display:'flex',alignItems:'center',height:130,gap:36}}><b style={{fontSize:48,letterSpacing:8,color:'#ffda91'}}>青龙穿云</b><span style={{fontSize:29}}>骨骼投影　 /　 24 帧每秒</span><span style={{marginLeft:'auto',color:'#64efd8',fontSize:24}}>●　头部与脊柱 32　　 <span style={{color:'#ffb660'}}>●　四肢 8</span></span></div>
<div style={{display:'grid',gridTemplateColumns:'1fr 1fr',gap:16}}>
{[27,64,124,260].map((f,k)=><div key={f} style={{position:'relative',width:908,height:386,background:'radial-gradient(ellipse at center,#214354,#0c232c)',overflow:'hidden'}}>
<Img src={staticFile(f+'.png')} style={{width:908,opacity:.78}}/>
<svg viewBox="0 0 1920 816" style={{position:'absolute',inset:0}}>
{joints[f].map(([[x,y],[a,b],n],i)=><g key={n} stroke={i<32?'#5bffe8':'#ffb363'}><line x1={x} y1={y} x2={a} y2={b} stroke="#00151b" strokeWidth="11"/><line x1={x} y1={y} x2={a} y2={b} strokeWidth="5"/><circle cx={x} cy={y} r="7" strokeWidth="4" fill="#0b1a20"/></g>)}
</svg>
<div style={{position:'absolute',left:20,top:15,color:'#c4dce2',fontSize:22}}>{(f/24).toFixed(2)} 秒</div>
</div>)}
</div>
<div style={{fontSize:23,letterSpacing:2,color:'#abc6cf',marginTop:35}}>山海遗梦　 /　 青龙动作测试　　　骨点取自 Blender 当前姿态，按对应帧的相机和焦距投影。</div>
</AbsoluteFill>
registerRoot(()=> <Composition id="Rig" component={Rig} width={1920} height={1020} fps={24} durationInFrames={1}/>)
