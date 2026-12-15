# -*- coding: utf-8 -*-
"""第四章补充图解。"""
import math

from figbase import (AMBER, BLUE, GREEN, GRAY, INK, LINE, PAPER, PURPLE, RED, SOFT, TEAL,
                     arrow, box, defs, multi, sp, svg, txt)


# ---------- 4.1 地球的内部结构 ----------
def fig_earth(w=1000, h=520):
    b = [defs(AMBER, RED, BLUE, GREEN, PURPLE)]
    cx, cy = 300, 250
    # 地核（内核 + 外核）
    b.append(f'<circle cx="{cx}" cy="{cy}" r="62" fill="#F6D9C8" stroke="#B23A2C" stroke-width="1.6"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="30" fill="#EFC0A6" stroke="#B23A2C" stroke-width="1.4"/>')
    # 地幔
    b.append(f'<circle cx="{cx}" cy="{cy}" r="142" fill="#FBEBD2" stroke="#A9793F" stroke-width="1.6"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="62" fill="#F6D9C8" stroke="#B23A2C" stroke-width="1.6"/>')
    # 软流层
    b.append(f'<circle cx="{cx}" cy="{cy}" r="118" fill="none" stroke="#C9971F" stroke-width="12" opacity=".35" stroke-dasharray="10 7"/>')
    # 地壳
    b.append(f'<circle cx="{cx}" cy="{cy}" r="150" fill="none" stroke="#8C7A5B" stroke-width="11" opacity=".85"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="156" fill="none" stroke="#5F8C34" stroke-width="3" opacity=".5"/>')
    # 地表（海陆）
    b.append(f'<path d="M {cx - 156} {cy} A 156 156 0 0 1 {cx + 156} {cy}" fill="#EAF3F8" opacity=".5"/>')
    b.append(f'<path d="M {cx - 156} {cy} A 156 156 0 0 1 {cx - 40} {cy - 150} L {cx - 12} {cy - 110} L {cx - 70} {cy - 40} Z" fill="#CFE3C2" opacity=".75"/>')
    b.append(f'<path d="M {cx + 26} {cy - 148} A 156 156 0 0 1 {cx + 156} {cy} L {cx + 78} {cy + 6} L {cx + 56} {cy - 66} Z" fill="#CFE3C2" opacity=".75"/>')

    labels = [
        ('地壳', '很薄的岩石层，大陆厚、海洋薄', 392, 120, 452, 92, '#8C7A5B'),
        ('地幔', '密度较小的中层，上部有软流层', 430, 232, 452, 196, '#A9793F'),
        ('地核', '高密度的内层，温度和压力极高', 346, 292, 452, 306, RED),
        ('岩石圈', '地壳与地幔顶部岩石共同组成', 250, 96, 120, 74, GREEN),
    ]
    for name, note, ax, ay, tx, ty, col in labels:
        b.append(f'<line x1="{ax}" y1="{ay}" x2="{tx - 8}" y2="{ty + 4}" stroke="{col}" stroke-width="1" stroke-dasharray="4 3"/>')
        b.append(f'<circle cx="{ax}" cy="{ay}" r="3" fill="{col}"/>')
        b.append(txt(tx, ty, name, fs=13.2, fill=col, weight=700, anchor='start', halo=True))
        b.append(txt(tx, ty + 18, note, fs=10.8, fill='#7A8C95', anchor='start', halo=True))
    b.append(txt(280, 468, '用地震波“透视”地球：波速突变处即为圈层分界', fs=12, fill='#93A5AE'))

    # 四圈层
    layers = [('大气圈', '包围地球的气体，保护并保温', BLUE), ('水圈', '海洋覆盖约 71% 地表', '#2A8FB8'),
              ('岩石圈', '地壳与地幔顶部岩石', '#8C7A5B'), ('生物圈', '生物及其生存环境的总和', GREEN)]
    y = 108
    for name, note, col in layers:
        b.append(f'<rect x="690" y="{y}" width="292" height="50" rx="10" fill="#FFFFFF" stroke="{col}" stroke-width="1.2"/>')
        b.append(f'<rect x="690" y="{y}" width="6" height="50" rx="3" fill="{col}"/>')
        b.append(txt(706, y + 21, name, fs=13, fill=col, weight=700, anchor='start'))
        b.append(txt(706, y + 40, note, fs=10.6, fill='#7A8C95', anchor='start'))
        y += 58
    b.append(txt(836, 360, '土壤：四个圈层共同作用的产物', fs=12.2, fill=AMBER, weight=600))
    b.append(txt(836, 380, '岩石碎屑（岩石圈）+ 有机物（生物圈）+ 水、空气', fs=10.6, fill='#8A7A5E'))
    b.append(txt(836, 452, '地壳厚度不均：大陆约 30～40 km，海洋仅几千米', fs=10.8, fill='#93A5AE'))
    return svg(w, h, ''.join(b))


