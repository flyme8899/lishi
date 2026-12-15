# -*- coding: utf-8 -*-
"""第二、三章补充图解。"""
from figbase import (AMBER, BLUE, GREEN, GRAY, INK, LINE, PAPER, PURPLE, RED, SOFT, TEAL,
                     arrow, box, defs, multi, sp, svg, txt)


# ---------- 2.1 分子间的引力与斥力 ----------
def fig_molforce(w=980, h=430):
    b = [defs(TEAL, RED, BLUE, GREEN)]
    panels = [(150, '距离较大', '引力 > 斥力', '分子相互吸引，靠得更近', GREEN),
              (490, '距离很小', '斥力 > 引力', '分子相互排斥，难以再压缩', RED),
              (830, '平衡距离', '引力 = 斥力', '分子保持相对稳定位置', BLUE)]
    for cx, t1, t2, t3, col in panels:
        b.append(f'<rect x="{cx - 136}" y="24" width="272" height="250" rx="16" fill="#FBFDFE" stroke="{col}" stroke-width="1.4"/>')
        b.append(txt(cx, 54, t1, fs=16, fill=col, weight=700))
        # 两个分子
        r = 30
        b.append(f'<circle cx="{cx - 34}" cy="132" r="{r}" fill="#EAF6F5" stroke="{TEAL}" stroke-width="2"/>')
        b.append(f'<circle cx="{cx + 34}" cy="132" r="{r}" fill="#EAF6F5" stroke="{TEAL}" stroke-width="2"/>')
        b.append(f'<circle cx="{cx - 34}" cy="132" r="10" fill="#BFE3DA" stroke="{TEAL}"/>')
        b.append(f'<circle cx="{cx + 34}" cy="132" r="10" fill="#BFE3DA" stroke="{TEAL}"/>')
        if col == GREEN:
            b.append(arrow(cx - 66, 132, cx - 10, 132, color=GREEN, w=2.6))
            b.append(arrow(cx + 66, 132, cx + 10, 132, color=GREEN, w=2.6))
            b.append(arrow(cx - 128, 132, cx - 74, 132, color=GRAY, w=1.6, dash="4 4"))
            b.append(arrow(cx + 128, 132, cx + 74, 132, color=GRAY, w=1.6, dash="4 4"))
        elif col == RED:
            b.append(arrow(cx - 10, 132, cx - 58, 132, color=RED, w=2.6))
            b.append(arrow(cx + 10, 132, cx + 58, 132, color=RED, w=2.6))
        else:
            b.append(arrow(cx - 64, 132, cx - 8, 132, color=GREEN, w=2.4))
            b.append(arrow(cx + 64, 132, cx + 8, 132, color=GREEN, w=2.4))
            b.append(f'<path d="M {cx} 132 l 0 -1" stroke="{BLUE}" stroke-width="1"/>')
        b.append(txt(cx, 208, t2, fs=15.5, fill=col, weight=700))
        b.append(txt(cx, 236, t3, fs=12.5, fill='#5A6E78'))
    b.append(box(150, 292, 680, 60, '', color=TEAL, fill='#F4FAFC'))
    b.append(txt(490, 318, '分子之间同时存在引力和斥力，只是不同距离下谁占优势不同', fs=14, fill='#0E6E7E'))
    b.append(txt(490, 340, '固体、液体很难被压缩 → 斥力在起作用；两块铅柱压紧后能吊起重物 → 引力在起作用', fs=12.5, fill='#5A6E78'))
    # 铅柱实验示意
    b.append(f'<rect x="170" y="368" width="58" height="26" rx="4" fill="#C6CCD2" stroke="#8C959C"/>')
    b.append(f'<rect x="170" y="394" width="58" height="26" rx="4" fill="#D7DCE1" stroke="#8C959C"/>')
    b.append(f'<line x1="168" y1="394" x2="230" y2="394" stroke="{GREEN}" stroke-width="2.2" stroke-dasharray="5 4"/>')
    b.append(f'<path d="M 199 420 l 0 12" stroke="#8C959C" stroke-width="2"/>')
    b.append(f'<rect x="186" y="432" width="26" height="16" rx="3" fill="#8C959C"/>')
    b.append(arrow(199, 452, 199, 462, color=GRAY, w=1.6))
    b.append(txt(244, 386, '两块铅柱端面锉平、压紧后“粘”在一起', fs=12.2, fill='#6B7C86', anchor='start'))
    b.append(txt(244, 406, '下面挂重物也拉不开 → 分子间有引力', fs=12.2, fill='#6B7C86', anchor='start'))
    return svg(w, h, ''.join(b))


