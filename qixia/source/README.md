# 七年级下册 · 历史互动课件源码

23 课 × 5 屏单课 + 3 个单元章课件 + 学科首页式目录。整模块重做版：
每课一个互动模块（地图/流程动画、赵州桥敞肩拱与北京城中轴线伪 3D 剖切示意），
章课件与单课套用同一模块（单一来源），分步卡与舞台热点联动高亮，
动画可播放/暂停/进度拖动/重置。版面对齐 main 历史七上统一版面
（纸面 #F6F1E7、白卡圆角 18、历史红 #B23A2E、衬线标题、44px 面包屑、
课件导航 78px/页签 16.2px 圆角 999）。手机单列堆叠、触控 ≥44px。

## 构建

```bash
cd qixia/source
python3 build.py   # 输出 site/：index + unit1-3 + lesson01-23，共 27 页
```

仅 Python 标准库。无外部字体/脚本，无热链；封面与单课配图为 Wikimedia 授权实拍/公版古画（assets/img，署名见 assets/SOURCES.md，图注在 photos.py）；互动地图为
程序化原创示意（非文物、原画或测绘复原），页面内已注明还原边界。

## 文件

| 文件 | 作用 |
|---|---|
| `lessons_data.py` | 23 课数据（L/L2/L3 + E 教材要点 92 条） |
| `modules_a.py` | 第 1–7 课互动模块（SVG 动画舞台 + 分步讲解） |
| `modules_b.py` | 第 8–14 课互动模块 |
| `modules_c.py` | 第 15–23 课互动模块 |
| `layout.py` | 统一版面 CSS/JS（对齐七上） |
| `photos.py` + `assets/` | 23 课配图 + 三单元封面实拍与署名来源 |
| `build.py` | 构建器 |

## 验收

preview：https://flyme8899.github.io/lishi/preview/history7b/
验收通过前不合并、不激活历史七下预留位。
