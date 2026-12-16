# -*- coding: utf-8 -*-
"""程序化原创补图：地理七下全部引用素材。

原 PR 二进制素材未入库、章图走外部热链。本脚本以原创插画/示意
重绘全部被引用文件（地图/剖面为原创示意底图+标注，照片类为插画示意，
图面右下角标注「示意」）。真实照片质感如需替换，放同名授权原图覆盖即可。
用法：python3 tools/make_assets.py --force-placeholder（默认拒绝运行，避免覆盖真实素材）
注：2026-12-16 起正式素材由 make_real_a/b/c.py 生成（2000×1333 真实地图/授权照片），本脚本仅作占位版存档。
"""
import math, random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "assets"
W, H = 1200, 800
SANS = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
SERIF = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"

def font(size, serif=False):
    return ImageFont.truetype(SERIF if serif else SANS, size)

def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))

def sky(d, top, bottom):
    for y in range(H):
        d.line([(0, y), (W, y)], fill=lerp(top, bottom, y / H))

def sun(d, x, y, r, c=(250, 214, 120)):
    for i in range(6, 0, -1):
        d.ellipse([x - r * i / 3, y - r * i / 3, x + r * i / 3, y + r * i / 3],
                  fill=lerp(c, (255, 255, 255), 0.12 * i))
    d.ellipse([x - r, y - r, x + r, y + r], fill=c)

def hills(d, base, amp, color, seed=1, jag=0.5):
    rnd = random.Random(seed)
    pts = [(0, H)]
    x = 0
    while x <= W:
        pts.append((x, base - amp * (0.4 + rnd.random() * jag)))
        x += rnd.randint(60, 140)
    pts += [(W, base - amp * 0.5), (W, H)]
    d.polygon(pts, fill=color)

def trees(d, n, y0, y1, color, seed=2, smin=18, smax=44):
    rnd = random.Random(seed)
    for _ in range(n):
        x, y = rnd.uniform(20, W - 20), rnd.uniform(y0, y1)
        s = rnd.uniform(smin, smax) * (0.6 + (y - y0) / max(1, y1 - y0))
        d.rectangle([x - 3, y, x + 3, y + s * 0.5], fill=(90, 64, 40))
        d.polygon([(x - s * 0.55, y + 4), (x + s * 0.55, y + 4), (x, y - s)], fill=color)

def river(d, color=(90, 150, 190), width=46, seed=3):
    rnd = random.Random(seed)
    pts = []
    x = W * 0.42
    for y in range(430, H + 40, 40):
        pts.append((x + math.sin(y / 130) * 90, y))
    d.line(pts, fill=color, width=width, joint="curve")
    d.line([(p[0] - width * 0.22, p[1]) for p in pts], fill=lerp(color, (255, 255, 255), 0.35), width=6)

def houses(d, n, y, color=(176, 96, 64), wall=(238, 226, 205), seed=4):
    rnd = random.Random(seed)
    for _ in range(n):
        x = rnd.uniform(40, W - 160); w = rnd.uniform(70, 130); h = w * rnd.uniform(0.5, 0.8)
        yy = y + rnd.uniform(-14, 26)
        d.rectangle([x, yy - h, x + w, yy], fill=wall)
        d.polygon([(x - 8, yy - h), (x + w + 8, yy - h), (x + w / 2, yy - h - w * 0.34)], fill=color)
        d.rectangle([x + w * 0.42, yy - h * 0.55, x + w * 0.58, yy], fill=(90, 64, 40))

def city(d, y, seed=5, tall=1.0, c1=(120, 130, 150), c2=(90, 102, 128)):
    rnd = random.Random(seed)
    x = 10
    while x < W - 60:
        w = rnd.uniform(46, 96); h = rnd.uniform(120, 340) * tall
        c = lerp(c1, c2, rnd.random())
        d.rectangle([x, y - h, x + w, y], fill=c)
        for wy in range(int(y - h + 14), int(y - 16), 26):
            for wx in range(int(x + 8), int(x + w - 12), 20):
                if rnd.random() < 0.55:
                    d.rectangle([wx, wy, wx + 10, wy + 13], fill=(250, 224, 150))
        x += w + rnd.uniform(4, 18)

def label(d, title, sub=""):
    d.rounded_rectangle([36, H - 118, 36 + max(300, len(title) * 40 + 56), H - 36], 16, fill=(255, 253, 248))
    d.text((62, H - 104), title, font=font(38, True), fill=(43, 38, 32))
    if sub:
        d.text((62, H - 58), sub, font=font(24), fill=(110, 100, 88))
    d.rounded_rectangle([W - 118, H - 64, W - 36, H - 24], 10, fill=(46, 125, 91))
    d.text((W - 102, H - 56), "示意", font=font(26), fill=(255, 255, 255))

