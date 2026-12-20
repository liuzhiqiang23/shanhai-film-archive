# 云上校园

5 分 14 秒的三维虚拟航拍。35 个镜头从晴日、落日和暮雨转入夜景、初雪与雪后晴空。保留自然环境声，部分周边街区为艺术创作。

[高清版、手机版及预览](https://github.com/liuzhiqiang23/shanhai-film-archive/releases/tag/campus-flight-v2) · [时间轴](Campus-Flight.txt)

本版只在录制时隐藏门前石墙、草坪和公交站上的校名标识。互动模型不受影响。

从 work/cucn 目录运行，依赖与上一级的航拍脚本一致。中间文件位于 temp/neutral，成片保存在 film。

```powershell
node flight/neutral/fly.cjs render
python flight/neutral/edit.py
python flight/neutral/sound.py
python flight/neutral/edit.py mux
```