# ---------- 2.3 原子结构模型的建立 ----------
def fig_atomstory(w=1020, h=470):
    b = [defs(TEAL, BLUE, AMBER, PURPLE, RED)]
    stages = [
        ('1808 · 道尔顿', '实心球模型', '原子是不可再分的实心球体', TEAL),
        ('1897 · 汤姆生', '葡萄干布丁模型', '正电荷均匀分布，电子像葡萄干嵌在其中', BLUE),
        ('1911 · 卢瑟福', '核式结构模型', '中心是原子核，电子在核外空间运动', AMBER),
        ('此后', '不断修正的模型', '电子分层排布，模型随新证据继续完善', PURPLE),
    ]
    x0, gap = 140, 250
    for i, (who, name, note, col) in enumerate(stages):
        cx = x0 + i * gap
        b.append(f'<rect x="{cx - 104}" y="40" width="208" height="176" rx="14" fill="#FFFFFF" stroke="{col}" stroke-width="1.5"/>')
        if i == 0:
            b.append(f'<circle cx="{cx}" cy="126" r="46" fill="#D8EEE9" stroke="{TEAL}" stroke-width="2"/>')
            for k in range(6):
                import math
                b.append(f'<circle cx="{cx + 26 * math.cos(k * 1.047):.0f}" cy="{126 + 26 * math.sin(k * 1.047):.0f}" r="4" fill="{TEAL}" opacity=".35"/>')
        elif i == 1:
            b.append(f'<circle cx="{cx}" cy="126" r="46" fill="#EAF1FA" stroke="{BLUE}" stroke-width="2"/>')
            for k, (dx, dy) in enumerate([(-22, -18), (12, -24), (24, 6), (-6, 20), (-26, 8), (6, -4)]):
                b.append(f'<circle cx="{cx + dx}" cy="{126 + dy}" r="5.6" fill="{BLUE}"/>')
        elif i == 2:
            b.append(f'<circle cx="{cx}" cy="126" r="46" fill="#FCF3E4" stroke="{AMBER}" stroke-width="2"/>')
            b.append(f'<circle cx="{cx}" cy="126" r="13" fill="{AMBER}"/>')
            b.append(f'<ellipse cx="{cx}" cy="126" rx="34" ry="16" fill="none" stroke="{AMBER}" stroke-width="1.4" opacity=".8"/>')
            b.append(f'<ellipse cx="{cx}" cy="126" rx="16" ry="34" fill="none" stroke="{AMBER}" stroke-width="1.4" opacity=".8"/>')
            b.append(f'<circle cx="{cx + 34}" cy="126" r="4" fill="{AMBER}"/>')
            b.append(f'<circle cx="{cx}" cy="160" r="4" fill="{AMBER}"/>')
        else:
            b.append(f'<circle cx="{cx}" cy="126" r="46" fill="#EFEBF9" stroke="{PURPLE}" stroke-width="2"/>')
            b.append(f'<circle cx="{cx}" cy="126" r="11" fill="{PURPLE}"/>')
            b.append(f'<circle cx="{cx}" cy="126" r="24" fill="none" stroke="{PURPLE}" stroke-width="1.4" stroke-dasharray="4 4"/>')
            b.append(f'<circle cx="{cx}" cy="126" r="37" fill="none" stroke="{PURPLE}" stroke-width="1.4" stroke-dasharray="4 4"/>')
            for k in range(4):
                import math
                b.append(f'<circle cx="{cx + 24 * math.cos(k * 1.57 + .5):.0f}" cy="{126 + 24 * math.sin(k * 1.57 + .5):.0f}" r="3.4" fill="{PURPLE}"/>')
        b.append(txt(cx, 240, who, fs=13.5, fill=col, weight=700))
        b.append(txt(cx, 264, name, fs=15, fill=INK, weight=600))
        b.append(txt(cx, 288, note, fs=11.4, fill='#7A8C95'))
        if i < 3:
            b.append(arrow(cx + 106, 128, cx + gap - 108, 128, color=GRAY, w=2))
    b.append(box(110, 322, 800, 66, '', color=AMBER, fill='#FFFCF5'))
    b.append(txt(510, 348, '卢瑟福的 α 粒子散射实验：绝大多数 α 粒子直穿而过，极少数大角度偏转甚至被弹回', fs=13.6, fill='#6B5327'))
    b.append(txt(510, 372, '→ 说明原子内部大部分是“空的”，正电荷和几乎全部质量集中在很小的原子核上', fs=13, fill='#8A7A5E'))
    b.append(txt(510, 418, '科学模型不是一次建成的：新证据出现，旧模型被修正——这正是“建构模型”的过程', fs=12.4, fill='#93A5AE'))
    return svg(w, h, ''.join(b))


