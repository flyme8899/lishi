# -*- coding: utf-8 -*-
"""第四章图解（以真实地球/地貌/植物结构为参照的原创 SVG）。

比例说明：地球剖面按真实半径比绘制——地核半径约 3480 km（≈55% 地球半径）、
内核约 1220 km（≈19%）；地壳（大陆 30~40 km、海洋数 km）与岩石圈在真比例下
不足 1 px，故放大绘制并在图内注明。茎横切按木本双子叶茎的真实层次绘制。
所有文字 ≥13。
"""
import math

from figbase import (AMBER, BLUE, GREEN, GRAY, INK, LINE, PAPER, PURPLE, RED, SOFT, TEAL,
                     arrow, box, defs, multi, sp, svg, txt)

MUT = '#5A6E78'      # 次要文字（对比度足够）
EARTHY = '#8C7A5B'

_FEARTH_STYLE = """<style>
/* 动效语言同 figs_bio：easeOut 到达 / smooth 生长 / spring 弹跳 / gravity 下落；
   循环含停顿，粒子带辉光拖尾，阶段标签与过程同步高亮。 */
.fearth-lf-fold{transform-box:fill-box;transform-origin:center;animation:fearth-lf-fold 4.2s cubic-bezier(.45,.05,.2,1) infinite}
@keyframes fearth-lf-fold{0%,18%{transform:scaleX(1.015)}52%,72%{transform:scaleX(.952)}100%{transform:scaleX(1.015)}}
.fearth-lf-push-l{animation:fearth-lf-push-l 4.2s cubic-bezier(.22,1,.36,1) infinite}
@keyframes fearth-lf-push-l{0%,18%{transform:translateX(-5px);opacity:.55}52%,72%{transform:translateX(6px);opacity:1}100%{transform:translateX(-5px);opacity:.55}}
.fearth-lf-push-r{animation:fearth-lf-push-r 4.2s cubic-bezier(.22,1,.36,1) infinite}
@keyframes fearth-lf-push-r{0%,18%{transform:translateX(5px);opacity:.55}52%,72%{transform:translateX(-6px);opacity:1}100%{transform:translateX(5px);opacity:.55}}
.fearth-lf-up{animation:fearth-lf-up 4.6s cubic-bezier(.45,.05,.2,1) infinite}
@keyframes fearth-lf-up{0%,24%{transform:translateY(3px)}44%{transform:translateY(-6px)}52%,76%{transform:translateY(-5px)}100%{transform:translateY(3px)}}
.fearth-lf-down{animation:fearth-lf-down 4.6s cubic-bezier(.45,.05,.2,1) infinite}
@keyframes fearth-lf-down{0%,24%{transform:translateY(-3px)}44%{transform:translateY(6px)}52%,76%{transform:translateY(5px)}100%{transform:translateY(-3px)}}
.fearth-lf-rock{transform-box:fill-box;transform-origin:50% 100%;animation:fearth-lf-rock 3.4s cubic-bezier(.45,.05,.2,1) infinite alternate}
@keyframes fearth-lf-rock{0%{transform:rotate(-.85deg)}40%{transform:rotate(.15deg)}72%{transform:rotate(.6deg)}100%{transform:rotate(.85deg)}}
.fearth-lf-debris{animation:fearth-lf-debris 2.1s cubic-bezier(.5,0,.8,.4) infinite}
@keyframes fearth-lf-debris{0%{transform:translateY(-13px);opacity:0}26%{opacity:1}68%{transform:translateY(1px);opacity:1}80%{transform:translateY(-2.4px)}90%,100%{transform:translateY(0);opacity:.85}}
.fearth-lf-river{stroke-dasharray:3 11;filter:drop-shadow(0 0 2.5px rgba(42,107,168,.75));animation:fearth-dash .95s linear infinite}
@keyframes fearth-dash{to{stroke-dashoffset:-56}}
.fearth-lf-delta{transform-box:fill-box;transform-origin:0 50%;animation:fearth-lf-delta 4s cubic-bezier(.45,.05,.2,1) infinite}
@keyframes fearth-lf-delta{0%,16%{transform:scaleX(.8);opacity:.65}56%,80%{transform:scaleX(1.07);opacity:1}100%{transform:scaleX(.8);opacity:.65}}
.fearth-lf-wind{stroke-dasharray:7 7;filter:drop-shadow(0 0 2px rgba(185,169,138,.8));animation:fearth-dash 1.15s linear infinite}
.fearth-lf-sand{filter:drop-shadow(0 0 2.5px rgba(201,162,74,.85));animation:fearth-lf-sand 2.6s cubic-bezier(.45,.05,.35,1) infinite}
@keyframes fearth-lf-sand{0%{transform:translate(0,0);opacity:0}18%{opacity:1}46%{transform:translate(15px,-5px)}76%{transform:translate(27px,2px);opacity:.95}100%{transform:translate(34px,8px);opacity:0}}
.fearth-wx-sun{transform-box:view-box;animation:fearth-spin 30s linear infinite}
@keyframes fearth-spin{to{transform:rotate(360deg)}}
.fearth-wx-rain{filter:drop-shadow(0 0 2.5px rgba(42,107,168,.6));animation:fearth-wx-rain 1.8s cubic-bezier(.5,0,.8,.4) infinite}
@keyframes fearth-wx-rain{0%{transform:translateY(-10px) scaleY(.9);opacity:0}24%{opacity:1}78%{transform:translateY(62px) scaleY(1.12);opacity:.95}92%{transform:translateY(74px) scaleY(.78);opacity:.45}100%{transform:translateY(76px) scaleY(.65);opacity:0}}
.fearth-wx-card{opacity:0;transform-box:fill-box;transform-origin:center;filter:drop-shadow(0 3px 7px rgba(185,114,19,.4));animation:fearth-wx-card 8s cubic-bezier(.22,1,.36,1) infinite}
@keyframes fearth-wx-card{0%{opacity:0;transform:scale(.992)}5%{opacity:.92;transform:scale(1.005)}9%,20%{opacity:.92;transform:scale(1)}27%,100%{opacity:0;transform:scale(.996)}}
.fearth-wx-lab{transform-box:fill-box;transform-origin:center;animation:fearth-wx-lab 8s cubic-bezier(.22,1,.36,1) infinite}
@keyframes fearth-wx-lab{0%,100%{opacity:.55}5%,20%{opacity:1}29%{opacity:.55}}
.fearth-wx-crack{stroke-dasharray:6 7;filter:drop-shadow(0 0 2px rgba(107,83,39,.7));animation:fearth-dash 1.3s linear infinite}
.fearth-wx-blocks{transform-box:fill-box;transform-origin:50% 100%;animation:fearth-wx-blocks 3.6s cubic-bezier(.45,.05,.2,1) infinite}
@keyframes fearth-wx-blocks{0%,22%{transform:translateY(0) rotate(-.4deg)}54%{transform:translateY(3.6px) rotate(.45deg)}64%{transform:translateY(2.6px) rotate(.3deg)}78%,100%{transform:translateY(3px) rotate(.4deg)}}
.fearth-wx-shoot{transform-box:fill-box;transform-origin:50% 100%;animation:fearth-sway 3.6s cubic-bezier(.45,.05,.2,1) infinite alternate}
@keyframes fearth-sway{0%{transform:rotate(-2.7deg)}38%{transform:rotate(.5deg)}70%{transform:rotate(2deg)}100%{transform:rotate(2.7deg)}}
.fearth-wx-layer{animation:fearth-wx-layer 4.2s cubic-bezier(.22,1,.36,1) infinite}
@keyframes fearth-wx-layer{0%,14%{opacity:.22}44%,78%{opacity:1}100%{opacity:.22}}
.fearth-wx-arrow{animation:fearth-wx-arrow 1.9s cubic-bezier(.22,1,.36,1) infinite}
@keyframes fearth-wx-arrow{0%,46%{transform:translateX(-2px);opacity:.5}66%,84%{transform:translateX(4px);opacity:1}100%{transform:translateX(-2px);opacity:.5}}
.fearth-up-leaf-l{transform-box:fill-box;transform-origin:100% 82%;animation:fearth-sway 4.2s cubic-bezier(.45,.05,.2,1) infinite alternate}
.fearth-up-leaf-r{transform-box:fill-box;transform-origin:0 82%;animation:fearth-sway 4.2s cubic-bezier(.45,.05,.2,1) infinite alternate}
.fearth-up-vapor{animation:fearth-up-vapor 2.9s cubic-bezier(.45,.05,.2,1) infinite}
@keyframes fearth-up-vapor{0%{transform:translate(0,8px);opacity:0}32%{opacity:.85}62%{transform:translate(2.4px,-7px)}100%{transform:translate(-1.6px,-17px);opacity:0}}
.fearth-up-up{filter:drop-shadow(0 0 3.5px rgba(42,107,168,.85));animation:fearth-up-up 3s cubic-bezier(.45,.05,.35,1) infinite}
.fearth-up-down{filter:drop-shadow(0 0 3.5px rgba(185,114,19,.85));animation:fearth-up-down 3s cubic-bezier(.45,.05,.35,1) infinite}
.fearth-up-trail-u{animation:fearth-up-up 3s cubic-bezier(.45,.05,.35,1) infinite}
.fearth-up-trail-d{animation:fearth-up-down 3s cubic-bezier(.45,.05,.35,1) infinite}
@keyframes fearth-up-up{0%{transform:translateY(0);opacity:0}13%{opacity:1}48%{transform:translateY(-70px)}86%{opacity:1}100%{transform:translateY(-132px);opacity:0}}
@keyframes fearth-up-down{0%{transform:translateY(0);opacity:0}13%{opacity:1}48%{transform:translateY(70px)}86%{opacity:1}100%{transform:translateY(132px);opacity:0}}
.fearth-up-stem{animation:fearth-up-stem 3.6s cubic-bezier(.45,.05,.35,1) infinite}
@keyframes fearth-up-stem{0%{transform:translateY(0);opacity:0}11%{opacity:1}50%{transform:translateY(-92px)}87%{opacity:1}100%{transform:translateY(-176px);opacity:0}}
.fearth-up-soil{filter:drop-shadow(0 0 3px rgba(42,107,168,.8));animation:fearth-up-soil 3.2s cubic-bezier(.45,.05,.35,1) infinite}
@keyframes fearth-up-soil{0%{transform:translate(0,0);opacity:0}22%{opacity:1}58%{transform:translate(calc(var(--dx,0px)*.55),-20px)}100%{transform:translate(var(--dx,0px),-38px);opacity:0}}
.fearth-up-vessel{transform-box:fill-box;transform-origin:center;animation:fearth-up-pulse 2.5s cubic-bezier(.34,1.4,.5,1) infinite alternate}
.fearth-up-sieve{transform-box:fill-box;transform-origin:center;animation:fearth-up-pulse 2.5s cubic-bezier(.34,1.4,.5,1) infinite alternate}
@keyframes fearth-up-pulse{0%,34%{transform:scale(.8);opacity:.6}82%,100%{transform:scale(1.2);opacity:1}}
.fearth-up-cambium{transform-box:fill-box;transform-origin:center;animation:fearth-up-cambium 4.2s cubic-bezier(.45,.05,.2,1) infinite alternate}
@keyframes fearth-up-cambium{0%,30%{transform:scale(.992);opacity:.72}78%,100%{transform:scale(1.009);opacity:1}}
.fearth-up-lab-u{animation:fearth-up-lab 3s cubic-bezier(.22,1,.36,1) infinite}
.fearth-up-lab-d{animation:fearth-up-lab 3s cubic-bezier(.22,1,.36,1) infinite;animation-delay:1.5s}
@keyframes fearth-up-lab{0%,100%{opacity:.6}22%,58%{opacity:1}82%{opacity:.6}}
@media (prefers-reduced-motion:reduce){[class*="fearth-"]{animation:none!important}}
</style>"""


