# -*- coding: utf-8 -*-
"""第一章补充图解。

形态参照真实标本/显微结构程序化绘制（原创 SVG，无外部图片）：
组织显微形态、子宫与输卵管解剖、鸟卵纵切、菜豆/玉米种子纵切、
菜豆上胚轴出土式萌发、枝条芽位、草履虫与衣藻细胞结构。
"""
import math

from figbase import (AMBER, BLUE, GREEN, GRAY, INK, LINE, PAPER, PURPLE, RED, SOFT, TEAL,
                     arrow, box, defs, multi, sp, svg, txt)

MUT = '#5C7280'      # 次要文字（13px 仍可读）
FAINT = '#7E939E'

_FBIO_STYLE = """<style>
/* 动效语言：到达 easeOut(.22,1,.36,1) / 生长 smooth(.45,.05,.2,1) /
   弹跳 spring(.34,1.4,.5,1) / 下落 gravity(.5,0,.8,.4)；循环含停顿保持，
   粒子带辉光与拖尾影，标签与过程同步高亮。 */
.fbio-hr-fetus{transform-box:fill-box;transform-origin:50% 55%;animation:fbio-hr-grow 3.6s cubic-bezier(.45,.05,.2,1) infinite alternate}
@keyframes fbio-hr-grow{0%,22%{transform:scale(.985) rotate(-.25deg)}72%,100%{transform:scale(1.02) rotate(.3deg)}}
.fbio-hr-placenta{transform-box:fill-box;transform-origin:center;animation:fbio-hr-pulse 2.6s cubic-bezier(.45,.05,.2,1) infinite alternate}
@keyframes fbio-hr-pulse{0%,30%{transform:scale(.99)}78%,100%{transform:scale(1.025)}}
.fbio-hr-heart{transform-box:fill-box;transform-origin:center;filter:drop-shadow(0 0 4px rgba(214,69,80,.85));animation:fbio-hr-beat 1.15s cubic-bezier(.34,1.4,.5,1) infinite}
@keyframes fbio-hr-beat{0%,100%{transform:scale(1)}14%{transform:scale(1.52)}28%{transform:scale(1.04)}42%{transform:scale(1.34)}58%{transform:scale(.97)}72%{transform:scale(1)}}
.fbio-hr-ring{transform-box:fill-box;transform-origin:center;animation:fbio-hr-ring 1.15s cubic-bezier(.22,1,.36,1) infinite}
@keyframes fbio-hr-ring{0%{transform:scale(.5);opacity:.85}55%{opacity:.28}82%,100%{transform:scale(2);opacity:0}}
.fbio-hr-flow{stroke-dasharray:3 11;filter:drop-shadow(0 0 2.5px rgba(214,69,80,.8));animation:fbio-dash 1.05s linear infinite}
.fbio-hr-tube{stroke-dasharray:2.5 13.5;filter:drop-shadow(0 0 2.5px rgba(178,58,44,.65));animation:fbio-dash 1.5s linear infinite}
@keyframes fbio-dash{to{stroke-dashoffset:-56}}
.fbio-hr-node{transform-box:fill-box;transform-origin:center;filter:drop-shadow(0 0 3px rgba(178,58,44,.7));animation:fbio-hr-node 6s cubic-bezier(.34,1.4,.5,1) infinite}
@keyframes fbio-hr-node{0%,100%{transform:scale(1)}5%{transform:scale(1.75)}11%{transform:scale(.9)}17%{transform:scale(1.18)}24%{transform:scale(1)}}
.fbio-hr-lab{transform-box:fill-box;transform-origin:center;animation:fbio-hr-lab 6s cubic-bezier(.22,1,.36,1) infinite}
@keyframes fbio-hr-lab{0%,100%{opacity:.55}6%,20%{opacity:1}34%{opacity:.55}}
.fbio-hr-travel{filter:drop-shadow(0 0 5px rgba(214,69,80,.9));animation:fbio-hr-travel 6s cubic-bezier(.45,.05,.2,1) infinite}
.fbio-hr-trail{animation:fbio-hr-travel 6s cubic-bezier(.45,.05,.2,1) infinite}
@keyframes fbio-hr-travel{0%{transform:translateX(0);opacity:0}3%{opacity:1}10%,19%{transform:translateX(64px)}35%,44%{transform:translateX(304px)}60%,69%{transform:translateX(544px)}85%,93%{transform:translateX(784px);opacity:1}100%{transform:translateX(784px);opacity:0}}
.fbio-gm-card{opacity:0;transform-box:fill-box;transform-origin:center;filter:drop-shadow(0 3px 7px rgba(44,131,85,.4));animation:fbio-gm-card 8s cubic-bezier(.22,1,.36,1) infinite}
@keyframes fbio-gm-card{0%{opacity:0;transform:scale(.992)}5%{opacity:.95;transform:scale(1.004)}9%,20%{opacity:.95;transform:scale(1)}27%,100%{opacity:0;transform:scale(.996)}}
.fbio-gm-lab{transform-box:fill-box;transform-origin:center;animation:fbio-gm-lab 8s cubic-bezier(.22,1,.36,1) infinite}
@keyframes fbio-gm-lab{0%,100%{opacity:.55}5%,20%{opacity:1}29%{opacity:.55}}
.fbio-gm-swell{transform-box:fill-box;transform-origin:center;animation:fbio-gm-swell 2.9s cubic-bezier(.45,.05,.2,1) infinite alternate}
@keyframes fbio-gm-swell{0%,26%{transform:scale(.94,.965)}76%,100%{transform:scale(1.055,1.03)}}
.fbio-gm-drop{filter:drop-shadow(0 0 2.5px rgba(42,107,168,.65));animation:fbio-gm-drop 2.3s cubic-bezier(.5,0,.8,.4) infinite}
@keyframes fbio-gm-drop{0%{transform:translateY(-9px) scaleY(.92);opacity:0}22%{opacity:.95}72%{transform:translateY(7px) scaleY(1.14);opacity:.95}86%{transform:translateY(10px) scaleY(.82);opacity:.5}100%{transform:translateY(11px) scaleY(.7);opacity:0}}
.fbio-gm-root{transform-box:fill-box;transform-origin:50% 0;animation:fbio-gm-growy 4.4s cubic-bezier(.45,.05,.2,1) infinite}
@keyframes fbio-gm-growy{0%,14%{transform:scaleY(.52);opacity:.5}50%{transform:scaleY(1.035);opacity:1}60%{transform:scaleY(.99)}66%,87%{transform:scaleY(1);opacity:1}100%{transform:scaleY(.52);opacity:.5}}
.fbio-gm-shoot{transform-box:fill-box;transform-origin:5% 100%;animation:fbio-gm-grow 4.4s cubic-bezier(.45,.05,.2,1) infinite}
.fbio-gm-seedling{transform-box:fill-box;transform-origin:50% 100%;animation:fbio-gm-grow 4.4s cubic-bezier(.45,.05,.2,1) infinite}
@keyframes fbio-gm-grow{0%,14%{transform:scale(.7) rotate(-1.2deg);opacity:.55}50%{transform:scale(1.03) rotate(.5deg);opacity:1}60%{transform:scale(.995) rotate(0)}66%,87%{transform:scale(1);opacity:1}100%{transform:scale(.7) rotate(-1.2deg);opacity:.55}}
.fbio-gm-arrow{animation:fbio-gm-arrow 1.9s cubic-bezier(.22,1,.36,1) infinite}
@keyframes fbio-gm-arrow{0%,46%{transform:translateX(-2px);opacity:.5}66%,84%{transform:translateX(4px);opacity:1}100%{transform:translateX(-2px);opacity:.5}}
.fbio-gm-sprout{transform-box:fill-box;transform-origin:50% 100%;animation:fbio-sway 3.4s cubic-bezier(.45,.05,.2,1) infinite alternate}
@keyframes fbio-sway{0%{transform:rotate(-3deg)}38%{transform:rotate(.6deg)}68%{transform:rotate(2.2deg)}100%{transform:rotate(3.2deg)}}
.fbio-gm-snow{transform-box:fill-box;transform-origin:center;filter:drop-shadow(0 0 3px rgba(42,107,168,.55));animation:fbio-spin 8s linear infinite}
@keyframes fbio-spin{to{transform:rotate(360deg)}}
.fbio-bd-bud{transform-box:fill-box;transform-origin:50% 100%;animation:fbio-bd-bud 3.4s cubic-bezier(.45,.05,.2,1) infinite alternate}
@keyframes fbio-bd-bud{0%,28%{transform:scale(.94)}74%,100%{transform:scale(1.1)}}
.fbio-bd-side{transform-box:fill-box;transform-origin:15% 88%;animation:fbio-bd-bud 3.4s cubic-bezier(.45,.05,.2,1) infinite alternate}
.fbio-bd-side-l{transform-box:fill-box;transform-origin:85% 90%;animation:fbio-bd-bud 3.4s cubic-bezier(.45,.05,.2,1) infinite alternate}
.fbio-bd-flower{transform-box:fill-box;transform-origin:100% 50%;animation:fbio-bd-flower 3.8s cubic-bezier(.45,.05,.2,1) infinite alternate}
@keyframes fbio-bd-flower{0%,26%{transform:scale(.95) rotate(-1deg)}76%,100%{transform:scale(1.09) rotate(1.2deg)}}
.fbio-bd-auxin{filter:drop-shadow(0 0 4px rgba(185,114,19,.85));animation:fbio-bd-auxin 3.8s cubic-bezier(.45,.05,.35,1) infinite}
.fbio-bd-auxin-t{animation:fbio-bd-auxin 3.8s cubic-bezier(.45,.05,.35,1) infinite}
@keyframes fbio-bd-auxin{0%{transform:translate(0,0);opacity:0}10%{opacity:.95}34%{transform:translate(1.6px,74px)}62%{transform:translate(-1.4px,152px);opacity:.95}86%{transform:translate(.8px,232px);opacity:.9}100%{transform:translate(0,262px);opacity:0}}
.fbio-bd-tree{transform-box:fill-box;transform-origin:50% 96%;animation:fbio-bd-sway 5.2s cubic-bezier(.45,.05,.2,1) infinite alternate}
@keyframes fbio-bd-sway{0%{transform:rotate(-.75deg)}36%{transform:rotate(.18deg)}70%{transform:rotate(.55deg)}100%{transform:rotate(.8deg)}}
.fbio-bd-tree2{transform-box:fill-box;transform-origin:50% 96%;animation:fbio-bd-grow 5.2s cubic-bezier(.45,.05,.2,1) infinite alternate}
@keyframes fbio-bd-grow{0%,30%{transform:scale(.985)}76%,100%{transform:scale(1.018)}}
@media (prefers-reduced-motion:reduce){[class*="fbio-"]{animation:none!important}}
</style>"""


def _grad(gid, stops, radial=False, x1=0, y1=0, x2=0, y2=1):
    inner = ''.join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>'
                    for o, c, a in stops)
    if radial:
        return (f'<radialGradient id="{gid}" cx="38%" cy="32%" r="78%">{inner}'
                f'</radialGradient>')
    return (f'<linearGradient id="{gid}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">'
            f'{inner}</linearGradient>')


def _defs(*colors, grads=()):
    return defs(*colors).replace('</defs>', ''.join(grads) + '</defs>')


