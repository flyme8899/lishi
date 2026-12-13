# 地理小册 · 构建源码

成品在上一层目录（`geo/*.html`），这里是可复现的源文件。全部为原生 JS + 单文件 HTML，无框架、无第三方依赖。

## 文件

| 文件 | 作用 |
|---|---|
| `lessons.js` | 15 节单课的数据源：`window.LESSONS`，每节含 intro / concept / figure / activity / summary / quiz 六页内容 |
| `figs.js` | 16 个 SVG 图示（solar / globe / rotate / revolve / map3 / contour / world / terrain / plates / weather / temp / rain / climate / pop / culture / settle），卡片文字走 `foreignObject` 自动换行 |
| `app.js` | 六页渲染、页签、键盘/按钮翻页、quiz 点击判分（正确 `.ok`、错误 `.no`、解析 `.exp`） |
| `styles.css` | 纸感版式与投影适配 |
| `template.html` | 单课骨架，占位 `/*__CSS__*/`、`/*__JS__*/`、`/*__TITLE__*/` |
| `portal.html` | 门户源文件（册次 → 章 → 课时、搜索过滤、hash 路由 `#/qishang`、`#/lesson/N`、`#/chap/N`），构建时复制为 `index.html` |
| `build.py` | 构建脚本：用 node 解析 `lessons.js` → 逐节注入 JSON → 输出 `site/01.html`…`15.html`，复制门户，生成 `catalog.html` |
| `unit_lessons.js` | 历史单元总结数据，**已不参与当前构建**，仅留档 |

## 重建步骤

```bash
# 依赖：python3、node
python3 build.py        # 产物写入 ./site/
```

`build.py` 会从脚本所在目录的**上一级**按 `地理第*课件/` 通配查找五份章级六页课件，命名为 `ch1.html`…`ch5.html`，按“第一章…第五章”顺序复制（脚本内用中文数字映射，避免字符串排序错位）。

因此重建前需保证同级存在以下五个目录（每个含一份 `*六页课件.html`）：

```
地理第一章 地球课件/
地理第二章 地图课件/
地理第三章 陆地和海洋课件/
地理第四章 天气与气候课件/
地理第五章 居民与聚落课件/
```

若目录结构不同，改 `build.py` 里 `chsrc = glob.glob(...)` 的路径即可；只要 `outdir / "ch%d.html"` 复制成功，其余步骤不依赖这些源文件。

## 约定

- 单课固定六页：导入 / 新知 / 读图 / 活动 / 小结 / 检测。
- 图示文字一律用 `foreignObject` + HTML 文本，不用 SVG `<text>` 直接排中文，避免定宽裁切。
- 章节配色：一 #2F5D7C、二 #A9793F、三 #3E7A78、四 #A85A3C、五 #6D5A7A。
- 修改后重跑 `build.py`，再核对 `SHA256SUMS`。
