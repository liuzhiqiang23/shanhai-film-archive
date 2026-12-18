from pathlib import Path
import shutil,hashlib
out=Path('../../outputs/溪山有路-眼神与头颈精修版')
out.mkdir(exist_ok=True)
assets=out/'Blender'
assets.mkdir(exist_ok=True)
for file,name in [('HD.mp4','溪山有路-高清版-1080p.mp4'),('wx.mp4','溪山有路-微信版-720p.mp4'),('preview.mp4','近景与侧面步态-20秒.mp4'),('match.jpg','人脸同帧对比.jpg'),('compare.mp4','人物新旧同步对比.mp4'),('hands.jpg','头颈与手部对比.jpg'),('p3.8.jpg','春江封面.jpg'),('p115.5.jpg','月夜封面.jpg'),('spring.srt','溪山有路-中文字幕.srt'),('cast.blend','Blender/人物与乌篷船.blend'),('../cinema/broll.blend','Blender/竹篓与落花.blend'),('mediapipe-license.txt','Blender/MediaPipe-LICENSE.txt')]:
    dest=out/name
    shutil.copy2(file,dest)
    def digest(p):
        with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').digest()
    assert digest(dest)==digest(file)
    print(dest.name,dest.stat().st_size)
(assets/'工程说明.txt').write_text("""溪山有路 · 富春桃源
Blender 4.5.9 LTS

人物与乌篷船
本次重做颈部与衣领的衔接、手部指节与指甲、毛发、眉毛、胡须和眼睑。颈部顶点由头部和上身骨骼按高度共同驱动，握桨与挥手分别建模。
在实体模式下选择顶点色，播放第 1 至 240 帧。场内有五套人物骨骼和乌篷船。渔人默认展示划船动作，可在动作编辑器查看其他动作。骨骼动作与对白表情分别演示。渔人、孩子、老人三个网格各有下颌开合、圆唇、颊肌微笑、提眉、眨眼五个形态键，对应正片从 73.2 秒开始的八秒对白区间。
正式影片的双眼注视目标、口腔着色、面部联动、衣料与水面效果由本地渲染脚本逐帧计算。电脑版工程位于 work/natural，本片依赖 work/cinema 中的船头镜头和题字素材。该文件用于检查模型和动画，不包含整片剪辑、声音、背景或全部着色器。

竹篓与落花
第 1 至 84 帧为船头特写，位于影片 9.8 至 12.6 秒。使用 Cycles 和 AgX。工程保存有动画、机位、灯光与景深。

面部基础网格来源
Google MediaPipe, canonical_face_model.obj
https://github.com/google-ai-edge/mediapipe/blob/master/mediapipe/modules/face_geometry/data/canonical_face_model.obj
Apache License 2.0 见同目录 MediaPipe-LICENSE.txt。
本工程修改了原始顶点坐标与纹理坐标，按角色重塑面部比例，进行两级细分，增加后脑、眼睑开合、眼球可见曲面和口腔结构，并生成表情形态键。
""",'utf-8-sig')
