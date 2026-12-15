# 七年级下册 · 互动课件（2026-12）

三单元均为单文件 HTML（1920×1080 固定画布，6 屏翻页，Three.js 3D 文物馆，Blender 实物建模）。

## 在线地址

| 单元 | 内容 | 地址 |
| --- | --- | --- |
| 第一单元 | 隋唐时期：繁荣与开放的时代 | https://aka.doubaocdn.com/s/fdJKcuVr6f |
| 第二单元 | 辽宋夏金元时期：民族关系发展和社会变化 | https://aka.doubaocdn.com/s/UrJ3BiGqkA |
| 第三单元 | 明清时期：统一多民族国家的巩固与发展 | https://aka.doubaocdn.com/s/kXdDhb60AI |

## 六屏结构

1. 单元首页：标题、四个年份、七课索引、单元主图
2. 时空定位：政权分期 + 分段比例时间轴（事件点可点击）
3. 制度/政治主线
4. 并立、边疆与对外关系
5. 经济、科技与文化
6. 3D 文物馆：可旋转、缩放、热点讲解、观察任务

## 3D 模型（Blender 4.5 建模）

- 赵州桥（第一单元）：span 37.02 m、矢高 7.23 m、28 道拱券
- 三彩骆驼载乐俑（第一单元）：8 名乐工、三彩鞍毯
- 泥活字版（第二单元）：252 枚泥活字、木托盘、印纸
- 水浮式指南针（第二单元）：铜盘、瓷碗、水面、磁针
- 青花缠枝莲纹梅瓶（第三单元）：lathe 回转体 + 青花纹样贴图

模型导出为 JSON（顶点/法线/UV/顶点色/base64），页面内联 three.js r160 离线渲染。

## 源码位置

本地工程：`/home/user/Doubao/chats/38459660029831938/l7x/`
- `unit1_v2.html` + `build_unit1.py`
- `unit2_body.html` / `unit3_body.html` + `build_units.py` + `viewer_tpl.js`
- `blender/build_*.py`、`blib.py`
- `out/*.json`、`out/七下第*.html`
