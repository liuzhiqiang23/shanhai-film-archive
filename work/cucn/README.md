# 云游南传 · 南京传媒学院方山主校区

[在线漫游](https://movie.jszzbinfo.cn/cucn/) · [手机二维码](CUCN-QR.png) · [离线网页](../../outputs/CUCN.html)

[![从弘景大道方向俯瞰校园](overview.jpg)](https://movie.jszzbinfo.cn/cucn/)

点选一号门，沿大草坪看向图书馆。切到 A4 湖能看到湖对岸的实验楼。还可以从学生活动中心上空飞进内院看钟塔。选「自动巡游」依次浏览全景和 14 处地点。顶部可切换晴日、落日和夜景。

单指或鼠标左键拖动旋转，双指或滚轮缩放，双指拖动或右键平移。手机上横滑底部地点栏可查看更多。离线使用请先下载完整的 CUCN.html，再用支持 WebGL 2 的浏览器打开。部分设备可能不支持湖面反射或全屏。

## 建模依据与精度

这是弘景大道 3666 号方山主校区的非官方室外三维作品。参照[校方全景和航测图](https://zsb.cucn.edu.cn/home/hotshot/info/id/376/catId/11.html)及[校方 2024 年招生简章的校园照片](https://zsb.cucn.edu.cn/uploads/ueditor/file/20240622/1719026286629592.pdf#page=14)重建。参考照片未打包。各期资料年代不同，建筑外形、层高、南部部分楼群、道路宽度、植被和周边山体市景有艺术估算。未建室内，不能用于测绘或导航。

平面参考 [OpenStreetMap 校园范围](https://www.openstreetmap.org/way/92626953)。[plan.json](plan.json) 是本作品使用的衍生数据库，© OpenStreetMap 贡献者，按 [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) 共享，详见[版权声明](https://www.openstreetmap.org/copyright)。以 118.884°E、31.887°N 为局部原点，向东、向南的角度差分别乘 94550、110900 近似换算为米，再将平面坐标转到草坪轴线方向。edge 为范围，lake 和 lotus 为两片水面，roads 为估算宽度与路径，footprints 为部分建筑的轮廓参考。三维建筑在 campus.js 中按分区构建。

## 本地构建

使用 Node.js 和已安装的 Chrome。在本目录运行以下命令。构建器将 Three.js、许可声明、平面数据及场景打包到一个 HTML 文件，无需在线获取第三方脚本。

```sh
npm install --no-save three@0.187.0 esbuild@0.28.1 playwright-core@1.66.0
node build.cjs
node qa.cjs
node qa.cjs phone
```

测试截图保存在 temp 目录。加上 live 参数会检查线上版本。手机测试模拟触摸和视口尺寸，实际帧率取决于设备。