# ---------- 2.3 离子的形成 ----------
def fig_ion(w=1000, h=420):
    b = [defs(BLUE, GREEN, AMBER, RED)]
    def shell(cx, cy, r, counts, col, label, charge=''):
        o = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#FFFFFF" stroke="{col}" stroke-width="2"/>',
             f'<circle cx="{cx}" cy="{cy}" r="{r * .34:.0f}" fill="{col}" opacity=".18" stroke="{col}" stroke-width="1.2"/>',
             txt(cx, cy + 5, label, fs=13, fill=col, weight=700)]
        for ring, n in enumerate(counts):
            rr = r * (0.52 + 0.22 * ring)
            import math
            o.append(f'<circle cx="{cx}" cy="{cy}" r="{rr:.0f}" fill="none" stroke="{col}" stroke-width="1" stroke-dasharray="3 4" opacity=".6"/>')
            for k in range(n):
                a = -math.pi / 2 + 2 * math.pi * k / n + ring * 0.3
                o.append(f'<circle cx="{cx + rr * math.cos(a):.1f}" cy="{cy + rr * math.sin(a):.1f}" r="4.6" fill="{col}"/>')
        if charge:
            o.append(txt(cx + r * .52 + 8, cy - 2, charge, fs=18, fill=col, weight=800))
        return ''.join(o)
    b.append(shell(150, 150, 66, [2, 8], BLUE, 'Na'))
    b.append(txt(150, 244, '钠原子 11 个电子', fs=12.5, fill='#5A6E78'))
    b.append(arrow(228, 150, 322, 150, color=RED, w=2.6))
    b.append(txt(275, 132, '失去 1 个电子', fs=12, fill=RED, weight=600))
    b.append(shell(400, 150, 62, [2, 8], BLUE, 'Na', '＋'))
    b.append(txt(400, 244, '钠离子 Na⁺（阳离子）', fs=12.5, fill=BLUE))

    b.append(shell(650, 150, 66, [2, 8, 7], GREEN, 'Cl'))
    b.append(txt(650, 244, '氯原子 17 个电子', fs=12.5, fill='#5A6E78'))
    b.append(arrow(728, 150, 822, 150, color=GREEN, w=2.6))
    b.append(txt(775, 132, '得到 1 个电子', fs=12, fill=GREEN, weight=600))
    b.append(shell(900, 150, 62, [2, 8, 8], GREEN, 'Cl', '－'))
    b.append(txt(900, 244, '氯离子 Cl⁻（阴离子）', fs=12.5, fill=GREEN))

    b.append(box(120, 278, 760, 62, '', color=AMBER, fill='#FFFCF5'))
    b.append(txt(500, 304, '带相反电荷的 Na⁺ 与 Cl⁻ 相互吸引，按 1∶1 结合成电中性的氯化钠', fs=13.6, fill='#6B5327'))
    b.append(txt(500, 326, '离子：带电的原子或原子团。原子得电子→阴离子，失电子→阳离子', fs=12.6, fill='#8A7A5E'))
    b.append(txt(500, 378, '常见：Na⁺、Mg²⁺、Al³⁺、Cl⁻、O²⁻、SO₄²⁻、CO₃²⁻', fs=12.6, fill='#93A5AE'))
    return svg(w, h, ''.join(b))


