# 源码与重建

源码已全部入库本目录，无需下载压缩包，无外部热链。

```
decks/     课件生成器（common / figbase / figs_* / pages_* / ch* / l1–l5 / lesson_kit / index / accept / audit）
_blender/  Blender 建模脚本（lib + 桃花、氯化钠晶体、托盘天平、等高线地形、FDM 打印机）
models/    导出的 GLB（5 个已入库：peach_flower / molecule_salt / balance / terrain / printer）
_tpl/      three.js 与 b3d.js（本地三维查看器 + 兼容层）
assets/covers/  五章封面 ch1–ch5.jpg（实物照片，Wikimedia Commons CC BY-SA，见下）
tools/     make_covers.py 封面生成器
```

## 重建

```bash
cd science7b/decks
python3 ch1.py && python3 ch2_5.py                    # 五章章级课件
python3 l1.py && python3 l2.py && python3 l3.py \
      && python3 l4.py && python3 l5.py                # 18 个单课时课件
python3 index.py                                       # 课程总目录
python3 accept.py                                      # 验收入口（本地相对链接）
python3 audit2.py                                      # 章级知识点核查
```

构建产物输出到 `science7b/` 的上级目录（各章课件目录、`单课时课件 七年级下册/`），
页面为独立单文件 HTML，样式、脚本、插图与 GLB 全部内联，断网可用。

封面重生成：`python3 science7b/tools/make_covers.py`（需 Pillow）。

三维模型由 `_blender/*.py` 在 Blender 4.x 中生成并导出到 `models/`；
修改模型后重新导出 GLB 再重跑生成器即可，页面无需改动。

## 封面照片出处（CC BY-SA，裁切调色后使用）

- ch1 桃花：Terragio67, *Peach flowers 21 March 2022.jpg*, CC BY-SA 4.0
- ch2 食盐晶体：Edal Anton Lefterov, *Common-salt.jpg*, CC BY-SA 3.0
- ch3 双盘天平：Lilly M, *Simple balance scales-02.jpg*, CC BY-SA 3.0
- ch4 大峡谷地层：Rigel, *Grand Canyon 20060612.jpg*, CC BY-SA 3.0
- ch5 3D 打印机：ITMO University, *ITMO 3D Print.jpg*, CC BY-SA 4.0

均经 Wikimedia Commons 下载，焦点裁切、调色并加统一叠层；再分发须保留署名并沿用相同/兼容许可。生成脚本 `tools/make_covers.py` 头注释含完整出处。
