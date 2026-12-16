# -*- coding: utf-8 -*-
"""第一章配图（整图重绘版）。

每幅图都是一个完整场景而非孤立图标：显微切片台、盆腔轮廓、鸟巢、
实验台、土壤剖面、枝条与果园、池塘水体。形态参照真实标本/显微结构
程序化绘制（原创 SVG，无外部图片）：渐变塑形、纹理斑点、柔和投影、
高光；标签统一为胶囊 + 折线引线 + 锚点，互不重叠、不出画布。

动画语言：到达 easeOut(.22,1,.36,1) / 生长 smooth(.45,.05,.2,1) /
弹跳 spring(.34,1.4,.5,1) / 下落 gravity(.5,0,.8,.4)。循环均含
「动作—停顿保持—回位」的分阶段节奏；沿路径的物质运输（卵细胞、
生长素、食物泡、水分）用 animateMotion + keyPoints 实现停顿式行进。
主要结构组带 data-part="中文部位名"，供页面标签联动高亮。
"""
import math

from figbase import (AMBER, BLUE, GREEN, GRAY, INK, LINE, PAPER, PURPLE, RED, SOFT, TEAL,
                     arrow, box, defs, multi, sp, svg, txt)

MUT = '#5C7280'      # 次要文字（13px 仍可读）
FAINT = '#7E939E'
BROWN = '#8C7A5B'

_STYLE = """<style>
[class*="fb2-"]{transform-box:fill-box}
.fb2-swell{transform-origin:center;animation:fb2-swell 3.4s cubic-bezier(.45,.05,.2,1) infinite alternate}
@keyframes fb2-swell{0%,24%{transform:scale(.965)}74%,100%{transform:scale(1.035)}}
.fb2-pulse{transform-origin:center;animation:fb2-pulse 2.8s cubic-bezier(.45,.05,.2,1) infinite alternate}
@keyframes fb2-pulse{0%,28%{transform:scale(.97)}76%,100%{transform:scale(1.045)}}
.fb2-beat{transform-origin:center;filter:drop-shadow(0 0 5px rgba(214,69,80,.9));animation:fb2-beat 1.15s cubic-bezier(.34,1.4,.5,1) infinite}
@keyframes fb2-beat{0%,100%{transform:scale(1)}14%{transform:scale(1.55)}28%{transform:scale(1.05)}42%{transform:scale(1.36)}58%{transform:scale(.97)}72%{transform:scale(1)}}
.fb2-ring{transform-origin:center;animation:fb2-ring 1.15s cubic-bezier(.22,1,.36,1) infinite}
@keyframes fb2-ring{0%{transform:scale(.45);opacity:.9}55%{opacity:.3}84%,100%{transform:scale(2.1);opacity:0}}
.fb2-bob{animation:fb2-bob 4.6s cubic-bezier(.45,.05,.2,1) infinite alternate}
@keyframes fb2-bob{0%,20%{transform:translateY(2px) rotate(-.5deg)}78%,100%{transform:translateY(-4px) rotate(.6deg)}}
.fb2-sway{transform-origin:50% 96%;animation:fb2-sway 5.4s cubic-bezier(.45,.05,.2,1) infinite alternate}
@keyframes fb2-sway{0%{transform:rotate(-1.1deg)}36%{transform:rotate(.25deg)}70%{transform:rotate(.8deg)}100%{transform:rotate(1.15deg)}}
.fb2-flutter{transform-origin:8% 50%;animation:fb2-flutter 3.2s cubic-bezier(.45,.05,.2,1) infinite alternate}
@keyframes fb2-flutter{0%,26%{transform:rotate(-2.4deg)}76%,100%{transform:rotate(2.6deg)}}
.fb2-grow{transform-origin:50% 100%;animation:fb2-grow 5s cubic-bezier(.45,.05,.2,1) infinite}
@keyframes fb2-grow{0%,12%{transform:scale(.72) rotate(-1.4deg);opacity:.55}46%{transform:scale(1.035) rotate(.5deg);opacity:1}56%{transform:scale(.995)}64%,88%{transform:scale(1);opacity:1}100%{transform:scale(.72) rotate(-1.4deg);opacity:.55}}
.fb2-growy{transform-origin:50% 0;animation:fb2-growy 5s cubic-bezier(.45,.05,.2,1) infinite}
@keyframes fb2-growy{0%,12%{transform:scaleY(.45);opacity:.45}46%{transform:scaleY(1.04);opacity:1}56%{transform:scaleY(.99)}64%,88%{transform:scaleY(1);opacity:1}100%{transform:scaleY(.45);opacity:.45}}
.fb2-flow{stroke-dasharray:3 11;animation:fb2-dash 1.1s linear infinite}
.fb2-flow-slow{stroke-dasharray:2.5 13;animation:fb2-dash 1.8s linear infinite}
@keyframes fb2-dash{to{stroke-dashoffset:-56}}
.fb2-card{opacity:0;transform-origin:center;filter:drop-shadow(0 4px 9px rgba(44,131,85,.45));animation:fb2-card 9s cubic-bezier(.22,1,.36,1) infinite}
@keyframes fb2-card{0%{opacity:0;transform:scale(.992)}4%{opacity:.95;transform:scale(1.005)}8%,19%{opacity:.95;transform:scale(1)}26%,100%{opacity:0;transform:scale(.996)}}
.fb2-labglow{transform-origin:center;animation:fb2-labglow 9s cubic-bezier(.22,1,.36,1) infinite}
@keyframes fb2-labglow{0%,100%{opacity:.6}5%,19%{opacity:1}28%{opacity:.6}}
.fb2-drop{filter:drop-shadow(0 0 3px rgba(42,107,168,.6));animation:fb2-drop 2.6s cubic-bezier(.5,0,.8,.4) infinite}
@keyframes fb2-drop{0%{transform:translateY(-12px) scaleY(.9);opacity:0}20%{opacity:.95}68%{transform:translateY(8px) scaleY(1.16);opacity:.95}84%{transform:translateY(12px) scaleY(.8);opacity:.45}100%{transform:translateY(13px) scaleY(.65);opacity:0}}
.fb2-bubble{animation:fb2-bubble 5.5s cubic-bezier(.45,.05,.35,1) infinite}
@keyframes fb2-bubble{0%{transform:translate(0,10px);opacity:0}14%{opacity:.85}55%{transform:translate(4px,-26px);opacity:.8}86%{transform:translate(-3px,-52px);opacity:.5}100%{transform:translate(0,-62px);opacity:0}}
.fb2-spin{transform-origin:center;animation:fb2-spin 14s linear infinite}
@keyframes fb2-spin{to{transform:rotate(360deg)}}
.fb2-shimmer{animation:fb2-shimmer 3.8s cubic-bezier(.45,.05,.2,1) infinite alternate}
@keyframes fb2-shimmer{0%,30%{opacity:.25}78%,100%{opacity:.75}}
.fb2-wave{transform-origin:50% 50%;animation:fb2-wave 2.2s cubic-bezier(.45,.05,.2,1) infinite alternate}
@keyframes fb2-wave{0%,22%{transform:rotate(-2.6deg)}78%,100%{transform:rotate(2.6deg)}}
.fb2-flag{transform-origin:100% 100%;animation:fb2-flag 1.9s cubic-bezier(.45,.05,.2,1) infinite alternate}
.fb2-flag-r{transform-origin:0 100%;animation:fb2-flag 1.9s cubic-bezier(.45,.05,.2,1) infinite alternate-reverse}
@keyframes fb2-flag{0%,20%{transform:rotate(-7deg)}80%,100%{transform:rotate(6deg)}}
.fb2-contract{transform-origin:center;animation:fb2-contract 2.4s cubic-bezier(.45,.05,.2,1) infinite}
@keyframes fb2-contract{0%,55%{transform:scale(1.14);opacity:1}68%{transform:scale(.55);opacity:.75}80%,100%{transform:scale(1.14);opacity:1}}
.fb2-muscle{transform-origin:center;animation:fb2-muscle 2.6s cubic-bezier(.45,.05,.2,1) infinite alternate}
@keyframes fb2-muscle{0%,30%{transform:scaleX(1)}78%,100%{transform:scaleX(.93) scaleY(1.05)}}
.fb2-divide{transform-origin:center;animation:fb2-divide 4.4s cubic-bezier(.45,.05,.2,1) infinite}
@keyframes fb2-divide{0%,34%{transform:scale(1)}58%,82%{transform:scale(1.22,.82)}100%{transform:scale(1)}}
.fb2-stain{transform-origin:center;animation:fb2-stain 4.8s cubic-bezier(.22,1,.36,1) infinite}
@keyframes fb2-stain{0%,38%{opacity:0;transform:scale(.4)}58%,86%{opacity:.88;transform:scale(1)}100%{opacity:0;transform:scale(1.06)}}
.fb2-arrow{animation:fb2-arrow 2s cubic-bezier(.22,1,.36,1) infinite}
@keyframes fb2-arrow{0%,44%{transform:translateX(-3px);opacity:.45}66%,84%{transform:translateX(5px);opacity:1}100%{transform:translateX(-3px);opacity:.45}}
.fb2-node{transform-origin:center;filter:drop-shadow(0 0 4px rgba(178,58,44,.75));animation:fb2-node 7.2s cubic-bezier(.34,1.4,.5,1) infinite}
@keyframes fb2-node{0%,100%{transform:scale(1)}4%{transform:scale(1.8)}9%{transform:scale(.9)}14%{transform:scale(1.2)}20%{transform:scale(1)}}
.fb2-tl-lab{transform-origin:center;animation:fb2-tl-lab 7.2s cubic-bezier(.22,1,.36,1) infinite}
@keyframes fb2-tl-lab{0%,100%{opacity:.55}5%,20%{opacity:1}30%{opacity:.55}}
@media (prefers-reduced-motion:reduce){[class*="fb2-"]{animation:none!important}}
</style>"""


def _grad(gid, stops, radial=False, x1=0, y1=0, x2=0, y2=1):
    inner = ''.join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>'
                    for o, c, a in stops)
    if radial:
        return (f'<radialGradient id="{gid}" cx="38%" cy="30%" r="80%">{inner}'
                f'</radialGradient>')
    return (f'<linearGradient id="{gid}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">'
            f'{inner}</linearGradient>')


def _defs(*colors, grads=()):
    extra = ''.join(grads)
    extra += ('<filter id="fb2-shadow" x="-30%" y="-30%" width="160%" height="160%">'
              '<feDropShadow dx="0" dy="4" stdDeviation="5" flood-color="#22323B" '
              'flood-opacity="0.16"/></filter>')
    return defs(*colors).replace('</defs>', extra + '</defs>')


def _part(name, inner, cls=''):
    c = f' class="{cls}"' if cls else ''
    return f'<g data-part="{name}"{c}>{inner}</g>'


def _motion(path_d, dur=7.2, begin=0):
    """沿路径行进并在节点处停顿（keyPoints/keyTimes 分段保持）。"""
    return (f'<animateMotion dur="{dur}s" begin="{begin}s" repeatCount="indefinite" '
            f'calcMode="linear" keyPoints="0;0.3;0.3;0.62;0.62;0.92;0.92;1" '
            f'keyTimes="0;0.16;0.3;0.46;0.6;0.76;0.9;1" path="{path_d}"/>')


def _speckle(x, y, w, h, n, col, seed=1, rmax=2.2, op=.5):
    """确定性伪随机纹理斑点（土粒/气孔/胞质颗粒共用）。"""
    o = []
    for k in range(n):
        px = x + ((k * 73 + seed * 41) % max(int(w), 1))
        py = y + ((k * 47 + seed * 29) % max(int(h), 1))
        o.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{1 + (k % 3) * rmax / 2.4:.1f}" '
                 f'fill="{col}" opacity="{op}"/>')
    return ''.join(o)


def _leader(x, y, tx, ty, col, anchor='start'):
    mx = tx - 16 if anchor == 'start' else tx + 16
    return (f'<path d="M {x} {y} L {mx} {y} L {mx} {ty - 5}" fill="none" stroke="{col}" '
            f'stroke-width="1.3" stroke-dasharray="4 3"/>'
            f'<circle cx="{x}" cy="{y}" r="7" fill="{col}" opacity=".16"/>'
            f'<circle cx="{x}" cy="{y}" r="3.6" fill="{col}" stroke="#FFFFFF" stroke-width="1.3"/>')


def _lab(x, y, tx, ty, name, col, note=None, anchor='start'):
    """胶囊标签：白底圆角框 + 名称 + 说明，引线连到结构锚点。"""
    w = max(len(name) * 16.5, len(note or '') * 13.2) + 22
    hgt = 46 if note else 28
    rx = tx - 10 if anchor == 'start' else tx - w + 10
    o = _leader(x, y, tx, ty, col, anchor)
    o += (f'<rect x="{rx:.0f}" y="{ty - 21}" width="{w:.0f}" height="{hgt}" rx="10" '
          f'fill="#FFFFFF" fill-opacity=".94" stroke="{col}" stroke-width="1.2" '
          f'filter="url(#fb2-shadow)"/>')
    o += txt(tx, ty, name, fs=15.5, fill=col, weight=700, anchor=anchor)
    if note:
        o += txt(tx, ty + 20, note, fs=13, fill=MUT, anchor=anchor)
    return o