# ---------- 2.4 同位素 ----------
def fig_isotope(w=960, h=390):
    b = [defs(BLUE, AMBER, RED, TEAL)]
    data = [('氕 ¹H', 0, '1 个质子，0 个中子', '相对原子质量 1'),
            ('氘 ²H', 1, '1 个质子，1 个中子', '相对原子质量 2'),
            ('氚 ³H', 2, '1 个质子，2 个中子', '相对原子质量 3')]
    for i, (name, n, note, mass) in enumerate(data):
        cx = 190 + i * 290
        b.append(f'<rect x="{cx - 116}" y="26" width="232" height="248" rx="16" fill="#FFFFFF" stroke="{BLUE}" stroke-width="1.3"/>')
        b.append(txt(cx, 56, name, fs=17, fill=BLUE, weight=800))
        b.append(f'<circle cx="{cx}" cy="132" r="46" fill="#EAF1FA" stroke="{BLUE}" stroke-width="1.4"/>')
        parts = [('#F3C9C0', RED)] + [('#F6E0A8', AMBER)] * n
        for k, (fill, st) in enumerate(parts):
            b.append(f'<circle cx="{cx - 12 + (k % 2) * 24}" cy="{132 - 14 + (k // 2) * 24}" r="11" fill="{fill}" stroke="{st}" stroke-width="1.2"/>')
        b.append(f'<circle cx="{cx}" cy="132" r="46" fill="none" stroke="{BLUE}" stroke-width="1.4"/>')
        b.append(f'<circle cx="{cx - 66}" cy="132" r="4.4" fill="{BLUE}"/>')
        b.append(txt(cx, 208, note, fs=12.5, fill='#5A6E78'))
        b.append(txt(cx, 234, mass, fs=12.5, fill='#7A8C95'))
        b.append(txt(cx, 258, '质子数相同 → 同种元素', fs=12, fill=BLUE, weight=600))
    b.append(box(90, 292, 780, 66, '', color=TEAL, fill='#F4FAFC'))
    b.append(txt(480, 318, '同位素：质子数相同、中子数不同的原子。它们属于同一种元素，化学性质几乎相同', fs=13.4, fill='#0E6E7E'))
    b.append(txt(480, 340, '相对原子质量按各同位素的含量取平均值，所以常不是整数', fs=12.4, fill='#5A6E78'))
    return svg(w, h, ''.join(b))


# ---------- 2.4 元素分布与周期表 ----------
def fig_elements(w=1020, h=486):
    b = [defs(BLUE, GREEN, AMBER, PURPLE)]
    b.append(txt(228, 34, '地壳中主要元素的含量（质量分数）', fs=15, fill=INK, weight=700))
    bars = [('氧 O', 48.60, BLUE), ('硅 Si', 26.30, GREEN), ('铝 Al', 7.73, AMBER),
            ('铁 Fe', 4.75, '#B23A2C'), ('钙 Ca', 3.45, PURPLE), ('其他', 9.17, GRAY)]
    y = 56
    for name, v, col in bars:
        b.append(txt(56, y + 16, name, fs=12.8, fill='#4B6472', anchor='start'))
        wbar = 300 * (v / 50)
        b.append(f'<rect x="120" y="{y}" width="{wbar:.1f}" height="20" rx="6" fill="{col}" opacity=".82"/>')
        b.append(txt(126 + wbar, y + 15, f'{v}%', fs=11.8, fill=col, anchor='start', weight=600))
        y += 30
    b.append(txt(56, y + 18, '人体中含量前三：氧 65%、碳 18%、氢 10%', fs=12, fill='#7A8C95', anchor='start'))

    # 短式周期表
    ox, oy, cw, ch = 470, 78, 60, 62
    head = ['ⅠA', 'ⅡA', 'ⅢA', 'ⅣA', 'ⅤA', 'ⅥA', 'ⅦA', '0']
    for i, hd in enumerate(head):
        b.append(txt(ox + i * cw + cw / 2, oy - 12, hd, fs=11.5, fill='#93A5AE', weight=600))
    rows = [
        [('H', 1, BLUE, 0), ('', 0, '', 0), ('', 0, '', 0), ('', 0, '', 0), ('', 0, '', 0), ('', 0, '', 0), ('', 0, '', 0), ('He', 2, PURPLE, 0)],
        [('Li', 3, BLUE, 1), ('Be', 4, AMBER, 1), ('B', 5, GREEN, 1), ('C', 6, GREEN, 1), ('N', 7, GREEN, 1), ('O', 8, GREEN, 1), ('F', 9, GREEN, 1), ('Ne', 10, PURPLE, 1)],
        [('Na', 11, BLUE, 2), ('Mg', 12, AMBER, 2), ('Al', 13, AMBER, 2), ('Si', 14, GREEN, 2), ('P', 15, GREEN, 2), ('S', 16, GREEN, 2), ('Cl', 17, GREEN, 2), ('Ar', 18, PURPLE, 2)],
        [('K', 19, BLUE, 3), ('Ca', 20, AMBER, 3), ('', 0, '', 3), ('', 0, '', 3), ('', 0, '', 3), ('', 0, '', 3), ('', 0, '', 3), ('', 0, '', 3)],
    ]
    for r, row in enumerate(rows):
        for c, (sym, num, col, _) in enumerate(row):
            x, y2 = ox + c * cw, oy + r * ch
            if sym:
                b.append(f'<rect x="{x}" y="{y2}" width="{cw - 6}" height="{ch - 6}" rx="7" fill="#FFFFFF" stroke="{col}" stroke-width="1.3"/>')
                b.append(txt(x + 24, y2 + 22, sym, fs=15, fill=col, weight=700))
                b.append(txt(x + 24, y2 + 40, str(num), fs=10, fill='#93A5AE'))
            else:
                b.append(f'<rect x="{x}" y="{y2}" width="{cw - 6}" height="{ch - 6}" rx="7" fill="#F4F7F8" stroke="#E6EDF0" stroke-width="1"/>')
        if r in (1, 2, 3):
            b.append(txt(ox - 16, oy + r * ch + 34, f'{r + 1}', fs=11.5, fill='#93A5AE', weight=600))
    b.append(txt(ox - 16, oy + 34, '1', fs=11.5, fill='#93A5AE', weight=600))
    b.append(txt(ox + 4 * cw, oy + 4 * ch + 16, '按原子序数递增排列，横行是周期（电子层数相同），纵列是族（最外层电子数相同）', fs=11.6, fill='#7A8C95'))
    b.append(txt(228, 448, '地壳中含量最多的金属是铝，最多的非金属是氧', fs=12, fill='#93A5AE'))
    return svg(w, h, ''.join(b))


