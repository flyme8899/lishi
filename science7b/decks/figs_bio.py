# -*- coding: utf-8 -*-
"""第一章补充图解。"""
import math

from figbase import (AMBER, BLUE, GREEN, GRAY, INK, LINE, PAPER, PURPLE, RED, SOFT, TEAL,
                     arrow, box, defs, multi, sp, svg, txt)


# ---------- 1.1 植物组织与动物组织 ----------
def _ico_protect(x, y):
    cells = ''
    for r in range(2):
        for c in range(5):
            cells += (f'<rect x="{x + c * 11}" y="{y + r * 11}" width="9" height="9" rx="2" '
                      f'fill="#CDE8DA" stroke="{GREEN}" stroke-width="1"/>')
    return (cells + f'<path d="M {x - 2} {y + 26} L {x + 56} {y + 26}" stroke="#C9A24A" stroke-width="4"/>'
            f'<rect x="{x}" y="{y + 26}" width="56" height="10" fill="#E8D5A9"/>')


def _ico_vessel(x, y):
    o = f'<rect x="{x + 18}" y="{y}" width="20" height="54" rx="9" fill="#DCEBF7" stroke="{BLUE}" stroke-width="1.4"/>'
    for k in range(4):
        o += f'<line x1="{x + 18}" y1="{y + 11 + k * 11}" x2="{x + 38}" y2="{y + 11 + k * 11}" stroke="{BLUE}" stroke-width="1.2" opacity=".55"/>'
    o += f'<path d="M {x + 28} {y + 46} L {x + 28} {y + 8}" stroke="{BLUE}" stroke-width="2" marker-end="url(#ah-2A6BA8)"/>'
    return o


def _ico_nutri(x, y):
    return (f'<circle cx="{x + 28}" cy="{y + 27}" r="25" fill="#DFF0CF" stroke="{GREEN}" stroke-width="1.4"/>'
            f'<circle cx="{x + 28}" cy="{y + 29}" r="14" fill="#F2FAE9" stroke="#9BC27A"/>'
            f'<circle cx="{x + 20}" cy="{y + 19}" r="4" fill="#7FA45A"/>'
            f'<circle cx="{x + 34}" cy="{y + 19}" r="3" fill="#7FA45A"/>')


def _ico_mech(x, y):
    return (f'<rect x="{x + 8}" y="{y + 4}" width="40" height="46" rx="6" fill="#F6E7C9" stroke="{AMBER}" stroke-width="3"/>'
            f'<rect x="{x + 17}" y="{y + 13}" width="22" height="28" rx="4" fill="#FFFDF6" stroke="{AMBER}" stroke-width="1.2"/>')


def _ico_meri(x, y):
    o = ''
    for r in range(3):
        for c in range(3):
            o += (f'<rect x="{x + c * 17}" y="{y + r * 17}" width="14" height="14" rx="4" '
                  f'fill="#E9E3F7" stroke="{PURPLE}" stroke-width="1.3"/>')
    o += f'<circle cx="{x + 22}" cy="{y + 22}" r="4" fill="{PURPLE}"/><circle cx="{x + 41}" cy="{y + 22}" r="4" fill="{PURPLE}"/>'
    return o


