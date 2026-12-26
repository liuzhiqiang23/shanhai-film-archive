# 玄武湖 · 金陵湖上漫游

[在线漫游](https://movie.jszzbinfo.cn/xuanwu/?v=lake4) · [画舫跟拍](https://movie.jszzbinfo.cn/xuanwu/?view=13&v=lake4) · [闻鸡亭夜雨](https://movie.jszzbinfo.cn/xuanwu/?view=5&time=night&weather=rain&v=lake4) · [手机二维码](Xuanwu-QR.png) · [单文件离线版](../../outputs/Xuanwu.html)

从五洲上空看湖岸，沿樱桥穿过花林，或把视线降到水边。点「画舫」随船前行，手动拖动就能停下跟拍。底栏可横滑，共 17 个视角。点「巡游」会自动切换地点，点「净景」能收起面板。

用鼠标左键或单指旋转，右键或双指平移，滚轮或双指捏合缩放。可组合白昼、落日、入夜与晴空、听雨、落雪。手机默认优先流畅，点「切高清」会重载场景，保留地点、时段和天气。浏览器需支持 WebGL 2。

点「听湖」启用合成湖水、风和鸟鸣，可从本机选择配乐文件。音频只在当前设备播放，网页没有内置第三方歌曲。切换画质后如需配乐，请重新选择本地文件。

## 推荐视角

- [芳桥落日](https://movie.jszzbinfo.cn/xuanwu/?view=4&quality=high&v=lake4)可以看桥上行人、水面反射和湖西的楼群。[紫峰夜景](https://movie.jszzbinfo.cn/xuanwu/?view=10&time=night&quality=high&v=lake4)能看清分段塔冠、立面灯带和临湖倒影。
- [菱洲眺望钟山](https://movie.jszzbinfo.cn/xuanwu/?view=8&time=day&v=lake4)可以对照山脊与湖岸。[樱洲花径](https://movie.jszzbinfo.cn/xuanwu/?view=14&time=day&v=lake4)和[环洲柳岸](https://movie.jszzbinfo.cn/xuanwu/?view=15&v=lake4)是步行高度的镜头。
- 近景树木分层构建树根、主干、侧枝与叶簇，垂柳另有随风摆动的枝条。六套游客模型支持步行、停留和交谈，头部沿用原始颜色贴图。近景有 22 个面部控制通道，支持眼神移动、眨眼和嘴型变化，远处用简化模型。沿岸从地图提取 497 段步行路线，人物路线和人流均为模拟。

- [湖畔小叙](https://movie.jszzbinfo.cn/xuanwu/?view=16&time=day&quality=high&v=lake4)展示交替手势和对视。切换到[湖边夜雨](https://movie.jszzbinfo.cn/xuanwu/?view=16&time=night&weather=rain&v=lake4)可以看握伞和夜间灯光。交谈为动作模拟，没有录制对白。

![芳桥互动网页截图](bridge.jpg)

## 建模范围

湖面、岛屿、路网、桥线与建筑轮廓来自 [OpenStreetMap 贡献者](https://www.openstreetmap.org/copyright)。以东经 118.795°、北纬 32.0725° 为局部原点，单位为米。地图经过简化和避让处理，派生数据 [park.json](data/park.json) 按 [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) 提供。近景参考[景区导览图](https://www.xuanwuhu.net/UploadFile/20260921023237.pdf)、[梁洲](https://www.xuanwuhu.net/lyzn/lyzn.aspx?mtt=51)、[芳桥](https://xuanwuhu.net/lyzn/lyzn.aspx?mtt=44)和[玄武门照片](https://dp.pconline.com.cn/dphoto/list_4859189.html)。照片仅用于观察。

湖东钟山的地形数据取自 [AWS 上的 Mapzen Terrain Tiles](https://registry.opendata.aws/terrain-tiles/)，按 32 米间距重采样，山脚与道路衔接处经过平滑处理。[来源说明](https://github.com/tilezen/joerd/blob/master/docs/attribution.md) · Mapzen. Global GMTED2010 and SRTM terrain data courtesy of the U.S. Geological Survey.

紫峰造型参考[摩天大楼博物馆的资料](https://www.skyscraper.org/supertall/building/zifeng-tower/)。湖西双塔沿用两块地图轮廓，增加横向分带、层叠屋顶与玻璃反光。参考[南京鼓楼天际线研究](https://www.seu.edu.cn/2013/0624/c124a51788/page.htm)区分远楼密度。建筑高度缺失处使用估算。西侧缺失的街区另存于 [district.json](data/district.json)，由 district.py 生成，沿用与底图相同的 ODbL 许可。新增 167 个体块仅用来表现城市背景，与现场楼栋不一一对应。地标细节、远景楼群、树种、花期、地形与人船运动经过艺术化处理。这里的景观不用于导航或测量。樱花和荷花可以同景，雪天隐藏荷塘花叶。

## 本地构建

在本目录使用 Node.js。已附带 data 目录中的地形、地图和路线数据，可直接构建网页，无需重新获取地图。

```sh
npm install --no-save three@0.187.0 esbuild@0.28.1 playwright-core@1.66.0
node build.cjs
```

直接打开生成的 index.html 即可。已装 Chrome 时可运行 `node check.cjs` 或 `node check.cjs phone` 检查本地页面，截图写在上一级目录。添加 `live` 会检查在线页面。手机测试使用浏览器模拟触屏和视口。

如需重新准备地图，安装 Shapely 2.x，将 [OSM 区域导出](https://api.openstreetmap.org/api/0.6/map?bbox=118.773,32.055,118.818,32.092) 放在上一级目录并命名为 lake.osm，再运行 `python map.py`。脚本基于当前数据的玄武湖关系和岛屿顺序，更新地图后要复核坐标与桥线，并运行 `python promenades.py` 更新路线。高程文件已随工程附带，重新获取时需安装 NumPy、Pillow、requests 并运行 `python terrain.py`。

画质实测使用 `node measure.cjs`。脚本在 Chrome 创建 1920 × 1080 视口，按 2 倍像素密度绘制，先检查实际渲染缓冲与倒影分辨率均为 3840 × 2160，然后测量六个固定视角的浏览器帧间隔。可加 `hd` 测 1080p，或加 `live` 验证线上版本。帧率取决于设备、浏览器与供电状态，测量只代表互动体验。网页按屏幕实际尺寸和像素密度适配。

## 制作参考

按[地形与布景的分层流程](https://x.com/eridots/status/2134743892641890668)先调整地形，再布置林冠。参考[程序化城市案例](https://x.com/EpicVogel/status/2135074158677557334)区分建筑体块和立面材质，结合[枝叶生成思路](https://x.com/SamGCoder/status/2134942908642189581)和[水面着色案例](https://x.com/wobsobby/status/2135856472932368562)改进近岸效果。网页运行在 Three.js 中。

## 资源

人物使用 [Avatar Studio](https://github.com/memoriesrohit/avatar-studio/tree/2fd9ec82fbe1613d40ae38aadcca3f410725f740) 的 Mei、Ethan、Hannah、Leo、Emma、Carlos，保留 [MIT 许可](actors/NOTICE.txt)。打包网页也内含 Three.js 和人物许可。

用 [Poly Haven](https://polyhaven.com/license) 的 [island_tree_01](https://polyhaven.com/a/island_tree_01)、[island_tree_02](https://polyhaven.com/a/island_tree_02) 和 [tree_small_02](https://polyhaven.com/a/tree_small_02) 生成多角度树冠图集。近景使用 [shrub_02](https://polyhaven.com/a/shrub_02) 和 [shrub_03](https://polyhaven.com/a/shrub_03) 的枝叶网格与贴图，分区显示。资源均为 CC0。

工程已附带可用的模型和图集。可选的预处理脚本 `characters.py` 读取上级 avatars 目录的六个原始 GLB 并调用 FFmpeg。`canopy.py` 读取上级 botany 目录的同名 1K glTF、二进制文件和 JPG 贴图，使用 NumPy、Pillow 与 ModernGL 生成图集。下载网页源码并构建时无需运行这些脚本。

[Poly Haven CC0](https://polyhaven.com/license) 材质已转换为 WebP，包括[沥青](https://polyhaven.com/a/asphalt_02)、[砖](https://polyhaven.com/a/red_brick_03)、[草地](https://polyhaven.com/a/grass_ground)、[路面](https://polyhaven.com/a/concrete_pavement)、[云天](https://polyhaven.com/a/kloofendal_48d_partly_cloudy_puresky)、[陶瓦](https://polyhaven.com/a/clay_roof_tiles)、[树皮](https://polyhaven.com/a/bark_willow_02)与[墙面](https://polyhaven.com/a/beige_wall_001)。每套 nxy-r 纹理的红绿通道保存法线分量，蓝通道保存粗糙度。