def scene(title, sub, top, bottom, ground, motif, seed=1):
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    sky(d, top, bottom); sun(d, W - 190, 130, 52)
    hills(d, 470, 190, lerp(ground, (255, 255, 255), 0.45), seed)
    hills(d, 590, 150, lerp(ground, (255, 255, 255), 0.22), seed + 7)
    d.rectangle([0, 600, W, H], fill=ground)
    motif(d, seed)
    label(d, title, sub)
    return img

# ---- motifs ----
def m_forest(d, s): trees(d, 90, 470, 720, (34, 96, 58), s)
def m_river_forest(d, s): trees(d, 70, 440, 640, (30, 100, 60), s); river(d, seed=s)
def m_pasture(d, s):
    trees(d, 16, 500, 620, (70, 130, 70), s)
    rnd = random.Random(s)
    for _ in range(9):  # cows
        x, y = rnd.uniform(80, W - 160), rnd.uniform(620, 720)
        d.ellipse([x, y, x + 64, y + 34], fill=(250, 248, 244))
        d.ellipse([x + 8, y + 4, x + 34, y + 24], fill=(70, 60, 55))
        d.ellipse([x + 56, y - 8, x + 80, y + 16], fill=(250, 248, 244))
        for lx in (x + 10, x + 48): d.line([(lx, y + 30), (lx, y + 48)], fill=(90, 80, 70), width=5)
def m_field(d, s):
    for i, c in enumerate([(196, 170, 80), (140, 175, 90), (215, 190, 105), (120, 160, 85)]):
        d.polygon([(i * 300, 800), (i * 300 + 170, 600), (i * 300 + 330, 600), (i * 300 + 300, 800)], fill=c)
    houses(d, 3, 640, seed=s)
def m_desert(d, s):
    for i, c in enumerate([(232, 196, 130), (222, 178, 108), (238, 206, 148)]):
        pts = [(0, 800)] + [(x, 560 + i * 70 + math.sin(x / 210 + i * 2) * 46) for x in range(0, W + 60, 60)] + [(W, 800)]
        d.polygon(pts, fill=c)
def m_dune_city(d, s): m_desert(d, s); city(d, 640, s, 0.85, (210, 195, 170), (180, 162, 135))
def m_city(d, s): city(d, 760, s)
def m_village(d, s): houses(d, 7, 700, seed=s); trees(d, 12, 520, 640, (80, 130, 70), s + 3)
def m_baobab(d, s):
    x = 600
    d.polygon([(x - 70, 740), (x - 34, 430), (x + 34, 430), (x + 70, 740)], fill=(150, 112, 84))
    rnd = random.Random(s)
    for _ in range(16):
        a = rnd.uniform(-1.2, 1.2); ln = rnd.uniform(120, 230)
        d.line([(x, 440), (x + math.sin(a) * ln, 440 - math.cos(a) * ln * 0.62)], fill=(110, 82, 58), width=13)
    trees(d, 8, 560, 680, (120, 140, 70), s + 2)
def m_fuji(d, s):
    d.polygon([(180, 720), (600, 210), (1020, 720)], fill=(96, 116, 150))
    d.polygon([(492, 330), (600, 210), (708, 330), (650, 306), (600, 336), (548, 304)], fill=(250, 252, 255))
    trees(d, 26, 600, 740, (52, 110, 74), s)
def m_port(d, s):
    d.rectangle([0, 620, W, H], fill=(70, 130, 170))
    for i, c in enumerate([(200, 90, 70), (70, 130, 180), (90, 160, 110), (220, 170, 70)]):
        for j in range(3):
            d.rectangle([90 + i * 250, 540 - j * 52, 300 + i * 250, 588 - j * 52], fill=lerp(c, (0, 0, 0), j * 0.12))
    for x in (300, 760):
        d.line([(x, 620), (x, 300)], fill=(70, 76, 88), width=12)
        d.line([(x, 300), (x + 260, 300)], fill=(70, 76, 88), width=10)
        d.line([(x + 200, 300), (x + 200, 420)], fill=(70, 76, 88), width=4)
def m_rice(d, s):
    for i in range(6):
        y = 590 + i * 36
        d.polygon([(0, y + 40), (W * (0.25 + i * 0.06), y), (W, y + 14), (W, y + 44), (0, y + 66)],
                  fill=lerp((120, 190, 110), (70, 150, 90), i / 6))
    trees(d, 10, 500, 600, (60, 130, 80), s)
def m_terrace(d, s):
    for i in range(8):
        y = 430 + i * 46
        d.polygon([(60 + i * 26, y), (W - 60 - i * 10, y), (W - 30 - i * 10, y + 40), (30 + i * 26, y + 40)],
                  fill=lerp((150, 200, 120), (80, 155, 95), i / 8))
