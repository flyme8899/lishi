# -*- coding: utf-8 -*-
"""第二、三章配图（整模块重做版，原创 SVG）。

统一画布 900×520：真实器皿（烧杯/试管/量筒/天平/温度计）为底，
粒子带径向渐变、高光、光晕与投影表现纵深；标注一律引线 + 光晕字，
互不压叠。动画按“讲解阶段”编排：动作 → 停顿 → 下一阶段，
并尊重 prefers-reduced-motion（静止时呈现最终正确状态）。
每个可点选部件带 data-part="中文名"。
函数名、参数名与原科学内容保持不变。
"""
import math

from figbase import (AMBER, BLUE, GREEN, GRAY, INK, LINE, PAPER, PURPLE, RED, SOFT, TEAL,
                     arrow, defs, svg, txt)

MUT = '#4B6472'
FAINT = '#7A8C95'
GLASS = '#7FA3B3'          # 玻璃描边
GLASS_D = '#5E8598'


# ---------------------------------------------------------------------------
# 通用绘图件
# ---------------------------------------------------------------------------
def _defs(prefix, colors, extra=''):
    """箭头 marker（figbase）+ 本图专属渐变/滤镜/点阵，id 全部带前缀防撞名。"""
    base = defs(*colors)[:-7]  # 去掉 </defs>
    common = (
        f'<linearGradient id="{prefix}-bg" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="#FFFDF6"/><stop offset="55%" stop-color="#F7FBFC"/>'
        f'<stop offset="100%" stop-color="#EDF5F7"/></linearGradient>'
        f'<linearGradient id="{prefix}-panel" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="#FFFFFF"/><stop offset="100%" stop-color="#F4F9FA"/></linearGradient>'
        f'<pattern id="{prefix}-dots" width="22" height="22" patternUnits="userSpaceOnUse">'
        f'<circle cx="1.4" cy="1.4" r="1.4" fill="#D8E6EC"/></pattern>'
        f'<filter id="{prefix}-shadow" x="-30%" y="-30%" width="160%" height="170%">'
        f'<feDropShadow dx="0" dy="4" stdDeviation="5" flood-color="#22323B" flood-opacity="0.16"/></filter>'
        f'<filter id="{prefix}-soft" x="-40%" y="-40%" width="180%" height="180%">'
        f'<feDropShadow dx="0" dy="2" stdDeviation="2.6" flood-color="#22323B" flood-opacity="0.22"/></filter>'
    )
    return base + common + extra + '</defs>'


def _ball_grad(uid, light, mid, dark):
    return (f'<radialGradient id="{uid}" cx="34%" cy="28%" r="82%">'
            f'<stop offset="0%" stop-color="{light}"/><stop offset="42%" stop-color="{mid}"/>'
            f'<stop offset="82%" stop-color="{dark}"/><stop offset="100%" stop-color="{dark}"/></radialGradient>')


def _lin_grad(uid, c1, c2, vertical=True, c3=None):
    xy = 'x1="0" y1="0" x2="0" y2="1"' if vertical else 'x1="0" y1="0" x2="1" y2="0"'
    mid = f'<stop offset="52%" stop-color="{c3}"/>' if c3 else ''
    return (f'<linearGradient id="{uid}" {xy}><stop offset="0%" stop-color="{c1}"/>{mid}'
            f'<stop offset="100%" stop-color="{c2}"/></linearGradient>')


def _bg(prefix):
    return (f'<rect x="0" y="0" width="900" height="520" fill="url(#{prefix}-bg)"/>'
            f'<rect x="0" y="0" width="900" height="520" fill="url(#{prefix}-dots)" opacity=".5"/>'
            f'<rect x="0" y="0" width="900" height="6" fill="{TEAL}" opacity=".85"/>')


def _header(title, sub, col=TEAL):
    return (f'<g data-part="图题">'
            f'<rect x="18" y="20" width="7" height="38" rx="3.5" fill="{col}"/>'
            + txt(38, 40, title, fs=21, fill=INK, weight=800, anchor='start')
            + txt(38, 61, sub, fs=13.5, fill=MUT, anchor='start') + '</g>')


def _panel(prefix, x, y, w, h, col=LINE, fill=None, r=18):
    f = fill or f'url(#{prefix}-panel)'
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" '
            f'stroke="{col}" stroke-width="1.5" filter="url(#{prefix}-shadow)"/>'
            f'<path d="M {x + r} {y + 1.8} h {w - 2 * r}" stroke="#FFFFFF" stroke-width="2" '
            f'opacity=".8" stroke-linecap="round"/>')


def _stage(prefix, x, y, w, h, col, delay, r=18):
    """阶段高亮框：轮流点亮各讲解阶段（动画定义在各图 CSS 中）。"""
    return (f'<rect class="{prefix}-stage" style="animation-delay:{delay}s" x="{x}" y="{y}" '
            f'width="{w}" height="{h}" rx="{r}" fill="none" stroke="{col}" stroke-width="3.4" opacity="0"/>')


def _tw(t, fs):
    return sum(fs if ord(c) > 0x2E7F else fs * (0.34 if c == ' ' else 0.58) for c in t)


def _pill(cx, cy, t, col, fill='#FFFFFF', fs=13, weight=700, part=None):
    w = _tw(t, fs) + 24
    dp = f' data-part="{part}"' if part else ''
    return (f'<g{dp}><rect x="{cx - w / 2:.1f}" y="{cy - 14}" width="{w:.1f}" height="28" rx="14" '
            f'fill="{fill}" stroke="{col}" stroke-width="1.5"/>'
            + txt(cx, cy + fs * 0.36, t, fs=fs, fill=col, weight=weight) + '</g>')


def _leader(x1, y1, x2, y2, col=GRAY, elbow=True):
    """折线引线 + 起点圆点。"""
    if elbow and abs(x2 - x1) > 26:
        mx = x1 + (x2 - x1) * 0.55
        d = f'M {x1} {y1} L {mx:.1f} {y1} L {mx:.1f} {y2} L {x2} {y2}'
    else:
        d = f'M {x1} {y1} L {x2} {y2}'
    return (f'<path d="{d}" fill="none" stroke="{col}" stroke-width="1.5"/>'
            f'<circle cx="{x1}" cy="{y1}" r="7" fill="{col}" opacity=".18"/>'
            f'<circle cx="{x1}" cy="{y1}" r="3.4" fill="{col}" stroke="#FFFFFF" stroke-width="1.3"/>')


def _callout(x1, y1, tx, ty, t, col, anchor='middle', fs=13.5, part=None):
    """引线 + 光晕标注字（字不压图、不互压）。"""
    dp = f' data-part="{part}"' if part else ''
    lx = tx if anchor == 'middle' else (tx - 6 if anchor == 'start' else tx + 6)
    return (f'<g{dp}>' + _leader(x1, y1, lx, ty - fs * 0.36, col)
            + txt(tx, ty, t, fs=fs, fill=col, anchor=anchor, weight=700, halo=True) + '</g>')


def _rich(cx, y, parts, fs=14, fill=MUT, weight=400, anchor='middle'):
    """带上下标文本：parts=[(文字, dy, 字号)]。"""
    total = sum(_tw(t, f) for t, _, f in parts)
    x = cx - total / 2 if anchor == 'middle' else cx
    o = []
    for t, dy, f in parts:
        o.append(f'<text x="{x:.1f}" y="{y + dy}" font-size="{f}" font-weight="{weight}" fill="{fill}">{t}</text>')
        x += _tw(t, f)
    return ''.join(o)


def _sphere(cx, cy, r, grad, stroke, glow=None, speck=0, seed=0):
    """立体粒子：投影 + 光晕 + 径向渐变球 + 轮廓反光 + 高光点 + 内部斑点（纵深）。"""
    o = [f'<ellipse cx="{cx + r * .1:.1f}" cy="{cy + r * 1.04:.1f}" rx="{r * .8:.1f}" '
         f'ry="{max(r * .17, 2.6):.1f}" fill="#22323B" opacity=".15"/>']
    if glow:
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{r * 1.32:.1f}" fill="{glow}" opacity=".13"/>'
                 f'<circle cx="{cx}" cy="{cy}" r="{r * 1.14:.1f}" fill="{glow}" opacity=".10"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{grad})" stroke="{stroke}" stroke-width="1.5"/>')
    for k in range(speck):
        a = seed + k * 2.39996
        rr = r * (0.32 + 0.42 * ((k * 37 % 10) / 10))
        sx, sy = cx + rr * math.cos(a), cy + rr * math.sin(a) * 0.92
        o.append(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="{max(r * .07, 1.8):.1f}" fill="#FFFFFF" opacity=".28"/>'
                 f'<circle cx="{sx + r * .16:.1f}" cy="{sy + r * .2:.1f}" r="{max(r * .05, 1.4):.1f}" '
                 f'fill="{stroke}" opacity=".22"/>')
    o.append(f'<path d="M {cx - r * .74:.1f} {cy + r * .6:.1f} A {r * .95:.1f} {r * .95:.1f} 0 0 0 '
             f'{cx + r * .74:.1f} {cy + r * .6:.1f}" fill="none" stroke="#FFFFFF" '
             f'stroke-width="{max(r * .1, 1.6):.1f}" opacity=".38" stroke-linecap="round"/>'
             f'<ellipse cx="{cx - r * .37:.1f}" cy="{cy - r * .43:.1f}" rx="{r * .31:.1f}" ry="{r * .18:.1f}" '
             f'fill="#FFFFFF" opacity=".62" transform="rotate(-28 {cx - r * .37:.1f} {cy - r * .43:.1f})"/>'
             f'<circle cx="{cx - r * .44:.1f}" cy="{cy - r * .52:.1f}" r="{max(r * .07, 1.6):.1f}" '
             f'fill="#FFFFFF" opacity=".9"/>')
    return ''.join(o)


def _electron(cx, cy, r=8, col=BLUE, minus=True):
    o = (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r * 2:.1f}" fill="{col}" opacity=".14"/>'
         f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r * 1.45:.1f}" fill="{col}" opacity=".16"/>'
         f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{col}" stroke="#FFFFFF" stroke-width="1.5"/>'
         f'<ellipse cx="{cx - r * .34:.1f}" cy="{cy - r * .42:.1f}" rx="{r * .36:.1f}" ry="{r * .2:.1f}" '
         f'fill="#FFFFFF" opacity=".7" transform="rotate(-28 {cx - r * .34:.1f} {cy - r * .42:.1f})"/>')
    if minus:
        o += (f'<text x="{cx:.1f}" y="{cy + r * .52:.1f}" text-anchor="middle" '
              f'font-size="{r * 1.7:.1f}" font-weight="800" fill="#FFFFFF">−</text>')
    return o


def _bubbles(cx, top, bottom, n, col='#FFFFFF', seed=1, cls='', spread=34):
    """液体中的气泡群（大小/位置错落，带高光）。"""
    o = []
    for k in range(n):
        bx = cx + math.sin(seed * 3.1 + k * 2.39) * spread
        by = top + (bottom - top) * ((k * 0.618 + seed * 0.17) % 1)
        br = 2.4 + (k * 29 % 5) * 0.9
        style = f' style="animation-delay:{-k * .43:.2f}s"' if cls else ''
        c = f' class="{cls}"' if cls else ''
        o.append(f'<g{c}{style}><circle cx="{bx:.1f}" cy="{by:.1f}" r="{br:.1f}" fill="{col}" '
                 f'fill-opacity=".35" stroke="{col}" stroke-width="1.1" opacity=".85"/>'
                 f'<circle cx="{bx - br * .35:.1f}" cy="{by - br * .35:.1f}" r="{br * .28:.1f}" '
                 f'fill="#FFFFFF" opacity=".9"/></g>')
    return ''.join(o)


def _steam(x, y, n=3, cls='', col=GRAY, h=44, gap=22):
    o = []
    for k in range(n):
        sx = x + (k - (n - 1) / 2) * gap
        style = f' style="animation-delay:{-k * .8:.2f}s"' if cls else ''
        c = f' class="{cls}"' if cls else ''
        o.append(f'<path{c}{style} d="M {sx:.1f} {y} q -8 {-h * .34:.0f} 0 {-h * .62:.0f} '
                 f'q 8 {-h * .26:.0f} 0 {-h * .42:.0f}" fill="none" stroke="{col}" '
                 f'stroke-width="2.6" stroke-linecap="round" opacity=".75"/>')
    return ''.join(o)


def _beaker(uid, x, y, w, h, liquid_y, grad, liquid_op=.88, ticks=True, spout=True):
    """真实烧杯：鹰嘴、杯口椭圆、微梯形杯身、厚杯底、刻度、液面与玻璃反光。
    (x, y) 为杯口左端，liquid_y 为液面高度。"""
    bx, bw = x + 8, w - 16
    body = (f'M {x} {y} L {bx} {y + h - 14} Q {bx + 1} {y + h} {bx + 16} {y + h} '
            f'L {bx + bw - 16} {y + h} Q {bx + bw - 1} {y + h} {bx + bw} {y + h - 14} L {x + w} {y}')
    o = [f'<ellipse cx="{x + w / 2 + 4}" cy="{y + h + 8}" rx="{w * .45}" ry="8" fill="#22323B" opacity=".14"/>',
         f'<clipPath id="{uid}"><path d="{body} Z"/></clipPath>',
         f'<path d="{body}" fill="#EAF4F8" fill-opacity=".5" stroke="{GLASS}" stroke-width="2.4"/>',
         f'<g clip-path="url(#{uid})">'
         f'<rect x="{x - 2}" y="{liquid_y}" width="{w + 4}" height="{y + h - liquid_y + 2}" '
         f'fill="url(#{grad})" opacity="{liquid_op}"/>'
         f'<rect x="{x - 2}" y="{y + h - 13}" width="{w + 4}" height="13" fill="#FFFFFF" opacity=".35"/>'
         f'<rect x="{x + 13}" y="{y + 8}" width="11" height="{h - 30}" rx="5.5" fill="#FFFFFF" opacity=".5"/>'
         f'<rect x="{x + w - 24}" y="{y + 14}" width="5" height="{h - 46}" rx="2.5" fill="#FFFFFF" opacity=".32"/></g>',
         f'<ellipse cx="{x + w / 2}" cy="{liquid_y}" rx="{w / 2 - 10}" ry="5.5" fill="#FFFFFF" opacity=".5"/>',
         f'<path d="M {x + 11} {liquid_y + 1} Q {x + w / 2} {liquid_y + 8} {x + w - 11} {liquid_y + 1}" '
         f'fill="none" stroke="#FFFFFF" stroke-width="1.6" opacity=".65"/>',
         f'<ellipse cx="{x + w / 2}" cy="{y}" rx="{w / 2}" ry="6.5" fill="#FFFFFF" fill-opacity=".35" '
         f'stroke="{GLASS}" stroke-width="2.2"/>']
    if spout:  # 鹰嘴
        o.append(f'<path d="M {x + 2} {y - 1} q -11 -3 -13 -11 q 9 1 15 6" fill="#EAF4F8" '
                 f'fill-opacity=".6" stroke="{GLASS}" stroke-width="2"/>')
    if ticks:
        for k in range(4):
            ty = y + h - 34 - k * (h - 70) / 3
            ln = 17 if k % 2 == 0 else 11
            o.append(f'<line x1="{x + w - 14 - ln}" y1="{ty:.1f}" x2="{x + w - 14}" y2="{ty:.1f}" '
                     f'stroke="{GLASS_D}" stroke-width="1.5" opacity=".75"/>')
    return ''.join(o)