def _leaf(cx, cy, ln, wd, ang, fill, stroke, vein=None):
    """一片真叶：叶尖、叶缘弧线、侧脉与高光，ang 为叶尖方向（度）。"""
    d = (f'M 0 0 C {ln * .32} {-wd} {ln * .78} {-wd * .72} {ln} 0 '
         f'C {ln * .78} {wd * .72} {ln * .32} {wd} 0 0 Z')
    v = vein or stroke
    side = ''.join(
        f'<path d="M {ln * t} 0 Q {ln * (t + .13)} {-wd * .42} {ln * (t + .24)} {-wd * .58}" '
        f'stroke="{v}" stroke-width="1" fill="none" opacity=".5"/>'
        f'<path d="M {ln * t} 0 Q {ln * (t + .13)} {wd * .42} {ln * (t + .24)} {wd * .58}" '
        f'stroke="{v}" stroke-width="1" fill="none" opacity=".5"/>'
        for t in (.22, .44, .64))
    return (f'<g transform="translate({cx} {cy}) rotate({ang})">'
            f'<path d="{d}" fill="#22323B" opacity=".12" transform="translate(2 3)"/>'
            f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>'
            f'<path d="M {ln * .1} {-wd * .34} Q {ln * .5} {-wd * .62} {ln * .86} {-wd * .18}" '
            f'fill="none" stroke="#FFFFFF" stroke-width="{max(wd * .16, 1.6):.1f}" '
            f'opacity=".4" stroke-linecap="round"/>'
            f'<path d="M 0 0 L {ln * .97} 0" stroke="{v}" stroke-width="1.5" opacity=".75"/>'
            f'{side}</g>')


def _x_chrom(cx, cy, col, s=13, w=4.2, op=1):
    return (f'<path d="M {cx - s} {cy - s} L {cx + s} {cy + s}" stroke="{col}" stroke-width="{w}" '
            f'stroke-linecap="round" opacity="{op}"/>'
            f'<path d="M {cx + s} {cy - s} L {cx - s} {cy + s}" stroke="{col}" stroke-width="{w}" '
            f'stroke-linecap="round" opacity="{op}"/>')


def _rod(cx, cy, col, h=22, w=4.2, op=1):
    return (f'<path d="M {cx} {cy - h / 2} L {cx} {cy + h / 2}" stroke="{col}" stroke-width="{w}" '
            f'stroke-linecap="round" opacity="{op}"/>')


# =====================================================================
# 1.1 植物组织与动物组织 —— 显微切片台：九张组织切片卡依次高亮
# =====================================================================
def _ico_protect(x, y, w, h):
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#EFF7E9"/>']
    o.append(f'<path d="M {x} {y + 12} Q {x + w * .25} {y + 4} {x + w * .5} {y + 12} '
             f'T {x + w} {y + 12}" fill="none" stroke="#C9A24A" stroke-width="5" stroke-linecap="round"/>')
    for cx in (x + 18, x + 48, x + 96, x + 120):
        o.append(f'<path d="M {cx - 14} {y + 16} Q {cx} {y + 10} {cx + 14} {y + 16} L {cx + 13} {y + 44} '
                 f'Q {cx} {y + 50} {cx - 13} {y + 44} Z" fill="#DDF0E2" stroke="{GREEN}" stroke-width="1.4"/>'
                 f'<circle cx="{cx - 4}" cy="{y + 32}" r="3.6" fill="{GREEN}" opacity=".65"/>')
    sx = x + w * .54  # 气孔：两个保卫细胞 + 气孔腔
    o.append(f'<g class="fb2-pulse"><path d="M {sx - 5} {y + 17} q -9 13 0 28 q 6 -14 0 -28 Z" '
             f'fill="#9FD3AE" stroke="{GREEN}" stroke-width="1.4"/>'
             f'<path d="M {sx + 6} {y + 17} q 9 13 0 28 q -6 -14 0 -28 Z" fill="#9FD3AE" '
             f'stroke="{GREEN}" stroke-width="1.4"/>'
             f'<ellipse cx="{sx + .5}" cy="{y + 31}" rx="3.2" ry="10" fill="#FFFFFF"/></g>')
    for cx in (x + 24, x + 58, x + 92, x + 120):
        o.append(f'<circle cx="{cx}" cy="{y + h - 14}" r="13" fill="#EAF5DC" stroke="#9BC27A" stroke-width="1.2"/>')
        for a in (30, 150, 260):
            o.append(f'<ellipse cx="{cx + 8 * math.cos(math.radians(a)):.0f}" '
                     f'cy="{y + h - 14 + 8 * math.sin(math.radians(a)):.0f}" rx="4.4" ry="2.6" fill="#5F9E4E"/>')
    return ''.join(o)


def _ico_vessel(x, y, w, h):
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#F2F8FC"/>']
    o.append(f'<rect x="{x + 18}" y="{y + 4}" width="34" height="{h - 8}" rx="14" '
             f'fill="url(#og-vessel)" stroke="{BLUE}" stroke-width="1.8"/>')
    for k in range(6):
        o.append(f'<path d="M {x + 19} {y + 14 + k * (h - 24) / 5:.0f} q 16 -7 32 0" '
                 f'stroke="{BLUE}" stroke-width="1.6" fill="none" opacity=".55"/>')
    o.append(f'<path class="fb2-flow" d="M {x + 35} {y + h - 10} L {x + 35} {y + 10}" '
             f'stroke="{BLUE}" stroke-width="3.4" stroke-linecap="round" fill="none"/>')
    o.append(txt(x + 35, y + h - 2, '水↑', fs=11, fill=BLUE, weight=700))
    o.append(f'<rect x="{x + 72}" y="{y + 4}" width="24" height="{h - 8}" rx="10" '
             f'fill="#FDF3DF" stroke="{AMBER}" stroke-width="1.8"/>'
             f'<rect x="{x + 100}" y="{y + 12}" width="15" height="{h - 24}" rx="7" '
             f'fill="#F7E3BC" stroke="{AMBER}" stroke-width="1.3"/>'
             f'<circle cx="{x + 107.5}" cy="{y + h / 2}" r="4" fill="{AMBER}"/>')
    for yy in (y + h * .36, y + h * .68):
        o.append(f'<line x1="{x + 73}" y1="{yy:.0f}" x2="{x + 95}" y2="{yy:.0f}" '
                 f'stroke="{AMBER}" stroke-width="3.2"/>')
        o.append(''.join(f'<circle cx="{x + 77 + k * 5}" cy="{yy:.0f}" r="1.2" fill="#FFFFFF"/>'
                         for k in range(4)))
    o.append(f'<path class="fb2-flow-slow" d="M {x + 84} {y + 10} L {x + 84} {y + h - 12}" '
             f'stroke="{AMBER}" stroke-width="3.2" stroke-linecap="round" fill="none"/>')
    return ''.join(o)


def _ico_nutri(x, y, w, h):
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#F6FAEE"/>']
    for cx, cy, r in ((x + 34, y + 30, 27), (x + 88, y + 26, 24), (x + 62, y + h - 22, 25),
                      (x + 112, y + h - 18, 19)):
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#EFF7E2" stroke="#7FA45A" stroke-width="1.6"/>'
                 f'<circle cx="{cx}" cy="{cy}" r="{r - 9}" fill="#F8FCF0" stroke="#B9D69A"/>')
        for a in (15, 95, 185, 285):
            px, py = cx + (r - 5) * math.cos(math.radians(a)), cy + (r - 5) * math.sin(math.radians(a))
            o.append(f'<ellipse class="fb2-shimmer" cx="{px:.0f}" cy="{py:.0f}" rx="6" ry="3.6" '
                     f'fill="#5F9E4E" transform="rotate({a + 90} {px:.0f} {py:.0f})"/>')
        o.append(f'<circle cx="{cx - r + 10}" cy="{cy + 5}" r="5" fill="{PURPLE}" opacity=".85"/>')
    return ''.join(o)


def _ico_mech(x, y, w, h):
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#FBF4E4"/>']
    for cy, ln in ((y + 18, 116), (y + h / 2, 124), (y + h - 18, 116)):
        cx = x + w / 2
        o.append(f'<path d="M {cx - ln / 2} {cy} Q {cx} {cy - 14} {cx + ln / 2} {cy} '
                 f'Q {cx} {cy + 14} {cx - ln / 2} {cy} Z" fill="#F6E7C9" stroke="{AMBER}" stroke-width="3.2"/>'
                 f'<path d="M {cx - ln / 2 + 20} {cy} L {cx + ln / 2 - 20} {cy}" stroke="{AMBER}" '
                 f'stroke-width="2.4" stroke-linecap="round" opacity=".8"/>')
        for t in (-.28, 0, .28):
            o.append(f'<path d="M {cx + ln * t:.0f} {cy - 8} q 5 8 0 16" fill="none" '
                     f'stroke="{AMBER}" stroke-width="1.2" opacity=".5"/>')
    return ''.join(o)


def _ico_meri(x, y, w, h):
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#F4F0FB"/>']
    for r in range(3):
        for c in range(5):
            cx, cy = x + 16 + c * 27 + (7 if r % 2 else 0), y + 15 + r * (h - 26) / 2
            cls = ' class="fb2-divide"' if (r, c) == (1, 2) else ''
            o.append(f'<g{cls}><rect x="{cx - 12}" y="{cy - 12}" width="24" height="24" rx="6" '
                     f'fill="#EFEAF9" stroke="{PURPLE}" stroke-width="1.4"/>'
                     f'<circle cx="{cx}" cy="{cy}" r="6.4" fill="{PURPLE}" opacity=".88"/>'
                     f'<circle cx="{cx}" cy="{cy}" r="2.2" fill="#FFFFFF"/></g>')
    return ''.join(o)


def _ico_epi(x, y, w, h):
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#FDF1EE"/>',
         f'<path d="M {x} {y + h - 8} L {x + w} {y + h - 8}" stroke="{RED}" stroke-width="3.4"/>']
    for i in range(6):
        cx = x + 13 + i * (w - 20) / 5
        if i == 3:
            o.append(f'<path d="M {cx - 10} {y + 22} q 10 -10 20 0 l -4 40 q 0 24 -6 24 q -6 0 -6 -24 Z" '
                     f'fill="#FBE9E4" stroke="{RED}" stroke-width="1.5"/>'
                     f'<circle class="fb2-pulse" cx="{cx}" cy="{y + 36}" r="7.5" fill="#F3C9C0"/>'
                     f'<ellipse cx="{cx}" cy="{y + h - 20}" rx="5.4" ry="7" fill="{PURPLE}" opacity=".85"/>')
        else:
            o.append(f'<path d="M {cx - 10} {y + 18} L {cx + 10} {y + 18} L {cx + 9} {y + h - 10} '
                     f'L {cx - 9} {y + h - 10} Z" fill="#FDECE8" stroke="{RED}" stroke-width="1.5"/>'
                     f'<ellipse cx="{cx}" cy="{y + h - 26}" rx="5.4" ry="8.4" fill="{PURPLE}" opacity=".85"/>')
        o.append(''.join(f'<line x1="{cx - 7 + k * 4.6:.0f}" y1="{y + 18}" x2="{cx - 7 + k * 4.6:.0f}" '
                         f'y2="{y + 9}" stroke="{RED}" stroke-width="1.6"/>' for k in range(4)))
    return ''.join(o)


def _ico_conn(x, y, w, h):
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#FDF6EC"/>']
    for yy, ph in ((20, 0), (48, 14), (76, 6)):
        o.append(f'<path d="M {x - 2} {y + yy} q 18 {-10 + ph // 3} 36 0 t 36 0 t 36 0 t 30 0" '
                 f'fill="none" stroke="#E5A9A0" stroke-width="7" stroke-linecap="round" opacity=".75"/>')
    o.append(f'<path d="M {x + 4} {y + h - 6} q 38 -40 74 -48 t 52 -32" fill="none" '
             f'stroke="{AMBER}" stroke-width="1.8" stroke-dasharray="5 3"/>')
    o.append(f'<path d="M {x + 26} {y + 62} q 17 -12 32 -2 q -15 10 -32 2 Z" fill="#F7D9DE" '
             f'stroke="{RED}" stroke-width="1.4"/><circle cx="{x + 42}" cy="{y + 57}" r="4.2" fill="{PURPLE}"/>')
    o.append(f'<g class="fb2-swell"><circle cx="{x + 102}" cy="{y + h - 26}" r="19" fill="#FFF6DA" '
             f'stroke="{AMBER}" stroke-width="1.7"/><circle cx="{x + 102}" cy="{y + h - 26}" r="13" '
             f'fill="#FBEFC4"/><ellipse cx="{x + 117}" cy="{y + h - 16}" rx="3.6" ry="5.4" '
             f'fill="{PURPLE}" opacity=".85"/></g>')
    for dx, dy in ((18, 34), (64, 24), (112, 40)):
        o.append(f'<circle cx="{x + dx}" cy="{y + dy}" r="5" fill="#F6C6C0" stroke="{RED}" stroke-width="1.1"/>')
    return ''.join(o)


def _ico_muscle(x, y, w, h):
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#FDF1EE"/>']
    for r in range(3):
        yy = y + 8 + r * (h - 14) / 3
        o.append(f'<g class="fb2-muscle" style="animation-delay:{r * .35}s">'
                 f'<rect x="{x + 4}" y="{yy:.0f}" width="{w - 8}" height="24" rx="11" '
                 f'fill="#F9DCD4" stroke="{RED}" stroke-width="1.6"/>')
        for k in range(9):
            o.append(f'<rect x="{x + 13 + k * (w - 26) / 8:.0f}" y="{yy + 2:.0f}" width="6" '
                     f'height="20" fill="{RED}" opacity=".42"/>')
        for k in range(3):
            o.append(f'<ellipse cx="{x + 26 + k * 42}" cy="{yy + 5:.0f}" rx="6" ry="3" '
                     f'fill="{PURPLE}" opacity=".88"/>')
        o.append('</g>')
    return ''.join(o)


