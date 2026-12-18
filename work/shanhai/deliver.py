from assemble import *
import cv2 as c,numpy as np
c.setNumThreads(2)
def frame(cap,t,w):
 cap.set(1,round(t*24));ok,img=cap.read()
 assert ok
 return c.resize(img,(w,round(w*816/1920)),interpolation=c.INTER_AREA)
cap=c.VideoCapture(str(master))
times=[17,25,51,76,92,101,107,137,146,152,158,185,202,206,212,235,280,313.3,320,334,340,349,365,386]
snapshots=[frame(cap,t,444) for t in times]
c.imwrite(str(out/'Shanhai-Long-shots.jpg'),np.vstack([np.hstack(snapshots[i:i+4]) for i in range(0,len(snapshots),4)]),[1,95])
cap.release()
test(out/'Shanhai-Beasts.mp4',60)
cap=c.VideoCapture(str(out/'Shanhai-Beasts.mp4'))
snapshots=[frame(cap,t,600) for t in [9,29.2,48,15,22,43]]
c.imwrite(str(out/'Shanhai-Creatures.jpg'),np.vstack([np.hstack(snapshots[i:i+3]) for i in [0,3]]),[1,96])
cap.release()
s=Path('cue.txt').read_text('utf-8').splitlines();end=0
for a in s:
 l,r,line=a.split(' ',2);assert end<float(l)<float(r)<400;end=float(r)
print('checked',len(s),'cues')
prev=(out/'Shanhai-credits.md').read_text(encoding='utf-8-sig')
intro="""# 山海遗梦 · 最后的守山人

## 长片版   06′40″

八十年没有降雨的地球上，林远带着父亲的玉佩回到一座废弃观测站。守门的石灵却说，他父亲的最后一个夜班还没有下班。

| 时间 | 情节与镜头 |
|---|---|
| 00′00″ | 父女问答的旧录音响起。最后一班方舟即将离港。 |
| 00′44″ | 穿过山门，林远听到熟悉的敲窗声。 |
| 01′18″ | 石灵现身。骨骼行走、掌心与胸口特写。 |
| 02′14″ | 青龙守河。全身侧影、转头、金鬃、鳞片与山谷对视。 |
| 03′17″ | 凤凰守火。侧逆光、冠羽与振翅。 |
| 03′51″ | 玉佩里的夜班录音。录音波形随声音变化。 |
| 04′36″ | 石灵伸手拦住林远。 |
| 05′12″ | 林远的决定。对白近景、返航电池与火种。 |
| 05′30″ | 龙与凤带回第一场雨。 |
| 06′24″ | 方舟返航。 |

## 文件

- Shanhai-400s.mp4 为 1920 × 816 的宽银幕长版，24 帧每秒。部分人物、山谷、神兽生成镜头取自本项目 1280 像素宽的源文件。画面内含中文字幕，Shanhai-400s.srt 可用于重新剪辑。
- Shanhai-mobile.mp4 为同内容的 1280 × 720 手机播放版。
- Shanhai-Beasts.mp4 为 60 秒模型展示，使用直接三维渲染，另配器乐。石灵 00′00″、青龙 00′18″、凤凰 00′40″。
- 影片共 64 个镜头。Blender Cycles 与 OptiX 负责精细特写等渲染，OpenGL 着色器负责其他机位、材质和环境动画，NVENC 编码。青龙与凤凰各约 30 万个三角面，用形态键和顶点权重控制转头、尾部与翼面。石灵使用行走骨骼动作和程序控制的姿态。角色主要通过画外音与录音叙事，林远说“爸，我到家了”时使用面部关键帧。
- 长版在 03′01″ 至 03′10″、05′42″ 至 05′51″ 使用此前凭青龙、凤凰模型参考图生成的 Gemini 片段。其余神兽镜头直接使用三维资产。没有使用《溪山有路》的旧画面。
- 工程分镜、声音、渲染与合成脚本位于 work/shanhai，主要文件为 sequence.py、orchestra.py、jewelFilm.py、movie.py、retake.py 和 assemble.py。ChineseDragon-Hero.blend、Phoenix-Hero.blend 保存两段特写的曲线与形态键。StoneGolemB.blend 保存石灵行走场景。每个工程只包含对应镜头。

"""
intro=intro.replace('父女问答','童年与父亲问答')
extra=prev[prev.index('## 来源与署名'):]
extra=extra[:extra.index('- 使用 Blender')]+'- 中文合成声音使用 Yunyang、Xiaoxiao、Yunjian、Yunxi 和 Xiaoyi。配乐与环境音为程序合成。\n\n'+extra[extra.index('## 许可原文'):]
(out/'Shanhai-400s-credits.md').write_text(intro+extra,encoding='utf-8-sig')

