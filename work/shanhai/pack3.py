from pathlib import Path
def read(n):return Path(n).read_text(encoding='utf-8-sig')
def put(n,s):Path(n).write_text(s,encoding='utf-8')
for f,o in [('joinhalf.py','join3.py'),('verify_half.py','verify3.py')]:
 s=read(f).replace('V2-200s','V3-200s').replace('halfparts','thirdparts').replace('half.ffconcat','third.ffconcat').replace('ts=[s[0] for s in shots if s[0]<200]+[200]','ts=sorted([s[0] for s in shots if s[0]<200]+[63,200])')
 s=s.replace("sheet([18.7,26.8,45.8,80.6,94.6,146.7,185.,198.75]","sheet([51.6,64.6,80.2,107.,137.4,146.7,171.,193.25]").replace("],320,4,'audit-half.jpg'", "],360,3,'audit3.jpg'").replace("[90.4,92.6,94.6,96.75,197.5,198,198.7,199.1]","[49.4,52.6,63.75,65.66,136.,138.2,170.5,173.5]").replace("'audit-pose.jpg'","'inspect3.jpg'")
 s=s.replace('32 个镜头','33 个镜头').replace('前半段试映版','第三版 · 前半段试映').replace('主入口 half.py 和 joinhalf.py','主入口 third.py 和 join3.py，建模及动画见 crew.py、crewY.py、cavern.py、coil.py 和 chainmotion.py')
 s=s.replace('## 试映版本','''## 第三版改动

- 湖畔楼阁和桃树组合只在片名镜头使用。观测站增加设备通道，石灵的段落改用矿晶岩洞和浅水，青龙转入日间云海、月下和晚霞。桃花仍保留在故事提到的峡谷、生成片段和片名镜头。
- 林远保留原有角色的头部和骨架。替换了西装，以深色内层、陶瓷护甲、护腕、通信耳机和背负系统组成野外勘探服。01′03″ 加入三秒聆听反应。
- 青龙使用 33 个控制点依次转向。宽景结合机位跟随、左右穿云和云层遮挡，特写以辨认龙首和鳞片为主。原模型四肢仍主要跟随躯干。
- 设计参考包括 [NASA 探索服](https://www.nasa.gov/suits-and-rovers/spacesuits/)、[沿路径驱动长身角色的绑定教程](https://www.youtube.com/watch?v=V773q4n6gNY) 和 [Blender 体积渲染说明](https://docs.blender.org/manual/en/latest/render/materials/components/volume.html)。未使用这些网页的成片或模型。

## 试映版本''')
 put(o,s)