def _ico_neuron(x, y, w, h):
    cy = y + h / 2
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#F4F0FB"/>']
    for dx, dy in ((-30, -26), (-36, 2), (-26, 28), (-8, -36), (-40, -14)):
        o.append(f'<path d="M {x + 42} {cy} q {dx * .55:.0f} {dy * .55:.0f} {dx} {dy}" fill="none" '
                 f'stroke="{PURPLE}" stroke-width="2.8" stroke-linecap="round"/>'
                 f'<circle cx="{x + 42 + dx}" cy="{cy + dy}" r="2.6" fill="{PURPLE}"/>')
    o.append(f'<path d="M {x + 24} {cy - 16} q 18 -18 36 0 q 10 18 -5 31 q -20 13 -36 -5 '
             f'q -8 -15 5 -26 Z" fill="#EFEAF9" stroke="{PURPLE}" stroke-width="2"/>'
             f'<circle cx="{x + 42}" cy="{cy}" r="10" fill="#D9D0F2" stroke="{PURPLE}" stroke-width="1.4"/>'
             f'<circle cx="{x + 42}" cy="{cy}" r="3.8" fill="{PURPLE}"/>')
    for k in range(3):
        o.append(f'<rect x="{x + 64 + k * 20}" y="{cy - 9}" width="16" height="18" rx="8" '
                 f'fill="#F7E3BC" stroke="{AMBER}" stroke-width="1.6"/>')
    axon = f'M {x + 56} {cy} L {x + w - 8} {cy}'
    o.append(f'<path d="{axon}" stroke="{PURPLE}" stroke-width="2.6"/>'
             f'<path d="M {x + w - 14} {cy} q 6 -10 8 -16 M {x + w - 14} {cy} q 7 3 8 9" fill="none" '
             f'stroke="{PURPLE}" stroke-width="2.4" stroke-linecap="round"/>')
    o.append(f'<circle r="4.4" fill="{PURPLE}" stroke="#FFFFFF" stroke-width="1.3" opacity=".95">'
             + _motion(axon, dur=3.6) + '</circle>')
    return ''.join(o)


def fig_organs(w=1020, h=618):
    b = [_defs(GREEN, BLUE, AMBER, PURPLE, RED, TEAL, grads=[
        _grad('og-plant', [(0, '#F4FAF4', 1), (1, '#DFEFE0', 1)]),
        _grad('og-animal', [(0, '#FEF6F3', 1), (1, '#F9E4DC', 1)]),
        _grad('og-vessel', [(0, '#EAF3FC', 1), (1, '#B9D6F0', 1)], x2=1, y2=0),
        _grad('og-bench', [(0, '#EDF4F2', 1), (1, '#DCE9E4', 1)]),
    ]), _STYLE]
    b.append(f'<rect x="0" y="0" width="{w}" height="{h}" fill="url(#og-bench)"/>')
    b.append(_speckle(0, 0, w, h, 90, '#B9CFC6', seed=3, op=.35))
    # 显微镜剪影（左上/右下角落，衬托切片台场景）
    b.append(f'<g opacity=".16" fill="{TEAL}"><path d="M 968 548 l 26 -64 12 5 -24 62 Z"/>'
             f'<rect x="946" y="556" width="62" height="10" rx="5"/>'
             f'<rect x="958" y="530" width="44" height="8" rx="4"/></g>')
    for px, col, grad, title, sub in (
            (14, GREEN, 'og-plant', '植物的五种基本组织', '形态相似、结构和功能相同的细胞群 → 组织'),
            (514, RED, 'og-animal', '动物的四种基本组织', '同一器官里常同时存在多种组织')):
        b.append(f'<rect x="{px}" y="12" width="492" height="562" rx="18" fill="url(#{grad})" '
                 f'stroke="{col}" stroke-width="1.6" filter="url(#fb2-shadow)"/>')
        b.append(txt(px + 246, 46, title, fs=22, fill=col, weight=700))
        b.append(txt(px + 246, 70, sub, fs=13, fill=MUT))

    plant = [
        ('保护组织', '根、茎、叶表面的表皮', '保护内部柔嫩部分', _ico_protect, GREEN),
        ('输导组织', '导管运水，筛管运有机物', '运输，贯穿根、茎、叶', _ico_vessel, BLUE),
        ('营养组织', '壁薄、液泡大，含叶绿体', '储藏营养、光合作用', _ico_nutri, '#5F8C34'),
        ('机械组织', '细胞壁增厚，茎与叶柄多', '支撑与保护', _ico_mech, AMBER),
        ('分生组织', '根尖、茎尖，细胞小核大', '持续或周期性分裂', _ico_meri, PURPLE),
    ]
    y = 84
    for i, (name, where, func, icon, col) in enumerate(plant):
        card = [f'<rect x="28" y="{y}" width="464" height="88" rx="13" fill="#FFFFFF" '
                f'stroke="{col}" stroke-width="1.5" filter="url(#fb2-shadow)"/>',
                f'<clipPath id="og-p{i}"><rect x="40" y="{y + 9}" width="136" height="70" rx="9"/></clipPath>',
                f'<g clip-path="url(#og-p{i})">{icon(40, y + 9, 136, 70)}</g>',
                f'<rect x="40" y="{y + 9}" width="136" height="70" rx="9" fill="none" '
                f'stroke="{col}" stroke-width="1.1"/>',
                f'<g class="fb2-labglow" style="animation-delay:{i}s">'
                + txt(192, y + 32, name, fs=19, fill=col, anchor='start', weight=700)
                + txt(192, y + 56, where, fs=13.5, fill=INK, anchor='start')
                + txt(192, y + 77, '作用：' + func, fs=13.5, fill=MUT, anchor='start') + '</g>',
                f'<rect class="fb2-card" style="animation-delay:{i}s" x="28" y="{y}" '
                f'width="464" height="88" rx="13" fill="none" stroke="{col}" stroke-width="3.2" opacity="0"/>']
        b.append(_part(name, ''.join(card)))
        y += 94
    b.append(txt(260, 566, '叶、茎横切面上能同时找到五类组织', fs=13, fill=FAINT))

    animal = [
        ('上皮组织', '覆盖体表、衬在管道内壁', '保护、分泌、吸收', _ico_epi),
        ('结缔组织', '血液、骨、脂肪、肌腱', '支持、连接、营养、保护', _ico_conn),
        ('肌肉组织', '心肌、骨骼肌、平滑肌', '收缩与舒张，产生运动', _ico_muscle),
        ('神经组织', '神经元与神经胶质细胞', '接受刺激、传导兴奋', _ico_neuron),
    ]
    y = 84
    for i, (name, where, func, icon) in enumerate(animal):
        card = [f'<rect x="528" y="{y}" width="464" height="110" rx="13" fill="#FFFFFF" '
                f'stroke="{RED}" stroke-width="1.5" filter="url(#fb2-shadow)"/>',
                f'<clipPath id="og-a{i}"><rect x="540" y="{y + 10}" width="136" height="90" rx="9"/></clipPath>',
                f'<g clip-path="url(#og-a{i})">{icon(540, y + 10, 136, 90)}</g>',
                f'<rect x="540" y="{y + 10}" width="136" height="90" rx="9" fill="none" '
                f'stroke="{RED}" stroke-width="1.1"/>',
                f'<g class="fb2-labglow" style="animation-delay:{i + 5}s">'
                + txt(692, y + 40, name, fs=19, fill=RED, anchor='start', weight=700)
                + txt(692, y + 68, where, fs=13.5, fill=INK, anchor='start')
                + txt(692, y + 92, '功能：' + func, fs=13.5, fill=MUT, anchor='start') + '</g>',
                f'<rect class="fb2-card" style="animation-delay:{i + 5}s" x="528" y="{y}" '
                f'width="464" height="110" rx="13" fill="none" stroke="{RED}" stroke-width="3.2" opacity="0"/>']
        b.append(_part(name, ''.join(card)))
        y += 116
    b.append(txt(760, 566, '器官 = 多种组织按次序结合，如胃壁', fs=13, fill=FAINT))
    b.append(txt(510, 602, '组织 → 器官 → 系统 → 生物体：结构层次逐级构成', fs=14, fill=MUT, weight=600))
    return svg(w, h, ''.join(b))


