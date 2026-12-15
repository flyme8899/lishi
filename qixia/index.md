# 七年级下册 · 课时目录与互动课件

## 入口

- 七下入口页（三单元 + 21 课时）：https://aka.doubaocdn.com/s/ReAsLhAxf7
- 上一版入口页：https://aka.doubaocdn.com/s/TDMSVFD0ib

结构：册次 → 单元 → 课时。每个单元表头旁只有一个入口「单元课件」（第一单元 11 屏，第二、三单元各 7 屏）；表头下方是该单元 7 个单课时（4 屏：导入 / 时空定位 / 核心考点 / 当堂检测）。八上、八下保留空位。

## 单元课件（七下）

| 单元 | 屏数 | 链接 | 页面结构 |
|---|---|---|---|
| 第一单元 隋唐时期 | 11 | https://aka.doubaocdn.com/s/Tp0zyLhIPp | 首页 / 时空定位 / 隋·运河 / 唐·盛世 / 唐·经济 / 由盛转衰 / 民族·交融 / 唐蕃·东渡·西行 / 海路与东亚 / 科技·文化 / 3D 文物馆 |
| 第二单元 辽宋夏金元 | 7 | https://aka.doubaocdn.com/s/2qov49Lwtz | 首页 / 时空定位 / 北宋·集权 / 并立·对峙 / 经济·科技 / 元·大一统 / 3D 文物馆 |
| 第三单元 明清 | 7 | https://aka.doubaocdn.com/s/OV7vX9YEeK | 首页 / 时空定位 / 明朝 / 明亡清兴 / 清朝 / 经济·文化 / 3D 文物馆 |

## 单课时（21 课，每课 4 屏）

第一单元：01 Bbdgg7EdvF｜02 Z0yTdWFIKp｜03 FIPGxOkfLh｜04 TMQvcKDlHK｜05 UHbi8QHwz4｜06 fPIRZLVSkZ｜07 Zv0IyNGiZe

第二单元：08 2nhlv8c4cs｜09 JuI8zY53QX｜10 hjAIEP3OCE｜11 KL4viIbst4｜12 r5KgJxMSZT｜13 flqPjcUKYI｜14 4Ghud5kagw

第三单元：15 Vat6BcK7m9｜16 bVhKg9nX7v｜17 gskCqydlEZ｜18 oZJPzkU0SU｜19 66YGOTGevd｜20 u8J1ZUEcbP｜21 SD1sER3Dos

（单课时链接前缀 https://aka.doubaocdn.com/s/）

## 源码与构建

本地工程：`l7x/`

- 第一单元：`unit1_v2.html`（旧 6 屏模板）+ `sec_u1.py`（新增 5 屏文案）+ `ext_css.py`（扩展屏样式）+ `patch_u1.py`（抽屏、重编号、改导航与 3D 索引、注入交互）+ `build_v3.py` → `unit1_v3.html` → `out/七下第一单元_隋唐_v3.html`
- 第二、三单元：`unit2_body.html` / `unit2_js.js`、`unit3_body.html` / `unit3_js.js` + `viewer_tpl.js` + `build_units.py`
- 单课时：`lessons/data.py` + `lessons/build.py`
- 入口页：`build_index.py`（`out/七下课时目录.html`）、`build_portal.py`（四册门户）

构建：`python3 patch_u1.py && python3 build_v3.py`｜`python3 build_units.py`｜`python3 build_index.py`

## 本轮内容修订

- 第一单元由 6 屏扩为 11 屏：新增「唐·经济」「由盛转衰」「民族·交融」「海路与东亚」「科技·文化」，补入曲辕犁/筒车、坊市制、安史之乱（755—763）与黄巢—朱温—五代十国、突厥/回纥/渤海/吐蕃/南诏五种连接方式、新罗/日本/大食/波斯与广州航线、雕版印刷/火药/大衍历/唐本草与唐诗文。
- 第二单元新增「元·大一统」：1206—1279 统一进程、中书省/枢密院/御史台/宣政院、行省 10 个与省制开端、澎湖巡检司、北庭都元帅府、宣慰使司都元帅府、四等人制、驿站与马可·波罗、回族形成。
- 第三单元新增「明亡清兴」：明末党争/财政/民变、张居正一条鞭法、李自成「均田免粮」与大顺、1616 后金—1635 满洲—1636 大清、吴三桂引清军入关、八旗制度；并补 1421 迁都北京。
- 版式：正文字号上调（正文约 17px，投屏 1366×768 可读），卡片改为撑满并底栏对齐，修复文字裁切与进度条标签溢出；390/430 手机端无横向溢出，导航换行显示。
