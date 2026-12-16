# -*- coding: utf-8 -*-
"""程序化原创生成五章封面 assets/covers/ch1-5.jpg（无外部图源）。"""
import math
import os
import random

from PIL import Image, ImageDraw

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   'assets', 'covers')
W, H = 1200, 800


def gradient(top, bottom):
    img = Image.new('RGB', (W, H), top)
    d = ImageDraw.Draw(img, 'RGBA')
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)],
               fill=tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3)))
    return img, d


def ch1():
    img, d = gradient((214, 240, 232), (250, 226, 224))
    random.seed(1)
    for _ in range(26):  # 枝条与叶
        x, y = random.uniform(0, W), random.uniform(0, H)
        d.ellipse([x, y, x + 90, y + 34], fill=(70, 150, 105, 70))
    cx, cy = 600, 400
    for k in range(5):  # 五瓣桃花
        a = -math.pi / 2 + k * 2 * math.pi / 5
        px, py = cx + 190 * math.cos(a), cy + 190 * math.sin(a)
        d.ellipse([px - 150, py - 150, px + 150, py + 150],
                  fill=(244, 150, 170, 235), outline=(205, 95, 125, 255), width=5)
    d.ellipse([cx - 70, cy - 70, cx + 70, cy + 70], fill=(252, 214, 120, 255))
    for k in range(28):  # 雄蕊
        a = k * 2 * math.pi / 28
        x2, y2 = cx + 115 * math.cos(a), cy + 115 * math.sin(a)
        d.line([(cx, cy), (x2, y2)], fill=(190, 90, 110, 255), width=4)
        d.ellipse([x2 - 9, y2 - 9, x2 + 9, y2 + 9], fill=(160, 60, 85, 255))
    return img


def ch2():
    img, d = gradient((18, 48, 92), (32, 96, 150))
    random.seed(2)
    for _ in range(90):  # 微粒
        x, y, r = random.uniform(0, W), random.uniform(0, H), random.uniform(4, 16)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(170, 215, 255, 110))
    # 食盐晶体格点
    for i in range(5):
        for j in range(4):
            x, y = 360 + i * 120, 210 + j * 120
            if i < 4:
                d.line([(x, y), (x + 120, y)], fill=(200, 225, 255, 160), width=5)
            if j < 3:
                d.line([(x, y), (x, y + 120)], fill=(200, 225, 255, 160), width=5)
            r = 34 if (i + j) % 2 == 0 else 24
            c = (120, 90, 220, 255) if (i + j) % 2 == 0 else (110, 220, 170, 255)
            d.ellipse([x - r, y - r, x + r, y + r], fill=c,
                      outline=(255, 255, 255, 220), width=3)
    return img


def ch3():
    img, d = gradient((250, 238, 214), (240, 214, 170))
    cx = 600
    d.line([(cx, 150), (cx, 620)], fill=(90, 70, 45, 255), width=16)
    d.line([(cx - 340, 230), (cx + 340, 230)], fill=(90, 70, 45, 255), width=14)
    d.polygon([(cx - 26, 620), (cx + 26, 620), (cx, 150)], fill=(120, 95, 60, 255))
    d.rectangle([cx - 190, 620, cx + 190, 665], fill=(90, 70, 45, 255))
    for sx in (cx - 340, cx + 340):  # 吊盘
        for dx in (-110, 0, 110):
            d.line([(sx, 230), (sx + dx, 430)], fill=(110, 90, 60, 255), width=5)
        d.chord([sx - 140, 380, sx + 140, 500], 0, 180, fill=(205, 170, 105, 255),
                outline=(120, 95, 60, 255), width=5)
    d.ellipse([cx - 395, 360, cx - 285, 445], fill=(185, 115, 55, 255))  # 物体
    for i, h in enumerate((70, 52, 38)):  # 砝码
        x = cx + 255 + i * 62
        d.rectangle([x, 445 - h, x + 48, 445], fill=(70, 70, 80, 255))
    d.ellipse([cx - 14, 128, cx + 14, 156], fill=(185, 60, 45, 255))
    return img


def ch4():
    img, d = gradient((225, 240, 220), (170, 205, 165))
    cols = [(120, 175, 105), (150, 190, 110), (195, 205, 130),
            (220, 195, 135), (205, 165, 110), (175, 130, 95)]
    for k in range(6):  # 等高线分层
        pts = []
        for x in range(0, W + 40, 40):
            y = 640 - k * 82 + 55 * math.sin(x / 230 + k * 0.9)
            pts.append((x, y))
        d.polygon(pts + [(W, H), (0, H)], fill=cols[k] + (255,))
        d.line(pts, fill=(105, 85, 60, 200), width=4)
    for cx, cy in ((380, 300), (820, 230)):  # 山峰同心等高线
        for r in range(150, 20, -26):
            d.ellipse([cx - r, cy - r * 0.62, cx + r, cy + r * 0.62],
                      outline=(120, 95, 65, 210), width=4)
    return img


def ch5():
    img, d = gradient((232, 230, 248), (205, 200, 235))
    d.rectangle([250, 120, 950, 680], outline=(80, 70, 140, 255), width=18)
    d.line([(250, 210), (950, 210)], fill=(80, 70, 140, 255), width=14)
    d.rectangle([540, 175, 660, 260], fill=(95, 80, 165, 255))  # 喷头
    d.polygon([(585, 260), (615, 260), (600, 300)], fill=(60, 50, 110, 255))
    for i in range(9):  # 逐层成型
        wdt = 300 - abs(i - 4) * 26
        y = 640 - i * 34
        d.rounded_rectangle([600 - wdt // 2, y - 28, 600 + wdt // 2, y],
                            12, fill=(240, 150, 70, 255),
                            outline=(200, 110, 45, 255), width=3)
    d.line([(600, 300), (600, 370)], fill=(240, 150, 70, 255), width=7)
    return img


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for name, fn in [('ch1', ch1), ('ch2', ch2), ('ch3', ch3),
                     ('ch4', ch4), ('ch5', ch5)]:
        p = os.path.join(OUT, name + '.jpg')
        fn().save(p, quality=88)
        print('OK', p, os.path.getsize(p))