# ---------- 3.2 热量与热传递 ----------
def fig_heat(w=1000, h=460):
    b = [defs(RED, BLUE, AMBER, GREEN)]
    # 实验装置
    b.append(f'<path d="M 96 130 L 96 300 Q 96 322 118 322 L 236 322 Q 258 322 258 300 L 258 130" fill="#F4FAFC" stroke="#9FB0B8" stroke-width="2"/>')
    b.append(f'<path d="M 96 150 L 258 150" stroke="#9FB0B8" stroke-width="1.4"/>')
    b.append(f'<path d="M 136 196 L 136 300 Q 136 312 148 312 L 208 312 Q 220 312 220 300 L 220 196" fill="#FDF4E4" stroke="#C9A24A" stroke-width="2"/>')
    b.append(f'<rect x="140" y="220" width="76" height="86" fill="#F7C948" opacity=".55"/>')
    b.append(f'<rect x="140" y="228" width="76" height="70" fill="#FBE3B8" opacity=".6"/>')
    b.append(f'<rect x="96" y="252" width="162" height="66" fill="#DCEBF7" opacity=".5"/>')
    for x, col in [(168, RED), (118, BLUE)]:
        b.append(f'<line x1="{x}" y1="150" x2="{x}" y2="236" stroke="#8C959C" stroke-width="3"/>')
        b.append(f'<circle cx="{x}" cy="246" r="9" fill="{col}"/>')
    b.append(txt(168, 118, '热水', fs=12.5, fill=RED, weight=700))
    b.append(txt(118, 118, '冷水', fs=12.5, fill=BLUE, weight=700))
    b.append(txt(177, 348, '小烧杯浮在大烧杯中，每 1 min 记录一次温度', fs=11.6, fill='#7A8C95'))

    # 曲线
    ox, oy = 420, 300
    b.append(f'<line x1="{ox}" y1="{oy}" x2="940" y2="{oy}" stroke="#C9D3D8" stroke-width="1.6"/>')
    b.append(f'<line x1="{ox}" y1="{oy}" x2="{ox}" y2="120" stroke="#C9D3D8" stroke-width="1.6"/>')
    b.append(txt(ox - 12, 128, '温度/℃', fs=11.5, fill='#93A5AE', anchor='end'))
    b.append(txt(936, oy + 20, '时间/min', fs=11.5, fill='#93A5AE', anchor='end'))
    b.append(f'<path d="M {ox + 30} 150 C {ox + 90} 158 {ox + 130} 190 {ox + 190} 216 C {ox + 230} 232 {ox + 260} 238 {ox + 300} 240" fill="none" stroke="{RED}" stroke-width="2.6"/>')
    b.append(f'<path d="M {ox + 30} 292 C {ox + 90} 286 {ox + 130} 268 {ox + 190} 250 C {ox + 230} 242 {ox + 260} 240 {ox + 300} 240" fill="none" stroke="{BLUE}" stroke-width="2.6"/>')
    b.append(f'<line x1="{ox + 300}" y1="240" x2="{ox + 470}" y2="240" stroke="#8FA3AD" stroke-width="1.8" stroke-dasharray="6 5"/>')
    b.append(txt(ox + 372, 232, '热平衡', fs=12, fill='#5A6E78', weight=600))
    b.append(txt(ox + 92, 142, '热水放热，温度下降', fs=11.8, fill=RED, anchor='start'))
    b.append(txt(ox + 92, 300, '冷水吸热，温度上升', fs=11.8, fill=BLUE, anchor='start'))

    b.append(box(96, 366, 810, 62, '', color=AMBER, fill='#FFFCF4'))
    b.append(txt(500, 392, '热量 Q：物体吸收或放出热的多少，单位焦耳（J）、千焦（kJ）', fs=13.6, fill='#6B5327'))
    b.append(txt(500, 414, '升高相同温度：质量越大吸热越多；同一物体：温度变化越大吸热越多', fs=12.6, fill='#8A7A5E'))
    return svg(w, h, ''.join(b))


