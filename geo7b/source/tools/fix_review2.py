#!/usr/bin/env python3
"""2026-12-17 真实浏览器复查第二轮的资产侧修复（与 make_real_a/b/c.py 的
标注放大/内移、layout.py 的白边与折行修复配套）。

- hero7/hero8（第七/八章封面）：make_real_a.py 斜透视原图地形面只占画幅
  中部、标注偏小 -> 裁到地形面并 cover 填满 2000×1333（无白带），
  标题牌与署名在左上/右下内缩 48px 重绘，字号加大。
- hero9/hero10/hero11/map_asia_terrain/jp_fuji 已由生成器直接产出
  填满画幅的新图（标注放大内移、hero10 消除下方白带、亚洲地形图
  纬度刻度内缩且标题框右移、富士山锥体抬高且湖/湾标注落水面），
  不再做 fix_defects.py 的整图内缩（那会留一圈浅色边）。

幂等：处理过的图片带 geo7b-fix2 标记（JPEG comment），重跑自动跳过。
若重跑 make_real_a.py 生成 hero7/hero8，需再跑本脚本。
"""
import pathlib

from PIL import Image, ImageDraw, ImageFont

BASE = pathlib.Path(__file__).resolve().parent.parent
ASSETS = BASE / "assets"
W, H = 2000, 1333
MARK = "geo7b-fix2"
FONTB = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"


def marked(path):
    return MARK in (Image.open(path).info.get("comment", b"") or b"").decode(
        "utf-8", "ignore")


def reframe(name, crop, title, subtitle, credit_text):
    """裁到地形面、cover 填满画幅，标题牌/署名内缩重绘。"""
    path = ASSETS / name
    if marked(path):
        print("skip", name)
        return
    im = Image.open(path).convert("RGB")
    bg = im.getpixel((5, 5))
    d0 = ImageDraw.Draw(im)
    d0.rectangle([40, 40, 980, 235], fill=bg)        # 原标题/副标题
    d0.rectangle([880, 1240, W, H], fill=bg)         # 原署名
    box = im.crop(crop)
    scale = max(W / box.width, H / box.height)       # cover：填满、无白带
    nw, nh = round(box.width * scale), round(box.height * scale)
    canvas = box.resize((nw, nh), Image.LANCZOS).crop(
        ((nw - W) // 2, (nh - H) // 2, (nw - W) // 2 + W, (nh - H) // 2 + H))
    d = ImageDraw.Draw(canvas)
    ft = ImageFont.truetype(FONTB, 68)
    fs = ImageFont.truetype(FONT, 38)
    tw = max(d.textlength(title, font=ft), d.textlength(subtitle, font=fs)) + 60
    d.rounded_rectangle([48, 48, 48 + tw, 48 + 178], radius=24,
                        fill=(255, 255, 255))
    d.text((78, 66), title, font=ft, fill=(23, 50, 74))
    d.text((78, 150), subtitle, font=fs, fill=(70, 84, 96))
    fc = ImageFont.truetype(FONT, 32)
    cw = d.textlength(credit_text, font=fc)
    d.rounded_rectangle([W - 48 - cw - 36, H - 104, W - 48, H - 48],
                        radius=14, fill=(255, 255, 255))
    d.text((W - 48 - cw - 18, H - 92), credit_text, font=fc, fill=(90, 100, 110))
    canvas.save(path, quality=90, comment=MARK.encode())
    print("fixed", name)


def main():
    reframe("hero7.jpg", (300, 140, 1700, 1250), "亚洲地形",
            "高原山地居中 · 平原分布四周",
            "真实高程 DEM 立体渲染 · 垂直夸大 ×55 · 底图: Natural Earth / 高程: Terrarium")
    reframe("hero8.jpg", (300, 140, 1700, 1250), "东亚—北亚地形",
            "俄罗斯远东 · 日本群岛 · 太平洋西岸岛弧",
            "真实高程 DEM 立体渲染 · 垂直夸大 ×45 · 底图: Natural Earth / 高程: Terrarium")


if __name__ == "__main__":
    main()