def fig_organs(w=1020, h=618):
    b = [defs(GREEN, BLUE, AMBER, PURPLE, RED, TEAL)]
    b.append(box(10, 8, 494, h - 16, '', color=GREEN, fill='#FCFEFB', stroke_w=1.2))
    b.append(box(516, 8, 494, h - 16, '', color=RED, fill='#FFFCFB', stroke_w=1.2))
    b.append(txt(257, 42, '植物的五种基本组织', fs=20, fill=GREEN, weight=700))
    b.append(txt(763, 42, '动物的四种基本组织', fs=20, fill=RED, weight=700))
    b.append(txt(257, 64, '形态相似、结构和功能相同的细胞群 → 组织', fs=12.5, fill='#7A8C95'))
    b.append(txt(763, 64, '同一器官里常同时存在多种组织', fs=12.5, fill='#7A8C95'))

    plant = [
        ('p1', '保护组织', '根、茎、叶表面的表皮细胞', '保护内部柔嫩部分', _ico_protect, GREEN),
        ('p2', '输导组织', '导管运水和无机盐，筛管运有机物', '运输，贯穿根、茎、叶', _ico_vessel, BLUE),
        ('p3', '营养组织', '细胞壁薄、液泡大，含叶绿体', '储藏营养、进行光合作用', _ico_nutri, '#5F8C34'),
        ('p4', '机械组织', '细胞壁增厚，见于茎、叶柄、果皮', '支撑与保护', _ico_mech, AMBER),
        ('p5', '分生组织', '根尖、茎尖，细胞小、核大、排列紧密', '持续或周期性分裂', _ico_meri, PURPLE),
    ]
    y = 80
    for sid, name, where, func, icon, col in plant:
        b.append(f'<g class="sp" id="{sid}">')
        b.append(f'<rect x="24" y="{y}" width="466" height="92" rx="12" fill="#FFFFFF" stroke="{col}" stroke-width="1.3"/>')
        b.append(icon(40, y + 18))
        b.append(txt(114, y + 30, name, fs=17, fill=col, anchor='start', weight=700))
        b.append(txt(114, y + 53, where, fs=12.5, fill='#4B6472', anchor='start'))
        b.append(txt(114, y + 75, '作用：' + func, fs=12.5, fill='#7A8C95', anchor='start'))
        b.append('</g>')
        y += 97

    animal = [
        ('a1', '上皮组织', '覆盖体表、衬在体内管道内壁', '保护、分泌、吸收'),
        ('a2', '结缔组织', '血液、骨、脂肪、肌腱都属于它', '支持、连接、营养、保护'),
        ('a3', '肌肉组织', '心肌、骨骼肌、平滑肌', '收缩与舒张，产生运动'),
        ('a4', '神经组织', '神经元与神经胶质细胞', '接受刺激、产生并传导兴奋'),
    ]
    def _icons(sid, y):
        if sid == 'a1':
            return ''.join(f'<rect x="{544 + i * 12}" y="{y + 14}" width="8" height="38" rx="3" fill="#F3C9C0" stroke="{RED}" stroke-width="1"/>' for i in range(4))
        if sid == 'a2':
            return (f'<circle cx="558" cy="{y + 30}" r="8" fill="#F3C9C0" stroke="{RED}"/>'
                    f'<circle cx="584" cy="{y + 44}" r="9" fill="#F3C9C0" stroke="{RED}"/>'
                    f'<path d="M 546 {y + 50} Q 566 {y + 32} 592 {y + 20}" stroke="{RED}" stroke-width="1.2" fill="none" opacity=".7"/>')
        if sid == 'a3':
            return ''.join(f'<path d="M {546 + i * 13} {y + 54} Q {552 + i * 13} {y + 34} {546 + i * 13} {y + 14}" stroke="{RED}" stroke-width="5" fill="none" stroke-linecap="round" opacity=".5"/>' for i in range(4))
        return (f'<circle cx="556" cy="{y + 34}" r="10" fill="#F3C9C0" stroke="{RED}"/>'
                f'<path d="M 566 {y + 28} L 583 {y + 18} M 566 {y + 34} L 586 {y + 34} M 566 {y + 40} L 583 {y + 50}" stroke="{RED}" stroke-width="1.6"/>')

    y = 80
    for sid, name, where, func in animal:
        b.append(f'<g class="sp" id="{sid}">')
        b.append(f'<rect x="530" y="{y}" width="468" height="106" rx="12" fill="#FFFFFF" stroke="{RED}" stroke-width="1.3"/>')
        b.append(f'<rect x="538" y="{y + 14}" width="58" height="58" rx="8" fill="#FBEDEA" stroke="{RED}" stroke-width="1"/>')
        b.append(_icons(sid, y))
        b.append(txt(614, y + 32, name, fs=17, fill=RED, anchor='start', weight=700))
        b.append(txt(614, y + 57, where, fs=12.5, fill='#4B6472', anchor='start'))
        b.append(txt(614, y + 80, '功能：' + func, fs=12.5, fill='#7A8C95', anchor='start'))
        b.append('</g>')
        y += 111

    b.append(txt(257, 600, '标本：叶的横切、茎的横切上能同时找到五类组织', fs=11.8, fill='#93A5AE'))
    b.append(txt(763, 600, '器官 = 多种组织按次序结合，如胃壁含上皮、肌肉、结缔、神经', fs=11.8, fill='#93A5AE'))
    return svg(w, h, ''.join(b))


# ---------- 1.1 细胞分裂 ----------
def _x_chrom(cx, cy, col, s=13, w=4.2, op=1):
    return (f'<path d="M {cx - s} {cy - s} L {cx + s} {cy + s}" stroke="{col}" stroke-width="{w}" '
            f'stroke-linecap="round" opacity="{op}"/>'
            f'<path d="M {cx + s} {cy - s} L {cx - s} {cy + s}" stroke="{col}" stroke-width="{w}" '
            f'stroke-linecap="round" opacity="{op}"/>')


def _rod(cx, cy, col, h=22, w=4.2, op=1):
    return (f'<path d="M {cx} {cy - h / 2} L {cx} {cy + h / 2}" stroke="{col}" stroke-width="{w}" '
            f'stroke-linecap="round" opacity="{op}"/>')