# =====================================================================
# 1.2 人的生殖系统与胚胎发育 —— 盆腔轮廓中的子宫剖面 + 发育时间轴
# =====================================================================
def fig_human_repro(w=1020, h=586):
    b = [_defs(RED, AMBER, BLUE, grads=[
        _grad('hr-bg', [(0, '#FDF6F3', 1), (1, '#F7E6E0', 1)]),
        _grad('hr-wall', [(0, '#F9D3D8', 1), (.55, '#F2B3BD', 1), (1, '#E292A1', 1)], x2=1, y2=0),
        _grad('hr-cavity', [(0, '#FFF5F1', 1), (1, '#FCE0D8', 1)]),
        _grad('hr-fetus', [(0, '#FDEBD9', 1), (1, '#F3C69B', 1)], radial=True),
        _grad('hr-ovary', [(0, '#FDE8EA', 1), (1, '#EEB4C0', 1)], radial=True),
        _grad('hr-placenta', [(0, '#E88A90', 1), (1, '#C64B55', 1)], radial=True),
    ]), _STYLE]
    b.append(f'<rect x="0" y="0" width="{w}" height="{h}" fill="url(#hr-bg)"/>')
    cx = 278
    # 盆腔轮廓（淡色剪影：髂骨翼 + 骶骨，给子宫一个真实的身体位置）
    b.append(f'<path d="M 60 92 C 120 44 210 30 {cx} 34 C 360 30 452 48 506 96 '
             f'C 486 150 470 226 452 300 C 438 362 420 420 396 462 L 168 462 '
             f'C 140 414 118 352 104 292 C 88 222 72 152 60 92 Z" fill="#F3DCD4" opacity=".55"/>')
    b.append(f'<path d="M 96 128 C 150 84 226 66 {cx} 68 C 340 66 420 88 470 130" fill="none" '
             f'stroke="#DDB4A6" stroke-width="10" stroke-linecap="round" opacity=".6"/>')
    b.append(f'<ellipse cx="{cx}" cy="468" rx="190" ry="15" fill="#8C4A52" opacity=".13"/>')

    tubes, ovaries = [], []
    for sgn in (-1, 1):
        tube = (f'M {cx + 92 * sgn} 132 C {cx + 156 * sgn} 106 {cx + 204 * sgn} 102 '
                f'{cx + 234 * sgn} 126 C {cx + 252 * sgn} 142 {cx + 248 * sgn} 164 {cx + 228 * sgn} 172')
        tubes.append(f'<path d="{tube}" fill="none" stroke="#DE8B99" stroke-width="15" stroke-linecap="round"/>'
                     f'<path d="{tube}" fill="none" stroke="#F6CDD3" stroke-width="6" stroke-linecap="round"/>'
                     f'<path class="fb2-flow-slow" d="{tube}" fill="none" stroke="{RED}" '
                     f'stroke-width="3" stroke-linecap="round" opacity=".55"/>')
        for k in range(7):  # 伞端指状突起环抱卵巢
            a = math.radians(-76 + k * 32)
            fx, fy = cx + 236 * sgn, 158
            tubes.append(f'<path d="M {fx} {fy} q {17 * sgn * math.cos(a):.0f} {17 * math.sin(a):.0f} '
                         f'{27 * sgn * math.cos(a):.0f} {27 * math.sin(a):.0f}" fill="none" '
                         f'stroke="#DE8B99" stroke-width="5" stroke-linecap="round"/>')
        ox, oy = cx + 244 * sgn, 206
        ov = [f'<ellipse cx="{ox}" cy="{oy}" rx="34" ry="24" fill="url(#hr-ovary)" stroke="{RED}" '
              f'stroke-width="2" transform="rotate({-18 * sgn} {ox} {oy})" filter="url(#fb2-shadow)"/>']
        for dx, dy, r in ((-16, -6, 7), (2, -11, 9), (17, 2, 6.4), (-5, 8, 6), (14, -10, 4.6), (-20, 6, 4.4)):
            ov.append(f'<circle cx="{ox + dx}" cy="{oy + dy}" r="{r}" fill="#FFF6F7" stroke="#D98A97" stroke-width="1.3"/>'
                      f'<circle cx="{ox + dx}" cy="{oy + dy}" r="{r * .38:.1f}" fill="#E79CA8"/>')
        ov.append(f'<ellipse cx="{ox - 12}" cy="{oy - 12}" rx="13" ry="6" fill="#FFFFFF" opacity=".45" '
                  f'transform="rotate(-24 {ox - 12} {oy - 12})"/>')
        ovaries.append(''.join(ov))
        tubes.append(f'<path d="M {cx + 100 * sgn} 164 Q {cx + 176 * sgn} 194 {ox - 27 * sgn} {oy - 4}" '
                     f'fill="none" stroke="#D98A97" stroke-width="4" stroke-linecap="round"/>')
    b.append(_part('输卵管', ''.join(tubes)))
    b.append(_part('卵巢', ''.join(ovaries)))
    # 卵细胞自伞端沿输卵管向子宫停顿式行进（受精发生在途中）
    egg_path = (f'M {cx + 228} 172 C {cx + 248} 164 {cx + 252} 142 {cx + 234} 126 '
                f'C {cx + 204} 102 {cx + 156} 106 {cx + 92} 132')
    b.append(f'<g filter="url(#fb2-shadow)"><circle r="9" fill="#FFF3D0" stroke="{AMBER}" stroke-width="2">'
             + _motion(egg_path, dur=7.2) + '</circle>'
             f'<circle r="3.6" fill="{AMBER}">' + _motion(egg_path, dur=7.2) + '</circle></g>')

    uterus = (f'M {cx - 110} 124 C {cx - 110} 84 {cx - 60} 62 {cx} 62 C {cx + 60} 62 {cx + 110} 84 '
               f'{cx + 110} 124 C {cx + 110} 206 {cx + 86} 282 {cx + 42} 328 L {cx + 31} 368 '
               f'L {cx - 31} 368 L {cx - 42} 328 C {cx - 86} 282 {cx - 110} 206 {cx - 110} 124 Z')
    cavity = (f'M {cx - 82} 130 C {cx - 82} 100 {cx - 44} 88 {cx} 88 C {cx + 44} 88 {cx + 82} 100 '
              f'{cx + 82} 130 C {cx + 82} 202 {cx + 63} 268 {cx + 27} 314 L {cx + 15} 346 '
              f'L {cx - 15} 346 L {cx - 27} 314 C {cx - 63} 268 {cx - 82} 202 {cx - 82} 130 Z')
    muscle = ''.join(
        f'<path d="M {cx - 100 + k * 4} {150 + k * 34} q 100 26 200 0" fill="none" '
        f'stroke="#D98A97" stroke-width="2" opacity=".4"/>' for k in range(5))
    b.append(_part('子宫',
                   f'<path d="{uterus}" fill="url(#hr-wall)" stroke="{RED}" stroke-width="2.6" '
                   f'filter="url(#fb2-shadow)"/>{muscle}'
                   f'<path d="{cavity}" fill="url(#hr-cavity)" stroke="#D98A97" stroke-width="1.7"/>'
                   f'<path d="M {cx - 88} 116 C {cx - 60} 76 {cx - 20} 66 {cx + 26} 70" fill="none" '
                   f'stroke="#FFFFFF" stroke-width="7" stroke-linecap="round" opacity=".4"/>'))

    placenta = [f'<path d="M {cx + 20} 94 C {cx + 60} 89 {cx + 82} 111 {cx + 80} 146 '
                f'C {cx + 78} 176 {cx + 54} 192 {cx + 30} 183 C {cx + 6} 175 {cx - 2} 146 {cx + 4} 120 '
                f'C {cx + 7} 104 {cx + 12} 96 {cx + 20} 94 Z" fill="url(#hr-placenta)" '
                f'stroke="{RED}" stroke-width="1.8"/>']
    for dx, dy in ((24, 116), (50, 109), (66, 132), (40, 140), (19, 157), (54, 164)):
        placenta.append(f'<path d="M {cx + dx - 12} {dy} q 12 -9 24 0 q -12 9 -24 0 Z" '
                        f'fill="#EFA0A6" opacity=".85"/>')
    placenta.append(_speckle(cx + 8, 100, 64, 76, 26, '#A93A44', seed=5, op=.4))
    b.append(_part('胎盘', ''.join(placenta), cls='fb2-pulse'))

    fetus = [f'<ellipse cx="{cx - 18}" cy="216" rx="50" ry="68" fill="url(#hr-fetus)" '
             f'stroke="{AMBER}" stroke-width="2" transform="rotate(16 {cx - 18} 216)"/>',
             f'<path d="M {cx - 38} 178 q 36 -32 64 -19 q 13 17 2 34" fill="none" stroke="{AMBER}" '
             f'stroke-width="14" stroke-linecap="round"/>',
             f'<path d="M {cx - 38} 178 q 36 -32 64 -19 q 13 17 2 34" fill="none" stroke="#FDEBD9" '
             f'stroke-width="9" stroke-linecap="round"/>']
    for k in range(4):
        fetus.append(f'<circle cx="{cx + 36 + k * 5}" cy="{188 + k * 2}" r="3.2" fill="#FDEBD9" '
                     f'stroke="{AMBER}"/>')
    fetus += [f'<path d="M {cx - 2} 224 q 34 6 38 34 q 2 17 -13 21" fill="none" stroke="{AMBER}" '
              f'stroke-width="11" stroke-linecap="round"/>',
              f'<path d="M {cx - 2} 224 q 34 6 38 34 q 2 17 -13 21" fill="none" stroke="#FDEBD9" '
              f'stroke-width="7" stroke-linecap="round"/>',
              f'<circle cx="{cx + 2}" cy="278" r="40" fill="url(#hr-fetus)" stroke="{AMBER}" stroke-width="2"/>',
              f'<path d="M {cx - 22} 254 q 24 -15 48 -2" fill="none" stroke="{AMBER}" stroke-width="1.8" opacity=".7"/>',
              f'<path d="M {cx + 15} 282 q 8 4 14 0" fill="none" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>',
              f'<circle cx="{cx - 15}" cy="284" r="7.5" fill="none" stroke="{AMBER}" stroke-width="1.6"/>',
              f'<path d="M {cx + 26} 299 q 5 4 11 1" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/>',
              f'<ellipse cx="{cx - 30}" cy="196" rx="20" ry="34" fill="#FFFFFF" opacity=".3" '
              f'transform="rotate(18 {cx - 30} 196)"/>',
              f'<circle class="fb2-ring" cx="{cx - 20}" cy="232" r="11" fill="none" stroke="{RED}" '
              f'stroke-width="2" opacity="0"/>',
              f'<circle class="fb2-ring" style="animation-delay:.22s" cx="{cx - 20}" cy="232" r="11" '
              f'fill="none" stroke="{RED}" stroke-width="1.4" opacity="0"/>',
              f'<circle class="fb2-beat" cx="{cx - 20}" cy="232" r="6" fill="#D64550" '
              f'stroke="#FFFFFF" stroke-width="1.5"/>']
    b.append(_part('胎儿', ''.join(fetus), cls='fb2-swell'))

    cord = 'M ' + ' L '.join(f'{cx + 36 - k * 3.6:.0f} {176 + k * 6.8:.0f}' for k in range(9))
    cord_g = [f'<path d="{cord}" fill="none" stroke="{AMBER}" stroke-width="8" stroke-linecap="round"/>']
    for k in range(8):
        x0, y0 = cx + 36 - k * 3.6, 176 + k * 6.8
        cord_g.append(f'<path d="M {x0 - 4.5:.0f} {y0:.0f} q 4.5 5.5 9 1" fill="none" '
                      f'stroke="#B97213" stroke-width="1.3"/>')
    cord_g.append(f'<path class="fb2-flow" d="{cord}" fill="none" stroke="#D64550" '
                  f'stroke-width="3.2" stroke-linecap="round"/>')
    b.append(_part('脐带', ''.join(cord_g)))

    vagina = [f'<path d="M {cx - 17} 346 L {cx - 21} 444 M {cx + 17} 346 L {cx + 21} 444" '
              f'stroke="#E292A1" stroke-width="11" stroke-linecap="round"/>',
              f'<path d="M {cx} 352 L {cx} 438" stroke="#FFF3F0" stroke-width="7.5" stroke-linecap="round"/>']
    for k in range(4):
        vagina.append(f'<path d="M {cx - 14} {382 + k * 16} q 14 7 28 0" fill="none" '
                      f'stroke="#D98A97" stroke-width="1.5" opacity=".7"/>')
    b.append(_part('阴道', ''.join(vagina)))

    for name, note, ax, ay, ty, col in [
            ('输卵管', '伞端拾卵；精卵在此结合', cx + 204, 110, 84, RED),
            ('胎盘', '胎儿与母体交换物质', cx + 52, 176, 146, RED),
            ('卵巢', '产生卵细胞，分泌雌性激素', cx + 272, 210, 208, RED),
            ('脐带', '连接胎儿与胎盘，输送物质', cx + 18, 238, 270, AMBER),
            ('子宫', '胚胎和胎儿发育的场所', cx + 100, 268, 332, RED),
            ('阴道', '分娩时胎儿产出的通道', cx + 20, 418, 394, RED)]:
        b.append(_lab(ax, ay, 646, ty, name, col, note))

    ty = 508
    b.append(f'<rect x="40" y="{ty - 52}" width="940" height="104" rx="16" fill="#FFFFFF" '
             f'fill-opacity=".72" stroke="{LINE}" stroke-width="1.3"/>')
    b.append(f'<line x1="86" y1="{ty}" x2="934" y2="{ty}" stroke="#D9C6A8" stroke-width="3"/>')
    nodes = [(150, '受精', '精卵结合成受精卵'), (390, '植入', '胚泡植入子宫内膜'),
             (630, '第 8 周', '初具人形，器官形成'), (870, '第 38～40 周', '胎儿成熟，分娩出生')]
    for ni, (x, t, d) in enumerate(nodes):
        b.append(f'<circle cx="{x}" cy="{ty}" r="11" fill="#FFFFFF" stroke="{RED}" stroke-width="3"/>')
        b.append(f'<circle class="fb2-node" style="animation-delay:{ni * 1.8}s" cx="{x}" cy="{ty}" '
                 f'r="4.2" fill="{RED}"/>')
        b.append(f'<g class="fb2-tl-lab" style="animation-delay:{ni * 1.8}s">'
                 + txt(x, ty - 24, t, fs=16, fill=RED, weight=700)
                 + txt(x, ty + 34, d, fs=13, fill=MUT) + '</g>')
    travel = f'M 86 {ty} L 934 {ty}'
    for rr, dl, op in ((5, .18, .35), (3.4, .36, .2)):
        b.append(f'<circle r="{rr}" fill="{RED}" opacity="{op}">' + _motion(travel, 7.2, dl) + '</circle>')
    b.append(f'<circle r="7" fill="{RED}" stroke="#FFFFFF" stroke-width="1.8">'
             + _motion(travel, 7.2) + '</circle>')
    return svg(w, h, ''.join(b))


# =====================================================================
# 1.2 鸟卵结构 —— 鸟巢中的卵纵切，卵黄轻晃、气室气泡上升
# =====================================================================
def fig_egg(w=980, h=506):
    b = [_defs(AMBER, RED, BLUE, GREEN, grads=[
        _grad('eg-bg', [(0, '#FDF8EC', 1), (1, '#F3E7CB', 1)]),
        _grad('eg-shell', [(0, '#F9ECD0', 1), (.6, '#F0DDAF', 1), (1, '#DFC184', 1)], x2=1, y2=1),
        _grad('eg-albumen', [(0, '#FFFDF4', 1), (1, '#F5E7C6', 1)], radial=True),
        _grad('eg-yolk', [(0, '#FCD968', 1), (.62, '#F7BE2E', 1), (1, '#E2940F', 1)], radial=True),
        _grad('eg-air', [(0, '#EDF6FD', 1), (1, '#BCD9EF', 1)]),
    ]), _STYLE]
    b.append(f'<rect x="0" y="0" width="{w}" height="{h}" fill="url(#eg-bg)"/>')
    # 鸟巢：交错的草茎弧线托住卵的下半部
    nest = []
    for k in range(26):
        x0 = 210 + (k * 53) % 560
        y0 = 402 + (k * 29) % 44
        nest.append(f'<path d="M {x0} {y0} q {70 + (k % 5) * 26} {18 - (k % 4) * 12} '
                    f'{150 + (k % 4) * 34} {-6 + (k % 3) * 10}" fill="none" '
                    f'stroke="{"#A97E46" if k % 3 else "#C9A24A"}" stroke-width="{3.4 - (k % 3) * .7}" '
                    f'stroke-linecap="round" opacity=".85"/>')
    b.append(f'<ellipse cx="492" cy="446" rx="300" ry="20" fill="#8C7A5B" opacity=".18"/>')
    shell = ('M 206 256 C 206 144 320 82 466 84 C 624 86 744 150 774 230 '
             'C 786 262 772 300 734 334 C 664 396 548 430 438 428 C 312 426 206 362 206 256 Z')
    b.append(_part('卵壳',
                   f'<path d="{shell}" fill="url(#eg-shell)" stroke="#B98F3E" stroke-width="3.2" '
                   f'filter="url(#fb2-shadow)"/>'
                   + _speckle(250, 110, 500, 300, 70, '#C9A24A', seed=7, op=.45)
                   + f'<path d="M 268 168 C 320 112 420 94 512 100" fill="none" stroke="#FFFFFF" '
                     f'stroke-width="10" stroke-linecap="round" opacity=".35"/>'))
    inner = ('M 220 256 C 220 162 316 100 454 100 C 604 100 726 162 758 238 '
             'C 768 264 758 296 722 326 C 656 382 544 412 438 410 C 320 408 220 350 220 256 Z')
    b.append(_part('卵白',
                   f'<path d="{inner}" fill="url(#eg-albumen)" stroke="#D8BE84" stroke-width="1.7"/>'
                   f'<ellipse cx="492" cy="262" rx="202" ry="132" fill="#FDF6E0" '
                   f'stroke="#E9D9AC" stroke-width="1.5" opacity=".92"/>'
                   f'<ellipse cx="492" cy="262" rx="174" ry="112" fill="none" stroke="#F0E2BC" '
                   f'stroke-width="6" opacity=".35"/>'))
    b.append(_part('卵壳膜',
                   f'<path d="{inner}" fill="none" stroke="#CBB27E" stroke-width="4.5" opacity=".55" '
                   f'transform="translate(492 256) scale(.988) translate(-492 -256)"/>'))
    air = [f'<path d="M 228 214 C 240 154 292 114 352 106 C 322 148 300 196 292 244 '
           f'C 264 240 238 232 228 214 Z" fill="url(#eg-air)" stroke="{BLUE}" stroke-width="1.9"/>',
           f'<path d="M 292 244 C 300 196 322 148 352 106" fill="none" stroke="#9FB9CC" stroke-width="2.6"/>']
    for k, (dx, dy, r) in enumerate(((258, 196, 5), (282, 168, 4), (300, 140, 3.4))):
        air.append(f'<circle class="fb2-bubble" style="animation-delay:{k * 1.4}s" cx="{dx}" cy="{dy}" '
                   f'r="{r}" fill="#FFFFFF" stroke="{BLUE}" stroke-width="1.2" opacity="0"/>')
    b.append(_part('气室', ''.join(air)))

    yolk_g = []
    for sgn, x0, x1 in ((-1, 390, 254), (1, 594, 730)):
        pts = ' L '.join(f'{x0 + (x1 - x0) * (k / 14):.0f} '
                         f'{262 + 14 * math.sin(k / 14 * 9.4) * (1 - k / 14 * .4):.0f}'
                         for k in range(15))
        yolk_g.append(f'<path d="M {pts}" fill="none" stroke="#E4D3A8" stroke-width="9" '
                      f'stroke-linecap="round"/>'
                      f'<path d="M {pts}" fill="none" stroke="#C9B47E" stroke-width="2" '
                      f'stroke-dasharray="5 6" opacity=".85"/>')
    chalaza = ''.join(yolk_g)
    yolk = [f'<circle cx="492" cy="262" r="108" fill="url(#eg-yolk)" stroke="#C9850F" stroke-width="2.4"/>']
    for r, op in ((86, .35), (61, .28), (36, .22)):
        yolk.append(f'<circle cx="492" cy="262" r="{r}" fill="none" stroke="#D98F10" '
                    f'stroke-width="2.2" opacity="{op}"/>')
    yolk.append(_speckle(420, 190, 150, 150, 34, '#E8A81C', seed=11, op=.4))
    yolk.append(f'<ellipse cx="446" cy="204" rx="44" ry="25" fill="#FFFFFF" opacity=".36" '
                f'transform="rotate(-28 446 204)"/>')
    b.append('<g class="fb2-bob">' + _part('系带', chalaza) + _part('卵黄', ''.join(yolk)) + '</g>')
    embryo = [f'<ellipse cx="468" cy="160" rx="29" ry="14" fill="#FFF6DA" stroke="#C9850F" stroke-width="2"/>',
              f'<ellipse cx="468" cy="160" rx="15" ry="7" fill="#F7D98A" stroke="#C9850F" stroke-width="1.3"/>',
              f'<circle cx="468" cy="160" r="3.4" fill="#B97213"/>',
              f'<ellipse class="fb2-ring" cx="468" cy="160" rx="29" ry="14" fill="none" '
              f'stroke="{RED}" stroke-width="1.8" opacity="0"/>']
    b.append(_part('胚盘', ''.join(embryo), cls='fb2-pulse'))
    b.append(''.join(nest))

    for name, note, ax, ay, tx, ty, col, anc in [
            ('气室', '贮存空气，供胚胎呼吸', 286, 168, 188, 88, BLUE, 'end'),
            ('胚盘', '含细胞核，发育成胚胎', 484, 152, 548, 52, RED, 'start'),
            ('卵壳', '坚硬保护，表面有气孔', 668, 134, 800, 84, '#A9793F', 'start'),
            ('卵白', '提供水分与蛋白质', 696, 222, 800, 188, GREEN, 'start'),
            ('系带', '固定卵黄，减少震动', 314, 262, 188, 292, BROWN, 'end'),
            ('卵黄', '胚胎发育的主要营养', 450, 352, 800, 348, AMBER, 'start'),
            ('卵壳膜', '双层膜，气室在其间', 298, 390, 188, 414, BROWN, 'end')]:
        b.append(_lab(ax, ay, tx, ty, name, col, note, anc))
    b.append(txt(490, 486, '只有受精卵的胚盘才能发育成胚胎；气室在卵的钝端', fs=14, fill=FAINT))
    return svg(w, h, ''.join(b))