def _tube(x, y, w, h, liquid_y, grad, liquid_op=.8):
    """试管：圆底、管口椭圆、液体与反光。(x, y) 为管口左端。"""
    r = w / 2
    body = (f'M {x} {y} L {x} {y + h - r} A {r} {r} 0 0 0 {x + w} {y + h - r} L {x + w} {y}')
    uid = f'tb-{int(x)}-{int(y)}'
    return (f'<ellipse cx="{x + r + 3}" cy="{y + h + 6}" rx="{r * .92:.1f}" ry="6" fill="#22323B" opacity=".13"/>'
            f'<clipPath id="{uid}"><path d="{body} Z"/></clipPath>'
            f'<path d="{body}" fill="#EAF4F8" fill-opacity=".5" stroke="{GLASS}" stroke-width="2.3"/>'
            f'<g clip-path="url(#{uid})"><rect x="{x}" y="{liquid_y}" width="{w}" '
            f'height="{y + h - liquid_y}" fill="url(#{grad})" opacity="{liquid_op}"/>'
            f'<rect x="{x + 7}" y="{y + 8}" width="7" height="{h - 34}" rx="3.5" fill="#FFFFFF" opacity=".5"/></g>'
            f'<ellipse cx="{x + r}" cy="{liquid_y}" rx="{r - 3}" ry="4" fill="#FFFFFF" opacity=".5"/>'
            f'<ellipse cx="{x + r}" cy="{y}" rx="{r}" ry="5" fill="#FFFFFF" fill-opacity=".35" '
            f'stroke="{GLASS}" stroke-width="2.1"/>')


def _thermo(x, y_top, y_bulb, col, level=.62, label=None):
    """温度计：玻璃管、刻度、液柱、感温泡与高光。"""
    h = y_bulb - y_top
    ly = y_bulb - h * level
    o = [f'<rect x="{x - 7}" y="{y_top}" width="14" height="{h}" rx="7" fill="#FFFFFF" '
         f'fill-opacity=".8" stroke="{GLASS}" stroke-width="1.8"/>',
         f'<rect x="{x - 3}" y="{ly:.1f}" width="6" height="{y_bulb - ly + 4:.1f}" rx="3" fill="{col}"/>',
         f'<circle cx="{x}" cy="{y_bulb + 8}" r="11.5" fill="{col}" stroke="{GLASS}" stroke-width="1.8"/>',
         f'<ellipse cx="{x - 4}" cy="{y_bulb + 4}" rx="3.6" ry="2.4" fill="#FFFFFF" opacity=".65"/>',
         f'<rect x="{x - 5}" y="{y_top + 8}" width="3" height="{h - 26}" rx="1.5" fill="#FFFFFF" opacity=".65"/>']
    for k in range(6):
        ty = y_top + 14 + k * (h - 36) / 5
        ln = 9 if k % 2 == 0 else 6
        o.append(f'<line x1="{x + 7}" y1="{ty:.1f}" x2="{x + 7 + ln}" y2="{ty:.1f}" '
                 f'stroke="{GLASS_D}" stroke-width="1.4" opacity=".8"/>')
    if label:
        o.append(txt(x + 24, y_top + 16, label, fs=13, fill=MUT, anchor='start', halo=True))
    return ''.join(o)


def _bench(x, y, w):
    """实验台面：台面 + 前沿 + 投影。"""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="9" rx="3" fill="#C8B294"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="3.5" rx="1.8" fill="#E4D3B4"/>'
            f'<rect x="{x + 6}" y="{y + 9}" width="{w - 12}" height="5" fill="#22323B" opacity=".08"/>')


def _css(prefix, body):
    return ('<style>' + body
            + f'@media (prefers-reduced-motion:reduce){{[class*="{prefix}-"]{{animation:none!important}}}}'
            + '</style>')


# ---------------------------------------------------------------------------
# 2.1 分子间的引力与斥力
# ---------------------------------------------------------------------------
def fig_molforce(w=900, h=520):
    p = 'mf'
    extra = (_ball_grad('mf-mol', '#EFFAF6', '#B9E2D6', '#63AC9C')
             + _lin_grad('mf-lead', '#E3E8EC', '#98A4AC', vertical=False, c3='#C3CCD2')
             + _lin_grad('mf-weight', '#9AA6AE', '#5E6A72', c3='#7E8A92'))
    css = _css(p, (
        '.mf-stage{transform-box:fill-box;transform-origin:center;animation:mf-stage 9s cubic-bezier(.22,1,.36,1) infinite;animation-fill-mode:backwards}'
        '.mf-in-l{animation:mf-in-l 4.6s cubic-bezier(.45,.05,.2,1) infinite}'
        '.mf-in-r{animation:mf-in-r 4.6s cubic-bezier(.45,.05,.2,1) infinite}'
        '.mf-out-l{animation:mf-out-l 4.6s cubic-bezier(.45,.05,.2,1) infinite}'
        '.mf-out-r{animation:mf-out-r 4.6s cubic-bezier(.45,.05,.2,1) infinite}'
        '.mf-eq{animation:mf-eq 3.2s cubic-bezier(.45,.05,.2,1) infinite}'
        '.mf-force{animation:mf-force 4.6s cubic-bezier(.22,1,.36,1) infinite}'
        '.mf-sway{transform-box:view-box;transform-origin:196px 452px;animation:mf-sway 4.8s cubic-bezier(.45,.05,.2,1) infinite alternate}'
        '@keyframes mf-stage{0%{opacity:0;transform:scale(.994)}5%{opacity:1;transform:scale(1.004)}10%,27%{opacity:1;transform:scale(1)}34%,100%{opacity:0;transform:scale(.997)}}'
        '@keyframes mf-in-l{0%,20%{transform:translateX(-5px)}46%{transform:translateX(9px)}56%,80%{transform:translateX(7px)}100%{transform:translateX(-5px)}}'
        '@keyframes mf-in-r{0%,20%{transform:translateX(5px)}46%{transform:translateX(-9px)}56%,80%{transform:translateX(-7px)}100%{transform:translateX(5px)}}'
        '@keyframes mf-out-l{0%,20%{transform:translateX(5px)}46%{transform:translateX(-9px)}56%,80%{transform:translateX(-7px)}100%{transform:translateX(5px)}}'
        '@keyframes mf-out-r{0%,20%{transform:translateX(-5px)}46%{transform:translateX(9px)}56%,80%{transform:translateX(7px)}100%{transform:translateX(-5px)}}'
        '@keyframes mf-eq{0%,100%{transform:translate(-1.8px,.6px)}28%{transform:translate(.8px,-1px)}54%{transform:translate(1.8px,.5px)}80%{transform:translate(-.7px,1.1px)}}'
        '@keyframes mf-force{0%,18%{opacity:.4}42%,78%{opacity:1}100%{opacity:.4}}'
        '@keyframes mf-sway{0%,18%{transform:rotate(-1.3deg)}55%{transform:rotate(.25deg)}82%,100%{transform:rotate(1.3deg)}}'
    ))
    b = [_defs(p, [TEAL, RED, BLUE, GREEN, GRAY], extra), css, _bg(p),
         _header('分子之间同时存在引力和斥力', '同一对分子，距离不同，谁占优势就不同', TEAL)]
    # (中心, 标题, 半距, 主导色, 引力长, 斥力长, 结论, 说明, 间距标注, 部件名)
    panels = [
        (160, '距离较大', 64, GREEN, 56, 24, '引力 &gt; 斥力', '分子相互吸引，靠得更近', '间距 &gt; 平衡距离', '距离较大'),
        (450, '距离很小', 42, RED, 24, 56, '斥力 &gt; 引力', '分子相互排斥，难以再压缩', '间距 &lt; 平衡距离', '距离很小'),
        (740, '平衡距离', 53, BLUE, 40, 40, '引力 = 斥力', '分子保持相对稳定的位置', '间距 = 平衡距离', '平衡距离'),
    ]
    cy, r = 208, 37
    for i, (cx, t1, half, col, la, lr, t2, t3, dist, part) in enumerate(panels):
        x = cx - 142
        b.append(f'<g data-part="{part}">' + _panel(p, x, 72, 284, 312, col))
        b.append(_pill(cx, 100, t1, col, fill='#FFFFFF', fs=15))
        # 引力行（上方，向内）与斥力行（下方，向外）：粗细/长短表示大小
        ay, ry = cy - 58, cy + 58
        b.append(txt(x + 30, ay + 5, '引力', fs=13.5, fill=GREEN, weight=800, halo=True))
        b.append(txt(x + 30, ry + 5, '斥力', fs=13.5, fill=RED, weight=800, halo=True))
        wa = 4.2 if la > lr else (3.0 if la == lr else 1.9)
        wr = 4.2 if lr > la else (3.0 if la == lr else 1.9)
        da = None if la >= lr else '5 4'
        dr = None if lr >= la else '5 4'
        b.append(f'<g class="mf-force" data-part="引力">'
                 + arrow(cx - half - la / 2, ay, cx - half + la / 2, ay, color=GREEN, w=wa, dash=da)
                 + arrow(cx + half + la / 2, ay, cx + half - la / 2, ay, color=GREEN, w=wa, dash=da) + '</g>')
        b.append(f'<g class="mf-force" data-part="斥力">'
                 + arrow(cx - half + lr / 2, ry, cx - half - lr / 2, ry, color=RED, w=wr, dash=dr)
                 + arrow(cx + half - lr / 2, ry, cx + half + lr / 2, ry, color=RED, w=wr, dash=dr) + '</g>')
        for sx in (cx - half, cx + half):  # 力行与分子的对位虚线
            b.append(f'<line x1="{sx}" y1="{ay + 12}" x2="{sx}" y2="{cy - r - 4}" stroke="{GRAY}" '
                     f'stroke-width="1.1" stroke-dasharray="3 4" opacity=".7"/>'
                     f'<line x1="{sx}" y1="{cy + r + 4}" x2="{sx}" y2="{ry - 12}" stroke="{GRAY}" '
                     f'stroke-width="1.1" stroke-dasharray="3 4" opacity=".7"/>')
        move = [('mf-in-l', 'mf-in-r'), ('mf-out-l', 'mf-out-r'), ('mf-eq', 'mf-eq')][i]
        for k, sx in enumerate((cx - half, cx + half)):
            delay = ' style="animation-delay:-1.6s"' if (i == 2 and k == 1) else ''
            b.append(f'<g class="{move[k]}"{delay} data-part="分子">'
                     + _sphere(sx, cy, r, 'mf-mol', TEAL, glow=TEAL, speck=7, seed=k * 1.7 + i)
                     + f'<circle cx="{sx}" cy="{cy}" r="10" fill="{TEAL}" opacity=".3"/>'
                     + f'<circle cx="{sx - 3}" cy="{cy - 3}" r="3.4" fill="#FFFFFF" opacity=".55"/></g>')
        # 中心距标注
        dy = 300
        for sx in (cx - half, cx + half):
            b.append(f'<line x1="{sx}" y1="{ry + 14}" x2="{sx}" y2="{dy + 5}" stroke="{GRAY}" '
                     f'stroke-width="1.1" stroke-dasharray="3 3"/>')
        b.append(arrow(cx, dy, cx - half, dy, color=GRAY, w=1.7))
        b.append(arrow(cx, dy, cx + half, dy, color=GRAY, w=1.7))
        b.append(txt(cx, dy + 23, dist, fs=13, fill=MUT, weight=600))
        b.append(txt(cx, 348, t2, fs=17, fill=col, weight=800))
        b.append(txt(cx, 371, t3, fs=13, fill=MUT))
        b.append(_stage(p, x, 72, 284, 312, col, i * 3))
        b.append('</g>')
    # 底部：铅柱实验（实物装置）+ 结论
    b.append(f'<g data-part="铅柱实验">' + _panel(p, 18, 396, 864, 106, GREEN, fill='#FBFEFC'))
    # 支架
    b.append(f'<rect x="52" y="412" width="288" height="10" rx="4" fill="#8C959C"/>'
             f'<rect x="60" y="412" width="12" height="76" rx="4" fill="#A7B0B8"/>'
             f'<rect x="44" y="486" width="44" height="8" rx="3" fill="#8C959C"/>'
             f'<line x1="196" y1="422" x2="196" y2="430" stroke="#6E787F" stroke-width="4"/>')
    # 上下两铅柱：端面锉平压紧（接触面虚线标出）
    for yy in (430, 452):
        b.append(f'<rect x="162" y="{yy}" width="68" height="22" rx="6" fill="url(#mf-lead)" '
                 f'stroke="#7E8A92" stroke-width="1.5" filter="url(#mf-soft)"/>'
                 f'<ellipse cx="196" cy="{yy + 3}" rx="31" ry="4" fill="#F2F5F7" opacity=".85"/>'
                 f'<rect x="172" y="{yy + 5}" width="8" height="13" rx="4" fill="#FFFFFF" opacity=".5"/>')
    b.append(f'<line x1="158" y1="452" x2="234" y2="452" stroke="{GREEN}" stroke-width="3" stroke-dasharray="7 4"/>')
    b.append(f'<g class="mf-sway" data-part="钩码">'
             f'<path d="M 196 474 v 6 q 0 6 -7 6" fill="none" stroke="#6E787F" stroke-width="2.6"/>'
             f'<path d="M 178 488 h 36 l -6 12 h -24 Z" fill="url(#mf-weight)" stroke="#5E6A72" stroke-width="1.3"/></g>')
    b.append(_callout(230, 452, 262, 440, '端面锉平、压紧', GREEN, anchor='start', part='铅柱接触面'))
    b.append(txt(262, 464, '两铅柱“粘”在一起', fs=13.5, fill=MUT, anchor='start'))
    b.append(txt(262, 488, '下挂重物也拉不开 → 分子间有引力', fs=13.5, fill=GREEN, anchor='start', weight=700))
    b.append(f'<line x1="560" y1="410" x2="560" y2="488" stroke="#DCE8EE" stroke-width="1.6"/></g>')
    b.append(f'<g data-part="结论">'
             + txt(588, 430, '固、液体很难压缩 → 斥力起作用', fs=14.5, fill=RED, anchor='start', weight=700)
             + txt(588, 458, '铅柱压紧能吊重物 → 引力起作用', fs=14.5, fill=GREEN, anchor='start', weight=700)
             + txt(588, 486, '两种力始终同时存在', fs=13.5, fill=MUT, anchor='start') + '</g>')
    return svg(w, h, ''.join(b))


