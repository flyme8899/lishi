# -*- coding: utf-8 -*-
"""七下五章课件生成器：统一版式 + 内嵌 3D 资产。"""
import base64
import re
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
TPL = os.path.join(ROOT, '_tpl')

TEAL, TEAL2 = '#0E6E7E', '#16909F'
AMBER, BLUE, GREEN, RED, VIOLET = '#B97213', '#2A6BA8', '#2C8355', '#B23A2C', '#5B4F9E'


def read(p):
    with open(p, encoding='utf-8') as f:
        return f.read()


THREE = read(os.path.join(TPL, 'three.js'))
B3D = read(os.path.join(TPL, 'b3d.js'))


# ---------------- 图形构件 ----------------
def fig_flow(steps, w=980, h=300, note=''):
    """横向流程条，steps=[(主文, 副文)]"""
    n = len(steps)
    gap = 26
    cw = (w - 40 - gap * (n - 1)) / n
    out = [f'<svg viewBox="0 0 {w} {h}" class="fig-svg">']
    out.append('<defs><marker id="ar" markerWidth="10" markerHeight="10" refX="7" refY="4" orient="auto">'
               f'<path d="M0 0 L8 4 L0 8 z" fill="{TEAL2}"/></marker></defs>')
    y = h / 2 - 58
    for i, (main, sub) in enumerate(steps):
        x = 20 + i * (cw + gap)
        out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{cw:.1f}" height="116" rx="16" fill="#FFFFFF" stroke="#D6E6EC"/>')
        out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="6" height="116" rx="3" fill="{TEAL2}" opacity="{0.35 + 0.13 * i:.2f}"/>')
        out.append(f'<text x="{x + cw / 2:.1f}" y="{y + 50:.1f}" text-anchor="middle" font-size="27" font-weight="700" fill="#122A36">{main}</text>')
        for k, line in enumerate(sub.split('|')):
            out.append(f'<text x="{x + cw / 2:.1f}" y="{y + 84 + k * 22:.1f}" text-anchor="middle" font-size="15" fill="#4B6472">{line}</text>')
        if i < n - 1:
            x1, x2 = x + cw + 4, x + cw + gap - 6
            out.append(f'<line x1="{x1:.1f}" y1="{y + 58:.1f}" x2="{x2:.1f}" y2="{y + 58:.1f}" stroke="{TEAL2}" stroke-width="2.2" marker-end="url(#ar)"/>')
    if note:
        out.append(f'<text x="{w / 2}" y="{h - 28}" text-anchor="middle" font-size="16" fill="#8397A1">{note}</text>')
    out.append('</svg>')
    return ''.join(out)


def fig_cycle(nodes, w=760, h=560, cx=380, cy=272, r=185, note=''):
    out = [f'<svg viewBox="0 0 {w} {h}" class="fig-svg">']
    out.append('<defs><marker id="ar2" markerWidth="10" markerHeight="10" refX="7" refY="4" orient="auto">'
               f'<path d="M0 0 L8 4 L0 8 z" fill="{TEAL2}"/></marker></defs>')
    import math
    n = len(nodes)
    pts = []
    for i, (main, sub) in enumerate(nodes):
        a = -math.pi / 2 + 2 * math.pi * i / n
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        pts.append((x, y))
        bw, bh = 156, 84
        out.append(f'<rect x="{x - bw / 2:.1f}" y="{y - bh / 2:.1f}" width="{bw}" height="{bh}" rx="14" fill="#FFFFFF" stroke="#CFE2E8" stroke-width="1.4"/>')
        out.append(f'<text x="{x:.1f}" y="{y - 6:.1f}" text-anchor="middle" font-size="23" font-weight="700" fill="#122A36">{main}</text>')
        out.append(f'<text x="{x:.1f}" y="{y + 22:.1f}" text-anchor="middle" font-size="15" fill="#4B6472">{sub}</text>')
    for i in range(n):
        a0 = -math.pi / 2 + 2 * math.pi * (i + 0.12) / n
        a1 = -math.pi / 2 + 2 * math.pi * (i + 0.88) / n
        x0, y0 = cx + (r - 52) * math.cos(a0), cy + (r - 52) * math.sin(a0)
        x1, y1 = cx + (r - 52) * math.cos(a1), cy + (r - 52) * math.sin(a1)
        out.append(f'<path d="M{x0:.1f} {y0:.1f} A{r - 52} {r - 52} 0 0 1 {x1:.1f} {y1:.1f}" fill="none" stroke="{TEAL2}" stroke-width="2.6" opacity=".85" marker-end="url(#ar2)"/>')
    if note:
        out.append(f'<text x="{cx}" y="{cy + 8}" text-anchor="middle" font-size="17" fill="{TEAL}">{note}</text>')
    out.append('</svg>')
    return ''.join(out)


def fig_compare(cols, w=980, h=560):
    """cols=[(标题, 颜色, [要点...])]"""
    n = len(cols)
    gap = 20
    cw = (w - 20 - gap * (n - 1)) / n
    out = [f'<svg viewBox="0 0 {w} {h}" class="fig-svg">']
    for i, (title, color, items) in enumerate(cols):
        x = 10 + i * (cw + gap)
        out.append(f'<rect x="{x:.1f}" y="10" width="{cw:.1f}" height="{h - 40}" rx="18" fill="#FFFFFF" stroke="#DCE8EE"/>')
        out.append(f'<path d="M{x + 18:.1f} 10 h{cw - 36:.1f} a18 18 0 0 1 18 18 v34 h-{cw:.1f} v-34 a18 18 0 0 1 18 -18 z" fill="{color}" opacity=".10"/>')
        out.append(f'<text x="{x + cw / 2:.1f}" y="52" text-anchor="middle" font-size="24" font-weight="700" fill="{color}">{title}</text>')
        step = (h - 150) / max(1, len(items))
        for k, it in enumerate(items):
            ty = 96 + k * step
            out.append(f'<circle cx="{x + 26:.1f}" cy="{ty - 6}" r="4" fill="{color}"/>')
            out.append(f'<text x="{x + 40:.1f}" y="{ty}" font-size="16.5" fill="#1F3A46">{it}</text>')
    out.append('</svg>')
    return ''.join(out)