# ---------- 4.1 地形的变化 ----------
def fig_landform(w=1010, h=470):
    b = [defs(RED, AMBER, BLUE, GREEN)]
    b.append(box(10, 10, 486, h - 20, '', color=RED, fill='#FFFCFB', stroke_w=1.2))
    b.append(box(514, 10, 486, h - 20, '', color=GREEN, fill='#FBFEFB', stroke_w=1.2))
    b.append(txt(253, 44, '内力作用：来自地球内部', fs=18, fill=RED, weight=700))
    b.append(txt(757, 44, '外力作用：来自太阳能与重力', fs=18, fill=GREEN, weight=700))
    b.append(txt(253, 66, '使地表变得高低起伏', fs=12, fill='#7A8C95'))
    b.append(txt(757, 66, '使地表趋于平缓', fs=12, fill='#7A8C95'))

    # 褶皱（上）
    for k, col in enumerate(['#E9D2B0', '#D9BC93', '#C9A24A']):
        base = 112 + k * 18
        path = f'M 34 {base}'
        for i in range(3):
            path += ' q 34 -26 68 0 q 34 26 68 0'
        b.append(f'<path d="{path}" fill="none" stroke="{col}" stroke-width="8" stroke-linecap="round"/>')
    b.append(txt(253, 200, '岩层弯曲 → 褶皱，山脉由此形成', fs=12.2, fill='#6B5327'))

    # 断层（下）
    b.append(f'<path d="M 60 246 L 210 246 L 210 300 L 60 300 Z" fill="#E9D2B0" stroke="#C9A24A" stroke-width="1.4"/>')
    b.append(f'<path d="M 240 264 L 400 264 L 400 318 L 240 318 Z" fill="#D9BC93" stroke="#C9A24A" stroke-width="1.4"/>')
    b.append(f'<path d="M 60 300 L 210 300 M 240 318 L 400 318" stroke="#8C7A5B" stroke-width="4"/>')
    b.append(f'<path d="M 224 238 L 214 300 M 232 238 L 222 300" stroke="#8C7A5B" stroke-width="2.4"/>')
    b.append(arrow(320, 258, 320, 240, color=RED, w=2.2))
    b.append(arrow(320, 324, 320, 342, color=RED, w=2.2))
    b.append(txt(253, 356, '岩层断裂、错动 → 断层，形成裂谷与陡崖', fs=12.2, fill='#6B5327'))
    b.append(txt(253, 390, '火山与地震：地壳运动激烈的表现', fs=12, fill='#6B5327'))
    b.append(txt(253, 414, '喜马拉雅山上的海洋化石：地壳抬升的证据', fs=12, fill='#6B5327'))
    b.append(txt(253, 444, '特点：缓慢而宏大，短时间内难以察觉', fs=11.6, fill='#93A5AE'))

    # 外力：三列图标
    cols = [(600, '风化', '岩石崩解破碎'), (730, '流水', '侵蚀、搬运、堆积'), (860, '风力', '搬运沙粒、堆积')]
    for cx, name, note in cols:
        b.append(f'<circle cx="{cx}" cy="118" r="38" fill="#FBFEF7" stroke="{GREEN}" stroke-width="1.2"/>')
        if name == '风化':
            b.append(f'<path d="M {cx - 16} 108 q 14 -12 28 2 q 10 10 2 22 q -14 12 -28 2 q -10 -12 -2 -26 Z" fill="#D8CDB6" stroke="#8C7A5B"/>')
            b.append(f'<path d="M {cx - 6} 132 q 6 8 14 6" stroke="#8C7A5B" stroke-width="1.2" fill="none"/>')
        elif name == '流水':
            b.append(f'<path d="M {cx - 18} 100 q 16 12 6 30 q -10 16 -20 8" fill="none" stroke="#4B7FA6" stroke-width="2.6"/>')
            b.append(f'<path d="M {cx + 12} 100 q 12 14 2 28" fill="none" stroke="#4B7FA6" stroke-width="2.6"/>')
            b.append(f'<path d="M {cx - 20} 146 q 18 -6 34 4" stroke="#C9A24A" stroke-width="5" fill="none" stroke-linecap="round"/>')
        else:
            b.append(f'<path d="M {cx - 26} 104 q 20 -6 38 2 M {cx - 30} 116 q 26 -6 46 4 M {cx - 22} 128 q 18 -4 32 2" stroke="#B9A98A" stroke-width="1.8" fill="none"/>')
            b.append(f'<path d="M {cx - 24} 146 q 18 -12 38 -2 q 6 6 0 10 q -20 8 -38 -8 Z" fill="#EADFC8" stroke="#C9A24A" stroke-width="1"/>')
        b.append(txt(cx, 182, name, fs=14, fill=GREEN, weight=700))
        b.append(txt(cx, 204, note, fs=10.8, fill='#7A8C95'))

    b.append(txt(757, 256, '冰川刨蚀、海浪拍击，同样在雕塑地表', fs=12.4, fill='#4B6472'))
    b.append(txt(757, 288, '长江三角洲是流水的堆积，黄土高原的沟壑是流水的侵蚀', fs=11.8, fill='#7A8C95'))
    b.append(txt(757, 316, '风蚀蘑菇、沙丘是风力的作品', fs=11.8, fill='#7A8C95'))
    b.append(txt(757, 356, '内外力同时进行：内力造出高山，外力把它削平', fs=12.2, fill='#2C8355', weight=600))
    b.append(txt(757, 444, '特点：缓慢但持续，日积月累改变地貌', fs=11.6, fill='#93A5AE'))
    return svg(w, h, ''.join(b))


