#!/usr/bin/env python3
"""2026-12-17 五类缺陷的资产侧修复（与 layout.py/gen.py 的版式修复配套）。

- hero7/hero8（第七/八章封面）：斜透视 DEM 大块留白、标注小 -> 裁到内容框放大，
  标题牌与署名在留白角重绘（字号加大），不再贴边。
- hero10（第十章封面）：裁掉底部空白带放大，署名重绘于右下。
- hero9（第九章封面）：指北针/印度洋标注贴边 -> 整图内缩 6% 加安全边。
- 地图类配图（见 MAPS）：边缘经纬标注/指北针/比例尺贴边 -> 整图内缩 4% 加安全边。
- map_asia_terrain：标题牌盖住 65°N -> 抹除原标题牌、补回 65°N，标题移入顶部安全边。
照片类配图图内大字/署名本有内边距，不动；HTML 图注叠压由 layout.py 移出图面解决。

注：hero7/8/9/10、map_asia_terrain 已于 2026-12-17 复查第二轮由生成器
重绘（标注放大内移、不再整图内缩），hero7/8 的重构图见 fix_review2.py；
本脚本的对应条目只对旧图有效。
幂等：处理过的图片带 geo7b-fix1 标记（JPEG comment / PNG text），重跑自动跳过。
原始素材由 make_real_a/b/c.py 生成；若重跑那些生成器，需再跑本脚本。
"""
import pathlib

from PIL import Image, ImageDraw, ImageFont, PngImagePlugin

BASE = pathlib.Path(__file__).resolve().parent.parent
ASSETS = BASE / "assets"
W, H = 2000, 1333
MARK = "geo7b-fix1"
FONTB = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
PAPER = (237, 243, 246)

MAPS = ["map_asia_climate.png", "map_africa_climate.jpg", "map_africa_climate.png",
        "map_plates.jpg", "map_plates.png", "map_usa.jpg", "jp_map.jpg",
        "sea_map.jpg", "sea_route.jpg", "au_map.jpg", "in_rain.jpg",
        "ru_climate.jpg", "ru_rig.jpg", "me_dune.jpg", "us_terrain.jpg",
        "asia_profile.png", "scene_ant.png", "scene_rift.png", "scene_usa.png"]


def marked(im):
    return MARK in (im.info.get("comment", b"") or b"").decode("utf-8", "ignore") \
        or im.info.get("geo7b-fix") == "1"


def save(im, path):
    if path.suffix.lower() == ".png":
        info = PngImagePlugin.PngInfo()
        info.add_text("geo7b-fix", "1")
        im.quantize(colors=256, method=Image.MEDIANCUT).save(
            path, pnginfo=info, optimize=True)  # 量化控体积（地图类可接受）
    else:
        im.save(path, quality=90, comment=MARK.encode())
    print("fixed", path.name)


def inset(im, frac, bg=PAPER):
    nw, nh = round(W * frac), round(H * frac)
    canvas = Image.new("RGB", (W, H), bg)
    canvas.paste(im.resize((nw, nh), Image.LANCZOS), ((W - nw) // 2, (H - nh) // 2))
    return canvas


def credit(d, text, y=H - 58):
    f = ImageFont.truetype(FONT, 30)
    d.text((W - 48 - d.textlength(text, font=f), y), text, font=f, fill=(90, 100, 110))


def reframe(name, crop, title, subtitle, credit_text, erase=()):
    path = ASSETS / name
    im = Image.open(path).convert("RGB")
    if marked(Image.open(path)):
        print("skip", name); return
    bg = im.getpixel((5, 5))
    d0 = ImageDraw.Draw(im)
    for rect in erase:  # 抹除原标题/副标题/指北针，避免裁切后残影
        d0.rectangle(rect, fill=bg)
    box = im.crop(crop)
    scale = min((W - 40) / box.width, (H - 110) / box.height)
    nw, nh = round(box.width * scale), round(box.height * scale)
    canvas = Image.new("RGB", (W, H), bg)
    canvas.paste(box.resize((nw, nh), Image.LANCZOS), ((W - nw) // 2, 24))
    d = ImageDraw.Draw(canvas)
    # 标题牌：左上留白角，白底圆角，字号较原图加大
    ft = ImageFont.truetype(FONTB, 64)
    fs = ImageFont.truetype(FONT, 36)
    tw = max(d.textlength(title, font=ft), d.textlength(subtitle, font=fs)) + 56
    d.rounded_rectangle([36, 36, 36 + tw, 36 + 168], radius=22, fill=(255, 255, 255))
    d.text((64, 52), title, font=ft, fill=(23, 50, 74))
    d.text((64, 134), subtitle, font=fs, fill=(70, 84, 96))
    credit(d, credit_text)
    save(canvas, path)


def fix_asia_terrain():
    path = ASSETS / "map_asia_terrain.png"
    src = Image.open(path)
    if marked(src):
        print("skip", path.name); return
    im = src.convert("RGB")
    d = ImageDraw.Draw(im)
    # 原标题牌盖住左缘 65°N：在牌右侧同纬度处补绘 65°N（带描边），标题牌保留
    im.paste(im.crop((370, 66, 370 + 52, 66 + 42)), (298, 66))  # 盖住残存的 5°N
    f = ImageFont.truetype(FONTB, 36)
    d.text((348, 84), "65°N", font=f, fill=(255, 255, 255),
           stroke_width=4, stroke_fill=(60, 60, 60))
    out = inset(im, 0.94)
    save(out, path)


def main():
    reframe("hero7.jpg", (310, 150, 1700, 1240), "亚洲地形",
            "高原山地居中 · 平原分布四周", "真实高程 DEM 立体渲染 · 底图: Natural Earth / 高程: Terrarium",
            erase=[(40, 40, 920, 245)])
    reframe("hero8.jpg", (310, 150, 1700, 1240), "东亚—北亚地形",
            "俄罗斯远东 · 日本群岛 · 太平洋西岸岛弧", "真实高程 DEM 立体渲染 · 底图: Natural Earth / 高程: Terrarium",
            erase=[(40, 40, 920, 245)])
    reframe("hero10.jpg", (30, 178, 1970, 1195), "北美洲地形",
            "西部高山 · 中部平原 · 东部低山（立体地势）", "底图: Natural Earth / 高程: Terrarium · 立体地势图",
            erase=[(20, 20, 950, 178), (1900, 20, 2000, 178)])
    p = ASSETS / "hero9.jpg"
    if not marked(Image.open(p)):
        save(inset(Image.open(p).convert("RGB"), 0.94), p)
    else:
        print("skip hero9.jpg")
    fix_asia_terrain()
    for name in MAPS:
        p = ASSETS / name
        if marked(Image.open(p)):
            print("skip", name); continue
        save(inset(Image.open(p).convert("RGB"), 0.96), p)


if __name__ == "__main__":
    main()