def _leader(x, y, tx, ty, col, anchor='start'):
    """折线引线：先水平到标签列，再垂直到标签基线附近。"""
    mx = tx - 14 if anchor == 'start' else tx + 14
    return (f'<path d="M {x} {y} L {mx} {y} L {mx} {ty - 5}" fill="none" stroke="{col}" '
            f'stroke-width="1.2" stroke-dasharray="4 3"/>'
            f'<circle cx="{x}" cy="{y}" r="6" fill="{col}" opacity=".18"/>'
            f'<circle cx="{x}" cy="{y}" r="3.4" fill="{col}" stroke="#FFFFFF" stroke-width="1.2"/>')


def _lab(x, y, tx, ty, name, col, note=None, anchor='start'):
    o = _leader(x, y, tx, ty, col, anchor)
    o += txt(tx, ty, name, fs=15.5, fill=col, weight=700, anchor=anchor)
    if note:
        o += txt(tx, ty + 20, note, fs=13, fill=MUT, anchor=anchor)
    return o


def _leaf(cx, cy, ln, wd, ang, fill, stroke, vein=None):
    """一片真叶：叶尖、叶缘弧线与主脉，ang 为叶尖方向（度，0=向右）。"""
    d = (f'M 0 0 C {ln * .32} {-wd} {ln * .78} {-wd * .72} {ln} 0 '
         f'C {ln * .78} {wd * .72} {ln * .32} {wd} 0 0 Z')
    v = vein or stroke
    side = ''.join(
        f'<path d="M {ln * t} 0 Q {ln * (t + .13)} {-wd * .42} {ln * (t + .24)} {-wd * .58}" '
        f'stroke="{v}" stroke-width="1" fill="none" opacity=".55"/>'
        f'<path d="M {ln * t} 0 Q {ln * (t + .13)} {wd * .42} {ln * (t + .24)} {wd * .58}" '
        f'stroke="{v}" stroke-width="1" fill="none" opacity=".55"/>'
        for t in (.24, .46, .66))
    return (f'<g transform="translate({cx} {cy}) rotate({ang})">'
            f'<path d="{d}" fill="#22323B" opacity=".10" transform="translate(1.6 2.6)"/>'
            f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'
            f'<path d="M {ln * .1} {-wd * .34} Q {ln * .5} {-wd * .62} {ln * .86} {-wd * .18}" '
            f'fill="none" stroke="#FFFFFF" stroke-width="{max(wd * .16, 1.6):.1f}" opacity=".38" stroke-linecap="round"/>'
            f'<path d="M 0 0 L {ln * .96} 0" stroke="{v}" stroke-width="1.4" opacity=".7"/>'
            f'{side}</g>')


# ---------- 1.1 植物组织与动物组织 ----------
def _ico_protect(x, y):
    # 叶表皮横切：角质层 + 单层表皮细胞 + 气孔（两个保卫细胞围气孔腔）
    o = f'<path d="M {x} {y + 8} Q {x + 24} {y + 2} {x + 48} {y + 8} T {x + 96} {y + 8}" fill="none" stroke="#C9A24A" stroke-width="4" stroke-linecap="round"/>'
    for i, cx in enumerate((x + 13, x + 36, x + 72, x + 90)):
        o += (f'<path d="M {cx - 11} {y + 12} Q {cx} {y + 7} {cx + 11} {y + 12} L {cx + 10} {y + 34} '
              f'Q {cx} {y + 39} {cx - 10} {y + 34} Z" fill="#DDF0E2" stroke="{GREEN}" stroke-width="1.3"/>'
              f'<circle cx="{cx - 3}" cy="{y + 24}" r="3" fill="{GREEN}" opacity=".65"/>')
    # 气孔
    o += (f'<path d="M {x + 50} {y + 13} q -7 10 0 22 q 5 -11 0 -22 Z" fill="#9FD3AE" stroke="{GREEN}" stroke-width="1.3"/>'
          f'<path d="M {x + 59} {y + 13} q 7 10 0 22 q -5 -11 0 -22 Z" fill="#9FD3AE" stroke="{GREEN}" stroke-width="1.3"/>'
          f'<ellipse cx="{x + 54.5}" cy="{y + 24}" rx="2.6" ry="8" fill="#FFFFFF"/>')
    for cx in (x + 18, x + 44, x + 70, x + 90):  # 下方叶肉
        o += f'<circle cx="{cx}" cy="{y + 52}" r="10" fill="#EAF5DC" stroke="#9BC27A" stroke-width="1.1"/>'
    return o


def _ico_vessel(x, y):
    # 导管（粗、螺纹加厚、水向上）与筛管（细、筛板、伴细胞、有机物向下）
    o = (f'<rect x="{x + 14}" y="{y + 2}" width="26" height="64" rx="11" fill="url(#og-vessel)" stroke="{BLUE}" stroke-width="1.6"/>')
    for k in range(5):
        o += f'<path d="M {x + 15} {y + 12 + k * 11} q 12 -6 24 0" stroke="{BLUE}" stroke-width="1.5" fill="none" opacity=".6"/>'
    o += f'<path d="M {x + 27} {y + 58} L {x + 27} {y + 12}" stroke="{BLUE}" stroke-width="2.4" marker-end="url(#ah-2A6BA8)"/>'
    o += (f'<rect x="{x + 54}" y="{y + 2}" width="18" height="64" rx="8" fill="#FDF3DF" stroke="{AMBER}" stroke-width="1.6"/>'
          f'<rect x="{x + 74}" y="{y + 8}" width="11" height="52" rx="5" fill="#F7E3BC" stroke="{AMBER}" stroke-width="1.2"/>'
          f'<circle cx="{x + 79.5}" cy="{y + 34}" r="3" fill="{AMBER}"/>')
    for yy in (y + 22, y + 44):  # 筛板
        o += f'<line x1="{x + 55}" y1="{yy}" x2="{x + 71}" y2="{yy}" stroke="{AMBER}" stroke-width="2.6"/>'
        o += ''.join(f'<circle cx="{x + 58 + k * 4}" cy="{yy}" r="1" fill="#FFFFFF"/>' for k in range(4))
    o += f'<path d="M {x + 63} {y + 12} L {x + 63} {y + 58}" stroke="{AMBER}" stroke-width="2.2" marker-end="url(#ah-B97213)"/>'
    return o


def _ico_nutri(x, y):
    # 薄壁细胞：大液泡、贴壁叶绿体、细胞核
    o = ''
    for cx, cy, r in ((x + 26, y + 24, 21), (x + 66, y + 20, 19), (x + 46, y + 50, 20)):
        o += (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#EFF7E2" stroke="#7FA45A" stroke-width="1.4"/>'
              f'<circle cx="{cx}" cy="{cy}" r="{r - 7}" fill="#F8FCF0" stroke="#B9D69A" stroke-width="1"/>')
        for a in (20, 110, 200, 295):
            px, py = cx + (r - 4) * math.cos(math.radians(a)), cy + (r - 4) * math.sin(math.radians(a))
            o += (f'<ellipse cx="{px:.0f}" cy="{py:.0f}" rx="5" ry="3" fill="#5F9E4E" '
                  f'transform="rotate({a + 90} {px:.0f} {py:.0f})"/>')
        o += f'<circle cx="{cx - r + 8}" cy="{cy + 4}" r="4" fill="{PURPLE}" opacity=".8"/>'
    return o


def _ico_mech(x, y):
    # 厚壁纤维束：两端尖的长梭形细胞，壁极厚、腔极小，交错排列
    o = ''
    for i, (cx, cy, ln) in enumerate(((x + 48, y + 14, 88), (x + 48, y + 33, 94), (x + 48, y + 52, 88))):
        o += (f'<path d="M {cx - ln / 2} {cy} Q {cx} {cy - 11} {cx + ln / 2} {cy} '
              f'Q {cx} {cy + 11} {cx - ln / 2} {cy} Z" fill="#F6E7C9" stroke="{AMBER}" stroke-width="2.6"/>'
              f'<path d="M {cx - ln / 2 + 16} {cy} L {cx + ln / 2 - 16} {cy}" stroke="{AMBER}" '
              f'stroke-width="2" stroke-linecap="round" opacity=".75"/>')
    return o


def _ico_meri(x, y):
    # 分生细胞：小、等径、排列紧密、核大居中、液泡小
    o = ''
    for r in range(3):
        for c in range(4):
            cx, cy = x + 13 + c * 23 + (6 if r % 2 else 0), y + 12 + r * 22
            o += (f'<rect x="{cx - 10}" y="{cy - 10}" width="20" height="20" rx="5" '
                  f'fill="#EFEAF9" stroke="{PURPLE}" stroke-width="1.3"/>'
                  f'<circle cx="{cx}" cy="{cy}" r="5" fill="{PURPLE}" opacity=".85"/>'
                  f'<circle cx="{cx}" cy="{cy}" r="1.8" fill="#FFFFFF"/>')
    return o


def _ico_epi(x, y):
    # 单层柱状上皮：基膜、基部核、杯状细胞、游离面微绒毛
    o = f'<path d="M {x} {y + 74} L {x + 96} {y + 74}" stroke="{RED}" stroke-width="3"/>'
    for i in range(5):
        cx = x + 10 + i * 19
        if i == 2:  # 杯状细胞
            o += (f'<path d="M {cx - 8} {y + 16} q 8 -8 16 0 l -3 34 q 0 22 -5 22 q -5 0 -5 -22 Z" '
                  f'fill="#FBE9E4" stroke="{RED}" stroke-width="1.3"/>'
                  f'<circle cx="{cx}" cy="{y + 28}" r="6" fill="#F3C9C0"/>'
                  f'<ellipse cx="{cx}" cy="{y + 64}" rx="4.5" ry="6" fill="{PURPLE}" opacity=".8"/>')
        else:
            o += (f'<path d="M {cx - 8} {y + 14} L {cx + 8} {y + 14} L {cx + 7} {y + 72} L {cx - 7} {y + 72} Z" '
                  f'fill="#FDECE8" stroke="{RED}" stroke-width="1.3"/>'
                  f'<ellipse cx="{cx}" cy="{y + 58}" rx="4.5" ry="7" fill="{PURPLE}" opacity=".8"/>')
        o += ''.join(f'<line x1="{cx - 6 + k * 4}" y1="{y + 14}" x2="{cx - 6 + k * 4}" y2="{y + 7}" '
                     f'stroke="{RED}" stroke-width="1.4"/>' for k in range(4))
    return o


def _ico_conn(x, y):
    # 疏松结缔组织：胶原纤维束、弹性纤维、成纤维细胞、脂肪细胞
    o = f'<rect x="{x}" y="{y}" width="96" height="84" fill="#FDF6EC"/>'
    for yy, ph in ((16, 0), (38, 14), (62, 6)):
        o += (f'<path d="M {x - 2} {y + yy} q 16 {-9 + ph // 3} 32 0 t 32 0 t 34 0" fill="none" '
              f'stroke="#E5A9A0" stroke-width="6" stroke-linecap="round" opacity=".75"/>')
    o += (f'<path d="M {x + 4} {y + 78} q 30 -34 58 -40 t 34 -26" fill="none" stroke="{AMBER}" '
          f'stroke-width="1.6" stroke-dasharray="5 3"/>')
    o += (f'<path d="M {x + 22} {y + 52} q 14 -10 26 -2 q -12 8 -26 2 Z" fill="#F7D9DE" stroke="{RED}" stroke-width="1.2"/>'
          f'<circle cx="{x + 35}" cy="{y + 48}" r="3.4" fill="{PURPLE}"/>')
    o += (f'<circle cx="{x + 76}" cy="{y + 62}" r="15" fill="#FFF6DA" stroke="{AMBER}" stroke-width="1.5"/>'
          f'<circle cx="{x + 76}" cy="{y + 62}" r="10" fill="#FBEFC4"/>'
          f'<ellipse cx="{x + 88}" cy="{y + 70}" rx="3" ry="4.5" fill="{PURPLE}" opacity=".8"/>')
    return o