# =====================================================================
# 1.3 种子结构 —— 实验台上剖开的菜豆与玉米籽粒，碘液显色演示
# =====================================================================
def fig_seed(w=1020, h=486):
    b = [_defs(GREEN, AMBER, BLUE, RED, PURPLE, grads=[
        _grad('sd-bg', [(0, '#FCF9F0', 1), (1, '#F1E8D2', 1)]),
        _grad('sd-cot', [(0, '#FCF1D6', 1), (1, '#EAD09E', 1)], radial=True),
        _grad('sd-cot2', [(0, '#F3E2BC', 1), (1, '#DCBE82', 1)], radial=True),
        _grad('sd-endo', [(0, '#FDF3D8', 1), (1, '#EFd69C', 1)]),
        _grad('sd-embryo', [(0, '#E7F3D4', 1), (1, '#B5D694', 1)]),
        _grad('sd-bench', [(0, '#D9C6A8', 1), (1, '#B99A66', 1)]),
    ]), _STYLE]
    b.append(f'<rect x="0" y="0" width="{w}" height="{h}" fill="url(#sd-bg)"/>')
    b.append(f'<rect x="0" y="398" width="{w}" height="88" fill="url(#sd-bench)"/>')
    b.append(_speckle(0, 404, w, 76, 110, '#A97E46', seed=13, op=.4))
    b.append(f'<line x1="510" y1="36" x2="510" y2="394" stroke="{LINE}" stroke-width="2.4" '
             f'stroke-dasharray="7 7"/>')
    b.append(txt(248, 44, '菜豆种子（双子叶）', fs=20, fill=GREEN, weight=700))
    b.append(txt(748, 44, '玉米种子（单子叶）', fs=20, fill=AMBER, weight=700))
    # 培养皿
    for cx in (248, 748):
        b.append(f'<ellipse cx="{cx}" cy="392" rx="196" ry="26" fill="#EAF3F8" stroke="{BLUE}" '
                 f'stroke-width="2" opacity=".9"/>'
                 f'<ellipse cx="{cx}" cy="386" rx="196" ry="24" fill="#F4FAFC" stroke="{BLUE}" '
                 f'stroke-width="1.4" opacity=".95"/>')

    # —— 菜豆：后片子叶错开，前片肾形，胚夹在凹口 ——
    bean_back = (f'<path d="M 156 138 C 224 92 338 102 378 168 C 414 228 386 318 312 348 '
                 f'C 236 378 142 342 120 266 C 104 210 118 164 156 138 Z" fill="url(#sd-cot2)" '
                 f'stroke="#B99A66" stroke-width="2.4" filter="url(#fb2-shadow)"/>'
                 + _speckle(160, 140, 200, 190, 40, '#D9BE85', seed=17, op=.45))
    bean_front = (f'<path d="M 138 158 C 198 114 302 120 338 182 C 322 212 318 242 330 274 '
                  f'C 356 334 296 378 216 368 C 146 359 102 306 106 240 C 109 202 120 174 138 158 Z" '
                  f'fill="url(#sd-cot)" stroke="#B99A66" stroke-width="2.6"/>'
                  f'<path d="M 140 176 C 192 138 278 138 316 186" fill="none" stroke="#D9BE85" '
                  f'stroke-width="2.4" opacity=".85"/>'
                  f'<ellipse cx="196" cy="196" rx="52" ry="30" fill="#FFFFFF" opacity=".32" '
                  f'transform="rotate(-24 196 196)"/>'
                  + _speckle(140, 170, 170, 170, 36, '#E4C98F', seed=19, op=.5))
    b.append(_part('子叶', bean_back + bean_front))
    b.append(_part('种皮',
                   f'<path d="M 124 166 C 104 210 104 294 144 336" fill="none" stroke="{BROWN}" '
                   f'stroke-width="7" stroke-linecap="round"/>'
                   f'<path d="M 150 128 C 214 92 320 98 366 152" fill="none" stroke="{BROWN}" '
                   f'stroke-width="4.5" stroke-linecap="round" opacity=".65"/>'))
    b.append(_part('胚轴',
                   f'<path d="M 342 240 C 330 274 332 308 348 338" fill="none" stroke="{AMBER}" '
                   f'stroke-width="12" stroke-linecap="round"/>'
                   f'<path d="M 342 240 C 330 274 332 308 348 338" fill="none" stroke="#F3D9A8" '
                   f'stroke-width="5" stroke-linecap="round"/>'))
    plumule = (f'<g class="fb2-flutter">' + _leaf(344, 242, 50, 17, -130, '#DFF0CF', GREEN) + '</g>'
               f'<g class="fb2-flutter" style="animation-delay:.6s">'
               + _leaf(344, 242, 50, 17, -50, '#DFF0CF', GREEN) + '</g>')
    b.append(_part('胚芽', plumule))
    b.append(_part('胚根',
                   f'<path d="M 348 338 C 358 358 358 374 350 388 C 340 372 338 356 340 340 Z" '
                   f'fill="#FDECE8" stroke="{RED}" stroke-width="2"/>'))
    b.append(_part('种脐',
                   f'<ellipse cx="366" cy="210" rx="15" ry="8" fill="#E8D5A9" stroke="{BROWN}" '
                   f'stroke-width="1.7" transform="rotate(38 366 210)"/>'))
    # 碘液滴落到子叶 → 蓝色斑（淀粉显色）
    b.append(f'<ellipse class="fb2-stain" cx="222" cy="286" rx="34" ry="22" fill="#3B4FA0" opacity="0"/>')
    b.append(f'<path class="fb2-drop" d="M 222 226 q 8 13 0 19 q -8 -6 0 -19 Z" '
             f'fill="#8A6A42" stroke="{BROWN}" stroke-width="1.4"/>')
    b.append(txt(248, 432, '种皮 + 胚（胚芽、胚轴、胚根、子叶 ×2）', fs=13.5, fill=INK, weight=600))
    b.append(txt(248, 458, '营养在两片肥厚的子叶里 · 滴碘变蓝', fs=13.5, fill=MUT))
    for name, x, y, tx, ty, col in [('种皮', 112, 252, 92, 140, BROWN),
                                    ('子叶', 198, 272, 92, 336, GREEN),
                                    ('种脐', 366, 210, 424, 118, BROWN),
                                    ('胚芽', 326, 216, 424, 196, GREEN),
                                    ('胚轴', 338, 290, 424, 274, AMBER),
                                    ('胚根', 350, 362, 424, 352, RED)]:
        b.append(_lab(x, y, tx, ty, name, col, anchor='end' if tx < 100 else 'start'))

    # —— 玉米：籽粒纵切，胚在基部一侧，盾片贴胚乳 ——
    kernel = ('M 652 122 C 720 90 820 98 862 150 C 896 230 878 330 812 376 '
              'C 744 416 660 400 626 340 C 598 280 608 170 652 122 Z')
    endo = [f'<path d="{kernel}" fill="url(#sd-endo)" stroke="#C9A24A" stroke-width="3" '
            f'filter="url(#fb2-shadow)"/>',
            f'<path d="M 726 108 C 800 108 854 150 872 218 C 886 292 860 356 810 384 '
            f'C 772 344 752 268 754 196 C 755 156 746 124 726 108 Z" fill="#F5E3B4" '
            f'stroke="#D9BE85" stroke-width="1.6" opacity=".92"/>',
            f'<ellipse cx="788" cy="244" rx="56" ry="104" fill="#FBF1D8" opacity=".45"/>',
            _speckle(700, 130, 150, 240, 60, '#E4C98F', seed=23, op=.5),
            f'<ellipse class="fb2-stain" style="animation-delay:1.2s" cx="796" cy="196" rx="30" '
            f'ry="42" fill="#3B4FA0" opacity="0"/>']
    b.append(_part('胚乳', ''.join(endo)))
    b.append(f'<path class="fb2-drop" style="animation-delay:1.2s" d="M 796 118 q 8 13 0 19 '
             f'q -8 -6 0 -19 Z" fill="#8A6A42" stroke="{BROWN}" stroke-width="1.4"/>')
    b.append(_part('种皮和果皮',
                   f'<path d="M 642 136 C 614 192 610 292 636 344" fill="none" stroke="{BROWN}" '
                   f'stroke-width="7" stroke-linecap="round"/>'
                   f'<path d="M 660 114 C 726 88 816 96 858 144" fill="none" stroke="{BROWN}" '
                   f'stroke-width="4.5" stroke-linecap="round" opacity=".65"/>'))
    b.append(_part('子叶',
                   f'<path d="M 688 192 C 724 208 738 262 724 320 C 715 356 688 376 664 362 '
                   f'C 644 326 646 240 688 192 Z" fill="url(#sd-embryo)" stroke="{GREEN}" stroke-width="2.2"/>'
                   f'<path d="M 678 214 C 666 248 666 300 678 338" fill="none" stroke="{GREEN}" '
                   f'stroke-width="1.6" opacity=".6"/>'))
    b.append(_part('胚芽',
                   f'<path d="M 664 258 C 650 228 652 196 668 176 C 682 198 684 230 674 258 Z" '
                   f'fill="#DFF0CF" stroke="{GREEN}" stroke-width="2"/>'
                   f'<g class="fb2-flutter">' + _leaf(668, 194, 38, 12, -106, '#CDE8DA', GREEN) + '</g>'
                   f'<g class="fb2-flutter" style="animation-delay:.5s">'
                   + _leaf(668, 194, 34, 11, -68, '#CDE8DA', GREEN) + '</g>'))
    b.append(_part('胚轴',
                   f'<path d="M 668 262 L 666 308" stroke="{AMBER}" stroke-width="9" stroke-linecap="round"/>'))
    b.append(_part('胚根',
                   f'<path d="M 656 308 C 649 338 654 362 668 376 C 680 358 680 330 672 308 Z" '
                   f'fill="#FDECE8" stroke="{RED}" stroke-width="2"/>'))
    b.append(txt(748, 432, '种皮和果皮 + 胚乳 + 胚（含 1 片子叶）', fs=13.5, fill=INK, weight=600))
    b.append(txt(748, 458, '营养在胚乳里 · 胚乳滴碘变蓝', fs=13.5, fill=MUT))
    for name, x, y, tx, ty, col in [('胚乳', 792, 222, 902, 140, AMBER),
                                    ('子叶（盾片）', 718, 276, 902, 244, GREEN),
                                    ('胚芽', 664, 184, 600, 128, GREEN),
                                    ('种皮和果皮', 624, 276, 600, 240, BROWN),
                                    ('胚根', 668, 356, 600, 364, RED)]:
        b.append(_lab(x, y, tx, ty, name, col, anchor='end' if tx < 700 else 'start'))
    return svg(w, h, ''.join(b))


# =====================================================================
# 1.3 种子萌发 —— 四阶段土壤剖面 + 对照实验
# =====================================================================
def _soil(cx, surf, seed, wdt=208, dep=92):
    o = [f'<rect x="{cx - wdt / 2}" y="{surf}" width="{wdt}" height="{dep}" fill="url(#gm-soil)"/>']
    for k, yy in enumerate((surf + 26, surf + 54)):  # 土层分层
        o.append(f'<path d="M {cx - wdt / 2} {yy} q 26 -6 52 0 t 52 0 t 52 0 t 52 0" fill="none" '
                 f'stroke="#8A6A42" stroke-width="2" opacity=".45"/>')
    o.append(f'<path d="M {cx - wdt / 2} {surf} q 26 -7 52 0 t 52 0 t 52 0 t 52 0" fill="none" '
             f'stroke="#7A5A34" stroke-width="3.4"/>')
    o.append(_speckle(cx - wdt / 2 + 6, surf + 8, wdt - 12, dep - 16, 42, '#B98F5A',
                      seed=seed, rmax=3, op=.6))
    for k in range(8):
        px = cx - 88 + (k * 61 + seed * 31) % 176
        py = surf + 16 + (k * 43 + seed * 13) % (dep - 28)
        o.append(f'<ellipse cx="{px}" cy="{py}" rx="{4.5 + k % 3}" ry="{2.8 + k % 2}" '
                 f'fill="#8A6A42" opacity=".55"/>')
    o.append(f'<rect x="{cx - wdt / 2}" y="{surf}" width="{wdt}" height="10" fill="#6E5230" opacity=".3"/>')
    # 地表小草
    for k in range(7):
        gx = cx - 92 + k * 30 + (seed * 7) % 11
        o.append(f'<path d="M {gx} {surf} q -3 -12 -8 -17 M {gx} {surf} q 1 -13 5 -19" fill="none" '
                 f'stroke="{GREEN}" stroke-width="2" stroke-linecap="round" opacity=".8"/>')
    return ''.join(o)


