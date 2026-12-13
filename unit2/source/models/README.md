# 第二单元 3D 模型集成说明（refactor-3d-sculta-blender）

本目录为 3D 交互模块重构新增模型资产，流水线：Sculta 参数化形体（真实尺寸、水密校验）+ Blender 4.5 无头脚本细节（浮雕置换 / 铭文 / 铜锈 PBR / 铸造肌理）；都江堰地形为真实 DEM（AWS Open Data Terrarium 瓦片，底层含 SRTM/GMTED）。**本轮未修改 `page.html` / `assets.json` / `build.py`**，现有构建 sha256 校验不受影响；页面接线步骤见文末。

## 器物馆与都江堰（unit2/source/models/，7 件，约 12.9MB）

| 文件 | 器物/工程 | 真实尺寸依据 | 大小 |
|---|---|---|---|
| simuwu-detailed.glb | 司母戊鼎 | 通高 133cm，口长 110cm，口宽 79cm，足高 46cm，重 832.84kg | 2.16MB |
| siyang-detailed.glb | 四羊方尊 | 通高 58.3cm，口沿 52.4×44.4cm，重 34.5kg | 2.43MB |
| ligui-detailed.glb | 利簋 | 通高 28cm，口径 22cm，方座边长 20.2cm | 2.39MB |
| mask-detailed.glb | 三星堆青铜纵目面具 | 总宽 138cm，总高 65cm，柱状凸目长 16cm | 2.37MB |
| oracle-detailed.glb | 龟甲刻辞 | 腹甲长 20.4cm，宽 13.1cm | 2.19MB |
| ding-detailed.glb | 三足双耳圆鼎 | 通高约 50cm 教学合成型（比例锚定毛公鼎公开数据缩放） | 1.20MB |
| dujiangyan-detailed.glb | 都江堰 | 真实 DEM 约 3.2×3.6km，**垂直夸张 1.6×，页面须标注** | 0.14MB |

## 沙盘都城（unit2/source/models/cities/，10 座，约 4.1MB）

二里头 erlitou / 殷墟 yinxu / 镐京 haojing / 洛邑 luoyi / 临淄 linzi / 邯郸 handan / 郢都 yingdu / 咸阳 xianyang / 蓟城 jicheng / 成都 chengdu，各 370–457KB。各城标志性形制：二里头无城墙宫殿台群、殷墟洹河弯穿城王陵隔河、镐京辟雍圆池、洛邑王城+成周双城、临淄大城套小城、邯郸赵王城三连城、郢都水网章华台、咸阳无外郭渭桥跨河、蓟城宫城西北、成都双江锦坊。

坐标口径：米、Y-up、原点地面中心；部件按结构/材质命名，可做部位点选与分步讲解。都江堰命名部件：terrain / yuzui 鱼嘴 / jingangdi 金刚堤 / feishayan 飞沙堰 / baopingkou 宝瓶口 / channels（内江水带较高、外江较低，可做水位升降示意）/ anlan_bridge / erwangmiao。

## 还原边界（页面须注明）

- 纹饰（饕餮/夔龙/云雷/蕉叶等）与龟甲刻辞字形均为**程序化原创风格化构图，非逐笔复刻**；龟甲刻辞整篇为虚构字形示意，不成历史文本，页面须三处注明。利簋铭文字形为现代宋体近似，非金文原形。
- 有机浮雕为近似：四羊方尊羊首、面具面颊眼窝鼻翼曲面、司母戊鼎耳外双虎噬人首/扉棱牛首/足上兽面未建模或仅示意；适合课件展陈与部位讲解，不宣称文物级复刻。
- 圆鼎为教学合成型，非某一实物复制；壁厚为可视性加厚。
- 都江堰：工程位置为教学定位，非测绘坐标；建筑放大示意，无竹笼杩槎与现代闸坝；DEM 为现代地形；垂直夸张 1.6×。
- 沙盘都城为风格化教学复原，非测绘：占地压缩约 10 倍、高度夸张，布局只取标志性形制，民居通型阵列。

## 格式要求

全部为 **Draco 压缩 GLB**，页面加载需 Three.js `DRACOLoader`（含解码器随页打包），或构建时用 glTF-Transform 解码为普通 GLB（体积约增至 2–3 倍）。

## 与仓库口径的张力（待仓库所有者定）

仓库现有口径：只存源码、成品走 CDN、避免二进制大文件重复占体积。本分支把 unit2 模型约 17MB、unit1 模型约 5.8MB（合计约 22.9MB）二进制 GLB 直接入仓，与该口径有张力。备选方案：模型改走 CDN 托管，仓库只保留本说明与引用清单（文件名 + sha256 + CDN 链接），`build.py` 构建时拉取或页面运行时加载。**合并前请所有者二选一确认。**

## 页面接线步骤（下一轮）

1. `page.html` 引入 Three.js GLTFLoader + DRACOLoader（或构建期解码后只用 GLTFLoader）。
2. `assets.json` 新增模型条目：占位标记 → `models/*.glb`，MIME `model/gltf-binary`；`build.py` 现有 base64 内联逻辑可直接复用，但单文件成品将增大约 23MB（base64 膨胀），强烈建议改为 CDN 外链加载。
3. 更新 `assets.json` 的 `source_sha256` 为新成品哈希，并同步 README 成品 CDN 链接。
4. 交互按小册范式：器物馆选件大厅 + 单件展陈（左 3D 右讲解、分步、想一想/记一记、部位点选、人体比例对照、五件真实比例同场对照）；都江堰分步讲鱼嘴分水→飞沙堰排沙→宝瓶口引水并标注垂直夸张；沙盘十城按王朝更替演出定位。
5. 每件展陈页末注明上文还原边界。
