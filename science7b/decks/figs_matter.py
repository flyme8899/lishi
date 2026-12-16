# -*- coding: utf-8 -*-
"""第二、三章补充图解（原创 SVG，按实物/真实结构绘制）。"""
import math

from figbase import (AMBER, BLUE, GREEN, GRAY, INK, LINE, PAPER, PURPLE, RED, SOFT, TEAL,
                     arrow, box, defs, multi, sp, svg, txt)

MUT = '#5A6E78'
FAINT = '#7A8C95'


def _defs(colors, extra=''):
    return defs(*colors)[:-7] + extra + '</defs>'


def _ball_grad(uid, light, mid, dark):
    return (f'<radialGradient id="{uid}" cx="35%" cy="30%" r="80%">'
            f'<stop offset="0%" stop-color="{light}"/><stop offset="55%" stop-color="{mid}"/>'
            f'<stop offset="100%" stop-color="{dark}"/></radialGradient>')


def _lin_grad(uid, c1, c2, vertical=True):
    xy = 'x1="0" y1="0" x2="0" y2="1"' if vertical else 'x1="0" y1="0" x2="1" y2="0"'
    return (f'<linearGradient id="{uid}" {xy}><stop offset="0%" stop-color="{c1}"/>'
            f'<stop offset="100%" stop-color="{c2}"/></linearGradient>')


def _card(x, y, w, h, col=LINE, fill='#FFFFFF', r=16):
    return (f'<rect x="{x + 3}" y="{y + 7}" width="{w - 6}" height="{h - 3}" rx="{r}" fill="#122A36" opacity=".05"/>'
            f'<rect x="{x + 1.5}" y="{y + 4}" width="{w - 3}" height="{h - 2}" rx="{r}" fill="#122A36" opacity=".07"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{col}" stroke-width="1.4"/>'
            f'<path d="M {x + r} {y + 1.6} h {w - 2 * r}" stroke="#FFFFFF" stroke-width="1.6" '
            f'opacity=".65" stroke-linecap="round"/>')


def _ball(cx, cy, r, grad, stroke):
    return (f'<ellipse cx="{cx + r * .08:.1f}" cy="{cy + r * 1.02:.1f}" rx="{r * .78:.1f}" '
            f'ry="{max(r * .16, 2.4):.1f}" fill="#22323B" opacity=".13"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{grad})" stroke="{stroke}" stroke-width="1.4"/>'
            f'<path d="M {cx - r * .72:.1f} {cy + r * .62:.1f} A {r * .94:.1f} {r * .94:.1f} 0 0 0 '
            f'{cx + r * .72:.1f} {cy + r * .62:.1f}" fill="none" stroke="#FFFFFF" '
            f'stroke-width="{max(r * .09, 1.4):.1f}" opacity=".34" stroke-linecap="round"/>'
            f'<ellipse cx="{cx - r * .36:.1f}" cy="{cy - r * .42:.1f}" rx="{r * .30:.1f}" ry="{r * .18:.1f}" '
            f'fill="#FFFFFF" opacity=".55" transform="rotate(-28 {cx - r * .36:.1f} {cy - r * .42:.1f})"/>')


def _leader(x1, y1, x2, y2, col=GRAY):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="1.3"/>'
            f'<circle cx="{x1}" cy="{y1}" r="6" fill="{col}" opacity=".16"/>'
            f'<circle cx="{x1}" cy="{y1}" r="3" fill="{col}" stroke="#FFFFFF" stroke-width="1.1"/>')


def _rich(cx, y, parts, fs=14, fill=MUT, weight=400, anchor='middle'):
    """带上下标的文本：parts=[(文字, dy, 字号)]，逐段定位排版。"""
    def wid(t, f):
        return sum(f if ord(c) > 0x2E7F else f * (0.34 if c == ' ' else 0.58) for c in t)
    total = sum(wid(t, f) for t, _, f in parts)
    x = cx - total / 2 if anchor == 'middle' else cx
    o = []
    for t, dy, f in parts:
        o.append(f'<text x="{x:.1f}" y="{y + dy}" font-size="{f}" font-weight="{weight}" fill="{fill}">{t}</text>')
        x += wid(t, f)
    return ''.join(o)


def _electron(cx, cy, r=8, col=BLUE):
    return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r * 1.85:.1f}" fill="{col}" opacity=".16"/>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{col}" stroke="#FFFFFF" stroke-width="1.4"/>'
            f'<ellipse cx="{cx - r * .34:.1f}" cy="{cy - r * .4:.1f}" rx="{r * .34:.1f}" ry="{r * .2:.1f}" '
            f'fill="#FFFFFF" opacity=".65" transform="rotate(-28 {cx - r * .34:.1f} {cy - r * .4:.1f})"/>'
            f'<text x="{cx:.1f}" y="{cy + 4.5:.1f}" text-anchor="middle" font-size="13" font-weight="700" fill="#FFFFFF">−</text>')


def _beaker(uid, x, y, w, h, water_y, water_grad, water_op=.82):
    """真实烧杯：微梯形杯身、杯口、刻度、液面椭圆与玻璃高光。y 为杯口，water_y 为液面。"""
    bx, bw = x + 7, w - 14
    body = (f'M {x} {y} L {bx} {y + h - 12} Q {bx + 1} {y + h} {bx + 14} {y + h} '
            f'L {bx + bw - 14} {y + h} Q {bx + bw - 1} {y + h} {bx + bw} {y + h - 12} L {x + w} {y}')
    o = [f'<ellipse cx="{x + w / 2 + 3}" cy="{y + h + 7}" rx="{w * .44}" ry="7" fill="#22323B" opacity=".12"/>',
         f'<clipPath id="{uid}"><path d="{body} Z"/></clipPath>',
         f'<path d="{body}" fill="#F2F9FC" fill-opacity=".55" stroke="#8FA9B5" stroke-width="2.2"/>',
         f'<g clip-path="url(#{uid})">'
         f'<rect x="{x}" y="{water_y}" width="{w}" height="{y + h - water_y}" fill="url(#{water_grad})" opacity="{water_op}"/>'
         f'<rect x="{x + 12}" y="{y + 6}" width="10" height="{h - 22}" rx="5" fill="#FFFFFF" opacity=".5"/></g>',
         f'<ellipse cx="{x + w / 2}" cy="{water_y}" rx="{w / 2 - 9}" ry="5" fill="#FFFFFF" opacity=".45"/>',
         f'<ellipse cx="{x + w / 2}" cy="{y}" rx="{w / 2}" ry="6" fill="none" stroke="#8FA9B5" stroke-width="2"/>']
    for k in range(3):
        ty = y + h - 26 - k * 26
        o.append(f'<line x1="{x + w - 26}" y1="{ty}" x2="{x + w - 13}" y2="{ty}" stroke="#9FB6C0" stroke-width="1.4"/>')
    return ''.join(o)


def _thermo(x, y_top, y_bulb, col, level=.62):
    """温度计：玻璃管、刻度、液柱与感温泡。"""
    h = y_bulb - y_top
    ly = y_bulb - h * level
    o = [f'<rect x="{x - 6}" y="{y_top}" width="12" height="{h}" rx="6" fill="#FFFFFF" fill-opacity=".75" stroke="#8FA9B5" stroke-width="1.6"/>',
         f'<rect x="{x - 2.6}" y="{ly:.1f}" width="5.2" height="{y_bulb - ly:.1f}" fill="{col}"/>',
         f'<circle cx="{x}" cy="{y_bulb + 7}" r="10" fill="{col}" stroke="#8FA9B5" stroke-width="1.6"/>',
         f'<ellipse cx="{x - 3.4}" cy="{y_bulb + 3.4}" rx="3" ry="2" fill="#FFFFFF" opacity=".6"/>']
    for k in range(5):
        ty = y_top + 12 + k * (h - 30) / 4
        o.append(f'<line x1="{x + 6}" y1="{ty:.1f}" x2="{x + 13}" y2="{ty:.1f}" stroke="#9FB6C0" stroke-width="1.3"/>')
    return ''.join(o)


