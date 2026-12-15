# 源码与重建

## 源码包

| 项 | 值 |
|---|---|
| 文件 | `七年级下册科学课件源码.zip` |
| 大小 | 1,397,868 字节（约 1.33 MiB） |
| 文件数 | 44 |
| SHA-256 | `0342f9d62a7d51f05d9a15cb0a2722f4f48164c18f81138a869e35afb9a8ed9a` |
| 下载 | https://aka.doubaocdn.com/s/AhkFtcn8SW |

包内目录：

```
decks/     课件生成器（common / figbase / figs_* / pages_* / ch* / l1–l5 / lesson_kit / accept / audit）
_blender/  Blender 建模脚本（lib + 桃花、氯化钠晶体、托盘天平、等高线地形、FDM 打印机）
models/    导出的 GLB（5 个，Three.js 直接加载）
_tpl/      three.js 与 b3d.js（本地三维查看器 + 兼容层）
README-源码说明.md
```

## 获取与校验

```bash
python3 tools/fetch_source.py            # 下载 → 校验 SHA-256 → 解压到 ./source
python3 tools/fetch_source.py --check    # 只校验已有压缩包
```

## 重建

```bash
cd source/decks
python3 ch1.py && python3 ch2_5.py                    # 五章章级课件
python3 l1.py && python3 l2.py && python3 l3.py \
      && python3 l4.py && python3 l5.py                # 18 个单课时课件
python3 accept.py                                      # 验收入口
python3 audit2.py                                      # 章级知识点核查（在项目根执行）
```

三维模型由 `_blender/*.py` 在 Blender 4.x 中生成并导出到 `models/`，比例依据实物照片；修改模型后重新导出即可，页面无需改动。

## 关于提交方式

本仓库的本次提交通过 GitHub MCP 的文本接口完成，单次只能内联文本内容，5.3 MB 的 GLB 与 1.4 MB 的压缩包无法作为文本内联，因此源码以**可校验归档 + 获取脚本**的形式提供。

如需把源码以文件形式直接入库，在本地执行：

```bash
git clone https://github.com/flyme8899/lishi.git && cd lishi
git checkout science7b-source
unzip 七年级下册科学课件源码.zip -d science7b
git add science7b && git commit -m "science7b: add full source" && git push
```

解压后 `science7b/decks/` 与上述重建命令中的路径一一对应。