def fig_mitosis(w=1000, h=426):
    b = [defs(TEAL, BLUE, AMBER, GREEN)]
    stages = [
        ('母细胞', '4 条染色体', '核内遗传物质先复制，数量加倍', '#EAF6F5', TEAL),
        ('复制后', '8 条染色单体', '每条染色体变成两条姐妹染色单体', '#EAF1FA', BLUE),
        ('分裂中', '分向两极', '核一分为二，染色单体平均分开', '#FCF3E4', AMBER),
        ('两个子细胞', '各 4 条', '子细胞与母细胞遗传物质相同', '#EAF6EF', GREEN),
    ]
    x0, gap, r = 128, 246, 62
    for i, (name, num, note, bg, col) in enumerate(stages):
        cx, cy = x0 + i * gap, 168
        b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{bg}" stroke="{col}" stroke-width="2"/>')
        if i == 0:
            for dx, dy in [(-26, -18), (24, -22), (-22, 22), (26, 18)]:
                b.append(_x_chrom(cx + dx, cy + dy, col, s=9, w=3.6))
        elif i == 1:
            for dx, dy in [(-26, -18), (24, -22), (-22, 22), (26, 18)]:
                b.append(_x_chrom(cx + dx, cy + dy, col, s=10, w=4.6))
        elif i == 2:
            b.append(f'<line x1="{cx}" y1="{cy - r + 10}" x2="{cx}" y2="{cy + r - 10}" stroke="{col}" '
                     f'stroke-width="1.6" stroke-dasharray="6 5" opacity=".8"/>')
            for k in range(4):
                b.append(_rod(cx - 36 + k * 24, cy - 26, col))
                b.append(_rod(cx - 36 + k * 24, cy + 26, col))
        else:
            b.append(f'<circle cx="{cx - 28}" cy="{cy}" r="36" fill="#FFFFFF" stroke="{col}" stroke-width="1.6"/>')
            b.append(f'<circle cx="{cx + 28}" cy="{cy}" r="36" fill="#FFFFFF" stroke="{col}" stroke-width="1.6"/>')
            for k in range(2):
                b.append(_rod(cx - 38 + k * 22, cy, col, h=20, w=3.8))
                b.append(_rod(cx + 18 + k * 22, cy, col, h=20, w=3.8))
        b.append(txt(cx, 258, name, fs=17, fill=col, weight=700))
        b.append(txt(cx, 282, num, fs=13.5, fill='#4B6472'))
        b.append(txt(cx, 306, note, fs=11.8, fill='#8A9BA4'))
        if i < 3:
            b.append(arrow(cx + r + 12, cy, cx + gap - r - 18, cy, color=GRAY, w=2.2))
    b.append(box(60, 336, 880, 66, '', color=AMBER, fill='#FFFCF4'))
    b.append(txt(500, 362, '关键：分裂前遗传物质复制加倍，分裂时平均分配——新细胞和原细胞的遗传物质一样', fs=14, fill='#6B5327'))
    b.append(txt(500, 386, '细胞生长＝吸收营养、合成自身物质而长大；细胞分化＝形态、结构、功能发生差异', fs=12.5, fill='#8A7A5E'))
    return svg(w, h, ''.join(b))


# ---------- 1.2 人的生殖系统与胚胎发育 ----------
def fig_human_repro(w=1020, h=586):
    b = [defs(RED, AMBER, BLUE)]
    # 子宫
    b.append(f'<path d="M 300 96 C 246 96 216 140 216 196 C 216 246 238 292 274 320 '
             f'L 300 336 L 326 320 C 362 292 384 246 384 196 C 384 140 354 96 300 96 Z" '
             f'fill="#FDEFF1" stroke="{RED}" stroke-width="2.2"/>')
    # 输卵管
    b.append(f'<path d="M 262 106 C 224 92 176 92 150 112 C 136 122 132 138 140 150" '
             f'stroke="#E7A8B4" stroke-width="9" fill="none" stroke-linecap="round"/>')
    b.append(f'<path d="M 338 106 C 376 92 424 92 450 112 C 464 122 468 138 460 150" '
             f'stroke="#E7A8B4" stroke-width="9" fill="none" stroke-linecap="round"/>')
    # 卵巢
    b.append(f'<ellipse cx="142" cy="164" rx="23" ry="17" fill="#F7D9DE" stroke="{RED}" stroke-width="1.8"/>')
    b.append(f'<ellipse cx="458" cy="164" rx="23" ry="17" fill="#F7D9DE" stroke="{RED}" stroke-width="1.8"/>')
    # 阴道
    b.append(f'<path d="M 280 330 L 276 396 M 322 330 L 326 396" stroke="#E7A8B4" stroke-width="7" stroke-linecap="round"/>')
    # 胎儿
    b.append(f'<circle cx="300" cy="190" r="27" fill="#FBE3D2" stroke="{AMBER}" stroke-width="1.6"/>')
    b.append(f'<path d="M 300 216 C 336 220 344 254 330 278 C 322 292 306 296 298 286 C 290 276 286 258 292 244" '
             f'fill="#FBE3D2" stroke="{AMBER}" stroke-width="1.6"/>')
    b.append(f'<path d="M 316 240 q 16 4 12 16" stroke="{AMBER}" stroke-width="1.6" fill="none"/>')
    b.append(f'<path d="M 306 282 q 12 8 6 18" stroke="{AMBER}" stroke-width="1.6" fill="none"/>')
    b.append(f'<path d="M 300 244 q 14 12 6 26" stroke="{AMBER}" stroke-width="1.6" fill="none"/>')
    # 胎盘 + 脐带
    b.append(f'<path d="M 352 168 q 24 -34 12 -62 q -34 4 -46 34 q 6 22 34 28 Z" fill="#F6C9CF" stroke="{RED}" stroke-width="1.4"/>')
    b.append(f'<path d="M 314 232 q 26 -22 34 -44" stroke="{AMBER}" stroke-width="2.6" fill="none"/>')
    # 标注（右侧统一放置）
    labels = [
        ('输卵管', '精子与卵细胞在此结合，形成受精卵', 420, 108, 520, 108, RED),
        ('卵巢', '产生卵细胞，分泌雌性激素', 458, 158, 520, 158, RED),
        ('子宫', '胚胎和胎儿发育的场所', 356, 250, 520, 210, RED),
        ('胎盘', '胎儿与母体交换物质', 352, 150, 520, 262, AMBER),
        ('脐带', '连接胎儿与胎盘，输送物质', 330, 210, 520, 314, AMBER),
        ('阴道', '分娩时胎儿产出的通道', 322, 380, 520, 366, RED),
    ]
    for name, note, ax, ay, tx, ty, col in labels:
        b.append(f'<line x1="{ax}" y1="{ay}" x2="{tx - 8}" y2="{ty}" stroke="{col}" stroke-width="1.1" stroke-dasharray="4 3"/>')
        b.append(f'<circle cx="{ax}" cy="{ay}" r="3.2" fill="{col}"/>')
        b.append(txt(tx, ty - 5, name, fs=14, fill=col, weight=700, anchor='start'))
        b.append(txt(tx, ty + 14, note, fs=11.8, fill='#7A8C95', anchor='start'))

    # 时间轴
    ty = 470
    b.append(f'<line x1="86" y1="{ty}" x2="934" y2="{ty}" stroke="#D9C6A8" stroke-width="2"/>')
    nodes = [(150, '受精', ['精子与卵细胞结合，', '形成受精卵']),
             (390, '植入', ['受精卵分裂成胚泡，', '植入子宫内膜']),
             (630, '第 8 周', ['初具人形，', '主要器官形成']),
             (870, '第 38～40 周', ['胎儿成熟，分娩出生'])]
    for x, t, ds in nodes:
        b.append(f'<circle cx="{x}" cy="{ty}" r="9" fill="#FFFFFF" stroke="{RED}" stroke-width="2.6"/>')
        b.append(f'<circle cx="{x}" cy="{ty}" r="3.4" fill="{RED}"/>')
        b.append(txt(x, ty - 20, t, fs=14, fill=RED, weight=700))
        for k, ln in enumerate(ds):
            b.append(txt(x, ty + 26 + k * 17, ln, fs=11.6, fill='#6B7C86'))
    b.append(txt(510, 570, '受精部位是输卵管；胚胎在子宫内发育，通过胎盘、脐带与母体交换物质', fs=12.8, fill='#93A5AE'))
    return svg(w, h, ''.join(b))


