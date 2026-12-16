# -*- coding: utf-8 -*-
"""第四章配图（整章重做）：地球结构 / 地形变化 / 土壤形成 / 根茎运输 / 吸水全图。

设计语言（与旧版完全不同）：
- 地貌用「晕渲」画法：西北受光面亮、东南背光面暗 + 等高线，山体有立体感；
- 岩层/土壤用波状层带 + 颗粒斑点 + 节理/裂隙纹理，不用平色块；
- 植物用分枝根系（递归侧根 + 根毛）、叶脉（主脉+侧脉）、茎节；
- 水流用渐变河带 + 流动虚线 + 泡沫点，物质流用带拖尾的粒子；
- 动画分阶段：每图一个主循环，阶段标签/高亮环与过程同步依次点亮，
  循环含停顿；prefers-reduced-motion 时全部停用。
- 每个可点选部位包一层 <g data-part="中文名">，标签与图形同组。
- 科学口径不变：地球圈层半径按真比例（地核≈55%R、内核≈19%R），
  地壳/岩石圈真比例不足 1~3 px，放大绘制并在图内注明；所有文字 ≥13。
"""
import math

from figbase import (AMBER, BLUE, GREEN, GRAY, INK, LINE, PAPER, PURPLE, RED, SOFT, TEAL,
                     arrow, box, defs, multi, sp, svg, txt)

MUT = '#52676F'        # 次要文字
EARTHY = '#8C7A5B'
DARK = '#22323B'

# ---------------------------------------------------------------- 动画
# 主循环 10s：阶段高亮窗口 0~16% 点亮、22% 后熄灭，靠 animation-delay 依次排开。
_STYLE = """<style>
.fe-stage{opacity:.42;animation:fe-stage 10s cubic-bezier(.22,1,.36,1) infinite}
@keyframes fe-stage{0%{opacity:.42}4%,16%{opacity:1}24%,100%{opacity:.42}}
.fe-ring{opacity:0;transform-box:fill-box;transform-origin:center;animation:fe-ring 10s cubic-bezier(.22,1,.36,1) infinite}
@keyframes fe-ring{0%{opacity:0;transform:scale(.94)}5%,16%{opacity:.95;transform:scale(1.015)}24%,100%{opacity:0;transform:scale(1.05)}}
.fe-flow{stroke-dasharray:2.5 9;animation:fe-dash .8s linear infinite}
.fe-flow-slow{stroke-dasharray:7 8;animation:fe-dash 1.6s linear infinite}
@keyframes fe-dash{to{stroke-dashoffset:-46}}
.fe-rise{filter:drop-shadow(0 0 3px rgba(42,107,168,.85));animation:fe-rise var(--dur,3.2s) cubic-bezier(.45,.05,.35,1) infinite}
@keyframes fe-rise{0%{transform:translateY(0);opacity:0}14%{opacity:1}82%{opacity:1}100%{transform:translateY(var(--dy,-120px));opacity:0}}
.fe-fall{filter:drop-shadow(0 0 3px rgba(185,114,19,.85));animation:fe-fall var(--dur,3.2s) cubic-bezier(.45,.05,.35,1) infinite}
@keyframes fe-fall{0%{transform:translateY(0);opacity:0}14%{opacity:1}82%{opacity:1}100%{transform:translateY(var(--dy,120px));opacity:0}}
.fe-drift{animation:fe-drift var(--dur,3s) cubic-bezier(.45,.05,.35,1) infinite}
@keyframes fe-drift{0%{transform:translate(0,0);opacity:0}20%{opacity:1}100%{transform:translate(var(--dx,40px),var(--dy,-24px));opacity:0}}
.fe-sway{transform-box:fill-box;transform-origin:50% 100%;animation:fe-sway 4.4s cubic-bezier(.45,.05,.2,1) infinite alternate}
@keyframes fe-sway{0%{transform:rotate(-2.4deg)}45%{transform:rotate(.6deg)}100%{transform:rotate(2.4deg)}}
.fe-pulse{transform-box:fill-box;transform-origin:center;animation:fe-pulse 2.6s cubic-bezier(.34,1.4,.5,1) infinite alternate}
@keyframes fe-pulse{0%,35%{transform:scale(.82);opacity:.6}85%,100%{transform:scale(1.18);opacity:1}}
.fe-breathe{transform-box:fill-box;transform-origin:center;animation:fe-breathe 4.6s cubic-bezier(.45,.05,.2,1) infinite alternate}
@keyframes fe-breathe{0%{transform:scale(.994);opacity:.78}100%{transform:scale(1.008);opacity:1}}
.fe-spin{transform-box:view-box;animation:fe-spin 36s linear infinite}
@keyframes fe-spin{to{transform:rotate(360deg)}}
.fe-squeeze{transform-box:fill-box;transform-origin:center;animation:fe-squeeze 5s cubic-bezier(.45,.05,.2,1) infinite}
@keyframes fe-squeeze{0%,20%{transform:scaleX(1.012)}55%,78%{transform:scaleX(.958)}100%{transform:scaleX(1.012)}}
.fe-push-l{animation:fe-push-l 5s cubic-bezier(.22,1,.36,1) infinite}
@keyframes fe-push-l{0%,20%{transform:translateX(-6px);opacity:.5}55%,78%{transform:translateX(7px);opacity:1}100%{transform:translateX(-6px);opacity:.5}}
.fe-push-r{animation:fe-push-r 5s cubic-bezier(.22,1,.36,1) infinite}
@keyframes fe-push-r{0%,20%{transform:translateX(6px);opacity:.5}55%,78%{transform:translateX(-7px);opacity:1}100%{transform:translateX(6px);opacity:.5}}
.fe-slip-u{animation:fe-slip-u 5s cubic-bezier(.45,.05,.2,1) infinite}
@keyframes fe-slip-u{0%,24%{transform:translateY(3px)}48%{transform:translateY(-6px)}56%,80%{transform:translateY(-5px)}100%{transform:translateY(3px)}}
.fe-slip-d{animation:fe-slip-d 5s cubic-bezier(.45,.05,.2,1) infinite}
@keyframes fe-slip-d{0%,24%{transform:translateY(-3px)}48%{transform:translateY(6px)}56%,80%{transform:translateY(5px)}100%{transform:translateY(-3px)}}
.fe-drop{animation:fe-drop 2.2s cubic-bezier(.5,0,.8,.4) infinite}
@keyframes fe-drop{0%{transform:translateY(-16px);opacity:0}28%{opacity:1}70%{transform:translateY(2px);opacity:1}82%{transform:translateY(-3px)}92%,100%{transform:translateY(0);opacity:.9}}
.fe-rain{filter:drop-shadow(0 0 2.5px rgba(42,107,168,.6));animation:fe-rain 1.9s cubic-bezier(.5,0,.8,.4) infinite}
@keyframes fe-rain{0%{transform:translateY(-12px) scaleY(.9);opacity:0}24%{opacity:1}80%{transform:translateY(58px) scaleY(1.12);opacity:.95}100%{transform:translateY(70px) scaleY(.6);opacity:0}}
.fe-grow-x{transform-box:fill-box;transform-origin:0 50%;animation:fe-grow-x 5s cubic-bezier(.45,.05,.2,1) infinite}
@keyframes fe-grow-x{0%,18%{transform:scaleX(.78);opacity:.6}58%,82%{transform:scaleX(1.06);opacity:1}100%{transform:scaleX(.78);opacity:.6}}
.fe-vapor{animation:fe-vapor 3s cubic-bezier(.45,.05,.2,1) infinite}
@keyframes fe-vapor{0%{transform:translate(0,9px);opacity:0}32%{opacity:.85}100%{transform:translate(-2px,-19px);opacity:0}}
.fe-shimmer{animation:fe-shimmer 5.2s cubic-bezier(.45,.05,.2,1) infinite alternate}
@keyframes fe-shimmer{0%{opacity:.35}100%{opacity:.8}}
@media (prefers-reduced-motion:reduce){[class*="fe-"]{animation:none!important}}
</style>"""


# ---------------------------------------------------------------- 基础件
def _defs(prefix, grads=(), patterns=()):
    """grads: [(id, kind, stops)] kind='r'径向/'l'竖直线性/'h'水平线性；
    patterns: [(id, w, h, inner)]。id 全部带图前缀防同页冲突。"""
    out = ['<defs>']
    for gid, kind, stops in grads:
        if kind == 'r':
            out.append(f'<radialGradient id="{prefix}-{gid}" cx="36%" cy="32%" r="82%">')
        elif kind == 'h':
            out.append(f'<linearGradient id="{prefix}-{gid}" x1="0" y1="0" x2="1" y2="0">')
        else:
            out.append(f'<linearGradient id="{prefix}-{gid}" x1="0" y1="0" x2="0" y2="1">')
        for off, col in stops:
            out.append(f'<stop offset="{off}" stop-color="{col}"/>')
        out.append('</radialGradient>' if kind == 'r' else '</linearGradient>')
    for pid, pw, ph, inner in patterns:
        out.append(f'<pattern id="{prefix}-{pid}" width="{pw}" height="{ph}" '
                   f'patternUnits="userSpaceOnUse">{inner}</pattern>')
    out.append(f'<filter id="{prefix}-sh" x="-30%" y="-30%" width="160%" height="160%">'
               f'<feDropShadow dx="0" dy="3" stdDeviation="3.5" flood-color="{DARK}" '
               f'flood-opacity=".16"/></filter>')
    out.append('</defs>')
    return ''.join(out)


def _rng(seed):
    """确定性伪随机（LCG），保证每次构建纹理一致。"""
    s = seed % 2147483647 or 1
    while True:
        s = s * 48271 % 2147483647
        yield s / 2147483647


def _speckle(x, y, w, h, n, seed, cols, rmin=1.0, rmax=2.6, op=.5):
    """颗粒斑点纹理（岩层/土壤/树皮）。调用方负责 clip 到形状内。"""
    g, out = _rng(seed), []
    for _ in range(n):
        cx, cy = x + next(g) * w, y + next(g) * h
        r = rmin + next(g) * (rmax - rmin)
        out.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r:.1f}" '
                   f'fill="{cols[int(next(g) * len(cols)) % len(cols)]}" opacity="{op}"/>')
    return ''.join(out)


