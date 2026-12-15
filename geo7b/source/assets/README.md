# 素材清单

二进制素材（教材扫描图、实景照片、三维渲染图、glTF 模型）未随源码提交，按下列清单放入 `assets/` 即可构建。

## 单课课件（15 课，46 个文件）

区域照片：`jp_fuji.jpg` `jp_port.jpg` `jp_school.jpg` `jp_map.jpg` `sea_map.jpg` `sea_palm.jpg` `sea_route.jpg` `sea_terrace.jpg` `in_city.jpg` `in_farm.jpg` `in_it.jpg` `in_rain.jpg` `in_rice.jpg` `ru_climate.jpg` `ru_rail.jpg` `ru_rig.jpg` `ru_wheat.jpg` `me_city.jpg` `me_desert.jpg` `me_dune.jpg` `eu_field.jpg` `eu_pasture.jpg` `eu_table.jpg` `af_village.jpg` `af_baobab.jpg` `af_falls.jpg` `au_desert.jpg` `au_mine.jpg` `au_map.jpg` `us_chinatown.jpg` `us_terrain.jpg` `br_amazon.jpg` `br_coffee.jpg` `polar_bear.jpg` `polar_penguin.jpg` `polar_north.jpg` `polar_south.jpg` `asia_city.jpg`

地图与示意：`map_asia_terrain.png` `map_asia_climate.png` `map_africa_climate.jpg` `map_plates.jpg` `asia_profile.png` `scene_usa.png` `scene_rift.png` `scene_ant.png`

## 章节课件（39 个文件）

封面与配图：`hero7.jpg` `hero8.jpg` `hero9.jpg` `hero10.jpg` `hero11.jpg` `amazon.jpg` `coffee.jpg` `polarbear.jpg` `forest_layer.jpg` `forest_layer.png` `forest_loss.jpg` `map_africa_climate.png` `map_usa.jpg` `map_usa.png` `map_asia_terrain.png` `map_asia_climate.png` `map_plates.png` `asia_profile.png` `scene_jp.png` `scene_usa.png` `scene_rift.png` `scene_ant.png`

三维资产：`asia_profile.glb` `asia_profile2.glb` `asia_profile3.glb` `jp.glb` `usa.glb` `rift.glb` `ant.glb`，配套分层数据 `*_bands.json` `*_anchors.json`（已随源码提交）。

## 说明

- 地图类图片按教材原图重绘或扫描件裁切，比例尺与图例随图内嵌。
- 三维剖面图由 `blender/` 下脚本按真实高程数据建模后以 CYCLES + CPU 渲染，非手绘示意。
- 素材命名规则：`<区域代号>_<内容>.jpg`，区域代号 jp/sea/in/ru/me/eu/af/au/us/br/polar。