def fig_bars(items, w=900, h=460, unit='%', title=''):
    """items=[(名称, 百分比, 颜色)]"""
    out = [f'<svg viewBox="0 0 {w} {h}" class="fig-svg">']
    if title:
        out.append(f'<text x="20" y="34" font-size="19" font-weight="700" fill="#122A36">{title}</text>')
    maxv = max(i[1] for i in items) or 1
    bh, gap = 46, 30
    top = 68
    for k, (name, v, color) in enumerate(items):
        y = top + k * (bh + gap)
        bw = (v / maxv) * (w - 320)
        out.append(f'<text x="20" y="{y + 30}" font-size="17" fill="#1F3A46">{name}</text>')
        out.append(f'<rect x="150" y="{y}" width="{w - 320}" height="{bh}" rx="10" fill="#EEF5F8"/>')
        out.append(f'<rect x="150" y="{y}" width="{bw:.1f}" height="{bh}" rx="10" fill="{color}" opacity=".82"/>')
        out.append(f'<text x="{150 + bw + 14:.1f}" y="{y + 30}" font-size="18" font-weight="700" fill="{color}">{v}{unit}</text>')
    out.append('</svg>')
    return ''.join(out)


def fig_mind(center, branches, w=1340, h=360):
    """中心概念 + 左右分支的知识网络。branches=[(标题, 说明, 颜色)]"""
    import math
    n = len(branches)
    cx, cy = w / 2, h / 2
    out = [f'<svg viewBox="0 0 {w} {h}" class="fig-svg">']
    left = [b for i, b in enumerate(branches) if i % 2 == 0]
    right = [b for i, b in enumerate(branches) if i % 2 == 1]
    out.append(f'<rect x="{cx - 110}" y="{cy - 44}" width="220" height="88" rx="18" fill="{TEAL}"/>')
    out.append(f'<text x="{cx}" y="{cy + 9}" text-anchor="middle" font-size="25" font-weight="700" fill="#fff">{center}</text>')
    def col(items, dx, anchor):
        for k, (t, d, c) in enumerate(items):
            y = cy + (k - (len(items) - 1) / 2) * 92
            x = cx + dx
            out.append(f'<line x1="{cx + (110 if dx > 0 else -110)}" y1="{cy}" x2="{x - (170 if dx > 0 else -170)}" y2="{y}" stroke="#CFE2E8" stroke-width="2"/>')
            wbox, hbox = 320, 68
            bx = x if dx > 0 else x - wbox
            out.append(f'<rect x="{bx}" y="{y - hbox / 2}" width="{wbox}" height="{hbox}" rx="12" fill="#fff" stroke="#DCE8EE"/>')
            out.append(f'<circle cx="{bx + 18}" cy="{y}" r="5" fill="{c}"/>')
            out.append(f'<text x="{bx + 32}" y="{y - 4}" font-size="17" font-weight="700" fill="#122A36">{t}</text>')
            out.append(f'<text x="{bx + 32}" y="{y + 19}" font-size="13.5" fill="#4B6472">{d}</text>')
    col(left, -300, 'end')
    col(right, 300, 'start')
    out.append('</svg>')
    return ''.join(out)


def fig_wrap(inner, w=900, h=520):
    return f'<svg viewBox="0 0 {w} {h}" class="fig-svg">{inner}</svg>'


def fig_atom(w=760, h=520):
    s = []
    cx, cy = 380, 258
    s.append(f'<circle cx="{cx}" cy="{cy}" r="196" fill="#F2F9FB" stroke="#D6E6EC"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="128" fill="none" stroke="{TEAL2}" stroke-width="1.6" stroke-dasharray="6 7" opacity=".7"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="58" fill="{AMBER}" opacity=".16"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="58" fill="none" stroke="{AMBER}" stroke-width="1.4"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="190" fill="none" stroke="#9FC3D6" stroke-width="1.4" stroke-dasharray="5 8" opacity=".75"/>')
    import math
    for i in range(2):
        x = cx - 16 + i * 32
        s.append(f'<circle cx="{x}" cy="{cy - 6}" r="14" fill="{RED}" opacity=".9"/>')
        s.append(f'<text x="{x}" y="{cy - 1}" text-anchor="middle" font-size="12" fill="#fff">+</text>')
    for i in range(2):
        x = cx - 16 + i * 32
        s.append(f'<circle cx="{x}" cy="{cy + 24}" r="13" fill="#8A939C"/>')
    for i in range(8):
        a = math.radians(i * 45 + 12)
        x, y = cx + 128 * math.cos(a), cy + 128 * math.sin(a)
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="10" fill="{BLUE}"/>')
    for i in range(2):
        a = math.radians(i * 180 + 40)
        x, y = cx + 190 * math.cos(a), cy + 190 * math.sin(a)
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="#7FB7D8"/>')
    s.append(f'<line x1="{cx + 74}" y1="{cy - 30}" x2="{cx + 210}" y2="{cy - 96}" stroke="#BED4DE" stroke-width="1.2"/>')
    s.append(f'<text x="{cx + 214}" y="{cy - 96}" font-size="15" fill="#4B6472">原子核（质子 + 中子）</text>')
    s.append(f'<line x1="{cx + 132}" y1="{cy + 40}" x2="{cx + 222}" y2="{cy + 96}" stroke="#BED4DE" stroke-width="1.2"/>')
    s.append(f'<text x="{cx + 196}" y="{cy + 116}" font-size="15" fill="#4B6472">核外电子（分层排布）</text>')
    return fig_wrap(''.join(s), w, h)


def fig_diffusion(w=900, h=470):
    s = []
    boxes = [(40, '混合前'), (470, '混合后')]
    for i, (x, label) in enumerate(boxes):
        s.append(f'<rect x="{x}" y="70" width="380" height="300" rx="14" fill="#FFFFFF" stroke="#CFE2E8"/>')
        s.append(f'<text x="{x + 16}" y="52" font-size="16" fill="#4B6472">{label}</text>')
    import random
    random.seed(7)
    pts = [(random.uniform(90, 350), random.uniform(120, 330)) for _ in range(16)]
    for (x, y) in pts:
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="{TEAL2}" opacity=".85"/>')
    s.append(f'<line x1="220" y1="70" x2="220" y2="370" stroke="#DCE8EE" stroke-width="2" stroke-dasharray="6 6"/>')
    random.seed(3)
    for _ in range(34):
        x = random.uniform(500, 830)
        y = random.uniform(110, 340)
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="{AMBER if random.random() > .5 else TEAL2}" opacity=".8"/>')
    s.append(f'<text x="210" y="410" text-anchor="end" font-size="15" fill="#8397A1">两种气体分隔放置</text>')
    s.append(f'<text x="500" y="410" font-size="15" fill="#8397A1">抽去隔板后彼此进入对方</text>')
    return fig_wrap(''.join(s), w, h)