def _ico_muscle(x, y):
    # 骨骼肌纤维：明暗横纹、多核靠边
    o = ''
    for r in range(3):
        yy = y + 6 + r * 27
        o += (f'<rect x="{x + 2}" y="{yy}" width="92" height="22" rx="10" fill="#F9DCD4" '
              f'stroke="{RED}" stroke-width="1.4"/>')
        for k in range(7):
            o += (f'<rect x="{x + 10 + k * 12}" y="{yy + 2}" width="5" height="18" '
                  f'fill="{RED}" opacity=".42"/>')
        for k in range(3):
            o += f'<ellipse cx="{x + 20 + k * 30}" cy="{yy + 5}" rx="5" ry="2.6" fill="{PURPLE}" opacity=".85"/>'
    return o


def _ico_neuron(x, y):
    # 神经元：树突、胞体（核仁）、髓鞘节段与郎飞结、轴突终末
    o = ''
    for dx, dy in ((-24, -20), (-28, 2), (-20, 22), (-6, -28)):
        o += (f'<path d="M {x + 30} {y + 42} q {dx * .55} {dy * .55} {dx} {dy}" fill="none" '
              f'stroke="{PURPLE}" stroke-width="2.4" stroke-linecap="round"/>')
    o += (f'<path d="M {x + 16} {y + 30} q 14 -14 28 0 q 8 14 -4 24 q -16 10 -28 -4 q -6 -12 4 -20 Z" '
          f'fill="#EFEAF9" stroke="{PURPLE}" stroke-width="1.7"/>'
          f'<circle cx="{x + 30}" cy="{y + 42}" r="8" fill="#D9D0F2" stroke="{PURPLE}" stroke-width="1.2"/>'
          f'<circle cx="{x + 30}" cy="{y + 42}" r="3" fill="{PURPLE}"/>')
    for k in range(3):  # 髓鞘
        o += (f'<rect x="{x + 46 + k * 15}" y="{y + 35}" width="12" height="14" rx="6" '
              f'fill="#F7E3BC" stroke="{AMBER}" stroke-width="1.4"/>')
    o += (f'<path d="M {x + 42} {y + 42} L {x + 90} {y + 42}" stroke="{PURPLE}" stroke-width="2.2"/>'
          f'<path d="M {x + 86} {y + 42} q 5 -8 7 -13 M {x + 86} {y + 42} q 6 2 7 7" fill="none" '
          f'stroke="{PURPLE}" stroke-width="2" stroke-linecap="round"/>')
    return o


def fig_organs(w=1020, h=618):
    b = [_defs(GREEN, BLUE, AMBER, PURPLE, RED, TEAL, grads=[
        _grad('og-plant', [(0, '#F2FAF3', 1), (1, '#E4F2E6', 1)]),
        _grad('og-animal', [(0, '#FEF5F2', 1), (1, '#FBEAE4', 1)]),
        _grad('og-vessel', [(0, '#EAF3FC', 1), (1, '#C9E0F2', 1)], x2=1, y2=0),
    ])]
    b.append(box(10, 8, 494, h - 16, '', color=GREEN, fill='url(#og-plant)', stroke_w=1.2))
    b.append(box(516, 8, 494, h - 16, '', color=RED, fill='url(#og-animal)', stroke_w=1.2))
    b.append(txt(257, 42, '植物的五种基本组织', fs=21, fill=GREEN, weight=700))
    b.append(txt(763, 42, '动物的四种基本组织', fs=21, fill=RED, weight=700))
    b.append(txt(257, 66, '形态相似、结构和功能相同的细胞群 → 组织', fs=13, fill=MUT))
    b.append(txt(763, 66, '同一器官里常同时存在多种组织', fs=13, fill=MUT))

    plant = [
        ('p1', '保护组织', '根、茎、叶表面的表皮', '保护内部柔嫩部分', _ico_protect, GREEN),
        ('p2', '输导组织', '导管运水，筛管运有机物', '运输，贯穿根、茎、叶', _ico_vessel, BLUE),
        ('p3', '营养组织', '壁薄、液泡大，含叶绿体', '储藏营养、光合作用', _ico_nutri, '#5F8C34'),
        ('p4', '机械组织', '细胞壁增厚，茎与叶柄多', '支撑与保护', _ico_mech, AMBER),
        ('p5', '分生组织', '根尖、茎尖，细胞小核大', '持续或周期性分裂', _ico_meri, PURPLE),
    ]
    y = 78
    for sid, name, where, func, icon, col in plant:
        b.append(f'<g class="sp" id="{sid}">')
        b.append(f'<rect x="26" y="{y + 5}" width="462" height="90" rx="12" fill="#22323B" opacity=".07"/>')
        b.append(f'<rect x="24" y="{y}" width="466" height="92" rx="12" fill="#FFFFFF" stroke="{col}" stroke-width="1.4"/>')
        b.append(f'<rect x="36" y="{y + 12}" width="100" height="68" rx="9" fill="#FBFEFB" stroke="{col}" stroke-width="1" opacity=".95"/>')
        b.append(f'<clipPath id="og-c-{sid}"><rect x="38" y="{y + 14}" width="96" height="64" rx="8"/></clipPath>')
        b.append(f'<g clip-path="url(#og-c-{sid})">{icon(38, y + 14)}</g>')
        b.append(txt(152, y + 34, name, fs=18, fill=col, anchor='start', weight=700))
        b.append(txt(152, y + 58, where, fs=13.5, fill=INK, anchor='start'))
        b.append(txt(152, y + 79, '作用：' + func, fs=13.5, fill=MUT, anchor='start'))
        b.append('</g>')
        y += 100

    animal = [
        ('a1', '上皮组织', '覆盖体表、衬在管道内壁', '保护、分泌、吸收', _ico_epi),
        ('a2', '结缔组织', '血液、骨、脂肪、肌腱', '支持、连接、营养、保护', _ico_conn),
        ('a3', '肌肉组织', '心肌、骨骼肌、平滑肌', '收缩与舒张，产生运动', _ico_muscle),
        ('a4', '神经组织', '神经元与神经胶质细胞', '接受刺激、传导兴奋', _ico_neuron),
    ]
    y = 78
    for sid, name, where, func, icon in animal:
        b.append(f'<g class="sp" id="{sid}">')
        b.append(f'<rect x="532" y="{y + 5}" width="464" height="116" rx="12" fill="#22323B" opacity=".07"/>')
        b.append(f'<rect x="530" y="{y}" width="468" height="118" rx="12" fill="#FFFFFF" stroke="{RED}" stroke-width="1.4"/>')
        b.append(f'<rect x="542" y="{y + 14}" width="100" height="90" rx="9" fill="#FFFCFB" stroke="{RED}" stroke-width="1"/>')
        b.append(f'<clipPath id="og-c-{sid}"><rect x="544" y="{y + 17}" width="96" height="84" rx="8"/></clipPath>')
        b.append(f'<g clip-path="url(#og-c-{sid})">{icon(544, y + 17)}</g>')
        b.append(txt(658, y + 42, name, fs=18, fill=RED, anchor='start', weight=700))
        b.append(txt(658, y + 70, where, fs=13.5, fill=INK, anchor='start'))
        b.append(txt(658, y + 94, '功能：' + func, fs=13.5, fill=MUT, anchor='start'))
        b.append('</g>')
        y += 126

    b.append(txt(257, 600, '叶、茎横切面上能同时找到五类组织', fs=13, fill=FAINT))
    b.append(txt(763, 600, '器官 = 多种组织按次序结合，如胃壁', fs=13, fill=FAINT))
    return svg(w, h, ''.join(b))


# ---------- 1.1 细胞分裂（保留的绘图小件） ----------
def _x_chrom(cx, cy, col, s=13, w=4.2, op=1):
    return (f'<path d="M {cx - s} {cy - s} L {cx + s} {cy + s}" stroke="{col}" stroke-width="{w}" '
            f'stroke-linecap="round" opacity="{op}"/>'
            f'<path d="M {cx + s} {cy - s} L {cx - s} {cy + s}" stroke="{col}" stroke-width="{w}" '
            f'stroke-linecap="round" opacity="{op}"/>')


def _rod(cx, cy, col, h=22, w=4.2, op=1):
    return (f'<path d="M {cx} {cy - h / 2} L {cx} {cy + h / 2}" stroke="{col}" stroke-width="{w}" '
            f'stroke-linecap="round" opacity="{op}"/>')


