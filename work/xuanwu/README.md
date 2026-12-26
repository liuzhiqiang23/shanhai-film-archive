# 玄武湖 · 金陵湖上漫游

[在线漫游](https://movie.jszzbinfo.cn/xuanwu/?v=lake2) · [画舫跟拍](https://movie.jszzbinfo.cn/xuanwu/?view=13&v=lake2) · [闻鸡亭夜雨](https://movie.jszzbinfo.cn/xuanwu/?view=5&time=night&weather=rain&v=lake2) · [手机二维码](Xuanwu-QR.png) · [单文件离线版](../../outputs/Xuanwu.html)

从五洲上空看湖岸，沿樱桥穿过花林，或把视线降到水边。点「画舫」随船前行，手动拖动就能停下跟拍。底栏可横滑，共 14 个视角。点「巡游」会自动切换地点，点「净景」能收起面板。

用鼠标左键或单指旋转，右键或双指平移，滚轮或双指捏合缩放。可组合白昼、落日、入夜与晴空、听雨、落雪。手机默认优先流畅，点「切高清」会重载场景，保留地点、时段和天气。浏览器需支持 WebGL 2。

点「听湖」启用合成湖水、风和鸟鸣，可从本机选择配乐文件。音频只在当前设备播放，网页没有内置第三方歌曲。切换画质后如需配乐，请重新选择本地文件。

## 建模范围

湖面、岛屿、路网、桥线与建筑轮廓来自 [OpenStreetMap 贡献者](https://www.openstreetmap.org/copyright)。以东经 118.795°、北纬 32.0725° 为局部原点，单位为米。地图经过简化和避让处理，派生数据 [park.json](data/park.json) 按 [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) 提供。近景参考[景区导览图](https://www.xuanwuhu.net/UploadFile/20260921023237.pdf)、[梁洲](https://www.xuanwuhu.net/lyzn/lyzn.aspx?mtt=51)、[芳桥](https://xuanwuhu.net/lyzn/lyzn.aspx?mtt=44)和[玄武门照片](https://dp.pconline.com.cn/dphoto/list_4859189.html)。照片仅用于观察。

建筑高度缺失处使用估算。地标细节、远景楼群、树种、花期、地形与人船运动经过艺术化处理。这里的景观不用于导航或测量。樱花和荷花可以同景，雪天隐藏荷塘花叶。

## 本地构建

在本目录使用 Node.js。已有的 park.json 足够构建网页，无需重新获取地图。

```sh
npm install --no-save three@0.187.0 esbuild@0.28.1 playwright-core@1.66.0
node build.cjs
```

直接打开生成的 index.html 即可。已装 Chrome 时可运行 `node check.cjs` 或 `node check.cjs phone` 检查本地页面，截图写在上一级目录。添加 `live` 会检查在线页面。手机测试使用浏览器模拟触屏和视口。

如需重新准备地图，安装 Shapely 2.x，将 [OSM 区域导出](https://api.openstreetmap.org/api/0.6/map?bbox=118.773,32.055,118.818,32.092) 放在上一级目录并命名为 lake.osm，再运行 `python map.py`。脚本基于当前数据的玄武湖关系和岛屿顺序，更新地图后要复核坐标与桥线。

## 资源

人物使用 [Avatar Studio](https://github.com/memoriesrohit/avatar-studio/tree/2fd9ec82fbe1613d40ae38aadcca3f410725f740) 的 Mei、Ethan、Hannah、Leo，保留 [MIT 许可](actors/NOTICE.txt)。打包网页也内含 Three.js 和人物许可。

[Poly Haven CC0](https://polyhaven.com/license) 材质已转换为 WebP，包括[沥青](https://polyhaven.com/a/asphalt_02)、[砖](https://polyhaven.com/a/red_brick_03)、[草地](https://polyhaven.com/a/grass_ground)、[路面](https://polyhaven.com/a/concrete_pavement)、[云天](https://polyhaven.com/a/kloofendal_48d_partly_cloudy_puresky)、[陶瓦](https://polyhaven.com/a/clay_roof_tiles)、[树皮](https://polyhaven.com/a/bark_willow_02)与[墙面](https://polyhaven.com/a/beige_wall_001)。每套 nxy-r 纹理的红绿通道保存法线分量，蓝通道保存粗糙度。
