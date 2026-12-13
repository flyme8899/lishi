# 七年级上册历史互动课件

2024 年秋季人教版《中国历史》七年级上册第一至第四单元的六页互动课件。四个单元都做成了**单文件 HTML**，下载后可直接用浏览器打开，不需要安装环境。

仓库地址：<https://github.com/flyme8899/lishi>

## 单元一览

| 单元 | 内容 | 成品 | 源码 |
|---|---|---|---|
| 第一单元 | 史前时期：原始社会与中华文明的起源 | [unit1/index.html](unit1/index.html) | [unit1/source/page.html](unit1/source/page.html) |
| 第二单元 | 夏商周时期：奴隶制王朝的更替和向封建社会的过渡 | [unit2/index.html](unit2/index.html) | [unit2/source](unit2/source) |
| 第三单元 | 秦汉时期：统一多民族封建国家的建立和巩固 | [unit3/index.html](unit3/index.html) | 单文件成品 |
| 第四单元 | 三国两晋南北朝时期：政权分立与民族交融 | [unit4/index.html](unit4/index.html) | 单文件成品 |

## 整合站点

`portal/index.html` 是全册入口页源码（七上／七下／八上／八下四个学段框架，已做单元与课时入口）。

## 直接使用

- 点击上表“成品”进入文件页，再点 **Download raw file** 下载。
- 或用 Raw 链接：
  - 第一单元：<https://raw.githubusercontent.com/flyme8899/lishi/main/unit1/index.html>
  - 第二单元：<https://raw.githubusercontent.com/flyme8899/lishi/main/unit2/index.html>
  - 第三单元：<https://raw.githubusercontent.com/flyme8899/lishi/main/unit3/index.html>
  - 第四单元：<https://raw.githubusercontent.com/flyme8899/lishi/main/unit4/index.html>
- 建议使用电脑浏览器，窗口 1600×900 或 1920×1080，横屏展示。
- GitHub 不会直接渲染 HTML 页面，下载后用 Chrome / Edge 打开即可。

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

`unit1/source/page.html` 是源文件，`unit1/source/tex/` 是页面引用的纹理与教学配图。源文件中的图片以 `@image:` 占位，需用内联脚本把图片嵌入后生成 `index.html`。如果只是上课使用，直接打开 `unit1/index.html` 即可。

第 05 页已由互动测评改为教材内容“史前时期 · 文明图鉴”，用古人类演化、原始农耕、文明曙光三个展柜梳理本单元知识。

### 第二单元

`unit2/source/` 保留了拼装源码：

```bash
cd unit2/source
python3 build.py
```

会生成 `page.html`。最终交付的 `unit2/index.html` 已把图片、样式和脚本全部内联。

第 05 页已由互动测评改为教材内容“夏商周 · 文明图鉴”，用王朝更替、制度变革、青铜·甲骨·百家三个展柜梳理本单元知识。

### 第三单元

`unit3/index.html` 是已内联图片、样式和脚本的单文件成品，包含秦统一、汉武帝推恩令、东汉兴衰、丝绸之路与秦汉科技文化等互动页面。

### 第四单元

`unit4/index.html` 是已内联图片、样式和脚本的单文件成品，包含三国鼎立、西晋短暂统一、东晋南朝江南开发、北魏孝文帝改革与民族交融、三国两晋南北朝科技文化等互动页面。

## 版本记录

- **2026-12-14**：第一、二单元成品回退到 Blender 重建前版本（原程序化 3D 模型，器物馆为民居、器物手写几何）；同轮新增 `portal/index.html` 整合站点源码。
- **2026-12-13**：第一、二单元曾改为 Blender 重建模型（器物馆十件器物、两座民居、沙盘城池），该版成品保留在提交 `c6afcd5`，可随时取回对照。

## 说明

- 课件中的教材知识、历史图片与教材内容版权归原出版社及权利人所有。
- 本仓库仅用于教学交流与备课参考，请勿用于商业用途。
- 四个单元均已按 2024 秋人教版教材第一至第四单元校对；如教材版本或学校要求不同，请以本校教材为准。