# ---------- 1.2 人的生殖系统与胚胎发育 ----------
def fig_human_repro(w=1020, h=586):
    b = [_defs(RED, AMBER, BLUE, grads=[
        _grad('hr-wall', [(0, '#F9D3D8', 1), (.55, '#F3B8C1', 1), (1, '#E79CA8', 1)], x2=1, y2=0),
        _grad('hr-cavity', [(0, '#FFF3F0', 1), (1, '#FDE4DE', 1)]),
        _grad('hr-fetus', [(0, '#FDEBD9', 1), (1, '#F5CFA9', 1)], radial=True),
        _grad('hr-ovary', [(0, '#FDE8EA', 1), (1, '#F2C3CB', 1)], radial=True),
    ])]
    b.append(_FBIO_STYLE)
    cx = 300
    # 输卵管：宫角 → 峡部 → 壶腹部（受精处）→ 漏斗部伞端，环抱卵巢
    for sgn in (-1, 1):
        b.append(f'<path d="M {cx + 88 * sgn} 128 C {cx + 150 * sgn} 104 {cx + 196 * sgn} 100 '
                 f'{cx + 226 * sgn} 122 C {cx + 244 * sgn} 136 {cx + 240 * sgn} 156 {cx + 222 * sgn} 164" '
                 f'fill="none" stroke="#E79CA8" stroke-width="13" stroke-linecap="round"/>')
        b.append(f'<path d="M {cx + 88 * sgn} 128 C {cx + 150 * sgn} 104 {cx + 196 * sgn} 100 '
                 f'{cx + 226 * sgn} 122" fill="none" stroke="#F6CDD3" stroke-width="5" stroke-linecap="round"/>')
        for k in range(6):  # 伞端指状突起
            a = math.radians(-70 + k * 34)
            fx, fy = cx + 228 * sgn, 150
            b.append(f'<path d="M {fx} {fy} q {16 * sgn * math.cos(a):.0f} {16 * math.sin(a):.0f} '
                     f'{24 * sgn * math.cos(a):.0f} {24 * math.sin(a):.0f}" fill="none" '
                     f'stroke="#E79CA8" stroke-width="4.5" stroke-linecap="round"/>')
        # 卵巢：杏仁形，内含大小不一的卵泡
        ox, oy = cx + 238 * sgn, 196
        b.append(f'<ellipse cx="{ox}" cy="{oy}" rx="30" ry="21" fill="url(#hr-ovary)" stroke="{RED}" stroke-width="1.8" '
                 f'transform="rotate({-18 * sgn} {ox} {oy})"/>')
        for dx, dy, r in ((-14, -5, 6), (2, -9, 7.5), (15, 2, 5.5), (-4, 7, 5), (12, -8, 4)):
            b.append(f'<circle cx="{ox + dx}" cy="{oy + dy}" r="{r}" fill="#FFF6F7" stroke="#D98A97" stroke-width="1.2"/>'
                     f'<circle cx="{ox + dx}" cy="{oy + dy}" r="{r * .38:.1f}" fill="#E79CA8"/>')
        # 卵巢固有韧带
        b.append(f'<path d="M {cx + 96 * sgn} 158 Q {cx + 170 * sgn} 186 {ox - 24 * sgn} {oy - 4}" '
                 f'fill="none" stroke="#D98A97" stroke-width="3.5" stroke-linecap="round"/>')
    # 卵细胞沿输卵管向子宫移动（虚线流向：伞端 → 宫腔）
    b.append(f'<path class="fbio-hr-tube" d="M {cx + 222} 164 C {cx + 240} 156 {cx + 244} 136 '
             f'{cx + 226} 122 C {cx + 196} 100 {cx + 150} 104 {cx + 88} 128" fill="none" '
             f'stroke="{RED}" stroke-width="3.4" stroke-linecap="round" opacity=".85"/>')
    # 子宫外形：宫底圆钝、宫体宽、向下收为宫颈
    uterus = (f'M {cx - 104} 118 C {cx - 104} 82 {cx - 58} 62 {cx} 62 C {cx + 58} 62 {cx + 104} 82 '
              f'{cx + 104} 118 C {cx + 104} 196 {cx + 82} 268 {cx + 40} 312 L {cx + 30} 352 '
              f'L {cx - 30} 352 L {cx - 40} 312 C {cx - 82} 268 {cx - 104} 196 {cx - 104} 118 Z')
    b.append(f'<ellipse cx="{cx + 6}" cy="368" rx="118" ry="16" fill="#8C4A52" opacity=".14"/>')
    b.append(f'<path d="{uterus}" fill="url(#hr-wall)" stroke="{RED}" stroke-width="2.4"/>')
    # 宫腔（内膜面）：壁厚均匀可见肌层
    cavity = (f'M {cx - 78} 124 C {cx - 78} 96 {cx - 42} 86 {cx} 86 C {cx + 42} 86 {cx + 78} 96 '
              f'{cx + 78} 124 C {cx + 78} 192 {cx + 60} 254 {cx + 26} 298 L {cx + 14} 330 '
              f'L {cx - 14} 330 L {cx - 26} 298 C {cx - 60} 254 {cx - 78} 192 {cx - 78} 124 Z')
    b.append(f'<path d="{cavity}" fill="url(#hr-cavity)" stroke="#D98A97" stroke-width="1.6"/>')
    b.append('<g class="fbio-hr-placenta">')
    # 胎盘：附着于宫底偏右内壁，母体面分叶
    b.append(f'<path d="M {cx + 22} 92 C {cx + 58} 88 {cx + 78} 108 {cx + 76} 140 '
             f'C {cx + 74} 168 {cx + 52} 182 {cx + 30} 174 C {cx + 8} 166 {cx} 140 {cx + 6} 116 '
             f'C {cx + 9} 102 {cx + 14} 94 {cx + 22} 92 Z" fill="#D96A72" stroke="{RED}" stroke-width="1.6"/>')
    for dx, dy in ((24, 112), (48, 106), (62, 128), (38, 134), (20, 150), (52, 156)):
        b.append(f'<path d="M {cx + dx - 11} {dy} q 11 -8 22 0 q -11 8 -22 0 Z" fill="#E88A90" opacity=".8"/>')
    b.append('</g>')
    # 胎儿：头位蜷曲，头朝宫颈，脊背贴左侧宫壁，四肢屈曲（整体缓慢生长）
    b.append('<g class="fbio-hr-fetus">')
    b.append(f'<ellipse cx="{cx - 16}" cy="206" rx="47" ry="64" fill="url(#hr-fetus)" '
             f'stroke="{AMBER}" stroke-width="1.8" transform="rotate(16 {cx - 16} 206)"/>')
    # 屈曲下肢：大腿贴腹、小腿折回、脚在臀旁
    b.append(f'<path d="M {cx - 34} 170 q 34 -30 60 -18 q 12 16 2 32" fill="none" stroke="{AMBER}" stroke-width="13" stroke-linecap="round"/>')
    b.append(f'<path d="M {cx - 34} 170 q 34 -30 60 -18 q 12 16 2 32" fill="none" stroke="#FDEBD9" stroke-width="8" stroke-linecap="round"/>')
    for k in range(4):
        b.append(f'<circle cx="{cx + 34 + k * 5}" cy="{180 + k * 2}" r="3" fill="#FDEBD9" stroke="{AMBER}" stroke-width="1"/>')
    # 屈曲上肢：手靠近面部
    b.append(f'<path d="M {cx - 2} 214 q 32 6 36 32 q 2 16 -12 20" fill="none" stroke="{AMBER}" stroke-width="10" stroke-linecap="round"/>')
    b.append(f'<path d="M {cx - 2} 214 q 32 6 36 32 q 2 16 -12 20" fill="none" stroke="#FDEBD9" stroke-width="6" stroke-linecap="round"/>')
    b.append(f'<circle cx="{cx + 2}" cy="264" r="37" fill="url(#hr-fetus)" stroke="{AMBER}" stroke-width="1.8"/>')
    b.append(f'<path d="M {cx - 20} 242 q 22 -14 44 -2" fill="none" stroke="{AMBER}" stroke-width="1.6" opacity=".7"/>')
    b.append(f'<path d="M {cx + 14} 268 q 7 4 13 0" fill="none" stroke="{INK}" stroke-width="1.8" stroke-linecap="round"/>')
    b.append(f'<circle cx="{cx - 14}" cy="270" r="7" fill="none" stroke="{AMBER}" stroke-width="1.5"/>')
    b.append(f'<path d="M {cx + 24} 284 q 5 4 10 1" fill="none" stroke="{INK}" stroke-width="1.5" stroke-linecap="round"/>')
    # 胎心搏动：心点缩放 + 扩散环
    b.append(f'<circle class="fbio-hr-ring" cx="{cx - 18}" cy="222" r="10" fill="none" '
             f'stroke="{RED}" stroke-width="2" opacity="0"/>')
    b.append(f'<circle class="fbio-hr-ring" style="animation-delay:.2s" cx="{cx - 18}" cy="222" r="10" '
             f'fill="none" stroke="{RED}" stroke-width="1.4" opacity="0"/>')
    b.append(f'<circle class="fbio-hr-heart" cx="{cx - 18}" cy="222" r="5.5" fill="#D64550" '
             f'stroke="#FFFFFF" stroke-width="1.4"/>')
    b.append('</g>')
    # 脐带：螺旋扭曲，胎盘 → 胎儿腹壁
    cord = 'M ' + ' L '.join(f'{cx + 34 - k * 3.4:.0f} {168 + k * 6.4:.0f}' for k in range(9))
    b.append(f'<path d="{cord}" fill="none" stroke="{AMBER}" stroke-width="7" stroke-linecap="round"/>')
    for k in range(8):
        x0, y0 = cx + 34 - k * 3.4, 168 + k * 6.4
        b.append(f'<path d="M {x0 - 4:.0f} {y0:.0f} q 4 5 8 1" fill="none" stroke="#B97213" stroke-width="1.2"/>')
    # 脐带物质流：胎盘 → 胎儿（虚线沿脐带向下流动）
    b.append(f'<path class="fbio-hr-flow" d="{cord}" fill="none" stroke="#D64550" '
             f'stroke-width="3" stroke-linecap="round"/>')
    # 宫颈管与阴道
    b.append(f'<path d="M {cx - 16} 330 L {cx - 20} 428 M {cx + 16} 330 L {cx + 20} 428" '
             f'stroke="#E79CA8" stroke-width="10" stroke-linecap="round"/>')
    b.append(f'<path d="M {cx} 336 L {cx} 424" stroke="#FFF3F0" stroke-width="7" stroke-linecap="round"/>')
    for k in range(4):
        b.append(f'<path d="M {cx - 13} {366 + k * 16} q 13 7 26 0" fill="none" stroke="#D98A97" stroke-width="1.4" opacity=".7"/>')

    labels = [
        ('输卵管', '伞端拾卵；精卵在此结合', cx + 196, 108, 648, 92, RED),
        ('胎盘', '胎儿与母体交换物质', cx + 48, 166, 648, 152, RED),
        ('卵巢', '产生卵细胞，分泌雌性激素', cx + 262, 200, 648, 212, RED),
        ('脐带', '连接胎儿与胎盘，输送物质', cx + 16, 228, 648, 272, AMBER),
        ('子宫', '胚胎和胎儿发育的场所', cx + 94, 252, 648, 332, RED),
        ('阴道', '分娩时胎儿产出的通道', cx + 18, 404, 648, 392, RED),
    ]
    for name, note, ax, ay, tx, ty, col in labels:
        b.append(_lab(ax, ay, tx, ty, name, col, note))

    ty = 478
    b.append(f'<line x1="86" y1="{ty}" x2="934" y2="{ty}" stroke="#D9C6A8" stroke-width="2.5"/>')
    nodes = [(150, '受精', '精卵结合成受精卵'),
             (390, '植入', '胚泡植入子宫内膜'),
             (630, '第 8 周', '初具人形，器官形成'),
             (870, '第 38～40 周', '胎儿成熟，分娩出生')]
    for ni, (x, t, d) in enumerate(nodes):
        b.append(f'<circle cx="{x}" cy="{ty}" r="10" fill="#FFFFFF" stroke="{RED}" stroke-width="2.8"/>')
        b.append(f'<circle class="fbio-hr-node" style="animation-delay:{ni * 1.5}s" '
                 f'cx="{x}" cy="{ty}" r="3.8" fill="{RED}"/>')
        b.append(f'<g class="fbio-hr-lab" style="animation-delay:{ni * 1.5}s">'
                 + txt(x, ty - 22, t, fs=15.5, fill=RED, weight=700)
                 + txt(x, ty + 32, d, fs=13, fill=MUT) + '</g>')
    for tr, (rr, dl, op) in enumerate(((4.6, .16, .38), (3.2, .32, .2))):
        b.append(f'<circle class="fbio-hr-trail" style="animation-delay:{dl}s" cx="86" cy="{ty}" '
                 f'r="{rr}" fill="{RED}" opacity="0"/>')
    b.append(f'<circle class="fbio-hr-travel" cx="86" cy="{ty}" r="6.5" fill="{RED}" '
             f'stroke="#FFFFFF" stroke-width="1.6" opacity="0"/>')
    b.append(txt(510, 566, '受精在输卵管，发育在子宫；胎盘与脐带完成母胎物质交换', fs=13.5, fill=FAINT))
    return svg(w, h, ''.join(b))


