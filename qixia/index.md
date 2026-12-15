# 七年级下册 · 课时目录与互动课件

## 入口

- 七下入口页：https://aka.doubaocdn.com/s/Ytq371m3i5

结构：册次 → 单元 → 课时。单元表头旁只有一个「单元课件」入口（第一单元 11 屏，第二、三单元各 7 屏）；表头下方是本单元 7 个单课时（每课 4 屏：导入 / 时空定位 / 核心考点 / 当堂检测）。八上、八下保留空位。

## 单元课件（七下）

| 单元 | 屏数 | 链接 | 页面结构 |
|---|---|---|---|
| 第一单元 隋唐时期 | 11 | https://aka.doubaocdn.com/s/Tp0zyLhIPp | 首页 / 时空定位 / 隋·运河 / 唐·盛世 / 唐·经济 / 由盛转衰 / 民族·交融 / 唐蕃·东渡·西行 / 海路与东亚 / 科技·文化 / 3D 文物馆 |
| 第二单元 辽宋夏金元 | 7 | https://aka.doubaocdn.com/s/ajFvCeJPks | 首页 / 时空定位 / 北宋·集权 / 并立·对峙 / 经济·科技 / 元·大一统 / 3D 文物馆 |
| 第三单元 明清 | 7 | https://aka.doubaocdn.com/s/xsnmp0K5wF | 首页 / 时空定位 / 明朝 / 明亡清兴 / 清朝 / 经济·文化 / 3D 文物馆 |

## 单课时（21 课）

第一单元：01 Bbdgg7EdvF｜02 Z0yTdWFIKp｜03 FIPGxOkfLh｜04 TMQvcKDlHK｜05 UHbi8QHwz4｜06 fPIRZLVSkZ｜07 Zv0IyNGiZe

第二单元：08 2nhlv8c4cs｜09 JuI8zY53QX｜10 hjAIEP3OCE｜11 KL4viIbst4｜12 r5KgJxMSZT｜13 flqPjcUKYI｜14 4Ghud5kagw

第三单元：15 Vat6BcK7m9｜16 bVhKg9nX7v｜17 gskCqydlEZ｜18 oZJPzkU0SU｜19 66YGOTGevd｜20 u8J1ZUEcbP｜21 SD1sER3Dos

（单课时链接前缀 https://aka.doubaocdn.com/s/）

## 源码与构建

本地工程 `l7x/`：

- 第一单元：`unit1_v2.html`（旧 6 屏模板）+ `sec_u1.py`（新增 5 屏文案）+ `ext_css.py`（扩展屏样式）+ `patch_u1.py`（抽屏 / 重编号 / 改导航 / 注入交互）+ `build_v3.py` → `unit1_v3.html` → 产物
- 第二、三单元：`unit2_body.html` / `unit2_js.js`、`unit3_body.html` / `unit3_js.js` + `viewer_tpl.js` + `build_units.py`
- 单课时：`lessons/data.py` + `lessons/build.py`；入口页：`build_index.py`

构建：`python3 patch_u1.py && python3 build_v3.py`｜`python3 build_units.py`｜`python3 build_index.py`

## 本轮修订

- 第一单元 6 → 11 屏：唐·经济、由盛转衰、民族·交融、海路与东亚、科技·文化。
- 第二单元新增「元·大一统」：统一进程、中书省 / 枢密院 / 御史台 / 宣政院、行省制、边疆三机构、四等人制、驿站与马可·波罗、回族。
- 第三单元新增「明亡清兴」：明末三重危机、张居正一条鞭法、李自成与1644、后金—满洲—大清、吴三桂引清军入关、八旗制度；补 1421 迁都北京。
- 版式：正文约 17px，卡片撞满并对齐底栏，修复裁切与进度条溢出；桌面端统一 `fit()` 等比缩放居中，手机端（≤900px）取消缩放、卡片单列。