# ---------- 3.3 温度对物质性质的影响 ----------
def fig_temp(w=1000, h=436):
    b = [defs(AMBER, RED, BLUE, GREEN)]
    b.append(txt(500, 32, '同一种物质，温度改变时性质也会改变', fs=15, fill=INK, weight=700))
    panels = [
        ('溶解性', '温度升高，蔗糖在水中溶解得更快、溶解得更多', '热水中糖块消失得更快', GREEN),
        ('反应快慢', '温度升高，化学反应通常加快；温度降低则变慢', '夏天食物更容易腐败', RED),
        ('状态与体积', '温度改变可引起物态变化，也会让物体热胀冷缩', '铁轨之间要留缝隙', BLUE),
    ]
    for i, (name, note, ex, col) in enumerate(panels):
        x = 60 + i * 300
        b.append(f'<rect x="{x}" y="56" width="270" height="286" rx="16" fill="#FFFFFF" stroke="{col}" stroke-width="1.3"/>')
        b.append(txt(x + 135, 86, name, fs=16, fill=col, weight=700))
        if i == 0:
            b.append(f'<rect x="{x + 28}" y="112" width="88" height="96" rx="8" fill="#EAF6F5" stroke="{TEAL}" stroke-width="1.4"/>')
            b.append(f'<rect x="{x + 34}" y="150" width="76" height="52" fill="#CFE7F5" opacity=".85"/>')
            b.append(f'<rect x="{x + 150}" y="112" width="88" height="96" rx="8" fill="#FDF1E4" stroke="{AMBER}" stroke-width="1.4"/>')
            b.append(f'<rect x="{x + 156}" y="150" width="76" height="52" fill="#F6C98F" opacity=".85"/>')
            for k in range(3):
                b.append(f'<circle cx="{x + 56}" cy="{184 + k * 6}" r="5" fill="#FFFFFF" stroke="{BLUE}"/>')
            for k in range(6):
                b.append(f'<circle cx="{x + 176 + (k % 3) * 14}" cy="{168 + (k // 3) * 14}" r="3.4" fill="#FFFFFF" stroke="{AMBER}"/>')
            b.append(txt(x + 72, 224, '冷水', fs=11.5, fill=BLUE))
            b.append(txt(x + 194, 224, '热水', fs=11.5, fill=AMBER))
        elif i == 1:
            b.append(f'<path d="M {x + 40} 210 L {x + 60} 130 L {x + 96} 210" fill="none" stroke="{RED}" stroke-width="2.4"/>')
            b.append(f'<path d="M {x + 150} 210 L {x + 178} 118 L {x + 214} 210" fill="none" stroke="{AMBER}" stroke-width="2.6"/>')
            b.append(txt(x + 70, 232, '低温', fs=11.5, fill='#7A8C95'))
            b.append(txt(x + 186, 232, '高温', fs=11.5, fill='#7A8C95'))
            b.append(f'<path d="M {x + 108} 168 L {x + 140} 150" stroke="{RED}" stroke-width="2" marker-end="url(#ah-B23A2C)"/>')
        else:
            b.append(f'<rect x="{x + 30}" y="176" width="70" height="34" fill="#DCEBF7" stroke="{BLUE}" stroke-width="1.4"/>')
            b.append(f'<rect x="{x + 120}" y="176" width="70" height="34" fill="#CFE7F5" stroke="{BLUE}" stroke-width="1.4"/>')
            b.append(f'<path d="M {x + 100} 176 L {x + 100} 210" stroke="{BLUE}" stroke-width="2" stroke-dasharray="4 4"/>')
            b.append(f'<path d="M {x + 30} 160 q 35 -26 70 0" fill="none" stroke="{GRAY}" stroke-width="1.4" stroke-dasharray="3 3"/>')
            b.append(txt(x + 65, 150, '受热伸长', fs=10.8, fill='#7A8C95'))
            b.append(f'<path d="M {x + 190} 166 L {x + 210} 166" stroke="{RED}" stroke-width="2"/>')
        b.append(f'<text x="{x + 24}" y="272" font-size="12" fill="#4B6472">{note[0:16]}</text>')
        b.append(f'<text x="{x + 24}" y="292" font-size="12" fill="#4B6472">{note[16:32]}</text>')
        b.append(f'<text x="{x + 24}" y="312" font-size="12" fill="#4B6472">{note[32:48]}</text>')
        b.append(txt(x + 135, 332, '例：' + ex, fs=11.4, fill=col))
    b.append(box(90, 364, 820, 54, '', color=GREEN, fill='#F7FCF8'))
    b.append(txt(500, 388, '性质是“在变化中表现出来”的能力；温度变了，溶解性、反应快慢、状态都可能变', fs=13, fill='#2C8355'))
    b.append(txt(500, 408, '所以描述性质要说明条件，实验也要控制温度相同', fs=12.2, fill='#5A6E78'))
    return svg(w, h, ''.join(b))