# ---------- 1.2 鸟卵结构 ----------
def fig_egg(w=980, h=506):
    b = [_defs(AMBER, RED, BLUE, GREEN, grads=[
        _grad('eg-shell', [(0, '#F7E8C8', 1), (.6, '#EFDBAE', 1), (1, '#E2C78E', 1)], x2=1, y2=1),
        _grad('eg-albumen', [(0, '#FFFDF4', 1), (1, '#F7ECD2', 1)], radial=True),
        _grad('eg-yolk', [(0, '#FBD45E', 1), (.62, '#F7BE2E', 1), (1, '#E89B16', 1)], radial=True),
        _grad('eg-air', [(0, '#EAF4FC', 1), (1, '#C9E0F2', 1)]),
    ])]
    # 真卵形：左端钝圆（气室所在），右端渐尖
    shell = ('M 212 258 C 212 150 322 90 464 92 C 618 94 738 156 768 232 '
             'C 780 262 766 298 730 330 C 662 390 548 424 440 422 C 314 420 212 360 212 258 Z')
    b.append('<ellipse cx="498" cy="436" rx="262" ry="17" fill="#8C7A5B" opacity=".16"/>')
    b.append(f'<path d="{shell}" fill="url(#eg-shell)" stroke="#B98F3E" stroke-width="3"/>')
    # 卵壳气孔（壳面小点）
    for k in range(46):
        a = math.radians(k * 137.5)
        rr = .86 + .1 * math.sin(k * 2.3)
        px, py = 492 + 272 * rr * math.cos(a), 257 + 158 * rr * math.sin(a)
        if 222 < px < 762 and 106 < py < 408:
            b.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="1.7" fill="#C9A24A" opacity=".55"/>')
    # 卵壳膜（双层）与卵白
    inner = ('M 224 258 C 224 168 316 108 452 108 C 600 108 722 168 754 240 '
             'C 764 264 754 294 720 322 C 656 376 544 406 440 404 C 322 402 224 346 224 258 Z')
    b.append(f'<path d="{inner}" fill="url(#eg-albumen)" stroke="#D8BE84" stroke-width="1.6"/>')
    b.append(f'<path d="{inner}" fill="none" stroke="#EFE0BC" stroke-width="5" opacity=".7" '
             f'transform="translate(0 0) scale(.995)"/>')
    # 浓卵白层：环绕卵黄的胶状层
    b.append(f'<ellipse cx="492" cy="262" rx="196" ry="128" fill="#FDF6E0" stroke="#E9D9AC" stroke-width="1.4" opacity=".9"/>')
    b.append(f'<ellipse cx="492" cy="262" rx="168" ry="108" fill="none" stroke="#F0E2BC" stroke-width="5" opacity=".35"/>')
    # 气室：钝端两层壳膜之间分离形成的气腔
    b.append(f'<path d="M 230 212 C 242 156 292 120 348 112 C 320 152 298 198 290 244 '
             f'C 264 240 240 230 230 212 Z" fill="url(#eg-air)" stroke="{BLUE}" stroke-width="1.7"/>')
    b.append(f'<path d="M 290 244 C 298 198 320 152 348 112" fill="none" stroke="#9FB9CC" stroke-width="2.4"/>')
    # 系带：卵黄两端扭转的蛋白索，连到两极壳膜
    for sgn, x0, x1 in ((-1, 392, 258), (1, 592, 728)):
        pts = []
        for k in range(13):
            t = k / 12
            pts.append(f'{x0 + (x1 - x0) * t:.0f} {262 + 13 * math.sin(t * 9.4) * (1 - t * .4):.0f}')
        b.append(f'<path d="M ' + ' L '.join(pts) + f'" fill="none" stroke="#E4D3A8" '
                 f'stroke-width="8" stroke-linecap="round" opacity=".95"/>')
        b.append(f'<path d="M ' + ' L '.join(pts) + f'" fill="none" stroke="#C9B47E" '
                 f'stroke-width="1.8" stroke-dasharray="5 6" opacity=".8"/>')
    # 卵黄：近球形，卵黄膜包被，表面高光
    b.append(f'<circle cx="492" cy="262" r="104" fill="url(#eg-yolk)" stroke="#C9850F" stroke-width="2.2"/>')
    b.append(f'<circle cx="492" cy="262" r="104" fill="none" stroke="#FFF3D0" stroke-width="1.4" opacity=".65"/>')
    for r, op in ((82, .35), (58, .28), (34, .22)):  # 卵黄同心层（昼夜沉积）
        b.append(f'<circle cx="492" cy="262" r="{r}" fill="none" stroke="#D98F10" stroke-width="2" opacity="{op}"/>')
    b.append(f'<ellipse cx="448" cy="208" rx="42" ry="24" fill="#FFFFFF" opacity=".34" transform="rotate(-28 448 208)"/>')
    # 胚盘：卵黄表面朝上的一小片原生质盘
    b.append(f'<ellipse cx="470" cy="166" rx="27" ry="13" fill="#FFF6DA" stroke="#C9850F" stroke-width="1.8"/>')
    b.append(f'<ellipse cx="470" cy="166" rx="14" ry="6.5" fill="#F7D98A" stroke="#C9850F" stroke-width="1.2"/>')
    b.append(f'<circle cx="470" cy="166" r="3" fill="#B97213"/>')

    items = [
        ('气室', '贮存空气，供胚胎呼吸', 288, 172, 192, 96, BLUE, 'end'),
        ('卵壳', '坚硬保护，表面有气孔', 660, 140, 806, 84, '#A9793F', 'start'),
        ('胚盘', '含细胞核，发育成胚胎', 484, 158, 540, 58, RED, 'start'),
        ('卵白', '提供水分与蛋白质', 690, 226, 806, 196, GREEN, 'start'),
        ('系带', '固定卵黄，减少震动', 316, 262, 192, 300, '#8C7A5B', 'end'),
        ('卵壳膜', '双层膜，气室在其间', 300, 384, 192, 420, '#8C7A5B', 'end'),
        ('卵黄', '胚胎发育的主要营养', 452, 348, 806, 356, AMBER, 'start'),
    ]
    for name, note, ax, ay, tx, ty, col, anc in items:
        b.append(_lab(ax, ay, tx, ty, name, col, note, anc))
    b.append(txt(490, 486, '只有受精卵的胚盘才能发育成胚胎；气室在卵的钝端', fs=13.5, fill=FAINT))
    return svg(w, h, ''.join(b))


# ---------- 1.3 种子结构 ----------
def fig_seed(w=1020, h=486):
    b = [_defs(GREEN, AMBER, BLUE, RED, grads=[
        _grad('sd-cot', [(0, '#FBEFD2', 1), (1, '#EFD9AC', 1)], radial=True),
        _grad('sd-cot2', [(0, '#F3E2BC', 1), (1, '#E2C88F', 1)], radial=True),
        _grad('sd-endo', [(0, '#FDF3D8', 1), (1, '#F2DFA8', 1)]),
        _grad('sd-embryo', [(0, '#E4F2D2', 1), (1, '#BFDCA0', 1)]),
    ])]
    b.append(f'<line x1="510" y1="42" x2="510" y2="438" stroke="{LINE}" stroke-width="2" stroke-dasharray="6 6"/>')
    b.append('<ellipse cx="232" cy="372" rx="140" ry="14" fill="#8C7A5B" opacity=".15"/>'
             '<ellipse cx="732" cy="378" rx="126" ry="14" fill="#8C7A5B" opacity=".15"/>')

    # —— 菜豆：肾形种子，种脐在凹侧；剥开后两片肥厚子叶夹胚轴 ——
    # 后片子叶（错开露出）
    b.append(f'<path d="M 150 150 C 210 108 316 116 352 176 C 384 230 360 310 292 336 '
             f'C 224 362 138 330 118 262 C 104 212 116 172 150 150 Z" fill="url(#sd-cot2)" '
             f'stroke="#B99A66" stroke-width="2.2"/>')
    # 前片子叶（肾形，凹侧朝右上，胚位于凹口）
    b.append(f'<path d="M 132 168 C 186 128 282 132 314 188 C 300 214 296 240 306 268 '
             f'C 330 322 276 362 204 354 C 140 347 100 300 104 240 C 107 206 116 182 132 168 Z" '
             f'fill="url(#sd-cot)" stroke="#B99A66" stroke-width="2.4"/>')
    b.append(f'<path d="M 132 184 C 180 150 258 150 292 192" fill="none" stroke="#D9BE85" stroke-width="2" opacity=".8"/>')
    # 种皮边缘（沿前片子叶外缘的一层）
    b.append(f'<path d="M 122 176 C 104 214 104 288 140 324" fill="none" stroke="#8C7A5B" stroke-width="5" stroke-linecap="round"/>')
    # 胚：胚芽（两片幼叶）— 胚轴 — 胚根（尖端朝种孔）
    b.append(f'<path d="M 316 232 C 306 262 308 292 322 318" fill="none" stroke="{AMBER}" stroke-width="10" stroke-linecap="round"/>')
    b.append(_leaf(318, 234, 44, 15, -128, '#DFF0CF', GREEN))
    b.append(_leaf(318, 234, 44, 15, -52, '#DFF0CF', GREEN))
    b.append(f'<path d="M 322 318 C 330 336 330 350 324 362 C 316 348 314 334 316 320 Z" '
             f'fill="#FDECE8" stroke="{RED}" stroke-width="1.8"/>')
    b.append(f'<ellipse cx="338" cy="206" rx="13" ry="7" fill="#E8D5A9" stroke="#8C7A5B" stroke-width="1.5" '
             f'transform="rotate(38 338 206)"/>')  # 种脐
    b.append(txt(226, 404, '菜豆种子（双子叶）', fs=17, fill=GREEN, weight=700))
    b.append(txt(226, 430, '种皮 + 胚（胚芽、胚轴、胚根、子叶 ×2）', fs=13, fill=MUT))
    b.append(txt(226, 452, '营养在两片肥厚的子叶里 · 滴碘变蓝', fs=13, fill=MUT))
    for name, x, y, tx, ty, col in [('种皮', 112, 248, 88, 150, '#8C7A5B'),
                                    ('子叶', 196, 268, 88, 330, GREEN),
                                    ('种脐', 338, 206, 404, 130, '#8C7A5B'),
                                    ('胚芽', 300, 212, 404, 214, GREEN),
                                    ('胚轴', 312, 276, 404, 278, AMBER),
                                    ('胚根', 324, 344, 404, 342, RED)]:
        b.append(_lab(x, y, tx, ty, name, col, anchor='end' if tx < 100 else 'start'))

    # —— 玉米：籽粒纵切，胚在基部一侧，盾片贴胚乳 ——
    kernel = ('M 640 128 C 700 100 792 106 830 152 C 862 226 846 320 786 362 '
              'C 724 398 648 384 618 330 C 592 276 600 172 640 128 Z')
    b.append(f'<path d="{kernel}" fill="url(#sd-endo)" stroke="#C9A24A" stroke-width="2.6"/>')
    # 角质胚乳（外层半透明）与粉质胚乳（内层不透明）
    b.append(f'<path d="M 706 116 C 772 116 822 152 838 214 C 850 282 828 340 782 366 '
             f'C 748 330 730 262 732 196 C 733 160 724 132 706 116 Z" fill="#F5E3B4" '
             f'stroke="#D9BE85" stroke-width="1.4" opacity=".9"/>')
    b.append(f'<ellipse cx="762" cy="240" rx="52" ry="96" fill="#FBF1D8" opacity=".4"/>')
    # 种皮和果皮：最外一层
    b.append(f'<path d="M 632 140 C 606 190 602 282 626 330" fill="none" stroke="#8C7A5B" stroke-width="5" stroke-linecap="round"/>')
    b.append(f'<path d="M 648 122 C 706 98 788 104 826 148" fill="none" stroke="#8C7A5B" stroke-width="3.5" stroke-linecap="round" opacity=".7"/>')
    # 胚：盾片（子叶）紧贴胚乳，胚芽鞘包胚芽朝上，胚根鞘包胚根朝下
    b.append(f'<path d="M 668 196 C 700 210 712 258 700 310 C 692 342 668 360 646 348 '
             f'C 628 316 630 240 668 196 Z" fill="url(#sd-embryo)" stroke="{GREEN}" stroke-width="2"/>')
    b.append(f'<path d="M 660 214 C 650 244 650 292 660 326" fill="none" stroke="{GREEN}" stroke-width="1.4" opacity=".6"/>')
    # 胚芽鞘 + 内幼叶
    b.append(f'<path d="M 646 252 C 634 226 636 198 650 180 C 662 200 664 228 656 252 Z" '
             f'fill="#DFF0CF" stroke="{GREEN}" stroke-width="1.8"/>')
    b.append(_leaf(650, 196, 34, 11, -104, '#CDE8DA', GREEN))
    b.append(_leaf(650, 196, 30, 10, -70, '#CDE8DA', GREEN))
    # 胚轴与胚根（胚根鞘）
    b.append(f'<path d="M 650 256 L 648 300" stroke="{AMBER}" stroke-width="8" stroke-linecap="round"/>')
    b.append(f'<path d="M 640 300 C 634 326 638 348 650 360 C 660 344 660 320 654 300 Z" '
             f'fill="#FDECE8" stroke="{RED}" stroke-width="1.8"/>')
    b.append(txt(730, 404, '玉米种子（单子叶）', fs=17, fill=AMBER, weight=700))
    b.append(txt(730, 430, '种皮和果皮 + 胚乳 + 胚（含 1 片子叶）', fs=13, fill=MUT))
    b.append(txt(730, 452, '营养在胚乳里 · 胚乳滴碘变蓝', fs=13, fill=MUT))
    for name, x, y, tx, ty, col in [('胚乳', 766, 210, 872, 150, AMBER),
                                    ('子叶（盾片）', 694, 268, 872, 232, GREEN),
                                    ('胚芽', 646, 188, 592, 140, GREEN),
                                    ('种皮和果皮', 614, 268, 592, 250, '#8C7A5B'),
                                    ('胚根', 650, 344, 592, 356, RED)]:
        b.append(_lab(x, y, tx, ty, name, col, anchor='end' if tx < 600 else 'start'))
    return svg(w, h, ''.join(b))


