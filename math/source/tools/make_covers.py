# -*- coding: utf-8 -*-
"""数学六章封面：程序化原创图形（1200x480），无照片、无小字。
用法：python3 make_covers.py  -> 写 ../img/ch1..6.jpg 与 ../../ch1..6.jpg
依赖 Pillow（仅重新生成封面时需要，build.py 本身不依赖）。
"""
import math, os
from PIL import Image, ImageDraw, ImageFont

S = 2  # 超采样
W, H = 1200 * S, 480 * S
DEEP = (94, 59, 130); ACC = (122, 79, 163); LITE = (151, 115, 184)
PALE = (196, 168, 220); GOLD = (201, 162, 39); CREAM = (255, 253, 248)
SERIF = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"
SANS = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"

def font(path, size): return ImageFont.truetype(path, size * S)
def xy(v): return v * S

def base(tint):
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img, "RGBA")
    top, bot = tint
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)))
    for gx in range(30, 1200, 44):          # 纸面点阵
        for gy in range(26, 480, 44):
            d.ellipse([xy(gx-2), xy(gy-2), xy(gx+2), xy(gy+2)], fill=(122, 79, 163, 42))
    for r, a in ((300, 46), (215, 60)):     # 右上同心圆纹
        d.ellipse([xy(1200-r), xy(-r+70), xy(1200+r), xy(r+70)], outline=(122, 79, 163, a), width=xy(2))
    return img, d

def text(d, pos, s, f, fill, anchor="mm"):
    d.text((xy(pos[0]), xy(pos[1])), s, font=f, fill=fill, anchor=anchor)

def line(d, pts, fill, w=5):
    d.line([(xy(x), xy(y)) for x, y in pts], fill=fill, width=xy(w), joint="curve")

def dot(d, x, y, r, fill):
    d.ellipse([xy(x-r), xy(y-r), xy(x+r), xy(y+r)], fill=fill)

def ring(d, x, y, r, fill, w=5):
    d.ellipse([xy(x-r), xy(y-r), xy(x+r), xy(y+r)], outline=fill, width=xy(w))

# 1 有理数：数轴
def ch1():
    img, d = base(((243, 233, 247), (226, 208, 240)))
    y = 258
    line(d, [(90, y), (1110, y)], DEEP, 7)
    line(d, [(1072, y-20), (1112, y), (1072, y+20)], DEEP, 7)
    f = font(SANS, 44)
    for i, n in enumerate(range(-4, 5)):
        x = 600 + n * 118
        line(d, [(x, y-22), (x, y+22)], DEEP, 6)
        text(d, (x, y+72), str(n), f, DEEP)
        dot(d, x, y, 13, GOLD if n == 0 else ACC)
    for n, c in ((-3, LITE), (2, GOLD)):    # 相反数弧
        x = 600 + n * 118
        d.arc([xy(min(x,600)), xy(y-150), xy(max(x,600)), xy(y+6)], 180, 360, fill=c+(255,), width=xy(6))
    text(d, (600, 92), "−  ·  0  ·  +", font(SERIF, 62), ACC)
    return img

# 2 有理数的运算：运算符号牌 + 乘方塔
def ch2():
    img, d = base(((240, 230, 248), (219, 198, 238)))
    ops = [("+", 255, 185, ACC), ("−", 425, 300, LITE), ("×", 640, 158, DEEP), ("÷", 845, 300, ACC)]
    for s, x, y, c in ops:
        dot(d, x, y, 88, c)
        ring(d, x, y, 88, CREAM, 5)
        text(d, (x, y-6), s, font(SANS, 118), CREAM)
    text(d, (1045, 215), "2", font(SERIF, 150), DEEP)
    text(d, (1120, 128), "3", font(SERIF, 84), GOLD)
    line(d, [(150, 420), (1050, 420)], PALE, 4)
    for x in (215, 425, 640, 845):
        dot(d, x, 420, 8, GOLD)
    return img

# 3 实数：√ 与平方数方块
def ch3():
    img, d = base(((244, 235, 246), (228, 210, 240)))
    text(d, (330, 245), "√", font(SERIF, 330), DEEP)
    text(d, (545, 205), "2", font(SERIF, 150), ACC)
    line(d, [(455, 118), (640, 118)], ACC, 9)
    # 1² 2² 3² 方块阶梯
    x0, yb = 730, 400
    for i, (n, c) in enumerate(((1, PALE), (2, LITE), (3, ACC))):
        s = n * 62
        x = x0 + i * 148
        d.rounded_rectangle([xy(x), xy(yb-s), xy(x+s), xy(yb)], radius=xy(10), fill=c)
        text(d, (x+s/2, yb-s/2-4), str(n*n), font(SANS, 52), CREAM)
    ring(d, 1055, 105, 52, GOLD, 6)
    dot(d, 1055, 105, 12, GOLD)
    return img