def fig_formula(w=820, h=470):
    s = []
    s.append('<text x="410" y="150" text-anchor="middle" font-size="96" font-weight="700" fill="#122A36">H<tspan font-size="54" dy="26">2</tspan><tspan font-size="96" dy="-26">O</tspan></text>')
    s.append(f'<path d="M300 190 C300 260 180 250 180 300" fill="none" stroke="{TEAL2}" stroke-width="1.4" stroke-dasharray="5 5"/>')
    s.append(f'<path d="M520 190 C520 260 640 250 640 300" fill="none" stroke="{AMBER}" stroke-width="1.4" stroke-dasharray="5 5"/>')
    s.append(f'<text x="180" y="330" text-anchor="middle" font-size="18" fill="{TEAL}">2 个氢原子</text>')
    s.append(f'<text x="180" y="356" text-anchor="middle" font-size="14" fill="#8397A1">H 的相对原子质量 1</text>')
    s.append(f'<text x="640" y="330" text-anchor="middle" font-size="18" fill="{AMBER}">1 个氧原子</text>')
    s.append(f'<text x="640" y="356" text-anchor="middle" font-size="14" fill="#8397A1">O 的相对原子质量 16</text>')
    s.append(f'<rect x="250" y="384" width="320" height="52" rx="12" fill="{TEAL}" opacity=".08"/>')
    s.append(f'<text x="410" y="418" text-anchor="middle" font-size="19" fill="{TEAL}">相对分子质量 = 1×2 + 16 = 18</text>')
    return fig_wrap(''.join(s), w, h)


def fig_soil(w=900, h=470):
    s = []
    cx, cy, r = 260, 245, 168
    import math
    parts = [('矿物质', 45, '#8C7A5B'), ('有机质', 5, '#5E7C36'), ('水', 25, '#2A6BA8'), ('空气', 25, '#A9C6D8')]
    a0 = -90
    for name, v, color in parts:
        a1 = a0 + v * 3.6
        if v >= 100:
            s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}"/>')
        else:
            x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
            x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
            large = 1 if v * 3.6 > 180 else 0
            s.append(f'<path d="M{cx} {cy} L{x0:.1f} {y0:.1f} A{r} {r} 0 {large} 1 {x1:.1f} {y1:.1f} z" fill="{color}" opacity=".9"/>')
        a0 = a1
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{r * 0.46}" fill="#FFF"/>')
    s.append(f'<text x="{cx}" y="{cy - 4}" text-anchor="middle" font-size="18" font-weight="700" fill="#122A36">土壤</text>')
    s.append(f'<text x="{cx}" y="{cy + 22}" text-anchor="middle" font-size="14" fill="#8397A1">体积占比</text>')
    for i, (name, v, color) in enumerate(parts):
        y = 130 + i * 56
        s.append(f'<rect x="500" y="{y - 16}" width="16" height="16" rx="4" fill="{color}"/>')
        s.append(f'<text x="528" y="{y}" font-size="18" fill="#1F3A46">{name}</text>')
        s.append(f'<text x="700" y="{y}" font-size="18" font-weight="700" fill="{color}">{v}%</text>')
    s.append(f'<text x="500" y="392" font-size="15" fill="#8397A1">矿物质与有机质构成土壤颗粒，</text>')
    s.append(f'<text x="500" y="416" font-size="15" fill="#8397A1">水分和空气存在于颗粒间的空隙中。</text>')
    return fig_wrap(''.join(s), w, h)


