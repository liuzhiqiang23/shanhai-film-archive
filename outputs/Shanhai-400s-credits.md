# 山海遗梦 · 最后的守山人

## 长片版   06′40″

八十年没有降雨的地球上，林远带着父亲的玉佩回到一座废弃观测站。守门的石灵却说，他父亲的最后一个夜班还没有下班。

| 时间 | 情节与镜头 |
|---|---|
| 00′00″ | 童年与父亲问答的旧录音响起。最后一班方舟即将离港。 |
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

## 来源与署名

- 星球贴图来自 [rudraxDragon/Earth](https://github.com/rudraxDragon/Earth/tree/90f0ece836efdd180a0f0e6f4e8452e8e12bb9cd/public/images) 的 earth_daymap.png 与 earthclouds.jpg。仓库标注来源为 NASA 与 [Solar System Scope](https://www.solarsystemscope.com/textures/)，Solar System Scope 贴图按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 署名。片中对贴图做了球面重投影、云层动画、色调及光照变化。
- 林远基于 [Rohit Biradar 的 avatar-studio](https://github.com/memoriesrohit/avatar-studio/tree/2fd9ec82fbe1613d40ae38aadcca3f410725f740/models) 中的 kenji_formal.glb，人物和基础动作衍生自 [Microsoft Rocketbox](https://github.com/microsoft/Microsoft-Rocketbox)。保留原许可见下文。
- 青龙、凤凰和石灵取自 [oosawak/cc0-monsters 的 Grab3D 模型](https://github.com/oosawak/cc0-monsters/tree/2e7d7170f86916bacc5e4198728c406f4210c9ce/files/grab3d)。飞船使用 [Quaternius Spaceships Pack 的 Imperial](https://github.com/trebeljahr/quaternius-showcase/tree/e47a86cdc6a7c57ea8c8e515602953da2e24c50e/public/glb/spaceships_pack)。可在同目录 Fantasy-Library/list.json 查看具体版本和路径。
- 中文合成声音使用 Yunyang、Xiaoxiao、Yunjian、Yunxi 和 Xiaoyi。配乐与环境音为程序合成。

## 许可原文

~~~text
MIT License

Copyright (c) 2026 Rohit Biradar

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

~~~

~~~text
MIT License

Copyright (c) 2020 Microsoft

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

~~~

~~~text
MIT License

Copyright (c) 2025 Rudraksh Prasad

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

~~~