# ---------- 2.1 分子间的引力与斥力 ----------
def fig_molforce(w=980, h=430):
    extra = (_ball_grad('mf-ball', '#EAF8F5', '#BFE3DA', '#7FBFB2')
             + _lin_grad('mf-lead', '#D8DEE3', '#9AA5AD', vertical=False))
    b = [_defs([TEAL, RED, BLUE, GREEN, GRAY], extra),
         '<style>'
         '.mf-in-l{animation:mf-in-l 3.8s cubic-bezier(.45,.05,.2,1) infinite}'
         '.mf-in-r{animation:mf-in-r 3.8s cubic-bezier(.45,.05,.2,1) infinite}'
         '.mf-out-l{animation:mf-out-l 3.8s cubic-bezier(.45,.05,.2,1) infinite}'
         '.mf-out-r{animation:mf-out-r 3.8s cubic-bezier(.45,.05,.2,1) infinite}'
         '.mf-eq-l{animation:mf-eq-l 2.6s cubic-bezier(.45,.05,.2,1) infinite}'
         '.mf-eq-r{animation:mf-eq-r 2.6s cubic-bezier(.45,.05,.2,1) infinite}'
         '.mf-force{animation:mf-force 1.9s cubic-bezier(.22,1,.36,1) infinite}'
         '.mf-sway{transform-box:view-box;transform-origin:692px 336px;animation:mf-sway 4s cubic-bezier(.45,.05,.2,1) infinite alternate}'
         '@keyframes mf-in-l{0%,16%{transform:translateX(-4px)}48%{transform:translateX(7.6px)}58%,76%{transform:translateX(7px)}100%{transform:translateX(-4px)}}'
         '@keyframes mf-in-r{0%,16%{transform:translateX(4px)}48%{transform:translateX(-7.6px)}58%,76%{transform:translateX(-7px)}100%{transform:translateX(4px)}}'
         '@keyframes mf-out-l{0%,16%{transform:translateX(4px)}48%{transform:translateX(-7.6px)}58%,76%{transform:translateX(-7px)}100%{transform:translateX(4px)}}'
         '@keyframes mf-out-r{0%,16%{transform:translateX(-4px)}48%{transform:translateX(7.6px)}58%,76%{transform:translateX(7px)}100%{transform:translateX(-4px)}}'
         '@keyframes mf-eq-l{0%,100%{transform:translate(-1.6px,.5px)}26%{transform:translate(.7px,-.8px)}52%{transform:translate(1.6px,.4px)}78%{transform:translate(-.6px,.9px)}}'
         '@keyframes mf-eq-r{0%,100%{transform:translate(1.6px,-.5px)}26%{transform:translate(-.7px,.8px)}52%{transform:translate(-1.6px,-.4px)}78%{transform:translate(.6px,-.9px)}}'
         '@keyframes mf-force{0%,100%{opacity:.42}30%,62%{opacity:1}82%{opacity:.6}}'
         '@keyframes mf-sway{0%{transform:rotate(-1.15deg)}38%{transform:rotate(.2deg)}72%{transform:rotate(.85deg)}100%{transform:rotate(1.15deg)}}'
         '@media (prefers-reduced-motion:reduce){[class*="mf-"]{animation:none!important}}'
         '</style>']
    # (中心, 标题, 分子半距, 半径, 主导力色, 结论, 说明, 间距标注)
    panels = [(165, '距离较大', 58, 33, GREEN, '引力 &gt; 斥力', '分子相互吸引，靠得更近', '间距 &gt; 平衡距离'),
              (490, '距离很小', 34, 33, RED, '斥力 &gt; 引力', '分子相互排斥，难以再压缩', '间距 &lt; 平衡距离'),
              (815, '平衡距离', 44, 33, BLUE, '引力 = 斥力', '分子保持相对稳定的位置', '间距 = 平衡距离')]
    for cx, t1, half, r, col, t2, t3, dist in panels:
        b.append(_card(cx - 150, 16, 300, 254, col))
        b.append(txt(cx, 48, t1, fs=17, fill=col, weight=700))
        cy = 122
        move = {GREEN: ('mf-in-l', 'mf-in-r'), RED: ('mf-out-l', 'mf-out-r')}.get(col, ('mf-eq-l', 'mf-eq-r'))
        for k, sx in enumerate((cx - half, cx + half)):
            b.append(f'<g class="{move[k]}">' + _ball(sx, cy, r, 'mf-ball', TEAL)
                     + f'<circle cx="{sx}" cy="{cy}" r="9" fill="{TEAL}" opacity=".35"/></g>')
        # 引力（绿，指向彼此）与斥力（红，背离彼此）始终同时存在，粗细表示大小
        if col == GREEN:      # 引力占优
            b.append(f'<g class="mf-force">' + arrow(cx - half + r - 4, cy - 16, cx - 6, cy - 16, color=GREEN, w=3.4) + '</g>')
            b.append(f'<g class="mf-force">' + arrow(cx + half - r + 4, cy - 16, cx + 6, cy - 16, color=GREEN, w=3.4) + '</g>')
            b.append(f'<g class="mf-force">' + arrow(cx - 8, cy + 20, cx - half + 6, cy + 20, color=RED, w=1.6, dash='4 4') + '</g>')
            b.append(f'<g class="mf-force">' + arrow(cx + 8, cy + 20, cx + half - 6, cy + 20, color=RED, w=1.6, dash='4 4') + '</g>')
        elif col == RED:      # 斥力占优
            b.append(f'<g class="mf-force">' + arrow(cx - 6, cy - 16, cx - half - r + 14, cy - 16, color=RED, w=3.4) + '</g>')
            b.append(f'<g class="mf-force">' + arrow(cx + 6, cy - 16, cx + half + r - 14, cy - 16, color=RED, w=3.4) + '</g>')
            b.append(f'<g class="mf-force">' + arrow(cx - half - 2, cy + 20, cx - 10, cy + 20, color=GREEN, w=1.6, dash='4 4') + '</g>')
            b.append(f'<g class="mf-force">' + arrow(cx + half + 2, cy + 20, cx + 10, cy + 20, color=GREEN, w=1.6, dash='4 4') + '</g>')
        else:                 # 平衡：两力等大
            b.append(f'<g class="mf-force">' + arrow(cx - half + r - 6, cy - 16, cx - 6, cy - 16, color=GREEN, w=2.6) + '</g>')
            b.append(f'<g class="mf-force">' + arrow(cx + half - r + 6, cy - 16, cx + 6, cy - 16, color=GREEN, w=2.6) + '</g>')
            b.append(f'<g class="mf-force">' + arrow(cx - 6, cy + 20, cx - half - r + 22, cy + 20, color=RED, w=2.6) + '</g>')
            b.append(f'<g class="mf-force">' + arrow(cx + 6, cy + 20, cx + half + r - 22, cy + 20, color=RED, w=2.6) + '</g>')
        b.append(txt(cx - 96, 84, '引力', fs=13, fill=GREEN, weight=700))
        b.append(txt(cx + 96, 84, '斥力', fs=13, fill=RED, weight=700))
        # 间距双向标注（量两分子中心距）
        dy = 182
        b.append(f'<line x1="{cx - half}" y1="{cy + r + 4}" x2="{cx - half}" y2="{dy + 5}" stroke="{GRAY}" stroke-width="1" stroke-dasharray="3 3"/>')
        b.append(f'<line x1="{cx + half}" y1="{cy + r + 4}" x2="{cx + half}" y2="{dy + 5}" stroke="{GRAY}" stroke-width="1" stroke-dasharray="3 3"/>')
        b.append(arrow(cx, dy, cx - half, dy, color=GRAY, w=1.6))
        b.append(arrow(cx, dy, cx + half, dy, color=GRAY, w=1.6))
        b.append(txt(cx, dy + 24, dist, fs=13, fill=MUT))
        b.append(txt(cx, 232, t2, fs=16, fill=col, weight=700))
        b.append(txt(cx, 256, t3, fs=13.5, fill=MUT))
    # 底部：结论 + 铅柱实验（按实物：两圆柱端面压紧，下挂钩码）
    b.append(_card(15, 286, 600, 128, TEAL, '#F4FAFC'))
    b.append(txt(315, 322, '分子之间同时存在引力和斥力', fs=16, fill='#0E6E7E', weight=700))
    b.append(txt(315, 350, '只是不同距离下谁占优势不同', fs=14, fill=MUT))
    b.append(txt(315, 382, '固、液体很难压缩 → 斥力起作用', fs=13.5, fill=MUT))
    b.append(txt(315, 404, '铅柱压紧能吊重物 → 引力起作用', fs=13.5, fill=MUT))
    b.append(_card(631, 286, 334, 128, GREEN, '#FBFDFE'))
    px = 692
    for i, yy in enumerate((300, 336)):
        b.append(f'<rect x="{px - 30}" y="{yy}" width="60" height="34" rx="5" fill="url(#mf-lead)" stroke="#7E8A92" stroke-width="1.4"/>')
        b.append(f'<ellipse cx="{px}" cy="{yy + 3}" rx="28" ry="4.5" fill="#EDF1F4" opacity=".8"/>')
        b.append(f'<rect x="{px - 22}" y="{yy + 5}" width="7" height="24" rx="3.5" fill="#FFFFFF" opacity=".45"/>')
    b.append(f'<line x1="{px - 32}" y1="336" x2="{px + 32}" y2="336" stroke="{GREEN}" stroke-width="2.6" stroke-dasharray="6 4"/>')
    b.append(f'<g class="mf-sway"><path d="M {px} 370 v 8 q 0 7 -7 7" fill="none" stroke="#7E8A92" stroke-width="2.4"/>'
             f'<path d="M {px - 16} 390 h 32 l -5 18 h -22 Z" fill="#8C959C" stroke="#6E787F" stroke-width="1.2"/></g>')
    b.append(_leader(px + 30, 336, 748, 322, GREEN))
    b.append(txt(754, 318, '端面锉平、压紧后', fs=13.5, fill=MUT, anchor='start'))
    b.append(txt(754, 340, '两铅柱“粘”在一起', fs=13.5, fill=MUT, anchor='start'))
    b.append(txt(754, 372, '下挂重物也拉不开', fs=13.5, fill=GREEN, anchor='start', weight=700))
    b.append(txt(754, 394, '→ 分子间有引力', fs=13.5, fill=GREEN, anchor='start', weight=700))
    return svg(w, h, ''.join(b))