def _grads(prefix, stops):
    """stops: [(id, [(offset, color), ...])] 径向渐变，id 带前缀防同页冲突。"""
    out = ['<defs>']
    for gid, ss in stops:
        out.append(f'<radialGradient id="{prefix}-{gid}" cx="38%" cy="34%" r="80%">')
        for off, col in ss:
            out.append(f'<stop offset="{off}" stop-color="{col}"/>')
        out.append('</radialGradient>')
    out.append('</defs>')
    return ''.join(out)


def _leader(ax, ay, tx, ty, col):
    """引线：锚点圆点 + 折线到标签左侧，避免斜线穿字。"""
    mx = ax + (tx - ax) * 0.55
    return (f'<path d="M {ax} {ay} L {mx} {ay} L {mx} {ty - 4} L {tx - 6} {ty - 4}" fill="none" '
            f'stroke="{col}" stroke-width="1.3"/>'
            f'<circle cx="{ax}" cy="{ay}" r="6.2" fill="{col}" opacity=".16"/>'
            f'<circle cx="{ax}" cy="{ay}" r="3.2" fill="#fff" stroke="{col}" stroke-width="1.8"/>')


def _card(x, y, w, h, col, fill='#FFFFFF'):
    return (f'<rect x="{x + 2}" y="{y + 5}" width="{w - 4}" height="{h - 2}" rx="12" '
            f'fill="#22323B" opacity=".07"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" '
            f'stroke="{col}" stroke-width="1.3"/>'
            f'<path d="M {x + 12} {y + 1.6} h {w - 24}" stroke="#FFFFFF" stroke-width="1.6" '
            f'opacity=".65" stroke-linecap="round"/>')