# ---------- 4.2 土壤的形成 ----------
def fig_weather(w=1000, h=470):
    b = [defs(AMBER, GREEN, BLUE, RED)]
    stages = [
        ('裸露的岩石', ['岩浆岩、沉积岩', '在冷热、水、冰的作用下'], '#D8CDB6', '#8C7A5B'),
        ('风化成碎屑', ['物理风化：热胀冷缩、冰劈', '化学风化：水与空气的作用'], '#E4D6BC', '#A9793F'),
        ('混入腐殖质', ['动植物遗体被分解', '形成腐殖质，颜色变深'], '#B99A66', '#7A6040'),
        ('成熟土壤', ['分三层：表层、淋溶层、母质层', '能供植物生长'], '#8C6B45', '#5A4630'),
    ]
    x0 = 128
    base = 268
    for i, (t, lines, fill, col) in enumerate(stages):
        cx = x0 + i * 246
        b.append(f'<line x1="{cx - 96}" y1="{base + 6}" x2="{cx + 96}" y2="{base + 6}" stroke="#D9CBB4" stroke-width="2"/>')
        if i == 0:
            b.append(f'<path d="M {cx - 86} {base} L {cx - 62} {base - 74} L {cx - 22} {base - 104} '
                     f'L {cx + 18} {base - 96} L {cx + 54} {base - 66} L {cx + 86} {base} Z" fill="{fill}" stroke="{col}" stroke-width="1.8"/>')
            b.append(f'<path d="M {cx - 62} {base - 74} L {cx - 10} {base - 54} L {cx + 18} {base - 96}" fill="none" stroke="{col}" stroke-width="1.1" opacity=".55"/>')
            b.append(f'<path d="M {cx + 54} {base - 66} L {cx + 6} {base - 46} L {cx - 44} {base - 60}" fill="none" stroke="{col}" stroke-width="1.1" opacity=".45"/>')
        else:
            b.append(f'<path d="M {cx - 88} {base} q 22 -84 88 -84 q 66 0 88 84 Z" fill="{fill}" stroke="{col}" stroke-width="1.8"/>')
            if i == 1:
                for dx, dy in [(-40, 0), (-6, 6), (30, 2)]:
                    b.append(f'<path d="M {cx + dx} {base - 6} l {dx // 8} -34 l {-dx // 10} -22" fill="none" stroke="#8C7A5B" stroke-width="1.4" opacity=".75"/>')
                b.append(f'<circle cx="{cx + 52}" cy="{base - 24}" r="4" fill="#F2EADB" stroke="#A9793F"/>')
                b.append(f'<circle cx="{cx - 62}" cy="{base - 18}" r="3.4" fill="#F2EADB" stroke="#A9793F"/>')
            if i >= 2:
                for k, (dx, dy) in enumerate([(-52, -18), (-24, -34), (6, -44), (34, -30), (56, -14), (-8, -14), (22, -18)]):
                    b.append(f'<circle cx="{cx + dx}" cy="{base + dy}" r="2.6" fill="#5A4630" opacity=".55"/>')
            if i >= 2:
                for k in range(3):
                    bx = cx - 44 + k * 40
                    b.append(f'<path d="M {bx} {base - 80} l 0 -22 M {bx} {base - 92} l -10 -12 M {bx} {base - 92} l 10 -12" '
                             f'stroke="{GREEN}" stroke-width="2.2" fill="none" stroke-linecap="round"/>')
            if i == 3:
                b.append(f'<path d="M {cx - 88} {base} q 22 -84 88 -84 q 66 0 88 84 Z" fill="none" stroke="{col}" stroke-width="1.8"/>')
                b.append(f'<path d="M {cx - 84} {base - 26} q 34 -22 84 -22 q 50 0 84 22" fill="none" stroke="#5A4630" stroke-width="1.4" opacity=".8"/>')
                b.append(f'<path d="M {cx - 76} {base - 52} q 34 -18 76 -18 q 42 0 76 18" fill="none" stroke="#5A4630" stroke-width="1.4" opacity=".6"/>')
                b.append(txt(cx + 96, base - 40, '表层', fs=10.4, fill='#5A4630', anchor='start'))
                b.append(txt(cx + 96, base - 16, '淋溶层', fs=10.4, fill='#5A4630', anchor='start'))
                b.append(txt(cx + 96, base + 12, '母质层', fs=10.4, fill='#5A4630', anchor='start'))
        b.append(txt(cx, 316, t, fs=15, fill=col, weight=700))
        for k, ln in enumerate(lines):
            b.append(txt(cx, 338 + k * 18, ln, fs=11.4, fill='#7A8C95'))
        if i < 3:
            b.append(arrow(cx + 96, base - 46, cx + 148, base - 46, color=GRAY, w=2.2))
    b.append(txt(500, 442, '成土过程极慢：形成 1 cm 厚的土壤，往往需要上百年甚至更久', fs=12.6, fill='#93A5AE'))
    return svg(w, h, ''.join(b))