# ---------------------------------------------------------------------------
# 2.3 原子结构模型的建立
# ---------------------------------------------------------------------------
def fig_atomstory(w=900, h=520):
    p = 'as'
    extra = (_ball_grad('as-dalton', '#E2F4EE', '#A9D8CC', '#4E9382')
             + _ball_grad('as-thomson', '#EDF4FC', '#BFD6EE', '#6E9CC6')
             + _ball_grad('as-nucleus', '#F8D3A0', '#E39A3B', '#9C5F10')
             + _ball_grad('as-proton', '#F6C9BC', '#E08A72', '#A93424')
             + _ball_grad('as-neutron', '#EFF2F4', '#B9C2C9', '#75818A')
             + _ball_grad('as-cloud', '#ECE7F9', '#B9AEE0', '#6E5FB4')
             + _lin_grad('as-lead', '#A7B0B8', '#6E787F', c3='#8C959C')
             + _lin_grad('as-gold', '#F2DC96', '#C79A3B', vertical=False))
    css = _css(p, (
        '.as-stage{transform-box:fill-box;transform-origin:center;animation:as-stage 10s cubic-bezier(.22,1,.36,1) infinite;animation-fill-mode:backwards}'
        '.as-orb{animation:as-spin 7s linear infinite}'
        '.as-orb2{animation:as-spin-r 11s linear infinite}'
        '.as-jit{animation:as-jit 3.4s cubic-bezier(.45,.05,.2,1) infinite}'
        '.as-breath{transform-box:fill-box;transform-origin:center;animation:as-breath 4s cubic-bezier(.45,.05,.2,1) infinite alternate}'
        '.as-flow{stroke-dasharray:7 6;animation:as-flow 1.1s linear infinite}'
        '.as-alpha{animation:as-alpha 3.2s cubic-bezier(.45,.05,.2,1) infinite;animation-fill-mode:backwards}'
        '.as-spot{transform-box:fill-box;transform-origin:center;animation:as-spot 3.2s cubic-bezier(.22,1,.36,1) infinite;animation-fill-mode:backwards}'
        '@keyframes as-stage{0%{opacity:0;transform:scale(.994)}4%{opacity:1;transform:scale(1.005)}8%,20%{opacity:1;transform:scale(1)}26%,100%{opacity:0;transform:scale(.997)}}'
        '@keyframes as-spin{to{transform:rotate(360deg)}}'
        '@keyframes as-spin-r{to{transform:rotate(-360deg)}}'
        '@keyframes as-jit{0%,100%{transform:translate(-2.6px,1.6px)}26%{transform:translate(1.4px,-2.4px)}52%{transform:translate(2.8px,.8px)}78%{transform:translate(-.9px,2.6px)}}'
        '@keyframes as-breath{0%,34%{transform:scale(.99)}80%,100%{transform:scale(1.018)}}'
        '@keyframes as-flow{to{stroke-dashoffset:-13}}'
        '@keyframes as-alpha{0%{transform:translateX(0);opacity:0}10%{opacity:1}78%{opacity:1}92%,100%{transform:translateX(286px);opacity:0}}'
        '@keyframes as-spot{0%,72%{opacity:0;transform:scale(.4)}84%{opacity:1;transform:scale(1.5)}100%{opacity:0;transform:scale(.8)}}'
    ))
    b = [_defs(p, [TEAL, BLUE, AMBER, PURPLE, RED, GRAY], extra), css, _bg(p),
         _header('原子模型是怎样一步步改出来的', '新证据出现，旧模型就被修正——模型是对证据的最好解释', AMBER)]
    stages = [
        ('1808 · 道尔顿', '实心球模型', ('原子是不可再分的', '实心球体'), TEAL, '道尔顿实心球模型'),
        ('1897 · 汤姆生', '葡萄干布丁模型', ('正电荷均匀分布，电子', '像葡萄干嵌在其中'), BLUE, '汤姆生葡萄干布丁模型'),
        ('1911 · 卢瑟福', '核式结构模型', ('中心是很小的原子核，', '电子在核外空间运动'), AMBER, '卢瑟福核式结构模型'),
        ('此后 · 不断修正', '电子云与分层排布', ('电子分层排布，模型随', '新证据继续完善'), PURPLE, '电子云与分层排布'),
    ]
    cy, r = 196, 60
    for i, (who, name, note, col, part) in enumerate(stages):
        cx = 120 + i * 220
        x = cx - 102
        b.append(f'<g data-part="{part}">' + _panel(p, x, 72, 204, 288, col))
        b.append(_pill(cx, 98, who, col, fs=13))
        if i == 0:
            b.append('<g class="as-breath" data-part="实心原子">'
                     + _sphere(cx, cy, r, 'as-dalton', TEAL, glow=TEAL, speck=10, seed=1.3) + '</g>')
            # 剖面扇形：示意内部也是实心的
            b.append(f'<path d="M {cx} {cy} L {cx + 42} {cy + 42} A {r} {r} 0 0 1 {cx - 6} {cy + 59} Z" '
                     f'fill="#D9EFE7" stroke="{TEAL}" stroke-width="1.6" opacity=".92"/>'
                     + txt(cx + 12, cy + 44, '实心', fs=13.5, fill='#0E6E7E', weight=800))
        elif i == 1:
            b.append('<g class="as-breath" style="animation-delay:.8s" data-part="正电荷球体">'
                     + _sphere(cx, cy, r, 'as-thomson', BLUE, glow=BLUE, speck=6, seed=2.1) + '</g>')
            for dx, dy in [(-36, -32), (2, -44), (40, -16), (-16, -8), (24, 24), (-40, 26), (-2, 46), (46, 40)]:
                b.append(txt(cx + dx, cy + dy + 5, '+', fs=15, fill=BLUE, weight=800, op=.6))
            for k, (dx, dy) in enumerate([(-26, -22), (20, -30), (32, 8), (-10, 18), (-36, 4), (8, -4)]):
                b.append(f'<g class="as-jit" style="animation-delay:{-k * .38:.2f}s" data-part="电子">'
                         + _electron(cx + dx, cy + dy, 7.5, BLUE) + '</g>')
        elif i == 2:
            b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#FFFCF5" fill-opacity=".75" '
                     f'stroke="{AMBER}" stroke-width="1.7" stroke-dasharray="5 5" data-part="原子范围"/>')
            for ang in (16, 76, 136):
                b.append(f'<ellipse cx="{cx}" cy="{cy}" rx="52" ry="20" fill="none" stroke="{AMBER}" '
                         f'stroke-width="1.3" opacity=".7" transform="rotate({ang} {cx} {cy})"/>')
            nuc = ''.join(_sphere(cx + dx, cy + dy, 8.5, g, s)
                          for dx, dy, g, s in [(-7, -4, 'as-proton', RED), (7, -5, 'as-neutron', GRAY),
                                               (-6, 7, 'as-neutron', GRAY), (8, 6, 'as-proton', RED)])
            b.append(f'<g data-part="原子核">{nuc}</g>')
            els = ''.join(_electron(cx + 52 * math.cos(math.radians(a)),
                                    cy + 20 * math.sin(math.radians(a)) * 2.1, 7, AMBER)
                          for a in (16, 136, 256))
            b.append(f'<g class="as-orb" style="transform-box:view-box;transform-origin:{cx}px {cy}px" '
                     f'data-part="核外电子">{els}</g>')
            b.append(_callout(cx + 12, cy - 12, cx + 58, cy - 66, '原子核', AMBER, part='原子核标注'))
        else:
            b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#as-cloud)" opacity=".4" data-part="电子云"/>')
            for k in range(26):  # 电子云密度点：内密外疏
                a = k * 2.39996
                rr = 14 + 44 * ((k * 37 % 13) / 13)
                b.append(f'<circle cx="{cx + rr * math.cos(a):.1f}" cy="{cy + rr * math.sin(a):.1f}" '
                         f'r="{2.6 - rr / 60:.1f}" fill="{PURPLE}" opacity="{0.55 - rr / 160:.2f}"/>')
            for rr in (25, 43, 57):
                b.append(f'<circle cx="{cx}" cy="{cy}" r="{rr}" fill="none" stroke="{PURPLE}" '
                         f'stroke-width="1.2" stroke-dasharray="4 4" opacity=".65"/>')
            b.append(f'<g data-part="原子核">' + _sphere(cx, cy, 12, 'as-nucleus', AMBER, glow=AMBER) + '</g>')
            inner = ''.join(_electron(cx + 25 * math.cos(math.radians(40 + k * 180)),
                                      cy + 25 * math.sin(math.radians(40 + k * 180)), 6.5, PURPLE)
                            for k in range(2))
            outer = ''.join(_electron(cx + 43 * math.cos(math.radians(k * 45 + 14)),
                                      cy + 43 * math.sin(math.radians(k * 45 + 14)), 6.5, PURPLE)
                            for k in range(8))
            b.append(f'<g class="as-orb" style="transform-box:view-box;transform-origin:{cx}px {cy}px" '
                     f'data-part="内层电子">{inner}</g>')
            b.append(f'<g class="as-orb2" style="transform-box:view-box;transform-origin:{cx}px {cy}px" '
                     f'data-part="外层电子">{outer}</g>')
        b.append(txt(cx, 290, name, fs=16, fill=INK, weight=800))
        b.append(txt(cx, 315, note[0], fs=13, fill=MUT))
        b.append(txt(cx, 337, note[1], fs=13, fill=MUT))
        b.append(_stage(p, x, 72, 204, 288, col, i * 2.5))
        b.append('</g>')
        if i < 3:
            b.append(f'<g data-part="模型演进">' + arrow(cx + 106, cy, cx + 114, cy, color=GRAY, w=3) + '</g>')
    # 底部：α 粒子散射实验装置（铅盒源 → 金箔 → 荧光屏）
    b.append(f'<g data-part="α粒子散射实验">' + _panel(p, 18, 372, 864, 130, AMBER, fill='#FFFCF5'))
    b.append(txt(40, 398, '卢瑟福 α 粒子散射实验', fs=15.5, fill='#6B5327', weight=800, anchor='start'))
    b.append(_bench(40, 478, 470))
    # 放射源铅盒 + 准直孔
    b.append(f'<g data-part="α粒子源"><rect x="56" y="420" width="58" height="58" rx="7" fill="url(#as-lead)" '
             f'stroke="#5E6A72" stroke-width="1.6" filter="url(#as-soft)"/>'
             f'<rect x="65" y="428" width="9" height="42" rx="4.5" fill="#FFFFFF" opacity=".38"/>'
             f'<circle cx="106" cy="449" r="5.5" fill="#2E383F"/>'
             f'<circle cx="85" cy="449" r="12" fill="{RED}" opacity=".22"/>'
             f'<circle cx="85" cy="449" r="6" fill="{RED}"/></g>')
    b.append(txt(85, 496, 'α 粒子源', fs=12.5, fill=MUT))
    # 金箔 + 支架
    b.append(f'<g data-part="金箔"><rect x="262" y="402" width="8" height="66" fill="url(#as-gold)" '
             f'stroke="{AMBER}" stroke-width="1.5"/>'
             f'<path d="M 266 468 v 10 M 248 478 h 36" stroke="#8C959C" stroke-width="3.4" stroke-linecap="round"/></g>')
    b.append(txt(266, 496, '金箔', fs=12.5, fill=AMBER, weight=700))
    # 荧光屏圆弧 + 闪光点
    b.append(f'<g data-part="荧光屏"><path d="M 412 398 A 104 104 0 0 1 412 478" fill="none" '
             f'stroke="{BLUE}" stroke-width="6" stroke-linecap="round" opacity=".8"/>'
             f'<path d="M 412 398 A 104 104 0 0 1 412 478" fill="none" stroke="#FFFFFF" '
             f'stroke-width="2" opacity=".45"/></g>')
    b.append(txt(428, 496, '荧光屏', fs=12.5, fill=BLUE, weight=700, anchor='start'))
    # 绝大多数直穿（轨迹 + 流动虚线 + 粒子）
    for k, dy in enumerate((-20, -7, 6, 19)):
        b.append(f'<path class="as-flow" d="M 114 {449 + dy * .3:.0f} L 404 {449 + dy * 1.5:.0f}" '
                 f'fill="none" stroke="{RED}" stroke-width="1.9" opacity=".75" '
                 f'marker-end="url(#ah-{RED.strip("#")})"/>')
    for k, dy in enumerate((-13, 0, 13)):
        b.append(f'<circle class="as-alpha" style="animation-delay:{k * 1.05:.2f}s" cx="116" '
                 f'cy="{449 + dy}" r="4.6" fill="{RED}" stroke="#FFFFFF" stroke-width="1.2" opacity="0"/>')
        b.append(f'<circle class="as-spot" style="animation-delay:{k * 1.05:.2f}s" cx="410" '
                 f'cy="{449 + dy * 1.5:.0f}" r="5" fill="#FFE9A8" stroke="{AMBER}" stroke-width="1.4" opacity="0"/>')
    # 极少数大角度偏转 / 弹回
    b.append(f'<path class="as-flow" d="M 114 442 L 260 434 L 338 388" fill="none" stroke="{RED}" '
             f'stroke-width="2.2" marker-end="url(#ah-{RED.strip("#")})"/>')
    b.append(f'<path class="as-flow" d="M 114 456 L 260 462 L 182 494" fill="none" stroke="{RED}" '
             f'stroke-width="2.2" marker-end="url(#ah-{RED.strip("#")})"/>')
    b.append(txt(188, 416, '绝大多数直穿', fs=13, fill=RED, weight=800, halo=True))
    b.append(txt(352, 388, '极少数大角度偏转', fs=13, fill=RED, weight=800, halo=True))
    b.append(txt(176, 496, '甚至被弹回', fs=13, fill=RED, weight=800, halo=True))
    b.append(f'<line x1="540" y1="390" x2="540" y2="486" stroke="#EADFC4" stroke-width="1.6"/></g>')
    b.append(f'<g data-part="实验结论">'
             + txt(566, 422, '→ 原子内部大部分是“空的”', fs=15.5, fill='#6B5327', anchor='start', weight=800)
             + txt(566, 450, '正电荷和几乎全部质量集中在体积很小的原子核上', fs=13.5, fill=MUT, anchor='start')
             + txt(566, 476, '电子在核外很大的空间里运动', fs=13.5, fill=MUT, anchor='start') + '</g>')
    return svg(w, h, ''.join(b))