# ---------- 1.2 鸟卵结构 ----------
def fig_egg(w=980, h=506):
    b = [defs(AMBER, RED, BLUE, GREEN)]
    cx, cy, rx, ry = 490, 258, 256, 162
    b.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#EFDDB6" stroke="#C9A24A" stroke-width="3"/>')
    b.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx - 13}" ry="{ry - 13}" fill="#FFFDF4" stroke="#E7D2A6" stroke-width="1.2"/>')
    # 气室：贴着钝端上侧
    b.append(f'<path d="M 296 176 Q 330 104 420 100 Q 392 142 300 186 Z" fill="#E4F0F9" stroke="#9FB9CC" stroke-width="1.4"/>')
    # 系带
    b.append(f'<path d="M 392 196 Q 344 214 306 224 Q 350 236 396 232" fill="none" stroke="#E4D3A8" stroke-width="6" stroke-linecap="round" opacity=".85"/>')
    b.append(f'<path d="M 588 316 Q 632 330 664 322 Q 628 300 586 292" fill="none" stroke="#E4D3A8" stroke-width="6" stroke-linecap="round" opacity=".85"/>')
    # 卵黄
    b.append(f'<ellipse cx="490" cy="272" rx="104" ry="92" fill="#F7C948" stroke="#D9A527" stroke-width="2"/>')
    b.append(f'<ellipse cx="490" cy="272" rx="88" ry="76" fill="none" stroke="#E9B437" stroke-width="1" opacity=".65"/>')
    # 胚盘
    b.append(f'<circle cx="470" cy="228" r="15" fill="#FFF6DA" stroke="#C9971F" stroke-width="1.6"/>')
    b.append(f'<circle cx="470" cy="228" r="5.6" fill="#F3D488" stroke="#C9971F" stroke-width="1"/>')

    items = [
        ('卵壳', '坚硬，保护内部，表面有气孔', 600, 108, 706, 76, '#A9793F', 'start'),
        ('气室', '在卵壳膜之间，贮存空气供胚胎呼吸', 372, 128, 118, 150, '#4B7FA6', 'start'),
        ('卵白', '含水与蛋白质，提供营养和水分', 656, 214, 706, 182, '#5F8C34', 'start'),
        ('胚盘', '含细胞核，是胚胎发育的部位', 470, 228, 516, 148, RED, 'start'),
        ('系带', '固定卵黄，减少震动', 320, 226, 130, 232, '#8C7A5B', 'start'),
        ('卵黄', '主要的营养物质', 470, 350, 130, 372, '#C9971F', 'start'),
    ]
    for name, note, ax, ay, tx, ty, col, anc in items:
        b.append(f'<line x1="{ax}" y1="{ay}" x2="{tx - 18}" y2="{ty - 8}" stroke="{col}" stroke-width="1" stroke-dasharray="4 3"/>')
        b.append(f'<circle cx="{ax}" cy="{ay}" r="3" fill="{col}"/>')
        b.append(txt(tx, ty, name, fs=13.5, fill=col, weight=700, anchor=anc, halo=True))
        b.append(txt(tx, ty + 19, note, fs=11.5, fill='#7A8C95', anchor=anc, halo=True))
    b.append(txt(490, 486, '鸟卵＝卵壳＋卵壳膜＋卵白＋卵黄＋胚盘＋气室＋系带；只有受精卵的胚盘才能发育成胚胎', fs=12.5, fill='#93A5AE'))
    return svg(w, h, ''.join(b))