# ---------- 4.3 根系、茎与运输 ----------
def fig_rootstem(w=1010, h=520):
    b = [defs(GREEN, AMBER, BLUE, RED, PURPLE)]
    # 直根系
    b.append(f'<line x1="60" y1="66" x2="290" y2="66" stroke="#E4D6BC" stroke-width="3"/>')
    b.append(f'<path d="M 175 70 L 175 190" stroke="#A9793F" stroke-width="6" stroke-linecap="round"/>')
    for k in range(5):
        y = 96 + k * 22
        b.append(f'<path d="M 175 {y} q -26 12 -40 30" stroke="#A9793F" stroke-width="3" fill="none" stroke-linecap="round"/>')
        b.append(f'<path d="M 175 {y + 8} q 26 12 40 30" stroke="#A9793F" stroke-width="3" fill="none" stroke-linecap="round"/>')
    b.append(txt(175, 224, '直根系', fs=15, fill=AMBER, weight=700))
    b.append(txt(175, 246, '有明显主根和侧根，如大豆、青菜', fs=11.6, fill='#7A8C95'))
    # 须根系
    b.append(f'<line x1="330" y1="66" x2="560" y2="66" stroke="#E4D6BC" stroke-width="3"/>')
    for k in range(7):
        x = 400 + (k - 3) * 14
        b.append(f'<path d="M 445 70 q {x - 445} 80 {x - 445} 150" stroke="#A9793F" stroke-width="3" fill="none" stroke-linecap="round"/>')
    b.append(txt(445, 224, '须根系', fs=15, fill=AMBER, weight=700))
    b.append(txt(445, 246, '无明显主根，如水稻、葱', fs=11.6, fill='#7A8C95'))

    # 茎横切
    cx, cy = 700, 172
    b.append(f'<circle cx="{cx}" cy="{cy}" r="104" fill="#F6E7C9" stroke="#8C7A5B" stroke-width="2"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="88" fill="#E4D6BC" stroke="#8C7A5B" stroke-width="1.2"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="64" fill="#F3E7CF" stroke="#8C7A5B" stroke-width="1.2"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="40" fill="#EFE0C2" stroke="#8C7A5B" stroke-width="1.2"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="18" fill="#FFFDF4" stroke="#8C7A5B" stroke-width="1.2"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="76" fill="none" stroke="{GREEN}" stroke-width="7" opacity=".5"/>')
    for k in range(8):
        a = k * math.pi / 4
        b.append(f'<circle cx="{cx + 54 * math.cos(a):.0f}" cy="{cy + 54 * math.sin(a):.0f}" r="6" fill="#BFD9F0" stroke="{BLUE}" stroke-width="1"/>')
    labels = [
        ('树皮', 700, 70, 816, 58, '#8C7A5B'),
        ('韧皮部（筛管）', 752, 110, 816, 96, GREEN),
        ('形成层', 764, 148, 816, 140, '#C4667E'),
        ('木质部（导管）', 748, 214, 816, 196, BLUE),
        ('髓', 700, 172, 816, 244, AMBER),
    ]
    for name, ax, ay, tx, ty, col in labels:
        b.append(f'<line x1="{ax}" y1="{ay}" x2="{tx - 8}" y2="{ty - 4}" stroke="{col}" stroke-width="1" stroke-dasharray="4 3"/>')
        b.append(f'<circle cx="{ax}" cy="{ay}" r="2.8" fill="{col}"/>')
        b.append(txt(tx, ty, name, fs=12.4, fill=col, weight=700, anchor='start', halo=True))

    # 运输
    b.append(f'<path d="M 120 300 L 120 470" stroke="{BLUE}" stroke-width="8" stroke-linecap="round" opacity=".55"/>')
    b.append(arrow(120, 452, 120, 316, color=BLUE, w=2.4))
    b.append(txt(150, 330, '导管：水和无机盐', fs=12.6, fill=BLUE, anchor='start', weight=600))
    b.append(txt(150, 350, '自下而上，在木质部中', fs=11.4, fill='#7A8C95', anchor='start'))
    b.append(f'<path d="M 420 300 L 420 470" stroke="{GREEN}" stroke-width="8" stroke-linecap="round" opacity=".55"/>')
    b.append(arrow(420, 318, 420, 454, color=GREEN, w=2.4))
    b.append(txt(450, 330, '筛管：有机物', fs=12.6, fill=GREEN, anchor='start', weight=600))
    b.append(txt(450, 350, '自上而下，在韧皮部中', fs=11.4, fill='#7A8C95', anchor='start'))
    b.append(txt(760, 330, '实验证据：', fs=12.4, fill='#4B6472', anchor='start', weight=600))
    b.append(txt(760, 352, '红墨水染红木质部 → 导管运水', fs=11.6, fill='#7A8C95', anchor='start'))
    b.append(txt(760, 372, '环剥树皮后上方形成枝瘤 → 筛管运有机物', fs=11.6, fill='#7A8C95', anchor='start'))
    b.append(txt(760, 392, '形成层细胞分裂 → 茎逐年加粗', fs=11.6, fill='#7A8C95', anchor='start'))
    b.append(txt(505, 500, '根尖的根毛区是吸水的主要部位；根、茎、叶中的导管相互连通', fs=12.2, fill='#93A5AE'))
    return svg(w, h, ''.join(b))