# ---------- 3.1 测量密度 ----------
def fig_density(w=1000, h=470):
    b = [defs(BLUE, AMBER, GREEN, TEAL)]
    frame = "#E3EBF0"
    # ① 天平
    b.append(f'<rect x="24" y="56" width="296" height="296" rx="12" fill="#FDFEFF" stroke="{frame}"/>')
    b.append(txt(52, 84, '① 用天平测质量 m', fs=13.4, fill=BLUE, weight=700, anchor='start'))
    b.append(f'<rect x="66" y="300" width="212" height="12" rx="4" fill="#C9CBCE" stroke="#9AA0A6"/>')
    b.append(f'<rect x="163" y="176" width="18" height="126" rx="3" fill="#D7DCE1" stroke="#9AA0A6"/>')
    b.append(f'<line x1="70" y1="172" x2="274" y2="172" stroke="#9AA0A6" stroke-width="6" stroke-linecap="round"/>')
    b.append(f'<line x1="172" y1="176" x2="172" y2="246" stroke="#2A6BA8" stroke-width="3"/>')
    b.append(f'<path d="M 172 246 l -7 12 l 14 0 Z" fill="#2A6BA8"/>')
    b.append(f'<path d="M 136 262 A 38 38 0 0 0 208 262" fill="none" stroke="#B8C4CC" stroke-width="1.6"/>')
    b.append(f'<line x1="172" y1="252" x2="172" y2="262" stroke="#5A6E78" stroke-width="1.6"/>')
    # 托盘
    for px in (92, 252):
        b.append(f'<line x1="{px}" y1="172" x2="{px}" y2="196" stroke="#9AA0A6" stroke-width="1.8"/>')
        b.append(f'<path d="M {px - 34} 196 h 68 q -8 22 -34 22 q -26 0 -34 -22 Z" fill="#E4E8EC" stroke="#9AA0A6" stroke-width="1.4"/>')
    # 左盘石块，右盘砝码
    b.append(f'<path d="M 74 196 q 10 -16 26 -10 q 16 6 12 20 q -4 12 -22 10 q -18 -2 -16 -20 Z" fill="#BFC6CD" stroke="#8C959C" stroke-width="1.4"/>')
    for k, cw in enumerate([16, 12, 8]):
        b.append(f'<rect x="{236 + k * 12}" y="{196 - cw}" width="{cw}" height="{cw}" rx="2" fill="#D9B45C" stroke="#A9793F" stroke-width="1.1"/>')
    b.append(txt(172, 330, '左盘放石块，右盘加砝码并移游码', fs=11.4, fill='#7A8C95'))

    # ② 量筒
    b.append(f'<rect x="342" y="56" width="300" height="296" rx="12" fill="#FDFEFF" stroke="{frame}"/>')
    b.append(txt(370, 84, '② 用量筒测体积 V', fs=13.4, fill=AMBER, weight=700, anchor='start'))
    b.append(f'<path d="M 424 106 L 424 288 Q 424 306 442 306 L 494 306 Q 512 306 512 288 L 512 106" fill="#F7FBFD" stroke="#9FB0B8" stroke-width="2"/>')
    b.append(f'<path d="M 424 176 h 88 v 112 q 0 18 -18 18 h -52 q -18 0 -18 -18 Z" fill="#CFE7F5" opacity=".85"/>')
    b.append(f'<line x1="424" y1="200" x2="512" y2="200" stroke="{BLUE}" stroke-width="1.6" stroke-dasharray="6 4"/>')
    b.append(f'<line x1="424" y1="176" x2="512" y2="176" stroke="#2A6BA8" stroke-width="2"/>')
    b.append(txt(524, 202, 'V₁', fs=13, fill=BLUE, weight=700, anchor='start'))
    b.append(txt(524, 178, 'V₂', fs=13, fill="#2A6BA8", weight=700, anchor='start'))
    for k in range(6):
        y = 120 + k * 30
        b.append(f'<line x1="424" y1="{y}" x2="440" y2="{y}" stroke="#9FB0B8" stroke-width="1.2"/>')
    b.append(f'<path d="M 452 262 q 14 -16 32 -8 q 18 8 14 24 q -4 16 -26 14 q -22 -2 -20 -30 Z" fill="#C6CBD1" stroke="#8C959C" stroke-width="1.6"/>')
    b.append(f'<path d="M 440 176 q -8 10 0 18" stroke="{AMBER}" stroke-width="2.4" fill="none"/>')
    b.append(txt(492, 330, '先读 V₁，放入石块后读 V₂，V = V₂ − V₁', fs=11.4, fill='#7A8C95'))

    # ③ 公式与计算
    b.append(f'<rect x="660" y="56" width="316" height="296" rx="12" fill="#F7FBFC" stroke="{TEAL}"/>')
    b.append(txt(818, 96, '③ 代入公式算密度', fs=13.4, fill=TEAL, weight=700))
    b.append(txt(818, 152, 'ρ = m / V', fs=34, fill=TEAL, weight=700))
    b.append(txt(818, 186, '单位：kg/m³ 或 g/cm³', fs=12, fill='#5A6E78'))
    b.append(txt(818, 208, '1 g/cm³ = 1×10³ kg/m³', fs=12, fill='#5A6E78'))
    b.append(f'<line x1="694" y1="226" x2="942" y2="226" stroke="#CFE0E4" stroke-width="1.2"/>')
    b.append(txt(818, 252, '例：m = 54 g，V = 20 cm³', fs=12, fill='#5A6E78'))
    b.append(txt(818, 280, 'ρ = 54 ÷ 20 = 2.7 g/cm³', fs=13.2, fill=TEAL, weight=700))
    b.append(txt(818, 304, '对照密度表：可能是铝', fs=11.6, fill='#7A8C95'))
    b.append(f'<rect x="694" y="318" width="248" height="24" rx="6" fill="#E9F4F6"/>')
    b.append(txt(818, 335, '密度是物质的特性，可用来鉴别物质', fs=11.2, fill="#0E6E7E"))
    b.append(txt(490, 396, '步骤：天平测质量 → 量筒放适量水读 V₁ → 放入石块读 V₂ → V = V₂ − V₁ → 算 ρ', fs=13, fill='#5A6E78'))
    b.append(txt(490, 424, '顺序：先测质量再测体积（石块沾水后质量偏大）；测液体密度则先测总质量', fs=12.2, fill='#93A5AE'))
    return svg(w, h, ''.join(b))
