from pathlib import Path
s=Path('before-check.js').read_text(encoding='utf8')
s=s.replace('-.48,-.013,.637,.456','-.47,-.013,.637,.449').replace('dist<.134','dist<.146').replace('+.134*Math.cos','+.146*Math.cos').replace('=.134*Math.sin','=.146*Math.sin')
s=s.replace('if(side<0&&!thumb)v.z+=.32*smooth(0,3,j)*approach;',"""if(side<0){
     let spread=thumb?[[-.38,-.19,-.17],[-.48,-.48,-.34],[-.46,-.73,-.45],[-.38,-.98,-.475],[-.29,-1.2,-.47]]:[[x,-.4,.09],[x,-.7,.32],[x,-.97,.46],[x,-1.22,.51],[x,-1.475,.49]]
     v.lerp(new V(...spread[j]),smooth(.0,.42,approach))
    }""")
s=s.replace('v.z-=(.042','v.z-=(side<0?1-smooth(0,.52,approach):1)*(.042')
s=s.replace('-.314,-1.092,-.286','-.274,-1.092,-.301').replace('-.424,-.928,-.343','-.382,-.928,-.354')
s=s.replace('wrist.y+=.77*Math.sin(Math.PI*get)','''let free=hand.getWorldPosition(new V()),rise=smooth(0,.33,get),reach=smooth(.15,.78,get),down=smooth(.71,1,get)
 let high=wrist.clone();high.y+=1.165
 let arc=free.clone();arc.y+=(high.y-free.y)*rise
 arc.x-=.37*rise
 wrist.copy(arc.lerp(high,reach));wrist.y-=down*1.165''')
s=s.replace('dir),get)','dir),smooth(.0,.37,get))').replace('invert(),get)','invert(),smooth(0,.32,get))')
s=s.replace('new V(-2.65,.16,-1.86),new V(-2.68,.035,-1.82),new V(-2.71,.057,-1.57)','new V(-2.39,.25,-1.87),new V(-2.408,.055,-1.81),new V(-2.443,.076,-1.61)')
s=s.replace('new V(-2.52,.78,-1.879)','new V(-2.29,.78,-1.879)')
s=s.replace('if(coin>.01','if(coin>.001')
Path('hall.js').write_text(s,encoding='utf8')