# ---------- 1.3 种子萌发 ----------
def _soil(cx, surf, seed):
    o = (f'<rect x="{cx - 104}" y="{surf}" width="208" height="86" fill="url(#gm-soil)"/>'
         f'<path d="M {cx - 104} {surf} q 26 -7 52 0 t 52 0 t 52 0 t 52 0" fill="none" '
         f'stroke="#A97E46" stroke-width="3"/>')
    for k in range(26):  # 土粒
        px = cx - 96 + (k * 37 + seed * 53) % 192
        py = surf + 12 + (k * 29 + seed * 17) % 66
        o += f'<circle cx="{px}" cy="{py}" r="{2 + k % 3}" fill="#B98F5A" opacity=".55"/>'
    for k in range(9):  # 小石砾与深色腐殖质斑，土层质感
        px = cx - 88 + (k * 61 + seed * 31) % 176
        py = surf + 18 + (k * 43 + seed * 13) % 56
        o += (f'<ellipse cx="{px}" cy="{py}" rx="{4 + k % 3}" ry="{2.6 + k % 2}" '
              f'fill="#8A6A42" opacity=".5"/>')
    o += (f'<rect x="{cx - 104}" y="{surf}" width="208" height="10" fill="#6E5230" opacity=".28"/>')
    return o


def _root(cx, surf, depth, spread=44):
    o = (f'<path d="M {cx} {surf} C {cx - 4} {surf + depth * .45} {cx + 3} {surf + depth * .75} '
         f'{cx - 2} {surf + depth}" fill="none" stroke="#E8D5A9" stroke-width="5" stroke-linecap="round"/>')
    for k, t in enumerate((.3, .52, .74)):
        yy = surf + depth * t
        for sgn in (-1, 1):
            o += (f'<path d="M {cx} {yy:.0f} q {spread * sgn * .6:.0f} {depth * .14:.0f} '
                  f'{spread * sgn} {depth * .34:.0f}" fill="none" stroke="#D9BE85" '
                  f'stroke-width="2.6" stroke-linecap="round"/>')
            for j in range(3):  # 根毛
                hx = cx + spread * sgn * (.35 + j * .22)
                hy = yy + depth * (.08 + j * .09)
                o += f'<path d="M {hx:.0f} {hy:.0f} q {7 * sgn} 3 {9 * sgn} 9" fill="none" stroke="#E8D5A9" stroke-width="1.3"/>'
    return o


def _bean_seed(cx, cy, rx, ry, ang=0):
    return (f'<g transform="rotate({ang} {cx} {cy})">'
            f'<path d="M {cx - rx} {cy} C {cx - rx} {cy - ry} {cx + rx * .4} {cy - ry * 1.15} '
            f'{cx + rx} {cy - ry * .35} C {cx + rx * .84} {cy - ry * .05} {cx + rx * .84} {cy + ry * .2} '
            f'{cx + rx} {cy + ry * .5} C {cx + rx * .5} {cy + ry * 1.1} {cx - rx} {cy + ry} {cx - rx} {cy} Z" '
            f'fill="url(#gm-seed)" stroke="#A97E46" stroke-width="2.2"/>'
            f'<ellipse cx="{cx + rx * .72}" cy="{cy + ry * .08}" rx="{rx * .26}" ry="{ry * .2}" '
            f'fill="#E8D5A9" stroke="#8C7A5B" stroke-width="1.3"/></g>')


def fig_germinate(w=1000, h=478):
    b = [_defs(GREEN, BLUE, AMBER, RED, GRAY, grads=[
        _grad('gm-soil', [(0, '#D9BE8F', 1), (1, '#A97E46', 1)]),
        _grad('gm-seed', [(0, '#FBEFD2', 1), (1, '#E4C98F', 1)], radial=True),
        _grad('gm-leaf', [(0, '#BFE3B0', 1), (1, '#6FA85C', 1)]),
    ])]
    stages = [('① 吸水膨胀', '种皮变软，体积增大'),
              ('② 胚根先出', '突破种皮，向下生长'),
              ('③ 胚轴伸长', '下胚轴拱起，子叶出土'),
              ('④ 幼苗', '真叶展开，自己光合作用')]
    b.append(_FBIO_STYLE)
    surf = 196
    for i in range(4):
        cx = 132 + i * 246
        b.append(f'<rect x="{cx - 109}" y="19" width="218" height="278" rx="14" fill="#22323B" opacity=".07"/>')
        b.append(f'<rect x="{cx - 112}" y="14" width="224" height="282" rx="14" fill="#FCFEFB" stroke="{LINE}" stroke-width="1.4"/>')
        b.append(f'<rect class="fbio-gm-card" style="animation-delay:{i * 2}s" x="{cx - 112}" y="14" '
                 f'width="224" height="282" rx="14" fill="none" stroke="{GREEN}" stroke-width="3" opacity="0"/>')
        b.append(f'<g class="fbio-gm-lab" style="animation-delay:{i * 2}s">'
                 + txt(cx, 44, stages[i][0], fs=16.5, fill=GREEN, weight=700)
                 + txt(cx, 66, stages[i][1], fs=13, fill=MUT) + '</g>')
        b.append(f'<clipPath id="gm-c{i}"><rect x="{cx - 104}" y="76" width="208" height="212" rx="10"/></clipPath>')
        scene = [f'<rect x="{cx - 104}" y="76" width="208" height="120" fill="#F2F8FC"/>',
                 _soil(cx, surf, i + 1)]
        if i == 0:  # 埋在土中吸水，周围水滴
            scene.append('<g class="fbio-gm-swell">' + _bean_seed(cx, surf + 36, 40, 30, -14) + '</g>')
            for dk, (dx, dy) in enumerate(((-62, -6), (58, 2), (-40, 52), (66, 46), (0, -22))):
                scene.append(f'<path class="fbio-gm-drop" style="animation-delay:{dk * .35}s" '
                             f'd="M {cx + dx} {surf + dy} q 7 11 0 16 q -7 -5 0 -16 Z" '
                             f'fill="#BFDDF2" stroke="{BLUE}" stroke-width="1.3"/>')
        elif i == 1:  # 胚根带根冠伸出，根毛出现
            scene.append(_bean_seed(cx - 6, surf + 14, 38, 28, -18))
            scene.append('<g class="fbio-gm-root">')  # 胚根向下生长
            scene.append(f'<path d="M {cx + 22} {surf + 30} C {cx + 30} {surf + 52} {cx + 24} {surf + 70} {cx + 14} {surf + 82}" '
                         f'fill="none" stroke="#F3E7CF" stroke-width="7" stroke-linecap="round"/>')
            scene.append(f'<path d="M {cx + 8} {surf + 74} q 6 12 12 0 q -6 -5 -12 0 Z" fill="#D9BE85"/>')
            for k in range(6):
                yy = surf + 40 + k * 7
                scene.append(f'<path d="M {cx + 26 - k} {yy} q 12 2 16 10 M {cx + 24 - k} {yy} q -12 3 -15 11" '
                             f'fill="none" stroke="#E8D5A9" stroke-width="1.4"/>')
            scene.append('</g>')
        elif i == 2:  # 下胚轴弯钩把子叶带出土（菜豆上胚轴出土型）
            scene.append(_root(cx - 26, surf, 78, 38))
            scene.append('<g class="fbio-gm-shoot">')  # 下胚轴伸长、子叶出土
            scene.append(f'<path d="M {cx - 26} {surf} C {cx - 28} {surf - 44} {cx - 16} {surf - 72} {cx + 8} {surf - 78} '
                         f'C {cx + 30} {surf - 82} {cx + 40} {surf - 66} {cx + 34} {surf - 50}" fill="none" '
                         f'stroke="#8FBE6E" stroke-width="8" stroke-linecap="round"/>')
            scene.append(_bean_seed(cx + 30, surf - 38, 30, 23, 24))
            scene.append(_leaf(cx + 18, surf - 72, 40, 14, -122, 'url(#gm-leaf)', GREEN))
            scene.append(_leaf(cx + 22, surf - 74, 36, 13, -48, 'url(#gm-leaf)', GREEN))
            scene.append('</g>')
        else:  # 幼苗：茎直立，三出复叶，子叶皱缩，主根+侧根
            scene.append('<g class="fbio-gm-root" style="animation-delay:.4s">'
                         + _root(cx, surf, 84, 48) + '</g>')
            scene.append('<g class="fbio-gm-seedling">')  # 幼苗向上生长
            scene.append(f'<path d="M {cx} {surf} C {cx - 3} {surf - 40} {cx + 2} {surf - 78} {cx} {surf - 104}" '
                         f'fill="none" stroke="{GREEN}" stroke-width="6" stroke-linecap="round"/>')
            scene.append(_bean_seed(cx - 16, surf - 34, 17, 12, 30))
            scene.append(_bean_seed(cx + 16, surf - 30, 17, 12, -30))
            for yy, ang, ln in ((-104, -96, 46), (-88, -152, 52), (-84, -28, 52), (-62, -168, 44), (-58, -12, 44)):
                scene.append(_leaf(cx, surf + yy, ln, 17, ang, 'url(#gm-leaf)', GREEN))
            scene.append('</g>')
        b.append(f'<g clip-path="url(#gm-c{i})">' + ''.join(scene) + '</g>')
        if i < 3:
            b.append(f'<g class="fbio-gm-arrow" style="animation-delay:{i * .25}s">'
                     + arrow(cx + 116, 156, cx + 136, 156, color=GRAY, w=3) + '</g>')

    # 底部对照实验
    b.append(f'<rect x="20" y="312" width="960" height="150" rx="14" fill="#F7FAFC" stroke="{LINE}" stroke-width="1.4"/>')
    b.append(txt(40, 340, '对照实验：每次只改变一个条件，其余条件相同', fs=14.5, fill=INK, anchor='start', weight=700))
    groups = [('甲', '有水 · 空气充足 · 20 ℃', '萌发', True),
              ('乙', '无水（干燥）', '不萌发', False),
              ('丙', '水淹没种子（缺氧）', '不萌发', False),
              ('丁', '有水 · 空气充足 · 0 ℃', '不萌发', False)]
    for i, (tag, cond, res, ok) in enumerate(groups):
        gx = 40 + i * 238
        b.append(f'<rect x="{gx}" y="354" width="222" height="92" rx="10" fill="#FFFFFF" '
                 f'stroke="{"#9CC8AC" if ok else "#DDE6EB"}" stroke-width="1.4"/>')
        b.append(f'<circle cx="{gx + 22}" cy="378" r="12" fill="{"#DCEFE2" if ok else "#EDF1F4"}"/>')
        b.append(txt(gx + 22, 383, tag, fs=13.5, fill=GREEN if ok else MUT, weight=700))
        b.append(txt(gx + 42, 383, cond, fs=13, fill=INK, anchor='start'))
        # 小图：培养皿 + 种子状态
        px, py = gx + 52, 420
        b.append(f'<path d="M {px - 34} {py} L {px + 34} {py} L {px + 27} {py + 14} L {px - 27} {py + 14} Z" '
                 f'fill="#EAF3F8" stroke="{BLUE}" stroke-width="1.4"/>')
        if i == 2:
            b.append(f'<rect x="{px - 32}" y="{py - 14}" width="64" height="14" fill="#BFDDF2" opacity=".85"/>')
        if ok:
            b.append('<g class="fbio-gm-sprout">')
            b.append(f'<path d="M {px} {py} q -2 -16 4 -24" fill="none" stroke="{GREEN}" stroke-width="3.4" stroke-linecap="round"/>')
            b.append(_leaf(px + 4, py - 24, 24, 9, -55, 'url(#gm-leaf)', GREEN))
            b.append(_leaf(px + 4, py - 24, 22, 8, -125, 'url(#gm-leaf)', GREEN))
            b.append('</g>')
        else:
            b.append(_bean_seed(px, py - 4, 17, 12, -12))
            if i == 3:  # 雪花（线条绘制，不依赖字体字形）
                b.append('<g class="fbio-gm-snow">')
                for a in (0, 60, 120):
                    dx, dy = 9 * math.cos(math.radians(a)), 9 * math.sin(math.radians(a))
                    b.append(f'<path d="M {px + 30 - dx:.0f} {py - 16 - dy:.0f} L {px + 30 + dx:.0f} {py - 16 + dy:.0f}" '
                             f'stroke="{BLUE}" stroke-width="2" stroke-linecap="round"/>')
                b.append('</g>')
        b.append(txt(gx + 150, 428, res, fs=16, fill=GREEN if ok else RED, weight=700))
    return svg(w, h, ''.join(b))