# ---------------------------------------------------------------------------
# 2.3 离子的形成
# ---------------------------------------------------------------------------
def fig_ion(w=900, h=520):
    p = 'ion'
    extra = (_ball_grad('ion-na', '#E3EFF9', '#9CC3E2', '#3E739F')
             + _ball_grad('ion-cl', '#E2F2E8', '#9FD0B2', '#3E8A5E'))
    css = _css(p, (
        '.ion-stage{transform-box:fill-box;transform-origin:center;animation:ion-stage 9s cubic-bezier(.22,1,.36,1) infinite;animation-fill-mode:backwards}'
        '.ion-orb{animation:ion-spin 9s linear infinite}'
        '.ion-orb2{animation:ion-spin-r 13s linear infinite}'
        '.ion-orb3{animation:ion-spin 17s linear infinite}'
        '.ion-leave{animation:ion-leave 4.5s cubic-bezier(.45,.05,.2,1) infinite}'
        '.ion-join{animation:ion-join 4.5s cubic-bezier(.45,.05,.2,1) infinite}'
        '.ion-arrow{animation:ion-arrow 2.2s cubic-bezier(.22,1,.36,1) infinite}'
        '.ion-lat{animation:ion-lat 3.4s cubic-bezier(.45,.05,.2,1) infinite}'
        '.ion-badge{transform-box:fill-box;transform-origin:center;animation:ion-badge 3s cubic-bezier(.34,1.4,.5,1) infinite alternate}'
        '@keyframes ion-stage{0%{opacity:0;transform:scale(.994)}5%{opacity:1;transform:scale(1.004)}10%,40%{opacity:1;transform:scale(1)}47%,100%{opacity:0;transform:scale(.997)}}'
        '@keyframes ion-spin{to{transform:rotate(360deg)}}'
        '@keyframes ion-spin-r{to{transform:rotate(-360deg)}}'
        '@keyframes ion-leave{0%,16%{transform:translate(-30px,16px) scale(.8);opacity:0}30%{opacity:1}52%{transform:translate(0,-18px) scale(1.1)}74%,88%{transform:translate(30px,-4px) scale(1);opacity:1}100%{transform:translate(42px,-2px) scale(.85);opacity:0}}'
        '@keyframes ion-join{0%,16%{transform:translate(-42px,-6px) scale(.8);opacity:0}30%{opacity:1}52%{transform:translate(-2px,-20px) scale(1.1)}74%,88%{transform:translate(30px,12px) scale(1);opacity:1}100%{transform:translate(42px,16px) scale(.85);opacity:0}}'
        '@keyframes ion-arrow{0%,100%{opacity:.4;transform:translateX(-2px)}36%,66%{opacity:1;transform:translateX(3px)}86%{opacity:.55}}'
        '@keyframes ion-lat{0%,100%{transform:translate(-1.5px,1px)}28%{transform:translate(.9px,-1.6px)}54%{transform:translate(1.6px,.8px)}80%{transform:translate(-.8px,1.7px)}}'
        '@keyframes ion-badge{0%,36%{transform:scale(.93)}80%,100%{transform:scale(1.08)}}'
    ))
    b = [_defs(p, [BLUE, GREEN, AMBER, RED, GRAY], extra), css, _bg(p),
         _header('原子得失电子就变成离子', '红圈是最外层电子：钠易失、氯易得，都趋向 8 电子稳定结构', BLUE)]
    orb_cls = ['ion-orb', 'ion-orb2', 'ion-orb3']

    def atom(cx, cy, counts, col, grad, protons, part, highlight=False, badge=''):
        radii = [30, 50, 70][:len(counts)]
        o = [f'<g data-part="{part}">']
        for rr in radii:
            o.append(f'<circle cx="{cx}" cy="{cy}" r="{rr}" fill="none" stroke="{col}" '
                     f'stroke-width="1.4" stroke-dasharray="4 4" opacity=".6"/>')
        if highlight:
            o.append(f'<circle cx="{cx}" cy="{cy}" r="{radii[-1] + 9}" fill="none" stroke="{RED}" '
                     f'stroke-width="2.2" stroke-dasharray="7 5" opacity=".9" data-part="最外层电子层"/>')
        o.append(f'<g data-part="原子核">' + _sphere(cx, cy, 22, grad, col, glow=col, speck=5, seed=cx / 90)
                 + txt(cx, cy + 5, f'+{protons}', fs=14.5, fill='#12303F', weight=800) + '</g>')
        for ring, n in enumerate(counts):
            rr = radii[ring]
            shell = []
            for k in range(n):
                a = -math.pi / 2 + 2 * math.pi * k / n + ring * 0.42
                ex, ey = cx + rr * math.cos(a), cy + rr * math.sin(a)
                if highlight and ring == len(counts) - 1:
                    shell.append(f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="12.5" fill="none" '
                                 f'stroke="{RED}" stroke-width="2.2"/>')
                shell.append(_electron(ex, ey, 7.5, col))
            o.append(f'<g class="{orb_cls[ring]}" style="transform-box:view-box;'
                     f'transform-origin:{cx}px {cy}px" data-part="第{ring + 1}电子层">' + ''.join(shell) + '</g>')
        if badge:
            bx, by = cx + 58, cy - 58
            o.append(f'<g class="ion-badge" data-part="离子电荷"><circle cx="{bx}" cy="{by}" r="16" '
                     f'fill="{col}" stroke="#FFFFFF" stroke-width="2.4" filter="url(#ion-soft)"/>'
                     + txt(bx, by + 6.5, badge, fs=18, fill='#FFFFFF', weight=800) + '</g>')
        o.append('</g>')
        return ''.join(o)

    cy = 202
    b.append(f'<g data-part="钠失去电子">' + _panel(p, 18, 72, 424, 300, BLUE))
    b.append(_pill(118, 98, '最外层 1 个电子', RED, fs=12.5))
    b.append(atom(118, cy, [2, 8, 1], BLUE, 'ion-na', 11, '钠原子', highlight=True))
    b.append(txt(118, 306, '钠原子 Na', fs=15.5, fill=INK, weight=800))
    b.append(txt(118, 330, '质子 11 · 电子 11（2,8,1）', fs=13, fill=MUT))
    b.append(f'<g class="ion-arrow" data-part="失去电子箭头">'
             + arrow(204, cy, 246, cy, color=RED, w=3.2) + '</g>')
    b.append(f'<g class="ion-leave" data-part="失去的电子">' + _electron(225, cy - 34, 8, RED) + '</g>')
    b.append(txt(225, cy - 62, '失去 1 个电子', fs=13.5, fill=RED, weight=800, halo=True))
    b.append(atom(336, cy, [2, 8], BLUE, 'ion-na', 11, '钠离子', badge='+'))
    b.append(_rich(336, 306, [('钠离子 Na', 0, 15.5), ('+', -7, 13), ('（阳离子）', 0, 15.5)],
                   fill=BLUE, weight=800))
    b.append(txt(336, 330, '质子 11 · 电子 10（2,8）', fs=13, fill=MUT))
    b.append(txt(336, 98, '8 电子稳定结构', fs=13, fill=BLUE, weight=700))
    b.append(_stage(p, 18, 72, 424, 300, BLUE, 0))
    b.append('</g>')
    b.append(f'<g data-part="氯得到电子">' + _panel(p, 458, 72, 424, 300, GREEN))
    b.append(_pill(558, 98, '最外层 7 个电子', RED, fs=12.5))
    b.append(atom(558, cy, [2, 8, 7], GREEN, 'ion-cl', 17, '氯原子', highlight=True))
    b.append(txt(558, 306, '氯原子 Cl', fs=15.5, fill=INK, weight=800))
    b.append(txt(558, 330, '质子 17 · 电子 17（2,8,7）', fs=13, fill=MUT))
    b.append(f'<g class="ion-arrow" data-part="得到电子箭头">'
             + arrow(644, cy, 686, cy, color=GREEN, w=3.2) + '</g>')
    b.append(f'<g class="ion-join" data-part="得到的电子">' + _electron(665, cy - 34, 8, GREEN) + '</g>')
    b.append(txt(665, cy - 62, '得到 1 个电子', fs=13.5, fill=GREEN, weight=800, halo=True))
    b.append(atom(776, cy, [2, 8, 8], GREEN, 'ion-cl', 17, '氯离子', badge='−'))
    b.append(_rich(776, 306, [('氯离子 Cl', 0, 15.5), ('−', -7, 13), ('（阴离子）', 0, 15.5)],
                   fill=GREEN, weight=800))
    b.append(txt(776, 330, '质子 17 · 电子 18（2,8,8）', fs=13, fill=MUT))
    b.append(txt(776, 98, '8 电子稳定结构', fs=13, fill=GREEN, weight=700))
    b.append(_stage(p, 458, 72, 424, 300, GREEN, 4.5))
    b.append('</g>')
    # 底部：氯化钠晶格（前后两层交错，表现三维堆积）+ 结论
    b.append(f'<g data-part="氯化钠晶体">' + _panel(p, 18, 384, 864, 118, AMBER, fill='#FFFCF5'))
    # 后层（小而淡，错位）
    for row in range(2):
        for k in range(5):
            gx, gy = 78 + k * 44, 410 + row * 38
            is_na = (k + row) % 2 == 1
            b.append(f'<g opacity=".38">' + _sphere(gx, gy, 15, 'ion-na' if is_na else 'ion-cl',
                                                   BLUE if is_na else GREEN) + '</g>')
    # 前层 + 键连线
    pts = []
    for row in range(2):
        for k in range(5):
            gx, gy = 62 + k * 44, 420 + row * 38
            pts.append((gx, gy, (k + row) % 2 == 0))
    for gx, gy, _ in pts:
        for hx, hy, _ in pts:
            if (hx - gx, hy - gy) in ((44, 0), (0, 38)):
                b.append(f'<line x1="{gx}" y1="{gy}" x2="{hx}" y2="{hy}" stroke="{GRAY}" '
                         f'stroke-width="2" opacity=".45"/>')
    for idx, (gx, gy, is_na) in enumerate(pts):
        b.append(f'<g class="ion-lat" style="animation-delay:{-idx * .31:.2f}s" '
                 f'data-part="{"钠离子" if is_na else "氯离子"}">'
                 + _sphere(gx, gy, 19 if is_na else 21, 'ion-na' if is_na else 'ion-cl',
                           BLUE if is_na else GREEN, glow=BLUE if is_na else GREEN)
                 + _rich(gx, gy + 5, [('Na' if is_na else 'Cl', 0, 12.5),
                                      ('+' if is_na else '−', -6, 12.5)], fill='#12303F', weight=800)
                 + '</g>')
    b.append(_rich(160, 496, [('氯化钠晶体中 Na', 0, 12.5), ('+', -6, 12), (' 与 Cl', 0, 12.5),
                              ('−', -6, 12), (' 交替排列（1∶1）', 0, 12.5)], fill=MUT))
    b.append(f'<line x1="316" y1="398" x2="316" y2="488" stroke="#EADFC4" stroke-width="1.6"/></g>')
    b.append(f'<g data-part="结论">'
             + txt(342, 420, '带相反电荷的离子靠静电作用结合，整块晶体不显电性', fs=14.5,
                   fill='#6B5327', anchor='start', weight=800)
             + txt(342, 448, '离子＝带电的原子或原子团；失电子→阳离子，得电子→阴离子', fs=13.5,
                   fill=MUT, anchor='start') + '</g>')
    ions = [('Na', '+', BLUE), ('Mg', '2+', BLUE), ('Al', '3+', BLUE),
            ('Cl', '−', GREEN), ('O', '2−', GREEN), ('SO4', '2−', GREEN), ('CO3', '2−', GREEN)]
    ix = 342
    b.append('<g data-part="常见离子">' + txt(ix, 478, '常见离子', fs=13, fill=FAINT, anchor='start', weight=700))
    ix += 66
    for sym, chg, col in ions:
        label = sym + chg
        wdt = _tw(label, 13) + 18
        b.append(f'<rect x="{ix}" y="462" width="{wdt:.0f}" height="26" rx="13" fill="#FFFFFF" '
                 f'stroke="{col}" stroke-width="1.3"/>'
                 + txt(ix + wdt / 2, 479.5, label, fs=13, fill=col, weight=700))
        ix += wdt + 8
    b.append('</g>')
    return svg(w, h, ''.join(b))


# ---------------------------------------------------------------------------
# 2.4 同位素
# ---------------------------------------------------------------------------
def fig_isotope(w=900, h=520):
    p = 'iso'
    extra = (_ball_grad('iso-p', '#F8D2C6', '#E08A72', '#A93424')
             + _ball_grad('iso-n', '#EFF2F4', '#B9C2C9', '#6E7B85')
             + _ball_grad('iso-cloud', '#EAF1FA', '#C4D9EE', '#7FA8CF'))
    css = _css(p, (
        '.iso-stage{transform-box:fill-box;transform-origin:center;animation:iso-stage 9s cubic-bezier(.22,1,.36,1) infinite;animation-fill-mode:backwards}'
        '.iso-orb{animation:iso-spin 6.5s linear infinite}'
        '.iso-orb2{animation:iso-spin 8.5s linear infinite}'
        '.iso-orb3{animation:iso-spin 11s linear infinite}'
        '.iso-nuc{transform-box:fill-box;transform-origin:center;animation:iso-nuc 3.6s cubic-bezier(.45,.05,.2,1) infinite alternate}'
        '@keyframes iso-stage{0%{opacity:0;transform:scale(.994)}5%{opacity:1;transform:scale(1.004)}10%,27%{opacity:1;transform:scale(1)}34%,100%{opacity:0;transform:scale(.997)}}'
        '@keyframes iso-spin{to{transform:rotate(360deg)}}'
        '@keyframes iso-nuc{0%,32%{transform:scale(.985)}80%,100%{transform:scale(1.028)}}'
    ))
    b = [_defs(p, [BLUE, AMBER, RED, TEAL, GRAY], extra), css, _bg(p),
         _header('同位素：质子数相同，中子数不同', '氢的三种同位素——同属氢元素，相对原子质量不同', BLUE)]
    data = [('氕', '¹H', 0, '≈ 1', ''), ('氘', '²H', 1, '≈ 2', '重氢'),
            ('氚', '³H', 2, '≈ 3', '有放射性')]
    orb_cls = ['iso-orb', 'iso-orb2', 'iso-orb3']
    cy = 214
    for i, (name, sym, n, mass, tag) in enumerate(data):
        cx = 160 + i * 290
        x = cx - 142
        b.append(f'<g data-part="{name}原子">' + _panel(p, x, 72, 284, 312, BLUE))
        b.append(txt(cx - 34, 112, f'{name}　{sym}', fs=23, fill=BLUE, weight=800))
        if tag:
            b.append(_pill(cx + 82, 104, tag, AMBER, fill='#FDF1E4', fs=12.5, part='特性标签'))
        # 电子云 + 轨道
        b.append(f'<circle cx="{cx}" cy="{cy}" r="72" fill="url(#iso-cloud)" opacity=".38" data-part="电子云"/>')
        for k in range(20):
            a = k * 2.39996 + i
            rr = 30 + 38 * ((k * 29 % 11) / 11)
            b.append(f'<circle cx="{cx + rr * math.cos(a):.1f}" cy="{cy + rr * math.sin(a):.1f}" '
                     f'r="2" fill="{BLUE}" opacity="{0.5 - rr / 220:.2f}"/>')
        b.append(f'<circle cx="{cx}" cy="{cy}" r="72" fill="none" stroke="{BLUE}" stroke-width="1.5" '
                 f'stroke-dasharray="5 5" opacity=".8"/>')
        # 原子核：质子/中子紧密堆积
        if n == 0:
            parts = [(0, 0, True)]
        elif n == 1:
            parts = [(-19, 0, True), (19, 0, False)]
        else:
            parts = [(0, -18, True), (-19, 15, False), (19, 15, False)]
        nuc = []
        for dx, dy, is_p in parts:
            nuc.append(f'<g data-part="{"质子" if is_p else "中子"}">'
                       + _sphere(cx + dx, cy + dy, 20, 'iso-p' if is_p else 'iso-n',
                                 RED if is_p else GRAY, glow=RED if is_p else GRAY, speck=4, seed=dx)
                       + (txt(cx + dx, cy + dy + 6, '+', fs=16, fill='#FFFFFF', weight=800) if is_p else '')
                       + '</g>')
        b.append(f'<g class="iso-nuc" style="animation-delay:{i * .6}s" data-part="原子核">'
                 + ''.join(nuc) + '</g>')
        # 核标注引线（左右分开，不压轨道字）
        px, py = cx + parts[0][0], cy + parts[0][1]
        b.append(_callout(px - 14, py - 12, x + 44, 150, '质子', RED, part='质子标注'))
        if n:
            nx, ny = cx + parts[1][0], cy + parts[1][1]
            b.append(_callout(nx + 14, ny + 10, x + 240, 286, '中子', '#5E6A72', part='中子标注'))
        else:
            b.append(_callout(cx + 16, cy + 8, x + 240, 286, '无中子', FAINT, part='中子标注'))
        a = math.radians(-38)
        b.append(f'<g class="{orb_cls[i]}" style="transform-box:view-box;transform-origin:{cx}px {cy}px" '
                 f'data-part="核外电子">'
                 + _electron(cx + 72 * math.cos(a), cy + 72 * math.sin(a), 8.5, BLUE) + '</g>')
        # 计数表
        ty = 318
        for j, (lab, val, col) in enumerate([('质子', '1', RED), ('中子', str(n), '#5E6A72'),
                                             ('电子', '1', BLUE)]):
            tx = cx - 84 + j * 84
            b.append(f'<rect x="{tx - 36}" y="{ty}" width="72" height="30" rx="9" fill="#F4F9FA" '
                     f'stroke="{LINE}"/>'
                     + txt(tx - 14, ty + 20, lab, fs=13, fill=MUT, weight=600)
                     + txt(tx + 18, ty + 21, val, fs=16, fill=col, weight=800))
        b.append(txt(cx, 372, f'相对原子质量 {mass}（左上标＝质子数＋中子数）', fs=12.5, fill=MUT))
        b.append(_stage(p, x, 72, 284, 312, BLUE, i * 3))
        b.append('</g>')
    # 底部：图例 + 定义 + 加权平均
    b.append(f'<g data-part="图例与定义">' + _panel(p, 18, 396, 864, 106, TEAL, fill='#F4FAFC'))
    lx = 52
    for grad, stroke, label, part in [('iso-p', RED, '质子（带正电）', '质子图例'),
                                      ('iso-n', GRAY, '中子（不带电）', '中子图例')]:
        b.append(f'<g data-part="{part}">' + _sphere(lx, 428, 14, grad, stroke)
                 + txt(lx + 24, 433, label, fs=13.5, fill=MUT, anchor='start') + '</g>')
        lx += 178
    b.append(f'<g data-part="电子图例">' + _electron(lx, 428, 8.5, BLUE)
             + txt(lx + 22, 433, '电子（带负电）', fs=13.5, fill=MUT, anchor='start') + '</g>')
    b.append(txt(52, 476, '同位素属于同一种元素，化学性质几乎相同', fs=14, fill='#0E6E7E',
                 anchor='start', weight=700))
    b.append(f'<line x1="560" y1="410" x2="560" y2="488" stroke="#CFE0E4" stroke-width="1.6"/>'
             f'<g data-part="相对原子质量">'
             + txt(586, 430, '相对原子质量是各同位素的加权平均值', fs=14, fill=INK, anchor='start', weight=700)
             + txt(586, 458, '所以常带小数，如氯为 35.45', fs=13.5, fill=MUT, anchor='start')
             + txt(586, 484, '应用：医学诊断、碳-14 考古测年', fs=13, fill=FAINT, anchor='start')
             + '</g></g>')
    return svg(w, h, ''.join(b))


