# 山海遗梦 · 最后的守山人

## 第五版 · 前半部试映

林远小时候问父亲，雨落在手上会疼吗？二十年后，地球撤离日，他为了归还父亲留下的一块玉，调转了接驳艇。

| 片中时间 | 画面和声音 |
|---|---|
| 00′00″ | 父亲在窗上敲三下，给从未见过雨的孩子听。 |
| 00′13″ | 八十年大旱，方舟即将带着最后一批居民离开。 |
| 00′48″ | 父亲临终托付。方舟催返，接驳艇飞向观测站。 |
| 01′19″ | 山门回应敲击，桃花开在门后。 |
| 01′43″ | 石灵掌心刻着林川的名字。父亲留下的玉是守山人的信物。 |
| 02′14″ | 青龙现身。第一代守山人把最后的河流藏在龙鳞中。 |
| 02′42″ | 父亲守了三十年，只想让儿子见一次雨。 |
| 03′08″ | 凤凰的火种熄灭前，林远必须在返航和救她之间作出选择。 |

## 第五版的声音与剪辑

48 个镜头，24 帧每秒。两版均长 3 分 20 秒，宽银幕 1920 × 816，手机预览 1280 × 720 含上下黑边。37 条人物对白和通话，7 条旁白。林远接班的两句话在停顿前后分别显示，共 45 条字幕。

- [Gemini 音乐创作对话](https://gemini.google.com/app/c5558828f22db6a6) 中生成了三段音频。以下名称是剪辑时使用的文件名。原始音轨从带封面的文件中无损提取为 M4A。
- Gemini-Mountains 用于父子回忆、山门开启后的探索和青龙现身。Gemini-Flight 在飞船出场时加入低音脉冲。Gemini-Cavern 提供空谷混响、敲击质感和低频氛围。三首都经过选段、淡入淡出和音量调整。贴合动作的敲击、风声、河流及火星等另用本地程序补充。
- Shanhai-V5-Audio 目录里另附 48 kHz 双声道 WAV 分轨。01-Dialogue 是人声，02-Score 是剪好的配乐，03-Foley 是音效和环境声。三条从零秒对齐，导入时请静音原片。若要替换音乐，只启用人声和音效。Shanhai-V5-Story.wav 是整片混音。
- 林远说到父亲时低头，停顿后重新抬眼。玉佩与石灵胸口对齐，龙鳞出现流光，02′35″ 切入新渲染的河谷。结尾从返航电池切回林远，保留选择的悬念。

## 制作说明

- Blender Cycles 通过 OptiX 渲染林远的五段面部近景，共 504 帧，按人声音量和频段调整嘴形，并加入眨眼、眉部动作和视线变化。未做逐音素精调。其余镜头结合本片已有的模型、动作序列与新绘制的 OpenGL 场景。青龙采用分段运动，石灵保留原有的手部绑定。
- 在新建的 ChatGPT 对话中生成三张三联画，用于父子回忆、撤离、山间观测站和守夜。回忆和撤离主要采用静帧运镜、光影及粒子合成，部分画面与三维角色或飞船合成。02′39″ 至 02′42″ 使用本片已有的 Gemini 青龙动态片段。部分素材分辨率低于输出尺寸。
- 工作目录 work/shanhai。表演在 speak5.py 中调整。河谷渲染见 river5.py，近景与神兽见 render5.py。部分镜头沿用第四版。sound5.py 负责混音，finish5.py 负责合成和检查。

## 来源与署名

- 星球贴图来自 [rudraxDragon/Earth](https://github.com/rudraxDragon/Earth/tree/90f0ece836efdd180a0f0e6f4e8452e8e12bb9cd/public/images) 的 earth_daymap.png 与 earthclouds.jpg。仓库标注来源为 NASA 与 [Solar System Scope](https://www.solarsystemscope.com/textures/)，Solar System Scope 贴图按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 署名。片中对贴图做了球面重投影、云层动画、色调及光照变化。
- 林远基于 [Rohit Biradar 的 avatar-studio](https://github.com/memoriesrohit/avatar-studio/tree/2fd9ec82fbe1613d40ae38aadcca3f410725f740/models) 中的 kenji_formal.glb，人物和基础动作衍生自 [Microsoft Rocketbox](https://github.com/microsoft/Microsoft-Rocketbox)。保留原许可见下文。
- 青龙、凤凰和石灵取自 [oosawak/cc0-monsters 的 Grab3D 模型](https://github.com/oosawak/cc0-monsters/tree/2e7d7170f86916bacc5e4198728c406f4210c9ce/files/grab3d)。飞船使用 [Quaternius Spaceships Pack 的 Imperial](https://github.com/trebeljahr/quaternius-showcase/tree/e47a86cdc6a7c57ea8c8e515602953da2e24c50e/public/glb/spaceships_pack)。可在同目录 Fantasy-Library/list.json 查看具体版本和路径。
- 中文合成声音使用 Yunyang、Xiaoxiao、Yunjian、Yunxi 和 Xiaoyi。环境音效结合 Gemini 生成素材和本地合成。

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