def _wavy(x0, x1, y, amp, wl, phase=0.0):
    """波状线路径（层理面），返回 d 串的 L 段序列。"""
    pts, x = [], x0
    while x < x1:
        x = min(x + wl / 2, x1)
        pts.append(f'L {x:.0f} {y + amp * math.sin(phase + (x - x0) / wl * math.pi):.0f}')
    return ' '.join(pts)


def _band(x0, x1, y, thick, amp, wl, fill, phase=0.0, stroke='none', sw=1):
    """一条波状岩层带（上下界面同相位弯曲）。"""
    top = _wavy(x0, x1, y, amp, wl, phase)
    bot = ' '.join(
        f'L {x:.0f} {y + thick + amp * math.sin(phase + (x - x0) / wl * math.pi):.0f}'
        for x in range(int(x1), int(x0) - 1, -max(int(wl / 2), 1)))
    return (f'<path d="M {x0} {y} {top} L {x1} {y + thick} {bot} Z" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')


def _leader(ax, ay, tx, ty, col, side=1):
    """折线引线：锚点圆点 → 水平 → 竖直 → 标签，side=1 标签在右。"""
    mx = ax + (tx - ax) * .58
    return (f'<path d="M {ax} {ay} L {mx:.0f} {ay} L {mx:.0f} {ty - 4} L {tx - 7 * side} {ty - 4}" '
            f'fill="none" stroke="{col}" stroke-width="1.3"/>'
            f'<circle cx="{ax}" cy="{ay}" r="6.4" fill="{col}" opacity=".16"/>'
            f'<circle cx="{ax}" cy="{ay}" r="3.2" fill="#fff" stroke="{col}" stroke-width="1.8"/>')


def _card(x, y, w, h, col, fill='#FFFFFF', prefix=''):
    f = f' filter="url(#{prefix}-sh)"' if prefix else ''
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="13" fill="{fill}" '
            f'stroke="{col}" stroke-width="1.3"{f}/>')


def _pill(cx, cy, text, col, delay=None, fs=13.5):
    """阶段标签胶囊；delay 非空时参与分阶段高亮（主循环 10s）。"""
    w = 26 + fs * sum(1.0 if ord(c) > 0x2E7F else .58 for c in text)
    cls = f' class="fe-stage" style="animation-delay:{delay}s"' if delay is not None else ''
    return (f'<g{cls}><rect x="{cx - w / 2:.0f}" y="{cy - 14}" width="{w:.0f}" height="28" '
            f'rx="14" fill="#FFFFFF" stroke="{col}" stroke-width="1.5"/>'
            + txt(cx, cy + 5, text, fs=fs, fill=col, weight=700) + '</g>')


def _leaf(x, y, ln, ang, fill, vein='#2C6B45', wid=.42):
    """一片叶：叶形 + 主脉 + 侧脉，(x,y) 为叶柄端，ang 为指向角（度）。"""
    wdt = ln * wid
    body = (f'<path d="M 0 0 Q {ln * .45:.0f} {-wdt:.0f} {ln} 0 Q {ln * .45:.0f} {wdt * .82:.0f} 0 0 Z" '
            f'fill="{fill}" stroke="{vein}" stroke-width="1.4"/>'
            f'<path d="M 2 0 L {ln - 3} 0" stroke="{vein}" stroke-width="1.7"/>')
    for k in range(1, 5):
        vx = ln * k / 5
        vy = wdt * .62 * math.sin(math.pi * k / 5)
        body += (f'<path d="M {vx:.0f} 0 Q {vx + ln * .09:.0f} {-vy * .7:.0f} {vx + ln * .16:.0f} {-vy:.0f} '
                 f'M {vx:.0f} 0 Q {vx + ln * .09:.0f} {vy * .55:.0f} {vx + ln * .16:.0f} {vy * .8:.0f}" '
                 f'fill="none" stroke="{vein}" stroke-width="1" opacity=".75"/>')
    return f'<g transform="translate({x} {y}) rotate({ang})">{body}</g>'


def _roots(x, y, ang, ln, wid, depth, seed, col='#A9793F'):
    """递归分枝根系：主根渐细、侧根斜出、末端根毛。ang 向下为 90°。"""
    g = _rng(seed)
    out = []

    def rec(px, py, a, length, width, dep):
        rad = math.radians(a)
        bend = (next(g) - .5) * 26
        mx, my = px + length * .55 * math.cos(rad), py + length * .55 * math.sin(rad)
        ex = px + length * math.cos(math.radians(a + bend))
        ey = py + length * math.sin(math.radians(a + bend))
        out.append(f'<path d="M {px:.0f} {py:.0f} Q {mx:.0f} {my:.0f} {ex:.0f} {ey:.0f}" '
                   f'fill="none" stroke="{col}" stroke-width="{width:.1f}" stroke-linecap="round"/>')
        if dep <= 0:
            for s in (-1, 1):  # 根毛
                ha = math.radians(a + bend + s * 52)
                out.append(f'<path d="M {ex:.0f} {ey:.0f} l {7 * math.cos(ha):.0f} {7 * math.sin(ha):.0f}" '
                           f'stroke="{col}" stroke-width="1" opacity=".8"/>')
            return
        rec(ex, ey, a + bend + (next(g) - .5) * 14, length * .72, max(width * .68, .9), dep - 1)
        for s in (-1, 1):
            if next(g) < .82:
                rec(mx, my, a + s * (30 + next(g) * 22), length * (.42 + next(g) * .2),
                    max(width * .5, .8), dep - 1)

    rec(x, y, ang, ln, wid, depth)
    return ''.join(out)


def _mountain(x0, x1, peak_x, peak_y, base_y, light, shade, seed=7, snow=False):
    """晕渲山体：受光/背光两面 + 山脊线 + 等高线弧 + 岩屑斑点。"""
    hgt = base_y - peak_y
    ridge = [(x0, base_y), (x0 + (peak_x - x0) * .34, base_y - hgt * .42),
             (x0 + (peak_x - x0) * .52, base_y - hgt * .58),
             (x0 + (peak_x - x0) * .74, base_y - hgt * .8), (peak_x, peak_y),
             (peak_x + (x1 - peak_x) * .3, base_y - hgt * .72),
             (peak_x + (x1 - peak_x) * .48, base_y - hgt * .6),
             (peak_x + (x1 - peak_x) * .72, base_y - hgt * .34), (x1, base_y)]
    left = ' '.join(f'L {x:.0f} {y:.0f}' for x, y in ridge[1:5])
    right = ' '.join(f'L {x:.0f} {y:.0f}' for x, y in ridge[5:])
    out = [f'<path d="M {x0} {base_y} {left} L {peak_x} {base_y} Z" fill="{light}"/>',
           f'<path d="M {peak_x} {peak_y} {right} L {peak_x} {base_y} Z" fill="{shade}"/>']
    for k in range(1, 4):  # 等高线（两侧坡面）
        t = k / 4
        ly, ry = peak_y + (base_y - peak_y) * t, peak_y + (base_y - peak_y) * (t + .06)
        lx = peak_x - (peak_x - x0) * t
        rx = peak_x + (x1 - peak_x) * (t + .06)
        out.append(f'<path d="M {lx:.0f} {ly:.0f} Q {peak_x} {ly - 7:.0f} {rx:.0f} {ry:.0f}" '
                   f'fill="none" stroke="#4E6B3A" stroke-width="1.2" opacity=".32"/>')
    out.append(_speckle(x0 + 8, peak_y + 16, x1 - x0 - 16, base_y - peak_y - 22,
                        26, seed, ['#FFFFFF', '#4E6B3A'], .8, 1.9, .18))
    if snow:
        out.append(f'<path d="M {peak_x - 17} {peak_y + 24} L {peak_x} {peak_y} L {peak_x + 16} {peak_y + 22} '
                   f'L {peak_x + 6} {peak_y + 17} L {peak_x - 2} {peak_y + 25} L {peak_x - 9} {peak_y + 16} Z" '
                   f'fill="#FFFFFF" opacity=".95"/>')
    return ''.join(out)


def _river(pts, w0=7, col='#2A6BA8'):
    """河带：深蓝底带 + 浅色流动虚线 + 泡沫点。pts 为折线点列。"""
    d = f'M {pts[0][0]} {pts[0][1]}'
    for i in range(1, len(pts) - 1):
        mx, my = (pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2
        d += f' Q {pts[i][0]} {pts[i][1]} {mx:.0f} {my:.0f}'
    d += f' L {pts[-1][0]} {pts[-1][1]}'
    out = [f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w0}" stroke-linecap="round"/>',
           f'<path class="fe-flow" d="{d}" fill="none" stroke="#BFE0F2" '
           f'stroke-width="{max(w0 * .34, 2):.1f}" stroke-linecap="round"/>']
    for i, (x, y) in enumerate(pts[1:-1]):
        out.append(f'<circle class="fe-pulse" style="animation-delay:{i * .5}s" cx="{x}" cy="{y}" '
                   f'r="2.2" fill="#FFFFFF" opacity=".9"/>')
    return ''.join(out)


def _particles(x, y, n, dy, col, dur=3.2, step=.8, r=4.2, cls='fe-rise'):
    """带拖尾的物质流粒子列。"""
    out = []
    for k in range(n):
        for rr, dl in ((r * .55, .16), (r * .34, .3)):
            out.append(f'<circle class="{cls}" style="--dy:{dy}px;--dur:{dur}s;'
                       f'animation-delay:{k * step + dl:.2f}s" cx="{x}" cy="{y}" r="{rr:.1f}" '
                       f'fill="{col}" opacity="0"/>')
        out.append(f'<circle class="{cls}" style="--dy:{dy}px;--dur:{dur}s;'
                   f'animation-delay:{k * step:.2f}s" cx="{x}" cy="{y}" r="{r}" fill="{col}" '
                   f'stroke="#FFFFFF" stroke-width="1.2" opacity="0"/>')
    return ''.join(out)