def _root(cx, surf, depth, spread=44):
    o = [f'<path d="M {cx} {surf} C {cx - 4} {surf + depth * .45} {cx + 3} {surf + depth * .75} '
         f'{cx - 2} {surf + depth}" fill="none" stroke="#E8D5A9" stroke-width="5.5" stroke-linecap="round"/>',
         f'<path d="M {cx - 7} {surf + depth - 8} q 5 13 11 0 q -6 -6 -11 0 Z" fill="#D9BE85"/>']
    for t in (.28, .5, .72):
        yy = surf + depth * t
        for sgn in (-1, 1):
            o.append(f'<path d="M {cx} {yy:.0f} q {spread * sgn * .6:.0f} {depth * .14:.0f} '
                     f'{spread * sgn} {depth * .34:.0f}" fill="none" stroke="#D9BE85" '
                     f'stroke-width="2.8" stroke-linecap="round"/>')
            for j in range(3):
                hx = cx + spread * sgn * (.35 + j * .22)
                hy = yy + depth * (.08 + j * .09)
                o.append(f'<path d="M {hx:.0f} {hy:.0f} q {7 * sgn} 3 {9 * sgn} 9" fill="none" '
                         f'stroke="#E8D5A9" stroke-width="1.4"/>')
    return ''.join(o)


def _bean_seed(cx, cy, rx, ry, ang=0):
    return (f'<g transform="rotate({ang} {cx} {cy})">'
            f'<path d="M {cx - rx} {cy} C {cx - rx} {cy - ry} {cx + rx * .4} {cy - ry * 1.15} '
            f'{cx + rx} {cy - ry * .35} C {cx + rx * .84} {cy - ry * .05} {cx + rx * .84} {cy + ry * .2} '
            f'{cx + rx} {cy + ry * .5} C {cx + rx * .5} {cy + ry * 1.1} {cx - rx} {cy + ry} {cx - rx} {cy} Z" '
            f'fill="url(#gm-seed)" stroke="#A97E46" stroke-width="2.3"/>'
            f'<ellipse cx="{cx - rx * .3}" cy="{cy - ry * .35}" rx="{rx * .4}" ry="{ry * .3}" '
            f'fill="#FFFFFF" opacity=".35"/>'
            f'<ellipse cx="{cx + rx * .72}" cy="{cy + ry * .08}" rx="{rx * .26}" ry="{ry * .2}" '
            f'fill="#E8D5A9" stroke="{BROWN}" stroke-width="1.3"/></g>')


def fig_germinate(w=1000, h=478):
    b = [_defs(GREEN, BLUE, AMBER, RED, GRAY, grads=[
        _grad('gm-sky', [(0, '#DFF0FA', 1), (1, '#F2F8FC', 1)]),
        _grad('gm-soil', [(0, '#D9BE8F', 1), (.55, '#BE9864', 1), (1, '#96703E', 1)]),
        _grad('gm-seed', [(0, '#FBEFD2', 1), (1, '#E0C184', 1)], radial=True),
        _grad('gm-leaf', [(0, '#BFE3B0', 1), (1, '#5F9E4E', 1)]),
        _grad('gm-sun', [(0, '#FDE9A8', 1), (1, '#F5C542', 1)], radial=True),
    ]), _STYLE]
    b.append(f'<rect x="0" y="0" width="{w}" height="{h}" fill="#F7FAF4"/>')
    stages = [('① 吸水膨胀', '种皮变软，体积增大'),
              ('② 胚根先出', '突破种皮，向下生长'),
              ('③ 胚轴伸长', '下胚轴拱起，子叶出土'),
              ('④ 幼苗', '真叶展开，自己光合作用')]
    surf = 200
    for i in range(4):
        cx = 132 + i * 246
        b.append(f'<rect x="{cx - 112}" y="14" width="224" height="286" rx="15" fill="#FFFFFF" '
                 f'stroke="{LINE}" stroke-width="1.5" filter="url(#fb2-shadow)"/>')
        b.append(f'<g class="fb2-labglow" style="animation-delay:{i * 2.25}s">'
                 + txt(cx, 44, stages[i][0], fs=17, fill=GREEN, weight=700)
                 + txt(cx, 66, stages[i][1], fs=13, fill=MUT) + '</g>')
        b.append(f'<clipPath id="gm-c{i}"><rect x="{cx - 104}" y="76" width="208" height="216" rx="10"/></clipPath>')
        scene = [f'<rect x="{cx - 104}" y="76" width="208" height="{surf - 76}" fill="url(#gm-sky)"/>']
        # 太阳与云（阶段越后阳光越强）
        sun_op = .45 + i * .18
        rays = ''.join(f'<path d="M {cx + 76 + 20 * math.cos(math.radians(k * 45)):.0f} '
                       f'{100 + 20 * math.sin(math.radians(k * 45)):.0f} L '
                       f'{cx + 76 + 27 * math.cos(math.radians(k * 45)):.0f} '
                       f'{100 + 27 * math.sin(math.radians(k * 45)):.0f}" stroke="{AMBER}" '
                       f'stroke-width="2.6" stroke-linecap="round"/>' for k in range(8))
        scene.append(f'<g opacity="{sun_op}"><g class="fb2-spin">{rays}</g>'
                     f'<circle cx="{cx + 76}" cy="100" r="15" fill="url(#gm-sun)" stroke="{AMBER}" '
                     f'stroke-width="1.6"/></g>')
        scene.append(f'<g class="fb2-bob" opacity=".9"><ellipse cx="{cx - 62}" cy="100" rx="30" ry="12" '
                     f'fill="#FFFFFF"/><ellipse cx="{cx - 42}" cy="92" rx="20" ry="11" fill="#FFFFFF"/></g>')
        scene.append(_soil(cx, surf, i + 1, dep=92))
        if i == 0:
            scene.append(_part('种子', _bean_seed(cx, surf + 40, 42, 31, -14), cls='fb2-swell'))
            for dk, (dx, dy) in enumerate(((-66, -4), (62, 0), (-44, 56), (70, 50), (2, -24), (-78, 30))):
                scene.append(f'<path class="fb2-drop" style="animation-delay:{dk * .32}s" '
                             f'd="M {cx + dx} {surf + dy} q 7.5 12 0 17 q -7.5 -5 0 -17 Z" '
                             f'fill="#BFDDF2" stroke="{BLUE}" stroke-width="1.4"/>')
        elif i == 1:
            scene.append(_part('种子', _bean_seed(cx - 8, surf + 16, 40, 29, -18)))
            root = [f'<path d="M {cx + 24} {surf + 32} C {cx + 33} {surf + 54} {cx + 27} {surf + 72} '
                    f'{cx + 15} {surf + 84}" fill="none" stroke="#F3E7CF" stroke-width="7.5" '
                    f'stroke-linecap="round"/>',
                    f'<path d="M {cx + 8} {surf + 76} q 7 13 14 0 q -7 -6 -14 0 Z" fill="#D9BE85"/>']
            for k in range(6):
                yy = surf + 42 + k * 7
                root.append(f'<path d="M {cx + 29 - k} {yy} q 13 2 17 11 M {cx + 27 - k} {yy} '
                            f'q -13 3 -16 12" fill="none" stroke="#E8D5A9" stroke-width="1.5"/>')
            scene.append(_part('胚根', ''.join(root), cls='fb2-growy'))
            scene.append(_lab(cx + 22, surf + 66, cx + 42, surf + 66, '胚根', AMBER))
        elif i == 2:
            scene.append(_part('根', _root(cx - 28, surf, 80, 40)))
            shoot = [f'<path d="M {cx - 28} {surf} C {cx - 30} {surf - 46} {cx - 17} {surf - 76} '
                     f'{cx + 8} {surf - 82} C {cx + 32} {surf - 86} {cx + 43} {surf - 68} '
                     f'{cx + 36} {surf - 52}" fill="none" stroke="#8FBE6E" stroke-width="8.5" '
                     f'stroke-linecap="round"/>']
            scene.append(_part('下胚轴', ''.join(shoot), cls='fb2-grow'))
            scene.append(_part('子叶', _bean_seed(cx + 32, surf - 38, 31, 24, 24)))
            scene.append(_part('真叶',
                               f'<g class="fb2-flutter">' + _leaf(cx + 18, surf - 76, 42, 15, -124,
                                                                  'url(#gm-leaf)', GREEN) + '</g>'
                               f'<g class="fb2-flutter" style="animation-delay:.5s">'
                               + _leaf(cx + 22, surf - 78, 38, 14, -46, 'url(#gm-leaf)', GREEN) + '</g>'))
            scene.append(_lab(cx + 44, surf - 30, cx + 46, surf - 14, '子叶', GREEN))
        else:
            scene.append(_part('根', _root(cx, surf, 86, 50), cls='fb2-growy'))
            seedling = [f'<path d="M {cx} {surf} C {cx - 3} {surf - 42} {cx + 2} {surf - 80} '
                        f'{cx} {surf - 106}" fill="none" stroke="{GREEN}" stroke-width="6.5" '
                        f'stroke-linecap="round"/>']
            scene.append(_part('幼苗', ''.join(seedling), cls='fb2-grow'))
            scene.append(_part('子叶', _bean_seed(cx - 18, surf - 34, 17, 12, 30)
                               + _bean_seed(cx + 18, surf - 30, 17, 12, -30)))
            leaves = ''.join(
                f'<g class="fb2-flutter" style="animation-delay:{k * .4}s">'
                + _leaf(cx, surf + yy, ln, 18, ang, 'url(#gm-leaf)', GREEN) + '</g>'
                for k, (yy, ang, ln) in enumerate(((-106, -96, 48), (-90, -154, 54),
                                                   (-86, -26, 54), (-64, -170, 46),
                                                   (-60, -10, 46))))
            scene.append(_part('真叶', leaves))
        b.append(f'<g clip-path="url(#gm-c{i})">' + ''.join(scene) + '</g>')
        b.append(f'<rect class="fb2-card" style="animation-delay:{i * 2.25}s" x="{cx - 112}" y="14" '
                 f'width="224" height="286" rx="15" fill="none" stroke="{GREEN}" stroke-width="3.4" opacity="0"/>')
        if i < 3:
            b.append(f'<g class="fb2-arrow" style="animation-delay:{i * .3}s">'
                     + arrow(cx + 115, 160, cx + 137, 160, color=GRAY, w=3.2) + '</g>')

    # 底部对照实验
    b.append(f'<rect x="20" y="314" width="960" height="150" rx="15" fill="#FFFFFF" '
             f'stroke="{LINE}" stroke-width="1.5" filter="url(#fb2-shadow)"/>')
    b.append(txt(42, 342, '对照实验：每次只改变一个条件，其余条件相同', fs=15, fill=INK,
                 anchor='start', weight=700))
    groups = [('甲', '有水 · 空气充足 · 20 ℃', '萌发', True),
              ('乙', '无水（干燥）', '不萌发', False),
              ('丙', '水淹没种子（缺氧）', '不萌发', False),
              ('丁', '有水 · 空气充足 · 0 ℃', '不萌发', False)]
    for i, (tag, cond, res, ok) in enumerate(groups):
        gx = 40 + i * 238
        inner = [f'<rect x="{gx}" y="356" width="222" height="92" rx="11" '
                 f'fill="{"#F2FAF4" if ok else "#FFFFFF"}" '
                 f'stroke="{"#9CC8AC" if ok else "#DDE6EB"}" stroke-width="1.5"/>',
                 f'<circle cx="{gx + 23}" cy="380" r="12.5" fill="{"#DCEFE2" if ok else "#EDF1F4"}"/>',
                 txt(gx + 23, 385, tag, fs=14, fill=GREEN if ok else MUT, weight=700),
                 txt(gx + 43, 385, cond, fs=13, fill=INK, anchor='start')]
        px, py = gx + 54, 426
        inner.append(f'<path d="M {px - 36} {py} L {px + 36} {py} L {px + 28} {py + 15} '
                     f'L {px - 28} {py + 15} Z" fill="#EAF3F8" stroke="{BLUE}" stroke-width="1.5"/>')
        if i == 0:
            inner.append(f'<rect x="{px - 34}" y="{py - 3}" width="68" height="5" fill="#BFDDF2"/>')
        if i == 2:
            inner.append(f'<rect x="{px - 34}" y="{py - 16}" width="68" height="16" fill="#BFDDF2" opacity=".9"/>')
            for k in range(3):
                inner.append(f'<circle class="fb2-bubble" style="animation-delay:{k * .9}s" '
                             f'cx="{px - 16 + k * 16}" cy="{py - 4}" r="2.6" fill="#FFFFFF" opacity="0"/>')
        if ok:
            inner.append(f'<g class="fb2-sway"><path d="M {px} {py} q -2 -12 3 -18" fill="none" '
                         f'stroke="{GREEN}" stroke-width="3.6" stroke-linecap="round"/>'
                         + _leaf(px + 3, py - 18, 21, 8, -55, 'url(#gm-leaf)', GREEN)
                         + _leaf(px + 3, py - 18, 19, 7, -125, 'url(#gm-leaf)', GREEN) + '</g>')
        else:
            inner.append(_bean_seed(px, py - 5, 18, 12.5, -12))
            if i == 3:
                snow = [f'<g class="fb2-spin">']
                for a in (0, 60, 120):
                    dx, dy = 10 * math.cos(math.radians(a)), 10 * math.sin(math.radians(a))
                    snow.append(f'<path d="M {px + 32 - dx:.0f} {py - 18 - dy:.0f} L {px + 32 + dx:.0f} '
                                f'{py - 18 + dy:.0f}" stroke="{BLUE}" stroke-width="2.2" stroke-linecap="round"/>')
                snow.append('</g>')
                inner.append(''.join(snow))
        inner.append(txt(gx + 152, 430, res, fs=17, fill=GREEN if ok else RED, weight=700))
        b.append(_part(f'{tag}组', ''.join(inner)))
    return svg(w, h, ''.join(b))