# ---------- 4.1 地球的内部结构 ----------
def fig_earth(w=1000, h=520):
    b = [defs(AMBER, RED, BLUE, GREEN, PURPLE),
         _grads('e', [('mantle', [('0%', '#F3C98B'), ('70%', '#E0A35C'), ('100%', '#C47F3A')]),
                      ('core', [('0%', '#F6B26B'), ('65%', '#E07B39'), ('100%', '#B84A24')]),
                      ('inner', [('0%', '#FFE3A3'), ('100%', '#F2A93B')]),
                      ('ocean', [('0%', '#7FB6D9'), ('70%', '#3E7FA8'), ('100%', '#2A5F86')])])]
    cx, cy, R = 262, 258, 196          # R=196 ↔ 6371 km
    r_core = R * 3480 / 6371           # ≈107 外核外半径（古登堡面，深度 2890 km）
    r_inner = R * 1220 / 6371          # ≈38 内核
    # 大气圈光晕与球体落影
    b.append(f'<ellipse cx="{cx + 10}" cy="{cy + R + 22}" rx="{R * .82:.0f}" ry="15" fill="#22323B" opacity=".13"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{R + 16}" fill="none" stroke="{BLUE}" stroke-width="10" opacity=".14"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{R + 7}" fill="none" stroke="{BLUE}" stroke-width="2" opacity=".35" stroke-dasharray="3 6"/>')
    # 海洋球面（参照真实海陆分布：左侧大西洋—非洲轮廓的简化）
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#e-ocean)"/>')
    b.append(f'<defs><clipPath id="e-globe"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath></defs><g clip-path="url(#e-globe)">')
    land = ('M 150 128 q 34 -26 72 -14 q 30 10 26 34 q -4 22 -30 30 q 14 26 -2 52 '
            'q -14 24 -34 44 q -16 18 -30 8 q -12 -10 -4 -34 q 6 -20 -8 -34 '
            'q -16 -16 -10 -44 q 4 -24 20 -42 Z')
    b.append(f'<path d="{land}" fill="#7FA85C" stroke="#5F8C34" stroke-width="1.6"/>')
    b.append('<path d="M 330 96 q 44 -14 70 12 q 20 20 6 40 q -16 22 -46 16 q -34 -6 -40 -34 q -4 -24 10 -34 Z" '
             'fill="#8FB56B" stroke="#5F8C34" stroke-width="1.6"/>')
    # 云带
    for d in ('M 96 210 q 60 -18 118 -4', 'M 120 330 q 70 16 128 2', 'M 300 150 q 52 -12 96 4'):
        b.append(f'<path d="{d}" fill="none" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round" opacity=".55"/>')
    b.append(f'<ellipse cx="{cx - 82}" cy="{cy - 104}" rx="76" ry="40" fill="#FFFFFF" opacity=".20" '
             f'transform="rotate(-32 {cx - 82} {cy - 104})"/>')
    b.append('</g>')
    # 右下 1/4 剖切扇区（露出内部圈层，半径为真比例）
    def sector(r, fill, stroke, sw=1.6):
        return (f'<path d="M {cx} {cy} L {cx + r:.0f} {cy} A {r:.0f} {r:.0f} 0 0 1 {cx} {cy + r:.0f} Z" '
                f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
    b.append(sector(R, 'url(#e-mantle)', '#A9793F', 2))                 # 地幔
    # 软流层：上地幔顶部（深度约 80~250 km，真比例仅约 5 px，略放大为 12 px 环带）
    b.append(f'<path d="M {cx + R - 14} {cy} A {R - 14} {R - 14} 0 0 1 {cx} {cy + R - 14} '
             f'L {cx} {cy + R - 26} A {R - 26} {R - 26} 0 0 0 {cx + R - 26} {cy} Z" fill="#C94F2E" opacity=".45"/>')
    b.append(sector(r_core, 'url(#e-core)', '#9E3B1E', 2))              # 外核（液态）
    b.append(sector(r_inner, 'url(#e-inner)', '#B97213', 2))            # 内核（固态）
    # 地壳：真比例 <1.5 px，放大为 5 px 深色边并注明
    b.append(f'<path d="M {cx + R} {cy} A {R} {R} 0 0 1 {cx} {cy + R} L {cx} {cy + R - 5} '
             f'A {R - 5} {R - 5} 0 0 0 {cx + R - 5} {cy} Z" fill="#6B5327"/>')
    # 剖面切边高光
    b.append(f'<path d="M {cx} {cy} L {cx + R} {cy} M {cx} {cy} L {cx} {cy + R}" stroke="#FFF3D6" stroke-width="1.6" opacity=".8"/>')
    b.append(txt(cx - 96, cy - R - 26, '大气圈', fs=14, fill=BLUE, weight=700))
    # 引线标签（右侧，互不重叠；锚点落在对应圈层内）
    labels = [
        ('地壳', '大陆 30~40 km · 海洋数 km（放大绘制）', cx + 150, cy + 122, 492, 118, EARTHY),
        ('地幔', '深度至 2890 km · 上部有软流层', cx + 118, cy + 96, 492, 182, '#A9793F'),
        ('外核', '液态铁镍 · 深度 2890~5150 km', cx + 62, cy + 58, 492, 246, RED),
        ('内核', '固态铁镍 · 半径约 1220 km', cx + 20, cy + 20, 492, 310, AMBER),
        ('岩石圈', '地壳 + 地幔顶部 · 厚约 100 km', cx + 138, cy + 138, 492, 374, GREEN),
    ]
    for name, note, ax, ay, tx, ty, col in labels:
        b.append(_leader(ax, ay, tx, ty, col))
        b.append(txt(tx, ty, name, fs=16, fill=col, weight=700, anchor='start'))
        b.append(txt(tx, ty + 22, note, fs=13, fill=MUT, anchor='start'))
    b.append(txt(262, 500, '圈层半径按真实比例；地震波波速突变处即分界面', fs=13, fill=MUT))
    # 右侧四圈层卡
    layers = [('大气圈', '气体包层 · 保温防辐射', BLUE), ('水圈', '海洋约占地表 71%', '#2A8FB8'),
              ('岩石圈', '坚硬岩石外壳', EARTHY), ('生物圈', '生物及其生存环境', GREEN)]
    y = 84
    for name, note, col in layers:
        b.append(_card(752, y, 228, 62, col))
        b.append(f'<rect x="752" y="{y}" width="7" height="62" rx="3" fill="{col}"/>')
        b.append(txt(772, y + 26, name, fs=15, fill=col, weight=700, anchor='start'))
        b.append(txt(772, y + 48, note, fs=13, fill=MUT, anchor='start'))
        y += 72
    b.append(_card(752, y + 2, 228, 78, AMBER, '#FFFCF5'))
    b.append(txt(866, y + 30, '土壤', fs=15, fill=AMBER, weight=700))
    b.append(txt(866, y + 54, '四圈层共同作用的产物', fs=13, fill=MUT))
    return svg(w, h, ''.join(b))


# ---------- 4.1 地形的变化 ----------
def fig_landform(w=1010, h=470):
    b = [defs(RED, AMBER, BLUE, GREEN),
         _grads('l', [('rock', [('0%', '#E9D2B0'), ('100%', '#C9A24A')])])]
    b.append(box(10, 10, 486, h - 20, '', color=RED, fill='#FFFCFB', stroke_w=1.2))
    b.append(box(514, 10, 486, h - 20, '', color=GREEN, fill='#FBFEFB', stroke_w=1.2))
    b.append(txt(253, 44, '内力作用 · 来自地球内部', fs=18, fill=RED, weight=700))
    b.append(txt(757, 44, '外力作用 · 太阳能与重力', fs=18, fill=GREEN, weight=700))
    b.append(_FEARTH_STYLE)
    b.append(txt(253, 68, '使地表高低起伏', fs=13, fill=MUT))
    b.append(txt(757, 68, '使地表趋于平缓', fs=13, fill=MUT))

    # 褶皱：三层岩层同步弯曲（背斜—向斜相间），两侧水平挤压箭头
    strata = ['#E8C98F', '#D9A86C', '#B97F45']
    b.append('<g class="fearth-lf-fold">')  # 两侧挤压下岩层弯曲
    for k, col in enumerate(strata):
        base = 118 + k * 17
        d = f'M 70 {base} q 42 -34 84 0 q 42 30 84 0 q 42 -34 84 0 q 42 30 84 0'
        b.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="13" stroke-linecap="round"/>')
    b.append('</g>')
    b.append('<g class="fearth-lf-push-l">' + arrow(34, 128, 62, 128, color=RED, w=3) + '</g>')
    b.append('<g class="fearth-lf-push-r">' + arrow(472, 128, 444, 128, color=RED, w=3) + '</g>')
    b.append(txt(253, 196, '水平挤压 → 岩层弯曲成褶皱（背斜成山）', fs=13.5, fill='#6B5327', weight=600))

    # 断层：同一组地层被断层面错断，左盘抬升、右盘下降，层位可对照
    b.append('<g class="fearth-lf-up">')  # 左盘抬升
    for i, col in enumerate(strata):
        y = 232 + i * 24
        b.append(f'<path d="M 56 {y} L 232 {y} L 218 {y + 22} L 56 {y + 22} Z" fill="{col}" stroke="#8C7A5B" stroke-width="1"/>')
    b.append('</g><g class="fearth-lf-down">')  # 右盘下降
    for i, col in enumerate(strata):
        y = 232 + i * 24
        b.append(f'<path d="M 258 {y + 30} L 450 {y + 30} L 450 {y + 52} L 244 {y + 52} Z" fill="{col}" stroke="#8C7A5B" stroke-width="1"/>')
    b.append('</g>')
    b.append(f'<path d="M 244 222 L 216 332" stroke="{RED}" stroke-width="3"/>')
    b.append(arrow(150, 224, 150, 204, color=RED, w=2.6))
    b.append(arrow(360, 352, 360, 372, color=RED, w=2.6))
    b.append(txt(253, 404, '岩层断裂错动 → 断层（裂谷、陡崖）', fs=13.5, fill='#6B5327', weight=600))
    b.append(txt(253, 432, '火山、地震是地壳运动的激烈表现', fs=13, fill=MUT))

    # 外力三景：风化裂岩 / 流水 V 形谷→三角洲 / 风力沙丘（参照真实地貌形态）
    scenes = [(618, '风化', '冷热、冰劈使岩石崩解'), (757, '流水', '上游侵蚀 · 下游堆积'), (896, '风力', '搬运沙粒 · 堆积成丘')]
    for cx, name, note in scenes:
        b.append(_card(cx - 62, 88, 124, 128, GREEN, '#FFFFFF'))
        if name == '风化':
            b.append('<g class="fearth-lf-rock">')
            b.append(f'<path d="M {cx - 36} 186 L {cx - 26} 128 L {cx - 4} 108 L {cx + 24} 120 L {cx + 38} 186 Z" '
                     f'fill="url(#l-rock)" stroke="{EARTHY}" stroke-width="1.6"/>')
            b.append(f'<path d="M {cx - 4} 108 L {cx - 10} 140 L {cx + 4} 158 L {cx - 2} 186 '
                     f'M {cx - 10} 140 L {cx - 30} 152 M {cx + 4} 158 L {cx + 30} 146" fill="none" stroke="#6B5327" stroke-width="1.8"/>')
            b.append('</g>')
            for dk, dx in enumerate((-30, -8, 16, 34)):
                b.append(f'<circle class="fearth-lf-debris" style="animation-delay:{dk * .3}s" '
                         f'cx="{cx + dx}" cy="196" r="4" fill="#D8CDB6" stroke="{EARTHY}"/>')
        elif name == '流水':
            b.append(f'<path d="M {cx - 44} 104 L {cx - 12} 104 L {cx} 158 L {cx + 12} 104 L {cx + 44} 104 '
                     f'L {cx + 44} 196 L {cx - 44} 196 Z" fill="#DCE8C8" stroke="#8CA86B" stroke-width="1.4"/>')
            b.append(f'<path d="M {cx} 110 q -4 26 0 48 q 14 14 30 20" fill="none" stroke="{BLUE}" stroke-width="5" stroke-linecap="round"/>')
            b.append(f'<path class="fearth-lf-river" d="M {cx} 110 q -4 26 0 48 q 14 14 30 20" fill="none" '
                     f'stroke="#DCEBF7" stroke-width="2.4" stroke-linecap="round"/>')
            b.append(f'<path class="fearth-lf-delta" d="M {cx + 8} 190 q 24 -12 38 -2 q -18 10 -38 2 Z" fill="#EAD9A8" stroke="#C9A24A"/>')
        else:
            b.append(f'<path d="M {cx - 48} 196 q 26 -52 58 -44 q 30 8 40 44 Z" fill="#F0DFB4" stroke="#C9A24A" stroke-width="1.6"/>')
            b.append(f'<path d="M {cx + 10} 152 q 22 10 34 40" fill="none" stroke="#C9A24A" stroke-width="2"/>')
            for wk, yy in enumerate((116, 130, 144)):
                b.append(f'<path class="fearth-lf-wind" style="animation-delay:{wk * .3}s" '
                         f'd="M {cx - 46} {yy} q 26 -8 48 0" fill="none" stroke="#B9A98A" stroke-width="2"/>')
            for sk, (dx, dy) in enumerate(((-20, 108), (6, 100), (28, 112))):
                b.append(f'<circle class="fearth-lf-sand" style="animation-delay:{sk * .7}s" '
                         f'cx="{cx + dx}" cy="{dy}" r="2.4" fill="#C9A24A" opacity="0"/>')
        b.append(txt(cx, 242, name, fs=16, fill=GREEN, weight=700))
        b.append(txt(cx, 266, note, fs=13, fill=MUT))
    b.append(txt(757, 312, '长江三角洲是流水堆积，黄土沟壑是流水侵蚀', fs=13.5, fill='#4B6472'))
    b.append(txt(757, 340, '冰川刨蚀、海浪拍击同样雕塑地表', fs=13.5, fill='#4B6472'))
    b.append(_card(566, 368, 382, 62, GREEN, '#F4FAF2'))
    b.append(txt(757, 394, '内外力同时作用', fs=14.5, fill=GREEN, weight=700))
    b.append(txt(757, 418, '内力造山，外力削平', fs=13, fill=MUT))
    return svg(w, h, ''.join(b))


# ---------- 4.2 土壤的形成（风化成土） ----------
def fig_weather(w=1000, h=470):
    b = [defs(AMBER, GREEN, BLUE, RED, GRAY),
         _grads('s', [('rock', [('0%', '#D8CDB6'), ('100%', '#A99B7E')]),
                      ('soil', [('0%', '#9A7648'), ('100%', '#5A4630')])])]
    # 日照与降雨（成土的外因，贯穿全程）
    b.append(_FEARTH_STYLE)
    b.append('<circle cx="72" cy="56" r="24" fill="#F6C453" stroke="#D99A26" stroke-width="2"/>')
    b.append('<g class="fearth-wx-sun" style="transform-origin:72px 56px">')
    for k in range(8):
        a = k * math.pi / 4
        b.append(f'<path d="M {72 + 30 * math.cos(a):.0f} {56 + 30 * math.sin(a):.0f} '
                 f'L {72 + 40 * math.cos(a):.0f} {56 + 40 * math.sin(a):.0f}" stroke="#D99A26" stroke-width="2.6" stroke-linecap="round"/>')
    b.append('</g>')
    for rk, x in enumerate((430, 478, 526)):
        b.append(f'<path class="fearth-wx-rain" style="animation-delay:{rk * .5}s" '
                 f'd="M {x} 30 q 14 16 0 30 q -14 -14 0 -30 Z" fill="#BFD9F0" stroke="{BLUE}" stroke-width="1.4"/>')
    b.append(txt(500, 88, '冷热交替 · 水与冰 · 生物作用', fs=13.5, fill=MUT))
    stages = [
        ('裸露岩石', ['岩浆岩、沉积岩出露地表'], '#8C7A5B'),
        ('风化碎屑', ['热胀冷缩、冰劈、水蚀'], '#A9793F'),
        ('混入腐殖质', ['动植物遗体分解变黑'], '#7A6040'),
        ('成熟土壤', ['分层明显 · 供植物生长'], '#5A4630'),
    ]
    base = 292
    for i, (t, lines, col) in enumerate(stages):
        cx = 128 + i * 246
        b.append(f'<line x1="{cx - 100}" y1="{base + 4}" x2="{cx + 100}" y2="{base + 4}" stroke="#D9CBB4" stroke-width="3"/>')
        b.append(f'<rect class="fearth-wx-card" style="animation-delay:{i * 2}s" x="{cx - 104}" y="148" '
                 f'width="208" height="150" rx="14" fill="none" stroke="{AMBER}" stroke-width="3" opacity="0"/>')
        if i == 0:  # 完整基岩：节理面
            b.append(f'<path d="M {cx - 88} {base} L {cx - 64} {base - 78} L {cx - 24} {base - 112} '
                     f'L {cx + 22} {base - 100} L {cx + 58} {base - 68} L {cx + 88} {base} Z" '
                     f'fill="url(#s-rock)" stroke="{col}" stroke-width="2"/>')
            b.append(f'<path d="M {cx - 64} {base - 78} L {cx - 8} {base - 58} L {cx + 22} {base - 100} '
                     f'M {cx - 8} {base - 58} L {cx - 2} {base}" fill="none" stroke="{col}" stroke-width="1.4" opacity=".6"/>')
            b.append(f'<path class="fearth-wx-crack" d="M {cx - 24} {base - 110} L {cx - 8} {base - 58} '
                     f'L {cx - 2} {base - 2}" fill="none" stroke="#6B5327" stroke-width="2.6" stroke-linecap="round"/>')
        elif i == 1:  # 碎块堆积，粒径向下变细
            blocks = [(-58, -34, 44, 34), (-6, -52, 52, 52), (48, -30, 40, 30), (-34, -78, 38, 30), (22, -84, 34, 26)]
            b.append('<g class="fearth-wx-blocks">')  # 碎块松动沉降
            for dx, dy, bw, bh in blocks:
                b.append(f'<path d="M {cx + dx - bw // 2} {base + dy + bh} L {cx + dx - bw // 3} {base + dy} '
                         f'L {cx + dx + bw // 3} {base + dy + 6} L {cx + dx + bw // 2} {base + dy + bh} Z" '
                         f'fill="#E4D6BC" stroke="{col}" stroke-width="1.6"/>')
            for dx in (-76, -44, 0, 40, 74):
                b.append(f'<circle cx="{cx + dx}" cy="{base - 6}" r="4" fill="#D8CDB6" stroke="{col}"/>')
            b.append('</g>')
        else:  # 土体剖面丘
            fill = '#B99A66' if i == 2 else 'url(#s-soil)'
            b.append(f'<path d="M {cx - 90} {base} q 20 -92 90 -92 q 70 0 90 92 Z" fill="{fill}" stroke="{col}" stroke-width="2"/>')
            for dx, dy in [(-52, -22), (-24, -40), (8, -52), (38, -36), (60, -18), (-6, -18), (26, -22)]:
                b.append(f'<circle cx="{cx + dx}" cy="{base + dy}" r="3" fill="#3E2F1E" opacity=".55"/>')
            # 幼苗与根系
            for k in range(3):
                bx = cx - 44 + k * 44
                b.append(f'<g class="fearth-wx-shoot" style="animation-delay:{k * .3}s">'
                         f'<path d="M {bx} {base - 88} q 0 -20 -12 -28 M {bx} {base - 88} q 2 -22 14 -30" '
                         f'fill="none" stroke="{GREEN}" stroke-width="3" stroke-linecap="round"/></g>')
                b.append(f'<path d="M {bx} {base - 84} q -6 18 -14 26 M {bx} {base - 84} q 0 20 2 30 M {bx} {base - 84} q 8 16 14 24" '
                         f'fill="none" stroke="#E8DCC2" stroke-width="1.8"/>')
            if i == 3:  # 土壤分层（表层 / 淋溶层 / 母质层，自上而下）
                for lk, (dy, lab) in enumerate(((-64, '表层'), (-38, '淋溶层'), (-12, '母质层'))):
                    b.append(f'<path class="fearth-wx-layer" style="animation-delay:{lk * .8}s" '
                             f'd="M {cx - 82} {base + dy + 14} q 82 -18 164 0" fill="none" stroke="#F2E4C4" stroke-width="2.2"/>')
                    b.append(txt(cx + 86, base + dy + 18, lab, fs=13, fill=col, anchor='start', weight=700))
        b.append(f'<g class="fearth-wx-lab" style="animation-delay:{i * 2}s">'
                 + txt(cx, 340, t, fs=16, fill=col, weight=700)
                 + ''.join(txt(cx, 366 + k * 20, ln, fs=13, fill=MUT)
                           for k, ln in enumerate(lines)) + '</g>')
        if i < 3:
            b.append(f'<g class="fearth-wx-arrow" style="animation-delay:{i * .25}s">'
                     + arrow(cx + 102, base - 52, cx + 142, base - 52, color=GRAY, w=2.6) + '</g>')
    b.append(_card(210, 398, 580, 48, AMBER, '#FFFCF5'))
    b.append(txt(500, 428, '形成 1 cm 土壤往往需要上百年 · 须珍惜保护', fs=14, fill='#8A6A2E', weight=600))
    return svg(w, h, ''.join(b))


def _shoot(cx, ground, hgt=64):
    """地上茎叶（参照真实幼苗：茎 + 对生叶）。"""
    out = [f'<path d="M {cx} {ground} L {cx} {ground - hgt}" stroke="{GREEN}" stroke-width="6" stroke-linecap="round"/>']
    for sgn, dy in ((-1, 18), (1, 34), (-1, 50)):
        y = ground - dy
        out.append(f'<path d="M {cx} {y} q {34 * sgn} -16 {52 * sgn} -4 q {-20 * sgn} 20 {-52 * sgn} 4 Z" '
                   f'fill="#8FC79B" stroke="{GREEN}" stroke-width="1.6"/>')
    return ''.join(out)


# ---------- 4.3 根系、茎与运输 ----------
def fig_rootstem(w=1010, h=520):
    b = [defs(GREEN, AMBER, BLUE, RED, PURPLE),
         _grads('r', [('soil', [('0%', '#EFE3C8'), ('100%', '#DCC79E')]),
                      ('stem', [('0%', '#F6E7C9'), ('100%', '#E0C491')])])]
    ground = 150
    for x0, title, note in ((36, '直根系', '主根明显 · 如大豆、青菜'), (330, '须根系', '无明显主根 · 如水稻、葱')):
        b.append(_card(x0, 24, 268, 268, AMBER, '#FFFEF9'))
        b.append(f'<rect x="{x0 + 8}" y="{ground}" width="252" height="104" rx="8" fill="url(#r-soil)"/>')
        b.append(f'<line x1="{x0 + 8}" y1="{ground}" x2="{x0 + 260}" y2="{ground}" stroke="#A9793F" stroke-width="3"/>')
        cx = x0 + 134
        b.append(_shoot(cx, ground))
        if title == '直根系':  # 粗主根向下渐细 + 侧根斜出 + 根毛
            b.append(f'<path d="M {cx - 7} {ground} L {cx} {ground + 96} L {cx + 7} {ground} Z" fill="#C89B62" stroke="#8C6B45" stroke-width="1.4"/>')
            for k in range(4):
                y = ground + 22 + k * 18
                ln = 58 - k * 9
                b.append(f'<path d="M {cx} {y} q {-ln * .6:.0f} 8 {-ln} 30 M {cx} {y + 6} q {ln * .6:.0f} 8 {ln} 30" '
                         f'fill="none" stroke="#A9793F" stroke-width="3" stroke-linecap="round"/>')
            b.append(txt(cx + 66, ground + 62, '主根', fs=13, fill='#8C6B45', weight=600))
            b.append(txt(cx - 70, ground + 40, '侧根', fs=13, fill='#8C6B45', weight=600))
        else:  # 须根：多条粗细相近、不定根自茎基部发出
            for k in range(9):
                dx = (k - 4) * 15
                b.append(f'<path d="M {cx} {ground + 4} q {dx} 44 {dx * 1.5:.0f} 92" fill="none" '
                         f'stroke="#A9793F" stroke-width="2.8" stroke-linecap="round"/>')
        b.append(txt(cx, 262, title, fs=16, fill=AMBER, weight=700))
        b.append(txt(cx, 284, note, fs=13, fill=MUT))

    # 木本茎横切：树皮 / 韧皮部 / 形成层(薄) / 木质部(年轮+导管) / 髓(小)
    cx, cy = 742, 158
    b.append(f'<ellipse cx="{cx + 6}" cy="{cy + 118}" rx="104" ry="13" fill="#22323B" opacity=".12"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="112" fill="#8C6B45"/>')                    # 树皮
    for k in range(24):  # 树皮裂纹
        a = k * math.pi / 12
        b.append(f'<path d="M {cx + 104 * math.cos(a):.0f} {cy + 104 * math.sin(a):.0f} '
                 f'L {cx + 112 * math.cos(a + .04):.0f} {cy + 112 * math.sin(a + .04):.0f}" stroke="#5A4630" stroke-width="2.4"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="100" fill="#B7D3A8"/>')                    # 韧皮部
    b.append(f'<circle cx="{cx}" cy="{cy}" r="92" fill="#E88CA0"/>')                     # 形成层（薄环）
    b.append(f'<circle cx="{cx}" cy="{cy}" r="88" fill="url(#r-stem)"/>')                # 木质部
    for r in (72, 56, 40, 26):                                                           # 年轮
        b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#C9A24A" stroke-width="2" opacity=".75"/>')
    for k in range(14):                                                                  # 导管孔
        a = k * 2 * math.pi / 14 + .2
        rr = 62 if k % 2 else 46
        b.append(f'<circle cx="{cx + rr * math.cos(a):.0f}" cy="{cy + rr * math.sin(a):.0f}" r="5" '
                 f'fill="#DCEBF7" stroke="{BLUE}" stroke-width="1.2"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="13" fill="#FFF6DE" stroke="#C9A24A" stroke-width="1.6"/>')  # 髓
    labels = [('树皮', cx + 76, cy - 78, 876, 62, EARTHY),
              ('韧皮部 · 筛管', cx + 88, cy - 44, 876, 108, GREEN),
              ('形成层', cx + 90, cy - 8, 876, 154, '#C4667E'),
              ('木质部 · 导管', cx + 62, cy + 48, 876, 200, BLUE),
              ('髓', cx + 8, cy + 8, 876, 246, AMBER)]
    for name, ax, ay, tx, ty, col in labels:
        b.append(_leader(ax, ay, tx, ty, col))
        b.append(txt(tx, ty, name, fs=14.5, fill=col, weight=700, anchor='start'))

    # 运输双通道（带实验证据）
    b.append(_card(36, 312, 938, 168, TEAL, '#FBFDFD'))
    b.append(f'<path d="M 120 452 L 120 344" stroke="{BLUE}" stroke-width="12" stroke-linecap="round" opacity=".35"/>')
    b.append(arrow(120, 446, 120, 350, color=BLUE, w=3.2))
    b.append(txt(146, 372, '导管（木质部）', fs=15, fill=BLUE, anchor='start', weight=700))
    b.append(txt(146, 398, '水和无机盐 · 自下而上', fs=13, fill=MUT, anchor='start'))
    b.append(txt(146, 424, '红墨水染红木质部为证', fs=13, fill=MUT, anchor='start'))
    b.append(f'<path d="M 470 344 L 470 452" stroke="{GREEN}" stroke-width="12" stroke-linecap="round" opacity=".35"/>')
    b.append(arrow(470, 350, 470, 446, color=GREEN, w=3.2))
    b.append(txt(496, 372, '筛管（韧皮部）', fs=15, fill=GREEN, anchor='start', weight=700))
    b.append(txt(496, 398, '有机物 · 自上而下', fs=13, fill=MUT, anchor='start'))
    b.append(txt(496, 424, '环剥后上方枝瘤为证', fs=13, fill=MUT, anchor='start'))
    b.append(txt(812, 372, '形成层分裂', fs=15, fill='#C4667E', weight=700))
    b.append(txt(812, 398, '向内生木质部', fs=13, fill=MUT))
    b.append(txt(812, 424, '向外生韧皮部 · 茎加粗', fs=13, fill=MUT))
    b.append(txt(505, 506, '根毛区是吸水主要部位 · 根、茎、叶导管连通', fs=13.5, fill=MUT))
    return svg(w, h, ''.join(b))


# ---------- 4.3 吸水与运输全图 ----------
def fig_uptake(w=1000, h=470):
    b = [defs(TEAL, GREEN, AMBER, BLUE, RED),
         _grads('u', [('soil', [('0%', '#EFE3C8'), ('100%', '#D8BE8E')]),
                      ('leaf', [('0%', '#A8D8B0'), ('100%', '#4E9A5F')])])]
    b.append(_FEARTH_STYLE)
    # 土壤层
    b.append(f'<rect x="36" y="318" width="330" height="92" rx="10" fill="url(#u-soil)" stroke="#C9A24A" stroke-width="1.4"/>')
    for dx, dy in ((60, 352), (120, 382), (300, 356), (250, 392), (90, 398)):
        b.append(f'<circle cx="{dx}" cy="{dy}" r="3.4" fill="#A9793F" opacity=".6"/>')
    b.append(txt(56, 344, '土壤溶液', fs=13.5, fill='#7A5E2E', anchor='start', weight=600))
    # 植株：茎 + 叶（叶脉）+ 主根侧根根毛
    px = 200
    b.append(f'<path d="M {px} 326 L {px} 150" stroke="#2C8355" stroke-width="10" stroke-linecap="round"/>')
    for sgn, y, ln in ((-1, 168, 104), (1, 150, 112), (-1, 128, 84), (1, 108, 78)):
        b.append(f'<g class="fearth-up-leaf-{"l" if sgn < 0 else "r"}" style="animation-delay:{(y % 3) * .4}s">')
        b.append(f'<path d="M {px} {y} q {ln * .55 * sgn:.0f} -30 {ln * sgn} -8 q {-ln * .4 * sgn:.0f} 34 {-ln * sgn} 8 Z" '
                 f'fill="url(#u-leaf)" stroke="{GREEN}" stroke-width="1.8"/>')
        b.append(f'<path d="M {px} {y} q {ln * .55 * sgn:.0f} -16 {ln * .92 * sgn:.0f} -8" fill="none" stroke="#2C6B45" stroke-width="1.6"/>')
        b.append('</g>')
    b.append(f'<path d="M {px - 6} 322 L {px} 402 L {px + 6} 322 Z" fill="#C89B62" stroke="#8C6B45"/>')
    for k in range(3):
        y = 338 + k * 18
        b.append(f'<path d="M {px} {y} q -40 8 -62 30 M {px} {y} q 40 8 62 30" fill="none" stroke="#A9793F" stroke-width="3" stroke-linecap="round"/>')
    for k in range(7):  # 根毛（细密短毛，集中在根尖上方）
        x = px - 58 + k * 18
        b.append(f'<path d="M {x} {372 + (k % 3) * 8} q -6 10 -12 14 M {x + 8} {376 + (k % 2) * 10} q 6 10 12 14" '
                 f'stroke="#B99A66" stroke-width="1.6" fill="none"/>')
    b.append(txt(px, 40, '叶：光合作用 · 蒸腾散水', fs=15, fill=GREEN, weight=700))
    # 蒸腾水汽
    for vk, dx in enumerate((-70, 0, 70)):
        b.append(f'<path class="fearth-up-vapor" style="animation-delay:{vk * .8}s" '
                 f'd="M {px + dx} 96 q -8 -12 0 -22 q 8 -10 0 -20" fill="none" stroke="{BLUE}" stroke-width="2.4"/>')
    # 双向运输箭头（贴茎两侧，标签外置不压图）
    b.append(arrow(px + 34, 308, px + 34, 176, color=BLUE, w=3.4))
    b.append('<g class="fearth-up-lab-u">'
             + txt(px + 48, 232, '导管 ↑ 水、无机盐', fs=14, fill=BLUE, anchor='start', weight=700)
             + txt(px + 48, 256, '在木质部中', fs=13, fill=MUT, anchor='start') + '</g>')
    b.append(arrow(px - 34, 176, px - 34, 308, color=AMBER, w=3.4))
    b.append('<g class="fearth-up-lab-d">'
             + txt(px - 48, 232, '筛管 ↓ 有机物', fs=14, fill=AMBER, anchor='end', weight=700)
             + txt(px - 48, 256, '在韧皮部中', fs=13, fill=MUT, anchor='end') + '</g>')

    # 物质流：土壤溶液 → 根毛 → 导管上行至叶；有机物经筛管下行
    for k in range(4):
        for rr, dl in ((3, .13), (2, .26)):
            b.append(f'<circle class="fearth-up-trail-u" style="animation-delay:{k * .75 + dl}s" '
                     f'cx="{px + 34}" cy="308" r="{rr}" fill="{BLUE}" opacity="0"/>')
            b.append(f'<circle class="fearth-up-trail-d" style="animation-delay:{k * .75 + .38 + dl}s" '
                     f'cx="{px - 34}" cy="176" r="{rr}" fill="{AMBER}" opacity="0"/>')
        b.append(f'<circle class="fearth-up-up" style="animation-delay:{k * .75}s" cx="{px + 34}" cy="308" '
                 f'r="4.4" fill="{BLUE}" stroke="#FFFFFF" stroke-width="1.2" opacity="0"/>')
        b.append(f'<circle class="fearth-up-down" style="animation-delay:{k * .75 + .38}s" cx="{px - 34}" cy="176" '
                 f'r="4.4" fill="{AMBER}" stroke="#FFFFFF" stroke-width="1.2" opacity="0"/>')
        b.append(f'<circle class="fearth-up-stem" style="animation-delay:{k * .85}s" cx="{px - 3}" cy="326" '
                 f'r="3.4" fill="#7FB6D9" opacity="0"/>')
        b.append(f'<circle class="fearth-up-stem" style="animation-delay:{k * .85 + .42}s" cx="{px + 3}" cy="326" '
                 f'r="3" fill="#E8B34B" opacity="0"/>')
    for k, (sx, sy, sdx) in enumerate(((92, 388, 74), (142, 400, 42), (262, 394, -46), (312, 380, -78))):
        b.append(f'<circle class="fearth-up-soil" style="--dx:{sdx}px;animation-delay:{k * .75}s" '
                 f'cx="{sx}" cy="{sy}" r="4" fill="{BLUE}" opacity="0"/>')
    # 茎横切放大（与 fig_rootstem 同一结构语言）
    b.append(txt(620, 70, '茎横切放大', fs=16, fill=INK, weight=700))
    cx, cy = 620, 218
    b.append(f'<ellipse cx="{cx + 6}" cy="{cy + 114}" rx="100" ry="12" fill="#22323B" opacity=".12"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="108" fill="#8C6B45"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="97" fill="#B7D3A8"/>')
    b.append(f'<circle class="fearth-up-cambium" cx="{cx}" cy="{cy}" r="90" fill="#E88CA0"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="86" fill="#F3E2BC"/>')
    for r in (68, 50, 34):
        b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#C9A24A" stroke-width="2" opacity=".7"/>')
    for k in range(12):
        a = k * math.pi / 6 + .15
        b.append(f'<circle class="fearth-up-vessel" style="animation-delay:{k * .12}s" '
                 f'cx="{cx + 58 * math.cos(a):.0f}" cy="{cy + 58 * math.sin(a):.0f}" r="6" fill="#DCEBF7" stroke="{BLUE}" stroke-width="1.4"/>')
        b.append(f'<circle class="fearth-up-sieve" style="animation-delay:{k * .12 + .6}s" '
                 f'cx="{cx + 93 * math.cos(a + .26):.0f}" cy="{cy + 93 * math.sin(a + .26):.0f}" r="3.6" fill="#E4F1DA" stroke="{GREEN}" stroke-width="1.2"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="12" fill="#FFF6DE" stroke="#C9A24A" stroke-width="1.6"/>')
    for name, ax, ay, tx, ty, col in [
            ('韧皮部 · 筛管', cx + 72, cy - 62, 764, 128, GREEN),
            ('形成层', cx + 88, cy - 16, 764, 186, '#C4667E'),
            ('木质部 · 导管', cx + 48, cy + 34, 764, 244, BLUE),
            ('髓', cx + 8, cy + 8, 764, 302, AMBER)]:
        b.append(_leader(ax, ay, tx, ty, col))
        b.append(txt(tx, ty, name, fs=14.5, fill=col, weight=700, anchor='start'))
    b.append(txt(620, 362, '形成层分裂使茎逐年加粗', fs=13.5, fill=MUT))
    b.append(_card(36, 420, 928, 40, GREEN, '#F4FAF2'))
    b.append(txt(500, 446, '氮促枝叶 · 磷促根与果 · 钾壮茎秆（缺氮叶黄、缺磷叶紫、缺钾易倒伏）', fs=13.5, fill='#3E5C2E', weight=600))
    return svg(w, h, ''.join(b))