# ---------- 4.3 吸水与运输全图 ----------
def fig_uptake(w=1000, h=470):
    b = [defs(TEAL, GREEN, AMBER, BLUE, RED)]
    # 土壤
    b.append(f'<rect x="40" y="316" width="300" height="86" rx="8" fill="#E7D9BE" stroke="#C9A24A"/>')
    b.append(txt(60, 336, '土壤溶液', fs=12, fill='#7A5E2E', anchor='start'))
    # 植株
    b.append(f'<path d="M 190 322 L 190 150" stroke="#2C8355" stroke-width="9" stroke-linecap="round"/>')
    for dx, dy, s in [(-1, 0, 1), (1, -18, 1), (-1, -36, 1)]:
        b.append(f'<path d="M 190 {322 + dy} q {28 * dx} 6 {44 * dx} 26" stroke="#8C6B45" stroke-width="3" fill="none"/>')
    # 根毛
    for k in range(6):
        x = 196 + k * 22
        b.append(f'<path d="M {x} 348 q 8 10 2 18" stroke="#B99A66" stroke-width="1.6" fill="none"/>')
    b.append(txt(60, 392, '根毛：吸收水和无机盐的主要部位', fs=11, fill='#7A5E2E', anchor='start'))
    # 叶
    b.append(f'<path d="M 190 156 q -58 -34 -96 -6 q 34 40 96 6 Z" fill="#CDE8DA" stroke="{GREEN}" stroke-width="2"/>')
    b.append(f'<path d="M 190 156 q 58 -34 96 -6 q -34 40 -96 6 Z" fill="#CDE8DA" stroke="{GREEN}" stroke-width="2"/>')
    b.append(txt(190, 100, '叶：光合作用制造有机物', fs=12, fill=GREEN, weight=700))
    b.append(txt(190, 120, '蒸腾作用散失水分', fs=11.4, fill='#7A8C95'))
    # 上升箭头（导管）
    b.append(arrow(232, 300, 232, 176, color=BLUE, w=3))
    b.append(txt(246, 250, '导管：水和无机盐自下而上', fs=12, fill=BLUE, anchor='start', weight=700))
    b.append(txt(246, 270, '在木质部中', fs=11.2, fill='#7A8C95', anchor='start'))
    # 下行箭头（筛管）
    b.append(arrow(150, 176, 150, 300, color=AMBER, w=3))
    b.append(txt(136, 250, '筛管：有机物自上而下', fs=12, fill=AMBER, anchor='end', weight=700))
    b.append(txt(136, 270, '在韧皮部中', fs=11.2, fill='#7A8C95', anchor='end'))
    # 茎横切放大
    b.append(txt(600, 96, '茎的横切：两条通道各走各的', fs=13.4, fill=INK, weight=700))
    cx, cy, r = 600, 236, 96
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#FBF4E4" stroke="#A9793F" stroke-width="2"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{r - 16}" fill="#F3E6CB" stroke="#A9793F" stroke-width="1.2"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{r - 52}" fill="#EFE0C0" stroke="#A9793F" stroke-width="1.2"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="14" fill="#E4D3A8" stroke="#A9793F"/>')
    for k in range(8):
        import math as _m
        a = k * _m.pi / 4
        b.append(f'<circle cx="{cx + 34 * _m.cos(a):.1f}" cy="{cy + 34 * _m.sin(a):.1f}" r="5.5" fill="#DCEBF7" stroke="{BLUE}" stroke-width="1.4"/>')
        b.append(f'<circle cx="{cx + 74 * _m.cos(a + 0.39):.1f}" cy="{cy + 74 * _m.sin(a + 0.39):.1f}" r="4.6" fill="#E4F1DA" stroke="{GREEN}" stroke-width="1.4"/>')
    b.append(f'<line x1="{cx + 96}" y1="{cy - 40}" x2="742" y2="196" stroke="{BLUE}" stroke-width="1" stroke-dasharray="4 3"/>')
    b.append(txt(748, 200, '木质部 · 导管（运水）', fs=11.6, fill=BLUE, anchor='start'))
    b.append(f'<line x1="{cx + 74}" y1="{cy + 74}" x2="742" y2="288" stroke="{GREEN}" stroke-width="1" stroke-dasharray="4 3"/>')
    b.append(txt(748, 292, '韧皮部 · 筛管（运有机物）', fs=11.6, fill=GREEN, anchor='start'))
    b.append(txt(600, 358, '形成层在木质部与韧皮部之间，细胞分裂使茎加粗', fs=11.6, fill='#7A8C95'))
    # 氮磷钾
    b.append(box(40, 418, 920, 40, '', color=GREEN, fill='#FBFDF8'))
    b.append(txt(500, 444, '无机盐三要素：氮促枝叶 · 磷促根与果实 · 钾使茎秆健壮（缺氮叶发黄、缺磷叶发紫、缺钾易倒伏）', fs=11.8, fill='#4F6B3A'))
    return svg(w, h, ''.join(b))