# =====================================================================
# 1.3 芽的发育 —— 枝条特写（顶芽/侧芽/花芽）+ 摘心对照果树
# =====================================================================
def _bud_shape(cx, cy, ln, wd, ang, fill, stroke):
    """芽：多层芽鳞包裹的锥形，ang 为芽尖方向。"""
    o = [f'<g transform="translate({cx} {cy}) rotate({ang})">',
         f'<path d="M 0 0 C {ln * .3} {-wd} {ln * .8} {-wd * .55} {ln} 0 '
         f'C {ln * .8} {wd * .55} {ln * .3} {wd} 0 0 Z" fill="{fill}" stroke="{stroke}" '
         f'stroke-width="2" filter="url(#fb2-shadow)"/>']
    for t in (.28, .5, .72):
        o.append(f'<path d="M {ln * t} {-wd * (1 - t * .55):.0f} Q {ln * (t + .15)} 0 '
                 f'{ln * t} {wd * (1 - t * .55):.0f}" fill="none" stroke="{stroke}" '
                 f'stroke-width="1.5" opacity=".65"/>')
    o.append(f'<path d="M {ln * .18} {-wd * .5} Q {ln * .55} {-wd * .66} {ln * .88} {-wd * .16}" '
             f'fill="none" stroke="#FFFFFF" stroke-width="3" opacity=".45" stroke-linecap="round"/>')
    o.append('</g>')
    return ''.join(o)


def _twig_tree(cx, base, top, pinched):
    tip = top + 20 if pinched else top
    o = [f'<ellipse cx="{cx}" cy="{base + 12}" rx="86" ry="13" fill="#A97E46" opacity=".35"/>',
         f'<path d="M {cx - 88} {base + 14} q 88 -18 176 0 l -8 16 q -80 12 -160 0 Z" '
         f'fill="#BE9864" stroke="#96703E" stroke-width="1.4"/>']
    o.append(_speckle(cx - 80, base + 2, 160, 22, 30, '#8A6A42', seed=29 if pinched else 31, op=.5))
    o.append(f'<path d="M {cx - 8} {base} C {cx - 6} {(base + tip) / 2} {cx - 3.5} {tip + 24} '
             f'{cx - 2.5} {tip} L {cx + 2.5} {tip} C {cx + 3.5} {tip + 24} {cx + 6} {(base + tip) / 2} '
             f'{cx + 8} {base} Z" fill="url(#bd-bark)" stroke="#7A5F42" stroke-width="1.7"/>')
    branches = ([(-58, 62), (60, 80), (-50, 114), (48, 138), (-34, 160), (30, 182)] if pinched
                else [(-44, 88), (42, 112), (-34, 146), (30, 174)])
    for bi, (dx, up) in enumerate(branches):
        yy = base - up
        sway = f'<g class="fb2-flutter" style="animation-delay:{bi * .45}s">'
        o.append(sway)
        o.append(f'<path d="M {cx} {yy} Q {cx + dx * .6} {yy - 24} {cx + dx} {yy - 48}" fill="none" '
                 f'stroke="#7A5F42" stroke-width="4.8" stroke-linecap="round"/>')
        for ang in (-152, -96, -40):
            o.append(_leaf(cx + dx, yy - 48, 36, 14, ang + (14 if dx > 0 else -14),
                           'url(#bd-leaf)', GREEN))
        if pinched:
            o.append(f'<g class="fb2-bob" style="animation-delay:{bi * .5}s">'
                     f'<circle cx="{cx + dx * .84:.0f}" cy="{yy - 16}" r="8" fill="url(#bd-fruit)" '
                     f'stroke="{RED}" stroke-width="1.4"/>'
                     f'<circle cx="{cx + dx * .84 - 2.6:.0f}" cy="{yy - 19}" r="2.4" fill="#FFFFFF" '
                     f'opacity=".7"/></g>')
        o.append('</g>')
    if pinched:
        o.append(f'<path d="M {cx - 12} {top - 2} L {cx + 12} {top - 2}" stroke="{RED}" '
                 f'stroke-width="3.6" stroke-dasharray="5 4"/>')
        o.append(txt(cx, top - 16, '摘除', fs=13.5, fill=RED, weight=700))
    else:
        o.append(f'<g class="fb2-pulse">' + _bud_shape(cx, top + 4, 34, 12.5, -90, '#CDE8DA', GREEN) + '</g>')
        for k, ang in enumerate((-160, -110, -60, -16)):
            o.append(f'<g class="fb2-flutter" style="animation-delay:{k * .4}s">'
                     + _leaf(cx, top + 24, 38, 15, ang, 'url(#bd-leaf)', GREEN) + '</g>')
    return ''.join(o)


def fig_bud(w=980, h=430):
    b = [_defs(GREEN, AMBER, RED, '#C4667E', grads=[
        _grad('bd-bg', [(0, '#F2F9EE', 1), (1, '#E2F0DC', 1)]),
        _grad('bd-bark', [(0, '#C9AE84', 1), (.55, '#A98A68', 1), (1, '#7A5F42', 1)], x2=1, y2=0),
        _grad('bd-leaf', [(0, '#BFE3B0', 1), (1, '#5F9E4E', 1)]),
        _grad('bd-flower', [(0, '#FBDCE4', 1), (1, '#E79AB0', 1)], radial=True),
        _grad('bd-fruit', [(0, '#F6B8BE', 1), (1, '#D64550', 1)], radial=True),
        _grad('bd-sky', [(0, '#DFF0FA', 1), (1, '#F4FAF4', 1)]),
    ]), _STYLE]
    b.append(f'<rect x="0" y="0" width="{w}" height="{h}" fill="url(#bd-bg)"/>')
    b.append(_speckle(0, 0, w, h, 70, '#B9D6AC', seed=37, op=.35))
    # 左：枝条特写 —— 主茎、侧枝、叶与叶腋
    stem = [f'<path d="M 222 402 C 216 316 224 204 218 100 L 238 100 C 242 204 238 316 244 402 Z" '
            f'fill="url(#bd-bark)" stroke="#7A5F42" stroke-width="1.8" filter="url(#fb2-shadow)"/>']
    for yy in (148, 208, 270, 334):
        stem.append(f'<path d="M 222 {yy} q 9 4.5 18 0" fill="none" stroke="#7A5F42" '
                    f'stroke-width="1.8" opacity=".6"/>')
    stem.append(f'<path d="M 226 118 C 224 200 226 300 230 390" fill="none" stroke="#FFFFFF" '
                f'stroke-width="4" opacity=".28" stroke-linecap="round"/>')
    b.append(_part('主茎', ''.join(stem)))
    b.append(_part('侧枝',
                   f'<path d="M 234 224 C 284 208 322 184 346 148 L 360 160 C 334 202 292 230 238 242 Z" '
                   f'fill="url(#bd-bark)" stroke="#7A5F42" stroke-width="1.6"/>'
                   f'<path d="M 228 312 C 190 302 160 282 140 252 L 154 240 C 176 266 202 284 232 294 Z" '
                   f'fill="url(#bd-bark)" stroke="#7A5F42" stroke-width="1.6"/>'))
    leaves = [f'<path d="M 348 156 q 24 -9 42 -5" fill="none" stroke="{GREEN}" stroke-width="3.8" '
              f'stroke-linecap="round"/>',
              f'<g class="fb2-flutter">' + _leaf(390, 150, 84, 32, -24, 'url(#bd-leaf)', GREEN) + '</g>',
              f'<path d="M 230 266 q -32 -4 -52 -20" fill="none" stroke="{GREEN}" stroke-width="3.8" '
              f'stroke-linecap="round"/>',
              f'<g class="fb2-flutter" style="animation-delay:.7s">'
              + _leaf(178, 246, 78, 30, 196, 'url(#bd-leaf)', GREEN) + '</g>']
    b.append(_part('叶', ''.join(leaves)))
    b.append(_part('顶芽', _bud_shape(228, 102, 62, 21, -90, '#CDE8DA', GREEN), cls='fb2-pulse'))
    b.append(_part('侧芽',
                   f'<g class="fb2-pulse" style="animation-delay:.6s">'
                   + _bud_shape(352, 158, 42, 15.5, -52, '#CDE8DA', GREEN) + '</g>'
                   f'<g class="fb2-pulse" style="animation-delay:1.2s">'
                   + _bud_shape(224, 262, 33, 13, -128, '#DFF0CF', GREEN) + '</g>'))
    flower = [_bud_shape(142, 252, 52, 27, 168, 'url(#bd-flower)', '#C4667E')]
    for k, ang in enumerate((140, 168, 196)):
        flower.append(f'<g class="fb2-flutter" style="animation-delay:{k * .5}s">'
                      + _leaf(96, 262, 30, 13, ang, '#F6C9D6', '#C4667E') + '</g>')
    b.append(_part('花芽', ''.join(flower), cls='fb2-swell'))
    # 生长素自顶芽沿茎向下运输（抑制侧芽，形成顶端优势）
    auxin_path = 'M 231 112 C 229 190 231 280 233 384'
    for k in range(4):
        b.append(f'<circle r="3" fill="{AMBER}" opacity=".35">' + _motion(auxin_path, 5.6, k * 1.4 + .22) + '</circle>')
        b.append(f'<circle r="4.6" fill="{AMBER}" stroke="#FFFFFF" stroke-width="1.3" '
                 f'filter="url(#fb2-shadow)">' + _motion(auxin_path, 5.6, k * 1.4) + '</circle>')
    b.append(_lab(228, 56, 302, 48, '顶芽（枝芽）', GREEN, '发育使主茎长高'))
    b.append(_lab(366, 128, 416, 98, '侧芽', GREEN, '叶腋 → 侧枝'))
    b.append(_lab(204, 238, 104, 196, '侧芽', GREEN, None, anchor='end'))
    b.append(_lab(104, 266, 104, 322, '花芽', '#C4667E', '圆胖，发育成花', anchor='end'))

    for px, col, title, pinched, note in (
            (512, GREEN, '保留顶芽', False, '顶芽旺盛，侧芽受抑制'),
            (746, AMBER, '摘除顶芽（摘心）', True, '侧枝多发，结果部位降低')):
        b.append(f'<rect x="{px}" y="30" width="218" height="344" rx="16" fill="url(#bd-sky)" '
                 f'stroke="{col}" stroke-width="1.5" filter="url(#fb2-shadow)"/>')
        b.append(txt(px + 109, 58, title, fs=16.5, fill=col, weight=700))
        tree = _twig_tree(px + 109, 318, 108 if not pinched else 150, pinched)
        b.append(_part(title, f'<g class="{"fb2-sway" if not pinched else "fb2-swell"}">{tree}</g>'))
        b.append(txt(px + 109, 360, note, fs=13.5, fill=MUT))
    b.append(txt(490, 414, '顶端优势：顶芽优先生长、侧芽受抑制；棉花打顶、果树修剪都在利用它',
                 fs=14, fill=FAINT))
    return svg(w, h, ''.join(b))