def m_palm(d, s):
    rnd = random.Random(s)
    for _ in range(22):
        x, y = rnd.uniform(50, W - 50), rnd.uniform(560, 750); h = rnd.uniform(90, 170)
        d.line([(x, y), (x + 14, y - h)], fill=(110, 84, 56), width=9)
        for a in range(7):
            ang = -2.6 + a * 0.5
            d.line([(x + 14, y - h), (x + 14 + math.cos(ang) * 78, y - h + math.sin(ang) * 52 + 26)],
                   fill=(46, 140, 84), width=8)
def m_coffee(d, s):
    rnd = random.Random(s)
    for row in range(5):
        y = 600 + row * 42
        for x in range(60, W - 40, 92):
            xx = x + row * 24
            d.ellipse([xx - 34, y - 40, xx + 34, y + 8], fill=(44, 118, 66))
            for _ in range(7):
                d.ellipse([xx + rnd.uniform(-26, 20), y + rnd.uniform(-32, -4)] * 1 + [0, 0], fill=(200, 60, 50)) if False else None
                bx, by = xx + rnd.uniform(-26, 20), y + rnd.uniform(-32, -6)
                d.ellipse([bx, by, bx + 9, by + 9], fill=(204, 62, 50))
def m_mine(d, s):
    for i in range(6):
        y = 470 + i * 54
        d.polygon([(120 + i * 60, y), (W - 120 - i * 60, y), (W - 70 - i * 60, y + 50), (70 + i * 60, y + 50)],
                  fill=lerp((196, 120, 82), (140, 82, 58), i / 6))
    d.rectangle([520, 640, 680, 700], fill=(240, 180, 60))
    d.ellipse([545, 690, 585, 730], fill=(50, 50, 55)); d.ellipse([620, 690, 660, 730], fill=(50, 50, 55))
def m_rig(d, s):
    for x in (300, 620, 900):
        d.line([(x - 70, 730), (x, 380)], fill=(80, 84, 92), width=10)
        d.line([(x + 70, 730), (x, 380)], fill=(80, 84, 92), width=10)
        d.line([(x - 46, 560), (x + 46, 560)], fill=(80, 84, 92), width=7)
        d.line([(x, 380), (x, 720)], fill=(60, 64, 72), width=5)
def m_rail(d, s):
    d.polygon([(430, 800), (570, 520), (640, 520), (820, 800)], fill=(150, 140, 128))
    for t in [i / 9 for i in range(10)]:
        y = 540 + t * 250; wdt = 30 + t * 150
        d.line([(610 - wdt, y), (610 + wdt, y)], fill=(100, 84, 64), width=int(3 + t * 7))
    d.line([(585, 525), (470, 800)], fill=(70, 74, 82), width=6)
    d.line([(635, 525), (780, 800)], fill=(70, 74, 82), width=6)
    trees(d, 30, 480, 700, (50, 105, 70), s)
def m_penguin(d, s):
    d.rectangle([0, 560, W, H], fill=(240, 247, 252))
    rnd = random.Random(s)
    for _ in range(16):
        x, y = rnd.uniform(70, W - 90), rnd.uniform(590, 730); h = rnd.uniform(64, 104)
        d.ellipse([x - h * 0.3, y - h, x + h * 0.3, y], fill=(38, 44, 56))
        d.ellipse([x - h * 0.19, y - h * 0.78, x + h * 0.19, y - 6], fill=(252, 252, 252))
        d.polygon([(x - 7, y - h * 0.88), (x + 7, y - h * 0.88), (x, y - h * 0.8)], fill=(240, 160, 60))
def m_bear(d, s):
    d.rectangle([0, 540, W, H], fill=(238, 246, 252))
    for i in range(5):
        d.polygon([(i * 260, 640), (i * 260 + 150, 585), (i * 260 + 300, 640), (i * 260 + 260, 700), (i * 260 + 40, 700)],
                  fill=(214, 232, 244))
    x, y = 560, 620
    d.ellipse([x - 150, y - 90, x + 150, y + 30], fill=(250, 250, 248))
    d.ellipse([x + 110, y - 120, x + 205, y - 30], fill=(250, 250, 248))
    d.ellipse([x + 128, y - 132, x + 158, y - 104], fill=(240, 240, 238))
    for lx in (x - 110, x + 70): d.rectangle([lx, y + 16, lx + 44, y + 92], fill=(246, 246, 244))
def m_table(d, s):
    d.rectangle([0, 560, W, H], fill=(168, 116, 76))
    d.ellipse([180, 600, 520, 740], fill=(250, 246, 238))
    d.polygon([(250, 700), (420, 620), (450, 700)], fill=(244, 200, 92))
    for cx, cy in [(300, 680), (360, 665), (330, 695)]:
        d.ellipse([cx, cy, cx + 26, cy + 18], fill=(222, 170, 70))
    d.ellipse([640, 590, 940, 720], fill=(250, 246, 238))
    d.ellipse([690, 612, 890, 700], fill=(206, 158, 96))
    d.rectangle([980, 470, 1010, 640], fill=(90, 40, 60)); d.rectangle([986, 420, 1004, 475], fill=(70, 30, 48))