# ---------------------------------------------------------------------------
# 2.4 元素分布与周期表
# ---------------------------------------------------------------------------
def fig_elements(w=900, h=520):
    p = 'el'
    extra = (_lin_grad('el-blue', '#7FB0D8', '#2A6BA8', vertical=False)
             + _lin_grad('el-green', '#6FBE96', '#2C8355', vertical=False)
             + _lin_grad('el-amber', '#E8B45C', '#B97213', vertical=False)
             + _lin_grad('el-red', '#D97B6A', '#B23A2C', vertical=False)
             + _lin_grad('el-purple', '#9A8FD0', '#5B4F9E', vertical=False)
             + _lin_grad('el-gray', '#B9C6CD', '#8FA3AD', vertical=False))
    css = _css(p, (
        '.el-bar{transform-box:fill-box;transform-origin:0 50%;animation:el-bar 6s cubic-bezier(.22,1,.36,1) infinite;animation-fill-mode:backwards}'
        '.el-seg{animation:el-seg 6s cubic-bezier(.22,1,.36,1) infinite;animation-fill-mode:backwards}'
        '.el-cell{animation:el-cell 10s cubic-bezier(.22,1,.36,1) infinite;animation-fill-mode:backwards}'
        '@keyframes el-bar{0%{transform:scaleX(.05);opacity:.5}34%{transform:scaleX(1.015);opacity:1}42%,86%{transform:scaleX(1);opacity:1}100%{transform:scaleX(.05);opacity:.5}}'
        '@keyframes el-seg{0%,8%{opacity:.15}30%,86%{opacity:1}100%{opacity:.15}}'
        '@keyframes el-cell{0%{opacity:0}2.5%,7%{opacity:.95}11%,100%{opacity:0}}'
    ))
    b = [_defs(p, [BLUE, GREEN, AMBER, PURPLE, RED, GRAY], extra), css, _bg(p),
         _header('元素在哪里，周期表怎么读', '分布很不均匀；按原子序数排列，横行是周期、纵列是族', BLUE)]
    # 左：地壳含量条形图
    b.append(f'<g data-part="地壳元素含量">' + _panel(p, 18, 72, 348, 430, LINE))
    b.append(txt(38, 104, '地壳中主要元素的含量', fs=15.5, fill=INK, weight=800, anchor='start'))
    b.append(txt(38, 126, '质量分数', fs=12.5, fill=FAINT, anchor='start'))
    bars = [('氧 O', 48.60, 'el-blue', BLUE), ('硅 Si', 26.30, 'el-green', GREEN),
            ('铝 Al', 7.73, 'el-amber', AMBER), ('铁 Fe', 4.75, 'el-red', RED),
            ('钙 Ca', 3.45, 'el-purple', PURPLE)]
    bx, bw_max = 104, 188
    for gv in (0, 25, 50):  # 网格线
        gx = bx + bw_max * gv / 50
        b.append(f'<line x1="{gx:.0f}" y1="140" x2="{gx:.0f}" y2="376" stroke="#E6EEF2" stroke-width="1.2"/>'
                 + txt(gx, 394, f'{gv}%', fs=11.5, fill=FAINT))
    y = 144
    for i, (name, v, grad, col) in enumerate(bars):
        b.append(txt(38, y + 19, name, fs=13.5, fill=MUT, anchor='start', weight=700))
        b.append(f'<rect x="{bx}" y="{y}" width="{bw_max}" height="25" rx="8" fill="#EEF5F8"/>')
        bw = bw_max * v / 50
        b.append(f'<g class="el-bar" style="animation-delay:{i * .42:.2f}s" data-part="{name}含量">'
                 f'<rect x="{bx}" y="{y}" width="{bw:.1f}" height="25" rx="8" fill="url(#{grad})"/>'
                 f'<rect x="{bx + 4}" y="{y + 3.5}" width="{max(bw - 8, 0):.1f}" height="7" rx="3.5" '
                 f'fill="#FFFFFF" opacity=".38"/></g>')
        b.append(txt(bx + bw + 8, y + 18, f'{v:.2f}%', fs=13, fill=col, anchor='start', weight=800))
        y += 40
    b.append(txt(38, y + 19, '其他合计', fs=13.5, fill=MUT, anchor='start', weight=700))
    b.append(f'<rect x="{bx}" y="{y}" width="{bw_max}" height="25" rx="8" fill="#EEF5F8"/>')
    bw = bw_max * 9.17 / 50
    b.append(f'<g class="el-bar" style="animation-delay:2.1s" data-part="其他元素含量">'
             f'<rect x="{bx}" y="{y}" width="{bw:.1f}" height="25" rx="8" fill="url(#el-gray)" '
             f'stroke="#7E8A92" stroke-dasharray="4 3"/></g>')
    b.append(txt(bx + bw + 8, y + 18, '9.17%', fs=13, fill=MUT, anchor='start', weight=800))
    b.append(txt(38, 420, '含量最多的元素是氧，最多的金属是铝', fs=13.5, fill=BLUE,
                 anchor='start', weight=700))
    # 人体元素堆积条
    b.append(f'<g data-part="人体元素含量">'
             + txt(38, 452, '人体中含量前三：氧 65% · 碳 18% · 氢 10%', fs=13.5, fill=INK,
                   anchor='start', weight=700))
    segs = [(65, 'el-blue', '氧 65%'), (18, 'el-green', '碳 18%'),
            (10, 'el-amber', '氢 10%'), (7, 'el-gray', '其他')]
    sx = 38
    for i, (v, grad, label) in enumerate(segs):
        sw = 308 * v / 100
        b.append(f'<g class="el-seg" style="animation-delay:{i * .5:.2f}s" data-part="{label}">'
                 f'<rect x="{sx:.1f}" y="462" width="{sw - 3:.1f}" height="28" rx="7" fill="url(#{grad})"/>'
                 f'<rect x="{sx + 3:.1f}" y="465" width="{max(sw - 9, 0):.1f}" height="7" rx="3.5" '
                 f'fill="#FFFFFF" opacity=".35"/>'
                 + (txt(sx + sw / 2, 481, label, fs=12.5, fill='#FFFFFF', weight=800) if sw > 44 else '')
                 + '</g>')
        sx += sw
    b.append('</g></g>')
    # 右：短式周期表（前 20 号）
    b.append(f'<g data-part="元素周期表">' + _panel(p, 382, 72, 500, 430, LINE))
    b.append(txt(404, 104, '元素周期表（前 20 号节选）', fs=15.5, fill=INK, weight=800, anchor='start'))
    b.append(txt(404, 126, '左上角数字＝原子序数（＝质子数）', fs=12.5, fill=FAINT, anchor='start'))
    style = {'M': (BLUE, '#E7F0F9'), 'N': (GREEN, '#E3F2EA'),
             'S': (AMBER, '#FCF1DC'), 'G': (PURPLE, '#EFEBF9')}
    rows = [
        [('H', 1, 'N', '氢'), None, None, None, None, None, None, ('He', 2, 'G', '氦')],
        [('Li', 3, 'M', '锂'), ('Be', 4, 'M', '铍'), ('B', 5, 'S', '硼'), ('C', 6, 'N', '碳'),
         ('N', 7, 'N', '氮'), ('O', 8, 'N', '氧'), ('F', 9, 'N', '氟'), ('Ne', 10, 'G', '氖')],
        [('Na', 11, 'M', '钠'), ('Mg', 12, 'M', '镁'), ('Al', 13, 'M', '铝'), ('Si', 14, 'S', '硅'),
         ('P', 15, 'N', '磷'), ('S', 16, 'N', '硫'), ('Cl', 17, 'N', '氯'), ('Ar', 18, 'G', '氩')],
        [('K', 19, 'M', '钾'), ('Ca', 20, 'M', '钙'), None, None, None, None, None, None],
    ]
    ox, oy, cw, ch = 426, 152, 54, 62
    b.append(txt(ox - 14, oy - 12, '周期', fs=12, fill=FAINT, weight=700))
    for i, hd in enumerate(['ⅠA', 'ⅡA', 'ⅢA', 'ⅣA', 'ⅤA', 'ⅥA', 'ⅦA', '0 族']):
        b.append(txt(ox + i * cw + (cw - 5) / 2, oy - 12, hd, fs=12.5, fill=FAINT, weight=800))
    for r, row in enumerate(rows):
        b.append(txt(ox - 14, oy + r * ch + 34, str(r + 1), fs=13, fill=FAINT, weight=800))
        for c, cell in enumerate(row):
            x, yy = ox + c * cw, oy + r * ch
            if cell:
                sym, num, kind, cname = cell
                col, fill = style[kind]
                b.append(f'<g data-part="{cname}元素">'
                         f'<rect x="{x}" y="{yy}" width="{cw - 5}" height="{ch - 5}" rx="9" fill="{fill}" '
                         f'stroke="{col}" stroke-width="1.5"/>'
                         f'<rect x="{x + 3}" y="{yy + 3}" width="{cw - 11}" height="9" rx="4.5" '
                         f'fill="#FFFFFF" opacity=".55"/>'
                         f'<rect class="el-cell" style="animation-delay:{(num - 1) * .5:.2f}s" x="{x}" y="{yy}" '
                         f'width="{cw - 5}" height="{ch - 5}" rx="9" fill="none" stroke="{col}" '
                         f'stroke-width="3.4" opacity="0"/>'
                         + txt(x + 7, yy + 17, str(num), fs=12, fill=MUT, anchor='start', weight=700)
                         + txt(x + (cw - 5) / 2, yy + 40, sym, fs=20, fill=col, weight=800)
                         + txt(x + (cw - 5) / 2, yy + 53, cname, fs=11.5, fill=MUT, weight=600) + '</g>')
            else:
                b.append(f'<rect x="{x}" y="{yy}" width="{cw - 5}" height="{ch - 5}" rx="9" '
                         f'fill="#F7FAFB" stroke="#E6EDF0" stroke-dasharray="4 4"/>')
    ly = oy + 4 * ch + 30
    lx = 404
    for kind, label in [('M', '金属'), ('N', '非金属'), ('S', '类金属'), ('G', '稀有气体')]:
        col, fill = style[kind]
        b.append(f'<g data-part="{label}图例"><rect x="{lx}" y="{ly - 15}" width="19" height="19" rx="5" '
                 f'fill="{fill}" stroke="{col}" stroke-width="1.5"/>'
                 + txt(lx + 27, ly, label, fs=13.5, fill=MUT, anchor='start', weight=600) + '</g>')
        lx += 122
    b.append(f'<g data-part="读表方法">'
             + txt(632, ly + 34, '氢是非金属，硼、硅是类金属', fs=13, fill=FAINT)
             + txt(632, ly + 58, '横行＝周期（电子层数相同）· 纵列＝族（最外层电子数相同）',
                   fs=13.5, fill=MUT, weight=600) + '</g></g>')
    return svg(w, h, ''.join(b))