# ---------- 2.3 原子结构模型的建立 ----------
def fig_atomstory(w=1020, h=470):
    extra = (_ball_grad('as-dalton', '#DFF2EC', '#A9D8CC', '#5FA393')
             + _ball_grad('as-thomson', '#EAF1FA', '#BFD6EE', '#7FA8CF')
             + _ball_grad('as-nucleus', '#F6C98F', '#E39A3B', '#A96A14')
             + _ball_grad('as-cloud', '#E7E1F7', '#B9AEE0', '#7E6FC0'))
    b = [_defs([TEAL, BLUE, AMBER, PURPLE, RED, GRAY], extra),
         '<style>'
         '.as-hl{opacity:0;transform-box:fill-box;transform-origin:center;filter:drop-shadow(0 3px 8px rgba(34,50,59,.35));animation:as-hl 8s cubic-bezier(.22,1,.36,1) infinite}'
         '.as-lab{transform-box:fill-box;transform-origin:center;animation:as-lab 8s cubic-bezier(.22,1,.36,1) infinite}'
         '.as-next{animation:as-next 8s cubic-bezier(.22,1,.36,1) infinite}'
         '.as-orb{animation:as-spin 7s linear infinite}'
         '.as-orb2{animation:as-spin 11s linear infinite}'
         '.as-jit{animation:as-jit 3.1s cubic-bezier(.45,.05,.2,1) infinite}'
         '.as-flow{animation:as-flow 1.9s cubic-bezier(.22,1,.36,1) infinite}'
         '.as-breath{transform-box:fill-box;transform-origin:center;animation:as-breath 3.6s cubic-bezier(.45,.05,.2,1) infinite alternate}'
         '.as-alpha{filter:drop-shadow(0 0 4px rgba(178,58,44,.9));animation:as-alpha 2.4s cubic-bezier(.45,.05,.2,1) infinite}'
         '.as-alpha-t{animation:as-alpha 2.4s cubic-bezier(.45,.05,.2,1) infinite}'
         '@keyframes as-hl{0%{opacity:0;transform:scale(.992)}4%{opacity:1;transform:scale(1.005)}8%,21%{opacity:1;transform:scale(1)}27%,100%{opacity:0;transform:scale(.996)}}'
         '@keyframes as-lab{0%,100%{opacity:.55}4%,21%{opacity:1}30%{opacity:.55}}'
         '@keyframes as-next{0%,14%,100%{opacity:.28;transform:translateX(-1.5px)}22%,30%{opacity:1;transform:translateX(2.5px)}42%{opacity:.28;transform:translateX(-1.5px)}}'
         '@keyframes as-spin{to{transform:rotate(360deg)}}'
         '@keyframes as-jit{0%,100%{transform:translate(-2.4px,1.4px)}24%{transform:translate(1.2px,-2.2px)}48%{transform:translate(2.6px,.6px)}72%{transform:translate(-.8px,2.4px)}}'
         '@keyframes as-flow{0%,100%{opacity:.32}34%,64%{opacity:1}84%{opacity:.55}}'
         '@keyframes as-breath{0%,30%{transform:scale(.992)}78%,100%{transform:scale(1.018)}}'
         '@keyframes as-alpha{0%{transform:translateX(0);opacity:0}12%{opacity:1}82%{opacity:1}100%{transform:translateX(332px);opacity:0}}'
         '@media (prefers-reduced-motion:reduce){[class*="as-"]{animation:none!important}}'
         '</style>']
    stages = [
        ('1808 · 道尔顿', '实心球模型', ('原子是不可再分的', '实心球体'), TEAL),
        ('1897 · 汤姆生', '葡萄干布丁模型', ('正电荷均匀分布，电子', '像葡萄干嵌在其中'), BLUE),
        ('1911 · 卢瑟福', '核式结构模型', ('中心是很小的原子核，', '电子在核外空间运动'), AMBER),
        ('此后 · 不断修正', '电子云与分层排布', ('电子分层排布，模型随', '新证据继续完善'), PURPLE),
    ]
    for i, (who, name, note, col) in enumerate(stages):
        cx = 135 + i * 250
        b.append(_card(cx - 115, 20, 230, 262, col))
        b.append(txt(cx, 52, who, fs=14.5, fill=col, weight=700))
        cy, r = 142, 60
        if i == 0:
            b.append('<g class="as-breath">' + _ball(cx, cy, r, 'as-dalton', TEAL) + '</g>')
            b.append(txt(cx, cy + 5, '实心', fs=15, fill='#0E6E7E', weight=700))
        elif i == 1:
            b.append('<g class="as-breath" style="animation-delay:.7s">'
                     + _ball(cx, cy, r, 'as-thomson', BLUE) + '</g>')
            for dx, dy in [(-34, -30), (4, -42), (38, -14), (-14, -6), (22, 22), (-38, 24), (0, 44), (44, 38)]:
                b.append(txt(cx + dx, cy + dy + 5, '+', fs=15, fill=BLUE, weight=700, op=.65))
            for k, (dx, dy) in enumerate([(-24, -20), (18, -28), (30, 8), (-8, 18), (-34, 6), (8, -2)]):
                b.append(f'<g class="as-jit" style="animation-delay:{-k * .34:.2f}s">'
                         + _electron(cx + dx, cy + dy, 7.5, BLUE) + '</g>')
        elif i == 2:
            b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#FFFCF5" stroke="{AMBER}" stroke-width="1.6" stroke-dasharray="5 5"/>')
            for ang in (18, 78, 138):
                b.append(f'<ellipse cx="{cx}" cy="{cy}" rx="52" ry="21" fill="none" stroke="{AMBER}" stroke-width="1.3" opacity=".75" '
                         f'transform="rotate({ang} {cx} {cy})"/>')
            b.append(_ball(cx, cy, 13, 'as-nucleus', AMBER))
            els = ''.join(_electron(cx + 52 * math.cos(math.radians(ang)),
                                    cy + 21 * math.sin(math.radians(ang)) * 1.9, 7, AMBER)
                          for ang in (18, 138, 258))
            b.append(f'<g class="as-orb" style="transform-box:view-box;transform-origin:{cx}px {cy}px">{els}</g>')
            b.append(_leader(cx + 10, cy - 10, cx + 62, cy - 62, AMBER))
            b.append(txt(cx + 66, cy - 58, '原子核', fs=13, fill=AMBER, anchor='start', weight=700))
        else:
            b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#as-cloud)" opacity=".38"/>')
            for rr in (26, 44, 58):
                b.append(f'<circle cx="{cx}" cy="{cy}" r="{rr}" fill="none" stroke="{PURPLE}" stroke-width="1.2" stroke-dasharray="4 4" opacity=".7"/>')
            b.append(_ball(cx, cy, 12, 'as-nucleus', AMBER))
            inner = ''.join(_electron(cx + 26 * math.cos(math.radians(40 + k * 180)),
                                      cy + 26 * math.sin(math.radians(40 + k * 180)), 6.5, PURPLE)
                            for k in range(2))
            outer = ''.join(_electron(cx + 44 * math.cos(math.radians(k * 45 + 14)),
                                      cy + 44 * math.sin(math.radians(k * 45 + 14)), 6.5, PURPLE)
                            for k in range(8))
            b.append(f'<g class="as-orb" style="transform-box:view-box;transform-origin:{cx}px {cy}px">{inner}</g>')
            b.append(f'<g class="as-orb2" style="transform-box:view-box;transform-origin:{cx}px {cy}px">{outer}</g>')
        b.append(f'<g class="as-lab" style="animation-delay:{i * 2}s">'
                 + txt(cx, 232, name, fs=16, fill=INK, weight=700)
                 + txt(cx, 256, note[0], fs=13, fill=MUT)
                 + txt(cx, 275, note[1], fs=13, fill=MUT) + '</g>')
        b.append(f'<rect class="as-hl" style="animation-delay:{i * 2}s" x="{cx - 115}" y="20" width="230" '
                 f'height="262" rx="16" fill="none" stroke="{col}" stroke-width="3.4"/>')
        if i < 3:
            b.append(f'<g class="as-next" style="animation-delay:{i * 2 + 1.55}s">'
                     + arrow(cx + 119, cy, cx + 131, cy, color=GRAY, w=2.6) + '</g>')
    # 底部：α 粒子散射实验装置（放射源 → 金箔 → 荧光屏）
    b.append(_card(20, 300, 980, 150, AMBER, '#FFFCF5'))
    b.append(txt(48, 332, '卢瑟福 α 粒子散射实验', fs=15.5, fill='#6B5327', weight=700, anchor='start'))
    # 放射源铅盒与准直孔
    b.append(f'<rect x="58" y="372" width="54" height="52" rx="6" fill="#8C959C" stroke="#6E787F" stroke-width="1.4"/>')
    b.append(f'<rect x="66" y="380" width="8" height="36" rx="4" fill="#FFFFFF" opacity=".4"/>')
    b.append(f'<circle cx="104" cy="398" r="5" fill="#3A454D"/>')
    b.append(txt(85, 442, 'α 粒子源', fs=13, fill=MUT))
    # 金箔
    b.append(f'<rect x="292" y="356" width="7" height="76" fill="#E8C96A" stroke="{AMBER}" stroke-width="1.4"/>')
    b.append(txt(296, 444, '金箔', fs=13, fill=AMBER, weight=700))
    # 荧光屏（圆弧）
    b.append(f'<path d="M 452 348 A 118 118 0 0 1 452 440" fill="none" stroke="{BLUE}" stroke-width="5" stroke-linecap="round" opacity=".75"/>')
    b.append(txt(478, 444, '荧光屏', fs=13, fill=BLUE, weight=700, anchor='start'))
    # 绝大多数直穿
    for k, dy in enumerate((-22, -8, 6, 20)):
        b.append(f'<g class="as-flow" style="animation-delay:{-k * .4:.2f}s">'
                 + arrow(112, 398 + dy * .35, 446, 398 + dy * 1.55, color=RED, w=1.8) + '</g>')
    for k, dy in enumerate((-14, 0, 14)):
        for rr, dl in ((3, .11), (2, .22)):
            b.append(f'<circle class="as-alpha-t" style="animation-delay:{k * .8 + dl}s" '
                     f'cx="114" cy="{398 + dy}" r="{rr}" fill="{RED}" opacity="0"/>')
        b.append(f'<circle class="as-alpha" style="animation-delay:{k * .8}s" cx="114" '
                 f'cy="{398 + dy}" r="4.2" fill="{RED}" stroke="#FFFFFF" stroke-width="1.1" opacity="0"/>')
    # 极少数大角度偏转 / 弹回
    b.append(arrow(112, 392, 290, 382, color=RED, w=1.8))
    b.append(f'<g class="as-flow">' + arrow(292, 380, 372, 330, color=RED, w=2.2) + '</g>')
    b.append(arrow(112, 404, 290, 410, color=RED, w=1.8))
    b.append(f'<g class="as-flow">' + arrow(292, 412, 196, 446, color=RED, w=2.2) + '</g>')
    b.append(txt(196, 352, '绝大多数直穿', fs=13, fill=RED, weight=700))
    b.append(txt(392, 330, '极少数大角度偏转', fs=13, fill=RED, weight=700))
    b.append(txt(176, 440, '甚至被弹回', fs=13, fill=RED, weight=700))
    b.append(f'<line x1="560" y1="322" x2="560" y2="428" stroke="#EADFC4" stroke-width="1.6"/>')
    b.append(txt(584, 356, '→ 原子内部大部分是“空的”', fs=15, fill='#6B5327', anchor='start', weight=700))
    b.append(txt(584, 386, '正电荷和几乎全部质量集中在', fs=14, fill=MUT, anchor='start'))
    b.append(txt(584, 410, '体积很小的原子核上', fs=14, fill=MUT, anchor='start'))
    b.append(txt(584, 440, '新证据出现，旧模型就被修正', fs=13.5, fill=FAINT, anchor='start'))
    return svg(w, h, ''.join(b))