def m_it(d, s):
    city(d, 700, s, 0.7, (150, 170, 195), (110, 135, 170))
    for i in range(4):
        x = 150 + i * 240
        d.rounded_rectangle([x, 560, x + 170, 680], 10, fill=(52, 64, 84))
        for ln in range(4):
            d.line([(x + 18, 592 + ln * 22), (x + 18 + (90 if ln % 2 else 130), 592 + ln * 22)],
                   fill=[(120, 220, 160), (140, 190, 250), (250, 210, 130)][ln % 3], width=7)
def m_chinatown(d, s):
    city(d, 740, s, 0.8, (170, 150, 140), (140, 120, 112))
    d.rectangle([430, 470, 770, 540], fill=(178, 52, 44))
    d.polygon([(400, 470), (800, 470), (730, 420), (470, 420)], fill=(120, 36, 32))
    d.text((520, 486), "唐人街", font=font(44, True), fill=(252, 230, 180))
    for x in (460, 720): d.rectangle([x, 540, x + 26, 740], fill=(150, 44, 38))
def m_route(d, s):
    d.rectangle([0, 430, W, H], fill=(72, 140, 185))
    d.polygon([(0, 430), (430, 430), (300, 800), (0, 800)], fill=(110, 165, 105))
    d.polygon([(W, 430), (800, 430), (940, 800), (W, 800)], fill=(96, 152, 96))
    pts = [(180, 470), (430, 560), (620, 640), (900, 760)]
    for i in range(len(pts) - 1):
        d.line([pts[i], pts[i + 1]], fill=(250, 220, 130), width=7)
    for p in pts: d.ellipse([p[0] - 11, p[1] - 11, p[0] + 11, p[1] + 11], fill=(250, 220, 130))
    d.polygon([(560, 600), (660, 600), (635, 640), (585, 640)], fill=(70, 76, 88))
    d.rectangle([592, 562, 628, 602], fill=(240, 240, 238))
def m_forest_loss(d, s):
    d.rectangle([0, 380, W, H], fill=(40, 110, 64))
    trees(d, 110, 400, 760, (30, 96, 56), s)
    d.line([(120, 800), (560, 400)], fill=(196, 164, 110), width=16)
    for i in range(7):
        y = 760 - i * 54; x = 165 + i * 58
        d.line([(x, y), (x - 190, y - 30)], fill=(206, 176, 120), width=22)
        d.line([(x, y), (x + 190, y - 30)], fill=(206, 176, 120), width=22)