# ---------- 1.3 芽的发育 ----------
def _bud_shape(cx, cy, ln, wd, ang, fill, stroke):
    """芽：多层芽鳞包裹的锥形，ang 为芽尖方向。"""
    o = [f'<g transform="translate({cx} {cy}) rotate({ang})">']
    o.append(f'<path d="M 0 0 C {ln * .3} {-wd} {ln * .8} {-wd * .55} {ln} 0 '
             f'C {ln * .8} {wd * .55} {ln * .3} {wd} 0 0 Z" fill="{fill}" stroke="{stroke}" stroke-width="1.8"/>')
    for t in (.3, .52, .74):
        o.append(f'<path d="M {ln * t} {-wd * (1 - t * .55):.0f} Q {ln * (t + .14)} 0 '
                 f'{ln * t} {wd * (1 - t * .55):.0f}" fill="none" stroke="{stroke}" '
                 f'stroke-width="1.3" opacity=".65"/>')
    o.append('</g>')
    return ''.join(o)


def _twig_tree(cx, base, top, pinched):
    tip = top + 18 if pinched else top
    o = [f'<path d="M {cx - 7} {base} C {cx - 5} {(base + tip) / 2} {cx - 3} {tip + 22} {cx - 2} {tip} '
         f'L {cx + 2} {tip} C {cx + 3} {tip + 22} {cx + 5} {(base + tip) / 2} {cx + 7} {base} Z" '
         f'fill="#A98A68" stroke="#7A5F42" stroke-width="1.6"/>']
    branches = ([(-52, 66), (54, 84), (-44, 118), (42, 140)] if pinched
                else [(-40, 92), (38, 116), (-30, 150), (26, 178)])
    for dx, up in branches:
        yy = base - up
        o.append(f'<path d="M {cx} {yy} Q {cx + dx * .6} {yy - 22} {cx + dx} {yy - 44}" fill="none" '
                 f'stroke="#7A5F42" stroke-width="4.4" stroke-linecap="round"/>')
        for k, ang in enumerate((-150, -95, -38)):
            o.append(_leaf(cx + dx, yy - 44, 34, 13, ang + (12 if dx > 0 else -12),
                           'url(#bd-leaf)', GREEN))
        if pinched:  # 结果部位降低：果实挂在侧枝上
            o.append(f'<circle cx="{cx + dx * .82:.0f}" cy="{yy - 18}" r="7" fill="#E88A90" stroke="{RED}" stroke-width="1.3"/>')
    if pinched:
        o.append(f'<path d="M {cx - 11} {top - 2} L {cx + 11} {top - 2}" stroke="{RED}" stroke-width="3.4" stroke-dasharray="5 4"/>')
        o.append(txt(cx, top - 14, '摘除', fs=13, fill=RED, weight=700))
    else:
        o.append(_bud_shape(cx, top + 4, 30, 11, -90, '#CDE8DA', GREEN))
        for k, ang in enumerate((-158, -108, -58, -18)):
            o.append(_leaf(cx, top + 22, 36, 14, ang, 'url(#bd-leaf)', GREEN))
    o.append(f'<path d="M {cx - 56} {base + 4} q 56 -10 112 0" fill="none" stroke="#C9A24A" stroke-width="3"/>')
    return ''.join(o)


def fig_bud(w=980, h=430):
    b = [_defs(GREEN, AMBER, RED, '#C4667E', grads=[
        _grad('bd-bark', [(0, '#C4A87E', 1), (1, '#8C6F4C', 1)], x2=1, y2=0),
        _grad('bd-leaf', [(0, '#BFE3B0', 1), (1, '#6FA85C', 1)]),
        _grad('bd-flower', [(0, '#FBDCE4', 1), (1, '#E79AB0', 1)], radial=True),
    ])]
    b.append(_FBIO_STYLE)
    # 左：真实枝条 —— 主茎、侧枝、叶与叶腋
    b.append(f'<path d="M 228 398 C 222 316 230 206 224 104 L 240 104 C 244 206 240 316 246 398 Z" '
             f'fill="url(#bd-bark)" stroke="#7A5F42" stroke-width="1.6"/>')
    for yy in (150, 210, 272, 336):  # 皮孔与叶痕
        b.append(f'<path d="M 228 {yy} q 8 4 16 0" fill="none" stroke="#7A5F42" stroke-width="1.6" opacity=".6"/>')
    b.append(f'<path d="M 236 222 C 282 208 316 186 338 152 L 350 162 C 326 200 288 226 240 238 Z" '
             f'fill="url(#bd-bark)" stroke="#7A5F42" stroke-width="1.4"/>')
    b.append(f'<path d="M 232 308 C 196 298 168 280 150 252 L 162 242 C 182 266 206 282 234 290 Z" '
             f'fill="url(#bd-bark)" stroke="#7A5F42" stroke-width="1.4"/>')
    # 叶：叶柄 + 叶片，侧芽位于叶腋
    b.append(f'<path d="M 338 158 q 22 -8 38 -4" fill="none" stroke="{GREEN}" stroke-width="3.4" stroke-linecap="round"/>')
    b.append(_leaf(376, 152, 78, 30, -24, 'url(#bd-leaf)', GREEN))
    b.append(f'<path d="M 234 262 q -30 -4 -48 -18" fill="none" stroke="{GREEN}" stroke-width="3.4" stroke-linecap="round"/>')
    b.append(_leaf(186, 244, 72, 28, 196, 'url(#bd-leaf)', GREEN))
    # 顶芽（枝芽）、侧芽（叶腋）、花芽（圆胖、粉色芽鳞）
    b.append('<g class="fbio-bd-bud">' + _bud_shape(232, 106, 56, 19, -90, '#CDE8DA', GREEN) + '</g>')
    b.append('<g class="fbio-bd-side" style="animation-delay:.5s">' + _bud_shape(342, 160, 38, 14, -52, '#CDE8DA', GREEN) + '</g>')
    b.append('<g class="fbio-bd-side-l" style="animation-delay:1s">' + _bud_shape(228, 258, 30, 12, -128, '#DFF0CF', GREEN) + '</g>')
    b.append('<g class="fbio-bd-flower">' + _bud_shape(152, 250, 46, 24, 168, 'url(#bd-flower)', '#C4667E') + '</g>')
    # 生长素自顶芽沿茎向下运输（抑制侧芽，形成顶端优势）
    for k in range(4):
        for rr, dl, op in ((2.8, .14, .4), (1.9, .28, .22)):
            b.append(f'<circle class="fbio-bd-auxin-t" style="animation-delay:{k * .95 + dl}s" '
                     f'cx="235" cy="114" r="{rr}" fill="{AMBER}" opacity="0"/>')
        b.append(f'<circle class="fbio-bd-auxin" style="animation-delay:{k * .95}s" cx="235" cy="114" '
                 f'r="4.2" fill="{AMBER}" stroke="#FFFFFF" stroke-width="1.2" opacity="0"/>')
    b.append(_lab(232, 62, 306, 52, '顶芽（枝芽）', GREEN, '发育使主茎长高'))
    b.append(_lab(356, 132, 404, 102, '侧芽', GREEN, '叶腋 → 侧枝'))
    b.append(_lab(208, 234, 96, 196, '侧芽', GREEN, None, anchor='end'))
    b.append(_lab(116, 262, 96, 316, '花芽', '#C4667E', '圆胖，发育成花', anchor='end'))

    b.append(box(512, 36, 218, 340, '保留顶芽', color=GREEN, fill='#FBFEFB', stroke_w=1.3, fs=16))
    b.append(box(746, 36, 218, 340, '摘除顶芽（摘心）', color=AMBER, fill='#FFFDF6', stroke_w=1.3, fs=16))
    b.append('<g class="fbio-bd-tree">' + _twig_tree(621, 330, 104, pinched=False) + '</g>')
    b.append('<g class="fbio-bd-tree2">' + _twig_tree(855, 330, 150, pinched=True) + '</g>')
    b.append(txt(621, 360, '顶芽旺盛，侧芽受抑制', fs=13.5, fill=MUT))
    b.append(txt(855, 360, '侧枝多发，结果部位降低', fs=13.5, fill=MUT))
    b.append(txt(490, 416, '顶端优势：顶芽优先生长、侧芽受抑制；棉花打顶、果树修剪都在利用它', fs=13.5, fill=FAINT))
    return svg(w, h, ''.join(b))


