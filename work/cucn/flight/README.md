# 云游南传 · 方山上空

本片用南京传媒学院方山主校区的三维模型模拟无人机拍摄。片长 5 分 14 秒，共 35 个镜头，覆盖模型中的 32 个观景点。花园北街、公园南街、艺文街和南苑街为创作场景。城市与校园布局经过简化，影像不用于实地导航。

[下载成片](https://github.com/liuzhiqiang23/shanhai-film-archive/releases/tag/cucn-flight-v1) · [查看时间轴](CUCN-Flight.txt) · [浏览互动模型](https://movie.jszzbinfo.cn/cucn/)

从上一级目录运行。使用 Chrome、Node.js、Three.js 0.187、esbuild、playwright-core、Python 3、NumPy、SciPy 及带 libass 和 NVENC 的 FFmpeg。字幕使用 Windows 上的华文中宋和微软雅黑。渲染需要 WebGL 2 和 WebCodecs H.264 编码。先用 preview 查看机位，再进行正式录制。

```powershell
node flight/fly.cjs preview
node flight/fly.cjs render 1 2 3 4 6 7 8 10 11 12 13 14 15 16 17 18
node flight/fly.cjs render 0 5 20 21 22 23 24 25 26 28 29 30 32 33 34
node flight/fly.cjs render 9 19 27 31
python flight/edit.py
python flight/sound.py
python flight/edit.py mux
```

每段使用固定 30 帧时间步。shots.json 保存景名、时长、天气、光照和两端机位，机位包括观察目标、距离、方位角和俯角。edit.py 定义剪辑顺序、章节和字幕。sound.py 合成风声、钟声、鸟鸣、水声、雨声与车流。临时文件位于 temp/flight，成片保存在 film。