SCENES = {
 # file: (title, sub, sky_top, sky_bot, ground, motif, seed)
 "af_baobab.jpg": ("猴面包树", "热带草原的活标志", (250, 220, 170), (252, 238, 205), (196, 170, 96), m_baobab, 11),
 "af_village.jpg": ("传统村落", "就地取材 · 通风遮阳", (170, 215, 245), (240, 248, 235), (150, 175, 95), m_village, 12),
 "asia_city.jpg": ("亚洲大都市", "人口密集的街区", (190, 215, 240), (248, 240, 220), (150, 150, 150), m_city, 13),
 "au_desert.jpg": ("澳大利亚内陆荒漠", "面积广大 · 人口稀少", (250, 205, 155), (253, 238, 205), (226, 182, 112), m_desert, 14),
 "au_mine.jpg": ("露天矿场", "铁矿煤矿大量出口", (200, 220, 242), (250, 240, 220), (188, 128, 92), m_mine, 15),
 "br_amazon.jpg": ("亚马孙河与雨林", "世界流量最大的河流", (170, 222, 240), (238, 250, 235), (52, 128, 76), m_river_forest, 16),
 "amazon.jpg": ("亚马孙河与雨林", "河宽水稳 · 两岸雨林", (170, 222, 240), (238, 250, 235), (52, 128, 76), m_river_forest, 17),
 "br_coffee.jpg": ("咖啡园", "巴西 · 咖啡生产与出口大国", (180, 222, 245), (245, 250, 230), (96, 150, 84), m_coffee, 18),
 "coffee.jpg": ("咖啡园", "巴西 · 咖啡生产与出口大国", (180, 222, 245), (245, 250, 230), (96, 150, 84), m_coffee, 19),
 "eu_field.jpg": ("农田与牧场", "降水均匀 · 光照偏少", (185, 220, 245), (246, 250, 236), (140, 178, 96), m_field, 20),
 "eu_pasture.jpg": ("欧洲西部的牧场", "温和湿润 · 乳畜业发达", (180, 222, 246), (244, 250, 238), (118, 182, 100), m_pasture, 21),
 "eu_table.jpg": ("餐桌上的地理", "奶酪 · 面包 · 葡萄酒", (246, 232, 205), (252, 246, 232), (190, 150, 110), m_table, 22),
 "in_it.jpg": ("软件外包", "承接全球软件与后台服务", (185, 215, 242), (244, 248, 250), (140, 160, 180), m_it, 23),
 "in_rice.jpg": ("恒河平原水稻田", "雨热同期 · 水源充足", (175, 224, 242), (240, 250, 232), (110, 182, 100), m_rice, 24),
 "jp_fuji.jpg": ("富士山", "3 776 m · 圆锥形火山", (175, 215, 248), (248, 244, 232), (110, 160, 110), m_fuji, 25),
 "jp_port.jpg": ("集装箱码头", "海运依赖 · 原料入口产品出口", (180, 220, 245), (242, 248, 248), (120, 150, 160), m_port, 26),
 "me_city.jpg": ("西亚城市", "沙漠中的现代都市", (248, 214, 168), (253, 240, 212), (224, 188, 126), m_dune_city, 27),
 "me_dune.jpg": ("热带沙漠", "沙丘广布 · 水比油贵", (250, 208, 158), (253, 240, 208), (230, 190, 120), m_desert, 28),
 "polar_bear.jpg": ("北极熊", "依赖海冰捕猎海豹", (190, 222, 248), (246, 250, 252), (225, 238, 248), m_bear, 29),
 "polar_penguin.jpg": ("南极企鹅群", "集群与脂肪层抵御严寒", (185, 220, 248), (246, 250, 252), (230, 240, 250), m_penguin, 30),
 "ru_rail.jpg": ("西伯利亚大铁路", "横贯东西的交通动脉", (185, 218, 244), (244, 248, 240), (105, 160, 105), m_rail, 31),
 "ru_rig.jpg": ("油气开采", "能源出口的重要支柱", (195, 220, 242), (248, 242, 226), (168, 158, 132), m_rig, 32),
 "sea_palm.jpg": ("油棕园", "高温多雨 · 棕榈油产区", (175, 226, 242), (242, 250, 232), (92, 166, 92), m_palm, 33),
 "sea_route.jpg": ("马六甲海峡航线", "太平洋—印度洋最短通道", (175, 222, 246), (240, 250, 248), (100, 160, 105), m_route, 34),
 "sea_terrace.jpg": ("巴纳韦梯田", "高山稻作文化景观", (180, 222, 244), (244, 250, 234), (120, 180, 105), m_terrace, 35),
 "us_chinatown.jpg": ("唐人街", "移民国家的文化印记", (195, 220, 244), (250, 242, 228), (160, 150, 145), m_chinatown, 36),
 "forest_loss.jpg": ("雨林退化", "开垦带呈鱼骨状推进", (185, 224, 242), (240, 250, 236), (52, 128, 76), m_forest_loss, 37),
 "hero7.jpg": ("亚洲", "世界第一大洲", (180, 218, 246), (248, 242, 224), (130, 168, 105), m_river_forest, 41),
 "hero8.jpg": ("邻近的地区和国家", "日本 · 东南亚 · 印度 · 俄罗斯", (185, 220, 246), (248, 244, 230), (120, 165, 110), m_fuji, 42),
 "hero9.jpg": ("其他地区和国家", "西亚 · 欧洲西部 · 非洲 · 澳大利亚", (248, 216, 170), (253, 242, 214), (190, 168, 100), m_baobab, 43),
 "hero10.jpg": ("西半球的国家", "美国 · 巴西", (185, 222, 246), (246, 250, 238), (100, 165, 100), m_river_forest, 44),
 "hero11.jpg": ("极地地区", "冰雪覆盖的世界尽头", (185, 220, 248), (246, 250, 252), (228, 240, 250), m_penguin, 45),
}

# ---- maps / profiles (original schematic redraw) ----
def map_base(title, sub):
    img = Image.new("RGB", (W, H), (214, 234, 246)); d = ImageDraw.Draw(img)
    for x in range(0, W, 120): d.line([(x, 0), (x, H)], fill=(196, 220, 238), width=2)
    for y in range(0, H, 120): d.line([(0, y), (W, y)], fill=(196, 220, 238), width=2)
    d.text((48, 36), title, font=font(46, True), fill=(43, 38, 32))
    d.text((50, 96), sub, font=font(26), fill=(96, 110, 120))
    # north arrow + scale
    d.polygon([(W - 80, 60), (W - 62, 118), (W - 98, 118)], fill=(43, 38, 32))
    d.text((W - 92, 122), "北", font=font(26), fill=(43, 38, 32))
    d.rectangle([48, H - 56, 248, H - 40], fill=(43, 38, 32))
    d.rectangle([148, H - 56, 248, H - 40], fill=(255, 255, 255), outline=(43, 38, 32))
    d.rounded_rectangle([W - 118, H - 64, W - 36, H - 24], 10, fill=(46, 125, 91))
    d.text((W - 102, H - 56), "示意", font=font(26), fill=(255, 255, 255))
    return img, d

