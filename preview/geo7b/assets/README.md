# 素材清单

全部被引用素材已随源码提交（49 个文件，约 2.8MB），构建自包含、零外部热链。

## 来源与性质

- 原二进制素材（教材扫描图、实景照片、三维渲染图）未入库，章图原为外部热链，
  已于 2026-12-16 清理：未用热链键删除，其余改本地 `assets/` 路径。
- 现图为程序化原创补图（生成器 `../tools/make_assets.py`，可重生成）：
  地图/剖面/scene 类为原创示意底图+标注；照片类为插画示意，图面标注「示意」。
- 照片质感如需提升：放同名有授权原图覆盖对应文件即可，代码无需改动。
- 7 个 GLB（asia_profile/jp/usa/rift/ant 等）与 `*_bands.json/*_anchors.json`
  未提交、代码零引用，band 页使用剖面示意图；真 3D 交互待补交或重建后另行接入。
- `blender/` 渲染脚本未提交，scene_*.png 现为程序化剖面示意，非三维渲染。

## 文件（49）

`af_baobab.jpg` `af_village.jpg` `amazon.jpg` `asia_city.jpg` `asia_profile.png` `au_desert.jpg` `au_map.jpg` `au_mine.jpg` `br_amazon.jpg` `br_coffee.jpg` `coffee.jpg` `eu_field.jpg` `eu_pasture.jpg` `eu_table.jpg` `forest_loss.jpg` `hero10.jpg` `hero11.jpg` `hero7.jpg` `hero8.jpg` `hero9.jpg` `in_it.jpg` `in_rain.jpg` `in_rice.jpg` `jp_fuji.jpg` `jp_map.jpg` `jp_port.jpg` `map_africa_climate.jpg` `map_africa_climate.png` `map_asia_climate.png` `map_asia_terrain.png` `map_plates.jpg` `map_plates.png` `map_usa.jpg` `me_city.jpg` `me_dune.jpg` `polar_bear.jpg` `polar_penguin.jpg` `ru_climate.jpg` `ru_rail.jpg` `ru_rig.jpg` `scene_ant.png` `scene_rift.png` `scene_usa.png` `sea_map.jpg` `sea_palm.jpg` `sea_route.jpg` `sea_terrace.jpg` `us_chinatown.jpg` `us_terrain.jpg`

## 说明

- 地图为原创示意重绘，非教材扫描件；比例为示意，不作量测依据。
- 素材命名规则：`<区域代号>_<内容>.jpg`，区域代号 jp/sea/in/ru/me/eu/af/au/us/br/polar。
