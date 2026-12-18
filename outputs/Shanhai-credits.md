# 《山海遗梦 · 最后的守山人》｜65 秒短片制作记录

2186 年，最后一班方舟发出撤离警告。林远却带着父亲的玉佩，绕了四十七公里，赶回一座仍然开着桃花的山。

## 镜头和素材

| 时间 | 镜头 | 具体制作 |
|---|---|---|
| 00–06、35–39、57–61 秒 | 轨道与方舟 | 地表、云层分别映射到球面，计算昼夜交界与大气边缘。Blender 渲染飞船，分层合成。 |
| 06–12 秒 | 林远入山 | 在廊道中重排骨骼行走循环，用背后全身和侧面半身两个机位跟拍。 |
| 12–16、44–46 秒 | 玉佩 | 三维玉环与发光特效，第二次出现承接电量的选择。 |
| 16–21、53–57 秒 | 桃林峡谷 | Blender 程序建模，110 座山石、120 株桃树。每簇花使用五瓣几何，水面用凹凸材质。第二次经过时加入雨丝。 |
| 21–28 秒 | 石灵 | 带骨骼的 Stone Golem 模型，重新照明后与雾景合成。 |
| 28–35、46–54.75 秒 | 青龙与凤凰 | 将公开模型的渲染图分别作为 Gemini 视觉参考，截取生成的动态片段。凤凰抬头时改变取景，飞远时与雨中的山谷叠化。 |
| 39–44 秒 | “爸，我到家了。” | Blender 中给头颈、眼皮、眉毛、下颌和嘴唇设置关键帧，配合对白时间。局部增加曲面细分与皮肤凹凸细节，24 采样。 |
| 61–65 秒 | 尾题 | 自制星尘背景、片名和音乐收束。 |

## 来源与署名

- 星球贴图来自 [rudraxDragon/Earth](https://github.com/rudraxDragon/Earth/tree/90f0ece836efdd180a0f0e6f4e8452e8e12bb9cd/public/images) 的 earth_daymap.png 与 earthclouds.jpg。仓库标注来源为 NASA 与 [Solar System Scope](https://www.solarsystemscope.com/textures/)，Solar System Scope 贴图按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 署名。片中对贴图做了球面重投影、云层动画、色调及光照变化。
- 林远基于 [Rohit Biradar 的 avatar-studio](https://github.com/memoriesrohit/avatar-studio/tree/2fd9ec82fbe1613d40ae38aadcca3f410725f740/models) 中的 kenji_formal.glb，人物和基础动作衍生自 [Microsoft Rocketbox](https://github.com/microsoft/Microsoft-Rocketbox)。保留原许可见下文。
- 青龙、凤凰和石灵取自 [oosawak/cc0-monsters 的 Grab3D 模型](https://github.com/oosawak/cc0-monsters/tree/2e7d7170f86916bacc5e4198728c406f4210c9ce/files/grab3d)。飞船使用 [Quaternius Spaceships Pack 的 Imperial](https://github.com/trebeljahr/quaternius-showcase/tree/e47a86cdc6a7c57ea8c8e515602953da2e24c50e/public/glb/spaceships_pack)。可在同目录 Fantasy-Library/list.json 查看具体版本和路径。
- 使用 Blender Cycles 和 OptiX 渲染，Python 合成、配乐及音效，普通话合成语音使用 Yunyang、Yunjian 和 Xiaoxiao。字幕以配音时间为准。片中有 AI 生成画面与声音。
- 工程位于工作区 work/shanhai。Gorge-detail.blend 与 Lin-detail.blend 分别保存峡谷与表演场景。master.py 负责剪辑合成，score2.py 负责音轨与字幕。单个 Blender 文件只涵盖对应场景。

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