def land(d, pts, fill, outline=(120, 105, 80)):
    d.polygon(pts, fill=fill, outline=outline, width=3)

def legend(d, items, x=48, y=560):
    d.rounded_rectangle([x - 14, y - 14, x + 300, y + len(items) * 38 + 12], 12, fill=(255, 253, 248))
    for i, (c, t) in enumerate(items):
        d.rectangle([x, y + i * 38, x + 34, y + i * 38 + 24], fill=c)
        d.text((x + 46, y + i * 38 - 2), t, font=font(25), fill=(60, 54, 46))

def m_asia_terrain():
    img, d = map_base("亚洲地形", "中部高峻 · 四周低平 · 河流放射状")
    land(d, [(180, 300), (330, 190), (560, 150), (820, 180), (980, 300), (920, 470), (760, 560), (700, 660), (600, 560), (430, 600), (300, 520), (170, 430)], (232, 214, 170))
    d.ellipse([430, 330, 760, 520], fill=(196, 140, 96))
    d.text((520, 405), "青藏高原", font=font(34, True), fill=(90, 52, 30))
    d.text((300, 250), "西西伯利亚平原", font=font(26), fill=(100, 88, 64))
    d.text((790, 400), "华北平原", font=font(26), fill=(100, 88, 64))
    d.text((470, 575), "印度半岛", font=font(26), fill=(100, 88, 64))
    for ex, ey in [(300, 560), (880, 560), (620, 680), (950, 300)]:
        d.line([(595, 425), (ex, ey)], fill=(80, 140, 190), width=6)
    legend(d, [((196, 140, 96), "高原山地"), ((232, 214, 170), "平原丘陵"), ((80, 140, 190), "主要河流")])
    return img

def climate_bands(title, sub, bands, shape):
    img, d = map_base(title, sub)
    # clip bands to land shape via mask
    mask = Image.new("L", (W, H), 0); md = ImageDraw.Draw(mask); md.polygon(shape, fill=255)
    layer = Image.new("RGB", (W, H), (255, 255, 255)); ld = ImageDraw.Draw(layer)
    y = 150
    for c, t, h in bands:
        ld.rectangle([0, y, W, y + h], fill=c); y += h
    img.paste(layer, (0, 0), mask); d = ImageDraw.Draw(img)
    d.polygon(shape, outline=(120, 105, 80), width=3)
    d.text((48, 36), title, font=font(46, True), fill=(43, 38, 32))
    d.text((50, 96), sub, font=font(26), fill=(96, 110, 120))
    legend(d, [(c, t) for c, t, h in bands], y=800 - len(bands) * 38 - 30)
    d.rounded_rectangle([W - 118, H - 64, W - 36, H - 24], 10, fill=(46, 125, 91))
    d.text((W - 102, H - 56), "示意", font=font(26), fill=(255, 255, 255))
    return img

ASIA = [(180, 300), (330, 190), (560, 150), (820, 180), (980, 300), (920, 470), (760, 560), (700, 660), (600, 560), (430, 600), (300, 520), (170, 430)]
AFRICA = [(420, 190), (700, 170), (860, 300), (820, 470), (700, 680), (560, 720), (470, 540), (360, 420), (350, 280)]

def profile(title, sub, pts, labels, sea=True):
    img = Image.new("RGB", (W, H), (226, 240, 248)); d = ImageDraw.Draw(img)
    sky(d, (190, 224, 248), (248, 244, 228))
    if sea: d.rectangle([0, 620, W, H], fill=(110, 170, 210))
    d.polygon([(0, H)] + pts + [(W, H)], fill=(196, 150, 104))
    d.polygon([(0, H)] + [(x, y + 90) for x, y in pts] + [(W, H)], fill=(168, 118, 78))
    d.line(pts, fill=(110, 76, 46), width=5)
    for x, y, t in labels:
        d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=(178, 58, 46))
        d.text((x - len(t) * 14, y - 52), t, font=font(28, True), fill=(70, 50, 34))
    d.text((48, 40), title, font=font(46, True), fill=(43, 38, 32))
    d.text((50, 100), sub, font=font(26), fill=(96, 110, 120))
    d.rounded_rectangle([W - 118, H - 64, W - 36, H - 24], 10, fill=(46, 125, 91))
    d.text((W - 102, H - 56), "示意", font=font(26), fill=(255, 255, 255))
    return img

def m_japan():
    img, d = map_base("日本", "四大岛 · 太平洋沿岸工业带")
    for cx, cy, r, t in [(820, 220, 90, "北海道"), (640, 380, 110, "本州"), (470, 520, 55, "四国"), (360, 600, 65, "九州")]:
        d.ellipse([cx - r, cy - r * 0.55, cx + r, cy + r * 0.55], fill=(150, 190, 130), outline=(100, 130, 90), width=3)
        d.text((cx - len(t) * 15, cy - 16), t, font=font(30, True), fill=(52, 84, 48))
    d.line([(360, 640), (500, 560), (660, 460), (800, 340)], fill=(200, 80, 60), width=8)
    d.text((560, 560), "太平洋沿岸工业带", font=font(28), fill=(178, 58, 46))
    d.text((880, 470), "太平洋", font=font(30), fill=(80, 130, 180))
    return img

