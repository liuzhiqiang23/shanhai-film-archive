# 翠曜星仪

[在线体验](https://movie.jszzbinfo.cn/jade-stage/) · [离线单页](../../outputs/Jade-Stage.html)

在支持 WebGL 2 的浏览器中打开下载的 HTML 即可使用。手动选中一个模式会锁定该模式，点随机按钮可重新开启自动切换。选择本地 GLB 后，点「返回星仪」即可退出预览。

进入本目录，在 Node.js 下运行以下命令。构建结果为当前目录的 Jade-Stage.html，发布版副本放在仓库的 outputs 目录。

```sh
npm install --no-save three@0.187.0 esbuild@0.28.1 playwright-core@1.66.0
node build.cjs
node test.cjs
```

测试需要本机安装 Chrome。测试会生成本地截图，并用程序构建的静态和带动画 GLB 检查加载与切换。Three.js 的 MIT 许可已内嵌到离线单页。
