# 山海遗梦 · 最后的守山人

## 第三版 · 前半段试映   03′20″

八十年没有降雨的地球上，林远带着父亲的玉佩回到一座废弃观测站。守门的石灵却说，他父亲的最后一个夜班还没有下班。

| 时间 | 情节与镜头 |
|---|---|
| 00′00″ | 童年与父亲问答的旧录音响起。最后一班方舟即将离港。 |
| 00′44″ | 穿过山门，林远听到熟悉的敲窗声。 |
| 01′18″ | 石灵现身。骨骼行走、掌心与胸口特写。 |
| 02′14″ | 青龙守河。全身侧影、转头、金鬃、鳞片与山谷对视。 |
| 03′17″ | 凤凰初现，试映至此。 |

## 第三版改动

- 湖畔楼阁和桃树组合只在片名镜头使用。观测站增加设备通道，石灵的段落改用矿晶岩洞和浅水，青龙转入日间云海、月下和晚霞。桃花仍保留在故事提到的峡谷、生成片段和片名镜头。
- 林远保留原有角色的头部和骨架。替换了西装，以深色内层、陶瓷护甲、护腕、通信耳机和背负系统组成野外勘探服。01′03″ 加入三秒聆听反应。
- 青龙使用 33 个控制点依次转向。宽景结合机位跟随、左右穿云和云层遮挡，特写以辨认龙首和鳞片为主。原模型四肢仍主要跟随躯干。
- 设计参考包括 [NASA 探索服](https://www.nasa.gov/suits-and-rovers/spacesuits/)、[沿路径驱动长身角色的绑定教程](https://www.youtube.com/watch?v=V773q4n6gNY) 和 [Blender 体积渲染说明](https://docs.blender.org/manual/en/latest/render/materials/components/volume.html)。未使用这些网页的成片或模型。

## 试映版本

- 宽银幕版 1920 × 816，手机版 1280 × 720 含上下黑边，均为 24 帧每秒，33 个镜头，28 条中文字幕。画面已有字幕，单独的 SRT 供剪辑时校对。
- 保留合成对白和环境音效，不含背景音乐。另附 48 kHz 双声道 WAV，剪辑时使用这条音轨请将原视频静音。
- 用《溪山有路》的部分建模函数生成了新湖岸、楼阁、草木等。地貌、水面反射与运动景深在 OpenGL 中绘制。石灵采用骨骼动画和分关节权重，凤凰按网格连接关系区分头颈和翼面。部分人物和特写使用本片已有的 Blender 素材。03′01″ 至 03′10″ 含基于模型参考图生成的 Gemini 画面。部分镜头源宽 1280 像素。
- 工作目录 work/shanhai，主入口 third.py 和 join3.py，建模及动画见 crew.py、crewY.py、cavern.py、coil.py 和 chainmotion.py。仅渲染到第 4800 帧。

## 来源与署名

- 星球贴图来自 [rudraxDragon/Earth](https://github.com/rudraxDragon/Earth/tree/90f0ece836efdd180a0f0e6f4e8452e8e12bb9cd/public/images) 的 earth_daymap.png 与 earthclouds.jpg。仓库标注来源为 NASA 与 [Solar System Scope](https://www.solarsystemscope.com/textures/)，Solar System Scope 贴图按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 署名。片中对贴图做了球面重投影、云层动画、色调及光照变化。
- 林远基于 [Rohit Biradar 的 avatar-studio](https://github.com/memoriesrohit/avatar-studio/tree/2fd9ec82fbe1613d40ae38aadcca3f410725f740/models) 中的 kenji_formal.glb，人物和基础动作衍生自 [Microsoft Rocketbox](https://github.com/microsoft/Microsoft-Rocketbox)。保留原许可见下文。
- 青龙、凤凰和石灵取自 [oosawak/cc0-monsters 的 Grab3D 模型](https://github.com/oosawak/cc0-monsters/tree/2e7d7170f86916bacc5e4198728c406f4210c9ce/files/grab3d)。飞船使用 [Quaternius Spaceships Pack 的 Imperial](https://github.com/trebeljahr/quaternius-showcase/tree/e47a86cdc6a7c57ea8c8e515602953da2e24c50e/public/glb/spaceships_pack)。可在同目录 Fantasy-Library/list.json 查看具体版本和路径。
- 中文合成声音使用 Yunyang、Xiaoxiao、Yunjian、Yunxi 和 Xiaoyi。环境音效由程序合成。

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