# ---------------------------------------------------------------------------
# 3.2 热量与热传递
# ---------------------------------------------------------------------------
def fig_heat(w=900, h=520):
    p = 'ht'
    extra = (_lin_grad('ht-hot', '#F8D9AE', '#E8833B', c3='#F2B26B')
             + _lin_grad('ht-cold', '#D9EDF8', '#6FAED4', c3='#A9CFE8'))
    css = _css(p, (
        '.ht-flow{animation:ht-flow 2.2s cubic-bezier(.22,1,.36,1) infinite}'
        '.ht-conv{stroke-dasharray:6 6;animation:ht-conv 1s linear infinite}'
        '.ht-conv-r{stroke-dasharray:6 6;animation:ht-conv-r 1.4s linear infinite}'
        '.ht-curve{stroke-dasharray:620;animation:ht-draw 10s cubic-bezier(.45,.05,.2,1) infinite}'
        '.ht-pt{transform-box:fill-box;transform-origin:center;animation:ht-pt 10s cubic-bezier(.34,1.4,.5,1) infinite;animation-fill-mode:backwards}'
        '.ht-eq{animation:ht-eq 10s cubic-bezier(.22,1,.36,1) infinite}'
        '.ht-rise{animation:ht-rise 2.8s cubic-bezier(.45,.05,.2,1) infinite}'
        '.ht-steam{animation:ht-steam 3s cubic-bezier(.45,.05,.2,1) infinite}'
        '@keyframes ht-flow{0%,100%{opacity:.35}36%,68%{opacity:1}88%{opacity:.55}}'
        '@keyframes ht-conv{to{stroke-dashoffset:-12}}'
        '@keyframes ht-conv-r{to{stroke-dashoffset:12}}'
        '@keyframes ht-draw{0%,8%{stroke-dashoffset:620}54%,88%{stroke-dashoffset:0}100%{stroke-dashoffset:620}}'
        '@keyframes ht-pt{0%,10%{opacity:0;transform:scale(.4)}24%{opacity:1;transform:scale(1.4)}32%,88%{opacity:1;transform:scale(1)}100%{opacity:0;transform:scale(.6)}}'
        '@keyframes ht-eq{0%,46%{opacity:0}62%,88%{opacity:1}100%{opacity:0}}'
        '@keyframes ht-rise{0%{transform:translate(0,0) scale(.7);opacity:0}22%{opacity:.95}58%{transform:translate(3px,-36px) scale(1)}100%{transform:translate(-2px,-70px) scale(1.2);opacity:0}}'
        '@keyframes ht-steam{0%{transform:translate(0,9px);opacity:.15}38%{opacity:.95}70%{transform:translate(3px,-7px)}100%{transform:translate(-2px,-16px);opacity:.12}}'
    ))
    b = [_defs(p, [RED, BLUE, AMBER, GREEN, GRAY], extra), css, _bg(p),
         _header('热量：吸热放热有多少', '热从高温物体传向低温物体，直到温度相同——热平衡', RED)]
    # 左：嵌套烧杯实验装置
    b.append(f'<g data-part="热传递实验装置">' + _panel(p, 18, 72, 424, 330, LINE))
    b.append(txt(38, 104, '热水与冷水的热传递实验', fs=15.5, fill=INK, weight=800, anchor='start'))
    b.append(_bench(44, 374, 372))
    b.append(f'<g data-part="冷水大烧杯">' + _beaker('ht-big', 76, 176, 268, 198, 238, 'ht-cold') + '</g>')
    b.append(f'<g data-part="热水小烧杯">' + _beaker('ht-small', 146, 150, 140, 176, 196, 'ht-hot') + '</g>')
    b.append(_bubbles(216, 214, 308, 10, seed=3, spread=46))
    b.append(_bubbles(104, 262, 352, 5, seed=7, spread=16))
    b.append(_bubbles(322, 262, 352, 5, seed=11, spread=16))
    b.append(f'<g data-part="热水温度计">' + _thermo(216, 96, 252, RED, level=.8) + '</g>')
    b.append(f'<g data-part="冷水温度计">' + _thermo(112, 126, 306, BLUE, level=.3) + '</g>')
    b.append(_steam(252, 140, n=3, cls='ht-steam', col='#C98A5A', h=36, gap=20))
    # 对流环流：热水中心上升、贴壁下降；冷水贴小杯壁上升、外侧下降
    b.append(f'<path class="ht-conv" d="M 216 306 q -40 -8 -44 -52 q -3 -34 22 -50" fill="none" '
             f'stroke="{RED}" stroke-width="2.3" opacity=".65" marker-end="url(#ah-{RED.strip("#")})" '
             f'data-part="热水对流"/>')
    b.append(f'<path class="ht-conv" d="M 216 306 q 40 -8 44 -52 q 3 -34 -22 -50" fill="none" '
             f'stroke="{RED}" stroke-width="2.3" opacity=".65" marker-end="url(#ah-{RED.strip("#")})"/>')
    b.append(f'<path class="ht-conv-r" d="M 132 352 q -34 -40 -22 -88" fill="none" '
             f'stroke="{BLUE}" stroke-width="2.3" opacity=".6" marker-end="url(#ah-{BLUE.strip("#")})" '
             f'data-part="冷水对流"/>')
    b.append(f'<path class="ht-conv-r" d="M 300 352 q 34 -40 22 -88" fill="none" '
             f'stroke="{BLUE}" stroke-width="2.3" opacity=".6" marker-end="url(#ah-{BLUE.strip("#")})"/>')
    # 热经杯壁传导（向外箭头）
    b.append(f'<g class="ht-flow" data-part="热量传递方向">'
             + arrow(150, 272, 102, 272, color=RED, w=3.2)
             + arrow(282, 272, 330, 272, color=RED, w=3.2) + '</g>')
    for k, dx in enumerate((-32, -8, 18, 42)):
        b.append(f'<circle class="ht-rise" style="animation-delay:{k * .66:.2f}s" cx="{216 + dx}" '
                 f'cy="304" r="{3.8 + k % 2}" fill="#E8833B" opacity="0" data-part="热微粒"/>')
    b.append(_callout(282, 206, 352, 150, '热水放热', RED, part='热水标注'))
    b.append(_callout(92, 330, 58, 396, '冷水吸热', BLUE, anchor='start', part='冷水标注'))
    b.append(txt(268, 396, '小烧杯浸在大烧杯中，每 1 min 记录一次温度', fs=12.5, fill=FAINT))
    b.append('</g>')
    # 右：温度—时间曲线
    b.append(f'<g data-part="温度时间曲线">' + _panel(p, 458, 72, 424, 330, LINE))
    b.append(txt(478, 104, '温度随时间的变化', fs=15.5, fill=INK, weight=800, anchor='start'))
    ox, oy, x2, y2 = 528, 338, 844, 140
    for t in (20, 40, 60, 80):
        gy = oy - (t - 10) / 80 * (oy - y2)
        b.append(f'<line x1="{ox}" y1="{gy:.1f}" x2="{x2}" y2="{gy:.1f}" stroke="#E6EEF2" stroke-width="1.2"/>'
                 + txt(ox - 10, gy + 5, str(t), fs=12.5, fill=FAINT, anchor='end'))
    for m in range(0, 11, 2):
        gx = ox + m / 10 * (x2 - ox)
        b.append(f'<line x1="{gx:.0f}" y1="{oy}" x2="{gx:.0f}" y2="{oy + 6}" stroke="#B9C9D2" stroke-width="1.6"/>'
                 + txt(gx, oy + 24, str(m), fs=12.5, fill=FAINT))
    b.append(f'<path d="M {ox} {y2 - 6} L {ox} {oy} L {x2 + 8} {oy}" fill="none" stroke="#9FB6C0" '
             f'stroke-width="2"/>'
             f'<path d="M {x2 + 16} {oy} l -9 -4 l 0 8 Z" fill="#9FB6C0"/>'
             f'<path d="M {ox} {y2 - 14} l -4 9 l 8 0 Z" fill="#9FB6C0"/>')
    b.append(txt(ox - 10, y2 - 16, '温度/℃', fs=13, fill=MUT, anchor='end', weight=600))
    b.append(txt(x2 + 8, oy + 44, '时间/min', fs=13, fill=MUT, anchor='end', weight=600))

    def pt(minute, temp):
        return (ox + minute / 10 * (x2 - ox), oy - (temp - 10) / 80 * (oy - y2))

    hot = [pt(m, 45 + 35 * math.exp(-m / 2.6)) for m in range(11)]
    cold = [pt(m, 45 - 25 * math.exp(-m / 2.6)) for m in range(11)]
    for pts, col, part in [(hot, RED, '热水降温曲线'), (cold, BLUE, '冷水升温曲线')]:
        d = 'M ' + ' L '.join(f'{x:.1f} {y:.1f}' for x, y in pts)
        b.append(f'<path class="ht-curve" d="{d}" fill="none" stroke="{col}" stroke-width="3.4" '
                 f'stroke-linejoin="round" stroke-linecap="round" data-part="{part}"/>')
        for k, (x, y) in enumerate(pts[::2]):
            b.append(f'<circle class="ht-pt" style="animation-delay:{k * .85:.2f}s" cx="{x:.1f}" '
                     f'cy="{y:.1f}" r="4.4" fill="#FFFFFF" stroke="{col}" stroke-width="2.4"/>')
    ey = pt(0, 45)[1]
    b.append(f'<g class="ht-eq" data-part="热平衡">'
             f'<line x1="{pt(5, 45)[0]:.0f}" y1="{ey:.0f}" x2="{x2}" y2="{ey:.0f}" stroke="{GRAY}" '
             f'stroke-width="1.8" stroke-dasharray="7 5"/>'
             + _pill(764, ey - 26, '热平衡：温度相同', MUT, fs=12.5) + '</g>')
    b.append(txt(pt(0, 80)[0] + 10, pt(0, 80)[1] - 12, '热水 80℃ 放热降温', fs=13.5, fill=RED,
                 anchor='start', weight=800, halo=True))
    b.append(txt(pt(0, 20)[0] + 10, pt(0, 20)[1] + 26, '冷水 20℃ 吸热升温', fs=13.5, fill=BLUE,
                 anchor='start', weight=800, halo=True))
    b.append('</g>')
    # 底部结论三栏
    b.append(f'<g data-part="热量定义">' + _panel(p, 18, 414, 864, 88, AMBER, fill='#FFFCF4'))
    cols = [('热量 Q', '吸收或放出热的多少', '单位焦耳（J）、千焦（kJ）', AMBER),
            ('不能说“含有热量”', '热量只在热传递中才有意义', '温度表示冷热程度', RED),
            ('吸放热多少看什么', '同种物质：质量越大吸热越多', '同一物体：温度变化越大越多', GREEN)]
    for i, (t1, t2, t3, col) in enumerate(cols):
        cx = 162 + i * 288
        b.append(f'<g data-part="{t1}"><circle cx="{cx - 118}" cy="458" r="17" fill="{col}"/>'
                 + txt(cx - 118, 464, str(i + 1), fs=15, fill='#FFFFFF', weight=800)
                 + txt(cx - 92, 442, t1, fs=15, fill=col, anchor='start', weight=800)
                 + txt(cx - 92, 466, t2, fs=13, fill=MUT, anchor='start')
                 + txt(cx - 92, 488, t3, fs=13, fill=MUT, anchor='start') + '</g>')
        if i < 2:
            b.append(f'<line x1="{cx + 132}" y1="428" x2="{cx + 132}" y2="488" stroke="#EADFC4" '
                     f'stroke-width="1.6"/>')
    b.append('</g>')
    return svg(w, h, ''.join(b))