def m_sea():
    img, d = map_base("东南亚", "中南半岛山河相间 · 马来群岛多火山")
    land(d, [(300, 180), (560, 180), (620, 380), (520, 600), (430, 640), (380, 420), (280, 320)], (170, 205, 140))
    for x, y in [(700, 560), (830, 620), (950, 540), (760, 680), (900, 700)]:
        d.ellipse([x - 80, y - 30, x + 80, y + 30], fill=(150, 195, 130), outline=(100, 140, 90), width=3)
    for i in range(4):
        d.line([(360 + i * 60, 220), (400 + i * 40, 600)], fill=(90, 150, 200), width=6)
    d.text((330, 300), "中南半岛", font=font(32, True), fill=(60, 96, 56))
    d.text((760, 470), "马来群岛", font=font(32, True), fill=(60, 96, 56))
    d.text((520, 680), "马六甲海峡", font=font(26), fill=(178, 58, 46))
    return img

def m_plates():
    img, d = map_base("板块运动与火山地震带", "日本位于俯冲边界 · 海沟岛弧成串")
    land(d, [(120, 220), (520, 180), (640, 380), (520, 620), (240, 640), (110, 430)], (225, 210, 175))
    d.text((230, 380), "亚欧板块", font=font(34, True), fill=(110, 92, 64))
    d.text((850, 380), "太平洋板块", font=font(34, True), fill=(70, 120, 175))
    for i in range(7):
        x, y = 700 + i * 26, 620 - i * 62
        d.polygon([(x - 34, y + 26), (x + 34, y + 26), (x, y - 34)], fill=(150, 110, 90))
        d.ellipse([x - 9, y - 40, x + 9, y - 22], fill=(220, 80, 50))
    d.line([(660, 660), (900, 210)], fill=(70, 110, 180), width=7)
    d.text((800, 600), "海沟", font=font(28), fill=(70, 110, 180))
    for x0, y0, x1, y1 in [(980, 300, 880, 340), (980, 470, 880, 470), (300, 300, 430, 330)]:
        d.line([(x0, y0), (x1, y1)], fill=(200, 70, 50), width=8)
        d.polygon([(x1, y1), (x1 + (26 if x1 > x0 else -26), y1 - 14), (x1 + (26 if x1 > x0 else -26), y1 + 14)], fill=(200, 70, 50))
    return img

def m_au():
    img, d = map_base("澳大利亚地形", "东部山地 · 中部平原 · 西部高原")
    land(d, [(260, 300), (520, 210), (860, 250), (960, 430), (860, 620), (480, 650), (270, 540)], (238, 208, 150))
    d.polygon([(800, 260), (900, 330), (880, 600), (790, 620)], fill=(196, 140, 96))
    d.text((330, 400), "西部高原", font=font(32, True), fill=(120, 92, 54))
    d.text((560, 440), "中部平原", font=font(32, True), fill=(120, 92, 54))
    d.text((800, 430), "大分水岭", font=font(28, True), fill=(90, 52, 30))
    return img

def m_india_rain():
    img, d = map_base("印度年降水量分布", "西部沿海与东北部多 · 西北部干旱")
    shape = [(430, 200), (760, 220), (820, 420), (640, 700), (560, 700), (420, 430)]
    land(d, shape, (240, 226, 180))
    d.polygon([(430, 200), (560, 210), (500, 560), (420, 430)], fill=(110, 170, 220))
    d.polygon([(700, 220), (820, 420), (730, 500), (650, 330)], fill=(90, 160, 215))
    d.polygon([(430, 200), (600, 205), (560, 340), (450, 330)], fill=(238, 200, 130))
    legend(d, [((90, 160, 215), "降水多"), ((240, 226, 180), "降水中等"), ((238, 200, 130), "干旱少雨")], y=600)
    return img

def m_russia_climate():
    img, d = map_base("俄罗斯气候类型", "温带大陆性为主 · 北冰洋沿岸寒带")
    shape = [(150, 420), (300, 260), (650, 200), (1020, 260), (1050, 430), (820, 560), (420, 580), (180, 540)]
    land(d, shape, (190, 215, 170))
    d.polygon([(150, 420), (300, 260), (650, 200), (1020, 260), (1040, 340), (700, 300), (320, 340), (170, 470)], fill=(200, 228, 245))
    d.text((520, 255), "寒带气候", font=font(30, True), fill=(70, 110, 160))
    d.text((480, 450), "温带大陆性气候", font=font(36, True), fill=(70, 110, 70))
    return img