def fig_tree(w=980, h=470):
    """物质分类树：物质 → 纯净物 / 混合物 → 单质 / 化合物。"""
    s = []
    def box(x, y, bw, bh, title, sub, color, fill, fs=22):
        s.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="14" fill="{fill}" stroke="{color}" stroke-opacity=".45" stroke-width="1.5"/>')
        s.append(f'<text x="{x + bw / 2}" y="{y + 36}" text-anchor="middle" font-size="{fs}" font-weight="700" fill="{color}">{title}</text>')
        if sub:
            s.append(f'<text x="{x + bw / 2}" y="{y + 58}" text-anchor="middle" font-size="14" fill="#5B7079">{sub}</text>')
    def vline(x, y1, y2):
        s.append(f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2}" stroke="#C3D6DE" stroke-width="2"/>')
    def hline(x1, x2, y):
        s.append(f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="#C3D6DE" stroke-width="2"/>')
    box(390, 6, 200, 62, '物质', '', TEAL, '#EAF5F7', 24)
    vline(490, 68, 92); hline(340, 640, 92)
    vline(340, 92, 112); vline(640, 92, 112)
    box(210, 112, 260, 64, '纯净物', '只含一种物质', '#1F7A5C', '#EAF6F0', 21)
    box(510, 112, 260, 64, '混合物', '含两种或以上物质', '#8A5A3B', '#F8F1EA', 21)
    vline(340, 176, 200); hline(160, 420, 200)
    vline(160, 200, 220); vline(420, 200, 220)
    box(40, 220, 240, 64, '单质', '只含一种元素', AMBER, '#FBF2E4', 21)
    box(300, 220, 240, 64, '化合物', '含两种或以上元素', BLUE, '#EDF3FA', 21)
    vline(680, 176, 220)
    box(600, 220, 240, 64, '空气、海水、合金', '由多种物质混合而成', '#8A5A3B', '#FBF7F2', 16)
    for x, txt in ((160, 'O₂、Fe、He'), (420, 'H₂O、NaCl、CO₂')):
        s.append(f'<text x="{x}" y="326" text-anchor="middle" font-size="17" fill="#1F3A46">{txt}</text>')
    s.append(f'<text x="490" y="392" text-anchor="middle" font-size="15.5" fill="#8397A1">'
             '先看是否只含一种物质，再看纯净物中是否只含一种元素。</text>')
    s.append(f'<text x="490" y="424" text-anchor="middle" font-size="15.5" fill="#8397A1">'
             '元素＝质子数（核电荷数）相同的一类原子的总称。</text>')
    return fig_wrap(''.join(s), w, h)


def fig_states(w=960, h=552):
    """三态六变：三行（固液 / 液气 / 固气）× 两列（吸热 / 放热）对照矩阵。"""
    rows = [('固 ⇄ 液', '熔化', '固 → 液', '凝固', '液 → 固'),
            ('液 ⇄ 气', '汽化', '液 → 气', '液化', '气 → 液'),
            ('固 ⇄ 气', '升华', '固 → 气', '凝华', '气 → 固')]
    s = [f'<svg viewBox="0 0 {w} {h}" class="fig-svg">']
    c0, c1, c2 = 14, 250, 610
    wd = [222, 348, 336]
    s.append(f'<text x="{c0 + 8}" y="52" font-size="16" fill="#5B7079">物质状态</text>')
    s.append(f'<text x="{c1 + 16}" y="52" font-size="16" font-weight="700" fill="{RED}">吸热</text>')
    s.append(f'<text x="{c1 + 74}" y="52" font-size="14" fill="#8C5A50">（向“更活”的状态变化）</text>')
    s.append(f'<text x="{c2 + 16}" y="52" font-size="16" font-weight="700" fill="{BLUE}">放热</text>')
    s.append(f'<text x="{c2 + 74}" y="52" font-size="14" fill="#4A6478">（向“更稳”的状态变化）</text>')
    y = 74
    for label, h1, d1, h2, d2 in rows:
        for x, ww in ((c0, wd[0]), (c1, wd[1]), (c2, wd[2])):
            s.append(f'<rect x="{x}" y="{y}" width="{ww}" height="126" rx="16" fill="#F7FAFB" stroke="#DCE8EC"/>')
        s.append(f'<text x="{c0 + wd[0] / 2}" y="{y + 58}" text-anchor="middle" font-size="25" font-weight="700" fill="#122A36">{label}</text>')
        s.append(f'<text x="{c0 + wd[0] / 2}" y="{y + 90}" text-anchor="middle" font-size="14" fill="#7C919B">同种物质</text>')
        s.append(f'<rect x="{c1}" y="{y}" width="{wd[1]}" height="126" rx="16" fill="#FDF3F1" stroke="#EBC9C1"/>')
        s.append(f'<text x="{c1 + 24}" y="{y + 54}" font-size="26" font-weight="700" fill="{RED}">{h1}</text>')
        s.append(f'<text x="{c1 + 24}" y="{y + 90}" font-size="19" fill="#8C5A50">{d1}　↑吸热</text>')
        s.append(f'<rect x="{c2}" y="{y}" width="{wd[2]}" height="126" rx="16" fill="#F1F6FB" stroke="#C6D8E8"/>')
        s.append(f'<text x="{c2 + 24}" y="{y + 54}" font-size="26" font-weight="700" fill="{BLUE}">{h2}</text>')
        s.append(f'<text x="{c2 + 24}" y="{y + 90}" font-size="19" fill="#4A6478">{d2}　↓放热</text>')
        y += 142
    s.append(f'<text x="{w / 2}" y="{y + 28}" text-anchor="middle" font-size="15" fill="#5B7079">'
             '晶体的熔化与凝固温度不变（熔点）；汽化有蒸发和沸腾两种方式。</text>')
    s.append('</svg>')
    return fig_wrap(''.join(s), w, h)


def fig_process(w=900, h=430):
    steps = [('明确需求', '要解决什么问题'), ('设计方案', '画图、选材料'), ('动手制作', '按图加工、装配'), ('测试评价', '是否达到要求'), ('改进优化', '迭代再制造')]
    s = []
    n = len(steps)
    for i, (t, d) in enumerate(steps):
        x = 30 + i * 172
        y = 150 if i % 2 == 0 else 210
        s.append(f'<rect x="{x}" y="{y}" width="146" height="96" rx="14" fill="#FFFFFF" stroke="#CFE2E8"/>')
        s.append(f'<text x="{x + 10}" y="{y + 26}" font-size="13" fill="{TEAL2}">0{i + 1}</text>')
        s.append(f'<text x="{x + 73}" y="{y + 56}" text-anchor="middle" font-size="19" font-weight="700" fill="#122A36">{t}</text>')
        s.append(f'<text x="{x + 73}" y="{y + 80}" text-anchor="middle" font-size="13.5" fill="#4B6472">{d}</text>')
        if i < n - 1:
            x1 = x + 148
            x2 = x + 170
            yy = y + 48
            s.append(f'<line x1="{x1}" y1="{yy}" x2="{x2}" y2="{yy}" stroke="{TEAL2}" stroke-width="2"/>')
    s.append(f'<path d="M860 200 C910 250 910 300 820 306" fill="none" stroke="{AMBER}" stroke-width="2" stroke-dasharray="6 6"/>')
    s.append(f'<text x="450" y="392" text-anchor="middle" font-size="15" fill="#8397A1">制造不是一次成功，测试后的改进会让产品更接近需求</text>')
    return fig_wrap(''.join(s), w, h)


def fig_levels(w=980, h=470):
    s = []
    animal = ['细胞', '组织', '器官', '系统', '个体']
    plant = ['细胞', '组织', '器官', '植物体']
    for row, (label, items, color, y0) in enumerate([('动物体', animal, BLUE, 40), ('植物体', plant, GREEN, 258)]):
        s.append(f'<text x="14" y="{y0 + 44}" font-size="17" font-weight="700" fill="{color}">{label}</text>')
        n = len(items)
        gap = 18
        cw = (w - 130 - gap * (n - 1)) / n
        for i, it in enumerate(items):
            x = 120 + i * (cw + gap)
            s.append(f'<rect x="{x:.1f}" y="{y0}" width="{cw:.1f}" height="88" rx="14" fill="#FFFFFF" stroke="#CFE2E8"/>')
            s.append(f'<text x="{x + cw / 2:.1f}" y="{y0 + 52}" text-anchor="middle" font-size="26" font-weight="700" fill="#122A36">{it}</text>')
            if i < n - 1:
                s.append(f'<line x1="{x + cw + 1:.1f}" y1="{y0 + 44}" x2="{x + cw + gap - 1:.1f}" y2="{y0 + 44}" stroke="{color}" stroke-width="2"/>')
    s.append(f'<text x="490" y="424" text-anchor="middle" font-size="15" fill="#8397A1">植物没有“系统”这一层次；动物体的结构层次比植物体多“系统”</text>')
    return fig_wrap(''.join(s), w, h)


def fig_flower_cycle(w=760, h=520):
    return fig_cycle([('传粉', '花粉落到柱头'), ('受精', '精子与卵细胞结合'), ('结果', '子房发育成果实'), ('萌发', '种子长成幼苗')],
                     w, h, cx=380, cy=260, r=178, note='有性生殖的完整链条')


# ---------------- 页面模板 ----------------
CSS = """
*{box-sizing:border-box;}
html,body{margin:0;height:100%;overflow:hidden;background:#0A1A21;}
body{font-family:"PingFang SC","Microsoft YaHei","Noto Sans CJK SC",sans-serif;color:#122A36;-webkit-font-smoothing:antialiased;}
#viewport{position:fixed;inset:0;display:flex;align-items:center;justify-content:center;
  background:radial-gradient(circle at 50% 30%,#173B47 0,#07141A 70%);}
#canvas{position:relative;width:1920px;height:1080px;flex:none;overflow:hidden;transform-origin:0 0;
  background:linear-gradient(160deg,#FBFDFE 0%,#F2F8FA 46%,#E6F2F6 100%);}
#canvas:before{content:"";position:absolute;inset:0;pointer-events:none;
  background:radial-gradient(circle at 86% 4%,rgba(22,144,159,.10),transparent 42%),
             radial-gradient(circle at 4% 96%,rgba(185,114,19,.07),transparent 40%);}
.nav{position:absolute;left:0;right:0;top:0;height:76px;padding:0 44px;display:flex;align-items:center;gap:26px;
  background:rgba(255,255,255,.78);backdrop-filter:blur(8px);border-bottom:1px solid #DCE8EE;z-index:20;}
.brand{display:flex;align-items:center;gap:12px;min-width:330px;}
.brand .logo{width:38px;height:38px;border-radius:11px;background:linear-gradient(140deg,#0E6E7E,#16909F);
  color:#fff;display:flex;align-items:center;justify-content:center;font-size:19px;font-weight:700;}
.brand b{display:block;font-size:16.5px;letter-spacing:.4px;}
.brand small{display:block;font-size:11.5px;color:#8397A1;letter-spacing:1.4px;margin-top:2px;}
.tabs{display:flex;gap:5px;flex:1;overflow-x:auto;scrollbar-width:none;}
.tabs::-webkit-scrollbar{display:none;}
.tabs button{border:0;background:transparent;padding:7px 10px;border-radius:9px;font-size:13px;color:#4B6472;cursor:pointer;white-space:nowrap;flex:none;}
.tabs button:hover{background:#EAF4F7;}
.tabs button.on{background:#0E6E7E;color:#fff;font-weight:600;}
.pager{display:flex;align-items:center;gap:8px;}
.pager button{border:1px solid #DCE8EE;background:#fff;border-radius:9px;height:34px;min-width:34px;cursor:pointer;color:#4B6472;font-size:15px;}
.pager button:hover{border-color:#16909F;color:#0E6E7E;}
.pager #pager{font-size:13px;color:#8397A1;letter-spacing:1px;min-width:64px;text-align:center;font-variant-numeric:tabular-nums;}
main{position:absolute;inset:76px 0 0 0;}
.page{position:absolute;inset:0;padding:34px 54px 26px;display:none;flex-direction:column;}
.page.on{display:flex;}
.phead{flex:none;margin-bottom:18px;}
.kick{display:flex;align-items:center;gap:10px;font-size:13px;letter-spacing:3px;color:#16909F;font-weight:600;}
.kick i{display:block;width:30px;height:2px;background:#16909F;}
.phead h2{margin:10px 0 8px;font-size:42px;line-height:1.18;font-weight:800;letter-spacing:.5px;}
.phead .lead{margin:0;font-size:17.5px;line-height:1.75;color:#4B6472;max-width:1360px;}
.pbody{flex:1;min-height:0;display:grid;grid-template-columns:720px 1fr;gap:26px;}
.pbody.wide{grid-template-columns:1fr;}
.cards{display:flex;flex-direction:column;gap:14px;min-height:0;}
.cards .tip{margin-top:auto;}
.card.task{background:#F4FAFC;border-style:dashed;border-color:#BFDCE6;}
.card.task h3 em{color:#0E6E7E;background:#DDF0F4;}
.card{background:#fff;border:1px solid #E1EDF1;border-radius:16px;padding:18px 20px;box-shadow:0 6px 20px rgba(18,42,54,.05);}
.card:only-of-type{flex:0 0 auto;}
.card h3{margin:0 0 7px;font-size:20.5px;display:flex;align-items:center;gap:9px;}
.card h3 em{font-style:normal;font-size:12px;letter-spacing:1px;color:#16909F;background:#E4F3F6;border-radius:6px;padding:3px 7px;font-weight:600;}
.card p{margin:0;font-size:16px;line-height:1.78;color:#3A5563;}
.card p b{color:#0E6E7E;}
.card.amber h3 em{color:#B97213;background:#FCF1DC;}
.card.blue h3 em{color:#2A6BA8;background:#E7F0F9;}
.card.green h3 em{color:#2C8355;background:#E3F2EA;}
.tip{background:linear-gradient(180deg,#FFFDF6,#FFF8E8);border:1px solid #F0E2C2;border-radius:14px;padding:14px 18px;font-size:15px;line-height:1.72;color:#6B5327;}
.tip b{color:#B97213;letter-spacing:1px;margin-right:6px;}
.figbox{background:#fff;border:1px solid #E1EDF1;border-radius:18px;padding:16px 18px 12px;display:flex;flex-direction:column;min-height:0;box-shadow:0 6px 20px rgba(18,42,54,.05);}
.figbox .fig-title{font-size:14px;color:#8397A1;letter-spacing:1.6px;margin-bottom:6px;}
.figbox svg{width:100%;flex:1;min-height:0;}
.cap{margin-top:8px;font-size:13.5px;color:#8397A1;line-height:1.6;border-top:1px dashed #E1EDF1;padding-top:8px;}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px;}
.chips .chip{border:1px solid #DCE8EE;background:#FBFDFE;color:#3A5563;font-size:13px;padding:6px 12px;border-radius:20px;cursor:pointer;transition:.18s;}
.chips .chip:hover{border-color:#16909F;color:#0E6E7E;}
.chips .chip.on{background:#0E6E7E;border-color:#0E6E7E;color:#fff;font-weight:600;}
.sp{transition:.22s;}
.sp.hl{filter:drop-shadow(0 0 7px rgba(224,106,38,.85));}
.capnote{font-size:12.5px;color:#93A5AE;margin-top:6px;}
.kps{flex:none;margin-top:16px;display:flex;gap:14px;align-items:flex-start;background:linear-gradient(90deg,#FDF6E6,#FBFDFE 60%);
  border:1px solid #F0E2C2;border-radius:14px;padding:14px 18px;}
.kps b{flex:none;font-size:13px;letter-spacing:2px;color:#B97213;background:#FCF1DC;border-radius:6px;padding:4px 8px;}
.kps ul{margin:0;padding:0;list-style:none;display:flex;gap:30px;flex-wrap:wrap;}
.kps li{font-size:15.5px;color:#5A4630;line-height:1.7;position:relative;padding-left:14px;}
.kps li:before{content:"";position:absolute;left:0;top:9px;width:5px;height:5px;border-radius:50%;background:#D9A24A;}
body.hide-kp .kps{display:none;}
/* 封面 */
.cover{display:grid;grid-template-columns:1fr 640px;gap:30px;align-items:center;height:100%;}
.cover .no{font-size:150px;font-weight:800;line-height:.9;color:#0E6E7E;opacity:.10;letter-spacing:-6px;}
.cover h1{margin:0;font-size:56px;line-height:1.14;font-weight:800;letter-spacing:1px;}
.cover h1 span{color:#0E6E7E;}
.cover .sub{margin:18px 0 0;font-size:18px;line-height:1.9;color:#4B6472;max-width:880px;}
.stats{display:flex;gap:16px;margin-top:34px;}
.stat{background:#fff;border:1px solid #E1EDF1;border-radius:14px;padding:14px 20px;min-width:150px;}
.stat b{display:block;font-size:30px;color:#0E6E7E;font-weight:800;line-height:1.1;}
.stat span{font-size:13px;color:#8397A1;letter-spacing:.6px;}
.cover .art{position:relative;height:620px;border-radius:26px;overflow:hidden;border:1px solid #DCE8EE;background:#fff;
  box-shadow:0 24px 60px rgba(14,110,126,.14);}
.cover .art img{width:100%;height:100%;object-fit:cover;display:block;}
.cover .art .tag{position:absolute;left:18px;bottom:18px;background:rgba(8,28,36,.72);color:#fff;font-size:13px;letter-spacing:2px;padding:7px 12px;border-radius:8px;}
/* 3D */
.viewer{position:relative;flex:1;min-height:0;border-radius:14px;overflow:hidden;
  background:radial-gradient(circle at 50% 42%,#FDFEFF 0,#E8F2F6 78%);}
.viewer canvas{display:block;width:100%;height:100%;}
.viewer .hint{position:absolute;right:10px;bottom:8px;font-size:12px;color:#8397A1;background:rgba(255,255,255,.8);padding:4px 8px;border-radius:6px;}
.legend{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px;}
.legend span{font-size:12.5px;color:#4B6472;background:#F1F8FA;border:1px solid #DCE8EE;border-radius:20px;padding:4px 10px;}
.legend i{display:inline-block;width:8px;height:8px;border-radius:50%;margin-right:6px;}
/* 评价页 */
.steps ol{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:14px;counter-reset:s;}
.steps li{display:flex;gap:14px;background:#fff;border:1px solid #E1EDF1;border-radius:14px;padding:16px 18px;box-shadow:0 6px 20px rgba(18,42,54,.05);}
.steps li .n{flex:none;width:30px;height:30px;border-radius:50%;background:#0E6E7E;color:#fff;font-size:15px;display:flex;align-items:center;justify-content:center;font-weight:700;}
.steps li b{display:block;font-size:17px;margin-bottom:4px;}
.steps li em{font-style:normal;font-size:14.5px;line-height:1.7;color:#4B6472;}
.objs{list-style:none;margin:26px 0 0;padding:0;display:flex;flex-direction:column;gap:10px;}
.objs li{font-size:16px;color:#3A5563;display:flex;gap:10px;align-items:flex-start;line-height:1.6;}
.objs li i{flex:none;width:18px;height:18px;border-radius:50%;background:#E4F3F6;border:1px solid #16909F;margin-top:3px;position:relative;}
.objs li i:after{content:;position:absolute;left:5px;top:3px;width:5px;height:9px;border:2px solid #16909F;border-top:0;border-left:0;transform:rotate(42deg);}
.quiz{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;align-items:start;}
.q{background:#fff;border:1px solid #E1EDF1;border-radius:16px;padding:20px;display:flex;flex-direction:column;gap:12px;}
.q h4{margin:0;font-size:17px;line-height:1.7;}
.q .opts{display:flex;flex-direction:column;gap:8px;}
.q .opts button{text-align:left;border:1px solid #DCE8EE;background:#FBFDFE;border-radius:9px;padding:9px 12px;font-size:14.5px;cursor:pointer;color:#3A5563;}
.q .opts button:hover{border-color:#16909F;}
.q .opts button.ok{border-color:#2C8355;background:#E3F2EA;color:#1E6B43;font-weight:600;}
.q .opts button.no{border-color:#B23A2C;background:#FBE7E3;color:#8E2E22;}
.q .ans{margin-top:6px;font-size:13.5px;color:#8397A1;line-height:1.65;min-height:20px;}
.q .ans b{color:#0E6E7E;}
#toast{position:absolute;left:50%;bottom:34px;transform:translate(-50%,20px);background:rgba(10,32,40,.9);color:#fff;
  padding:10px 18px;border-radius:10px;font-size:14px;opacity:0;transition:.25s;pointer-events:none;z-index:50;}
#toast.on{opacity:1;transform:translate(-50%,0);}
"""

JS = r"""
(function(){
  var pages=[].slice.call(document.querySelectorAll('.page'));
  var tabs=[].slice.call(document.querySelectorAll('.tabs button'));
  var cur=0, built={};
  function fit(){
    var s=Math.min(innerWidth/1920,innerHeight/1080);
    var c=document.getElementById('canvas');
    c.style.transform='scale('+s+')';
    c.style.left=((innerWidth-1920*s)/2)+'px';
    c.style.top=((innerHeight-1080*s)/2)+'px';
    c.style.position='absolute';
  }
  addEventListener('resize',fit); fit();
  function go(i){
    i=Math.max(0,Math.min(pages.length-1,i));
    pages.forEach(function(p,k){p.classList.toggle('on',k===i);});
    tabs.forEach(function(t,k){t.classList.toggle('on',k===i);});
    cur=i;
    document.getElementById('pager').textContent=String(i+1).padStart(2,'0')+' / '+String(pages.length).padStart(2,'0');
    var v=pages[i].querySelector('.viewer');
    if(v && !built[v.id]){ built[v.id]=1; initViewer(v); }
    if(v && built[v.id] && window['_v_'+v.id]) window['_v_'+v.id].resize();
  }
  window.go=go;
  tabs.forEach(function(t,k){t.addEventListener('click',function(){go(k);});});
  document.getElementById('prev').onclick=function(){go(cur-1);};
  document.getElementById('next').onclick=function(){go(cur+1);};
  addEventListener('keydown',function(e){
    if(e.key==='ArrowRight'||e.key==='PageDown'||e.key===' '){e.preventDefault();go(cur+1);}
    if(e.key==='ArrowLeft'||e.key==='PageUp'){e.preventDefault();go(cur-1);}
    if(e.key==='f'||e.key==='F'){toggleFS();}
  });
  function toggleFS(){
    if(!document.fullscreenElement){document.documentElement.requestFullscreen&&document.documentElement.requestFullscreen();}
    else{document.exitFullscreen&&document.exitFullscreen();}
  }
  document.getElementById('fs').onclick=toggleFS;
  document.getElementById('kp-toggle').onclick=function(){
    document.body.classList.toggle('hide-kp');
    this.classList.toggle('on');
    setTimeout(fit,60);
  };
  document.querySelectorAll('.chips').forEach(function(row){
    var box=row.closest('.figbox');
    row.querySelectorAll('.chip').forEach(function(c){
      c.addEventListener('click',function(){
        var id=c.dataset.sp, on=c.classList.contains('on');
        row.querySelectorAll('.chip').forEach(function(x){x.classList.remove('on');});
        if(box) box.querySelectorAll('.sp').forEach(function(g){g.classList.remove('hl');});
        if(!on){
          c.classList.add('on');
          if(box){var t=box.querySelector('#'+id); if(t) t.classList.add('hl');}
        }
      });
    });
  });
  document.querySelectorAll('.q .opts button').forEach(function(b){
    b.addEventListener('click',function(){
      var q=b.closest('.q');
      if(b.dataset.ok==='1'){b.classList.add('ok'); q.querySelector('.ans').innerHTML='<b>正确。</b>'+ (q.dataset.why||'');}
      else{b.classList.add('no'); b.blur();}
    });
  });
  /* 3D */
  function initViewer(box){
    var key=box.dataset.model, data=window.B3D_ASSETS&&window.B3D_ASSETS[key];
    if(!data||!window.B3D){box.innerHTML='<div style="padding:30px;color:#8397A1">3D 资源未加载</div>';return;}
    B3D.load(data,function(root){
      var api=B3D.make(box,{autoRotate:true,exposure:1.0,fov:34});
      api.add(root);
      root.updateMatrixWorld(true);
      var box3=new THREE.Box3().setFromObject(root), size=new THREE.Vector3(), ctr=new THREE.Vector3();
      box3.getSize(size); box3.getCenter(ctr);
      var maxd=Math.max(size.x,size.y,size.z);
      api.target([ctr.x,ctr.y,ctr.z]);
      api.view({dist:maxd*2.05,phi:1.25,theta:0.6});
      var hint=document.createElement('div'); hint.className='hint'; hint.textContent='拖动旋转 · 滚轮缩放';
      box.appendChild(hint);
      window['_v_'+box.id]=api;
      setTimeout(function(){api.resize();},80);
    });
  }
  go(0);
})();
"""


def page_section(kick, title, lead, cards, fig, caption, kps, fig_title='结构示意', tip=None, task=None, chips=None):
    cards_html = []
    for i, (h, tag, body, cls) in enumerate(cards):
        cards_html.append(
            f'<div class="card {cls}"><h3><em>{tag}</em>{h}</h3><p>{body}</p></div>')
    kp_html = ''.join(f'<li>{k}</li>' for k in kps)
    chip_html = f'<div class="chips">{chips}</div>' if chips else ''
    tip_html = f'<div class="tip">{tip}</div>' if tip else ''
    if task:
        tip_html = f'<div class="card task"><h3><em>任务</em>课堂任务</h3><p>{task}</p></div>' + tip_html
    if cards:
        body = f'''<div class="pbody">
      <div class="cards">{''.join(cards_html)}{tip_html}</div>
      <div class="figbox"><div class="fig-title">{fig_title}</div>{fig}{chip_html}<div class="cap">{caption}</div></div>
    </div>'''
    else:
        body = f'''<div class="pbody wide"><div class="figbox"><div class="fig-title">{fig_title}</div>{fig}<div class="cap">{caption}</div></div></div>'''
    return f'''<section class="page">
  <div class="phead"><div class="kick"><i></i>{kick}</div><h2>{title}</h2><p class="lead">{lead}</p></div>
  {body}
  <div class="kps"><b>考 点</b><ul>{kp_html}</ul></div>
</section>'''


def page_viewer(kick, title, lead, cards, model_key, legend, caption, kps, fig_title='三维模型 · 可旋转', tip=None, task=None):
    cards_html = []
    for (h, tag, body, cls) in cards:
        cards_html.append(f'<div class="card {cls}"><h3><em>{tag}</em>{h}</h3><p>{body}</p></div>')
    chips = ''.join(f'<span><i style="background:{c}"></i>{t}</span>' for t, c in legend)
    kp_html = ''.join(f'<li>{k}</li>' for k in kps)
    chip_html = f'<div class="chips">{chips}</div>' if chips else ''
    tip_html = f'<div class="tip">{tip}</div>' if tip else ''
    return f'''<section class="page">
  <div class="phead"><div class="kick"><i></i>{kick}</div><h2>{title}</h2><p class="lead">{lead}</p></div>
  <div class="pbody">
    <div class="cards">{''.join(cards_html)}{tip_html}</div>
    <div class="figbox"><div class="fig-title">{fig_title}</div>
      <div class="viewer" id="v-{model_key}" data-model="{model_key}"></div>
      <div class="legend">{chips}</div>
      <div class="cap">{caption}</div>
    </div>
  </div>
  <div class="kps"><b>考 点</b><ul>{kp_html}</ul></div>
</section>'''


def page_cover(no, chapter, title_html, sub, stats, img_b64, tag):
    st = ''.join(f'<div class="stat"><b>{v}</b><span>{k}</span></div>' for v, k in stats)
    return f'''<section class="page">
  <div class="cover">
    <div>
      <div class="no">{no}</div>
      <h1>{title_html}</h1>
      <p class="sub">{sub}</p>
      <div class="stats">{st}</div>
    </div>
    <div class="art"><img src="data:image/jpeg;base64,{img_b64}" alt="{chapter}"><div class="tag">{tag}</div></div>
  </div>
</section>'''


def page_activity(kick, title, lead, steps, cards, kps, tip=None, task=None):
    rows = []
    for i, (t, d) in enumerate(steps):
        rows.append(f'<li><span class="n">{i + 1}</span><div><b>{t}</b><em>{d}</em></div></li>')
    cards_html = ''.join(
        f'<div class="card {cls}"><h3><em>{tag}</em>{h}</h3><p>{body}</p></div>' for h, tag, body, cls in cards)
    extra = ''
    if task:
        extra += f'<div class="card task"><h3><em>任务</em>课堂任务</h3><p>{task}</p></div>'
    if tip:
        extra += f'<div class="tip">{tip}</div>'
    kp_html = ''.join(f'<li>{k}</li>' for k in kps)
    return f'''<section class="page">
  <div class="phead"><div class="kick"><i></i>{kick}</div><h2>{title}</h2><p class="lead">{lead}</p></div>
  <div class="pbody">
    <div class="steps"><ol>{''.join(rows)}</ol></div>
    <div class="cards">{cards_html}{extra}</div>
  </div>
  <div class="kps"><b>考 点</b><ul>{kp_html}</ul></div>
</section>'''


def photo_panel(b64data, caption, tag=''):
    return (f'<div style="flex:1;min-height:0;display:flex;align-items:center;justify-content:center;background:#F7FBFC;border-radius:12px;overflow:hidden;">'
            f'<img src="data:image/jpeg;base64,{b64data}" style="width:100%;height:100%;object-fit:cover;" alt="">'
            f'</div>')


def lesson_cover(no, chapter, title, sub, objectives, img_b64, tag):
    objs = ''.join(f'<li><i></i>{o}</li>' for o in objectives)
    return f'''<section class="page">
  <div class="cover">
    <div>
      <div class="kick" style="font-size:13px;letter-spacing:4px;color:#16909F;font-weight:600;">{chapter}</div>
      <div style="font-size:104px;line-height:1;font-weight:800;letter-spacing:-2px;color:rgba(14,110,126,.16);margin:10px 0 -6px;">{no}</div>
      <h1 style="font-size:56px;margin:2px 0 10px;">{title}</h1>
      <p class="sub" style="margin:0;">{sub}</p>
      <ul class="objs">{objs}</ul>
    </div>
    <div class="art" style="height:520px;"><img src="data:image/jpeg;base64,{img_b64}" alt="{title}"><div class="tag">{tag}</div></div>
  </div>
</section>'''


def page_quiz(title, lead, qs, kick='学习评价', summary=None, fig=None, fig_title='本章知识网络'):
    cards = []
    for i, (q, opts, ok, why) in enumerate(qs):
        btns = ''.join(
            f'<button data-ok="{1 if k == ok else 0}">{chr(65 + k)}. {o}</button>' for k, o in enumerate(opts))
        cards.append(f'''<div class="q" data-why="{why}"><h4>{i + 1}. {q}</h4>
      <div class="opts">{btns}</div><div class="ans">选一选，再对照解释。</div></div>''')
    sm = ''
    if summary:
        sm = '<div class="kps"><b>必 记</b><ul>' + ''.join(f'<li>{k}</li>' for k in summary) + '</ul></div>'
    fig_html = ''
    if fig:
        fig_html = f'<div class="figbox" style="flex:none;margin-top:16px;"><div class="fig-title">{fig_title}</div>{fig}</div>'
    return f'''<section class="page">
  <div class="phead"><div class="kick"><i></i>{kick}</div><h2>{title}</h2><p class="lead">{lead}</p></div>
  <div class="pbody wide"><div class="quiz">{''.join(cards)}</div>{fig_html}</div>
  {sm}
</section>'''


NAV_ALIAS = {
    '生物体的结构层次': '结构层次',
    '细胞分化出五类植物组织、四类动物组织': '五种组织',
    '人和动物的生殖与发育': '人的生殖',
    '人的生殖系统与胚胎发育': '胚胎发育',
    '卵生、变态发育与鸟卵的结构': '卵生变态',
    '植物的生殖与发育': '植物生殖',
    '种子的结构：种皮、胚与胚乳': '种子结构',
    '种子萌发需要什么条件': '萌发条件',
    '芽的发育与植物的营养繁殖': '芽与繁殖',
    '微生物的结构与生殖': '微生物',
    '一个细胞也是一个个体': '单细胞',
    '走进微观世界': '微观世界',
    '分子之间为什么不会散开': '分子间隙',
    '建构分子模型': '分子模型',
    '建构原子模型': '原子模型',
    '原子模型是怎样一步步改出来的': '模型演进',
    '原子得失电子就变成离子': '离子',
    '探究物质组成的奥秘': '元素组成',
    '质子数相同，中子数不同': '同位素',
    '元素在哪里，周期表怎么读': '周期表',
    '用化学式表示物质': '化学式',
    '质量和密度': '质量密度',
    '怎样测出一块石头的密度': '测密度',
    '物态变化': '物态变化',
    '热量：吸热放热有多少': '热量',
    '物质的变化与性质': '变化性质',
    '温度变了，性质也会变': '温度影响',
    '探索地球表面': '地表形态',
    '地球里面是什么样': '地球内部',
    '谁在塑造地表：内力与外力': '内力外力',
    '土壤的结构和质地': '土壤质地',
    '土壤从哪里来': '土壤形成',
    '土壤与植物生长': '土壤与植物',
    '根怎样吸水，茎怎样运输': '根与茎',
    '保护土壤': '保护土壤',
    '走进制造': '走进制造',
    '制造的门类与从大国到强国': '制造门类',
    '金属制品：成型与铸造': '金属',
    '塑料：热塑与热固，四种成型': '塑料',
    '陶瓷器：六步成器，陶与瓷不同': '陶瓷',
    '我们一起来制造': '动手制造',
    '本章学习评价': '学习评价',
}


def build(ch, out_dir, out_name, pages, models):
    tabs = []
    for p in pages:
        t = p.split('<h2>')[1].split('</h2>')[0] if '<h2>' in p else '单元首页'
        t = NAV_ALIAS.get(t, re.split(r'[，。、：；！？]', t)[0])
        if len(pages) > 8 and len(t) > 6:
            t = t[:6]
        tabs.append(t)
    tabs_html = ''.join(f'<button{" class=\"on\"" if i == 0 else ""}>{t}</button>' for i, t in enumerate(tabs))
    assets = {}
    for k, path in models.items():
        with open(path, 'rb') as f:
            assets[k] = 'data:model/gltf-binary;base64,' + base64.b64encode(f.read()).decode()
    libs = ''
    if assets:
        libs = ('<script>' + THREE + '</script>\n<script>' + B3D + '</script>\n'
                '<script>window.B3D_ASSETS=' + json.dumps(assets) + ';</script>')
    html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{ch}</title>
<style>{CSS}</style>
</head>
<body>
<div id="viewport"><div id="canvas">
<header class="nav">
  <div class="brand"><span class="logo">科</span><div><b>{ch}</b><small>浙教版 · 七年级下册</small></div></div>
  <nav class="tabs" id="tabs">{tabs_html}</nav>
  <div class="pager">
    <button id="kp-toggle" title="显示/隐藏考点">考点</button>
    <button id="prev">‹</button><span id="pager">01 / {len(pages):02d}</span><button id="next">›</button>
    <button id="fs" title="全屏">⛶</button>
  </div>
</header>
<main id="pages">{''.join(pages)}</main>
<div id="toast"></div>
</div></div>
{libs}
<script>{JS}</script>
</body>
</html>'''
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, out_name)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)
    print('BUILD', path, round(len(html) / 1024 / 1024, 2), 'MB')