# ================================================================ 4.1 地球结构
def fig_earth(w=1000, h=520):
    b = [defs(AMBER, RED, BLUE, GREEN, PURPLE), _STYLE,
         _defs('e', [('ocean', 'r', [('0%', '#8FC3E2'), ('62%', '#3E7FA8'), ('100%', '#26587E')]),
                     ('mantle', 'r', [('0%', '#F2C184'), ('68%', '#DE9A52'), ('100%', '#BC7434')]),
                     ('core', 'r', [('0%', '#F6B26B'), ('62%', '#DF7434'), ('100%', '#AC421F')]),
                     ('inner', 'r', [('0%', '#FFE9B0'), ('100%', '#EEA12E')]),
                     ('land', 'l', [('0%', '#9CC47A'), ('100%', '#6E9A4E')]),
                     ('sky', 'l', [('0%', '#DCEFF8'), ('100%', '#F4FAFC')])])]
    cx, cy, R = 246, 264, 188
    r_core, r_inner = R * 3480 / 6371, R * 1220 / 6371   # 真比例 ≈103 / ≈36

    # ---- 左：地球剖切（东南 1/4 扇区露出内部）----
    b.append(f'<ellipse cx="{cx + 8}" cy="{cy + R + 24}" rx="{R * .8:.0f}" ry="14" fill="{DARK}" opacity=".13"/>')
    b.append(f'<g data-part="大气圈"><circle class="fe-shimmer" cx="{cx}" cy="{cy}" r="{R + 15}" fill="none" '
             f'stroke="{BLUE}" stroke-width="11" opacity=".5"/>'
             f'<circle cx="{cx}" cy="{cy}" r="{R + 6}" fill="none" stroke="{BLUE}" stroke-width="1.8" '
             f'opacity=".4" stroke-dasharray="3 6"/></g>')
    b.append(f'<defs><clipPath id="e-globe"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath></defs>')
    b.append(f'<g data-part="水圈"><circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#e-ocean)"/></g>')
    b.append('<g clip-path="url(#e-globe)">')
    # 大陆（非洲—欧亚轮廓的风格化还原，带海岸描边与地形斑点）
    b.append('<g data-part="陆地">'
             '<path d="M 118 150 q 26 -34 66 -30 q 34 4 40 30 q 4 20 -14 30 q 18 8 14 30 '
             'q -4 26 -24 48 q -16 20 -30 34 q -12 12 -22 2 q -10 -12 -2 -34 q 6 -18 -6 -30 '
             'q -14 -14 -16 -38 q -2 -26 -6 -42 Z" fill="url(#e-land)" stroke="#557F3A" stroke-width="1.8"/>'
             '<path d="M 128 318 q 30 -14 52 4 q 18 16 8 40 q -8 22 -26 44 q -14 18 -26 12 '
             'q -12 -8 -8 -34 q 2 -22 -8 -36 q -8 -18 8 -30 Z" '
             'fill="url(#e-land)" stroke="#557F3A" stroke-width="1.8"/>'
             + _speckle(96, 84, 320, 300, 70, 31, ['#557F3A', '#C9A24A', '#FFFFFF'], .8, 2.0, .28)
             + '</g>')
    for d in ('M 78 222 q 62 -18 122 -6', 'M 196 392 q 62 14 118 0', 'M 96 128 q 48 -14 92 -4'):
        b.append(f'<path d="{d}" fill="none" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round" opacity=".5"/>')
    b.append(f'<ellipse cx="{cx - 84}" cy="{cy - 108}" rx="78" ry="40" fill="#FFFFFF" opacity=".2" '
             f'transform="rotate(-32 {cx - 84} {cy - 108})"/>')
    b.append('</g>')

    def sector(r, fill, stroke, sw=2):
        return (f'<path d="M {cx} {cy} L {cx + r:.0f} {cy} A {r:.0f} {r:.0f} 0 0 0 {cx} {cy - r:.0f} Z" '
                f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    def ring_sector(r_out, r_in, fill, op=1):
        return (f'<path d="M {cx + r_out:.0f} {cy} A {r_out:.0f} {r_out:.0f} 0 0 0 {cx} {cy - r_out:.0f} '
                f'L {cx} {cy - r_in:.0f} A {r_in:.0f} {r_in:.0f} 0 0 1 {cx + r_in:.0f} {cy} Z" '
                f'fill="{fill}" opacity="{op}"/>')

    # 地幔（含对流环流箭头）→ 软流层 → 外核 → 内核 → 地壳边
    b.append(f'<g data-part="地幔">{sector(R, "url(#e-mantle)", "#A9793F")}'
             + _speckle(cx + 8, cy - R + 22, R - 30, R - 30, 60, 47, ['#BC7434', '#F6D9A8'], .9, 2.2, .35)
             + '</g>')
    for (ax, ay, a0, a1) in ((cx + 112, cy - 68, 200, 520), (cx + 58, cy - 124, 20, 340)):
        pts = []
        for k in range(13):
            t = math.radians(a0 + (a1 - a0) * k / 12)
            pts.append(f'{ax + 26 * math.cos(t):.0f} {ay + 20 * math.sin(t):.0f}')
        b.append(f'<path class="fe-flow-slow" d="M {" L ".join(pts)}" fill="none" stroke="#FFF3D6" '
                 f'stroke-width="2.2" stroke-linecap="round" opacity=".55"/>')
    b.append(f'<g data-part="软流层">{ring_sector(R - 6, R - 20, "#C94F2E", .5)}</g>')
    b.append(f'<g data-part="外核">{sector(r_core, "url(#e-core)", "#9E3B1E")}'
             + _speckle(cx + 6, cy - r_core + 10, r_core - 16, r_core - 16, 34, 59, ['#FFD9A0', '#9E3B1E'], .9, 2.2, .4)
             + '</g>')
    b.append(f'<g data-part="内核">{sector(r_inner, "url(#e-inner)", "#B97213")}</g>')
    b.append(f'<g data-part="地壳">{ring_sector(R, R - 6, "#5F4A26")}</g>')
    b.append(f'<g data-part="岩石圈">{ring_sector(R, R - 13, "none")}'
             f'<path d="M {cx + R} {cy} A {R} {R} 0 0 0 {cx} {cy - R}" fill="none" stroke="{GREEN}" '
             f'stroke-width="2.4" stroke-dasharray="7 5"/></g>')
    b.append(f'<path d="M {cx} {cy} L {cx + R} {cy} M {cx} {cy} L {cx} {cy - R}" stroke="#FFF3D6" '
             f'stroke-width="1.6" opacity=".85"/>')
    # 地震波：震源在地表，波线穿地幔、在核幔边界折射（分阶段点亮）
    ex, ey = cx - 140, cy - 125
    b.append(f'<g data-part="地震波"><circle class="fe-pulse" cx="{ex}" cy="{ey}" r="7" fill="{RED}" opacity=".35"/>'
             f'<path d="M {ex - 7} {ey - 7} l 14 14 M {ex + 7} {ey - 7} l -14 14" stroke="{RED}" stroke-width="3" stroke-linecap="round"/>')
    for k, (qx, qy, tx, ty) in enumerate(((cx - 40, cy - 96, cx + 96, cy - 66),
                                          (cx - 84, cy + 30, cx + 44, cy - 128))):
        b.append(f'<path class="fe-flow" style="animation-delay:{k * .3}s" '
                 f'd="M {ex} {ey} Q {qx} {qy} {tx} {ty}" fill="none" stroke="{RED}" '
                 f'stroke-width="2.2" opacity=".75"/>')
    b.append('</g>')
    b.append(txt(ex - 6, ey - 22, '震源', fs=13, fill=RED, weight=700))
    b.append(txt(cx - 132, cy - R - 30, '大气圈', fs=14, fill=BLUE, weight=700))

    # ---- 中：内部圈层标签列（引线锚点各落本层，分阶段依次高亮）----
    labels = [
        ('地壳', '大陆 30~40 km · 海洋数 km', cx + 140, cy - 122, EARTHY),
        ('地幔', '至深度 2890 km · 上部有软流层', cx + 98, cy - 96, '#A9793F'),
        ('岩石圈', '地壳＋地幔顶部 · 厚约 100 km', cx + 162, cy - 74, GREEN),
        ('外核', '液态铁镍 · 2890~5150 km', cx + 52, cy - 52, RED),
        ('内核', '固态铁镍 · 半径约 1220 km', cx + 16, cy - 16, AMBER),
    ]
    for i, (name, note, ax, ay, col) in enumerate(labels):
        ty = 116 + i * 78
        b.append(f'<g data-part="{name}标签" class="fe-stage" style="animation-delay:{i * 2}s">'
                 + _leader(ax, ay, 478, ty, col)
                 + txt(478, ty, name, fs=16, fill=col, weight=700, anchor='start')
                 + txt(478, ty + 23, note, fs=13, fill=MUT, anchor='start') + '</g>')
    b.append(_pill(580, 62, '内部圈层 · 靠地震波探测', RED))

    # ---- 右：外部圈层剖面小景（天空—海洋—陆地—生物—土壤）----
    x0, y0, ww = 742, 44, 226
    b.append(_card(x0, y0, ww, 402, BLUE, '#FFFFFF', 'e'))
    b.append(f'<defs><clipPath id="e-ext"><rect x="{x0 + 2}" y="{y0 + 2}" width="{ww - 4}" height="398" rx="12"/></clipPath></defs>')
    b.append('<g clip-path="url(#e-ext)">')
    b.append(f'<rect x="{x0}" y="{y0}" width="{ww}" height="150" fill="url(#e-sky)"/>')
    b.append(f'<circle cx="{x0 + 186}" cy="{y0 + 44}" r="19" fill="#F6C453" stroke="#D99A26" stroke-width="2"/>')
    b.append(f'<g class="fe-spin" style="transform-origin:{x0 + 186}px {y0 + 44}px">')
    for k in range(8):
        a = k * math.pi / 4
        b.append(f'<path d="M {x0 + 186 + 24 * math.cos(a):.0f} {y0 + 44 + 24 * math.sin(a):.0f} '
                 f'L {x0 + 186 + 32 * math.cos(a):.0f} {y0 + 44 + 32 * math.sin(a):.0f}" '
                 f'stroke="#D99A26" stroke-width="2.4" stroke-linecap="round"/>')
    b.append('</g>')
    for (qx, qy, qs) in ((52, 52, 1), (118, 86, .8)):
        b.append(f'<g fill="#FFFFFF" opacity=".92"><ellipse cx="{x0 + qx}" cy="{y0 + qy}" rx="{30 * qs:.0f}" ry="{13 * qs:.0f}"/>'
                 f'<ellipse cx="{x0 + qx + 20 * qs:.0f}" cy="{y0 + qy + 4}" rx="{22 * qs:.0f}" ry="{10 * qs:.0f}"/></g>')
    # 陆地山丘（晕渲）+ 海洋 + 土壤层 + 植物
    b.append(f'<g data-part="岩石圈（外部）">'
             + _mountain(x0 + 96, x0 + ww + 6, x0 + 168, y0 + 168, y0 + 268, '#B9CBA0', '#7E9A63', seed=13)
             + f'<path d="M {x0} {y0 + 268} L {x0 + ww} {y0 + 268} L {x0 + ww} {y0 + 402} L {x0} {y0 + 402} Z" fill="#8A6F4D"/>'
             + _band(x0, x0 + ww, y0 + 300, 26, 4, 56, '#6E5638', phase=1)
             + _band(x0, x0 + ww, y0 + 340, 30, 5, 64, '#9A7E57', phase=3)
             + _speckle(x0 + 6, y0 + 272, ww - 12, 124, 90, 71, ['#5A4630', '#C9B18A'], .8, 2.2, .5)
             + '</g>')
    b.append(f'<g data-part="水圈（外部）"><path d="M {x0} {y0 + 224} q 28 -10 56 0 q 28 10 56 0 '
             f'L {x0 + 112} {y0 + 268} L {x0} {y0 + 268} Z" fill="#4E93BE" opacity=".92"/>'
             f'<path class="fe-flow" d="M {x0 + 6} {y0 + 240} q 24 -8 48 0 q 24 8 48 0" fill="none" '
             f'stroke="#DCEBF7" stroke-width="2.4"/></g>')
    b.append(f'<g data-part="生物圈">')
    for (tx, th) in ((140, 44), (182, 56), (214, 38)):
        gy = y0 + 252 - (tx - 130) * .28
        b.append(f'<path d="M {x0 + tx} {gy:.0f} L {x0 + tx} {gy - th * .45:.0f}" stroke="#6E5638" stroke-width="4"/>'
                 f'<circle cx="{x0 + tx}" cy="{gy - th * .72:.0f}" r="{th * .34:.0f}" fill="#5F9A4E"/>'
                 f'<circle cx="{x0 + tx - th * .2:.0f}" cy="{gy - th * .52:.0f}" r="{th * .24:.0f}" fill="#7FB56B"/>')
    b.append('</g>')
    b.append(f'<g data-part="土壤">{_band(x0, x0 + ww, y0 + 268, 15, 3, 48, "#4E3B26", phase=2)}</g>')
    b.append('</g>')
    b.append(txt(x0 + ww / 2, y0 + 30, '外部圈层', fs=16, fill=BLUE, weight=700))
    b.append(f'<path d="M {x0 + 62} {y0 + 146} L {x0 + 132} {y0 + 196}" stroke="{GREEN}" stroke-width="1.3"/>'
             f'<circle cx="{x0 + 136}" cy="{y0 + 200}" r="3.2" fill="#fff" stroke="{GREEN}" stroke-width="1.8"/>')
    for name, ly, col in (('大气圈', y0 + 112, BLUE), ('生物圈', y0 + 150, GREEN),
                          ('土壤 · 四圈层共同作用', y0 + 386, '#FFF6DE')):
        b.append(txt(x0 + 14, ly, name, fs=13.5, fill=col, weight=700, anchor='start'))
    b.append(txt(x0 + 14, y0 + 246, '水圈', fs=13.5, fill='#FFFFFF', weight=700, anchor='start'))
    b.append(txt(x0 + 14, y0 + 264, '约占地表 71%', fs=13, fill='#DCEBF7', anchor='start'))
    b.append(txt(500, 502, '圈层半径按真实比例（地壳放大绘制）· 地震波波速突变处即分界面 · 岩石圈 ≠ 地壳', fs=13.5, fill=MUT))
    return svg(w, h, ''.join(b))


# ================================================================ 4.1 地形的变化
def fig_landform(w=1010, h=470):
    b = [defs(RED, AMBER, BLUE, GREEN), _STYLE,
         _defs('lf', [('sky', 'l', [('0%', '#E4F1F8'), ('100%', '#FBF6EA')]),
                      ('rock', 'l', [('0%', '#E4CDA4'), ('100%', '#B98F52')]),
                      ('sea', 'l', [('0%', '#7FB6D9'), ('100%', '#3E7FA8')]),
                      ('dune', 'l', [('0%', '#F4E3B2'), ('100%', '#DFC07E')])],
               patterns=[('sand', 16, 7, '<path d="M 0 5 Q 4 1 8 5 T 16 5" fill="none" '
                                        'stroke="#C9A24A" stroke-width="1" opacity=".55"/>')])]
    # ---------- 左：内力——褶皱山体 + 断层错断（同一剖面） ----------
    b.append(_card(10, 10, 500, 450, RED, '#FFFCFB', 'lf'))
    b.append(txt(260, 42, '内力作用 · 来自地球内部', fs=18, fill=RED, weight=700))
    b.append(txt(260, 66, '使地表高低起伏 · 地壳运动、火山、地震', fs=13, fill=MUT))
    b.append(f'<defs><clipPath id="lf-in"><rect x="18" y="76" width="484" height="300" rx="10"/></clipPath></defs>')
    b.append('<g clip-path="url(#lf-in)">')
    b.append('<rect x="18" y="76" width="484" height="300" fill="url(#lf-sky)"/>')
    # 远山（淡）+ 近山晕渲，雪线
    b.append(_mountain(6, 250, 128, 118, 252, '#CBD8BE', '#9DB18C', seed=21, snow=True))
    b.append(_mountain(196, 512, 356, 102, 252, '#B7C9A2', '#7E9A63', seed=23, snow=True))
    # 地下剖面：褶皱岩层带（背斜—向斜），层带随挤压动画缩放
    strata = [('#E8C98F', 0), ('#D9A86C', 1), ('#C08A4E', 2), ('#9A6B3C', 3), ('#7A5636', 4)]
    b.append('<rect x="18" y="252" width="484" height="124" fill="#F3E7CF"/>')
    b.append('<g class="fe-squeeze" data-part="褶皱岩层">')
    for col, k in strata:
        top = 258 + k * 23
        pts_t, pts_b = [], []
        for x in range(18, 503, 12):
            fold = 17 * math.sin((x - 18) / 484 * math.pi * 3.2)
            pts_t.append(f'L {x} {top + fold:.0f}')
            pts_b.append(f'L {x} {top + 21 + fold:.0f}')
        b.append(f'<path d="M 18 {top} {" ".join(pts_t)} {" ".join(reversed(pts_b))} Z" '
                 f'fill="{col}" stroke="#8C6B45" stroke-width="1"/>')
    b.append(_speckle(24, 262, 472, 106, 130, 37, ['#8C6B45', '#FFF3D6'], .7, 1.8, .35))
    # 化石（海洋生物壳体，抬升证据）
    b.append('<g data-part="海洋生物化石"><circle cx="134" cy="322" r="17" fill="none" '
             'stroke="#FFF6DE" stroke-width="3"/>'
             '<path d="M 134 322 q 9 -8 14 1 q 4 9 -5 13 q -9 4 -14 -4 q -4 -8 3 -12" fill="none" '
             'stroke="#FFF6DE" stroke-width="2.2"/>'
             '<path d="M 134 305 l 1 9 M 148 312 l -7 6 M 150 330 l -9 -2 M 134 339 l -1 -9 '
             'M 119 331 l 8 -3 M 120 312 l 8 5" stroke="#FFF6DE" stroke-width="2"/></g>')
    b.append('</g>')
    # 断层：右段岩层整体错断（断层面 + 上下盘位移箭头），覆在褶皱层之上
    b.append('<g data-part="断层">')
    b.append('<g class="fe-slip-d">')
    for col, k in strata:
        y = 258 + k * 23 + 26
        b.append(f'<path d="M 392 {y} L 502 {y} L 502 {y + 21} L 404 {y + 21} Z" fill="{col}" '
                 f'stroke="#8C6B45" stroke-width="1"/>')
    b.append('</g>')
    b.append(f'<path d="M 388 248 L 420 378" stroke="{RED}" stroke-width="3.4"/>')
    b.append(f'<path d="M 388 248 L 420 378" stroke="#FFFFFF" stroke-width="1.2" stroke-dasharray="5 6"/>')
    b.append('</g>')
    b.append('</g>')  # clip end
    b.append('<g class="fe-push-l">' + arrow(30, 196, 66, 196, color=RED, w=3.4) + '</g>')
    b.append('<g class="fe-push-r">' + arrow(490, 196, 454, 196, color=RED, w=3.4) + '</g>')
    b.append(txt(52, 182, '挤压', fs=13, fill=RED, weight=700))
    b.append(txt(468, 182, '挤压', fs=13, fill=RED, weight=700))
    b.append(txt(150, 284, '褶皱', fs=14, fill='#6B5327', weight=700))
    b.append(txt(456, 300, '断层', fs=14, fill=RED, weight=700))
    b.append(arrow(356, 128, 356, 104, color=RED, w=2.8))
    b.append(txt(384, 116, '抬升', fs=13, fill=RED, weight=700))
    # 左侧标签行（图下，分阶段）
    for i, (t, col) in enumerate((('水平挤压 → 岩层弯曲成褶皱（背斜成山）', '#6B5327'),
                                  ('岩层断裂错动 → 断层（裂谷、陡崖）', '#6B5327'),
                                  ('高山上的海洋化石，说明地壳曾抬升', MUT))):
        b.append(f'<g class="fe-stage" style="animation-delay:{i * 2}s">'
                 + txt(260, 402 + i * 24, t, fs=13.5, fill=col, weight=600 if i < 2 else 400) + '</g>')

    # ---------- 右：外力三景 ----------
    b.append(_card(526, 10, 474, 450, GREEN, '#FBFEFB', 'lf'))
    b.append(txt(763, 42, '外力作用 · 太阳能与重力', fs=18, fill=GREEN, weight=700))
    b.append(txt(763, 66, '风化、流水、风力、冰川 —— 使地表趋于平缓', fs=13, fill=MUT))
    scenes = [(606, '风化', '冷热、冰劈崩解岩石'), (763, '流水', '上游侵蚀 · 下游堆积'),
              (920, '风力', '搬运沙粒 · 堆积成丘')]
    for si, (cx, name, note) in enumerate(scenes):
        b.append(_card(cx - 70, 80, 140, 196, GREEN, '#FFFFFF', 'lf'))
        b.append(f'<defs><clipPath id="lf-s{si}"><rect x="{cx - 68}" y="82" width="136" height="192" rx="11"/></clipPath></defs>')
        b.append(f'<g clip-path="url(#lf-s{si})"><rect x="{cx - 68}" y="82" width="136" height="192" fill="url(#lf-sky)"/>')
        if name == '风化':
            # 花岗岩穹丘：洋葱状剥落层 + 冰劈裂隙 + 坡脚岩屑锥
            b.append(f'<g data-part="风化岩石"><path d="M {cx - 56} 238 L {cx - 40} 150 Q {cx - 18} 108 {cx + 8} 106 '
                     f'Q {cx + 38} 110 {cx + 50} 160 L {cx + 58} 238 Z" fill="url(#lf-rock)" '
                     f'stroke="{EARTHY}" stroke-width="1.8"/>')
            for k in range(3):
                b.append(f'<path d="M {cx - 44 + k * 9} {226 - k * 6} Q {cx - 30 + k * 8} {140 + k * 10} '
                         f'{cx + 2 + k * 6} {118 + k * 12}" fill="none" stroke="#8C6B45" '
                         f'stroke-width="1.4" opacity=".65"/>')
            b.append(_speckle(cx - 50, 116, 102, 116, 60, 41, ['#8C6B45', '#FFFFFF'], .7, 1.8, .4))
            b.append(f'<path class="fe-flow-slow" d="M {cx + 8} 106 L {cx} 146 L {cx + 14} 176 L {cx + 6} 214" '
                     f'fill="none" stroke="#4E7FA8" stroke-width="3.4" stroke-linecap="round"/>')
            b.append(txt(cx + 34, 132, '冰劈', fs=13, fill=BLUE, weight=700))
            b.append('</g>')
            b.append(f'<path d="M {cx - 62} 262 L {cx - 18} 236 L {cx + 26} 262 Z" fill="#D8CDB6" stroke="{EARTHY}"/>')
            for dk, dx in enumerate((-38, -14, 12, 36)):
                b.append(f'<circle class="fe-drop" style="animation-delay:{dk * .45}s" cx="{cx + dx}" '
                         f'cy="254" r="4.4" fill="#CBB894" stroke="{EARTHY}"/>')
        elif name == '流水':
            # V 形谷晕渲 + 河流下切 + 三角洲扇入海
            b.append(_mountain(cx - 72, cx + 6, cx - 40, 108, 216, '#B7C9A2', '#7E9A63', seed=43))
            b.append(_mountain(cx - 4, cx + 72, cx + 42, 100, 216, '#C4D6AC', '#87A56C', seed=45))
            b.append(f'<rect x="{cx - 68}" y="216" width="136" height="58" fill="url(#lf-sea)"/>')
            b.append(f'<g data-part="河流">' + _river([(cx - 2, 112), (cx + 4, 150), (cx - 3, 186),
                                                       (cx + 2, 216), (cx + 6, 238)], w0=8) + '</g>')
            b.append(f'<g data-part="三角洲"><path class="fe-grow-x" d="M {cx - 34} 262 Q {cx + 4} 224 {cx + 46} 250 '
                     f'Q {cx + 12} 268 {cx - 34} 262 Z" fill="#EAD9A8" stroke="#C9A24A" stroke-width="1.4"/>')
            for d in (f'M {cx + 4} 238 Q {cx - 14} 250 {cx - 28} 258',
                      f'M {cx + 5} 238 Q {cx + 16} 248 {cx + 34} 252'):
                b.append(f'<path class="fe-flow" d="{d}" fill="none" stroke="{BLUE}" stroke-width="2.6"/>')
            b.append('</g>')
            b.append(txt(cx - 38, 140, 'V形谷', fs=13, fill='#4E6B3A', weight=700))
            b.append(txt(cx + 30, 266, '三角洲', fs=13, fill='#8A6A2E', weight=700))
        else:
            # 新月形沙丘：迎风缓坡（亮）+ 背风陡坡（暗）+ 沙纹 + 跃移沙粒
            b.append(f'<defs><clipPath id="lf-duneclip"><path d="M {cx - 68} 274 Q {cx - 30} 168 {cx + 16} 158 '
                     f'Q {cx + 52} 196 {cx + 68} 274 Z"/></clipPath></defs>')
            b.append(f'<g data-part="沙丘"><path d="M {cx - 68} 274 Q {cx - 30} 168 {cx + 16} 158 '
                     f'L {cx + 44} 274 Z" fill="url(#lf-dune)"/>'
                     f'<path d="M {cx + 16} 158 L {cx + 44} 274 L {cx + 68} 274 Q {cx + 52} 196 {cx + 16} 158 Z" '
                     f'fill="#C9A24A" opacity=".72"/>'
                     f'<g clip-path="url(#lf-duneclip)"><rect x="{cx - 68}" y="150" width="136" height="124" '
                     f'fill="url(#lf-sand)"/></g></g>')
            for wk, yy in enumerate((112, 128, 144)):
                b.append(f'<path class="fe-flow-slow" style="animation-delay:{wk * .3}s" '
                         f'd="M {cx - 56} {yy} q 30 -9 58 0" fill="none" stroke="#B9A98A" stroke-width="2.2"/>')
            for sk in range(5):
                b.append(f'<circle class="fe-drift" style="--dx:52px;--dy:-16px;--dur:2.6s;'
                         f'animation-delay:{sk * .5}s" cx="{cx - 44 + sk * 6}" cy="{196 - sk * 9}" '
                         f'r="2.6" fill="#C9A24A" opacity="0"/>')
            b.append(txt(cx - 30, 196, '迎风坡', fs=13, fill='#8A6A2E', weight=700))
            b.append(txt(cx + 42, 216, '背风坡', fs=13, fill='#6E5638', weight=700))
        b.append('</g>')  # scene clip
        b.append(f'<g class="fe-stage" style="animation-delay:{6 + si * 1.3:.1f}s">'
                 + txt(cx, 302, name, fs=16, fill=GREEN, weight=700)
                 + txt(cx, 326, note, fs=13, fill=MUT) + '</g>')
    b.append(txt(763, 366, '长江三角洲是流水堆积，黄土沟壑是流水侵蚀', fs=13.5, fill='#4B6472'))
    b.append(_card(560, 386, 406, 56, GREEN, '#F4FAF2', 'lf'))
    b.append(txt(763, 410, '内外力同时作用、相互对抗', fs=14.5, fill=GREEN, weight=700))
    b.append(txt(763, 432, '内力抬升造山，外力削高填低', fs=13, fill=MUT))
    return svg(w, h, ''.join(b))


# ================================================================ 4.2 土壤的形成
def fig_weather(w=1000, h=470):
    b = [defs(AMBER, GREEN, BLUE, RED, GRAY), _STYLE,
         _defs('wx', [('sky', 'l', [('0%', '#DCEFF8'), ('100%', '#FFF8EA')]),
                      ('rock', 'l', [('0%', '#D8CDB6'), ('100%', '#A08B68')]),
                      ('top', 'l', [('0%', '#5A4630'), ('100%', '#3E2F1E')]),
                      ('sub', 'l', [('0%', '#A87F4E'), ('100%', '#7A5A34')])])]
    # 顶部外因带：太阳 + 云雨（贯穿四阶段）
    b.append('<rect x="10" y="8" width="980" height="86" rx="13" fill="url(#wx-sky)"/>')
    b.append('<g data-part="太阳"><circle cx="66" cy="50" r="23" fill="#F6C453" stroke="#D99A26" stroke-width="2"/>'
             '<g class="fe-spin" style="transform-origin:66px 50px">')
    for k in range(8):
        a = k * math.pi / 4
        b.append(f'<path d="M {66 + 29 * math.cos(a):.0f} {50 + 29 * math.sin(a):.0f} '
                 f'L {66 + 39 * math.cos(a):.0f} {50 + 39 * math.sin(a):.0f}" stroke="#D99A26" '
                 f'stroke-width="2.6" stroke-linecap="round"/>')
    b.append('</g></g>')
    b.append(txt(150, 58, '冷热交替', fs=14, fill='#B97213', weight=700, anchor='start'))
    for cx in (430, 700):
        b.append(f'<g data-part="降雨"><g fill="#FFFFFF"><ellipse cx="{cx}" cy="42" rx="42" ry="17"/>'
                 f'<ellipse cx="{cx + 30}" cy="50" rx="30" ry="13"/></g>')
        for rk, dx in enumerate((-26, 0, 26)):
            b.append(f'<path class="fe-rain" style="animation-delay:{rk * .45 + cx / 900:.2f}s" '
                     f'd="M {cx + dx} 62 q 9 11 0 19 q -9 -8 0 -19 Z" fill="#BFD9F0" '
                     f'stroke="{BLUE}" stroke-width="1.3"/>')
        b.append('</g>')
    b.append(txt(565, 58, '水与冰', fs=14, fill=BLUE, weight=700))
    b.append(txt(880, 58, '生物作用', fs=14, fill=GREEN, weight=700))

    stages = [('① 裸露岩石', '岩浆岩、沉积岩出露地表', '#8C7A5B'),
              ('② 风化碎屑', '热胀冷缩 · 冰劈 · 水蚀', '#A9793F'),
              ('③ 混入腐殖质', '动植物遗体分解变黑', '#7A6040'),
              ('④ 成熟土壤', '分层明显 · 供植物生长', '#5A4630')]
    top, bot = 118, 352          # 剖面坑上下界
    for i, (title, note, col) in enumerate(stages):
        x0 = 26 + i * 246
        cx = x0 + 104
        b.append(f'<rect class="fe-ring" style="animation-delay:{i * 2.5}s" x="{x0 - 4}" y="{top - 6}" '
                 f'width="216" height="{bot - top + 12}" rx="15" fill="none" stroke="{AMBER}" stroke-width="3"/>')
        b.append(f'<defs><clipPath id="wx-p{i}"><rect x="{x0}" y="{top}" width="208" '
                 f'height="{bot - top}" rx="11"/></clipPath></defs>')
        b.append(f'<g clip-path="url(#wx-p{i})"><rect x="{x0}" y="{top}" width="208" '
                 f'height="{bot - top}" fill="#F7EFE0"/>')
        if i == 0:
            # 完整基岩山体：节理面 + 裂隙初生 + 山脚零星碎块
            b.append(f'<g data-part="裸露岩石"><path d="M {x0} {bot} L {x0 + 34} {top + 84} '
                     f'L {x0 + 78} {top + 34} L {x0 + 128} {top + 52} L {x0 + 168} {top + 104} '
                     f'L {x0 + 208} {bot} Z" fill="url(#wx-rock)" stroke="{col}" stroke-width="2"/>')
            for d in (f'M {x0 + 34} {top + 84} L {x0 + 92} {top + 108} L {x0 + 128} {top + 52}',
                      f'M {x0 + 92} {top + 108} L {x0 + 86} {bot}',
                      f'M {x0 + 92} {top + 108} L {x0 + 160} {top + 150}'):
                b.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="1.5" opacity=".65"/>')
            b.append(_speckle(x0 + 16, top + 60, 176, bot - top - 70, 80, 53,
                              ['#8C7A5B', '#FFFFFF'], .8, 2.0, .35))
            b.append(f'<path class="fe-flow-slow" d="M {x0 + 78} {top + 36} L {x0 + 92} {top + 108} '
                     f'L {x0 + 86} {bot - 6}" fill="none" stroke="#6B5327" stroke-width="2.8" '
                     f'stroke-linecap="round"/></g>')
        elif i == 1:
            # 碎块层：大块在上、细粒在下，冰楔撑裂，根须探入
            b.append(f'<path d="M {x0} {bot} L {x0} {top + 150} Q {cx} {top + 118} {x0 + 208} {top + 150} '
                     f'L {x0 + 208} {bot} Z" fill="#E0CFA8"/>')
            b.append(f'<path d="M {x0 + 8} {top + 168} Q {cx - 60} {top + 84} {cx} {top + 80} '
                     f'Q {cx + 62} {top + 86} {x0 + 200} {top + 168} Z" fill="#DCC79E"/>')
            blocks = [(-62, 96, 52, 44), (-8, 78, 58, 62), (52, 100, 48, 40),
                      (-36, 52, 42, 34), (26, 46, 38, 30), (74, 66, 32, 26)]
            b.append('<g data-part="风化碎屑">')
            for dx, dy, bw, bh in blocks:
                b.append(f'<path d="M {cx + dx - bw // 2} {top + dy + bh} L {cx + dx - bw // 3} {top + dy} '
                         f'L {cx + dx + bw // 3} {top + dy + 7} L {cx + dx + bw // 2} {top + dy + bh} Z" '
                         f'fill="#E9DCC0" stroke="{col}" stroke-width="1.7"/>')
            b.append(_speckle(x0 + 10, top + 150, 188, bot - top - 160, 90, 61,
                              ['#A9793F', '#FFFFFF'], .8, 2.4, .45))
            b.append(f'<path d="M {cx - 8} {top + 40} L {cx + 6} {top + 40} L {cx - 1} {top + 104} Z" '
                     f'fill="#BFD9F0" stroke="{BLUE}" stroke-width="1.5"/></g>')
            b.append(txt(cx + 44, top + 62, '冰楔', fs=13, fill=BLUE, weight=700))
            for dk, dx in enumerate((-70, -30, 18, 62)):
                b.append(f'<circle class="fe-drop" style="animation-delay:{dk * .5}s" cx="{cx + dx}" '
                         f'cy="{top + 158}" r="4.2" fill="#D8CDB6" stroke="{col}"/>')
        else:
            # 土体剖面：腐殖质层（③薄 / ④厚）+ 淋溶层 + 母质层 + 母岩
            hum = 22 if i == 2 else 44
            surf = top + 58
            b.append(f'<g data-part="母岩"><path d="M {x0} {bot} L {x0} {bot - 42} '
                     f'Q {cx} {bot - 58} {x0 + 208} {bot - 42} L {x0 + 208} {bot} Z" '
                     f'fill="url(#wx-rock)" stroke="{col}"/></g>')
            b.append(f'<g data-part="母质层">{_band(x0, x0 + 208, surf + hum + 52, bot - 44 - surf - hum - 52, 5, 58, "#C4A878", phase=1)}</g>')
            b.append(f'<g data-part="淋溶层">{_band(x0, x0 + 208, surf + hum, 52, 4, 52, "url(#wx-sub)", phase=3)}</g>')
            b.append(f'<g data-part="腐殖质层">{_band(x0, x0 + 208, surf, hum, 4, 48, "url(#wx-top)", phase=2)}'
                     + _speckle(x0 + 8, surf + 4, 192, hum + 108, 110, 67 + i,
                                ['#2E2114', '#E8DCC2'], .8, 2.2, .5) + '</g>')
            # 地表：③落叶枯枝 / ④草本植株 + 根系
            if i == 2:
                for k, dx in enumerate((-66, -26, 16, 58)):
                    b.append(_leaf(cx + dx, surf - 4, 30, -18 - k * 22, '#C98F3D', vein='#8A6A2E'))
                b.append(f'<path d="M {cx - 80} {surf - 8} q 40 -12 78 -4 q 40 8 82 -2" fill="none" '
                         f'stroke="#7A6040" stroke-width="3.4" stroke-linecap="round"/>')
            else:
                for k, dx in enumerate((-58, 0, 58)):
                    px = cx + dx
                    b.append(f'<g class="fe-sway" style="animation-delay:{k * .5}s" data-part="植物">'
                             f'<path d="M {px} {surf} L {px} {surf - 44}" stroke="{GREEN}" stroke-width="4.4" '
                             f'stroke-linecap="round"/>'
                             + _leaf(px, surf - 30, 34, -152, '#8FC79B')
                             + _leaf(px, surf - 42, 38, -28, '#6FB57E') + '</g>')
                    b.append(f'<g data-part="根系">{_roots(px, surf + 2, 90, 62, 3.4, 3, 83 + k * 7, col="#E8DCC2")}</g>')
            # 蚯蚓与微生物（生物作用）
            b.append(f'<g data-part="蚯蚓"><path d="M {cx - 70} {surf + hum + 34} q 16 -12 30 -2 q 14 10 30 0" '
                     f'fill="none" stroke="#C47A6B" stroke-width="5" stroke-linecap="round"/>'
                     f'<path d="M {cx - 52} {surf + hum + 26} l 2 9 M {cx - 34} {surf + hum + 28} l 1 9" '
                     f'stroke="#9E5A4E" stroke-width="1.6"/></g>')
            for k in range(6):
                b.append(f'<circle class="fe-pulse" style="animation-delay:{k * .35}s" '
                         f'cx="{x0 + 34 + k * 28}" cy="{surf + 14 + (k % 2) * 12}" r="2.6" '
                         f'fill="#E8B34B" opacity=".9"/>')
            if i == 3:  # 分层标签（坑内右侧，白字光晕不压纹理读数）
                for ly, lab in ((surf + 28, '表层'), (surf + hum + 33, '淋溶层'),
                                (surf + hum + 76, '母质层'), (bot - 16, '母岩')):
                    b.append(txt(x0 + 196, ly, lab, fs=13, fill='#FFF6DE', weight=700,
                                 anchor='end', halo=False))
        b.append('</g>')  # pit clip
        b.append(f'<rect x="{x0}" y="{top}" width="208" height="{bot - top}" rx="11" fill="none" '
                 f'stroke="{col}" stroke-width="1.5"/>')
        b.append(f'<g class="fe-stage" style="animation-delay:{i * 2.5}s">'
                 + txt(cx, 382, title, fs=16, fill=col, weight=700)
                 + txt(cx, 406, note, fs=13, fill=MUT) + '</g>')
        if i < 3:
            b.append(arrow(x0 + 212, 236, x0 + 242, 236, color=GRAY, w=3))
    # 底部时间尺
    b.append(_card(150, 422, 700, 40, AMBER, '#FFFCF5', 'wx'))
    b.append(txt(500, 448, '形成 1 cm 土壤往往需要上百年 · 成土极慢，须珍惜保护', fs=14,
                 fill='#8A6A2E', weight=700))
    return svg(w, h, ''.join(b))


# ================================================================ 4.3 根系、茎与运输
def _stem_section(prefix, cx, cy, R, labels_x=None):
    """木本茎横切：树皮裂纹 / 韧皮部筛管 / 形成层 / 木质部年轮+导管+射线 / 髓。
    labels_x 非空时在右侧排引线标签列。返回 svg 串。"""
    out = [f'<ellipse cx="{cx + 6}" cy="{cy + R + 10}" rx="{R * .92:.0f}" ry="12" fill="{DARK}" opacity=".12"/>']
    out.append(f'<g data-part="树皮"><circle cx="{cx}" cy="{cy}" r="{R}" fill="#7A5A38"/>')
    g = _rng(97)
    for k in range(30):  # 树皮纵裂纹（不规则短弧）
        a = k * math.pi / 15 + next(g) * .12
        r0, r1 = R * (.9 + next(g) * .05), R * .995
        out.append(f'<path d="M {cx + r0 * math.cos(a):.0f} {cy + r0 * math.sin(a):.0f} '
                   f'L {cx + r1 * math.cos(a + .05):.0f} {cy + r1 * math.sin(a + .05):.0f}" '
                   f'stroke="#4E3B26" stroke-width="2.6" stroke-linecap="round"/>')
    out.append(f'<defs><clipPath id="{prefix}-bark"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath></defs>'
               f'<g clip-path="url(#{prefix}-bark)">'
               + _speckle(cx - R, cy - R, 2 * R, 2 * R, 40, 101, ['#4E3B26', '#A87F4E'], .8, 1.8, .3) + '</g>')
    out.append('</g>')
    out.append(f'<g data-part="韧皮部"><circle cx="{cx}" cy="{cy}" r="{R * .88:.0f}" fill="#A9CC96"/>')
    for k in range(18):  # 筛管孔（韧皮部内小孔）
        a = k * math.pi / 9 + .17
        rr = R * .83
        out.append(f'<circle class="fe-pulse" style="animation-delay:{k * .14:.2f}s" '
                   f'cx="{cx + rr * math.cos(a):.0f}" cy="{cy + rr * math.sin(a):.0f}" r="3.4" '
                   f'fill="#E4F1DA" stroke="{GREEN}" stroke-width="1.2"/>')
    out.append('</g>')
    out.append(f'<g data-part="形成层"><circle class="fe-breathe" cx="{cx}" cy="{cy}" r="{R * .79:.0f}" '
               f'fill="#E88CA0"/></g>')
    out.append(f'<g data-part="木质部"><circle cx="{cx}" cy="{cy}" r="{R * .755:.0f}" fill="url(#{prefix}-xylem)"/>')
    for rr in (.64, .52, .41, .31):  # 年轮（波状不规则）
        pts = []
        for k in range(25):
            a = k * math.pi / 12
            rad = R * rr * (1 + .035 * math.sin(a * 3 + rr * 9))
            pts.append(f'{cx + rad * math.cos(a):.0f} {cy + rad * math.sin(a):.0f}')
        out.append(f'<path d="M {" L ".join(pts)} Z" fill="none" stroke="#C9A24A" '
                   f'stroke-width="2" opacity=".8"/>')
    for k in range(12):  # 木射线
        a = k * math.pi / 6 + .3
        out.append(f'<path d="M {cx + R * .16 * math.cos(a):.0f} {cy + R * .16 * math.sin(a):.0f} '
                   f'L {cx + R * .74 * math.cos(a):.0f} {cy + R * .74 * math.sin(a):.0f}" '
                   f'stroke="#D9B96E" stroke-width="1.3" opacity=".65"/>')
    for k in range(16):  # 导管孔（大小不一，春材大、秋材小）
        a = k * math.pi / 8 + .2
        rr = R * (.58 if k % 2 else .44)
        out.append(f'<circle class="fe-pulse" style="animation-delay:{k * .14 + .7:.2f}s" '
                   f'cx="{cx + rr * math.cos(a):.0f}" cy="{cy + rr * math.sin(a):.0f}" '
                   f'r="{5.6 if k % 2 else 4:.0f}" fill="#DCEBF7" stroke="{BLUE}" stroke-width="1.3"/>')
    out.append('</g>')
    out.append(f'<g data-part="髓"><circle cx="{cx}" cy="{cy}" r="{R * .13:.0f}" fill="#FFF6DE" '
               f'stroke="#C9A24A" stroke-width="1.6"/>'
               + _speckle(cx - R * .1, cy - R * .1, R * .2, R * .2, 10, 103, ['#E0C491'], .7, 1.4, .6)
               + '</g>')
    if labels_x:
        rows = [('树皮', .68, -.72, EARTHY), ('韧皮部 · 筛管', .82, -.42, GREEN),
                ('形成层', .78, -.1, '#C4667E'), ('髓', .07, .07, AMBER),
                ('木质部 · 导管', .5, .42, BLUE)]
        for i, (name, fx, fy, col) in enumerate(rows):
            ty = cy - R * .68 + i * R * .36
            out.append(f'<g data-part="{name}标签" class="fe-stage" style="animation-delay:{i * 2}s">'
                       + _leader(cx + R * fx, cy + R * fy, labels_x, ty, col)
                       + txt(labels_x, ty, name, fs=14.5, fill=col, weight=700, anchor='start') + '</g>')
    return ''.join(out)


def fig_rootstem(w=1010, h=520):
    b = [defs(GREEN, AMBER, BLUE, RED, PURPLE), _STYLE,
         _defs('rs', [('soil', 'l', [('0%', '#EFE3C8'), ('100%', '#D8BE8E')]),
                      ('xylem', 'r', [('0%', '#F8EBCB'), ('100%', '#E3C48D')]),
                      ('sky', 'l', [('0%', '#EAF4FA'), ('100%', '#FFFDF4')])])]
    ground = 158
    # ---- 左/中：直根系（大豆）与须根系（水稻）土壤剖面 ----
    for x0, title, note in ((24, '直根系', '主根明显 · 如大豆、青菜'),
                            (316, '须根系', '无明显主根 · 如水稻、葱')):
        cx = x0 + 132
        b.append(_card(x0, 18, 264, 282, AMBER, '#FFFEF9', 'rs'))
        b.append(f'<defs><clipPath id="rs-{title}"><rect x="{x0 + 3}" y="21" width="258" height="229" rx="11"/></clipPath></defs>')
        b.append(f'<g clip-path="url(#rs-{title})"><rect x="{x0}" y="18" width="264" height="282" fill="url(#rs-sky)"/>')
        b.append(f'<rect x="{x0}" y="{ground}" width="264" height="90" fill="url(#rs-soil)"/>')
        b.append(_band(x0, x0 + 264, ground, 18, 3, 52, '#8A6F4D', phase=1))
        b.append(_band(x0, x0 + 264, ground + 48, 24, 4, 60, '#C4A878', phase=3))
        b.append(_speckle(x0 + 6, ground + 6, 252, 80, 90, 107 + x0, ['#A9793F', '#FFF3D6'], .8, 2.2, .45))
        b.append(f'<line x1="{x0}" y1="{ground}" x2="{x0 + 264}" y2="{ground}" stroke="#7A5A34" stroke-width="3"/>')
        if title == '直根系':
            # 大豆：茎节 + 三出复叶
            b.append(f'<g data-part="大豆植株"><path d="M {cx} {ground} L {cx} {ground - 86}" '
                     f'stroke="{GREEN}" stroke-width="6" stroke-linecap="round"/>')
            for ny, ang, ln in ((ground - 34, -155, 52), (ground - 58, -25, 56), (ground - 82, -95, 46)):
                b.append(f'<circle cx="{cx}" cy="{ny}" r="4" fill="#2C6B45"/>')
                for da in (-26, 0, 26):
                    b.append(_leaf(cx, ny, ln, ang + da, '#7FB56B' if da else '#5F9A4E'))
            b.append('</g>')
            b.append(f'<g data-part="主根"><path d="M {cx - 8} {ground} Q {cx - 3} {ground + 44} {cx} {ground + 84} '
                     f'Q {cx + 4} {ground + 44} {cx + 8} {ground} Z" fill="#C89B62" stroke="#8C6B45" stroke-width="1.5"/></g>')
            b.append(f'<g data-part="侧根">{_roots(cx, ground + 20, 90, 40, 3.2, 3, 109)}</g>')
            b.append(txt(cx + 58, ground + 62, '主根', fs=13.5, fill='#7A5A34', weight=700))
            b.append(txt(cx - 76, ground + 40, '侧根', fs=13.5, fill='#7A5A34', weight=700))
        else:
            # 水稻：分蘖 + 长条叶下垂
            b.append('<g data-part="水稻植株">')
            for k, dx in enumerate((-30, -10, 12, 32)):
                b.append(f'<g class="fe-sway" style="animation-delay:{k * .45}s">'
                         f'<path d="M {cx + dx // 3} {ground} Q {cx + dx} {ground - 62} {cx + dx * 1.7:.0f} {ground - 96 + abs(dx) // 2}" '
                         f'fill="none" stroke="{GREEN}" stroke-width="5" stroke-linecap="round"/>'
                         f'<path d="M {cx + dx // 3} {ground - 8} Q {cx + dx * 1.6:.0f} {ground - 44} '
                         f'{cx + dx * 2.3:.0f} {ground - 30}" fill="none" stroke="#6FB57E" stroke-width="4" '
                         f'stroke-linecap="round"/></g>')
            b.append('</g>')
            b.append('<g data-part="须根">')
            for k in range(9):  # 不定根自茎基部发出，粗细相近
                dx = (k - 4) * 13
                b.append(_roots(cx + dx // 4, ground + 4, 90 + dx * .55, 58, 2.6, 2, 113 + k * 3))
            b.append('</g>')
            b.append(txt(cx + 82, ground + 52, '不定根', fs=13.5, fill='#7A5A34', weight=700))
        b.append('</g>')
        b.append(txt(cx, 268, title, fs=16, fill=AMBER, weight=700))
        b.append(txt(cx, 290, note, fs=13, fill=MUT))
    # 根毛放大（底部中卡）
    b.append(_card(302, 318, 294, 158, AMBER, '#FFFCF5', 'rs'))
    zx, zy = 372, 390
    b.append(f'<g data-part="根毛放大"><circle cx="{zx}" cy="{zy}" r="52" fill="#FFF8EA" stroke="{AMBER}" '
             f'stroke-width="2" filter="url(#rs-sh)"/>'
             f'<path d="M {zx - 7} {zy - 50} Q {zx - 2} {zy} {zx} {zy + 46} Q {zx + 3} {zy} {zx + 7} {zy - 50} Z" '
             f'fill="#C89B62" stroke="#8C6B45"/>')
    g = _rng(127)
    for k in range(26):
        yy = zy - 34 + k * 2.9
        for s in (-1, 1):
            ln = 13 + next(g) * 15
            b.append(f'<path d="M {zx + s * 5} {yy:.0f} q {s * ln * .6:.0f} {-4 + next(g) * 9:.0f} '
                     f'{s * ln:.0f} {2 + next(g) * 8:.0f}" fill="none" stroke="#A9793F" stroke-width="1.5"/>')
    b.append('</g>')
    b.append(txt(438, 372, '根毛区放大', fs=15, fill=AMBER, weight=700, anchor='start'))
    b.append(txt(438, 398, '根毛是吸水', fs=13, fill=MUT, anchor='start'))
    b.append(txt(438, 420, '的主要部位', fs=13, fill=MUT, anchor='start'))
    b.append(txt(438, 446, '大大增加吸收面积', fs=13, fill=MUT, anchor='start'))

    # ---- 右：茎横切 + 标签列 ----
    b.append(txt(742, 36, '木本茎横切面', fs=16, fill=INK, weight=700))
    b.append(_stem_section('rs', 720, 162, 108, labels_x=862))

    # ---- 底部：两条运输通道的实验证据 ----
    b.append(_card(24, 318, 262, 158, BLUE, '#FBFDFE', 'rs'))
    b.append('<g data-part="红墨水实验">')
    b.append(f'<path d="M 84 452 L 92 402 L 132 402 L 140 452 Z" fill="#F6D9D2" stroke="{RED}" stroke-width="1.6"/>')
    b.append(f'<path d="M 88 428 L 136 428 L 140 452 L 84 452 Z" fill="{RED}" opacity=".75"/>')
    b.append(f'<path d="M 104 404 L 100 348 M 120 404 L 124 344" stroke="{GREEN}" stroke-width="7" stroke-linecap="round"/>')
    b.append(f'<path d="M 104 404 L 100 348 M 120 404 L 124 344" stroke="{RED}" stroke-width="2.6" stroke-linecap="round"/>')
    b.append(_leaf(100, 352, 40, -140, '#8FC79B') + _leaf(124, 348, 42, -38, '#6FB57E'))
    b.append('</g>')
    b.append(_particles(112, 430, 3, -74, RED, dur=2.8, step=.9, r=3.6))
    b.append(txt(158, 356, '导管（木质部）', fs=14.5, fill=BLUE, weight=700, anchor='start'))
    b.append(txt(158, 382, '水和无机盐', fs=13, fill=MUT, anchor='start'))
    b.append(txt(158, 404, '自下而上 ↑', fs=13.5, fill=BLUE, weight=700, anchor='start'))
    b.append(txt(158, 430, '红墨水染红', fs=13, fill=MUT, anchor='start'))
    b.append(txt(158, 452, '木质部为证', fs=13, fill=MUT, anchor='start'))

    b.append(_card(612, 318, 374, 158, GREEN, '#FBFEFB', 'rs'))
    b.append('<g data-part="环剥实验">')
    b.append(f'<path d="M 676 452 L 682 342 L 706 342 L 712 452 Z" fill="#8C6B45" stroke="#6E5638" stroke-width="1.6"/>')
    b.append(_speckle(680, 348, 28, 98, 26, 131, ['#4E3B26', '#C4A878'], .8, 1.8, .5))
    b.append(f'<ellipse cx="694" cy="372" rx="21" ry="17" fill="#A87F4E" stroke="#6E5638" stroke-width="1.6"/>')
    b.append(f'<rect x="678" y="392" width="32" height="17" fill="#F3E2BC" stroke="#C9A24A"/>')
    b.append(_leaf(690, 346, 44, -128, '#8FC79B') + _leaf(700, 344, 46, -46, '#6FB57E'))
    b.append('</g>')
    b.append(_particles(694, 356, 3, 30, AMBER, dur=2.8, step=.9, r=3.6, cls='fe-fall'))
    b.append(txt(736, 356, '筛管（韧皮部）', fs=14.5, fill=GREEN, weight=700, anchor='start'))
    b.append(txt(736, 382, '有机物自上而下 ↓', fs=13.5, fill=GREEN, weight=700, anchor='start'))
    b.append(txt(736, 408, '环剥切断筛管后', fs=13, fill=MUT, anchor='start'))
    b.append(txt(736, 430, '切口上方膨大成枝瘤', fs=13, fill=MUT, anchor='start'))
    b.append(txt(505, 502, '根、茎、叶的导管连通 · 形成层分裂：向内生木质部、向外生韧皮部，茎逐年加粗',
                 fs=13.5, fill=MUT))
    return svg(w, h, ''.join(b))


# ================================================================ 4.3 吸水与运输全图
def fig_uptake(w=1000, h=470):
    b = [defs(TEAL, GREEN, AMBER, BLUE, RED), _STYLE,
         _defs('up', [('soil', 'l', [('0%', '#EFE3C8'), ('100%', '#D2B47E')]),
                      ('leaf', 'l', [('0%', '#A8D8B0'), ('100%', '#4E9A5F')]),
                      ('xylem', 'r', [('0%', '#F8EBCB'), ('100%', '#E3C48D')]),
                      ('sky', 'l', [('0%', '#EAF4FA'), ('100%', '#FFFDF4')])])]
    # ---- 左：整株剖面（土壤层 + 根系 + 茎内双通道 + 叶） ----
    b.append('<rect x="16" y="14" width="452" height="400" rx="14" fill="url(#up-sky)"/>')
    b.append('<defs><clipPath id="up-left"><rect x="16" y="14" width="452" height="400" rx="14"/></clipPath></defs>')
    b.append('<g clip-path="url(#up-left)">')
    surf = 316
    b.append(f'<g data-part="土壤"><rect x="16" y="{surf}" width="452" height="98" fill="url(#up-soil)"/>'
             + _band(16, 468, surf, 18, 3, 54, '#8A6F4D', phase=1)
             + _band(16, 468, surf + 52, 26, 4, 62, '#C4A878', phase=3)
             + _speckle(24, surf + 8, 436, 82, 130, 137, ['#A9793F', '#FFF3D6'], .8, 2.3, .45) + '</g>')
    b.append(txt(36, surf + 36, '土壤溶液', fs=13.5, fill='#FFF6DE', weight=700, anchor='start'))
    px = 242
    # 根系：主根 + 分枝侧根 + 根毛
    b.append(f'<g data-part="根系"><path d="M {px - 8} {surf} Q {px - 3} {surf + 46} {px} {surf + 88} '
             f'Q {px + 4} {surf + 46} {px + 8} {surf} Z" fill="#C89B62" stroke="#8C6B45" stroke-width="1.5"/>'
             + _roots(px, surf + 16, 90, 44, 3.4, 3, 139) + '</g>')
    # 茎：外皮 + 剖开的双通道（左筛管橙、右导管蓝）
    b.append(f'<g data-part="茎"><rect x="{px - 13}" y="128" width="26" height="{surf - 128}" rx="11" '
             f'fill="#7FB56B" stroke="{GREEN}" stroke-width="1.6"/>'
             f'<rect x="{px - 9}" y="134" width="7" height="{surf - 142}" rx="3.5" fill="#F2C184"/>'
             f'<rect x="{px + 2}" y="134" width="7" height="{surf - 142}" rx="3.5" fill="#BFD9F0"/></g>')
    for ny in (196, 248, 292):
        b.append(f'<path d="M {px - 13} {ny} h 26" stroke="{GREEN}" stroke-width="2.4"/>')
    # 叶（带叶脉，摇曳）+ 蒸腾水汽 + 阳光
    b.append(f'<circle cx="86" cy="62" r="22" fill="#F6C453" stroke="#D99A26" stroke-width="2"/>')
    b.append('<g class="fe-spin" style="transform-origin:86px 62px">')
    for k in range(8):
        a = k * math.pi / 4
        b.append(f'<path d="M {86 + 28 * math.cos(a):.0f} {62 + 28 * math.sin(a):.0f} '
                 f'L {86 + 37 * math.cos(a):.0f} {62 + 37 * math.sin(a):.0f}" stroke="#D99A26" '
                 f'stroke-width="2.4" stroke-linecap="round"/>')
    b.append('</g>')
    b.append('<g data-part="叶">')
    for (ly, ang, ln) in ((150, -158, 108), (132, -22, 114), (196, -168, 86), (178, -12, 90), (128, -90, 66)):
        b.append(f'<g class="fe-sway" style="animation-delay:{ly % 5 * .3:.1f}s">'
                 + _leaf(px, ly, ln, ang, 'url(#up-leaf)') + '</g>')
    b.append('</g>')
    for vk, dx in enumerate((-84, -28, 34, 88)):
        b.append(f'<path class="fe-vapor" style="animation-delay:{vk * .7}s" '
                 f'd="M {px + dx} 108 q -8 -12 0 -22 q 8 -10 0 -20" fill="none" stroke="{BLUE}" stroke-width="2.4"/>')
    b.append(txt(px, 38, '叶：光合作用 · 蒸腾散水', fs=15, fill=GREEN, weight=700))
    # 物质流粒子：土壤→根毛（漂移汇聚）、导管上行、筛管下行
    for k, (sx, sy) in enumerate(((96, 384), (150, 398), (338, 392), (392, 378))):
        b.append(f'<circle class="fe-drift" style="--dx:{px - sx}px;--dy:{surf + 34 - sy}px;'
                 f'--dur:3.4s;animation-delay:{k * .8}s" cx="{sx}" cy="{sy}" r="4" fill="{BLUE}" opacity="0"/>')
    b.append(_particles(px + 5, surf - 8, 4, -168, BLUE, dur=3.2, step=.8, r=3.8))
    b.append(_particles(px - 5, 142, 4, 158, AMBER, dur=3.2, step=.8, r=3.8, cls='fe-fall'))
    # 通道标签（外置，互不压图）
    b.append('<g class="fe-stage" style="animation-delay:2.5s">'
             + arrow(px + 30, 296, px + 30, 176, color=BLUE, w=3.2)
             + txt(px + 44, 226, '导管 ↑', fs=14.5, fill=BLUE, weight=700, anchor='start')
             + txt(px + 44, 250, '水、无机盐', fs=13, fill=MUT, anchor='start')
             + txt(px + 44, 272, '在木质部', fs=13, fill=MUT, anchor='start') + '</g>')
    b.append('<g class="fe-stage" style="animation-delay:7.5s">'
             + arrow(px - 30, 176, px - 30, 296, color=AMBER, w=3.2)
             + txt(px - 44, 226, '筛管 ↓', fs=14.5, fill=AMBER, weight=700, anchor='end')
             + txt(px - 44, 250, '有机物', fs=13, fill=MUT, anchor='end')
             + txt(px - 44, 272, '在韧皮部', fs=13, fill=MUT, anchor='end') + '</g>')
    b.append('</g>')  # up-left clip

    # ---- 右上：茎横切放大（与 fig_rootstem 同构图语言，缩小版） ----
    b.append(txt(624, 40, '茎横切放大', fs=16, fill=INK, weight=700))
    b.append(_stem_section('up', 624, 176, 102, labels_x=756))
    b.append(txt(624, 306, '形成层分裂使茎逐年加粗', fs=13.5, fill=MUT))

    # ---- 右下：缺素叶片对照 ----
    b.append(_card(500, 330, 484, 84, GREEN, '#F4FAF2', 'up'))
    lacks = [('缺氮', '叶发黄', '#E8D44D', '#B9A22E'), ('缺磷', '叶发紫', '#B48AC4', '#7A4E96'),
             ('缺钾', '叶缘焦枯', '#A8D8B0', '#8A6A2E')]
    for i, (name, sym, fill, vein) in enumerate(lacks):
        lx = 556 + i * 156
        b.append(f'<g data-part="{name}叶片">' + _leaf(lx - 36, 400, 60, -30, fill, vein=vein))
        if name == '缺钾':
            b.append(f'<path d="M {lx + 2} 372 q 14 4 20 14 q -12 2 -20 -4 Z" fill="#C98F3D" opacity=".9"/>')
        b.append('</g>')
        b.append(txt(lx + 4, 354, name, fs=14.5, fill=GREEN, weight=700))
        b.append(txt(lx + 34, 404, sym, fs=13, fill=MUT))
    # ---- 底部阶段条：①吸收 ②上行 ③蒸腾/光合 ④下行（与粒子/标签同步） ----
    for i, t in enumerate(('① 根毛吸收', '② 导管上行', '③ 叶蒸腾 · 光合', '④ 筛管下行')):
        b.append(_pill(140 + i * 240, 444, t, (BLUE, BLUE, GREEN, AMBER)[i], delay=i * 2.5))
    return svg(w, h, ''.join(b))
