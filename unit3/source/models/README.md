# 第三单元 3D 模型集成说明（refactor-3d-sculta-blender）

流水线同 unit1/unit2：Sculta 参数化形体（真实尺寸、水密校验）+ Blender 4.5 无头脚本细节（程序化 PBR / 位移噪声 / Draco 导出）。**已完成页面接线**：秦统一页（跪射俑、长城烽火台段）、汉武帝页（丝路驼队）、东汉页（地动仪），小册式展陈（左 3D 右讲解 / 分步 / 点部位 / 想一想 / 记一记 / 还原边界）。

| 文件 | 器物/场景 | 尺寸依据 | 大小 |
|---|---|---|---|
| warrior-detailed.glb | 兵马俑跪射俑 | 通高约121.6cm（实物约120cm），踏板58×66cm | 1.32MB |
| wall-detailed.glb | 秦长城烽火台段 | 墙段约31m、墙高约6.5m、烽火台约11m（教学量级） | 1.36MB |
| silkroad-detailed.glb | 丝绸之路驼队 | 双峰驼峰顶约2.15m，牵驼人约1.7m | 0.98MB |
| seismoscope-detailed.glb | 张衡地动仪 | 径190cm（径八尺），通高约218cm含底座 | 0.84MB |

坐标：米、Y-up；部件命名可点选（warrior: base/legs_robe/torso/armor_plates/arms_hands/head/hair_topknot；wall: terrain/wall_body/parapet/beacon_tower/firewood 等；silkroad: camel_lead/packs_lead/camel_second/handler/dune_base；seismoscope: plinth/vessel/lid/dragons/balls/toads，balls 独立节点供落丸动画）。

## 还原边界（页面已注明）
- 跪射俑：有机人体近似，面部手指块面提示；弓弦缺失（实物木弓已朽）；甲片方片阵列示意，非逐件复刻。
- 长城：夯土版筑（非明砖墙），风格化复原非遗址实测；垛口小屋推测形制；地形非真实 DEM。
- 驼队：有机形近似，无毛发肌肉细节；人物服饰示意；静态错步。
- 地动仪：原器已佚，依现代复原形象，复原有争议；内部机构未建模；落丸为页面动画示意。
- 纹理均为程序化原创风格化，非扫描/临摹。

加载：Three.js + GLTFLoader/DRACOLoader（r160 全局版，Draco wasm 内联）注入页尾，模型经 assets.json `@@MOD@@` 占位 data URI 内联。build.py 与 unit1/unit2 对齐为通用版（按 assets.json file/mime 内联）。

## 文物展厅已移除（2026-12-14 所有者决定）

「文物展厅」栏已按所有者指令从页面移除，展陈不再接线；本目录模型文件保留为未接线资产，供后续使用。成品不再内联本目录模型。