# ---------- 1.3 种子结构 ----------
def fig_seed(w=1020, h=486):
    b = [defs(GREEN, AMBER, BLUE, RED)]
    # 菜豆：两片子叶 + 胚轴
    b.append(f'<ellipse cx="248" cy="226" rx="122" ry="94" fill="#F3E7CF" stroke="#B99A66" stroke-width="2.6"/>')
    b.append(f'<path d="M 300 150 C 336 172 344 216 330 250 C 316 282 286 300 252 302 L 252 150 Z" fill="#F0E1C0" stroke="#B99A66" stroke-width="1.6"/>')
    b.append(f'<path d="M 196 150 C 160 172 152 216 166 250 C 180 282 210 300 244 302 L 244 150 Z" fill="#FBF3DF" stroke="#B99A66" stroke-width="1.6"/>')
    # 胚芽、胚轴、胚根
    b.append(f'<path d="M 248 236 q -18 -22 -34 -22 M 248 236 q 18 -22 34 -22" stroke="{GREEN}" stroke-width="4.6" fill="none" stroke-linecap="round"/>')
    b.append(f'<path d="M 248 236 L 248 276" stroke="{AMBER}" stroke-width="6" stroke-linecap="round"/>')
    b.append(f'<path d="M 248 276 q 2 22 -8 32" stroke="{RED}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    b.append(f'<circle cx="248" cy="312" r="5" fill="#B99A66"/>')

    b.append(txt(248, 376, '菜豆种子（双子叶）', fs=15.5, fill=GREEN, weight=700))
    b.append(txt(248, 400, '种皮 + 胚（胚芽、胚轴、胚根、子叶 ×2）', fs=12, fill='#7A8C95'))
    b.append(txt(248, 422, '营养储存在两片肥厚的子叶里，遇碘变蓝', fs=12, fill='#7A8C95'))
    for t, x, y, tx, ty, col, anc in [('种皮', 150, 176, 86, 150, '#8C7A5B', 'start'),
                                     ('子叶', 190, 250, 96, 316, GREEN, 'start'),
                                     ('胚芽', 232, 214, 348, 176, GREEN, 'start'),
                                     ('胚轴', 252, 258, 348, 246, AMBER, 'start'),
                                     ('胚根', 244, 300, 348, 312, RED, 'start')]:
        b.append(f'<line x1="{x}" y1="{y}" x2="{tx - 10}" y2="{ty - 6}" stroke="{col}" stroke-width="1" stroke-dasharray="3 3"/>')
        b.append(txt(tx, ty - 4, t, fs=12.5, fill=col, weight=700, anchor=anc, halo=True))

    # 玉米纵切
    b.append(f'<path d="M 626 136 Q 706 106 786 138 Q 810 226 768 314 Q 700 346 638 304 Q 606 220 626 136 Z" '
             f'fill="#FBF1D8" stroke="#C9A24A" stroke-width="2.6"/>')
    b.append(f'<path d="M 700 124 Q 760 128 786 138 Q 810 226 768 314 Q 736 330 700 322 Q 722 220 700 124 Z" fill="#F5E3B4" stroke="#C9A24A" stroke-width="1.4"/>')
    b.append(f'<path d="M 676 186 Q 694 214 692 250 Q 690 288 672 302 Q 656 280 658 248 Q 660 212 676 186 Z" fill="#EAF4DC" stroke="{GREEN}" stroke-width="1.8"/>')
    b.append(f'<path d="M 668 190 q -16 -14 -28 -12" stroke="{GREEN}" stroke-width="4.4" fill="none" stroke-linecap="round"/>')
    b.append(f'<path d="M 664 246 q -18 2 -24 14" stroke="{AMBER}" stroke-width="4.4" fill="none" stroke-linecap="round"/>')
    b.append(f'<path d="M 672 302 q -10 18 -24 20" stroke="{RED}" stroke-width="4.4" fill="none" stroke-linecap="round"/>')

    b.append(txt(700, 376, '玉米种子（单子叶）', fs=15.5, fill=AMBER, weight=700))
    b.append(txt(700, 400, '种皮和果皮 + 胚乳 + 胚（含 1 片子叶）', fs=12, fill='#7A8C95'))
    b.append(txt(700, 422, '营养储存在胚乳里，胚乳遇碘变蓝', fs=12, fill='#7A8C95'))
    for t, x, y, tx, ty, col, anc in [('胚乳', 740, 210, 806, 168, AMBER, 'start'),
                                     ('子叶', 676, 220, 596, 180, GREEN, 'start'),
                                     ('胚芽', 646, 182, 566, 146, GREEN, 'start'),
                                     ('胚根', 652, 320, 566, 338, RED, 'start'),
                                     ('种皮和果皮', 616, 262, 520, 250, '#8C7A5B', 'start')]:
        b.append(f'<line x1="{x}" y1="{y}" x2="{tx - 10}" y2="{ty - 6}" stroke="{col}" stroke-width="1" stroke-dasharray="3 3"/>')
        b.append(txt(tx, ty - 4, t, fs=12.5, fill=col, weight=700, anchor=anc, halo=True))
    return svg(w, h, ''.join(b))


def fig_germinate(w=1000, h=478):
    b = [defs(GREEN, BLUE, AMBER)]
    stages = [('吸水膨胀', '种皮变软，体积增大'), ('胚根先出', '胚根突破种皮，向下生长'),
              ('胚轴伸长', '胚芽出土，展开幼叶'), ('幼苗', '子叶营养耗尽后脱落')]
    soil = 250
    for i in range(4):
        cx = 150 + i * 244
        b.append(f'<rect x="{cx - 60}" y="{soil}" width="156" height="26" fill="#EADFC8" opacity=".85"/>')
        b.append(f'<line x1="{cx - 60}" y1="{soil}" x2="{cx + 96}" y2="{soil}" stroke="#C9A24A" stroke-width="2"/>')
        if i == 0:
            b.append(f'<ellipse cx="{cx + 18}" cy="{soil - 22}" rx="30" ry="22" fill="#F3E7CF" stroke="#B99A66" stroke-width="2.2"/>')
            b.append(f'<path d="M {cx - 6} {soil - 30} q 18 -6 34 2" stroke="#B99A66" stroke-width="1.4" fill="none"/>')
        elif i == 1:
            b.append(f'<ellipse cx="{cx + 18}" cy="{soil - 30}" rx="27" ry="19" fill="#F3E7CF" stroke="#B99A66" stroke-width="2.2"/>')
            b.append(f'<path d="M {cx + 18} {soil - 12} q 2 26 -6 44" stroke="{AMBER}" stroke-width="4.4" fill="none" stroke-linecap="round"/>')
            b.append(f'<path d="M {cx + 12} {soil + 32} q 12 8 6 18 M {cx + 4} {soil + 26} q -10 10 -4 20" stroke="#C9A24A" stroke-width="1.8" fill="none"/>')
        elif i == 2:
            b.append(f'<ellipse cx="{cx - 22}" cy="{soil - 12}" rx="20" ry="13" fill="#F0E1C0" stroke="#B99A66" stroke-width="1.8"/>')
            b.append(f'<ellipse cx="{cx + 12}" cy="{soil - 12}" rx="20" ry="13" fill="#F0E1C0" stroke="#B99A66" stroke-width="1.8"/>')
            b.append(f'<path d="M {cx + 14} {soil - 10} L {cx + 14} {soil - 70}" stroke="{GREEN}" stroke-width="5" stroke-linecap="round"/>')
            b.append(f'<path d="M {cx + 14} {soil - 64} q -30 -26 -44 -8 q 16 20 44 8 Z" fill="#CDE8DA" stroke="{GREEN}" stroke-width="1.6"/>')
            b.append(f'<path d="M {cx + 14} {soil - 64} q 30 -26 44 -8 q -16 20 -44 8 Z" fill="#CDE8DA" stroke="{GREEN}" stroke-width="1.6"/>')
            b.append(f'<path d="M {cx + 14} {soil - 10} q -2 30 -16 40 M {cx + 14} {soil - 10} q 4 30 18 40" stroke="#C9A24A" stroke-width="2.4" fill="none"/>')
        else:
            b.append(f'<path d="M {cx + 10} {soil - 4} L {cx + 10} {soil - 96}" stroke="{GREEN}" stroke-width="5" stroke-linecap="round"/>')
            for k, (yy, sgn) in enumerate([(-88, -1), (-74, 1), (-58, -1)]):
                b.append(f'<path d="M {cx + 10} {soil + yy} q {34 * sgn} -22 {48 * sgn} -4 q {-18 * sgn} 20 {-48 * sgn} 4 Z" '
                         f'fill="#CDE8DA" stroke="{GREEN}" stroke-width="1.6"/>')
            b.append(f'<path d="M {cx + 10} {soil - 4} q -6 34 -22 48 M {cx + 10} {soil - 4} q 8 34 24 48 M {cx + 10} {soil - 30} q -26 22 -34 44" '
                     f'stroke="{AMBER}" stroke-width="3" fill="none" opacity=".8"/>')
        b.append(txt(cx + 18, 292, stages[i][0], fs=15, fill=GREEN, weight=700))
        b.append(txt(cx + 18, 314, stages[i][1], fs=11.6, fill='#7A8C95'))
        if i < 3:
            b.append(arrow(cx + 76, 196, cx + 176, 196, color=GRAY, w=2))
    # 底部：对照实验四组
    b.append(f'<rect x="20" y="342" width="960" height="118" rx="12" fill="#F7FAFC" stroke="#DEE7EC"/>')
    b.append(txt(40, 366, '对照实验：只有“水、空气、温度”中的一个是变量，其余条件相同', fs=12.6, fill='#5C6B73', anchor='start'))
    groups = [('甲', '有水 · 空气充足 · 20 ℃', '萌发', True),
              ('乙', '无水（干燥）', '不萌发', False),
              ('丙', '水淹没种子（缺氧）', '不萌发', False),
              ('丁', '有水 · 空气充足 · 0 ℃', '不萌发', False)]
    for i, (tag, cond, res, ok) in enumerate(groups):
        gx = 40 + i * 238
        b.append(f'<rect x="{gx}" y="378" width="222" height="68" rx="9" fill="#FFFFFF" stroke="{"#BFD8C9" if ok else "#E2E9EE"}"/>')
        b.append(f'<circle cx="{gx + 18}" cy="396" r="10" fill="{"#DCEFE2" if ok else "#EDF1F4"}"/>')
        b.append(txt(gx + 18, 400, tag, fs=11.5, fill="#3F5A48" if ok else '#7A8C95', weight=700))
        b.append(txt(gx + 34, 401, cond, fs=11.4, fill='#5C6B73', anchor='start'))
        b.append(txt(gx + 111, 432, res, fs=13.2, fill=GREEN if ok else RED, weight=700))
    return svg(w, h, ''.join(b))


# ---------- 1.3 芽的发育 ----------
def fig_bud(w=980, h=430):
    b = [defs(GREEN, AMBER, RED, '#C4667E')]
    b.append(f'<path d="M 240 396 C 236 320 242 210 238 96" stroke="#8C7A5B" stroke-width="9" fill="none" stroke-linecap="round"/>')
    b.append(f'<path d="M 240 210 C 286 200 318 184 336 160" stroke="#8C7A5B" stroke-width="6" fill="none" stroke-linecap="round"/>')
    b.append(f'<path d="M 239 300 C 200 292 172 276 158 254" stroke="#8C7A5B" stroke-width="6" fill="none" stroke-linecap="round"/>')
    b.append(f'<path d="M 238 96 q -16 -34 4 -56 q 20 22 4 56 Z" fill="#CDE8DA" stroke="{GREEN}" stroke-width="2"/>')
    b.append(f'<path d="M 252 66 L 292 54" stroke="{GRAY}" stroke-width="1" stroke-dasharray="3 3"/>')
    b.append(txt(298, 46, '顶芽（枝芽）', fs=13.5, fill=GREEN, weight=700, anchor='start', halo=True))
    b.append(txt(298, 64, '发育使主茎长高', fs=11.5, fill='#7A8C95', anchor='start'))
    b.append(f'<path d="M 336 160 q 20 -12 24 8 q -18 8 -24 -8 Z" fill="#CDE8DA" stroke="{GREEN}" stroke-width="2"/>')
    b.append(f'<path d="M 342 158 L 356 148" stroke="{GRAY}" stroke-width="1" stroke-dasharray="3 3"/>')
    b.append(txt(362, 138, '侧芽', fs=13.5, fill=GREEN, weight=700, anchor='start', halo=True))
    b.append(txt(362, 156, '叶腋处 → 侧枝', fs=11.5, fill='#7A8C95', anchor='start'))
    b.append(f'<ellipse cx="158" cy="248" rx="14" ry="18" fill="#F7D9DE" stroke="#C4667E" stroke-width="2"/>')
    b.append(txt(96, 250, '花芽', fs=13.5, fill='#C4667E', weight=700, anchor='end'))
    b.append(txt(96, 268, '发育成花', fs=11.5, fill='#7A8C95', anchor='end'))

    b.append(box(508, 56, 224, 322, '保留顶芽', color=GREEN, fill='#FBFEFB', stroke_w=1.2, fs=15))
    b.append(box(748, 56, 224, 322, '摘除顶芽', color=AMBER, fill='#FFFDF6', stroke_w=1.2, fs=15))
    b.append(f'<path d="M 620 356 L 620 118" stroke="#8C7A5B" stroke-width="7" stroke-linecap="round"/>')
    for y, dx in [(246, -1), (204, 1), (172, -1)]:
        b.append(f'<path d="M 620 {y} L {620 + 54 * dx} {y - 32}" stroke="#8C7A5B" stroke-width="4" stroke-linecap="round"/>')
        b.append(f'<circle cx="{620 + 58 * dx}" cy="{y - 36}" r="8" fill="#DFF0CF" stroke="{GREEN}" stroke-width="1.6"/>')
    b.append(f'<circle cx="620" cy="112" r="9" fill="#CDE8DA" stroke="{GREEN}" stroke-width="2"/>')
    b.append(txt(620, 396, '顶芽旺盛 → 侧芽受抑制', fs=11.6, fill='#7A8C95'))
    b.append(f'<path d="M 860 356 L 860 250" stroke="#8C7A5B" stroke-width="7" stroke-linecap="round"/>')
    for y, dx in [(250, -1), (250, 1), (214, -1), (214, 1)]:
        b.append(f'<path d="M 860 {y} L {860 + 58 * dx} {y - 38}" stroke="#8C7A5B" stroke-width="4.4" stroke-linecap="round"/>')
        b.append(f'<circle cx="{860 + 62 * dx}" cy="{y - 42}" r="9" fill="#DFF0CF" stroke="{AMBER}" stroke-width="1.8"/>')
    b.append(f'<path d="M 846 246 L 874 246" stroke="{RED}" stroke-width="3" stroke-dasharray="4 4"/>')
    b.append(txt(860, 396, '摘心 → 侧枝多发，结果部位降低', fs=11.6, fill='#7A8C95'))
    b.append(txt(490, 420, '顶端优势：顶芽优先生长，侧芽受抑制；棉花、柳树、杉树和多数果树都明显', fs=12.2, fill='#93A5AE'))
    return svg(w, h, ''.join(b))


# ---------- 1.4 单细胞动植物 ----------
def fig_protist(w=1000, h=506):
    b = [defs(GREEN, BLUE, AMBER, PURPLE, '#C4667E', TEAL)]
    # 草履虫
    b.append(f'<path d="M 118 216 C 118 148 226 118 316 138 C 400 156 428 202 408 246 '
             f'C 384 300 288 320 206 304 C 150 292 118 264 118 216 Z" fill="#EAF6F5" stroke="{TEAL}" stroke-width="2.4"/>')
    b.append(f'<path d="M 152 190 C 200 168 300 162 396 182" stroke="{TEAL}" stroke-width="1.8" fill="none" opacity=".55"/>')
    b.append(f'<path d="M 236 232 q 10 -18 30 -12 q 12 20 -8 30 q -22 2 -22 -18 Z" fill="#D8EEE9" stroke="{TEAL}" stroke-width="1.6"/>')
    b.append(f'<ellipse cx="222" cy="212" rx="17" ry="13" fill="#BFE3DA" stroke="{TEAL}" stroke-width="1.4"/>')
    b.append(f'<circle cx="286" cy="214" r="9" fill="#9CCFC3" stroke="{TEAL}" stroke-width="1.2"/>')
    b.append(f'<circle cx="330" cy="180" r="11" fill="#FFFFFF" stroke="{BLUE}" stroke-width="1.4"/>')
    b.append(f'<circle cx="330" cy="180" r="4.4" fill="#DCEBF7" stroke="{BLUE}" stroke-width="1"/>')
    for k in range(24):
        ang = -78 + k * 9.6
        x = 262 + 156 * math.cos(math.radians(ang))
        y = 218 + 88 * math.sin(math.radians(ang))
        b.append(f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x + 9 * math.cos(math.radians(ang)):.0f}" '
                 f'y2="{y + 9 * math.sin(math.radians(ang)):.0f}" stroke="{TEAL}" stroke-width="1.3" opacity=".65"/>')
    for t, x, y, tx, ty, col, anc in [('纤毛', 118, 186, 96, 142, TEAL, 'start'),
                                      ('口沟', 240, 246, 158, 322, AMBER, 'start'),
                                      ('食物泡', 254, 224, 318, 316, AMBER, 'start'),
                                      ('大核', 222, 208, 96, 358, PURPLE, 'start'),
                                      ('伸缩泡', 330, 170, 396, 130, BLUE, 'start')]:
        b.append(f'<line x1="{x}" y1="{y}" x2="{tx - 10}" y2="{ty - 6}" stroke="{col}" stroke-width="1" stroke-dasharray="3 3"/>')
        b.append(txt(tx, ty - 4, t, fs=12.5, fill=col, weight=700, anchor=anc, halo=True))
    b.append(txt(262, 424, '草履虫（单细胞动物）', fs=15.5, fill=TEAL, weight=700))
    b.append(txt(262, 448, '一个细胞完成全部生命活动：运动、摄食、呼吸、排泄、生殖', fs=11.6, fill='#7A8C95'))

    # 衣藻
    b.append(f'<ellipse cx="742" cy="206" rx="82" ry="106" fill="#EAF6E3" stroke="{GREEN}" stroke-width="2.4"/>')
    b.append(f'<path d="M 742 312 q -14 22 -4 40 M 742 312 q 4 24 -8 38 M 742 312 q -28 18 -34 34 M 742 312 q 26 18 32 34" '
             f'stroke="{GREEN}" stroke-width="1.5" fill="none" opacity=".7"/>')
    b.append(f'<path d="M 700 190 q 36 -24 84 -4 q -6 54 -46 82 q -40 -20 -38 -78 Z" fill="#BFDD9E" stroke="#5F8C34" stroke-width="1.6"/>')
    b.append(f'<circle cx="708" cy="140" r="12" fill="#F3B6C4" stroke="#C4667E" stroke-width="1.6"/>')
    b.append(f'<circle cx="708" cy="140" r="4.4" fill="#C4667E"/>')
    for t, x, y, tx, ty, col, anc in [('鞭毛', 742, 356, 858, 380, GREEN, 'start'),
                                      ('叶绿体', 764, 226, 856, 246, '#5F8C34', 'start'),
                                      ('眼点', 708, 132, 606, 108, '#C4667E', 'start'),
                                      ('细胞壁', 664, 286, 596, 300, '#7A8C95', 'start')]:
        b.append(f'<line x1="{x}" y1="{y}" x2="{tx - 10}" y2="{ty - 6}" stroke="{col}" stroke-width="1" stroke-dasharray="3 3"/>')
        b.append(txt(tx, ty - 4, t, fs=12.5, fill=col, weight=700, anchor=anc, halo=True))
    b.append(txt(742, 424, '衣藻（单细胞植物）', fs=15.5, fill=GREEN, weight=700))
    b.append(txt(742, 448, '有细胞壁和叶绿体，能进行光合作用，靠鞭毛游动', fs=11.6, fill='#7A8C95'))
    b.append(txt(500, 484, '单细胞生物：一个细胞就能完成摄食、呼吸、排泄、生殖等全部生命活动', fs=12.5, fill='#93A5AE'))
    return svg(w, h, ''.join(b))