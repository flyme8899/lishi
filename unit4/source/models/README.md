# 第四单元 3D 模型集成说明（refactor-3d-sculta-blender）

流水线同 unit1/unit2：Sculta 参数化形体（水密校验）+ Blender 4.5 无头脚本细节（程序化 PBR / 位移噪声 / Draco 导出）。**已完成页面接线**：三国鼎立页（赤壁楼船）、北朝页（云冈大佛），小册式展陈（左 3D 右讲解 / 分步 / 点部位 / 想一想 / 记一记 / 还原边界）。

| 文件 | 场景 | 尺寸依据 | 大小 |
|---|---|---|---|
| louchuan-detailed.glb | 赤壁楼船 | 船长约30m、宽约7.4m（教学量级估计） | 0.43MB |
| yungang-detailed.glb | 云冈大佛 | 主佛坐高13.7m（第20窟口径），崖壁19×23m | 0.50MB |

坐标：米、Y-up；部件命名可点选（louchuan: hull/towers/windows/mast/rigging/sail/banners/oars/water_base；yungang: cliff/buddha/halo_mandorla/small_niche_buddhas）。

## 还原边界（页面已注明）
- 楼船：三国楼船无实物存世，据汉代楼船传统推测复原；硬帆为后世回溯示意；旗帜纹样程序化原创无字；无内部舱室。
- 云冈：雕塑高度简化，无五官衣纹雕刻；第20窟现状露天，保留龛形属教学合成；崖壁非实测崖面；勿把窟体量级标到佛身。
- 纹理均为程序化原创风格化，非逐笔复刻。

加载：Three.js + GLTFLoader/DRACOLoader（r160 全局版，Draco wasm 内联）注入页尾，模型经 assets.json `@@MOD@@` 占位 data URI 内联。build.py 与 unit1/unit2 对齐为通用版。

## 文物展厅已移除（2026-12-14 所有者决定）

「文物展厅」栏已按所有者指令从页面移除，展陈不再接线；本目录模型文件保留为未接线资产，供后续使用。成品不再内联本目录模型。