# ---------- 2.3 离子的形成 ----------
def fig_ion(w=1000, h=420):
    extra = (_ball_grad('ion-na', '#DCEBF7', '#9CC3E2', '#4E82B4')
             + _ball_grad('ion-cl', '#DDF0E4', '#9FD0B2', '#4E9A6E'))
    b = [_defs([BLUE, GREEN, AMBER, RED, GRAY], extra),
         '<style>'
         '.ion-orb{animation:ion-spin 9s linear infinite}'
         '.ion-orb2{animation:ion-spin 14s linear infinite}'
         '.ion-orb3{animation:ion-spin 19s linear infinite}'
         '.ion-leave{filter:drop-shadow(0 0 4px rgba(178,58,44,.85));animation:ion-leave 3.6s cubic-bezier(.45,.05,.2,1) infinite}'
         '.ion-join{filter:drop-shadow(0 0 4px rgba(44,131,85,.85));animation:ion-join 3.6s cubic-bezier(.45,.05,.2,1) infinite}'
         '.ion-trail-l{animation:ion-leave 3.6s cubic-bezier(.45,.05,.2,1) infinite}'
         '.ion-trail-j{animation:ion-join 3.6s cubic-bezier(.45,.05,.2,1) infinite}'
         '.ion-arrow{animation:ion-arrow 1.9s cubic-bezier(.22,1,.36,1) infinite}'
         '.ion-lat{animation:ion-lat 3.2s cubic-bezier(.45,.05,.2,1) infinite}'
         '.ion-badge{transform-box:fill-box;transform-origin:center;filter:drop-shadow(0 2px 4px rgba(34,50,59,.35));animation:ion-badge 2.8s cubic-bezier(.34,1.4,.5,1) infinite alternate}'
         '@keyframes ion-spin{to{transform:rotate(360deg)}}'
         '@keyframes ion-leave{0%{transform:translate(-36px,12px) scale(.8);opacity:0}16%{opacity:1}42%{transform:translate(-2px,-16px) scale(1.08)}70%,84%{transform:translate(32px,-5px) scale(1);opacity:1}100%{transform:translate(46px,-3px) scale(.85);opacity:0}}'
         '@keyframes ion-join{0%{transform:translate(-46px,-8px) scale(.8);opacity:0}16%{opacity:1}42%{transform:translate(-4px,-18px) scale(1.08)}70%,84%{transform:translate(34px,10px) scale(1);opacity:1}100%{transform:translate(48px,14px) scale(.85);opacity:0}}'
         '@keyframes ion-arrow{0%,100%{opacity:.38;transform:translateX(-1.5px)}34%,64%{opacity:1;transform:translateX(2.5px)}84%{opacity:.55}}'
         '@keyframes ion-lat{0%,100%{transform:translate(-1.4px,1px)}26%{transform:translate(.8px,-1.5px)}52%{transform:translate(1.5px,.7px)}78%{transform:translate(-.7px,1.6px)}}'
         '@keyframes ion-badge{0%,38%{transform:scale(.94)}82%,100%{transform:scale(1.07)}}'
         '@media (prefers-reduced-motion:reduce){[class*="ion-"]{animation:none!important}}'
         '</style>']
    _ion_orb = ['ion-orb', 'ion-orb2', 'ion-orb3']

    def atom(cx, cy, counts, col, grad, protons, highlight_outer=False, badge=''):
        """玻尔式结构示意：核内标质子数，各电子层电子数与真实排布一致。"""
        o = []
        radii = [36, 58, 80][:len(counts)]
        for rr in radii:
            o.append(f'<circle cx="{cx}" cy="{cy}" r="{rr}" fill="none" stroke="{col}" stroke-width="1.3" '
                     f'stroke-dasharray="4 4" opacity=".65"/>')
        o.append(_ball(cx, cy, 23, grad, col))
        o.append(txt(cx, cy + 5, f'+{protons}', fs=15, fill='#12303F', weight=800))
        for ring, n in enumerate(counts):
            rr = radii[ring]
            shell = []
            for k in range(n):
                a = -math.pi / 2 + 2 * math.pi * k / n + ring * 0.42
                ex, ey = cx + rr * math.cos(a), cy + rr * math.sin(a)
                if highlight_outer and ring == len(counts) - 1:
                    shell.append(f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="12.5" fill="none" stroke="{RED}" stroke-width="2"/>')
                shell.append(_electron(ex, ey, 7.5, col))
            o.append(f'<g class="{_ion_orb[ring]}" style="transform-box:view-box;'
                     f'transform-origin:{cx}px {cy}px">' + ''.join(shell) + '</g>')
        if badge:
            bx, by = cx + 66, cy - 66
            o.append(f'<g class="ion-badge"><circle cx="{bx}" cy="{by}" r="15" fill="{col}" '
                     f'stroke="#FFFFFF" stroke-width="2"/>'
                     + txt(bx, by + 6, badge, fs=17, fill='#FFFFFF', weight=800) + '</g>')
        return ''.join(o)

    cy = 128
    # 钠：2,8,1 → 失最外层 1 个电子 → Na+（2,8）
    b.append(atom(138, cy, [2, 8, 1], BLUE, 'ion-na', 11, highlight_outer=True))
    b.append(txt(138, 238, '钠原子 Na', fs=15, fill=INK, weight=700))
    b.append(txt(138, 262, '质子 11 · 电子 11（2,8,1）', fs=13, fill=MUT))
    b.append(f'<g class="ion-arrow">' + arrow(238, cy, 300, cy, color=RED, w=2.8) + '</g>')
    for rr, dl in ((5, .13), (3.4, .26)):
        b.append(f'<g class="ion-trail-l" style="animation-delay:{dl}s">'
                 + _electron(269, cy - 26, rr, RED) + '</g>')
    b.append(f'<g class="ion-leave">' + _electron(269, cy - 26, 7.5, RED) + '</g>')
    b.append(txt(269, cy - 48, '失去 1 个电子', fs=13.5, fill=RED, weight=700))
    b.append(atom(398, cy, [2, 8], BLUE, 'ion-na', 11, badge='+'))
    b.append(_rich(398, 238, [('钠离子 Na', 0, 15), ('+', -7, 13), ('（阳离子）', 0, 15)], fill=BLUE, weight=700))
    b.append(txt(398, 262, '质子 11 · 电子 10（2,8）', fs=13, fill=MUT))
    # 氯：2,8,7 → 得 1 个电子 → Cl-（2,8,8）
    b.append(atom(618, cy, [2, 8, 7], GREEN, 'ion-cl', 17, highlight_outer=True))
    b.append(txt(618, 238, '氯原子 Cl', fs=15, fill=INK, weight=700))
    b.append(txt(618, 262, '质子 17 · 电子 17（2,8,7）', fs=13, fill=MUT))
    b.append(f'<g class="ion-arrow">' + arrow(718, cy, 780, cy, color=GREEN, w=2.8) + '</g>')
    for rr, dl in ((5, .13), (3.4, .26)):
        b.append(f'<g class="ion-trail-j" style="animation-delay:{dl}s">'
                 + _electron(749, cy - 26, rr, GREEN) + '</g>')
    b.append(f'<g class="ion-join">' + _electron(749, cy - 26, 7.5, GREEN) + '</g>')
    b.append(txt(749, cy - 48, '得到 1 个电子', fs=13.5, fill=GREEN, weight=700))
    b.append(atom(878, cy, [2, 8, 8], GREEN, 'ion-cl', 17, badge='−'))
    b.append(_rich(878, 238, [('氯离子 Cl', 0, 15), ('−', -7, 13), ('（阴离子）', 0, 15)], fill=GREEN, weight=700))
    b.append(txt(878, 262, '质子 17 · 电子 18（2,8,8）', fs=13, fill=MUT))
    b.append(txt(500, 30, '红圈是最外层电子：钠易失、氯易得，都趋向 8 电子稳定结构', fs=13.5, fill=FAINT))
    # 底部：氯化钠晶格（Na+/Cl- 交替排列）+ 结论
    b.append(_card(30, 288, 940, 112, AMBER, '#FFFCF5'))
    for row in range(2):
        for k in range(6):
            gx, gy = 84 + k * 46, 314 + row * 42
            is_na = (k + row) % 2 == 0
            b.append(f'<g class="ion-lat" style="animation-delay:{-(k + row * 3) * .29:.2f}s">'
                     + _ball(gx, gy, 19 if is_na else 21, 'ion-na' if is_na else 'ion-cl',
                             BLUE if is_na else GREEN)
                     + _rich(gx, gy + 5, [('Na' if is_na else 'Cl', 0, 13), ('+' if is_na else '−', -6, 13)], fill='#12303F', weight=700)
                     + '</g>')
    b.append(_rich(212, 394, [('氯化钠晶体中 Na', 0, 13), ('+', -6, 13), (' 与 Cl', 0, 13), ('−', -6, 13), (' 交替排列（1∶1）', 0, 13)], fill=MUT))
    b.append(f'<line x1="392" y1="306" x2="392" y2="382" stroke="#EADFC4" stroke-width="1.6"/>')
    b.append(txt(420, 330, '带相反电荷的离子靠静电作用结合，整块晶体不显电性', fs=14.5, fill='#6B5327', anchor='start', weight=700))
    b.append(txt(420, 358, '离子＝带电的原子或原子团；失电子→阳离子，得电子→阴离子', fs=13.5, fill=MUT, anchor='start'))
    b.append(_rich(420, 384, [('常见：Na', 0, 13.5), ('+', -6, 13), ('、Mg', 0, 13.5), ('2+', -6, 13),
                              ('、Al', 0, 13.5), ('3+', -6, 13), ('、Cl', 0, 13.5), ('−', -6, 13),
                              ('、O', 0, 13.5), ('2−', -6, 13), ('、SO', 0, 13.5), ('4', 5, 13),
                              ('2−', -6, 13), ('、CO', 0, 13.5), ('3', 5, 13), ('2−', -6, 13)],
                   fill=FAINT, anchor='start'))
    return svg(w, h, ''.join(b))


# ---------- 2.4 同位素 ----------
def fig_isotope(w=960, h=390):
    extra = (_ball_grad('iso-p', '#F6C9BC', '#E08A72', '#B23A2C')
             + _ball_grad('iso-n', '#EDEFF1', '#B9C2C9', '#7E8A92')
             + _ball_grad('iso-cloud', '#EAF1FA', '#C4D9EE', '#8FB4D8'))
    b = [_defs([BLUE, AMBER, RED, TEAL, GRAY], extra),
         '<style>'
         '.iso-orb{animation:iso-spin 6.5s linear infinite}'
         '.iso-nuc{transform-box:fill-box;transform-origin:center;animation:iso-nuc 3.4s cubic-bezier(.45,.05,.2,1) infinite alternate}'
         '@keyframes iso-spin{to{transform:rotate(360deg)}}'
         '@keyframes iso-nuc{0%,32%{transform:scale(.985)}80%,100%{transform:scale(1.025)}}'
         '@media (prefers-reduced-motion:reduce){[class*="iso-"]{animation:none!important}}'
         '</style>']
    data = [('氕', '¹H', 0, '相对原子质量 ≈ 1', ''),
            ('氘', '²H', 1, '相对原子质量 ≈ 2', '重氢'),
            ('氚', '³H', 2, '相对原子质量 ≈ 3', '有放射性')]
    for i, (name, sym, n, mass, tag) in enumerate(data):
        cx = 170 + i * 310
        b.append(_card(cx - 140, 18, 280, 252, BLUE))
        b.append(txt(cx, 54, f'{name}　{sym}', fs=20, fill=BLUE, weight=800))
        if tag:
            b.append(f'<rect x="{cx + 62}" y="34" width="66" height="24" rx="12" fill="#FDF1E4" stroke="{AMBER}"/>')
            b.append(txt(cx + 95, 51, tag, fs=13, fill=AMBER, weight=700))
        cy = 146
        b.append(f'<circle cx="{cx}" cy="{cy}" r="64" fill="url(#iso-cloud)" opacity=".35"/>')
        b.append(f'<circle cx="{cx}" cy="{cy}" r="64" fill="none" stroke="{BLUE}" stroke-width="1.4" stroke-dasharray="5 5"/>')
        # 原子核：质子（红，+）与中子（灰）紧密堆积
        if n == 0:
            parts = [(0, 0, True)]
        elif n == 1:
            parts = [(-16, 0, True), (16, 0, False)]
        else:
            parts = [(0, -15, True), (-16, 13, False), (16, 13, False)]
        nuc = []
        for dx, dy, is_p in parts:
            nuc.append(_ball(cx + dx, cy + dy, 17, 'iso-p' if is_p else 'iso-n', RED if is_p else GRAY))
            if is_p:
                nuc.append(txt(cx + dx, cy + dy + 5, '+', fs=15, fill='#FFFFFF', weight=800))
        b.append(f'<g class="iso-nuc" style="animation-delay:{i * .55}s">' + ''.join(nuc) + '</g>')
        a = math.radians(-38)
        b.append(f'<g class="iso-orb" style="transform-box:view-box;transform-origin:{cx}px {cy}px">'
                 + _electron(cx + 64 * math.cos(a), cy + 64 * math.sin(a), 8, BLUE) + '</g>')
        b.append(txt(cx, 240, f'质子 1 · 中子 {n} · 电子 1', fs=14, fill=INK, weight=600))
        b.append(txt(cx, 262, mass, fs=13.5, fill=MUT))
    b.append(_card(30, 288, 900, 84, TEAL, '#F4FAFC'))
    # 图例
    lx = 70
    for grad, stroke, label in [('iso-p', RED, '质子（带正电）'), ('iso-n', GRAY, '中子（不带电）')]:
        b.append(_ball(lx, 322, 13, grad, stroke))
        b.append(txt(lx + 22, 327, label, fs=13.5, fill=MUT, anchor='start'))
        lx += 176
    b.append(_electron(lx, 322, 8, BLUE))
    b.append(txt(lx + 20, 327, '电子（带负电）', fs=13.5, fill=MUT, anchor='start'))
    b.append(txt(480, 358, '同位素：质子数相同、中子数不同的原子，属于同一种元素，化学性质几乎相同；'
                           '左上标＝质子数＋中子数', fs=13.5, fill='#0E6E7E'))
    return svg(w, h, ''.join(b))


# ---------- 2.4 元素分布与周期表 ----------
def fig_elements(w=1020, h=486):
    b = [_defs([BLUE, GREEN, AMBER, PURPLE, GRAY],
               _lin_grad('el-bar', '#5B93C4', '#2A6BA8', vertical=False)),
         '<style>'
         '.el-bar{transform-box:fill-box;transform-origin:0 50%;animation:el-bar 5.2s cubic-bezier(.22,1,.36,1) infinite}'
         '.el-cell{animation:el-cell 9.6s cubic-bezier(.22,1,.36,1) infinite}'
         '@keyframes el-bar{0%,10%{transform:scaleX(.06);opacity:.55}46%,84%{transform:scaleX(1);opacity:1}100%{transform:scaleX(.06);opacity:.55}}'
         '@keyframes el-cell{0%,100%{opacity:0}3%,10%{opacity:.9}15%{opacity:0}}'
         '@media (prefers-reduced-motion:reduce){[class*="el-"]{animation:none!important}}'
         '</style>']
    # 左：地壳含量条形图（按含量降序，其余元素合计单列）
    b.append(_card(14, 14, 428, 458, LINE))
    b.append(txt(36, 48, '地壳中主要元素的含量（质量分数）', fs=15.5, fill=INK, weight=700, anchor='start'))
    bars = [('氧 O', 48.60, BLUE), ('硅 Si', 26.30, GREEN), ('铝 Al', 7.73, AMBER),
            ('铁 Fe', 4.75, RED), ('钙 Ca', 3.45, PURPLE)]
    y = 72
    for name, v, col in bars:
        b.append(txt(36, y + 20, name, fs=14, fill='#4B6472', anchor='start', weight=600))
        b.append(f'<rect x="112" y="{y}" width="216" height="24" rx="7" fill="#EEF5F8"/>')
        bw = 216 * v / 50
        bi = bars.index((name, v, col))
        b.append(f'<g class="el-bar" style="animation-delay:{bi * .38}s">'
                 f'<rect x="112" y="{y}" width="{bw:.1f}" height="24" rx="7" fill="{col}" opacity=".85"/>'
                 f'<rect x="116" y="{y + 3}" width="{max(bw - 8, 0):.1f}" height="7" rx="3.5" fill="#FFFFFF" opacity=".35"/></g>')
        b.append(txt(120 + bw, y + 18, f'{v:.2f}%', fs=13.5, fill=col, anchor='start', weight=700))
        y += 42
    b.append(txt(36, y + 20, '其他合计', fs=14, fill='#4B6472', anchor='start', weight=600))
    b.append(f'<rect x="112" y="{y}" width="216" height="24" rx="7" fill="#EEF5F8"/>')
    bw = 216 * 9.17 / 50
    b.append(f'<rect x="112" y="{y}" width="{bw:.1f}" height="24" rx="7" fill="{GRAY}" opacity=".7" stroke="#7E8A92" stroke-dasharray="4 3"/>')
    b.append(txt(120 + bw, y + 18, '9.17%', fs=13.5, fill=MUT, anchor='start', weight=700))
    b.append(txt(36, y + 56, '含量最多的元素是氧，最多的金属是铝', fs=13.5, fill=MUT, anchor='start'))
    # 人体元素堆积条
    hy = y + 84
    b.append(txt(36, hy, '人体中含量前三：氧 65% · 碳 18% · 氢 10%', fs=14, fill=INK, anchor='start', weight=700))
    segs = [(65, BLUE, '氧 65%'), (18, GREEN, '碳 18%'), (10, AMBER, '氢 10%'), (7, GRAY, '其他')]
    sx = 36
    for v, col, label in segs:
        sw = 384 * v / 100
        b.append(f'<rect x="{sx:.1f}" y="{hy + 14}" width="{sw - 3:.1f}" height="30" rx="6" fill="{col}" opacity=".85"/>')
        if sw > 52:
            b.append(txt(sx + sw / 2, hy + 34, label, fs=13, fill='#FFFFFF', weight=700))
        sx += sw
    # 右：短式周期表（前 20 号）
    b.append(_card(458, 14, 548, 458, LINE))
    b.append(txt(482, 48, '元素周期表（前 20 号节选）', fs=15.5, fill=INK, weight=700, anchor='start'))
    # 类型：M 金属 / N 非金属 / S 类金属 / G 稀有气体
    style = {'M': (BLUE, '#E7F0F9'), 'N': (GREEN, '#E3F2EA'), 'S': (AMBER, '#FCF1DC'), 'G': (PURPLE, '#EFEBF9')}
    rows = [
        [('H', 1, 'N'), None, None, None, None, None, None, ('He', 2, 'G')],
        [('Li', 3, 'M'), ('Be', 4, 'M'), ('B', 5, 'S'), ('C', 6, 'N'), ('N', 7, 'N'), ('O', 8, 'N'), ('F', 9, 'N'), ('Ne', 10, 'G')],
        [('Na', 11, 'M'), ('Mg', 12, 'M'), ('Al', 13, 'M'), ('Si', 14, 'S'), ('P', 15, 'N'), ('S', 16, 'N'), ('Cl', 17, 'N'), ('Ar', 18, 'G')],
        [('K', 19, 'M'), ('Ca', 20, 'M'), None, None, None, None, None, None],
    ]
    ox, oy, cw, ch = 500, 92, 60, 62
    for i, hd in enumerate(['ⅠA', 'ⅡA', 'ⅢA', 'ⅣA', 'ⅤA', 'ⅥA', 'ⅦA', '0 族']):
        b.append(txt(ox + i * cw + cw / 2 - 3, oy - 12, hd, fs=13, fill=FAINT, weight=700))
    for r, row in enumerate(rows):
        b.append(txt(ox - 16, oy + r * ch + 36, str(r + 1), fs=13.5, fill=FAINT, weight=700))
        for c, cell in enumerate(row):
            x, yy = ox + c * cw, oy + r * ch
            if cell:
                sym, num, kind = cell
                col, fill = style[kind]
                b.append(f'<rect x="{x}" y="{yy}" width="{cw - 6}" height="{ch - 6}" rx="8" fill="{fill}" stroke="{col}" stroke-width="1.4"/>')
                b.append(f'<rect class="el-cell" style="animation-delay:{(num - 1) * .48:.2f}s" x="{x}" y="{yy}" '
                         f'width="{cw - 6}" height="{ch - 6}" rx="8" fill="none" stroke="{col}" '
                         f'stroke-width="3" opacity="0"/>')
                b.append(txt(x + 9, yy + 18, str(num), fs=13, fill=MUT, anchor='start', weight=600))
                b.append(txt(x + (cw - 6) / 2, yy + 44, sym, fs=21, fill=col, weight=800))
            else:
                b.append(f'<rect x="{x}" y="{yy}" width="{cw - 6}" height="{ch - 6}" rx="8" fill="#F7FAFB" stroke="#E6EDF0" stroke-dasharray="4 4"/>')
    b.append(txt(ox - 16, oy - 12, '周期', fs=13, fill=FAINT, weight=700))
    ly = oy + 4 * ch + 26
    lx = 482
    for kind, label in [('M', '金属'), ('N', '非金属'), ('S', '类金属'), ('G', '稀有气体')]:
        col, fill = style[kind]
        b.append(f'<rect x="{lx}" y="{ly - 14}" width="18" height="18" rx="5" fill="{fill}" stroke="{col}" stroke-width="1.4"/>')
        b.append(txt(lx + 26, ly, label, fs=13.5, fill=MUT, anchor='start'))
        lx += 118
    b.append(txt(732, ly + 34, '左上角数字是原子序数（＝质子数）；氢是非金属，硼、硅是类金属', fs=13, fill=FAINT))
    b.append(txt(732, ly + 58, '横行是周期（电子层数相同），纵列是族（最外层电子数相同）', fs=13.5, fill=MUT))
    return svg(w, h, ''.join(b))


# ---------- 3.2 热量与热传递 ----------
def fig_heat(w=1000, h=460):
    extra = (_lin_grad('ht-hot', '#F6C98F', '#E8833B')
             + _lin_grad('ht-cold', '#CFE7F5', '#7FB7D8'))
    b = [_defs([RED, BLUE, AMBER, GREEN, GRAY], extra),
         '<style>'
         '.ht-flow{animation:ht-flow 1.7s cubic-bezier(.22,1,.36,1) infinite}'
         '.ht-conv{stroke-dasharray:6 6;filter:drop-shadow(0 0 2px rgba(178,58,44,.65));animation:ht-conv 1s linear infinite}'
         '.ht-conv-r{stroke-dasharray:6 6;filter:drop-shadow(0 0 2px rgba(42,107,168,.6));animation:ht-conv-r 1.35s linear infinite}'
         '.ht-curve{stroke-dasharray:640;filter:drop-shadow(0 1.5px 2px rgba(34,50,59,.3));animation:ht-draw 7.6s cubic-bezier(.45,.05,.2,1) infinite}'
         '.ht-pt{transform-box:fill-box;transform-origin:center;animation:ht-pt 7.6s cubic-bezier(.34,1.4,.5,1) infinite}'
         '.ht-eq{animation:ht-eq 7.6s cubic-bezier(.22,1,.36,1) infinite}'
         '.ht-rise{filter:drop-shadow(0 0 3px rgba(232,131,59,.85));animation:ht-rise 2.6s cubic-bezier(.45,.05,.2,1) infinite}'
         '.ht-sink{animation:ht-sink 3.2s cubic-bezier(.45,.05,.2,1) infinite}'
         '.ht-lab{animation:ht-lab 7.6s cubic-bezier(.22,1,.36,1) infinite}'
         '@keyframes ht-flow{0%,100%{opacity:.32}34%,64%{opacity:1}84%{opacity:.55}}'
         '@keyframes ht-conv{to{stroke-dashoffset:-12}}'
         '@keyframes ht-conv-r{to{stroke-dashoffset:12}}'
         '@keyframes ht-draw{0%,6%{stroke-dashoffset:640}52%,90%{stroke-dashoffset:0}100%{stroke-dashoffset:640}}'
         '@keyframes ht-pt{0%,10%{opacity:0;transform:scale(.4)}24%{opacity:1;transform:scale(1.35)}32%,90%{opacity:1;transform:scale(1)}100%{opacity:0;transform:scale(.6)}}'
         '@keyframes ht-eq{0%,44%{opacity:0}60%,90%{opacity:1}100%{opacity:0}}'
         '@keyframes ht-rise{0%{transform:translate(0,0) scale(.75);opacity:0}20%{opacity:.95}56%{transform:translate(2.6px,-34px) scale(1)}100%{transform:translate(-2px,-66px) scale(1.18);opacity:0}}'
         '@keyframes ht-sink{0%{transform:translate(0,-8px);opacity:0}24%{opacity:.8}100%{transform:translate(2px,30px);opacity:0}}'
         '@keyframes ht-lab{0%,100%{opacity:.6}18%,62%{opacity:1}86%{opacity:.6}}'
         '@media (prefers-reduced-motion:reduce){[class*="ht-"]{animation:none!important}}'
         '</style>']
    # 左：嵌套烧杯实验装置
    b.append(_card(14, 14, 404, 332, LINE))
    b.append(txt(36, 46, '热水与冷水的热传递实验', fs=15.5, fill=INK, weight=700, anchor='start'))
    b.append(_beaker('ht-big', 74, 116, 284, 196, 196, 'ht-cold'))
    b.append(_beaker('ht-small', 146, 96, 140, 168, 140, 'ht-hot'))
    b.append(_thermo(216, 62, 196, RED, level=.78))
    b.append(_thermo(112, 84, 252, BLUE, level=.30))
    # 热由热水经杯壁传向冷水（传导）；杯内虚线环流为对流示意
    b.append(f'<g class="ht-flow">' + arrow(150, 226, 104, 226, color=RED, w=2.8) + '</g>')
    b.append(f'<g class="ht-flow">' + arrow(282, 226, 328, 226, color=RED, w=2.8) + '</g>')
    b.append(f'<path class="ht-conv" d="M 216 248 q -34 -6 -36 -44 q -1 -30 20 -44" fill="none" '
             f'stroke="{RED}" stroke-width="2.2" opacity=".65" marker-end="url(#ah-{RED.strip("#")})"/>')
    b.append(f'<path class="ht-conv" d="M 216 248 q 34 -6 36 -44 q 1 -30 -20 -44" fill="none" '
             f'stroke="{RED}" stroke-width="2.2" opacity=".65" marker-end="url(#ah-{RED.strip("#")})"/>')
    b.append(f'<path class="ht-conv-r" d="M 112 292 q -26 -34 -12 -70" fill="none" '
             f'stroke="{BLUE}" stroke-width="2.2" opacity=".6" marker-end="url(#ah-{BLUE.strip("#")})"/>')
    b.append(f'<path class="ht-conv-r" d="M 322 292 q 26 -34 12 -70" fill="none" '
             f'stroke="{BLUE}" stroke-width="2.2" opacity=".6" marker-end="url(#ah-{BLUE.strip("#")})"/>')
    for k, dx in enumerate((-30, -6, 20, 42)):  # 热水内热微粒上浮（对流的微观示意）
        b.append(f'<circle class="ht-rise" style="animation-delay:{k * .62}s" cx="{216 + dx}" '
                 f'cy="246" r="{3.6 + k % 2}" fill="#E8833B" opacity="0"/>')
    for k, dx in enumerate((-118, 112)):  # 冷水侧微粒下沉
        b.append(f'<circle class="ht-sink" style="animation-delay:{k * 1.5}s" cx="{216 + dx}" '
                 f'cy="222" r="3.4" fill="{BLUE}" opacity="0"/>')
    b.append(txt(232, 84, '温度计', fs=13, fill=MUT, anchor='start'))
    b.append(_leader(286, 150, 336, 128, RED))
    b.append('<g class="ht-lab">' + txt(340, 124, '热水', fs=14, fill=RED, anchor='start', weight=700)
             + txt(340, 146, '放热', fs=13, fill=RED, anchor='start') + '</g>')
    b.append(_leader(96, 250, 48, 282, BLUE))
    b.append('<g class="ht-lab" style="animation-delay:1.9s">'
             + txt(44, 306, '冷水吸热', fs=14, fill=BLUE, anchor='start', weight=700) + '</g>')
    b.append(txt(216, 334, '小烧杯浸在大烧杯中，每 1 min 记录一次温度', fs=13, fill=FAINT))
    # 右：温度—时间曲线
    b.append(_card(434, 14, 552, 332, LINE))
    b.append(txt(458, 46, '温度随时间的变化', fs=15.5, fill=INK, weight=700, anchor='start'))
    ox, oy, x2, y2 = 512, 296, 940, 84
    for t in (20, 40, 60, 80):
        gy = oy - (t - 10) / 80 * (oy - y2)
        b.append(f'<line x1="{ox}" y1="{gy:.1f}" x2="{x2}" y2="{gy:.1f}" stroke="#E6EEF2" stroke-width="1.2"/>')
        b.append(txt(ox - 10, gy + 5, str(t), fs=13, fill=FAINT, anchor='end'))
    for m in range(0, 11, 2):
        gx = ox + m / 10 * (x2 - ox)
        b.append(txt(gx, oy + 24, str(m), fs=13, fill=FAINT))
    b.append(f'<line x1="{ox}" y1="{oy}" x2="{x2}" y2="{oy}" stroke="#B9C9D2" stroke-width="1.8"/>')
    b.append(f'<line x1="{ox}" y1="{oy}" x2="{ox}" y2="{y2}" stroke="#B9C9D2" stroke-width="1.8"/>')
    b.append(txt(ox - 10, y2 - 8, '温度/℃', fs=13, fill=MUT, anchor='end'))
    b.append(txt(x2, oy + 46, '时间/min', fs=13, fill=MUT, anchor='end'))
    def pt(minute, temp):
        return (ox + minute / 10 * (x2 - ox), oy - (temp - 10) / 80 * (oy - y2))
    hot = [pt(m, 45 + 35 * math.exp(-m / 2.6)) for m in range(11)]
    cold = [pt(m, 45 - 25 * math.exp(-m / 2.6)) for m in range(11)]
    for pts, col in [(hot, RED), (cold, BLUE)]:
        d = 'M ' + ' L '.join(f'{x:.1f} {y:.1f}' for x, y in pts)
        b.append(f'<path class="ht-curve" d="{d}" fill="none" stroke="{col}" stroke-width="3" stroke-linejoin="round"/>')
        for k, (x, y) in enumerate(pts[::2]):
            b.append(f'<circle class="ht-pt" style="animation-delay:{k * .6:.2f}s" cx="{x:.1f}" cy="{y:.1f}" '
                     f'r="4" fill="#FFFFFF" stroke="{col}" stroke-width="2.2"/>')
    ey = pt(0, 45)[1]
    b.append(f'<line class="ht-eq" x1="{pt(6, 45)[0]:.1f}" y1="{ey:.1f}" x2="{x2}" y2="{ey:.1f}" stroke="{GRAY}" stroke-width="1.6" stroke-dasharray="6 5"/>')
    b.append(txt(880, ey - 14, '热平衡（温度相同）', fs=13.5, fill=MUT, weight=700))
    b.append(txt(pt(0, 80)[0] + 8, pt(0, 80)[1] - 12, '热水 80℃ 放热降温', fs=13.5, fill=RED, anchor='start', weight=700))
    b.append(txt(pt(0, 20)[0] + 8, pt(0, 20)[1] + 24, '冷水 20℃ 吸热升温', fs=13.5, fill=BLUE, anchor='start', weight=700))
    # 底部结论
    b.append(_card(14, 360, 972, 86, AMBER, '#FFFCF4'))
    b.append(txt(500, 394, '热量 Q：物体吸收或放出热的多少，单位焦耳（J）、千焦（kJ）；不能说物体“含有热量”',
                 fs=14.5, fill='#6B5327', weight=700))
    b.append(txt(500, 424, '同种物质升高相同温度：质量越大吸热越多；同一物体：温度变化越大，吸（放）热越多',
                 fs=13.5, fill=MUT))
    return svg(w, h, ''.join(b))


# ---------- 3.3 温度对物质性质的影响 ----------
def fig_temp(w=1000, h=436):
    extra = (_lin_grad('tp-cold', '#CFE7F5', '#8FC3E2')
             + _lin_grad('tp-hot', '#F8D9AE', '#EEA15C')
             + _lin_grad('tp-rail', '#C9D2D8', '#8C959C', vertical=False))
    b = [_defs([AMBER, RED, BLUE, GREEN, GRAY], extra),
         '<style>'
         '.tp-cube{transform-box:fill-box;transform-origin:center;animation:tp-cube 5s cubic-bezier(.45,.05,.2,1) infinite}'
         '.tp-fast{filter:drop-shadow(0 0 2.5px rgba(255,255,255,.9));animation:tp-fast 1.7s cubic-bezier(.45,.05,.2,1) infinite}'
         '.tp-slow{animation:tp-slow 4.4s cubic-bezier(.45,.05,.2,1) infinite}'
         '.tp-bub{animation:tp-bub 2.8s cubic-bezier(.45,.05,.2,1) infinite}'
         '.tp-bub-fast{animation:tp-bub 1.35s cubic-bezier(.45,.05,.2,1) infinite}'
         '.tp-steam{animation:tp-steam 2.8s cubic-bezier(.45,.05,.2,1) infinite}'
         '.tp-flow{animation:tp-flow 1.7s cubic-bezier(.22,1,.36,1) infinite}'
         '.tp-rail{animation:tp-rail 4.4s cubic-bezier(.45,.05,.2,1) infinite}'
         '@keyframes tp-cube{0%,18%{transform:scale(1) rotate(0)}58%,82%{transform:scale(.7) translateY(3.4px) rotate(2.5deg)}100%{transform:scale(1)}}'
         '@keyframes tp-fast{0%,100%{transform:translate(-5px,4px)}22%{transform:translate(3px,-5.5px)}46%{transform:translate(6px,2.5px)}70%{transform:translate(-3.5px,-4px)}}'
         '@keyframes tp-slow{0%,100%{transform:translate(-2px,1.5px)}30%{transform:translate(1.2px,-2px)}58%{transform:translate(2.2px,.8px)}82%{transform:translate(-1px,2.2px)}}'
         '@keyframes tp-bub{0%{transform:translate(0,8px) scale(.7);opacity:0}26%{opacity:.95}58%{transform:translate(2.4px,-24px) scale(1)}84%{opacity:.9}100%{transform:translate(-1.8px,-48px) scale(1.22);opacity:0}}'
         '@keyframes tp-steam{0%{transform:translate(0,8px);opacity:.18}38%{opacity:.95}68%{transform:translate(2.6px,-6px)}100%{transform:translate(-2px,-14px);opacity:.15}}'
         '@keyframes tp-flow{0%,100%{opacity:.32;transform:translateX(-1.5px)}34%,64%{opacity:1;transform:translateX(2.5px)}84%{opacity:.55}}'
         '@keyframes tp-rail{0%,20%{transform:translateX(5px)}56%,82%{transform:translateX(-5px)}100%{transform:translateX(5px)}}'
         '@media (prefers-reduced-motion:reduce){[class*="tp-"]{animation:none!important}}'
         '</style>']
    b.append(txt(500, 34, '同一种物质，温度改变时性质也会改变', fs=16, fill=INK, weight=700))
    panels = [('溶解性', GREEN, ('温度升高，蔗糖溶解得', '更快，溶解得也更多'), '例：热水冲糖水更快'),
              ('反应快慢', RED, ('温度升高，化学反应', '通常加快；降温则变慢'), '例：冰箱保鲜、夏食易腐'),
              ('状态与体积', BLUE, ('温度改变可引起物态', '变化，也会热胀冷缩'), '例：铁轨之间留缝隙')]
    for i, (name, col, note, ex) in enumerate(panels):
        x = 20 + i * 330
        b.append(_card(x, 52, 310, 298, col))
        b.append(txt(x + 155, 86, name, fs=17, fill=col, weight=700))
        if i == 0:
            # 冷/热水两杯：冷水杯底留糖块，热水糖已溶、溶液均匀
            b.append(_beaker('tp-b1', x + 26, 116, 112, 108, 152, 'tp-cold'))
            b.append(_beaker('tp-b2', x + 172, 116, 112, 108, 152, 'tp-hot'))
            for k, (dx, dy) in enumerate([(52, 204), (78, 210), (104, 204)]):
                b.append(f'<rect class="tp-cube" style="animation-delay:{-k * 1.1:.2f}s" x="{x + dx}" y="{dy}" '
                         f'width="20" height="16" rx="3" fill="#FFFFFF" stroke="{BLUE}" stroke-width="1.4"/>')
            for k in range(5):  # 冷水里已溶的少量微粒：运动慢
                b.append(f'<circle class="tp-slow" style="animation-delay:{-k * .7:.2f}s" '
                         f'cx="{x + 52 + k * 18}" cy="{172 + (k % 2) * 16}" r="3.2" fill="#FFFFFF" opacity=".8"/>')
            for k in range(9):  # 热水里微粒：运动快、溶解多
                b.append(f'<circle class="tp-fast" style="animation-delay:{-k * .17:.2f}s" '
                         f'cx="{x + 192 + (k % 3) * 30}" cy="{168 + (k // 3) * 20}" r="3.6" fill="#FFFFFF" opacity=".85"/>')
            b.append(_thermo(x + 252, 96, 168, RED, level=.8))
            b.append(txt(x + 82, 248, '冷水：溶解慢', fs=13.5, fill=BLUE, weight=700))
            b.append(txt(x + 228, 248, '热水：溶解快', fs=13.5, fill=AMBER, weight=700))
        elif i == 1:
            # 两支试管反应冒泡：低温少泡、高温多泡
            for j, (tx, ncol, bubbles) in enumerate([(x + 62, BLUE, 3), (x + 196, RED, 11)]):
                b.append(f'<path d="M {tx} 108 L {tx} 206 Q {tx} 226 {tx + 24} 226 Q {tx + 48} 226 {tx + 48} 206 L {tx + 48} 108" '
                         f'fill="#F2F9FC" fill-opacity=".6" stroke="#8FA9B5" stroke-width="2"/>')
                b.append(f'<path d="M {tx + 3} 150 L {tx + 3} 206 Q {tx + 3} 223 {tx + 24} 223 Q {tx + 45} 223 {tx + 45} 206 L {tx + 45} 150 Z" '
                         f'fill="{ncol}" opacity=".28"/>')
                b.append(f'<ellipse cx="{tx + 24}" cy="108" rx="24" ry="5" fill="none" stroke="#8FA9B5" stroke-width="2"/>')
                for k in range(bubbles):
                    bx = tx + 12 + (k * 17) % 26
                    by = 212 - (k * 13) % 56
                    cls = 'tp-bub' if j == 0 else 'tp-bub-fast'
                    b.append(f'<circle class="{cls}" style="animation-delay:{-k * .33:.2f}s" cx="{bx}" cy="{by}" '
                             f'r="{3 + k % 3}" fill="#FFFFFF" opacity=".9" stroke="{ncol}"/>')
            b.append(txt(x + 86, 248, '低温：反应慢', fs=13.5, fill=BLUE, weight=700))
            b.append(txt(x + 220, 248, '高温：反应快', fs=13.5, fill=RED, weight=700))
        else:
            # 冰→水→水蒸气 + 铁轨热胀（轨枕、轨头、缝隙变小）
            b.append(f'<path d="M {x + 30} 132 l 14 -14 h 34 l -14 14 Z" fill="#EAF4FA" stroke="{BLUE}" stroke-width="1.6"/>'
                     f'<rect x="{x + 30}" y="132" width="34" height="34" fill="#CFE7F5" stroke="{BLUE}" stroke-width="1.6"/>'
                     f'<path d="M {x + 64} 132 l 14 -14 v 34 l -14 14 Z" fill="#A9CFE8" stroke="{BLUE}" stroke-width="1.6"/>')
            b.append(txt(x + 58, 186, '冰', fs=14, fill=BLUE, weight=700))
            b.append(f'<g class="tp-flow">' + arrow(x + 96, 146, x + 122, 146, color=RED, w=2.4) + '</g>')
            b.append(f'<path d="M {x + 150} 118 q 20 26 20 40 a 20 18 0 1 1 -40 0 q 0 -14 20 -40 Z" fill="url(#tp-cold)" stroke="{BLUE}" stroke-width="1.6"/>')
            b.append(txt(x + 150, 186, '水', fs=14, fill=BLUE, weight=700))
            b.append(f'<g class="tp-flow">' + arrow(x + 182, 146, x + 208, 146, color=RED, w=2.4) + '</g>')
            for k in range(3):
                sx = x + 228 + k * 22
                b.append(f'<path class="tp-steam" style="animation-delay:{-k * .8:.2f}s" '
                         f'd="M {sx} 168 q -8 -14 0 -26 q 8 -12 0 -24" fill="none" stroke="{GRAY}" stroke-width="2.4" stroke-linecap="round"/>')
            b.append(txt(x + 250, 186, '水蒸气', fs=14, fill=MUT, weight=700))
            for k in range(5):
                b.append(f'<rect x="{x + 30 + k * 56}" y="222" width="34" height="10" rx="3" fill="#A98A68"/>')
            b.append(f'<rect x="{x + 24}" y="206" width="118" height="13" rx="4" fill="url(#tp-rail)" stroke="#6E787F"/>')
            b.append(f'<rect class="tp-rail" x="{x + 150}" y="206" width="118" height="13" rx="4" fill="url(#tp-rail)" stroke="#6E787F"/>')
            b.append(arrow(x + 128, 196, x + 142, 196, color=RED, w=2.4))
            b.append(arrow(x + 164, 196, x + 150, 196, color=RED, w=2.4))
            b.append(txt(x + 146, 248, '受热伸长，轨缝变小', fs=13.5, fill=RED, weight=700))
        b.append(txt(x + 155, 282, note[0], fs=14, fill='#3A5563'))
        b.append(txt(x + 155, 304, note[1], fs=14, fill='#3A5563'))
        b.append(txt(x + 155, 332, ex, fs=13.5, fill=col, weight=600))
    b.append(_card(90, 364, 820, 58, GREEN, '#F7FCF8'))
    b.append(txt(500, 390, '描述性质要说明温度条件；探究时也要控制温度相同（控制变量）', fs=14, fill='#2C8355', weight=700))
    b.append(txt(500, 412, '温度变了，溶解性、反应快慢、状态与体积都可能改变', fs=13, fill=MUT))
    return svg(w, h, ''.join(b))


# ---------- 3.1 测量密度 ----------
def fig_density(w=1000, h=470):
    extra = (_lin_grad('dn-water', '#CFE7F5', '#8FC3E2')
             + _ball_grad('dn-stone', '#D5DBE0', '#A7B0B8', '#75818A')
             + _lin_grad('dn-brass', '#EFD28A', '#C79A3B'))
    b = [_defs([BLUE, AMBER, GREEN, TEAL, GRAY], extra),
         '<style>'
         '.dn-hl{opacity:0;transform-box:fill-box;transform-origin:center;filter:drop-shadow(0 3px 8px rgba(34,50,59,.32));animation:dn-hl 10s cubic-bezier(.22,1,.36,1) infinite}'
         '.dn-ptr{transform-box:view-box;transform-origin:172px 168px;animation:dn-ptr 5.2s cubic-bezier(.45,.05,.2,1) infinite}'
         '.dn-pan{animation:dn-pan 5.2s cubic-bezier(.45,.05,.2,1) infinite}'
         '.dn-pan-r{animation:dn-pan-r 5.2s cubic-bezier(.45,.05,.2,1) infinite}'
         '.dn-dip{animation:dn-dip 5.4s cubic-bezier(.45,.05,.2,1) infinite}'
         '.dn-ripple{transform-box:fill-box;transform-origin:center;animation:dn-ripple 5.4s cubic-bezier(.22,1,.36,1) infinite}'
         '.dn-men{animation:dn-men 2.8s cubic-bezier(.45,.05,.2,1) infinite alternate}'
         '.dn-formula{transform-box:fill-box;transform-origin:center;filter:drop-shadow(0 2px 5px rgba(14,110,126,.35));animation:dn-formula 10s cubic-bezier(.34,1.4,.5,1) infinite}'
         '@keyframes dn-hl{0%{opacity:0;transform:scale(.993)}3%{opacity:1;transform:scale(1.004)}7%,17%{opacity:1;transform:scale(1)}21%,100%{opacity:0;transform:scale(.997)}}'
         '@keyframes dn-ptr{0%{transform:rotate(-3.8deg)}16%{transform:rotate(3.1deg)}32%{transform:rotate(-2.3deg)}48%{transform:rotate(1.5deg)}64%{transform:rotate(-.8deg)}80%,92%{transform:rotate(0)}100%{transform:rotate(-3.8deg)}}'
         '@keyframes dn-pan{0%{transform:translateY(-2.4px)}16%{transform:translateY(1.9px)}32%{transform:translateY(-1.4px)}48%{transform:translateY(.9px)}64%{transform:translateY(-.5px)}80%,92%{transform:translateY(0)}100%{transform:translateY(-2.4px)}}'
         '@keyframes dn-pan-r{0%{transform:translateY(2.4px)}16%{transform:translateY(-1.9px)}32%{transform:translateY(1.4px)}48%{transform:translateY(-.9px)}64%{transform:translateY(.5px)}80%,92%{transform:translateY(0)}100%{transform:translateY(2.4px)}}'
         '@keyframes dn-dip{0%,14%{transform:translateY(-14px)}46%{transform:translateY(1.6px)}56%{transform:translateY(-.8px)}64%,86%{transform:translateY(0)}100%{transform:translateY(-14px)}}'
         '@keyframes dn-ripple{0%,40%{transform:scale(.35);opacity:0}52%{opacity:.85}78%,100%{transform:scale(1.5);opacity:0}}'
         '@keyframes dn-men{0%,30%{transform:translateY(-1.3px);opacity:.65}78%,100%{transform:translateY(1.3px);opacity:1}}'
         '@keyframes dn-formula{0%,76%{transform:scale(1)}83%{transform:scale(1.065)}89%{transform:scale(.995)}93%,97%{transform:scale(1.03)}100%{transform:scale(1)}}'
         '@media (prefers-reduced-motion:reduce){[class*="dn-"]{animation:none!important}}'
         '</style>']
    _dn_hl = lambda x, y, w, h, col, d: (
        f'<rect class="dn-hl" style="animation-delay:{d}s" x="{x}" y="{y}" width="{w}" height="{h}" '
        f'rx="16" fill="none" stroke="{col}" stroke-width="3.2" opacity="0"/>')

    def stone(cx, cy, s=1.0):
        pts = [(-30, 14), (-26, -6), (-12, -18), (6, -22), (24, -12), (30, 4), (22, 15), (-8, 17)]
        d = 'M ' + ' L '.join(f'{cx + dx * s:.0f} {cy + dy * s:.0f}' for dx, dy in pts) + ' Z'
        return (f'<path d="{d}" fill="url(#dn-stone)" stroke="#6E787F" stroke-width="1.6" stroke-linejoin="round"/>'
                f'<path d="M {cx - 18 * s:.0f} {cy - 6 * s:.0f} L {cx - 2 * s:.0f} {cy - 14 * s:.0f} L {cx + 12 * s:.0f} {cy - 4 * s:.0f}" '
                f'fill="none" stroke="#FFFFFF" stroke-width="2.2" opacity=".45"/>'
                f'<circle cx="{cx + 10 * s:.0f}" cy="{cy + 6 * s:.0f}" r="{3 * s:.0f}" fill="#6E787F" opacity=".5"/>'
                f'<circle cx="{cx - 12 * s:.0f}" cy="{cy + 8 * s:.0f}" r="{2.4 * s:.0f}" fill="#6E787F" opacity=".5"/>')

    # ① 托盘天平（底座、立柱、横梁、吊盘、指针标尺、游码、平衡螺母）
    b.append(_card(14, 52, 316, 306, LINE))
    b.append(txt(36, 86, '① 用天平测质量 m', fs=15, fill=BLUE, weight=700, anchor='start'))
    b.append(f'<rect x="52" y="318" width="240" height="14" rx="5" fill="#C9CBCE" stroke="#9AA0A6"/>')
    b.append(f'<rect x="66" y="332" width="26" height="8" rx="3" fill="#9AA0A6"/>')
    b.append(f'<rect x="252" y="332" width="26" height="8" rx="3" fill="#9AA0A6"/>')
    b.append(f'<path d="M 160 318 L 172 168 L 184 318 Z" fill="#D7DCE1" stroke="#9AA0A6"/>')
    b.append(f'<line x1="56" y1="164" x2="288" y2="164" stroke="#8C959C" stroke-width="7" stroke-linecap="round"/>')
    for k in range(9):  # 横梁刻度（游码移动范围）
        gx = 196 + k * 9
        b.append(f'<line x1="{gx}" y1="158" x2="{gx}" y2="170" stroke="#FFFFFF" stroke-width="1.4"/>')
    b.append(f'<rect x="222" y="152" width="16" height="24" rx="4" fill="{BLUE}"/>')
    b.append(txt(230, 142, '游码', fs=13, fill=BLUE, weight=700))
    for ex in (52, 292):  # 平衡螺母
        b.append(f'<circle cx="{ex}" cy="164" r="9" fill="url(#dn-brass)" stroke="#A9793F" stroke-width="1.4"/>')
    b.append(f'<rect x="140" y="258" width="64" height="30" rx="6" fill="#FFFFFF" stroke="#B8C4CC" stroke-width="1.4"/>')
    for k in range(5):
        tx = 148 + k * 12
        b.append(f'<line x1="{tx}" y1="264" x2="{tx}" y2="{276 if k == 2 else 272}" stroke="{"#B23A2C" if k == 2 else "#8FA3AD"}" stroke-width="1.8"/>')
    b.append(f'<g class="dn-ptr"><line x1="172" y1="168" x2="172" y2="262" stroke="{BLUE}" stroke-width="3"/>'
             f'<path d="M 172 270 l -6 -11 l 12 0 Z" fill="{BLUE}"/></g>')
    b.append(txt(172, 306, '指针指中央刻度线', fs=13, fill=MUT))
    for px in (84, 260):  # 吊盘：三根吊线 + 盘（两盘反相微动，示意趋于平衡）
        cls = 'dn-pan' if px == 84 else 'dn-pan-r'
        b.append(f'<g class="{cls}"><line x1="{px}" y1="164" x2="{px - 36}" y2="216" stroke="#9AA0A6" stroke-width="1.6"/>'
                 f'<line x1="{px}" y1="164" x2="{px + 36}" y2="216" stroke="#9AA0A6" stroke-width="1.6"/>'
                 f'<path d="M {px - 40} 216 h 80 q -8 24 -40 24 q -32 0 -40 -24 Z" fill="#E4E8EC" stroke="#9AA0A6" stroke-width="1.6"/></g>')
    b.append(f'<g class="dn-pan">' + stone(84, 202, 0.92) + '</g>')
    b.append(txt(84, 262, '左物：石块', fs=13, fill=MUT, weight=600))
    for k, (ww, hh, lab) in enumerate([(30, 30, '50'), (24, 24, '20'), (18, 18, '10')]):
        wx = 232 + k * 27
        b.append(f'<g class="dn-pan-r"><rect x="{wx}" y="{216 - hh}" width="{ww - 4}" height="{hh}" rx="3" fill="url(#dn-brass)" stroke="#A9793F" stroke-width="1.2"/>'
                 f'<circle cx="{wx + (ww - 4) / 2:.0f}" cy="{212 - hh}" r="4.5" fill="url(#dn-brass)" stroke="#A9793F"/>'
                 + txt(wx + (ww - 4) / 2, 216 - hh / 2 + 5, lab, fs=13, fill='#6B5327', weight=700) + '</g>')
    b.append(txt(260, 262, '右码：砝码（g）', fs=13, fill=MUT, weight=600))

    b.append(_dn_hl(14, 52, 316, 306, BLUE, 0))
    # ② 量筒排水法（刻度、凹液面、细线系石块浸没）
    b.append(_card(346, 52, 300, 306, LINE))
    b.append(txt(368, 86, '② 用量筒测体积 V', fs=15, fill=AMBER, weight=700, anchor='start'))
    gx, gw, gy, gh = 442, 104, 122, 200
    b.append(f'<path d="M {gx} {gy} L {gx} {gy + gh - 14} Q {gx} {gy + gh} {gx + 16} {gy + gh} '
             f'L {gx + gw - 16} {gy + gh} Q {gx + gw} {gy + gh} {gx + gw} {gy + gh - 14} L {gx + gw} {gy}" '
             f'fill="#F2F9FC" fill-opacity=".55" stroke="#8FA9B5" stroke-width="2.2"/>')
    b.append(f'<path d="M {gx + 3} 176 L {gx + 3} {gy + gh - 14} Q {gx + 3} {gy + gh - 3} {gx + 16} {gy + gh - 3} '
             f'L {gx + gw - 16} {gy + gh - 3} Q {gx + gw - 3} {gy + gh - 3} {gx + gw - 3} {gy + gh - 14} L {gx + gw - 3} 176 Z" '
             f'fill="url(#dn-water)" opacity=".85"/>')
    b.append(f'<path class="dn-men" d="M {gx + 3} 176 Q {gx + gw / 2} 186 {gx + gw - 3} 176" fill="none" stroke="{BLUE}" stroke-width="2.4"/>')
    b.append(f'<line x1="{gx - 34}" y1="228" x2="{gx + gw + 6}" y2="228" stroke="{BLUE}" stroke-width="1.6" stroke-dasharray="6 4"/>')
    b.append(f'<text x="{gx - 40}" y="233" text-anchor="end" font-size="15" font-weight="700" fill="{BLUE}">V<tspan dy="4" font-size="13">1</tspan></text>')
    b.append(_leader(gx + gw - 4, 180, gx + gw + 34, 158, BLUE))
    b.append(f'<text x="{gx + gw + 38}" y="154" font-size="15" font-weight="800" fill="{BLUE}">V<tspan dy="4" font-size="13">2</tspan><tspan dy="-4"> = 70</tspan></text>')
    b.append(txt(gx + gw + 38, 178, '放入石块后', fs=13, fill=MUT, anchor='start'))
    b.append(txt(gx - 40, 208, '原水面', fs=13, fill=MUT, anchor='end'))
    b.append(txt(gx - 40, 252, '50 mL', fs=13, fill=BLUE, anchor='end', weight=600))
    for k, val in enumerate([80, 60, 40, 20]):
        ty = 150 + k * 52
        b.append(f'<line x1="{gx}" y1="{ty}" x2="{gx + 20}" y2="{ty}" stroke="#7E97A3" stroke-width="1.8"/>')
        b.append(txt(gx + 26, ty + 5, str(val), fs=13, fill=MUT, anchor='start'))
        for j in range(1, 5):
            b.append(f'<line x1="{gx}" y1="{ty + j * 10.4:.1f}" x2="{gx + 11}" y2="{ty + j * 10.4:.1f}" stroke="#A9BEC8" stroke-width="1.2"/>')
    b.append(f'<line x1="{gx + 72}" y1="{gy - 6}" x2="{gx + 66}" y2="262" stroke="#8A6D3B" stroke-width="1.8" stroke-dasharray="5 3"/>')
    b.append(f'<ellipse class="dn-ripple" cx="{gx + 62}" cy="182" rx="34" ry="6" fill="none" '
             f'stroke="{BLUE}" stroke-width="2.2" opacity="0"/>')
    b.append(f'<g class="dn-dip">' + stone(gx + 62, 288, 0.95) + '</g>')
    b.append(_rich(496, 348, [('石块浸没，V = V', 0, 13.5), ('2', 4, 13), (' − V', 0, 13.5),
                              ('1', 4, 13), (' = 20 cm', 0, 13.5), ('3', -6, 13)], fill=MUT))
    b.append(txt(496, 112, '读数时视线与凹液面最低处相平', fs=13, fill=FAINT))

    b.append(_dn_hl(346, 52, 300, 306, AMBER, 2))
    # ③ 公式与例算
    b.append(_card(662, 52, 324, 306, TEAL, '#F7FBFC'))
    b.append(txt(824, 92, '③ 代入公式算密度', fs=15, fill=TEAL, weight=700))
    b.append(f'<text class="dn-formula" x="824" y="162" text-anchor="middle" font-size="42" font-weight="800" fill="{TEAL}">ρ = m / V</text>')
    b.append(txt(824, 196, '单位：kg/m³ 或 g/cm³', fs=14, fill=MUT))
    b.append(txt(824, 220, '1 g/cm³ = 1×10³ kg/m³', fs=14, fill=MUT))
    b.append(f'<line x1="696" y1="238" x2="952" y2="238" stroke="#CFE0E4" stroke-width="1.4"/>')
    b.append(txt(824, 268, '例：m = 54 g，V = 20 cm³', fs=14.5, fill='#3A5563'))
    b.append(txt(824, 298, 'ρ = 54 ÷ 20 = 2.7 g/cm³', fs=16, fill=TEAL, weight=800))
    b.append(f'<rect x="712" y="312" width="224" height="32" rx="9" fill="#E9F4F6"/>')
    b.append(txt(824, 333, '对照密度表：可能是铝', fs=13.5, fill='#0E6E7E', weight=600))
    b.append(_dn_hl(662, 52, 324, 306, TEAL, 8))
    # 底部步骤条
    steps = ['天平测质量 m', '量筒读 V1', '浸没石块读 V2', 'V = V2 − V1', '算 ρ = m/V']
    sx = 14
    for i, s in enumerate(steps):
        sw = 182
        b.append(f'<rect x="{sx}" y="378" width="{sw}" height="40" rx="12" fill="#F4FAFC" stroke="{LINE}"/>')
        b.append(f'<rect class="dn-hl" style="animation-delay:{i * 2}s" x="{sx}" y="378" width="{sw}" '
                 f'height="40" rx="12" fill="none" stroke="{TEAL}" stroke-width="2.8"/>')
        b.append(f'<circle cx="{sx + 24}" cy="398" r="12" fill="{TEAL}"/>')
        b.append(txt(sx + 24, 403, str(i + 1), fs=13.5, fill='#FFFFFF', weight=800))
        b.append(txt(sx + 44, 403, s, fs=13.5, fill='#3A5563', anchor='start', weight=600))
        if i < len(steps) - 1:
            b.append(arrow(sx + sw + 3, 398, sx + sw + 15, 398, color=TEAL, w=2.4))
        sx += sw + 18
    b.append(txt(500, 450, '先测质量再测体积：石块沾水后质量偏大，算出的密度会偏大', fs=13.5, fill=FAINT))
    return svg(w, h, ''.join(b))
