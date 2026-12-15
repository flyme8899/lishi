# 浙教版《科学》七年级下册 · 互动课件源码

## 目录
- `decks/`：课件生成器（Python，纯标准库）
  - `common.py` 版式、CSS/JS、导航与考点条、`NAV_ALIAS`
  - `figbase.py` + `figs_bio.py` / `figs_matter.py` / `figs_earth.py` / `figs_make.py`：全部 SVG 图解（参数化，章/课共用同一份）
  - `pages_ch1.py` / `pages_ch2_5.py`：章课件的补充知识页（单课时课件以 `extra=` 复用同一批页面）
  - `ch1.py` / `ch2_5.py`：五章章级课件
  - `lesson_kit.py`：单课时框架（封面/导入/新知/活动/小结），含 `adopt()` 换小标签
  - `l1.py`–`l5.py`：18 个单课时课件
  - `index.py` / `lindex*.py` / `accept.py`：总目录与验收入口
  - `audit2.py` / `audit.py`：知识点覆盖核查
- `_blender/`：Blender 建模脚本（`lib.py` 公共库 + 桃花/分子/天平/地形/打印机）
- `models/`：导出的 GLB（Three.js 直接加载）
- `_tpl/`：`three.js`、`b3d.js`（本地三维查看器与兼容层）

## 重建
```bash
cd decks
python3 ch1.py && python3 ch2_5.py           # 五章章课件
python3 l1.py && python3 l2.py && python3 l3.py && python3 l4.py && python3 l5.py   # 18 个单课时
python3 accept.py                             # 验收入口
python3 audit2.py                             # 章级知识点核查（在项目根执行）
```

## 三维
`_blender/*.py` 用 Blender 4.x 运行，按实物照片比例建模（桃花、氯化钠晶体、托盘天平、等高线地形、FDM 打印机），导出 `models/*.glb`；页面用 `_tpl/b3d.js` 加载，支持旋转/缩放/标注。