# ---------------------------------------------------------------------------
# 3.3 温度对物质性质的影响
# ---------------------------------------------------------------------------
def fig_temp(w=900, h=520):
    p = 'tp'
    extra = (_lin_grad('tp-cold', '#D9EDF8', '#6FAED4', c3='#A9CFE8')
             + _lin_grad('tp-hot', '#F8D9AE', '#EEA15C', c3='#F4C384')
             + _lin_grad('tp-ice', '#FFFFFF', '#A9CFE8', c3='#D9EDF8')
             + _lin_grad('tp-rail', '#D5DCE1', '#7E8A92', vertical=False, c3='#A7B0B8')
             + _lin_grad('tp-wood', '#C4A87E', '#8F7350', c3='#A98A68'))
    css = _css(p, (
        '.tp-stage{transform-box:fill-box;transform-origin:center;animation:tp-stage 9s cubic-bezier(.22,1,.36,1) infinite;animation-fill-mode:backwards}'
        '.tp-cube{transform-box:fill-box;transform-origin:center;animation:tp-cube 5s cubic-bezier(.45,.05,.2,1) infinite}'
        '.tp-fast{animation:tp-fast 1.7s cubic-bezier(.45,.05,.2,1) infinite}'
        '.tp-slow{animation:tp-slow 4.6s cubic-bezier(.45,.05,.2,1) infinite}'
        '.tp-bub{animation:tp-bub 3s cubic-bezier(.45,.05,.2,1) infinite}'
        '.tp-bub-fast{animation:tp-bub 1.4s cubic-bezier(.45,.05,.2,1) infinite}'
        '.tp-steam{animation:tp-steam 3s cubic-bezier(.45,.05,.2,1) infinite}'
        '.tp-flow{animation:tp-flow 2.2s cubic-bezier(.22,1,.36,1) infinite}'
        '.tp-rail{animation:tp-rail 4.6s cubic-bezier(.45,.05,.2,1) infinite}'
        '.tp-flame{transform-box:fill-box;transform-origin:50% 100%;animation:tp-flame 1.1s cubic-bezier(.45,.05,.2,1) infinite alternate}'
        '@keyframes tp-stage{0%{opacity:0;transform:scale(.994)}5%{opacity:1;transform:scale(1.004)}10%,27%{opacity:1;transform:scale(1)}34%,100%{opacity:0;transform:scale(.997)}}'
        '@keyframes tp-cube{0%,20%{transform:scale(1) rotate(0)}58%,84%{transform:scale(.68) translateY(4px) rotate(3deg)}100%{transform:scale(1)}}'
        '@keyframes tp-fast{0%,100%{transform:translate(-5.5px,4.5px)}24%{transform:translate(3.5px,-6px)}48%{transform:translate(6.5px,2.5px)}72%{transform:translate(-4px,-4.5px)}}'
        '@keyframes tp-slow{0%,100%{transform:translate(-2px,1.5px)}30%{transform:translate(1.2px,-2px)}58%{transform:translate(2.2px,.8px)}82%{transform:translate(-1px,2.2px)}}'
        '@keyframes tp-bub{0%{transform:translate(0,9px) scale(.7);opacity:0}26%{opacity:.95}58%{transform:translate(2.6px,-26px) scale(1)}84%{opacity:.9}100%{transform:translate(-2px,-52px) scale(1.25);opacity:0}}'
        '@keyframes tp-steam{0%{transform:translate(0,9px);opacity:.15}38%{opacity:.95}70%{transform:translate(3px,-7px)}100%{transform:translate(-2px,-16px);opacity:.12}}'
        '@keyframes tp-flow{0%,100%{opacity:.35;transform:translateX(-2px)}36%,68%{opacity:1;transform:translateX(3px)}88%{opacity:.55}}'
        '@keyframes tp-rail{0%,22%{transform:translateX(6px)}56%,84%{transform:translateX(-6px)}100%{transform:translateX(6px)}}'
        '@keyframes tp-flame{0%,30%{transform:scale(1,1) rotate(-2deg)}78%,100%{transform:scale(1.06,1.16) rotate(2.5deg)}}'
    ))
    b = [_defs(p, [AMBER, RED, BLUE, GREEN, GRAY], extra), css, _bg(p),
         _header('同一种物质，温度改变时性质也会改变', '溶解性、反应快慢、状态与体积——都与温度有关', GREEN)]
    panels = [('溶解性', GREEN, ('温度升高，蔗糖溶解得', '更快，溶解得也更多'), '例：热水冲糖水更快'),
              ('反应快慢', RED, ('温度升高，化学反应', '通常加快；降温则变慢'), '例：冰箱保鲜、夏食易腐'),
              ('状态与体积', BLUE, ('温度改变可引起物态', '变化，也会热胀冷缩'), '例：铁轨之间留缝隙')]
    for i, (name, col, note, ex) in enumerate(panels):
        x = 18 + i * 290
        cx = x + 142
        b.append(f'<g data-part="{name}">' + _panel(p, x, 72, 284, 330, col))
        b.append(_pill(cx, 100, name, col, fs=15))
        if i == 0:
            b.append(_bench(x + 18, 262, 248))
            b.append(f'<g data-part="冷水杯">' + _beaker('tp-b1', x + 24, 150, 108, 112, 184, 'tp-cold') + '</g>')
            b.append(f'<g data-part="热水杯">' + _beaker('tp-b2', x + 152, 150, 108, 112, 184, 'tp-hot') + '</g>')
            for k, (dx, dy) in enumerate([(44, 238), (72, 244), (100, 238)]):
                b.append(f'<g class="tp-cube" style="animation-delay:{-k * 1.15:.2f}s" data-part="蔗糖块">'
                         f'<rect x="{x + dx}" y="{dy}" width="21" height="17" rx="3.5" fill="#FFFFFF" '
                         f'stroke="{BLUE}" stroke-width="1.5"/>'
                         f'<path d="M {x + dx + 3} {dy + 4} h 15" stroke="{BLUE}" stroke-width="1.2" opacity=".5"/></g>')
            for k in range(5):
                b.append(f'<circle class="tp-slow" style="animation-delay:{-k * .74:.2f}s" '
                         f'cx="{x + 48 + k * 17}" cy="{204 + (k % 2) * 15}" r="3.4" fill="#FFFFFF" '
                         f'opacity=".85" data-part="溶解微粒"/>')
            for k in range(10):
                b.append(f'<circle class="tp-fast" style="animation-delay:{-k * .17:.2f}s" '
                         f'cx="{x + 172 + (k % 3) * 28}" cy="{200 + (k // 3) * 18}" r="3.8" '
                         f'fill="#FFFFFF" opacity=".9" data-part="溶解微粒"/>')
            b.append(_steam(x + 206, 142, n=3, cls='tp-steam', col='#C98A5A', h=30, gap=18))
            b.append(f'<g data-part="温度计">' + _thermo(x + 248, 126, 206, RED, level=.82) + '</g>')
            b.append(txt(x + 78, 288, '冷水：溶解慢', fs=13.5, fill=BLUE, weight=800))
            b.append(txt(x + 206, 288, '热水：溶解快', fs=13.5, fill=AMBER, weight=800))
        elif i == 1:
            # 试管架 + 两支试管（冰浴 / 热水浴加热）
            b.append(_bench(x + 18, 262, 248))
            b.append(f'<g data-part="试管架"><rect x="{x + 34}" y="168" width="216" height="10" rx="4" fill="url(#tp-wood)"/>'
                     f'<rect x="{x + 42}" y="178" width="10" height="84" fill="#8F7350"/>'
                     f'<rect x="{x + 232}" y="178" width="10" height="84" fill="#8F7350"/></g>')
            for j, (tx, ncol, grad, bubbles, bath) in enumerate([
                    (x + 62, BLUE, 'tp-cold', 4, '冰浴'), (x + 178, RED, 'tp-hot', 13, '热水浴')]):
                b.append(f'<g data-part="{bath}"><path d="M {tx - 16} 212 h 84 l -7 50 h -70 Z" '
                         f'fill="url(#{grad})" opacity=".55" stroke="{GLASS}" stroke-width="2"/>'
                         f'<ellipse cx="{tx + 26}" cy="212" rx="42" ry="5" fill="#FFFFFF" opacity=".5"/></g>')
                if j == 0:  # 冰块
                    for dx in (-6, 34):
                        b.append(f'<rect x="{tx + dx}" y="222" width="17" height="14" rx="3" '
                                 f'fill="#FFFFFF" fill-opacity=".8" stroke="{BLUE}" stroke-width="1.3" '
                                 f'transform="rotate({-8 + dx // 4} {tx + dx + 8} 229)" data-part="冰块"/>')
                else:  # 酒精灯火焰
                    b.append(f'<g class="tp-flame" data-part="酒精灯火焰">'
                             f'<path d="M {tx + 26} 262 q 13 -16 0 -34 q -13 18 0 34 Z" fill="#F2A03B" opacity=".9"/>'
                             f'<path d="M {tx + 26} 262 q 7 -9 0 -19 q -7 10 0 19 Z" fill="#F8D9AE"/></g>')
                b.append(f'<g data-part="{"低温试管" if j == 0 else "高温试管"}">'
                         + _tube(tx, 128, 52, 122, 176, grad, liquid_op=.42) + '</g>')
                for k in range(bubbles):
                    bx = tx + 13 + (k * 17) % 27
                    by = 238 - (k * 13) % 52
                    cls = 'tp-bub' if j == 0 else 'tp-bub-fast'
                    b.append(f'<circle class="{cls}" style="animation-delay:{-k * .34:.2f}s" cx="{bx}" '
                             f'cy="{by}" r="{3 + k % 3}" fill="#FFFFFF" fill-opacity=".55" '
                             f'stroke="{ncol}" stroke-width="1.2" data-part="反应气泡"/>')
            b.append(txt(x + 88, 288, '低温：反应慢', fs=13.5, fill=BLUE, weight=800))
            b.append(txt(x + 204, 288, '高温：反应快', fs=13.5, fill=RED, weight=800))
        else:
            # 冰 → 水 → 水蒸气
            ix = x + 34
            b.append(f'<g data-part="冰">'
                     f'<path d="M {ix} 168 l 16 -16 h 38 l -16 16 Z" fill="#FFFFFF" stroke="{BLUE}" stroke-width="1.7"/>'
                     f'<rect x="{ix}" y="168" width="38" height="38" fill="url(#tp-ice)" stroke="{BLUE}" stroke-width="1.7"/>'
                     f'<path d="M {ix + 38} 168 l 16 -16 v 38 l -16 16 Z" fill="#A9CFE8" stroke="{BLUE}" stroke-width="1.7"/>'
                     f'<path d="M {ix + 8} 178 l 12 12 M {ix + 26} 176 l -8 16" stroke="#FFFFFF" '
                     f'stroke-width="2.4" opacity=".8" stroke-linecap="round"/></g>')
            b.append(txt(ix + 27, 228, '冰', fs=14, fill=BLUE, weight=800))
            b.append(f'<g class="tp-flow" data-part="熔化箭头">'
                     + arrow(x + 102, 184, x + 128, 184, color=RED, w=2.8) + '</g>')
            b.append(txt(x + 115, 168, '熔化', fs=12, fill=RED, weight=700))
            b.append(f'<g data-part="水"><path d="M {x + 158} 146 q 22 30 22 46 a 22 20 0 1 1 -44 0 '
                     f'q 0 -16 22 -46 Z" fill="url(#tp-cold)" stroke="{BLUE}" stroke-width="1.7"/>'
                     f'<ellipse cx="{x + 148}" cy="192" rx="6" ry="10" fill="#FFFFFF" opacity=".65" '
                     f'transform="rotate(-18 {x + 148} 192)"/></g>')
            b.append(txt(x + 158, 228, '水', fs=14, fill=BLUE, weight=800))
            b.append(f'<g class="tp-flow" data-part="汽化箭头">'
                     + arrow(x + 190, 184, x + 216, 184, color=RED, w=2.8) + '</g>')
            b.append(txt(x + 203, 168, '汽化', fs=12, fill=RED, weight=700))
            b.append(f'<g data-part="水蒸气">' + _steam(x + 246, 206, n=3, cls='tp-steam', h=52, gap=17) + '</g>')
            b.append(txt(x + 246, 228, '水蒸气', fs=14, fill=MUT, weight=800))
            # 铁轨热胀：轨枕 + 两段钢轨 + 缝隙
            for k in range(5):
                b.append(f'<rect x="{x + 28 + k * 52}" y="262" width="36" height="11" rx="3" '
                         f'fill="url(#tp-wood)" data-part="轨枕"/>')
            b.append(f'<g data-part="钢轨"><rect x="{x + 20}" y="244" width="116" height="15" rx="4" '
                     f'fill="url(#tp-rail)" stroke="#5E6A72" stroke-width="1.3"/>'
                     f'<rect x="{x + 20}" y="247" width="116" height="4" rx="2" fill="#FFFFFF" opacity=".55"/></g>')
            b.append(f'<g class="tp-rail" data-part="受热钢轨">'
                     f'<rect x="{x + 148}" y="244" width="116" height="15" rx="4" '
                     f'fill="url(#tp-rail)" stroke="#5E6A72" stroke-width="1.3"/>'
                     f'<rect x="{x + 148}" y="247" width="116" height="4" rx="2" fill="#FFFFFF" opacity=".55"/></g>')
            b.append(arrow(x + 124, 234, x + 138, 234, color=RED, w=2.6))
            b.append(arrow(x + 160, 234, x + 146, 234, color=RED, w=2.6))
            b.append(txt(cx, 292, '受热伸长，轨缝变小', fs=13.5, fill=RED, weight=800))
        b.append(txt(cx, 326, note[0], fs=14, fill='#3A5563', weight=600))
        b.append(txt(cx, 348, note[1], fs=14, fill='#3A5563', weight=600))
        b.append(txt(cx, 378, ex, fs=13.5, fill=col, weight=700))
        b.append(_stage(p, x, 72, 284, 330, col, i * 3))
        b.append('</g>')
    b.append(f'<g data-part="控制变量">' + _panel(p, 18, 414, 864, 88, GREEN, fill='#F7FCF8')
             + txt(450, 448, '描述性质要说明温度条件；探究时也要控制温度相同（控制变量）',
                   fs=15, fill='#2C8355', weight=800)
             + txt(450, 478, '温度变了，溶解性、反应快慢、状态与体积都可能改变', fs=13.5, fill=MUT)
             + '</g>')
    return svg(w, h, ''.join(b))