# 4 代数式：字母牌与多项式
def ch4():
    img, d = base(((241, 231, 248), (221, 200, 239)))
    tiles = [("x", 240, 200, ACC, -6), ("y", 440, 300, LITE, 5), ("a", 640, 185, DEEP, -4), ("b", 835, 300, ACC, 6)]
    for s, x, y, c, rot in tiles:
        tile = Image.new("RGBA", (xy(190), xy(190)), (0, 0, 0, 0))
        td = ImageDraw.Draw(tile)
        td.rounded_rectangle([xy(6), xy(6), xy(184), xy(184)], radius=xy(26), fill=c+(255,), outline=CREAM+(255,), width=xy(5))
        td.text((xy(95), xy(88)), s, font=font(SERIF, 118), fill=CREAM, anchor="mm")
        tile = tile.rotate(rot, resample=Image.BICUBIC, expand=True)
        img.paste(tile, (xy(x)-tile.width//2, xy(y)-tile.height//2), tile)
    d = ImageDraw.Draw(img, "RGBA")
    text(d, (1045, 210), "x²", font(SERIF, 104), GOLD)
    line(d, [(140, 425), (1060, 425)], PALE, 4)
    for x in (240, 440, 640, 835, 1045):
        dot(d, x, 425, 8, GOLD)
    return img

# 5 一元一次方程：天平
def ch5():
    img, d = base(((243, 234, 247), (224, 205, 241)))
    cx = 600
    line(d, [(cx, 120), (cx, 372)], DEEP, 10)
    line(d, [(cx-70, 408), (cx+70, 408)], DEEP, 12)
    line(d, [(cx, 372), (cx-58, 408)], DEEP, 8); line(d, [(cx, 372), (cx+58, 408)], DEEP, 8)
    dot(d, cx, 120, 20, GOLD)
    line(d, [(235, 120), (965, 120)], DEEP, 9)          # 横梁
    for px in (235, 965):                                # 吊绳与盘
        line(d, [(px, 120), (px-105, 268)], ACC, 5); line(d, [(px, 120), (px+105, 268)], ACC, 5)
        d.chord([xy(px-125), xy(238), xy(px+125), xy(330)], 0, 180, fill=LITE)
        line(d, [(px-125, 284), (px+125, 284)], DEEP, 6)
    d.rounded_rectangle([xy(160), xy(168), xy(310), xy(272)], radius=xy(18), fill=ACC)
    text(d, (235, 212), "x", font(SERIF, 92), CREAM)
    for i, (dx, dy) in enumerate(((-62, 0), (0, -34), (62, 0))):  # 砝码
        d.rounded_rectangle([xy(965+dx-42), xy(196+dy), xy(965+dx+42), xy(272+dy)], radius=xy(14),
                            fill=GOLD if i == 1 else DEEP)
    text(d, (cx, 62), "=", font(SANS, 72), ACC)
    return img

# 6 图形的初步知识：立体图形线框
def ch6():
    img, d = base(((240, 231, 248), (218, 197, 238)))
    # 立方体
    a, b, o = (170, 300), (340, 300), (70, -78)
    sq = [(a[0], a[1]), (b[0], a[1]), (b[0], a[1]-170), (a[0], a[1]-170)]
    sq2 = [(x+o[0], y+o[1]) for x, y in sq]
    for pts in (sq+[sq[0]], sq2+[sq2[0]]):
        line(d, pts, DEEP, 7)
    for p, q in zip(sq, sq2):
        line(d, [p, q], DEEP, 7)
    # 圆柱
    x, y, rx, ry, h = 640, 150, 105, 34, 215
    d.ellipse([xy(x-rx), xy(y-ry), xy(x+rx), xy(y+ry)], outline=ACC, width=xy(7))
    line(d, [(x-rx, y), (x-rx, y+h)], ACC, 7); line(d, [(x+rx, y), (x+rx, y+h)], ACC, 7)
    d.arc([xy(x-rx), xy(y+h-ry), xy(x+rx), xy(y+h+ry)], 0, 180, fill=ACC, width=xy(7))
    d.arc([xy(x-rx), xy(y+h-ry), xy(x+rx), xy(y+h+ry)], 180, 360, fill=PALE, width=xy(5))
    # 球
    ring(d, 950, 235, 118, LITE, 7)
    d.ellipse([xy(950-118), xy(235-42), xy(950+118), xy(235+42)], outline=PALE, width=xy(5))
    d.ellipse([xy(950-42), xy(235-118), xy(950+42), xy(235+118)], outline=PALE, width=xy(5))
    dot(d, 950, 235, 10, GOLD)
    # 角弧
    line(d, [(120, 425), (330, 425)], GOLD, 6); line(d, [(120, 425), (255, 320)], GOLD, 6)
    d.arc([xy(120-72), xy(425-72), xy(120+72), xy(425+72)], 322, 360, fill=GOLD, width=xy(6))
    return img

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    img_dir = os.path.join(here, "..", "img")
    site_dir = os.path.join(here, "..", "..")
    for i, fn in enumerate((ch1, ch2, ch3, ch4, ch5, ch6), 1):
        im = fn().resize((1200, 480), Image.LANCZOS)
        for dst in (os.path.join(img_dir, "ch%d.jpg" % i), os.path.join(site_dir, "ch%d.jpg" % i)):
            im.save(dst, quality=88)
            print(dst, os.path.getsize(dst))