def m_usa():
    img, d = map_base("美国本土地形", "西部高山 · 中部平原 · 东部低山")
    land(d, [(170, 320), (420, 240), (820, 240), (1010, 360), (950, 580), (560, 640), (260, 600), (160, 470)], (225, 215, 180))
    d.polygon([(200, 330), (400, 260), (430, 600), (250, 600)], fill=(196, 140, 96))
    d.polygon([(860, 300), (980, 380), (930, 580), (850, 560)], fill=(170, 185, 140))
    d.text((240, 430), "西部高山", font=font(30, True), fill=(90, 52, 30))
    d.text((540, 430), "中部平原", font=font(34, True), fill=(110, 96, 64))
    d.text((845, 450), "东部低山", font=font(28, True), fill=(80, 110, 70))
    d.line([(640, 300), (620, 620)], fill=(90, 150, 200), width=7)
    d.text((648, 470), "密西西比河", font=font(25), fill=(80, 130, 185))
    return img

MAPS = {
 "map_asia_terrain.png": m_asia_terrain,
 "map_asia_climate.png": lambda: climate_bands("亚洲气候类型分布", "跨纬度最广 · 季风显著 · 大陆性强",
    [((200, 228, 245), "寒带气候", 90), ((170, 210, 180), "温带大陆性/季风", 130),
     ((240, 214, 140), "热带沙漠/草原", 110), ((140, 205, 160), "热带季风/雨林", 130)], ASIA),
 "map_africa_climate.jpg": lambda: climate_bands("非洲气候类型分布", "以赤道为中心南北对称",
    [((245, 220, 150), "热带沙漠", 105), ((215, 205, 130), "热带草原", 105),
     ((90, 175, 110), "热带雨林", 110), ((215, 205, 130), "热带草原", 105),
     ((245, 220, 150), "热带沙漠", 85)], AFRICA),
 "map_africa_climate.png": lambda: climate_bands("非洲气候类型分布", "以赤道为中心南北对称",
    [((245, 220, 150), "热带沙漠", 105), ((215, 205, 130), "热带草原", 105),
     ((90, 175, 110), "热带雨林", 110), ((215, 205, 130), "热带草原", 105),
     ((245, 220, 150), "热带沙漠", 85)], AFRICA),
 "asia_profile.png": lambda: profile("亚洲地形剖面（30°N）", "西低—中高—东低 · 青藏高原隆起",
    [(0, 560), (220, 520), (420, 470), (560, 240), (720, 260), (900, 470), (1080, 540), (1200, 580)],
    [(300, 495, "阿拉伯高原"), (640, 250, "青藏高原"), (960, 505, "长江中下游平原")]),
 "scene_usa.png": lambda: profile("美国地形剖面（40°N）", "西部高山—中部平原—东部低山",
    [(0, 600), (150, 330), (300, 260), (430, 470), (700, 540), (950, 520), (1080, 430), (1200, 560)],
    [(280, 265, "落基山脉"), (660, 535, "中央大平原"), (1070, 435, "阿巴拉契亚山")]),
 "scene_rift.png": lambda: profile("东非大裂谷剖面", "板块张裂 · 断层下陷成谷",
    [(0, 420), (300, 400), (470, 430), (560, 640), (660, 640), (750, 430), (950, 400), (1200, 430)],
    [(300, 400, "埃塞俄比亚高原"), (610, 640, "裂谷湖"), (960, 400, "东非高原")], sea=False),
 "scene_ant.png": lambda: profile("南极冰盖剖面", "冰盖厚达数千米 · 冰下为基岩",
    [(0, 620), (250, 470), (550, 380), (850, 400), (1100, 540), (1200, 620)],
    [(300, 455, "冰盖边缘"), (640, 385, "冰穹"), (980, 490, "冰架")]),
 "jp_map.jpg": m_japan, "sea_map.jpg": m_sea, "map_plates.jpg": m_plates,
 "map_plates.png": m_plates, "au_map.jpg": m_au, "in_rain.jpg": m_india_rain,
 "ru_climate.jpg": m_russia_climate, "us_terrain.jpg": m_usa, "map_usa.jpg": m_usa,
}

def main():
    import sys
    if "--force-placeholder" not in sys.argv:
        raise SystemExit("make_assets.py 为占位版存档；正式素材用 make_real_a/b/c.py。如确需占位图，加 --force-placeholder。")
    OUT.mkdir(exist_ok=True)
    n = 0
    for name, (t, sub, top, bot, g, motif, seed) in SCENES.items():
        scene(t, sub, top, bot, g, motif, seed).save(OUT / name, quality=86); n += 1
    for name, fn in MAPS.items():
        img = fn()
        img.save(OUT / name, quality=88) if name.endswith(".jpg") else img.save(OUT / name)
        n += 1
    print("generated", n, "assets ->", OUT)

if __name__ == "__main__":
    main()
