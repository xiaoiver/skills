# 地图与旧址定位

先说清楚观众这一镜要认出什么。比如「哈莱姆在曼哈顿北部，舞厅曾在公园以北的这段街上」。只需说明街区关系时，可以停在中景。

## 史料能定位到哪里

- 旧地名、现名、年代和地点类型分开记。用当年报刊、节目单、地标调查或城市档案核对地址，再查现行的道路中心线和街区范围。行政区、统计区与人们口中的街区可能不同。
- 证据只到街区就画范围。只到两个路口就强调街段，说明「旧址所在街段」。证据能支持建筑轮廓或入口时再标得更细。今图定位历史事件时，分别标明事件年代和底图年代。两城的虚线只表示关系，具体路线另找依据。
- 每一层保留发布者、数据集链接、版本或获取日期、坐标系、许可与署名。底图数据、渲染工具和历史依据分别列出。使用外部瓦片时先确认截帧、缓存和署名要求。保留所需的画面署名。

## 把地理数据整理成图层

优先利用工程已有底图。需要逐帧重建时，可用下方脚本读取项目自己的 GeoJSON。将各源先转换为 WGS84 的 `[经度, 纬度]`，保留多面、内环和多段线。核对单位和轴序后再做裁剪、合并与简化。

| properties.kind | 几何 | 用途 |
| --- | --- | --- |
| region | 面 | 补齐最远景里市界以外的陆地。行政边界延伸到河中时先扣除水域 |
| city | 面 | 城区，属性 name 与配置的 focus 相同时高亮 |
| area、park | 面 | 目标街区、能帮助辨认方位的公园 |
| minor、major | 线 | 小路、干道。近景才显现 |
| cross、target | 线 | 两条交叉街、目标道路。精确街段另用投影后的端点加亮 |

**最容易漏的是市界外的土地。** 先取最远景的完整可见范围，向外多留一圈，覆盖相邻县和河对岸。用已知的两岸陆地点、河中点各验一次。检查简化后窄河有没有封死、岛屿有没有消失。街段两端分别检查与目标路及各自横街相接。距离容差按当地数据精度在米制投影里选。用原始线确认位置，简化只作用在绘图副本。

## 例子 · 纽约到萨沃伊舞厅

[纽约市规划局调查，第 69 页](https://www.nyc.gov/assets/planning/download/pdf/plans/malcolm-x-boulevard/mxb.pdf#page=69)与[哥伦比亚大学街区史](https://c250.columbia.edu/c250_celebrates/harlem_history/pe_streets_6.html)可用来核对历史地点。示例定位于 Lenox Avenue 的 West 140th Street 和 West 141st Street 之间。路段中点只用于摆放引线，不能说明当年的入口。

- 远景用 [NYC 五区陆地边界](https://data.cityofnewyork.us/d/gthc-hcne)的 boroname 作 name，配合美国人口普查局 2024 TIGER/Line 的[周边县](https://www2.census.gov/geo/tiger/TIGER2024/COUNTY/)减去[面状水域](https://www2.census.gov/geo/tiger/TIGER2024/AREAWATER/)。背景色显示水域。
- 中景用 [2020 年统计街区](https://data.cityofnewyork.us/d/9nt8-h7nd)的 ntaname 筛选 Harlem 相关面和 Central Park，配合曼哈顿轮廓辨位。现代分区仅辅助定位。
- 近景用 [NYC 街道中心线](https://data.cityofnewyork.us/d/inkn-q76z)。先限定曼哈顿，再把 full_street_name 中连续空白合并，匹配 LENOX AVE、W 140 ST、W 141 ST。检查复线道路选中了哪一侧。示例取东侧车道两个交点，见[镜头配置](../examples/savoy-map.json)的 start、end 和 block。

## 离线逐帧渲染

[脚本](../scripts/map_frames.cjs)和镜头配置随技能提供。地理数据与字体由项目管理。用已有项目的 Node 依赖，或在新地图工作目录里用 Node 22 和本机 Chrome 试跑。准备上述图层的 FeatureCollection，命名为 base.geojson，与镜头配置放在一起。依赖安装在当前工作目录。渲染时只读取本地资源。

```sh
SKILL="${CODEX_HOME:-$HOME/.codex}/skills/jazz-explainer-video"
npm install --no-audit --no-fund --save-exact maplibre-gl@5.13.0 playwright-core@1.56.1
export CHROME_PATH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
cp "$SKILL/examples/savoy-map.json" scene.json
node "$SKILL/scripts/map_frames.cjs" scene.json preview 0 19 68 107 149
node "$SKILL/scripts/map_frames.cjs" scene.json atlas
```

其他系统将 CHROME_PATH 指向可用的 Chromium 或 Chrome。换城市时改数据与 credit、focus、marks 和所有 camera 关键帧。自有样式可以传入 MapLibre 的 layers 数组，数据源名为 local。脚本不加载网络字体、图标或瓦片。用项目的排版层画文字和必要署名，credit 仅随索引保存。

- 镜头起点为局部第 0 帧。以实际口播定关键帧。示例 30 fps 共 150 帧，前 20 帧保持全景，第 68 帧辨认街区，第 107 帧后留给街段说明。offset 是定位点相对于画布中心的像素偏移，向右向下为正。中心插值适合局部街区，跨日期变更线的镜头另行设计。
- 用帧号求相机状态，用 jumpTo 定位，关闭淡变并等 idle，随后在同一状态下截 PNG 和调用 map.project。静止帧复用同一张图。抽帧写 sample.json，全量写 camera.json。按 byFrame[局部帧号].file 读取，勿假设每帧都有同名 PNG。
- 标记坐标以地图左上角为原点，渲染像素比固定为 1。将底图、引线、点、街段置于同一变换内，纸片旋转或缩放也一起做。地名可单独排版，连接点要跟着底图走。英文版只换外层文字时可复用底图。

```js
const { file, points } = index.byFrame[frame - shotStart]
ctx.save()
ctx.translate(left, top)
ctx.scale(boxWidth / index.width, boxHeight / index.height)
ctx.drawImage(images[file], 0, 0)
ctx.beginPath()
ctx.moveTo(...points.start)
ctx.lineTo(...points.end)
ctx.strokeStyle = '#bd4531'
ctx.lineWidth = 15
ctx.stroke()
ctx.restore()
```

验收时同时看全景、中景、终点和转场前后。核对地图方向、地名拼写、两岸、水道及路口顺序。抽查每帧目标位置是否等于画布中心加 offset，前提是所测 marks 坐标也是相机中心。最后缩成手机画面，检查底部署名与字幕，确认街名和引线不挡住定位点。保存数据来源、配置、依赖锁文件、索引和底图，供跨机重建。
