# 七年级上册历史互动课件

2024 年秋季人教版《中国历史》七年级上册第一至第四单元的六页互动课件。四个单元都能构建为**单文件 HTML**，下载后直接用浏览器打开，不需要安装环境。

仓库地址：<https://github.com/flyme8899/lishi>

## 单元一览

| 单元 | 内容 | 成品（CDN） | 源码 |
|---|---|---|---|
| 第一单元 | 史前时期：原始社会与中华文明的起源 | [unit1/index.html](unit1/index.html) | [unit1/source/page.html](unit1/source/page.html) |
| 第二单元 | 夏商周时期：奴隶制王朝的更替和向封建社会的过渡 | [unit2/index.html](unit2/index.html) | [unit2/source](unit2/source) |
| 第三单元 | 秦汉时期：统一多民族封建国家的建立和巩固 | <https://aka.doubaocdn.com/s/Cqy6pMLjnr> | [unit3/source](unit3/source) |
| 第四单元 | 三国两晋南北朝时期：政权分立与民族交融 | <https://aka.doubaocdn.com/s/X8dNGJk5fO> | [unit4/source](unit4/source) |

第三、四单元仓库里只保留源码，成品通过上面的 CDN 链接发布。

## 整合站点

`portal/index.html` 是全册入口页源码（七上／七下／八上／八下四个学段框架，已做单元与课时入口）。

## 直接使用

- 第一、二单元：点开 `unit*/index.html`，再点 **Download raw file**。
- 第三、四单元：直接用上表 CDN 链接。
- 建议使用电脑浏览器，窗口 1600×900 或 1920×1080，横屏展示。
- GitHub 不会直接渲染 HTML 页面。

## 页面预览

### 第一单元

![第一单元预览](unit1/preview.jpg)

### 第二单元

![第二单元预览](unit2/preview.jpg)

### 第三单元

![第三单元预览](unit3/preview.jpg)

### 第四单元

![第四单元预览](unit4/preview.jpg)

## 源码说明

### 第一单元

`unit1/source/page.html` 是源文件，`unit1/source/tex/` 是页面引用的纹理与教学配图（图片以 `@image:` 占位，需内联后生成成品）。

### 第二单元

`unit2/source/` 保留拼装源码：

```bash
cd unit2/source
python3 build.py
```

### 第三、四单元

两个单元已由成品反解为可重建的源码，结构相同：

```
unit3/source/
├── page.html      # 页面模板，图片位置为 @@TEX001@@ 这类占位标记
├── assets.json    # 占位标记 → tex 文件、MIME 类型；含原成品 sha256
├── tex/           # 23 张原始素材（第四单元 13 张）
└── build.py       # 构建脚本
```

```bash
cd unit3/source
python3 build.py     # 生成 unit3/index.html，并自动比对 sha256
```

构建脚本会校验产物哈希；如与原成品不一致会直接报错。

第 05 页均为教材内容“文明图鉴”（第一单元为史前时期，第二单元为夏商周），不是互动测评。

## 版本记录

- **2026-12-14**：第三、四单元反解为源码，仓库只留源码、成品改为 CDN 发布；新增 `portal/index.html` 整合站点源码。
- **2026-12-14**：第一、二单元回退到 Blender 重建前版本（原程序化 3D 模型）。
- **2026-12-13**：第一、二单元曾改为 Blender 重建模型（器物馆十件器物、两座民居、沙盘城池），该版成品保留在提交 `c6afcd5`，可随时取回对照。

## 说明

- 课件中的教材知识、历史图片与教材内容版权归原出版社及权利人所有。
- 本仓库仅用于教学交流与备课参考，请勿用于商业用途。
- 四个单元均已按 2024 秋人教版教材第一至第四单元校对；如教材版本或学校要求不同，请以本校教材为准。