# ---------------------------------------------------------------------------
# 3.1 测量密度
# ---------------------------------------------------------------------------
def fig_density(w=900, h=520):
    p = 'dn'
    extra = (_lin_grad('dn-water', '#D9EDF8', '#6FAED4', c3='#A9CFE8')
             + _ball_grad('dn-stone', '#E2E7EB', '#A7B0B8', '#66727B')
             + _lin_grad('dn-brass', '#F2DC96', '#B98A2E', c3='#E3C26A')
             + _lin_grad('dn-steel', '#D5DCE1', '#8C959C', vertical=False, c3='#B9C2C9'))
    css = _css(p, (
        '.dn-stage{transform-box:fill-box;transform-origin:center;animation:dn-stage 12s cubic-bezier(.22,1,.36,1) infinite;animation-fill-mode:backwards}'
        '.dn-ptr{transform-box:view-box;transform-origin:168px 196px;animation:dn-ptr 6s cubic-bezier(.45,.05,.2,1) infinite}'
        '.dn-pan{animation:dn-pan 6s cubic-bezier(.45,.05,.2,1) infinite}'
        '.dn-pan-r{animation:dn-pan-r 6s cubic-bezier(.45,.05,.2,1) infinite}'
        '.dn-dip{animation:dn-dip 6s cubic-bezier(.45,.05,.2,1) infinite}'
        '.dn-ripple{transform-box:fill-box;transform-origin:center;animation:dn-ripple 6s cubic-bezier(.22,1,.36,1) infinite}'
        '.dn-men{animation:dn-men 3s cubic-bezier(.45,.05,.2,1) infinite alternate}'
        '.dn-formula{transform-box:fill-box;transform-origin:center;animation:dn-formula 12s cubic-bezier(.34,1.4,.5,1) infinite}'
        '.dn-step{animation:dn-step 12s cubic-bezier(.22,1,.36,1) infinite;animation-fill-mode:backwards}'
        '@keyframes dn-stage{0%{opacity:0;transform:scale(.994)}3.5%{opacity:1;transform:scale(1.004)}7%,24%{opacity:1;transform:scale(1)}29%,100%{opacity:0;transform:scale(.997)}}'
        '@keyframes dn-ptr{0%{transform:rotate(-4deg)}16%{transform:rotate(3.2deg)}32%{transform:rotate(-2.4deg)}48%{transform:rotate(1.6deg)}64%{transform:rotate(-.8deg)}80%,92%{transform:rotate(0)}100%{transform:rotate(-4deg)}}'
        '@keyframes dn-pan{0%{transform:translateY(-2.6px)}16%{transform:translateY(2px)}32%{transform:translateY(-1.5px)}48%{transform:translateY(1px)}64%{transform:translateY(-.5px)}80%,92%{transform:translateY(0)}100%{transform:translateY(-2.6px)}}'
        '@keyframes dn-pan-r{0%{transform:translateY(2.6px)}16%{transform:translateY(-2px)}32%{transform:translateY(1.5px)}48%{transform:translateY(-1px)}64%{transform:translateY(.5px)}80%,92%{transform:translateY(0)}100%{transform:translateY(2.6px)}}'
        '@keyframes dn-dip{0%,16%{transform:translateY(-52px)}48%{transform:translateY(2px)}58%{transform:translateY(-1px)}66%,88%{transform:translateY(0)}100%{transform:translateY(-52px)}}'
        '@keyframes dn-ripple{0%,42%{transform:scale(.35);opacity:0}54%{opacity:.9}80%,100%{transform:scale(1.55);opacity:0}}'
        '@keyframes dn-men{0%,30%{transform:translateY(-1.4px);opacity:.65}80%,100%{transform:translateY(1.4px);opacity:1}}'
        '@keyframes dn-formula{0%,68%{transform:scale(1)}75%{transform:scale(1.07)}81%{transform:scale(.995)}86%,94%{transform:scale(1.032)}100%{transform:scale(1)}}'
        '@keyframes dn-step{0%{opacity:0}3%,15%{opacity:1}20%,100%{opacity:0}}'
    ))
    b = [_defs(p, [BLUE, AMBER, GREEN, TEAL, GRAY, RED], extra), css, _bg(p),
         _header('怎样测出一块石头的密度', '天平测质量、量筒测体积，再代入 ρ = m / V——顺序不能颠倒', TEAL)]

    def stone(cx, cy, s=1.0, part='石块'):
        pts = [(-32, 15), (-28, -7), (-13, -20), (7, -24), (26, -13), (32, 5), (23, 16), (-9, 18)]
        d = 'M ' + ' L '.join(f'{cx + dx * s:.0f} {cy + dy * s:.0f}' for dx, dy in pts) + ' Z'
        return (f'<g data-part="{part}"><path d="{d}" fill="url(#dn-stone)" stroke="#5E6A72" '
                f'stroke-width="1.7" stroke-linejoin="round" filter="url(#dn-soft)"/>'
                f'<path d="M {cx - 28 * s:.0f} {cy - 7 * s:.0f} L {cx - 4 * s:.0f} {cy - 3 * s:.0f} '
                f'L {cx + 10 * s:.0f} {cy - 16 * s:.0f} L {cx + 26 * s:.0f} {cy - 13 * s:.0f}" fill="none" '
                f'stroke="#FFFFFF" stroke-width="2" opacity=".5"/>'
                f'<path d="M {cx - 4 * s:.0f} {cy - 3 * s:.0f} L {cx + 4 * s:.0f} {cy + 14 * s:.0f}" '
                f'stroke="#5E6A72" stroke-width="1.4" opacity=".55"/>'
                f'<circle cx="{cx + 14 * s:.0f}" cy="{cy + 7 * s:.0f}" r="{3.2 * s:.0f}" fill="#5E6A72" opacity=".5"/>'
                f'<circle cx="{cx - 16 * s:.0f}" cy="{cy + 9 * s:.0f}" r="{2.6 * s:.0f}" fill="#5E6A72" opacity=".5"/></g>')

    # ① 托盘天平
    b.append(f'<g data-part="天平测质量">' + _panel(p, 18, 72, 300, 330, BLUE))
    b.append(txt(38, 104, '① 用天平测质量 m', fs=15.5, fill=BLUE, weight=800, anchor='start'))
    b.append(_bench(36, 368, 264))
    b.append(f'<g data-part="天平底座"><rect x="48" y="348" width="240" height="15" rx="5" fill="url(#dn-steel)" '
             f'stroke="#7E8A92"/><rect x="62" y="363" width="28" height="7" rx="3" fill="#7E8A92"/>'
             f'<rect x="246" y="363" width="28" height="7" rx="3" fill="#7E8A92"/></g>')
    b.append(f'<g data-part="天平立柱"><path d="M 156 348 L 168 196 L 180 348 Z" fill="#D7DCE1" stroke="#9AA0A6"/>'
             f'<path d="M 168 210 L 174 348" stroke="#FFFFFF" stroke-width="3" opacity=".6"/></g>')
    b.append(f'<g data-part="天平横梁"><line x1="52" y1="192" x2="284" y2="192" stroke="#7E8A92" '
             f'stroke-width="8" stroke-linecap="round"/>'
             f'<line x1="56" y1="189" x2="280" y2="189" stroke="#FFFFFF" stroke-width="2.4" opacity=".55"/></g>')
    for k in range(9):
        gx = 196 + k * 9
        b.append(f'<line x1="{gx}" y1="186" x2="{gx}" y2="198" stroke="#FFFFFF" stroke-width="1.5"/>')
    b.append(f'<g data-part="游码"><rect x="218" y="180" width="17" height="25" rx="4" fill="{BLUE}" '
             f'filter="url(#dn-soft)"/></g>')
    b.append(_callout(226, 180, 226, 146, '游码', BLUE, part='游码标注'))
    for ex in (48, 288):
        b.append(f'<circle cx="{ex}" cy="192" r="10" fill="url(#dn-brass)" stroke="#8F6A1F" '
                 f'stroke-width="1.5" data-part="平衡螺母"/>')
    b.append(_callout(48, 186, 66, 146, '平衡螺母', AMBER, part='平衡螺母标注'))
    # 指针与标尺
    b.append(f'<g data-part="指针标尺"><rect x="136" y="286" width="64" height="32" rx="7" fill="#FFFFFF" '
             f'stroke="#B8C4CC" stroke-width="1.5"/>')
    for k in range(5):
        tx = 144 + k * 12
        b.append(f'<line x1="{tx}" y1="292" x2="{tx}" y2="{306 if k == 2 else 302}" '
                 f'stroke="{RED if k == 2 else "#8FA3AD"}" stroke-width="2"/>')
    b.append('</g>')
    b.append(f'<g class="dn-ptr" data-part="指针"><line x1="168" y1="196" x2="168" y2="292" '
             f'stroke="{BLUE}" stroke-width="3.2"/><path d="M 168 300 l -6.5 -12 l 13 0 Z" fill="{BLUE}"/></g>')
    b.append(txt(168, 336, '指针指中央刻度线', fs=12.5, fill=MUT, weight=600))
    # 吊盘 + 左物右码
    for px, cls in [(80, 'dn-pan'), (256, 'dn-pan-r')]:
        b.append(f'<g class="{cls}" data-part="{"左盘" if px == 80 else "右盘"}">'
                 f'<line x1="{px}" y1="192" x2="{px - 38}" y2="246" stroke="#9AA0A6" stroke-width="1.7"/>'
                 f'<line x1="{px}" y1="192" x2="{px + 38}" y2="246" stroke="#9AA0A6" stroke-width="1.7"/>'
                 f'<line x1="{px}" y1="192" x2="{px}" y2="248" stroke="#9AA0A6" stroke-width="1.4" opacity=".7"/>'
                 f'<path d="M {px - 42} 246 h 84 q -8 26 -42 26 q -34 0 -42 -26 Z" fill="#E4E8EC" '
                 f'stroke="#9AA0A6" stroke-width="1.7"/>'
                 f'<ellipse cx="{px}" cy="246" rx="42" ry="5" fill="#F4F7F9" stroke="#B9C2C9"/></g>')
    b.append(f'<g class="dn-pan">' + stone(80, 232, 0.94, '左盘石块') + '</g>')
    b.append(txt(80, 292, '左物：石块', fs=13, fill=MUT, weight=700))
    for k, (ww, hh, lab) in enumerate([(30, 32, '50'), (25, 26, '20'), (20, 20, '10')]):
        wx = 214 + k * 29
        b.append(f'<g class="dn-pan-r" data-part="砝码"><rect x="{wx}" y="{246 - hh}" width="{ww - 4}" '
                 f'height="{hh}" rx="3.5" fill="url(#dn-brass)" stroke="#8F6A1F" stroke-width="1.3"/>'
                 f'<circle cx="{wx + (ww - 4) / 2:.0f}" cy="{241 - hh}" r="5" fill="url(#dn-brass)" '
                 f'stroke="#8F6A1F"/>'
                 + txt(wx + (ww - 4) / 2, 246 - hh / 2 + 5, lab, fs=12.5, fill='#6B5327', weight=800)
                 + '</g>')
    b.append(txt(256, 292, '右码：砝码（g）', fs=13, fill=MUT, weight=700))
    b.append(txt(168, 392, '读数＝砝码总质量＋游码刻度', fs=12.5, fill=FAINT))
    b.append(_stage(p, 18, 72, 300, 330, BLUE, 0))
    b.append('</g>')
    # ② 量筒排水法
    b.append(f'<g data-part="量筒测体积">' + _panel(p, 332, 72, 262, 330, AMBER))
    b.append(txt(352, 104, '② 用量筒测体积 V', fs=15.5, fill=AMBER, weight=800, anchor='start'))
    b.append(txt(463, 128, '视线与凹液面最低处相平', fs=12.5, fill=FAINT))
    gx, gw, gy, gh = 412, 102, 146, 206
    b.append(_bench(348, 360, 230))
    b.append(f'<g data-part="量筒"><path d="M {gx} {gy} L {gx} {gy + gh - 15} Q {gx} {gy + gh} '
             f'{gx + 17} {gy + gh} L {gx + gw - 17} {gy + gh} Q {gx + gw} {gy + gh} {gx + gw} '
             f'{gy + gh - 15} L {gx + gw} {gy}" fill="#EAF4F8" fill-opacity=".5" stroke="{GLASS}" '
             f'stroke-width="2.4"/>'
             f'<ellipse cx="{gx + gw / 2}" cy="{gy}" rx="{gw / 2}" ry="6" fill="#FFFFFF" '
             f'fill-opacity=".35" stroke="{GLASS}" stroke-width="2.1"/>'
             f'<path d="M {gx + 3} 196 L {gx + 3} {gy + gh - 15} Q {gx + 3} {gy + gh - 3} '
             f'{gx + 17} {gy + gh - 3} L {gx + gw - 17} {gy + gh - 3} Q {gx + gw - 3} {gy + gh - 3} '
             f'{gx + gw - 3} {gy + gh - 15} L {gx + gw - 3} 196 Z" fill="url(#dn-water)" opacity=".88"/>'
             f'<rect x="{gx + 11}" y="{gy + 10}" width="9" height="{gh - 40}" rx="4.5" fill="#FFFFFF" '
             f'opacity=".5"/></g>')
    b.append(_bubbles(gx + 62, 250, 330, 7, seed=5, spread=26))
    # 刻度（80 在上、20 在下）与小刻度
    for k, val in enumerate([80, 60, 40, 20]):
        ty = 172 + k * 52
        b.append(f'<line x1="{gx}" y1="{ty}" x2="{gx + 21}" y2="{ty}" stroke="{GLASS_D}" stroke-width="1.9"/>'
                 + txt(gx + 27, ty + 5, str(val), fs=12.5, fill=MUT, anchor='start', weight=600))
        for j in range(1, 5):
            b.append(f'<line x1="{gx}" y1="{ty + j * 10.4:.1f}" x2="{gx + 12}" y2="{ty + j * 10.4:.1f}" '
                     f'stroke="#A9BEC8" stroke-width="1.2"/>')
    # V1 原水面（虚线）与 V2 浸没后液面（凹液面）
    b.append(f'<g data-part="原水面"><line x1="{gx - 40}" y1="250" x2="{gx + gw + 8}" y2="250" '
             f'stroke="{BLUE}" stroke-width="1.8" stroke-dasharray="7 5"/></g>')
    b.append(_rich(gx - 40, 242, [('V', 0, 15), ('1', 4, 12), (' = 50 mL', 0, 13)],
                   fill=BLUE, weight=800))
    b.append(txt(gx - 40, 266, '原水面', fs=12, fill=MUT))
    b.append(f'<path class="dn-men" d="M {gx + 3} 196 Q {gx + gw / 2} 207 {gx + gw - 3} 196" '
             f'fill="none" stroke="{BLUE}" stroke-width="2.6" data-part="凹液面"/>')
    b.append(_callout(gx + gw - 6, 198, gx + gw + 32, 178, '浸没后', BLUE, anchor='start', part='浸没后标注'))
    b.append(_rich(gx + gw + 26, 206, [('V', 0, 15), ('2', 4, 12), (' = 70', 0, 14)],
                   fill=BLUE, weight=800, anchor='start'))
    # 眼睛视线（与凹液面相平）
    b.append(f'<g data-part="读数视线"><path d="M 356 201 q 14 -11 28 0 q -14 11 -28 0 Z" fill="#FFFFFF" '
             f'stroke="{INK}" stroke-width="1.7"/><circle cx="370" cy="201" r="5.5" fill="{INK}"/>'
             f'<line x1="386" y1="201" x2="{gx + 8}" y2="201" stroke="{RED}" stroke-width="1.6" '
             f'stroke-dasharray="5 4"/></g>')
    # 细线系石块浸没
    b.append(f'<line x1="{gx + 74}" y1="{gy - 8}" x2="{gx + 66}" y2="292" stroke="#8A6D3B" '
             f'stroke-width="1.9" stroke-dasharray="5 3" data-part="细线"/>')
    b.append(f'<ellipse class="dn-ripple" cx="{gx + 62}" cy="202" rx="36" ry="6.5" fill="none" '
             f'stroke="{BLUE}" stroke-width="2.3" opacity="0" data-part="水面涟漪"/>')
    b.append(f'<g class="dn-dip">' + stone(gx + 62, 316, 0.96, '浸没的石块') + '</g>')
    b.append(_rich(463, 392, [('石块浸没，V = V', 0, 13.5), ('2', 4, 12), (' − V', 0, 13.5),
                              ('1', 4, 12), (' = 20 cm', 0, 13.5), ('3', -6, 12)], fill=MUT, weight=600))
    b.append(_stage(p, 332, 72, 262, 330, AMBER, 4))
    b.append('</g>')
    # ③ 公式与例算
    b.append(f'<g data-part="密度公式">' + _panel(p, 608, 72, 274, 330, TEAL, fill='#F7FBFC'))
    b.append(txt(745, 104, '③ 代入公式算密度', fs=15.5, fill=TEAL, weight=800))
    b.append(f'<rect x="640" y="124" width="210" height="84" rx="16" fill="#E9F4F6" stroke="{TEAL}" '
             f'stroke-width="1.6"/>')
    b.append(f'<text class="dn-formula" x="745" y="182" text-anchor="middle" font-size="44" '
             f'font-weight="800" fill="{TEAL}" data-part="密度公式式">ρ = m / V</text>')
    b.append(txt(745, 236, '单位：kg/m³ 或 g/cm³', fs=14, fill=MUT, weight=600))
    b.append(_rich(745, 262, [('1 g/cm', 0, 14), ('3', -6, 12), (' = 1×10', 0, 14),
                              ('3', -6, 12), (' kg/m', 0, 14), ('3', -6, 12)], fill=MUT, weight=600))
    b.append(f'<line x1="640" y1="282" x2="850" y2="282" stroke="#CFE0E4" stroke-width="1.5"/>')
    b.append(f'<g data-part="例算">'
             + _rich(745, 312, [('例：m = 54 g，V = 20 cm', 0, 14.5), ('3', -6, 12)], fill='#3A5563', weight=600)
             + txt(745, 344, 'ρ = 54 ÷ 20 = 2.7 g/cm³', fs=16.5, fill=TEAL, weight=800) + '</g>')
    b.append(_pill(745, 376, '对照密度表：可能是铝', '#0E6E7E', fill='#E9F4F6', fs=13, part='鉴别物质'))
    b.append(_stage(p, 608, 72, 274, 330, TEAL, 8))
    b.append('</g>')
    # 底部步骤条
    steps = [('天平测质量 m', '天平测质量'), ('量筒读 V₁', '读原水面'), ('浸没石块读 V₂', '读浸没后水面'),
             ('V = V₂ − V₁', '算石块体积'), ('算 ρ = m/V', '算密度')]
    sx = 18
    for i, (s, part) in enumerate(steps):
        sw = 158
        b.append(f'<g data-part="步骤{i + 1}"><rect x="{sx}" y="416" width="{sw}" height="42" rx="13" '
                 f'fill="#F4FAFC" stroke="{LINE}" stroke-width="1.4"/>'
                 f'<rect class="dn-step" style="animation-delay:{i * 2.4:.1f}s" x="{sx}" y="416" '
                 f'width="{sw}" height="42" rx="13" fill="none" stroke="{TEAL}" stroke-width="3" opacity="0"/>'
                 f'<circle cx="{sx + 24}" cy="437" r="13" fill="{TEAL}"/>'
                 + txt(sx + 24, 442.5, str(i + 1), fs=14, fill='#FFFFFF', weight=800)
                 + txt(sx + 46, 442.5, s, fs=13.5, fill='#3A5563', anchor='start', weight=700) + '</g>')
        if i < len(steps) - 1:
            b.append(arrow(sx + sw + 3, 437, sx + sw + 15, 437, color=TEAL, w=2.6))
        sx += sw + 18
    b.append(txt(450, 486, '先测质量再测体积：石块沾水后质量偏大，算出的密度会偏大',
                 fs=13.5, fill=RED, weight=700))
    return svg(w, h, ''.join(b))
