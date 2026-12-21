# 云上校园 · 4K 60 帧

[影片与局部对比](https://github.com/liuzhiqiang23/shanhai-film-archive/releases/tag/campus-uhd60-v3) · [35 个镜头时间轴](../neutral/Campus-Flight.txt)

三维校园虚拟航拍，周边部分街区为艺术创作。全片 314 秒。源画面以 1/60 秒步长计算，共 19,140 帧，五次各一秒的叠化后输出 18,840 帧。复用上一版的 AAC 音轨和章节。

录制脚本在临时目录构建离线版本，不修改互动网页。调整了材质法线、外墙色差、玻璃、阴影、局部遮蔽、湖面和雨天反射。录制使用 3840 × 2160 画布、半浮点渲染目标和浏览器 AVC 固定量化中间文件。成片为 HEVC Main 10、BT.709 SDR。中间文件为 8 位，成片的 10 位编码不代表原生 10 位采集或 HDR。

## 运行

从 work/cucn 运行。需要 Node.js、three、playwright-core、esbuild、ws、Chrome、Python、含 libass、zscale、NVENC 的 FFmpeg、ffprobe 和兼容显卡。Node 模块需能从当前目录解析，外置模块可设置 NODE_PATH。使用空的 temp/uhd 目录重新制作，分批中断后可复用其中已完成的镜头。请留出约 50 GB 空间。

将 v2 的 Campus-Flight-Music-HD.mp4 放入 film 目录，提供章节和声音。准备与上一版相同的中文字体。

~~~powershell
New-Item -ItemType Directory -Force temp/neutral,temp/uhd
python -B -c "import sys;sys.path.insert(0,'flight/neutral');import music_edit;music_edit.labels()"
python -B flight/uhd/batch.py
python -B flight/uhd/assemble.py
~~~

可选的局部对比使用 Pillow、NumPy、SciPy，还需要自行准备有权使用的双声道 48 kHz 浮点音频 temp/neutral/music.wav，长度至少 30 秒。运行 python -B flight/uhd/compare.py。左侧放大上一版的 480 × 480 裁切，右侧展示相同位置的 960 × 960 原生像素。两版时间采样不同，运动对象可能存在位置差异。

全画幅样片可在完成合成并准备上述声音文件后运行 python -B flight/uhd/sample.py 生成。它从四个成片镜头选取 8、8、8 和 6 秒，视频流直接复制。

## 四季剪辑版

[升级版成片](https://github.com/liuzhiqiang23/shanhai-film-archive/releases/tag/campus-seasons-4k60-v4) 沿用 314 秒音轨，分成 36 个镜头。在准备好上述依赖、声音和字幕文件后，运行以下命令。

~~~powershell
python -B flight/uhd/edition.py
python -B flight/uhd/deliver.py
~~~

完整工程会通过 render.py 和 study.py 在 temp 下生成临时脚本。edition.py 重新渲染全部镜头，deliver.py 用 NVENC P7 编码并复制原配乐版的音轨。成片位于 film/Campus-Seasons-4K60.mp4。请在全新的 temp/reel 目录中制作，崩溃后可从已完成的镜头继续。封面使用深度图重建的白模明暗，转入彩色材质。林荫道增加秋色和草丛，图书馆镜头降低高度。球场增加四组投光灯、看台座椅和球网，夜景之后叠化到雪景。

镜头设计参考 [TTLJS 的南京邮电大学校园短片](https://www.douyin.com/video/7721602162777754915)。本片使用自己的 Three.js 校园模型，没有剪入参考视频内容。可选的四镜头构图测试使用 study.py render 和 autumn.py，需要上述 music.wav 和 ambience.wav。
