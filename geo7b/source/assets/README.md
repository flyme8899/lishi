# 素材清单

全部被引用素材已随源码提交（49 个文件，1600×1067，约 17MB），构建自包含、零外部热链。

## 来源与性质

- 2026-12-16 全量重做：地图/地形图以真实数据为基础——Natural Earth 50m
  海岸/国界/河流/湖泊矢量 + Terrarium DEM 高程（hillshade 分层设色、
  斜透视立体地势、真实高程剖面，垂直夸张倍数图内注明）；气候区/农业带/
  降水等专题界线为教材示意，图内标注。
- 场景类为实物照片：Wikimedia Commons / NASA 公共领域或 CC 授权，
  作者与许可逐项见 `SOURCES.md`，图内亦有署名。
- 生成器 `../tools/make_real_a.py` / `make_real_b.py` / `make_real_c.py`
  （下载公开数据与授权照片后可重生成；旧 `make_assets.py` 为占位版存档）。
- 7 个 GLB（asia_profile/jp/usa/rift/ant 等）与 `*_bands.json/*_anchors.json`
  未提交、代码零引用，band 页使用剖面示意图；真 3D 交互待补交或重建后另行接入。
- scene_*.png 现为 DEM 真实高程立体地势/剖面渲染。

## 文件（49）

`af_baobab.jpg` `af_village.jpg` `amazon.jpg` `asia_city.jpg` `asia_profile.png` `au_desert.jpg` `au_map.jpg` `au_mine.jpg` `br_amazon.jpg` `br_coffee.jpg` `coffee.jpg` `eu_field.jpg` `eu_pasture.jpg` `eu_table.jpg` `forest_loss.jpg` `hero10.jpg` `hero11.jpg` `hero7.jpg` `hero8.jpg` `hero9.jpg` `in_it.jpg` `in_rain.jpg` `in_rice.jpg` `jp_fuji.jpg` `jp_map.jpg` `jp_port.jpg` `map_africa_climate.jpg` `map_africa_climate.png` `map_asia_climate.png` `map_asia_terrain.png` `map_plates.jpg` `map_plates.png` `map_usa.jpg` `me_city.jpg` `me_dune.jpg` `polar_bear.jpg` `polar_penguin.jpg` `ru_climate.jpg` `ru_rail.jpg` `ru_rig.jpg` `scene_ant.png` `scene_rift.png` `scene_usa.png` `sea_map.jpg` `sea_palm.jpg` `sea_route.jpg` `sea_terrace.jpg` `us_chinatown.jpg` `us_terrain.jpg`

## 说明

- 地图底图为真实海岸/地形数据；专题界线为示意，不作量测依据。
- 素材命名规则：`<区域代号>_<内容>.jpg`，区域代号 jp/sea/in/ru/me/eu/af/au/us/br/polar。