# =====================================================================
# 1.4 单细胞动植物 —— 池塘水体中的草履虫与衣藻
# =====================================================================
def fig_protist(w=1000, h=506):
    b = [_defs(GREEN, BLUE, AMBER, PURPLE, '#C4667E', TEAL, RED, grads=[
        _grad('pr-water', [(0, '#DFF2F4', 1), (.6, '#C4E6EA', 1), (1, '#A8D4DE', 1)]),
        _grad('pr-para', [(0, '#F4FCFA', 1), (1, '#C2E4DA', 1)], radial=True),
        _grad('pr-chlamy', [(0, '#F4FBEF', 1), (1, '#CFEAC0', 1)], radial=True),
        _grad('pr-chloro', [(0, '#A8D68F', 1), (1, '#4E8C3E', 1)]),
    ]), _STYLE]
    b.append(f'<rect x="0" y="0" width="{w}" height="{h}" fill="url(#pr-water)"/>')
    # 水下光束 + 上升气泡 + 两侧水草
    for k, x0 in enumerate((120, 420, 700)):
        b.append(f'<path d="M {x0} 0 L {x0 + 90} 0 L {x0 + 30} 506 L {x0 - 60} 506 Z" '
                 f'fill="#FFFFFF" opacity="{.13 - k * .02}"/>')
    for k in range(16):
        bx = 36 + (k * 113) % 930
        by = 120 + (k * 71) % 330
        b.append(f'<circle class="fb2-bubble" style="animation-delay:{k * .42}s" cx="{bx}" cy="{by}" '
                 f'r="{3 + k % 4}" fill="#FFFFFF" stroke="{TEAL}" stroke-width="1" opacity="0"/>')
    for sgn, bx in ((1, 26), (-1, 974)):
        for k in range(4):
            b.append(f'<path class="fb2-wave" style="animation-delay:{k * .5}s" '
                     f'd="M {bx + sgn * k * 9} 506 C {bx + sgn * (k * 9 + 16)} 420 '
                     f'{bx + sgn * (k * 9 - 12)} 350 {bx + sgn * (k * 9 + 8)} 286" fill="none" '
                     f'stroke="{GREEN}" stroke-width="5" stroke-linecap="round" opacity=".5"/>')

    # —— 草履虫 ——
    pcx, pcy = 272, 224
    body = (f'M {pcx - 156} {pcy - 20} C {pcx - 158} {pcy - 90} {pcx - 74} {pcy - 112} {pcx + 6} {pcy - 104} '
            f'C {pcx + 102} {pcy - 94} {pcx + 168} {pcy - 48} {pcx + 160} {pcy + 2} '
            f'C {pcx + 150} {pcy + 56} {pcx + 66} {pcy + 96} {pcx - 18} {pcy + 94} '
            f'C {pcx - 102} {pcy + 92} {pcx - 154} {pcy + 48} {pcx - 156} {pcy - 20} Z')
    para = [f'<ellipse cx="{pcx + 4}" cy="{pcy + 120}" rx="154" ry="14" fill="{TEAL}" opacity=".14"/>',
            f'<path d="{body}" fill="url(#pr-para)" stroke="{TEAL}" stroke-width="2.8" '
            f'filter="url(#fb2-shadow)"/>']
    for t in (-62, -36, -10, 18, 46, 72):
        para.append(f'<path d="M {pcx - 146} {pcy + t * .72:.0f} Q {pcx} {pcy + t} '
                    f'{pcx + 148} {pcy + t * .6:.0f}" fill="none" stroke="{TEAL}" '
                    f'stroke-width="1.2" opacity=".26"/>')
    para.append(_speckle(pcx - 130, pcy - 84, 270, 170, 56, '#9CC8BC', seed=41, op=.4))
    para.append(f'<ellipse cx="{pcx - 62}" cy="{pcy - 62}" rx="72" ry="30" fill="#FFFFFF" '
                f'opacity=".4" transform="rotate(-16 {pcx - 62} {pcy - 62})"/>')
    b.append(_part('草履虫', ''.join(para), cls='fb2-bob'))
    # 纤毛三组轮流摆动
    for grp in range(3):
        cilia = []
        for k in range(72):
            if k % 3 != grp:
                continue
            a = math.radians(k * 360 / 72)
            ex, ey = pcx + 160 * math.cos(a), pcy + 101 * math.sin(a)
            if ey > pcy + 64 and pcx - 64 < ex < pcx + 44:
                continue
            tx, ty = ex + 12 * math.cos(a) + 4.5, ey + 12 * math.sin(a)
            cilia.append(f'<path d="M {ex:.0f} {ey:.0f} q {(tx - ex) * .6:.0f} {(ty - ey) * .6 - 2:.0f} '
                         f'{tx - ex:.0f} {ty - ey:.0f}" fill="none" stroke="{TEAL}" '
                         f'stroke-width="1.5" opacity=".65"/>')
        b.append(_part('纤毛', ''.join(cilia), cls='fb2-wave'))
    groove = [f'<path d="M {pcx - 110} {pcy + 44} C {pcx - 64} {pcy + 28} {pcx - 24} {pcy + 17} '
              f'{pcx + 15} {pcy + 15} C {pcx - 19} {pcy + 33} {pcx - 58} {pcy + 52} {pcx - 98} {pcy + 67} '
              f'C {pcx - 110} {pcy + 61} {pcx - 114} {pcy + 52} {pcx - 110} {pcy + 44} Z" '
              f'fill="#D8EEE9" stroke="{TEAL}" stroke-width="1.9"/>']
    for k in range(8):
        gx = pcx - 94 + k * 16
        groove.append(f'<path d="M {gx} {pcy + 57 - k * 5} q 3 -10 9 -13" fill="none" '
                      f'stroke="{TEAL}" stroke-width="1.4" opacity=".75"/>')
    groove.append(f'<circle cx="{pcx + 15}" cy="{pcy + 22}" r="10" fill="#BFE3DA" stroke="{TEAL}" '
                  f'stroke-width="1.6"/>')
    b.append(_part('口沟', ''.join(groove)))
    b.append(_part('大核',
                   f'<path d="M {pcx - 52} {pcy - 40} C {pcx - 18} {pcy - 60} {pcx + 24} {pcy - 44} '
                   f'{pcx + 22} {pcy - 15} C {pcx + 20} {pcy + 9} {pcx - 13} {pcy + 15} {pcx - 39} {pcy + 2} '
                   f'C {pcx - 30} {pcy - 7} {pcx - 30} {pcy - 18} {pcx - 41} {pcy - 26} '
                   f'C {pcx - 50} {pcy - 33} {pcx - 58} {pcy - 33} {pcx - 52} {pcy - 40} Z" '
                   f'fill="#D9D0F2" stroke="{PURPLE}" stroke-width="2"/>'
                   + _speckle(pcx - 40, pcy - 48, 56, 52, 18, '#8B7FC4', seed=43, op=.55),
                   cls='fb2-pulse'))
    b.append(_part('小核',
                   f'<circle cx="{pcx + 34}" cy="{pcy - 29}" r="11" fill="#EFEAF9" stroke="{PURPLE}" '
                   f'stroke-width="1.8"/><circle cx="{pcx + 34}" cy="{pcy - 29}" r="3.8" fill="{PURPLE}"/>'))
    vacuoles = []
    for vi, (vx, vy) in enumerate(((pcx - 112, pcy - 56), (pcx + 112, pcy + 48))):
        star = ''.join(f'<path d="M {vx} {vy} L {vx + 29 * math.cos(math.radians(k * 60 + 18)):.0f} '
                       f'{vy + 29 * math.sin(math.radians(k * 60 + 18)):.0f}" stroke="{BLUE}" '
                       f'stroke-width="3.8" stroke-linecap="round" opacity=".55"/>' for k in range(6))
        vacuoles.append(star + f'<g class="fb2-contract" style="animation-delay:{vi * 1.2}s">'
                               f'<circle cx="{vx}" cy="{vy}" r="14.5" fill="#FFFFFF" stroke="{BLUE}" '
                               f'stroke-width="2"/><circle cx="{vx}" cy="{vy}" r="5.6" fill="#DCEBF7"/></g>')
    b.append(_part('伸缩泡', ''.join(vacuoles)))
    food = []
    for dx, dy, r in ((64, -58, 18), (104, -16, 15), (72, 34, 13), (-2, 62, 16), (-78, -6, 13)):
        food.append(f'<circle cx="{pcx + dx}" cy="{pcy + dy}" r="{r}" fill="#FDF3DF" '
                    f'stroke="{AMBER}" stroke-width="1.7"/>')
        for gx, gy in ((-5, -3), (4, 2), (-1, 6)):
            food.append(f'<circle cx="{pcx + dx + gx}" cy="{pcy + dy + gy}" r="2.8" '
                        f'fill="{AMBER}" opacity=".8"/>')
    # 一颗食物泡沿胞质环流路径巡行
    loop = (f'M {pcx + 15} {pcy + 22} C {pcx + 70} {pcy - 30} {pcx + 120} {pcy - 6} {pcx + 96} {pcy + 44} '
            f'C {pcx + 60} {pcy + 84} {pcx - 40} {pcy + 84} {pcx - 84} {pcy + 30} '
            f'C {pcx - 60} {pcy - 6} {pcx - 20} {pcy + 6} {pcx + 15} {pcy + 22} Z')
    food.append(f'<circle r="10" fill="#FBE8C8" stroke="{AMBER}" stroke-width="1.8">'
                + _motion(loop, dur=9) + '</circle>')
    b.append(_part('食物泡', ''.join(food)))
    b.append(_lab(pcx - 158, pcy - 44, 104, 96, '纤毛', TEAL, '摆动旋转前进', anchor='end'))
    b.append(_lab(pcx - 112, pcy - 56, 104, 164, '伸缩泡', BLUE, '排多余水分', anchor='end'))
    b.append(_lab(pcx - 66, pcy + 48, 128, 364, '口沟', AMBER, '食物由此进入'))
    b.append(_lab(pcx - 22, pcy - 24, 456, 140, '大核', PURPLE, '控制代谢'))
    b.append(_lab(pcx + 34, pcy - 29, 456, 202, '小核', PURPLE, '与生殖有关'))
    b.append(_lab(pcx + 64, pcy - 58, 456, 264, '食物泡', AMBER, '消化食物'))
    b.append(txt(pcx, 428, '草履虫（单细胞动物）', fs=18, fill=TEAL, weight=700))
    b.append(txt(pcx, 454, '一个细胞完成运动、摄食、呼吸、排泄、生殖', fs=13, fill=MUT))

    # —— 衣藻 ——
    ccx, ccy = 758, 238
    flagella = []
    for sgn in (-1, 1):
        cls = 'fb2-flag' if sgn < 0 else 'fb2-flag-r'
        flagella.append(f'<g class="{cls}"><path d="M {ccx + 9 * sgn} {ccy - 116} '
                        f'C {ccx + 48 * sgn} {ccy - 162} {ccx + 92 * sgn} {ccy - 172} '
                        f'{ccx + 128 * sgn} {ccy - 152}" fill="none" stroke="{GREEN}" '
                        f'stroke-width="3.6" stroke-linecap="round"/></g>')
    b.append(_part('鞭毛', ''.join(flagella)))
    cell = (f'M {ccx} {ccy - 120} C {ccx + 66} {ccy - 112} {ccx + 94} {ccy - 56} {ccx + 90} {ccy + 15} '
            f'C {ccx + 86} {ccy + 88} {ccx + 47} {ccy + 124} {ccx} {ccy + 124} '
            f'C {ccx - 47} {ccy + 124} {ccx - 86} {ccy + 88} {ccx - 90} {ccy + 15} '
            f'C {ccx - 94} {ccy - 56} {ccx - 66} {ccy - 112} {ccx} {ccy - 120} Z')
    b.append(_part('细胞壁',
                   f'<ellipse cx="{ccx}" cy="{ccy + 138}" rx="92" ry="12" fill="{TEAL}" opacity=".13"/>'
                   f'<path d="{cell}" fill="url(#pr-chlamy)" stroke="{GREEN}" stroke-width="2.8" '
                   f'filter="url(#fb2-shadow)"/>'
                   f'<path d="M {ccx - 11} {ccy - 120} q 11 -11 22 0" fill="none" stroke="{GREEN}" '
                   f'stroke-width="2.6"/>'
                   f'<ellipse cx="{ccx - 40}" cy="{ccy - 72}" rx="34" ry="52" fill="#FFFFFF" '
                   f'opacity=".32" transform="rotate(14 {ccx - 40} {ccy - 72})"/>',
                   cls='fb2-bob'))
    chloro = [f'<path d="M {ccx - 71} {ccy - 50} C {ccx - 75} {ccy + 36} {ccx - 43} {ccy + 103} '
              f'{ccx} {ccy + 107} C {ccx + 43} {ccy + 103} {ccx + 75} {ccy + 36} {ccx + 71} {ccy - 50} '
              f'C {ccx + 49} {ccy - 2} {ccx + 38} {ccy + 28} {ccx} {ccy + 37} '
              f'C {ccx - 38} {ccy + 28} {ccx - 49} {ccy - 2} {ccx - 71} {ccy - 50} Z" '
              f'fill="url(#pr-chloro)" stroke="#4E7D3A" stroke-width="2" opacity=".94"/>']
    for t in (.22, .46, .7, .9):
        chloro.append(f'<path class="fb2-shimmer" d="M {ccx - 66 + 22 * t:.0f} {ccy - 22 + 76 * t:.0f} '
                      f'Q {ccx} {ccy + 36 + 62 * t:.0f} {ccx + 66 - 22 * t:.0f} {ccy - 22 + 76 * t:.0f}" '
                      f'fill="none" stroke="#35602A" stroke-width="1.4" opacity=".45"/>')
    chloro.append(_speckle(ccx - 58, ccy - 30, 116, 120, 40, '#7FBF63', seed=47, op=.5))
    chloro.append(f'<circle cx="{ccx}" cy="{ccy + 84}" r="16" fill="#EAF6E3" stroke="#4E7D3A" '
                  f'stroke-width="1.7"/><circle cx="{ccx}" cy="{ccy + 84}" r="6.5" fill="#BFDCA0"/>')
    b.append(_part('叶绿体', ''.join(chloro)))
    b.append(_part('细胞核',
                   f'<circle cx="{ccx}" cy="{ccy - 24}" r="23" fill="#EFEAF9" stroke="{PURPLE}" '
                   f'stroke-width="2"/><circle cx="{ccx}" cy="{ccy - 24}" r="7.5" fill="{PURPLE}"/>',
                   cls='fb2-pulse'))
    b.append(_part('伸缩泡',
                   ''.join(f'<circle class="fb2-contract" style="animation-delay:{k * 1.2}s" '
                           f'cx="{ccx + 26 * sgn}" cy="{ccy - 94}" r="8.5" fill="#FFFFFF" '
                           f'stroke="{BLUE}" stroke-width="1.7"/>' for k, sgn in enumerate((-1, 1)))))
    b.append(_part('眼点',
                   f'<ellipse cx="{ccx - 56}" cy="{ccy - 62}" rx="14" ry="8.5" fill="#E86A4E" '
                   f'stroke="#C23B22" stroke-width="1.8" transform="rotate(-32 {ccx - 56} {ccy - 62})"/>',
                   cls='fb2-pulse'))
    b.append(_lab(ccx + 100, ccy - 160, 884, 62, '鞭毛', GREEN, '两根，划水游动'))
    b.append(_lab(ccx - 56, ccy - 62, 652, 92, '眼点', '#C23B22', '感光', anchor='end'))
    b.append(_lab(ccx + 20, ccy - 24, 884, 176, '细胞核', PURPLE))
    b.append(_lab(ccx + 62, ccy + 56, 884, 262, '叶绿体', '#4E7D3A', '杯状，光合作用'))
    b.append(_lab(ccx - 86, ccy + 66, 652, 344, '细胞壁', MUT, '与草履虫的区别', anchor='end'))
    b.append(txt(ccx, 428, '衣藻（单细胞植物）', fs=18, fill=GREEN, weight=700))
    b.append(txt(ccx, 454, '有细胞壁和叶绿体，能光合作用，靠鞭毛游动', fs=13, fill=MUT))
    b.append(txt(500, 488, '单细胞生物：一个细胞就能完成全部生命活动', fs=14, fill=MUT, weight=600))
    return svg(w, h, ''.join(b))
