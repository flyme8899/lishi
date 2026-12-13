# 地理小册 · 构建源码（完整可复现）

成品在上一层目录（`geo/*.html`），这里是完整源工程：数据、图示、渲染脚本、构建脚本和五章章级课件的源文件。全部原生 JS + 单文件 HTML，无框架、无第三方依赖。

## 文件

| 文件 | 作用 |
|---|---|
| `lessons.js` | 15 节单课数据：`window.LESSONS`，每节含 intro / concept / figure / activity / summary / quiz 六页 |
| `figs.js` | 16 个 SVG 图示（solar / globe / rotate / revolve / map3 / contour / world / terrain / plates / weather / temp / rain / climate / pop / culture / settle），文字走 `foreignObject` 自动换行 |
| `app.js` | 六页渲染、页签、键盘/按钮翻页、quiz 点击判分（正确 `.ok`、错误 `.no`、解析 `.exp`） |
| `styles.css` | 纸感版式与投影适配 |
| `template.html` | 单课骨架，占位 `/*__CSS__*/`、`/*__JS__*/`、`/*__TITLE__*/` |
| `portal.html` | 门户源文件（册次 → 章 → 课时、搜索过滤、hash 路由），构建时复制为 `index.html` |
| `build.py` | 构建脚本：node 解析 `lessons.js` → 逐节注入 → 输出 `site/01.html`…`15.html`，另生成 `catalog.html`、复制门户与五章课件 |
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
- 章节配色：一 #2F5D7C、二 #A9793F、三 #3E7A78、四 #A85A3C、五 #6D5A7A。
- 修改 `lessons.js` / `figs.js` 后重跑 `build.py`，再核对 `SHA256SUMS`。