# ---------- 1.4 单细胞动植物 ----------
def fig_protist(w=1000, h=506):
    b = [_defs(GREEN, BLUE, AMBER, PURPLE, '#C4667E', TEAL, grads=[
        _grad('pr-para', [(0, '#F0FAF8', 1), (1, '#CDE9E2', 1)], radial=True),
        _grad('pr-chlamy', [(0, '#F2FAEC', 1), (1, '#D8EFC8', 1)], radial=True),
        _grad('pr-chloro', [(0, '#A8D68F', 1), (1, '#5F9E4E', 1)]),
    ])]
    # —— 草履虫：前端钝圆、后端稍尖的草鞋形，口沟在腹面斜行 ——
    pcx, pcy = 262, 218
    body = (f'M {pcx - 148} {pcy - 18} C {pcx - 150} {pcy - 84} {pcx - 70} {pcy - 104} {pcx + 6} {pcy - 96} '
            f'C {pcx + 96} {pcy - 86} {pcx + 158} {pcy - 44} {pcx + 150} {pcy + 2} '
            f'C {pcx + 140} {pcy + 52} {pcx + 62} {pcy + 88} {pcx - 18} {pcy + 86} '
            f'C {pcx - 96} {pcy + 84} {pcx - 146} {pcy + 44} {pcx - 148} {pcy - 18} Z')
    b.append(f'<ellipse cx="{pcx + 4}" cy="{pcy + 112}" rx="146" ry="13" fill="{TEAL}" opacity=".12"/>')
    b.append(f'<path d="{body}" fill="url(#pr-para)" stroke="{TEAL}" stroke-width="2.6"/>')
    # 纤毛：沿体表均匀密布，朝后倾斜
    for k in range(64):
        a = math.radians(k * 360 / 64)
        ex, ey = pcx + 152 * math.cos(a), pcy + 94 * math.sin(a)
        if ey > pcy + 60 and pcx - 60 < ex < pcx + 40:
            continue  # 口沟一侧略稀
        tx = ex + 11 * math.cos(a) + 4
        ty = ey + 11 * math.sin(a)
        b.append(f'<path d="M {ex:.0f} {ey:.0f} q {(tx - ex) * .6:.0f} {(ty - ey) * .6 - 2:.0f} '
                 f'{tx - ex:.0f} {ty - ey:.0f}" fill="none" stroke="{TEAL}" stroke-width="1.4" opacity=".6"/>')
    # 表膜纵纹
    for t in (-58, -34, -10, 16, 42, 66):
        b.append(f'<path d="M {pcx - 138} {pcy + t * .72:.0f} Q {pcx} {pcy + t} {pcx + 140} {pcy + t * .6:.0f}" '
                 f'fill="none" stroke="{TEAL}" stroke-width="1.1" opacity=".28"/>')
    # 口沟 → 胞口 → 胞咽
    b.append(f'<path d="M {pcx - 104} {pcy + 40} C {pcx - 60} {pcy + 26} {pcx - 22} {pcy + 16} {pcx + 14} {pcy + 14} '
             f'C {pcx - 18} {pcy + 30} {pcx - 54} {pcy + 48} {pcx - 92} {pcy + 62} '
             f'C {pcx - 104} {pcy + 56} {pcx - 108} {pcy + 48} {pcx - 104} {pcy + 40} Z" '
             f'fill="#D8EEE9" stroke="{TEAL}" stroke-width="1.7"/>')
    for k in range(7):  # 口沟内纤毛
        gx = pcx - 88 + k * 15
        b.append(f'<path d="M {gx} {pcy + 52 - k * 5} q 3 -9 8 -12" fill="none" stroke="{TEAL}" stroke-width="1.3" opacity=".7"/>')
    b.append(f'<circle cx="{pcx + 14}" cy="{pcy + 20}" r="9" fill="#BFE3DA" stroke="{TEAL}" stroke-width="1.5"/>')
    # 大核（肾形）与小核
    b.append(f'<path d="M {pcx - 48} {pcy - 36} C {pcx - 16} {pcy - 54} {pcx + 22} {pcy - 40} {pcx + 20} {pcy - 14} '
             f'C {pcx + 18} {pcy + 8} {pcx - 12} {pcy + 14} {pcx - 36} {pcy + 2} '
             f'C {pcx - 28} {pcy - 6} {pcx - 28} {pcy - 16} {pcx - 38} {pcy - 24} '
             f'C {pcx - 46} {pcy - 30} {pcx - 54} {pcy - 30} {pcx - 48} {pcy - 36} Z" '
             f'fill="#D9D0F2" stroke="{PURPLE}" stroke-width="1.8"/>')
    b.append(f'<circle cx="{pcx + 30}" cy="{pcy - 26}" r="10" fill="#EFEAF9" stroke="{PURPLE}" stroke-width="1.6"/>')
    b.append(f'<circle cx="{pcx + 30}" cy="{pcy - 26}" r="3.4" fill="{PURPLE}"/>')
    # 伸缩泡：前后各一，星芒状收集管
    for vx, vy in ((pcx - 104, pcy - 52), (pcx + 104, pcy + 44)):
        for k in range(6):
            a = math.radians(k * 60 + 18)
            b.append(f'<path d="M {vx} {vy} L {vx + 26 * math.cos(a):.0f} {vy + 26 * math.sin(a):.0f}" '
                     f'stroke="{BLUE}" stroke-width="3.4" stroke-linecap="round" opacity=".55"/>')
        b.append(f'<circle cx="{vx}" cy="{vy}" r="13" fill="#FFFFFF" stroke="{BLUE}" stroke-width="1.8"/>')
        b.append(f'<circle cx="{vx}" cy="{vy}" r="5" fill="#DCEBF7"/>')
    # 食物泡：沿胞质环流路径大小不一，内含食物颗粒
    for dx, dy, r in ((58, -52, 17), (96, -14, 14), (66, 30, 12), (-2, 56, 15), (-72, -6, 12)):
        b.append(f'<circle cx="{pcx + dx}" cy="{pcy + dy}" r="{r}" fill="#FDF3DF" stroke="{AMBER}" stroke-width="1.6"/>')
        for gx, gy in ((-5, -3), (4, 2), (-1, 6)):
            b.append(f'<circle cx="{pcx + dx + gx}" cy="{pcy + dy + gy}" r="2.6" fill="{AMBER}" opacity=".75"/>')
    b.append(_lab(pcx - 150, pcy - 40, 96, 104, '纤毛', TEAL, '摆动旋转前进', anchor='end'))
    b.append(_lab(pcx - 104, pcy - 52, 96, 168, '伸缩泡', BLUE, '排多余水分', anchor='end'))
    b.append(_lab(pcx - 20, pcy - 22, 422, 92, '大核', PURPLE, '控制代谢'))
    b.append(_lab(pcx + 30, pcy - 26, 422, 148, '小核', PURPLE, '与生殖有关'))
    b.append(_lab(pcx + 58, pcy - 52, 422, 204, '食物泡', AMBER, '消化食物'))
    b.append(_lab(pcx - 62, pcy + 44, 120, 356, '口沟', AMBER, '食物由此进入'))
    b.append(txt(pcx, 424, '草履虫（单细胞动物）', fs=17, fill=TEAL, weight=700))
    b.append(txt(pcx, 450, '一个细胞完成运动、摄食、呼吸、排泄、生殖', fs=13, fill=MUT))

    # —— 衣藻：前端两根鞭毛，杯状叶绿体占后大半，眼点在前端侧 ——
    ccx, ccy = 742, 232
    for sgn in (-1, 1):  # 鞭毛（前端，等长）
        b.append(f'<path d="M {ccx + 8 * sgn} {ccy - 108} C {ccx + 44 * sgn} {ccy - 150} '
                 f'{ccx + 84 * sgn} {ccy - 158} {ccx + 118 * sgn} {ccy - 140}" fill="none" '
                 f'stroke="{GREEN}" stroke-width="3.2" stroke-linecap="round"/>')
    b.append(f'<path d="M {ccx} {ccy - 112} C {ccx + 62} {ccy - 104} {ccx + 88} {ccy - 52} {ccx + 84} {ccy + 14} '
             f'C {ccx + 80} {ccy + 82} {ccx + 44} {ccy + 116} {ccx} {ccy + 116} '
             f'C {ccx - 44} {ccy + 116} {ccx - 80} {ccy + 82} {ccx - 84} {ccy + 14} '
             f'C {ccx - 88} {ccy - 52} {ccx - 62} {ccy - 104} {ccx} {ccy - 112} Z" '
             f'fill="url(#pr-chlamy)" stroke="{GREEN}" stroke-width="2.6"/>')
    b.append(f'<path d="M {ccx - 10} {ccy - 112} q 10 -10 20 0" fill="none" stroke="{GREEN}" stroke-width="2.4"/>')  # 前端乳突
    # 杯状叶绿体：厚壁杯形，开口朝前端，底部含蛋白核
    b.append(f'<path d="M {ccx - 66} {ccy - 46} C {ccx - 70} {ccy + 34} {ccx - 40} {ccy + 96} {ccx} {ccy + 100} '
             f'C {ccx + 40} {ccy + 96} {ccx + 70} {ccy + 34} {ccx + 66} {ccy - 46} '
             f'C {ccx + 46} {ccy - 2} {ccx + 36} {ccy + 26} {ccx} {ccy + 34} '
             f'C {ccx - 36} {ccy + 26} {ccx - 46} {ccy - 2} {ccx - 66} {ccy - 46} Z" '
             f'fill="url(#pr-chloro)" stroke="#4E7D3A" stroke-width="1.8" opacity=".92"/>')
    for t in (.25, .5, .75):  # 叶绿体片层纹
        b.append(f'<path d="M {ccx - 62 + 20 * t:.0f} {ccy - 20 + 70 * t:.0f} Q {ccx} {ccy + 34 + 58 * t:.0f} '
                 f'{ccx + 62 - 20 * t:.0f} {ccy - 20 + 70 * t:.0f}" fill="none" stroke="#3E6B2E" '
                 f'stroke-width="1.2" opacity=".45"/>')
    b.append(f'<circle cx="{ccx}" cy="{ccy + 78}" r="15" fill="#EAF6E3" stroke="#4E7D3A" stroke-width="1.6"/>')
    b.append(f'<circle cx="{ccx}" cy="{ccy + 78}" r="6" fill="#BFDCA0"/>')  # 蛋白核
    # 细胞核（杯口中央）、伸缩泡（鞭毛基部）、眼点（前端侧、叶绿体内）
    b.append(f'<circle cx="{ccx}" cy="{ccy - 22}" r="21" fill="#EFEAF9" stroke="{PURPLE}" stroke-width="1.8"/>')
    b.append(f'<circle cx="{ccx}" cy="{ccy - 22}" r="7" fill="{PURPLE}"/>')
    for sgn in (-1, 1):
        b.append(f'<circle cx="{ccx + 24 * sgn}" cy="{ccy - 88}" r="7.5" fill="#FFFFFF" stroke="{BLUE}" stroke-width="1.6"/>')
    b.append(f'<ellipse cx="{ccx - 52}" cy="{ccy - 58}" rx="13" ry="8" fill="#E86A4E" stroke="#C23B22" '
             f'stroke-width="1.6" transform="rotate(-32 {ccx - 52} {ccy - 58})"/>')
    b.append(_lab(ccx + 92, ccy - 148, 876, 66, '鞭毛', GREEN, '两根，划水游动'))
    b.append(_lab(ccx - 52, ccy - 58, 640, 118, '眼点', '#C23B22', '感光', anchor='end'))
    b.append(_lab(ccx, ccy - 22, 876, 176, '细胞核', PURPLE))
    b.append(_lab(ccx + 58, ccy + 52, 876, 252, '叶绿体', '#4E7D3A', '杯状，光合作用'))
    b.append(_lab(ccx - 80, ccy + 62, 640, 330, '细胞壁', MUT, '与草履虫的区别', anchor='end'))
    b.append(txt(ccx, 424, '衣藻（单细胞植物）', fs=17, fill=GREEN, weight=700))
    b.append(txt(ccx, 450, '有细胞壁和叶绿体，能光合作用，靠鞭毛游动', fs=13, fill=MUT))
    b.append(txt(500, 486, '单细胞生物：一个细胞就能完成全部生命活动', fs=13.5, fill=FAINT))
    return svg(w, h, ''.join(b))
