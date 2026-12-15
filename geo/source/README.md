# 地理小册 · 构建源码（完整可复现）

成品在上一层目录（`geo/*.html`），这里是完整源工程：数据、图示、渲染脚本、构建脚本和五章章级课件的源文件。全部原生 JS + 单文件 HTML，无框架、无第三方依赖。

## 文件

| 文件 | 作用 |
|---|---|
| `lessons.js` | 15 节单课数据：`window.LESSONS`，每节含 intro / concept / figure / activity / summary / quiz 六页 |
| `figs.js` | 16 个 SVG 图示（solar / globe / rotate / revolve / map3 / contour / world / terrain / plates / weather / temp / rain / climate / pop / culture / settle），文字走 `foreignObject` 自动换行 |
| `app.js` | 六页渲染、页签、键盘/按钮翻页、quiz 点击判分（正确 `.ok`、错误 `.no`、解析 `.exp`） |
| `styles.css` | 统一设计（纸 #F6F1E7 点/网格纹 / 卡 #FFFDF8 / 墨 #2B2620 / 地理 accent #2E7D5B、圆角 18、影 0 10px 30px rgba(60,45,20,.10)、衬线标题、胶囊按钮、44px 顶栏）与投影/手机适配 |
| `template.html` | 单课骨架（顶栏「初中三年」→`../`、面包屑 门户/地理/本章），占位 `/*__CSS__*/`、`/*__JS__*/`、`/*__TITLE__*/` |
| `portal.html` | 学科首页源文件（顶栏/面包屑、hero、五章章节卡含课时链接、册次、搜索过滤、hash 路由），构建时复制为 `index.html` |
| `build.py` | 构建脚本：node 解析 `lessons.js` → 逐节注入 → 输出 `site/01.html`…`15.html`，另生成与学科首页同版式（hero 带 + 章节卡）的 `catalog.html`、复制学科首页；五章课件构建时注入 44px 顶栏/面包屑与统一壳样式（令牌/胶囊按钮/页签/卡片/滑杆 accent-color；源课件本体内容与 3D/交互代码不改） |
| `decks/` | 五章章级课件源文件（第一至第五章六页课件），构建时按“第X章”中文数字映射复制为 `ch1.html`…`ch5.html` |
| `decks/assets/` | 章课件配图与地形模型（44 件，约 8.6MB）：原 `media.doubao.com` 热链已下载入库并压缩（图片最长边 1280/贴图 2048），课件以相对路径 `assets/…` 引用，构建时复制到成品 `geo/assets/`，离线可用 |

## 重建步骤

```bash
cd source
python3 build.py        # 产物写入 source/site/
```

依赖 `python3` 与 `node`。`build.py` 先按 `../地理第*课件/*六页课件.html` 找五章源文件；仓库里没有该层级目录，会自动回退到本目录 `decks/*.html`，再按“第一章…第五章”顺序复制（脚本内用中文数字映射，避免字符串排序错位）。

重建后把 `source/site/*.html` 覆盖到 `geo/` 即得到成品目录；`site/` 内的 22 个文件与本仓库 `geo/` 下的文件逐字节一致（可用 `SHA256SUMS` 核对）。

## 约定

- 单课固定六页：导入 / 新知 / 读图 / 活动 / 小结 / 检测。
- 图示文字一律用 `foreignObject` + HTML 文本，不用 SVG `<text>` 直接排中文，避免定宽裁切。
- 统一设计（全学科同令牌）：纸 #F6F1E7（细点+极淡网格）、卡 #FFFDF8、墨 #2B2620、次级 #6F6557、线 #E3D9C8、圆角 18、影 0 10px 30px rgba(60,45,20,.10)、衬线标题（"Noto Serif SC","Songti SC",serif）、胶囊按钮（primary accent 填充 / ghost 描边）、chips 浅色胶囊、顶栏/面包屑 44px，地理 accent #2E7D5B（五章不再各用一色）。学科首页为 accent 渐变 hero 带（图标+学科名/册别+统计 chips）+ 章节卡（编号徽章+课时行）。
- 修改 `lessons.js` / `figs.js` 后重跑 `build.py`，再核对 `SHA256SUMS`。
