# -*- coding: utf-8 -*-
"""第五章配图整套重做（制造门类 / 金属 / 塑料 / 陶瓷）。

设计原则（owner 令：整模块重做，非润色）：
- 每图独立版式：标题带、场景区、标注区严格分区，文字不压图形、不互叠；
- 材料质感：金属拉丝与高光、红热坯料与火花、聚合物分子链珠粒、
  熔体流光、砂型颗粒、木纹工作台、釉面玻化光泽、窑体砖纹；
- 每个场景有承托底座（台面/机架/地面投影），器物不悬空；
- 分阶段动画：各卡按顺序轮流高亮，内部动作与之配合；尊重减动效设置；
- 主要部件带 data-part 中文名，供点选标注联动；
- 科学内容与原版一致：门类、五种成型、铸造四步、热塑/热固、四种
  塑料成型、陶瓷六步与关键温度（素烧 800~900 ℃、陶约 900 ℃、
  瓷 1200 ℃以上、手撕钢 0.015 mm、9000 t 一体化压铸）。
"""
import math

from figbase import (AMBER, BLUE, GREEN, GRAY, INK, LINE, PAPER, PURPLE, RED,
                     SOFT, TEAL, arrow, defs, svg, txt)

MUT = '#5A6E78'
STEEL_D = '#5E6E7A'
STEEL_XD = '#42525E'


# ---------------------------------------------------------------------------
# 通用绘图件：材料渐变 / 纹理 / 卡片底座 / 标注胶囊
# ---------------------------------------------------------------------------
def _material_defs(p):
    """p 为 id 前缀；返回一整套材料质感 defs（渐变+纹理+柔影）。"""
    return (
        '<defs>'
        # 纸面与场景底
        f'<linearGradient id="{p}-paper" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#FFFDF8"/><stop offset="100%" stop-color="#F6EFE2"/>'
        '</linearGradient>'
        f'<linearGradient id="{p}-scene" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#F2F7FA"/><stop offset="78%" stop-color="#E4EDF2"/>'
        '<stop offset="100%" stop-color="#D3E0E7"/></linearGradient>'
        f'<linearGradient id="{p}-warm" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#FBF1DF"/><stop offset="100%" stop-color="#F0DFC2"/>'
        '</linearGradient>'
        # 金属：拉丝钢 / 铝 / 铜 / 红热 / 熔融
        f'<linearGradient id="{p}-steel" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#EDF2F5"/><stop offset="28%" stop-color="#C3CFD8"/>'
        '<stop offset="52%" stop-color="#93A5B2"/><stop offset="74%" stop-color="#B9C7D1"/>'
        '<stop offset="100%" stop-color="#71828F"/></linearGradient>'
        f'<linearGradient id="{p}-steel-h" x1="0" y1="0" x2="1" y2="0">'
        '<stop offset="0%" stop-color="#8CA0AE"/><stop offset="30%" stop-color="#E6EDF1"/>'
        '<stop offset="55%" stop-color="#A9BAC6"/><stop offset="100%" stop-color="#667A88"/>'
        '</linearGradient>'
        f'<linearGradient id="{p}-alu" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#F4F8FA"/><stop offset="45%" stop-color="#C9D8E2"/>'
        '<stop offset="100%" stop-color="#8FB0C4"/></linearGradient>'
        f'<linearGradient id="{p}-copper" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#F3C08A"/><stop offset="45%" stop-color="#D98A4A"/>'
        '<stop offset="100%" stop-color="#A85A28"/></linearGradient>'
        f'<radialGradient id="{p}-hot" cx=".42" cy=".38" r=".85">'
        '<stop offset="0%" stop-color="#FFE9A8"/><stop offset="42%" stop-color="#F6A83C"/>'
        '<stop offset="78%" stop-color="#DE6428"/><stop offset="100%" stop-color="#A83E1C"/>'
        '</radialGradient>'
        f'<linearGradient id="{p}-melt" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#FFE9A8"/><stop offset="55%" stop-color="#F29A3C"/>'
        '<stop offset="100%" stop-color="#C9551F"/></linearGradient>'
        # 高分子熔体 / 树脂 / 釉 / 黏土 / 木 / 玻璃
        f'<linearGradient id="{p}-polymer" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#FFD98A"/><stop offset="55%" stop-color="#F0A13E"/>'
        '<stop offset="100%" stop-color="#D97A24"/></linearGradient>'
        f'<radialGradient id="{p}-bead" cx=".35" cy=".3" r=".9">'
        '<stop offset="0%" stop-color="#FFFFFF"/><stop offset="45%" stop-color="#BFD9F0"/>'
        '<stop offset="100%" stop-color="#5B93C4"/></radialGradient>'
        f'<radialGradient id="{p}-bead-r" cx=".35" cy=".3" r=".9">'
        '<stop offset="0%" stop-color="#FFFFFF"/><stop offset="45%" stop-color="#F6CDB4"/>'
        '<stop offset="100%" stop-color="#C96A4A"/></radialGradient>'
        f'<linearGradient id="{p}-clay" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#D9BC97"/><stop offset="60%" stop-color="#B99A7A"/>'
        '<stop offset="100%" stop-color="#96754F"/></linearGradient>'
        f'<linearGradient id="{p}-glaze" x1="0" y1="0" x2="1" y2="0">'
        '<stop offset="0%" stop-color="#DDEEE6"/><stop offset="30%" stop-color="#8FBEA8"/>'
        '<stop offset="62%" stop-color="#5E97A8"/><stop offset="100%" stop-color="#3E6E82"/>'
        '</linearGradient>'
        f'<linearGradient id="{p}-wood" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#DCBE93"/><stop offset="100%" stop-color="#B98F5C"/>'
        '</linearGradient>'
        f'<linearGradient id="{p}-glass" x1="0" y1="0" x2="1" y2="0">'
        '<stop offset="0%" stop-color="#FFFFFF" stop-opacity=".85"/>'
        '<stop offset="35%" stop-color="#DCEFF7" stop-opacity=".35"/>'
        '<stop offset="100%" stop-color="#9CC4D8" stop-opacity=".55"/></linearGradient>'
        # 纹理：砂型颗粒 / 金属拉丝 / 点阵底
        f'<pattern id="{p}-sand" width="13" height="13" patternUnits="userSpaceOnUse">'
        '<rect width="13" height="13" fill="#DCCBA9"/>'
        '<circle cx="3" cy="4" r="1.5" fill="#B99F72"/><circle cx="9" cy="9" r="1.8" fill="#C9AF82"/>'
        '<circle cx="11" cy="3" r="1.1" fill="#A98D5F"/><circle cx="5" cy="11" r="1.2" fill="#EAD9B8"/>'
        '</pattern>'
        f'<pattern id="{p}-brush" width="6" height="5" patternUnits="userSpaceOnUse">'
        '<rect width="6" height="5" fill="none"/>'
        '<path d="M0 1.2 H6 M0 3.6 H6" stroke="#FFFFFF" stroke-width=".8" opacity=".35"/>'
        '</pattern>'
        f'<pattern id="{p}-dots" width="20" height="20" patternUnits="userSpaceOnUse">'
        '<circle cx="2" cy="2" r="1.2" fill="#D8E2E8"/></pattern>'
        f'<filter id="{p}-shadow" x="-30%" y="-30%" width="160%" height="170%">'
        '<feDropShadow dx="0" dy="3" stdDeviation="3.5" flood-color="#22323B" flood-opacity=".16"/>'
        '</filter>'
        '</defs>')


def _stage(p, w, h):
    """整图底：纸面 + 点阵 + 内框。"""
    return (f'<rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="url(#{p}-paper)"/>'
            f'<rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="url(#{p}-dots)" opacity=".5"/>'
            f'<rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="none" '
            f'stroke="#E2D6BE" stroke-width="1.6"/>')


def _title(p, x, y, main, sub, accent=TEAL):
    """标题带：左色标 + 主标题 + 副标题（同一行，互不重叠）。"""
    return (f'<rect x="{x}" y="{y - 20}" width="6" height="30" rx="3" fill="{accent}"/>'
            + txt(x + 16, y, main, fs=20, fill=INK, weight=700, anchor='start')
            + txt(x + 16 + 20 * len(main) + 18, y, sub, fs=13.5, fill=MUT, anchor='start'))


def _card(p, x, y, w, h, accent, part, delay=None, cls=''):
    """带承托感的卡片：投影、顶色条、四角铆钉；可选分阶段高亮描边。"""
    o = [f'<g data-part="{part}">'
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#FFFFFF" '
         f'stroke="#DCE4E9" stroke-width="1.4" filter="url(#{p}-shadow)"/>'
         f'<path d="M {x + 14} {y} h {w - 28} q 14 0 14 14 v 2 h {-w} v -2 q 0 -14 14 -14 Z" '
         f'fill="{accent}" opacity=".16"/>'
         f'<rect x="{x + 14}" y="{y}" width="{w - 28}" height="4" rx="2" fill="{accent}"/>']
    for bx, by in ((x + 10, y + 12), (x + w - 10, y + 12),
                   (x + 10, y + h - 10), (x + w - 10, y + h - 10)):
        o.append(f'<circle cx="{bx}" cy="{by}" r="2.4" fill="#C4D0D8"/>'
                 f'<path d="M {bx - 1.6} {by} h 3.2" stroke="#8FA3AD" stroke-width="1"/>')
    if delay is not None:
        o.append(f'<rect class="{cls}-hl" style="animation-delay:{delay}s" x="{x - 1.5}" '
                 f'y="{y - 1.5}" width="{w + 3}" height="{h + 3}" rx="15" fill="none" '
                 f'stroke="{accent}" stroke-width="3" opacity="0"/>')
    o.append('</g>')
    return ''.join(o)


def _scene(p, x, y, w, h, warm=False):
    """场景底：渐变天空/墙面 + 地面线，器物落在地面上。"""
    fill = f'url(#{p}-warm)' if warm else f'url(#{p}-scene)'
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}"/>'
            f'<path d="M {x + 6} {y + h - 12} h {w - 12}" stroke="#B9C9D2" '
            f'stroke-width="2" stroke-linecap="round" opacity=".8"/>')


def _floor(cx, cy, rx):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{max(4, rx * .14):.0f}" fill="#22323B" opacity=".13"/>'


def _pill(cx, cy, text, accent, fs=13):
    """标注胶囊（白底描边），宽度按字数估算，文字不压图形。"""
    w = 22 + fs * sum(1.0 if ord(c) > 0x2E7F else .58 for c in text)
    return (f'<rect x="{cx - w / 2:.0f}" y="{cy - 12}" width="{w:.0f}" height="24" rx="12" '
            f'fill="#FFFFFF" stroke="{accent}" stroke-width="1.3"/>'
            + txt(cx, cy + fs * .36, text, fs=fs, fill=INK, weight=600))


def _sparks(cx, cy, n=7, r0=10, r1=26, cls=''):
    """火花放射线（锻造/轧制）。"""
    o = []
    for k in range(n):
        a = math.radians(-165 + k * (150 / max(1, n - 1)))
        x1, y1 = cx + r0 * math.cos(a), cy + r0 * math.sin(a) * .7
        x2, y2 = cx + r1 * math.cos(a), cy + r1 * math.sin(a) * .7
        o.append(f'<path class="{cls}" style="animation-delay:{k * .07:.2f}s" '
                 f'd="M {x1:.0f} {y1:.0f} L {x2:.0f} {y2:.0f}" stroke="#F6A83C" '
                 f'stroke-width="2.6" stroke-linecap="round"/>'
                 f'<circle class="{cls}" style="animation-delay:{k * .07:.2f}s" '
                 f'cx="{x2:.0f}" cy="{y2:.0f}" r="2.4" fill="#FFD98A"/>')
    return ''.join(o)


def _flames(cx, base, scale=1.0, cls='', n=5, spread=64):
    o = []
    for k in range(n):
        dx = (k - (n - 1) / 2) * (spread / max(1, n - 1)) if n > 1 else 0
        hh = (34 + (18 if k % 2 == 0 else 6)) * scale
        ww = 11 * scale
        o.append(f'<path class="{cls}" style="animation-delay:{-k * .17:.2f}s" '
                 f'd="M {cx + dx - ww:.0f} {base} q {-ww * .4:.0f} {-hh * .55:.0f} {ww * .2:.0f} {-hh:.0f} '
                 f'q {ww * 1.1:.0f} {hh * .5:.0f} {ww * .8:.0f} {hh:.0f} Z" fill="#F29A3C" opacity=".92"/>'
                 f'<path class="{cls}" style="animation-delay:{-k * .17:.2f}s" '
                 f'd="M {cx + dx - ww * .45:.0f} {base} q 0 {-hh * .4:.0f} {ww * .45:.0f} {-hh * .62:.0f} '
                 f'q {ww * .5:.0f} {hh * .34:.0f} {ww * .45:.0f} {hh * .62:.0f} Z" fill="#FFE9A8"/>')
    return ''.join(o)


def _gear(cx, cy, r, p, teeth=12, hole=9):
    pts = []
    for k in range(teeth * 4):
        a = k * math.pi / (teeth * 2)
        rr = r if k % 4 in (1, 2) else r * .82
        pts.append(f'{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}')
    return (f'<polygon points="{" ".join(pts)}" fill="url(#{p}-steel)" stroke="{STEEL_D}" stroke-width="1.8"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r * .58:.0f}" fill="none" stroke="{STEEL_D}" '
            f'stroke-width="1.4" opacity=".55"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{hole}" fill="#FFFFFF" stroke="{STEEL_D}" stroke-width="2"/>'
            f'<path d="M {cx - r * .5:.0f} {cy - r * .55:.0f} q {r * .5:.0f} {-r * .3:.0f} {r:.0f} 0" '
            f'fill="none" stroke="#FFFFFF" stroke-width="3" opacity=".7" stroke-linecap="round"/>')


def _style(p, extra):
    """分阶段高亮 + 通用动作；extra 为各图专属关键帧。"""
    return ('<style>'
            f'.{p}-hl{{opacity:0;filter:drop-shadow(0 3px 9px rgba(34,50,59,.28));'
            f'animation:{p}-hl 9s cubic-bezier(.22,1,.36,1) infinite}}'
            f'@keyframes {p}-hl{{0%{{opacity:0}}3%,9%{{opacity:1}}13%,100%{{opacity:0}}}}'
            f'.{p}-flame{{transform-box:fill-box;transform-origin:50% 100%;'
            f'filter:drop-shadow(0 0 4px rgba(242,154,60,.85));'
            f'animation:{p}-flame .8s cubic-bezier(.45,.05,.2,1) infinite alternate}}'
            f'@keyframes {p}-flame{{0%{{transform:scaleY(.82) skewX(-4deg)}}'
            f'55%{{transform:scaleY(1.14) skewX(2.5deg)}}100%{{transform:scaleY(.96) skewX(5deg)}}}}'
            f'.{p}-spark{{transform-box:fill-box;transform-origin:center;opacity:0;'
            f'filter:drop-shadow(0 0 3px rgba(246,168,60,.95));'
            f'animation:{p}-spark 1.7s cubic-bezier(.22,1,.36,1) infinite}}'
            f'@keyframes {p}-spark{{0%,38%{{opacity:0;transform:scale(.55)}}'
            f'50%{{opacity:1;transform:scale(1.2)}}74%,100%{{opacity:0;transform:scale(1.55)}}}}'
            f'.{p}-steam{{animation:{p}-steam 2.7s cubic-bezier(.45,.05,.2,1) infinite}}'
            f'@keyframes {p}-steam{{0%{{transform:translate(0,7px);opacity:0}}36%{{opacity:.85}}'
            f'100%{{transform:translate(-2px,-15px);opacity:0}}}}'
            f'.{p}-flow{{animation:{p}-flow 1.7s cubic-bezier(.22,1,.36,1) infinite}}'
            f'@keyframes {p}-flow{{0%,100%{{opacity:.35}}36%,64%{{opacity:1}}}}'
            + extra +
            f'@media (prefers-reduced-motion:reduce){{[class*="{p}-"]{{animation:none!important}}}}'
            '</style>')


# ---------------------------------------------------------------------------
# 5.1 制造的门类与升级
# ---------------------------------------------------------------------------
def _make_icon(kind, cx, cy, p, accent):
    """实物小场景，中心 (cx,cy)，约 84×64，落在地面投影上。"""
    o = [_floor(cx, cy + 30, 38)]
    if kind == 'chip':
        for k in range(-2, 3):
            o.append(f'<path d="M {cx + k * 11} {cy - 22} v -9 M {cx + k * 11} {cy + 22} v 9 '
                     f'M {cx - 22} {cy + k * 11} h -9 M {cx + 22} {cy + k * 11} h 9" '
                     f'stroke="url(#{p}-steel-h)" stroke-width="3.4" stroke-linecap="round"/>')
        o.append(f'<rect x="{cx - 23}" y="{cy - 23}" width="46" height="46" rx="5" '
                 f'fill="#2B3742" stroke="{STEEL_XD}" stroke-width="1.8"/>'
                 f'<rect x="{cx - 23}" y="{cy - 23}" width="46" height="14" rx="5" fill="#FFFFFF" opacity=".14"/>'
                 f'<rect x="{cx - 12}" y="{cy - 12}" width="24" height="24" rx="3" fill="#17303C" '
                 f'stroke="#7FD4DE" stroke-width="1.8"/>'
                 f'<path d="M {cx - 12} {cy} h 24 M {cx} {cy - 12} v 24" stroke="#7FD4DE" '
                 f'stroke-width="1.2" opacity=".7"/>'
                 f'<circle cx="{cx - 16}" cy="{cy - 16}" r="3" fill="#F6C453"/>')
    elif kind == 'car':
        o.append(f'<path d="M {cx - 40} {cy + 16} q -2 -14 12 -17 l 12 -15 q 4 -5 12 -5 h 16 '
                 f'q 8 0 13 6 l 9 11 q 15 3 16 12 q 1 8 -8 8 Z" fill="url(#{p}-alu)" '
                 f'stroke="{accent}" stroke-width="1.8"/>'
                 f'<path d="M {cx - 12} {cy - 17} h 22 l 8 12 h -38 Z" fill="#DFF1FA" stroke="{accent}"/>'
                 f'<path d="M {cx - 38} {cy + 4} h 84" stroke="{accent}" stroke-width="1.4" opacity=".6"/>'
                 f'<circle cx="{cx + 38}" cy="{cy + 2}" r="3.4" fill="#FFE9A8" stroke="{AMBER}"/>')
        for dx in (-24, 24):
            o.append(f'<circle cx="{cx + dx}" cy="{cy + 17}" r="10" fill="#26313A"/>'
                     f'<circle cx="{cx + dx}" cy="{cy + 17}" r="5" fill="url(#{p}-steel)"/>'
                     f'<path d="M {cx + dx - 5} {cy + 17} h 10 M {cx + dx} {cy + 12} v 10" '
                     f'stroke="{STEEL_D}" stroke-width="1.6"/>')
    elif kind == 'ship':
        o.append(f'<path d="M {cx - 42} {cy + 2} h 84 l -11 19 h -60 Z" fill="#8A4B38" '
                 f'stroke="#6E3826" stroke-width="1.8"/>'
                 f'<path d="M {cx - 42} {cy + 9} h 80" stroke="#F2D8C8" stroke-width="2.4" opacity=".8"/>')
        for i, c in enumerate(('#C4667E', '#2A8FB8', '#2C8355', '#E0A52E')):
            x = cx - 38 + i * 17
            o.append(f'<rect x="{x}" y="{cy - 14}" width="15" height="15" fill="{c}"/>'
                     f'<path d="M {x + 4} {cy - 14} v 15 M {x + 10} {cy - 14} v 15" '
                     f'stroke="#22323B" stroke-width="1.2" opacity=".35"/>')
        o.append(f'<rect x="{cx + 27}" y="{cy - 24}" width="14" height="25" fill="#F4F8FA" stroke="{STEEL_D}"/>'
                 f'<path d="M {cx + 29} {cy - 19} h 10 M {cx + 29} {cy - 13} h 10" stroke="{BLUE}" stroke-width="2.6"/>'
                 f'<path d="M {cx - 46} {cy + 27} q 12 -6 23 0 q 12 6 23 0 q 12 -6 23 0 q 12 -6 23 0" '
                 f'fill="none" stroke="{BLUE}" stroke-width="2.4" stroke-linecap="round"/>')
    elif kind == 'gear':
        o.append(f'<g class="{p}-spin">' + _gear(cx - 12, cy, 27, p, teeth=11, hole=8) + '</g>')
        o.append(f'<g class="{p}-spin-r">' + _gear(cx + 24, cy + 13, 16, p, teeth=9, hole=5) + '</g>')
    elif kind == 'flask':
        o.append(f'<path d="M {cx - 8} {cy - 28} h 16 v 15 l 19 30 q 4 8 -6 8 h -42 q -10 0 -6 -8 '
                 f'l 19 -30 Z" fill="url(#{p}-glass)" stroke="{accent}" stroke-width="2"/>'
                 f'<path d="M {cx - 17} {cy + 5} h 34 l 9 15 q 3 5 -5 5 h -42 q -8 0 -5 -5 Z" '
                 f'fill="#4FB3C4" opacity=".85"/>'
                 f'<path d="M {cx - 17} {cy + 5} q 9 -5 17 0 q 9 5 17 0" fill="none" '
                 f'stroke="#BDEAF2" stroke-width="2.4"/>'
                 f'<rect x="{cx - 10}" y="{cy - 32}" width="20" height="6" rx="3" fill="{STEEL_D}"/>')
        for dx, dy, r in ((-8, 15, 3.6), (6, 19, 2.8), (1, 10, 2.2), (-3, -2, 2)):
            o.append(f'<circle class="{p}-bub" style="animation-delay:{dx * .09:.2f}s" '
                     f'cx="{cx + dx}" cy="{cy + dy}" r="{r}" fill="#FFFFFF" opacity=".9"/>')
    elif kind == 'food':
        o.append(f'<path d="M {cx - 36} {cy + 20} q -6 -32 36 -32 q 42 0 36 32 q -36 9 -72 0 Z" '
                 f'fill="#E8B96F" stroke="#B97F45" stroke-width="2"/>'
                 f'<path d="M {cx - 32} {cy + 6} q 32 -14 64 0" fill="none" stroke="#F6D9A8" '
                 f'stroke-width="5" opacity=".8" stroke-linecap="round"/>')
        for dx in (-19, 0, 19):
            o.append(f'<path d="M {cx + dx - 7} {cy - 3} q 7 -7 14 0" fill="none" '
                     f'stroke="#B97F45" stroke-width="2.4" stroke-linecap="round"/>')
        o.append(f'<path d="M {cx + 30} {cy + 22} q 6 -22 2 -38" fill="none" stroke="#C9A24A" stroke-width="2.6"/>')
        for k in range(4):
            o.append(f'<ellipse cx="{cx + 27 + (k % 2) * 8}" cy="{cy - 16 + k * 8}" rx="6" ry="3.4" '
                     f'fill="#E3C26B" stroke="#C9A24A" transform="rotate({-32 if k % 2 else 32} '
                     f'{cx + 27 + (k % 2) * 8} {cy - 16 + k * 8})"/>')
    elif kind == 'shirt':
        o.append(f'<path d="M {cx - 14} {cy - 26} q 14 9 28 0 l 21 14 l -12 14 l -7 -5 v 29 '
                 f'h -32 v -29 l -7 5 l -12 -14 Z" fill="#BFE3D2" stroke="{accent}" stroke-width="2"/>'
                 f'<path d="M {cx - 14} {cy - 26} q 14 9 28 0" fill="none" stroke="{accent}" stroke-width="3"/>'
                 f'<path d="M {cx - 16} {cy + 20} h 32 M {cx - 16} {cy + 13} h 32" stroke="{accent}" '
                 f'stroke-width="1.4" stroke-dasharray="4 3" opacity=".75"/>'
                 f'<circle cx="{cx}" cy="{cy - 2}" r="9" fill="#FFFFFF" opacity=".55"/>'
                 f'<path d="M {cx - 6} {cy - 2} q 6 -7 12 0 q -6 7 -12 0" fill="none" stroke="{accent}" stroke-width="1.8"/>')
    elif kind == 'pill':
        o.append(f'<g transform="rotate(-30 {cx - 8} {cy - 4})">'
                 f'<rect x="{cx - 40}" y="{cy - 16}" width="64" height="24" rx="12" fill="#F7D3DD" '
                 f'stroke="{accent}" stroke-width="1.8"/>'
                 f'<path d="M {cx - 8} {cy - 16} h 20 a 12 12 0 0 1 0 24 h -20 Z" fill="#E88CA0"/>'
                 f'<path d="M {cx - 34} {cy - 9} h 22" stroke="#FFFFFF" stroke-width="4" '
                 f'stroke-linecap="round" opacity=".8"/></g>'
                 f'<circle cx="{cx + 27}" cy="{cy + 15}" r="12" fill="#FFFFFF" stroke="{STEEL_D}" stroke-width="1.8"/>'
                 f'<path d="M {cx + 18} {cy + 15} h 18" stroke="{STEEL_D}" stroke-width="2"/>'
                 f'<path d="M {cx + 20} {cy + 8} q 7 -4 13 0" fill="none" stroke="#DCE4E9" stroke-width="2.4"/>')
    return ''.join(o)


def fig_makecat(w=1000, h=400):
    p = 'mk5'
    extra = (
        f'.{p}-spin{{transform-box:fill-box;transform-origin:center;animation:{p}-spin 7s linear infinite}}'
        f'.{p}-spin-r{{transform-box:fill-box;transform-origin:center;animation:{p}-spin-r 4.6s linear infinite}}'
        f'@keyframes {p}-spin{{to{{transform:rotate(360deg)}}}}'
        f'@keyframes {p}-spin-r{{to{{transform:rotate(-360deg)}}}}'
        f'.{p}-bub{{animation:{p}-bub 2.2s cubic-bezier(.45,.05,.2,1) infinite}}'
        f'@keyframes {p}-bub{{0%{{transform:translateY(4px);opacity:.35}}'
        f'55%{{opacity:.95}}100%{{transform:translateY(-9px);opacity:.25}}}}'
        f'.{p}-node{{transform-box:fill-box;transform-origin:center;'
        f'animation:{p}-node 4.8s cubic-bezier(.34,1.4,.5,1) infinite}}'
        f'@keyframes {p}-node{{0%,100%{{transform:scale(1)}}12%{{transform:scale(1.09)}}26%{{transform:scale(1)}}}}')
    b = [defs(TEAL, BLUE, AMBER, GREEN, PURPLE, RED, GRAY), _material_defs(p),
         _style(p, extra), _stage(p, w, h)]
    b.append(_title(p, 32, 40, '制造的门类', '把原材料转化为人类所需产品的工程技术', TEAL))
    b.append(_pill(884, 31, '原材料 → 产品', TEAL, fs=13.5))
    cats = [('电子制造', '芯片 · 手机', 'chip', BLUE), ('汽车制造', '整车 · 零部件', 'car', TEAL),
            ('船舶制造', '船体 · 配套', 'ship', '#2A8FB8'), ('机械制造', '机床 · 农机', 'gear', STEEL_D),
            ('化学制造', '化肥 · 药品', 'flask', GREEN), ('食品制造', '粮油 · 饮料', 'food', AMBER),
            ('纺织制造', '纱线 · 成衣', 'shirt', '#2C8355'), ('医药制造', '制剂 · 器械', 'pill', RED)]
    for i, (name, ex, kind, col) in enumerate(cats):
        x = 32 + (i % 4) * 238
        y = 60 + (i // 4) * 106
        b.append(_card(p, x, y, 224, 94, col, name, delay=i * 1.0, cls=p))
        b.append(_scene(p, x + 10, y + 10, 96, 74))
        b.append(f'<g data-part="{name}">' + _make_icon(kind, x + 58, y + 45, p, col) + '</g>')
        b.append(txt(x + 118, y + 40, name, fs=16.5, fill=INK, weight=700, anchor='start'))
        b.append(txt(x + 118, y + 66, ex, fs=13, fill=MUT, anchor='start'))
    # 底部：共同流程（左）与升级路径（右），两区不重叠
    b.append(_card(p, 32, 282, 548, 92, TEAL, '共同流程'))
    b.append(txt(52, 310, '共同流程', fs=15, fill=TEAL, weight=700, anchor='start'))
    for i, step in enumerate(('设计', '选材', '加工', '检验')):
        cx = 112 + i * 128
        b.append(f'<g class="{p}-node" style="animation-delay:{i * 1.2}s" data-part="{step}">'
                 f'<circle cx="{cx}" cy="342" r="21" fill="{TEAL if i == 3 else "#E6F2F4"}" '
                 f'stroke="{TEAL}" stroke-width="1.8"/>'
                 + txt(cx, 348, step, fs=14.5, fill='#FFFFFF' if i == 3 else TEAL, weight=700) + '</g>')
        if i < 3:
            b.append(f'<g class="{p}-flow" style="animation-delay:{i * 1.2}s">'
                     + arrow(cx + 26, 342, cx + 100, 342, color=TEAL, w=2.6) + '</g>')
    b.append(_card(p, 596, 282, 372, 92, AMBER, '从制造大国到制造强国'))
    b.append(txt(616, 310, '从制造大国到制造强国', fs=15, fill=AMBER, weight=700, anchor='start'))
    b.append(txt(782, 338, '规模大 · 门类全 → 自主可控 → 智能绿色', fs=13.5, fill=INK, weight=600))
    b.append(txt(782, 362, '手撕钢 0.015 mm · 9000 t 一体化压铸 · 增材制造', fs=13, fill=MUT))
    return svg(w, h, ''.join(b))


# ---------------------------------------------------------------------------
# 5.2 金属制品的制造：成型（固态受压）与铸造（液态充型）
# ---------------------------------------------------------------------------
def _mt_scene(kind, x, y, w, h, p):
    """单张工艺卡的场景：(x,y,w,h) 为场景框，器物落在框内地面线上。"""
    cx, fl = x + w / 2, y + h - 12          # 地面线
    o = [_scene(p, x, y, w, h)]
    if kind == 'roll':  # 轧制：机架轴承座 + 上下轧辊 + 板坯由厚变薄
        o.append(_floor(cx, fl + 4, w * .42))
        for sx in (x + 16, x + w - 16):     # 机架立柱
            o.append(f'<rect x="{sx - 7}" y="{y + 6}" width="14" height="{h - 18}" rx="3" '
                     f'fill="{STEEL_XD}"/><circle cx="{sx}" cy="{y + 14}" r="3" fill="#C4D0D8"/>'
                     f'<circle cx="{sx}" cy="{fl - 6}" r="3" fill="#C4D0D8"/>')
        mid = y + h / 2 - 2
        o.append(f'<g class="{p}-feed"><path d="M {x + 8} {mid - 8} h {w * .42:.0f} '
                 f'l {w * .5:.0f} 5 h {w * .34:.0f}" fill="none" stroke="url(#{p}-hot)" '
                 f'stroke-width="15" stroke-linejoin="round"/>'
                 f'<path d="M {x + 10} {mid - 13} h {w * .4:.0f}" stroke="#FFE9A8" '
                 f'stroke-width="3" opacity=".85"/></g>')
        for dy, cls in ((-21, f'{p}-spin'), (19, f'{p}-spin-r')):
            o.append(f'<g class="{cls}"><circle cx="{cx - 4}" cy="{mid + dy}" r="17" '
                     f'fill="url(#{p}-steel)" stroke="{STEEL_D}" stroke-width="1.8"/>'
                     f'<path d="M {cx - 19} {mid + dy} h 30 M {cx - 4} {mid + dy - 15} v 30" '
                     f'stroke="{STEEL_D}" stroke-width="2.2" opacity=".6"/>'
                     f'<circle cx="{cx - 4}" cy="{mid + dy}" r="4.4" fill="{STEEL_XD}"/></g>')
        o.append(_sparks(cx + 16, mid + 4, n=5, r0=6, r1=20, cls=f'{p}-spark'))
        o.append(f'<g class="{p}-flow">' + arrow(x + w - 44, y + 14, x + w - 22, y + 14,
                                                 color=AMBER, w=2.6) + '</g>')
    elif kind == 'extrude':  # 挤压：液压缸冲头 + 红热坯料 + 模具 + 型材
        mid = y + h / 2 - 2
        o.append(_floor(cx, fl + 4, w * .44))
        o.append(f'<rect x="{x + 8}" y="{mid - 17}" width="34" height="34" rx="5" '
                 f'fill="{STEEL_XD}"/><path d="M {x + 14} {mid - 17} v 34 M {x + 24} {mid - 17} v 34" '
                 f'stroke="#5E6E7A" stroke-width="2.4"/>'
                 f'<g class="{p}-feed"><rect x="{x + 42}" y="{mid - 6}" width="16" height="12" '
                 f'fill="url(#{p}-steel-h)"/>'
                 f'<rect x="{x + 58}" y="{mid - 15}" width="34" height="30" rx="5" '
                 f'fill="url(#{p}-hot)" stroke="#9E3B1E" stroke-width="1.4"/>'
                 f'<path d="M {x + 64} {mid - 9} h 22" stroke="#FFE9A8" stroke-width="3" opacity=".9"/></g>'
                 f'<path d="M {x + 94} {mid - 24} h 16 v 15 h -7 v 18 h 7 v 15 h -16 Z" '
                 f'fill="{STEEL_XD}"/><circle cx="{x + 102}" cy="{mid - 18}" r="2.6" fill="#C4D0D8"/>'
                 f'<circle cx="{x + 102}" cy="{mid + 18}" r="2.6" fill="#C4D0D8"/>')
        ex = x + 110
        o.append(f'<g class="{p}-feed"><path d="M {ex} {mid - 7} h {w - 118} M {ex} {mid + 7} '
                 f'h {w - 118} M {x + w - 14} {mid - 7} v 14" fill="none" '
                 f'stroke="url(#{p}-alu)" stroke-width="6"/>'
                 f'<path d="M {ex} {mid - 9} h {w - 118}" stroke="#FFFFFF" stroke-width="2" opacity=".9"/></g>')
    elif kind == 'draw':  # 拉拔：放线盘 + 拉丝模 + 收线鼓轮，铜丝由粗变细
        mid = y + h / 2 - 4
        o.append(_floor(cx, fl + 4, w * .44))
        o.append(f'<g class="{p}-spin"><circle cx="{x + 26}" cy="{mid}" r="19" fill="none" '
                 f'stroke="url(#{p}-copper)" stroke-width="7"/>'
                 f'<circle cx="{x + 26}" cy="{mid}" r="11" fill="none" stroke="#A85A28" stroke-width="3"/>'
                 f'<path d="M {x + 26} {mid - 19} v 38 M {x + 7} {mid} h 38" stroke="{STEEL_D}" '
                 f'stroke-width="2" opacity=".55"/></g>'
                 f'<path d="M {x + 26} {mid + 19} v {fl - mid - 19}" stroke="{STEEL_XD}" stroke-width="5"/>'
                 f'<path d="M {x + 45} {mid - 6} h 22" stroke="url(#{p}-copper)" stroke-width="9" '
                 f'stroke-linecap="round"/>'
                 f'<path d="M {x + 68} {mid - 22} h 18 l -7 16 h -4 l -7 -16 Z '
                 f'M {x + 68} {mid + 22} h 18 l -7 -16 h -4 l -7 16 Z" fill="{STEEL_XD}"/>'
                 f'<rect x="{x + 66}" y="{fl - 8}" width="22" height="8" fill="{STEEL_XD}"/>'
                 f'<g class="{p}-feed"><path d="M {x + 86} {mid} h {w - 128}" '
                 f'stroke="url(#{p}-copper)" stroke-width="3" stroke-linecap="round"/></g>'
                 f'<g class="{p}-spin"><rect x="{x + w - 40}" y="{mid - 20}" width="26" height="40" '
                 f'rx="5" fill="url(#{p}-steel)" stroke="{STEEL_D}" stroke-width="1.6"/>'
                 f'<path d="M {x + w - 40} {mid - 12} h 26 M {x + w - 40} {mid} h 26 '
                 f'M {x + w - 40} {mid + 12} h 26" stroke="#A85A28" stroke-width="2.6"/></g>')
    elif kind == 'forge':  # 锻造：导轨锻锤 + 砧座 + 红热坯料 + 火花
        o.append(_floor(cx, fl + 4, w * .4))
        for sx in (cx - 58, cx + 58):
            o.append(f'<rect x="{sx - 5}" y="{y + 4}" width="10" height="{h - 16}" rx="3" '
                     f'fill="{STEEL_XD}"/>')
        o.append(f'<g class="{p}-hammer"><rect x="{cx - 52}" y="{y + 8}" width="104" height="24" '
                 f'rx="5" fill="url(#{p}-steel)" stroke="{STEEL_D}" stroke-width="1.8"/>'
                 f'<rect x="{cx - 52}" y="{y + 8}" width="104" height="24" rx="5" fill="url(#{p}-brush)"/>'
                 f'<rect x="{cx - 12}" y="{y + 2}" width="24" height="8" fill="{STEEL_XD}"/></g>'
                 f'<rect x="{cx - 46}" y="{fl - 26}" width="92" height="15" rx="6" '
                 f'fill="url(#{p}-hot)" stroke="#9E3B1E" stroke-width="1.4"/>'
                 f'<path d="M {cx - 38} {fl - 22} h 76" stroke="#FFE9A8" stroke-width="3" opacity=".9"/>'
                 f'<path d="M {cx - 34} {fl - 11} h 68 l 12 11 h -92 Z" fill="{STEEL_XD}"/>'
                 f'<rect x="{cx - 52}" y="{fl}" width="104" height="6" rx="3" fill="{STEEL_D}"/>')
        o.append(_sparks(cx - 40, fl - 20, n=4, r0=5, r1=22, cls=f'{p}-spark'))
        o.append(_sparks(cx + 40, fl - 20, n=4, r0=5, r1=22, cls=f'{p}-spark'))
    elif kind == 'stamp':  # 冲压：压力机机架 + 凸模 + 板料 + 凹模
        o.append(_floor(cx, fl + 4, w * .44))
        for sx in (x + 18, x + w - 18):
            o.append(f'<rect x="{sx - 8}" y="{y + 4}" width="16" height="{h - 14}" rx="4" '
                     f'fill="{STEEL_XD}"/><circle cx="{sx}" cy="{y + 13}" r="3" fill="#C4D0D8"/>')
        o.append(f'<rect x="{x + 10}" y="{y + 4}" width="{w - 20}" height="13" rx="4" fill="{STEEL_XD}"/>'
                 f'<g class="{p}-punch"><rect x="{cx - 30}" y="{y + 17}" width="60" height="12" '
                 f'fill="url(#{p}-steel)" stroke="{STEEL_D}"/>'
                 f'<path d="M {cx - 24} {y + 29} h 48 l -8 15 h -32 Z" fill="url(#{p}-steel-h)" '
                 f'stroke="{STEEL_D}" stroke-width="1.4"/></g>'
                 f'<path d="M {x + 26} {fl - 20} h {w / 2 - 52:.0f} l 12 13 h 28 l 12 -13 '
                 f'h {w / 2 - 52:.0f}" fill="none" stroke="url(#{p}-alu)" stroke-width="6" '
                 f'stroke-linejoin="round"/>'
                 f'<path d="M {x + 22} {fl - 6} h {w / 2 - 46:.0f} v -8 h 8 l 10 11 h 20 l 10 -11 '
                 f'h 8 v 8 h {w / 2 - 46:.0f} v 8 h {-w + 44} Z" fill="{STEEL_D}"/>')
    elif kind == 'melt':  # 熔化：熔炉炉体 + 炉口熔液 + 火焰 + 烟气
        o.append(_floor(cx, fl + 4, w * .36))
        o.append(f'<path d="M {cx - 52} {fl} l 10 -52 h 84 l 10 52 Z" fill="#6E4A34" '
                 f'stroke="#4E3222" stroke-width="2"/>'
                 f'<path d="M {cx - 46} {fl - 16} h 92 M {cx - 43} {fl - 32} h 86" stroke="#4E3222" '
                 f'stroke-width="2" opacity=".6"/>'
                 f'<path d="M {cx - 30} {fl} v -14 M {cx} {fl} v -14 M {cx + 30} {fl} v -14" '
                 f'stroke="#4E3222" stroke-width="2" opacity=".45"/>'
                 f'<ellipse cx="{cx}" cy="{fl - 52}" rx="42" ry="9" fill="{STEEL_XD}"/>'
                 f'<ellipse cx="{cx}" cy="{fl - 53}" rx="36" ry="7" fill="url(#{p}-melt)"/>'
                 f'<ellipse cx="{cx - 12}" cy="{fl - 55}" rx="13" ry="2.6" fill="#FFF3C4" opacity=".95"/>')
        o.append(_flames(cx, fl - 54, scale=.72, cls=f'{p}-flame', n=5, spread=56))
        for k, dx in enumerate((-30, 26)):
            o.append(f'<path class="{p}-steam" style="animation-delay:{-k * .9:.2f}s" '
                     f'd="M {cx + dx} {y + 16} q -6 -8 0 -14" fill="none" stroke="{GRAY}" '
                     f'stroke-width="2.4" stroke-linecap="round"/>')
    elif kind == 'pour':  # 浇注：浇包倾倒 + 金属液流 + 砂型浇口
        o.append(_floor(cx, fl + 4, w * .44))
        o.append(f'<g transform="rotate(24 {cx - 52} {y + 22})">'
                 f'<path d="M {cx - 82} {y + 6} h 60 l -9 40 h -42 Z" fill="{STEEL_XD}"/>'
                 f'<ellipse cx="{cx - 52}" cy="{y + 7}" rx="30" ry="6" fill="url(#{p}-melt)"/>'
                 f'<path d="M {cx - 76} {y + 20} h 48" stroke="#5E6E7A" stroke-width="3"/></g>'
                 f'<path d="M {cx - 88} {y + 2} l -16 -8" stroke="{STEEL_XD}" stroke-width="6" '
                 f'stroke-linecap="round"/>'
                 f'<path class="{p}-pour" d="M {cx - 18} {y + 30} q 6 18 2 {fl - y - 52}" '
                 f'fill="none" stroke="url(#{p}-melt)" stroke-width="6" stroke-linecap="round"/>')
        for k in range(3):
            o.append(f'<circle class="{p}-drop" style="animation-delay:{k * .34:.2f}s" '
                     f'cx="{cx - 14}" cy="{y + 34}" r="3.4" fill="#F29A3C"/>')
        o.append(f'<rect x="{cx - 34}" y="{fl - 30}" width="118" height="30" rx="4" '
                 f'fill="url(#{p}-sand)" stroke="#8C7A5B" stroke-width="1.8"/>'
                 f'<path d="M {cx - 24} {fl - 30} h 14 l -4 12 h -6 Z" fill="#F29A3C"/>'
                 f'<path d="M {cx + 8} {fl - 18} h 52 M {cx + 34} {fl - 18} v 12" '
                 f'stroke="#F29A3C" stroke-width="5" opacity=".85"/>'
                 f'<rect x="{cx - 40}" y="{fl}" width="130" height="6" rx="3" fill="{STEEL_D}"/>')
        o.append(_sparks(cx - 14, fl - 30, n=5, r0=5, r1=18, cls=f'{p}-spark'))
    elif kind == 'solid':  # 凝固：砂型剖面 + 铸件由亮转暗 + 蒸汽
        o.append(_floor(cx, fl + 4, w * .4))
        o.append(f'<rect x="{cx - 66}" y="{y + 12}" width="132" height="{h - 24}" rx="6" '
                 f'fill="url(#{p}-sand)" stroke="#8C7A5B" stroke-width="2"/>'
                 f'<path d="M {cx - 66} {y + 12 + (h - 24) / 2:.0f} h 132" stroke="#8C7A5B" '
                 f'stroke-width="1.6" stroke-dasharray="6 4" opacity=".7"/>'
                 f'<path class="{p}-cool" d="M {cx - 40} {fl - 12} v -34 h 26 v 18 h 54 v 16 Z" '
                 f'fill="url(#{p}-hot)" stroke="#9E3B1E" stroke-width="1.6"/>'
                 f'<path d="M {cx - 8} {y + 12} v 14" stroke="#F29A3C" stroke-width="7"/>')
        for k, dx in enumerate((-44, 0, 44)):
            o.append(f'<path class="{p}-steam" style="animation-delay:{-k * .8:.2f}s" '
                     f'd="M {cx + dx} {y + 8} q -6 -7 0 -13" fill="none" stroke="{BLUE}" '
                     f'stroke-width="2.4" stroke-linecap="round"/>')
    elif kind == 'demold':  # 脱模：齿轮铸件 + 破碎砂块
        o.append(_floor(cx, fl + 4, w * .42))
        o.append(f'<g class="{p}-pop">' + _gear(cx, y + h / 2 - 6, 30, p, teeth=12, hole=9) + '</g>')
        for dx, s in ((-72, 15), (-44, 11), (46, 12), (74, 16)):
            o.append(f'<path d="M {cx + dx - s} {fl + 2} l {s} {-s} l {s} {s} Z" '
                     f'fill="url(#{p}-sand)" stroke="#8C7A5B" stroke-width="1.4"/>')
        o.append(_sparks(cx + 34, y + 16, n=3, r0=3, r1=12, cls=f'{p}-spark'))
    return ''.join(o)


def fig_metal(w=1000, h=492):
    p = 'mt5'
    extra = (
        f'.{p}-spin{{transform-box:fill-box;transform-origin:center;animation:{p}-spin 2.8s linear infinite}}'
        f'.{p}-spin-r{{transform-box:fill-box;transform-origin:center;animation:{p}-spin-r 2.8s linear infinite}}'
        f'@keyframes {p}-spin{{to{{transform:rotate(360deg)}}}}'
        f'@keyframes {p}-spin-r{{to{{transform:rotate(-360deg)}}}}'
        f'.{p}-feed{{animation:{p}-feed 3s cubic-bezier(.45,.05,.2,1) infinite}}'
        f'@keyframes {p}-feed{{0%,16%{{transform:translateX(-4px)}}52%,74%{{transform:translateX(6px)}}'
        f'100%{{transform:translateX(-4px)}}}}'
        f'.{p}-hammer{{animation:{p}-hammer 1.7s cubic-bezier(.45,.05,.2,1) infinite}}'
        f'.{p}-punch{{animation:{p}-hammer 2.2s cubic-bezier(.45,.05,.2,1) infinite}}'
        f'@keyframes {p}-hammer{{0%,30%{{transform:translateY(-6px)}}44%{{transform:translateY(7px)}}'
        f'54%,66%{{transform:translateY(6px)}}88%,100%{{transform:translateY(-6px)}}}}'
        f'.{p}-pour{{stroke-dasharray:8 6;filter:drop-shadow(0 0 3px rgba(242,154,60,.9));'
        f'animation:{p}-pour .75s linear infinite}}'
        f'@keyframes {p}-pour{{to{{stroke-dashoffset:-14}}}}'
        f'.{p}-drop{{filter:drop-shadow(0 0 3px rgba(242,154,60,.9));'
        f'animation:{p}-drop 1.05s cubic-bezier(.5,0,.8,.4) infinite}}'
        f'@keyframes {p}-drop{{0%{{transform:translateY(0);opacity:0}}22%{{opacity:1}}'
        f'80%{{transform:translateY(26px);opacity:.95}}100%{{transform:translateY(32px);opacity:0}}}}'
        f'.{p}-cool{{animation:{p}-cool 4.5s cubic-bezier(.45,.05,.2,1) infinite}}'
        f'@keyframes {p}-cool{{0%,22%{{opacity:1}}62%,88%{{opacity:.55}}100%{{opacity:1}}}}'
        f'.{p}-pop{{transform-box:fill-box;transform-origin:center;'
        f'animation:{p}-pop 4.5s cubic-bezier(.34,1.4,.5,1) infinite}}'
        f'@keyframes {p}-pop{{0%,70%{{transform:scale(.96) rotate(-2deg)}}82%{{transform:scale(1.06) rotate(2deg)}}'
        f'92%,100%{{transform:scale(.96) rotate(-2deg)}}}}')
    b = [defs(AMBER, BLUE, RED, GREEN, TEAL, GRAY), _material_defs(p),
         _style(p, extra), _stage(p, w, h)]
    b.append(_title(p, 24, 40, '金属制品的制造', '成型靠压力变形 · 铸造靠液态充型', AMBER))
    b.append(txt(24, 72, '成型：固态金属受压永久变形', fs=15, fill=AMBER, weight=700, anchor='start'))
    b.append(txt(540, 72, '铸造：液态金属充型凝固', fs=15, fill=RED, weight=700, anchor='start'))
    forming = [('轧制', '钢板 · 钢轨', 'roll'), ('挤压', '铝合金型材', 'extrude'),
               ('拉拔', '铜丝 · 钢丝', 'draw'), ('锻造', '曲轴 · 马蹄铁', 'forge'),
               ('冲压', '车身覆盖件', 'stamp')]
    for i, (name, ex, kind) in enumerate(forming):
        if i < 3:
            x, y, cw = 24 + i * 170, 84, 160
        else:
            x, y, cw = 24 + (i - 3) * 255, 220, 245
        b.append(_card(p, x, y, cw, 128, AMBER, name, delay=i * 1.0, cls=p))
        b.append(txt(x + 16, y + 25, name, fs=15.5, fill=INK, weight=700, anchor='start'))
        b.append(f'<g data-part="{name}">' + _mt_scene(kind, x + 10, y + 34, cw - 20, 62, p) + '</g>')
        b.append(_pill(x + cw / 2, y + 112, ex, AMBER))
    casting = [('熔化', '铁水 · 铝液', 'melt'), ('浇注', '注入砂型', 'pour'),
               ('凝固', '冷却成形', 'solid'), ('脱模', '得到铸件', 'demold')]
    for i, (name, ex, kind) in enumerate(casting):
        x = 540 + (i % 2) * 223
        y = 84 + (i // 2) * 136
        b.append(_card(p, x, y, 213, 128, RED, name, delay=5 + i * 1.0, cls=p))
        b.append(txt(x + 16, y + 25, f'{i + 1} · {name}', fs=15.5, fill=INK, weight=700, anchor='start'))
        b.append(f'<g data-part="{name}">' + _mt_scene(kind, x + 10, y + 34, 193, 62, p) + '</g>')
        b.append(_pill(x + 106, y + 112, ex, RED))
    # 底部对比条：三栏分区
    b.append(_card(p, 24, 362, 952, 112, TEAL, '成型与铸造怎样选'))
    cols = [('成型', '固态受压变形', '适合型材、板材、锻件', AMBER),
            ('铸造', '液态充型凝固', '适合形状复杂的构件', RED),
            ('怎样选', '看形状 · 批量 · 性能', '一体化压铸把几十个零件合成一件', TEAL)]
    for i, (t, s1, s2, col) in enumerate(cols):
        x = 24 + i * 318
        if i:
            b.append(f'<path d="M {x} 378 v 80" stroke="{LINE}" stroke-width="2"/>')
        b.append(f'<circle cx="{x + 34}" cy="392" r="13" fill="{col}"/>'
                 + txt(x + 34, 398, str(i + 1), fs=14, fill='#FFFFFF', weight=700)
                 + txt(x + 56, 398, t, fs=16, fill=INK, weight=700, anchor='start')
                 + txt(x + 34, 428, s1, fs=14, fill=col, weight=600, anchor='start')
                 + txt(x + 34, 454, s2, fs=13.5, fill=MUT, anchor='start'))
    return svg(w, h, ''.join(b))


# ---------------------------------------------------------------------------
# 5.2 塑料品的制造：热塑/热固的分子结构与四种成型
# ---------------------------------------------------------------------------
def _chain(x, y, n, p, cls, delay, bead='bead', col=BLUE):
    """一条线型高分子链：波浪骨架 + 珠粒单体。"""
    pts, beads = [], []
    for k in range(n):
        px, py = x + k * 27, y + (8 if k % 2 else -8)
        pts.append(f'{px},{py}')
        beads.append(f'<circle cx="{px}" cy="{py}" r="6" fill="url(#{p}-{bead})" '
                     f'stroke="{col}" stroke-width="1.2"/>')
    return (f'<g class="{cls}" style="animation-delay:{delay}s">'
            f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" '
            f'stroke-width="3.4" stroke-linejoin="round" stroke-linecap="round"/>'
            + ''.join(beads) + '</g>')


def _pl_scene(kind, x, y, w, h, p):
    cx, fl = x + w / 2, y + h - 12
    o = [_scene(p, x, y, w, h)]
    if kind == 'press':  # 模压：压力机 + 加热压板 + 粉料压成盘件
        o.append(_floor(cx, fl + 4, w * .4))
        for sx in (cx - 92, cx + 92):
            o.append(f'<rect x="{sx - 9}" y="{y + 4}" width="18" height="{h - 14}" rx="4" '
                     f'fill="{STEEL_XD}"/><circle cx="{sx}" cy="{y + 14}" r="3.2" fill="#C4D0D8"/>')
        o.append(f'<rect x="{cx - 101}" y="{y + 4}" width="202" height="14" rx="4" fill="{STEEL_XD}"/>'
                 f'<g class="{p}-press"><rect x="{cx - 64}" y="{y + 18}" width="128" height="17" rx="4" '
                 f'fill="url(#{p}-steel)" stroke="{STEEL_D}" stroke-width="1.6"/>'
                 f'<path d="M {cx - 48} {y + 26} h 96" stroke="#F29A3C" stroke-width="3.4" '
                 f'stroke-dasharray="7 6"/></g>'
                 f'<path d="M {cx - 78} {fl - 24} h 156 v 24 h -156 Z" fill="{STEEL_D}"/>'
                 f'<path d="M {cx - 58} {fl - 24} h 116 v 10 h -116 Z" fill="url(#{p}-polymer)"/>')
        for k in range(9):  # 粉粒料
            gx = cx - 48 + k * 12
            o.append(f'<circle cx="{gx}" cy="{fl - 29 - (k % 3) * 3}" r="3.2" fill="#F6C453" '
                     f'stroke="{AMBER}" stroke-width=".8"/>')
        o.append(_flames(cx - 84, fl - 2, scale=.4, cls=f'{p}-flame', n=2, spread=18))
        o.append(_flames(cx + 84, fl - 2, scale=.4, cls=f'{p}-flame', n=2, spread=18))
    elif kind == 'extrude':  # 挤出：料斗粒料 + 螺杆机筒加热圈 + 口模 + 管材入冷却水槽
        mid = y + h / 2 + 4
        o.append(_floor(cx, fl + 4, w * .46))
        o.append(f'<path d="M {x + 34} {y + 4} h 52 l -12 30 h -28 Z" fill="url(#{p}-steel)" '
                 f'stroke="{STEEL_D}" stroke-width="1.6"/>'
                 f'<ellipse cx="{x + 60}" cy="{y + 6}" rx="24" ry="4.6" fill="#F6C453"/>')
        for k in range(4):
            o.append(f'<circle class="{p}-pellet" style="animation-delay:{-k * .5:.2f}s" '
                     f'cx="{x + 48 + k * 9}" cy="{y + 18}" r="4" fill="{GREEN}" stroke="#1E5C3C"/>')
        o.append(f'<rect x="{x + 22}" y="{mid - 21}" width="158" height="42" rx="10" '
                 f'fill="url(#{p}-steel)" stroke="{STEEL_D}" stroke-width="1.8"/>')
        for k in range(4):  # 加热圈
            hx = x + 40 + k * 38
            o.append(f'<rect x="{hx}" y="{mid - 21}" width="13" height="42" fill="#E07B39" opacity=".55"/>')
        threads = ''.join(f'<path d="M {x + 30 + k * 21} {mid + 16} l 13 -32" '
                          f'stroke="{STEEL_XD}" stroke-width="4"/>' for k in range(8))
        o.append(f'<clipPath id="{p}-barrel"><rect x="{x + 24}" y="{mid - 19}" '
                 f'width="154" height="38" rx="9"/></clipPath>'
                 f'<g clip-path="url(#{p}-barrel)"><g class="{p}-screw">{threads}</g></g>'
                 f'<path d="M {x + 180} {mid - 16} h 24 l 10 16 l -10 16 h -24 Z" fill="{STEEL_XD}"/>'
                 f'<path class="{p}-out" d="M {x + 214} {mid - 8} h 62 M {x + 214} {mid + 8} h 62" '
                 f'stroke="{GREEN}" stroke-width="6.4"/>'
                 f'<ellipse cx="{x + 278}" cy="{mid}" rx="6.4" ry="11" fill="#CDE8DA" '
                 f'stroke="{GREEN}" stroke-width="2.2"/>'
                 f'<path d="M {x + 216} {fl - 6} h 66 l -6 10 h -54 Z" fill="#BDE0F2" '
                 f'stroke="{BLUE}" stroke-width="1.4" opacity=".9"/>'
                 f'<rect x="{x + 40}" y="{mid + 21}" width="12" height="{fl - mid - 21}" fill="{STEEL_XD}"/>'
                 f'<rect x="{x + 150}" y="{mid + 21}" width="12" height="{fl - mid - 21}" fill="{STEEL_XD}"/>')
    elif kind == 'inject':  # 注射：注射机喷嘴 + 合模模具 + 熔体充填型腔 + 成型杯
        mid = y + h / 2
        o.append(_floor(cx, fl + 4, w * .46))
        o.append(f'<rect x="{x + 16}" y="{mid - 28}" width="104" height="56" rx="10" '
                 f'fill="url(#{p}-steel)" stroke="{STEEL_D}" stroke-width="1.8"/>')
        for k in range(4):
            sx = x + 32 + k * 22
            o.append(f'<path d="M {sx} {mid + 20} l 11 -40" stroke="{STEEL_XD}" stroke-width="3.6"/>')
        o.append(f'<path d="M {x + 120} {mid - 9} l 30 9 l -30 9 Z" fill="{STEEL_XD}"/>'
                 f'<rect x="{x + 152}" y="{y + 6}" width="56" height="{h - 18}" rx="5" '
                 f'fill="#DCEBF7" stroke="{BLUE}" stroke-width="1.8"/>'
                 f'<rect x="{x + 210}" y="{y + 6}" width="56" height="{h - 18}" rx="5" '
                 f'fill="#EDF3F8" stroke="{BLUE}" stroke-width="1.8"/>'
                 f'<path d="M {x + 208} {y + 6} v {h - 18}" stroke="{BLUE}" stroke-width="2.6"/>'
                 f'<path class="{p}-fill" d="M {x + 166} {mid - 26} h 86 v 52 h -86 Z" '
                 f'fill="url(#{p}-polymer)" opacity=".92"/>'
                 f'<path d="M {x + 150} {mid} h -8" stroke="#F0A13E" stroke-width="6"/>'
                 f'<rect x="{x + 30}" y="{mid + 28}" width="12" height="{fl - mid - 28}" fill="{STEEL_XD}"/>'
                 f'<rect x="{x + 92}" y="{mid + 28}" width="12" height="{fl - mid - 28}" fill="{STEEL_XD}"/>')
    elif kind == 'cast':  # 浇铸：浇壶倒入敞口模具，树脂硬化成琥珀块
        o.append(_floor(cx, fl + 4, w * .42))
        o.append(f'<g transform="rotate(20 {cx - 66} {y + 20})">'
                 f'<path d="M {cx - 98} {y + 4} h 64 l -10 42 h -44 Z" fill="{PURPLE}" opacity=".9"/>'
                 f'<ellipse cx="{cx - 66}" cy="{y + 5}" rx="31" ry="6" fill="#C9BEE6"/>'
                 f'<path d="M {cx - 92} {y + 18} h 52" stroke="#453A7E" stroke-width="3"/></g>'
                 f'<path class="{p}-pour" d="M {cx - 22} {y + 32} q 6 18 2 {fl - y - 58}" '
                 f'fill="none" stroke="{PURPLE}" stroke-width="6" stroke-linecap="round"/>')
        for k in range(3):
            o.append(f'<circle class="{p}-drop" style="animation-delay:{k * .35:.2f}s" '
                     f'cx="{cx - 18}" cy="{y + 36}" r="3.4" fill="{PURPLE}"/>')
        o.append(f'<path d="M {cx - 62} {fl - 34} h 142 l -14 34 h -114 Z" fill="#EDE7F8" '
                 f'stroke="{PURPLE}" stroke-width="2"/>'
                 f'<path d="M {cx - 52} {fl - 26} h 122 l -7 16 h -108 Z" fill="#B7A6DE"/>'
                 f'<path d="M {cx - 44} {fl - 23} q 44 -6 88 0" fill="none" stroke="#FFFFFF" '
                 f'stroke-width="3" opacity=".85"/>'
                 f'<g class="{p}-pop"><path d="M {cx + 96} {fl - 30} q 20 -8 26 8 q 4 16 -12 22 '
                 f'q -18 4 -22 -12 q -2 -12 8 -18 Z" fill="#E8A33C" stroke="#B97213" stroke-width="1.8"/>'
                 f'<ellipse cx="{cx + 104}" cy="{fl - 20}" rx="7" ry="4" fill="#FFE9A8" opacity=".9"/></g>')
    return ''.join(o)


def fig_plastic(w=1000, h=486):
    p = 'pl5'
    extra = (
        f'.{p}-chain{{animation:{p}-chain 4.2s cubic-bezier(.45,.05,.2,1) infinite}}'
        f'.{p}-chain-r{{animation:{p}-chain-r 4.7s cubic-bezier(.45,.05,.2,1) infinite}}'
        f'@keyframes {p}-chain{{0%,14%{{transform:translate(-10px,0)}}55%{{transform:translate(8px,-2px)}}'
        f'72%,86%{{transform:translate(12px,0)}}100%{{transform:translate(-10px,0)}}}}'
        f'@keyframes {p}-chain-r{{0%,14%{{transform:translate(10px,0)}}55%{{transform:translate(-8px,2px)}}'
        f'72%,86%{{transform:translate(-12px,0)}}100%{{transform:translate(10px,0)}}}}'
        f'.{p}-lock{{transform-box:fill-box;transform-origin:center;'
        f'animation:{p}-lock 3.2s cubic-bezier(.45,.05,.2,1) infinite}}'
        f'@keyframes {p}-lock{{0%,100%{{transform:translate(-1px,.7px)}}50%{{transform:translate(1px,-.7px)}}}}'
        f'.{p}-press{{animation:{p}-press 2.6s cubic-bezier(.45,.05,.2,1) infinite}}'
        f'@keyframes {p}-press{{0%,28%{{transform:translateY(-7px)}}46%{{transform:translateY(11px)}}'
        f'56%,68%{{transform:translateY(10px)}}90%,100%{{transform:translateY(-7px)}}}}'
        f'.{p}-screw{{animation:{p}-screw 1.1s linear infinite}}'
        f'@keyframes {p}-screw{{from{{transform:translateX(-21px)}}to{{transform:translateX(0)}}}}'
        f'.{p}-out{{stroke-dasharray:9 7;filter:drop-shadow(0 0 2.5px rgba(44,131,85,.7));'
        f'animation:{p}-out .85s linear infinite}}'
        f'@keyframes {p}-out{{to{{stroke-dashoffset:-16}}}}'
        f'.{p}-pellet{{animation:{p}-pellet 2s cubic-bezier(.5,0,.8,.4) infinite}}'
        f'@keyframes {p}-pellet{{0%{{transform:translateY(-8px);opacity:0}}26%{{opacity:1}}'
        f'76%{{transform:translateY(20px);opacity:1}}100%{{transform:translateY(24px);opacity:0}}}}'
        f'.{p}-fill{{transform-box:fill-box;transform-origin:0 50%;'
        f'filter:drop-shadow(0 0 3px rgba(240,161,62,.65));'
        f'animation:{p}-fill 4.2s cubic-bezier(.45,.05,.2,1) infinite}}'
        f'@keyframes {p}-fill{{0%,10%{{transform:scaleX(.14)}}52%{{transform:scaleX(1.02)}}'
        f'62%,86%{{transform:scaleX(1)}}100%{{transform:scaleX(.14)}}}}'
        f'.{p}-pour{{stroke-dasharray:8 6;animation:{p}-pour .75s linear infinite}}'
        f'@keyframes {p}-pour{{to{{stroke-dashoffset:-14}}}}'
        f'.{p}-drop{{animation:{p}-drop 1.05s cubic-bezier(.5,0,.8,.4) infinite}}'
        f'@keyframes {p}-drop{{0%{{transform:translateY(0);opacity:0}}22%{{opacity:1}}'
        f'80%{{transform:translateY(30px);opacity:.95}}100%{{transform:translateY(36px);opacity:0}}}}'
        f'.{p}-pop{{transform-box:fill-box;transform-origin:center;'
        f'animation:{p}-pop 4.5s cubic-bezier(.34,1.4,.5,1) infinite}}'
        f'@keyframes {p}-pop{{0%,70%{{transform:scale(.95)}}82%{{transform:scale(1.07)}}'
        f'92%,100%{{transform:scale(.95)}}}}')
    b = [defs(BLUE, RED, GREEN, AMBER, PURPLE, GRAY), _material_defs(p),
         _style(p, extra), _stage(p, w, h)]
    b.append(_title(p, 24, 40, '塑料品的制造', '高分子聚合物 · 分子结构决定能否重塑', BLUE))
    # 左列：两类塑料的分子结构
    b.append(_card(p, 24, 56, 300, 168, BLUE, '热塑性塑料', delay=0, cls=p))
    b.append(txt(42, 84, '热塑性塑料', fs=16, fill=BLUE, weight=700, anchor='start'))
    b.append(_pill(258, 77, '可反复重塑', BLUE))
    b.append(_scene(p, 36, 94, 276, 78))
    for r in range(3):
        cls = f'{p}-chain' if r % 2 == 0 else f'{p}-chain-r'
        b.append(f'<g data-part="线型长链">' + _chain(62, 114 + r * 24, 8, p, cls, -r * .8) + '</g>')
    b.append(txt(174, 196, '线型长链 · 加热软化、冷却硬化', fs=13.5, fill=INK, weight=600))
    b.append(txt(174, 216, 'PE 塑料袋 · PP 盆 · PVC 水管', fs=13, fill=MUT))
    b.append(_card(p, 24, 236, 300, 168, RED, '热固性塑料', delay=1, cls=p))
    b.append(txt(42, 264, '热固性塑料', fs=16, fill=RED, weight=700, anchor='start'))
    b.append(_pill(258, 257, '不能重塑', RED))
    b.append(_scene(p, 36, 274, 276, 78, warm=True))
    nodes = [(72 + i * 52, 292 + j * 26) for j in range(3) for i in range(5)]
    links = []
    for (x1, y1) in nodes:
        for (x2, y2) in nodes:
            if (x2 - x1, y2 - y1) in ((52, 0), (0, 26), (52, 26), (52, -26)):
                links.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{RED}" '
                             f'stroke-width="2.6" opacity=".6"/>')
    b.append(f'<g data-part="交联网络">' + ''.join(links))
    for nx, ny in nodes:
        b.append(f'<circle class="{p}-lock" cx="{nx}" cy="{ny}" r="6.4" '
                 f'fill="url(#{p}-bead-r)" stroke="{RED}" stroke-width="1.3"/>')
    b.append('</g>')
    b.append(txt(174, 376, '交联网络 · 受热发生化学变化而硬化', fs=13.5, fill=INK, weight=600))
    b.append(txt(174, 396, '酚醛树脂插座 · 环氧树脂', fs=13, fill=MUT))
    # 右列：四种成型方法 2×2
    methods = [('模压成型', '粉料入模 · 加热加压', 'press', AMBER),
               ('挤出成型', '螺杆挤出 · 管材型材', 'extrude', GREEN),
               ('注射成型', '熔料注入模腔 · 冷却定型', 'inject', BLUE),
               ('浇铸成型', '液态料入模 · 硬化成形', 'cast', PURPLE)]
    for i, (name, note, kind, col) in enumerate(methods):
        x = 340 + (i % 2) * 324
        y = 56 + (i // 2) * 180
        b.append(_card(p, x, y, 312, 168, col, name, delay=2 + i * 1.0, cls=p))
        b.append(txt(x + 18, y + 28, name, fs=15.5, fill=col, weight=700, anchor='start'))
        b.append(f'<g data-part="{name}">' + _pl_scene(kind, x + 12, y + 38, 288, 92, p) + '</g>')
        b.append(_pill(x + 156, y + 150, note, col))
    # 底部规则条
    b.append(_card(p, 24, 416, 952, 52, GREEN, '成型方法与塑料类别对应'))
    b.append(txt(48, 449, '热固性多用模压、浇铸；热塑性多用挤出、注射', fs=14.5,
                 fill=INK, weight=600, anchor='start'))
    b.append(_pill(838, 442, '减少一次性用品 · 回收再利用', GREEN, fs=13))
    return svg(w, h, ''.join(b))


# ---------------------------------------------------------------------------
# 5.2 陶瓷器的制造：同一只梅瓶走完六步（可播放动画）
# ---------------------------------------------------------------------------
def _vessel(cx, base, fill, stroke, glaze=False, p='ca5'):
    """梅瓶小图（陶/瓷对比条用）：小口、短颈、丰肩、收腹、圈足。"""
    d = (f'M {cx - 12} {base - 88} h 24 q 2 9 7 15 q 25 9 29 32 q 3 23 -11 34 '
         f'l -2 7 h -46 l -2 -7 q -14 -11 -11 -34 q 4 -23 29 -32 q 5 -6 7 -15 Z')
    o = [f'<ellipse cx="{cx}" cy="{base + 4}" rx="34" ry="5" fill="#22323B" opacity=".14"/>',
         f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="1.8"/>']
    if glaze:
        o.append(f'<path d="M {cx - 38} {base - 50} q 38 13 76 0 q 2 19 -8 31 q -30 9 -60 0 '
                 f'q -10 -12 -8 -31 Z" fill="#6FA8C0" opacity=".8"/>'
                 f'<path d="M {cx - 22} {base - 64} q -6 25 2 42" fill="none" stroke="#FFFFFF" '
                 f'stroke-width="4.4" opacity=".75" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="{cx}" cy="{base - 88}" rx="12" ry="3.4" fill="#FFFDF8" stroke="{stroke}"/>'
             f'<path d="M {cx - 23} {base} h 46" stroke="{stroke}" stroke-width="2.4"/>')
    return ''.join(o)


def fig_ceramic(w=1000, h=468):
    """陶瓷六步可播放动画：揉泥→拉坯制坯→干燥→素烧→施釉→烧制。

    左信息卡（步骤/说明/温度）、中舞台（同一梅瓶+窑/转盘/釉勺）、
    右温度计三区分离，文字不压场景；底部陶 vs 瓷对比与发展线。
    单文件内联 CSS/JS（ca5- 前缀），可播放/暂停、点选 1–6 步。
    """
    strip = (
        '<div class="ca5-strip">'
        '<div class="ca5-cmp" data-part="陶"><svg viewBox="0 0 140 105" aria-hidden="true">'
        + _vessel(70, 96, '#C8A87E', '#8C6B45')
        + '<circle cx="52" cy="52" r="3.2" fill="#8C6B45" opacity=".55"/>'
          '<circle cx="78" cy="64" r="2.8" fill="#8C6B45" opacity=".55"/>'
          '<circle cx="62" cy="78" r="2.5" fill="#8C6B45" opacity=".55"/>'
          '<circle cx="88" cy="46" r="2.3" fill="#8C6B45" opacity=".55"/></svg>'
          '<div><b style="color:#B23A2C">陶 · 约 900 ℃</b>'
          '<span>陶土含铁多 · 胎体多孔粗糙 · 无釉或低温釉</span></div></div>'
        '<div class="ca5-cmp" data-part="瓷"><svg viewBox="0 0 140 105" aria-hidden="true">'
        + _vessel(70, 96, '#F4EFE2', '#8C7A5B', glaze=True)
        + '</svg><div><b style="color:#2A6BA8">瓷 · 1200 ℃以上</b>'
          '<span>瓷土含铝高 · 胎体致密 · 高温釉玻化光亮</span></div></div>'
        '<div class="ca5-dev" data-part="陶瓷发展">发展：陶器 → 瓷器<br>青瓷 → 白瓷 → 彩瓷</div>'
        '</div></div>'
    )
    return _CA5_HTML + strip


_CA5_HTML = r'''
<div class="ca5-wrap" id="ca5-wrap" data-step="1">
<style>
.ca5-wrap{max-width:1000px;margin:0 auto;font-family:'Noto Sans CJK SC','PingFang SC','Microsoft YaHei',sans-serif;color:#22323B}
.ca5-ctl{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin:2px 0 6px}
.ca5-btn{border:1.4px solid #D8C3A5;background:#FFFDF8;color:#8C6B45;border-radius:999px;
 padding:5px 13px;font-size:14px;font-weight:600;cursor:pointer;line-height:1.35;
 transition:background .25s ease,color .25s ease,border-color .25s ease,transform .25s cubic-bezier(.34,1.4,.5,1)}
.ca5-btn:hover{border-color:#B97213;color:#B97213}
.ca5-btn:active{transform:scale(.96)}
.ca5-btn.ca5-on{background:#B97213;border-color:#B97213;color:#fff}
.ca5-play{background:#0E6E7E;border-color:#0E6E7E;color:#fff;min-width:92px}
.ca5-play:hover{background:#0A5A68;color:#fff}
.ca5-prog{flex:1 1 90px;height:6px;border-radius:3px;background:#EFE6D8;overflow:hidden;min-width:70px}
.ca5-prog i{display:block;height:100%;width:0;background:linear-gradient(90deg,#B97213,#B23A2C)}
.ca5-stage{width:100%;height:auto;display:block}
.ca5-paused .ca5-anim{animation-play-state:paused!important}
.ca5-flame{transform-box:fill-box;transform-origin:50% 100%;filter:drop-shadow(0 0 5px rgba(242,154,60,.85));
 animation:ca5-flick .85s cubic-bezier(.45,.05,.2,1) infinite alternate}
@keyframes ca5-flick{0%{transform:scaleY(.82) skewX(-4.5deg)}34%{transform:scaleY(1.14) skewX(2deg)}
 66%{transform:scaleY(.95) skewX(5deg)}100%{transform:scaleY(1.2) skewX(-1.5deg)}}
.ca5-vapor{animation:ca5-rise 2.7s cubic-bezier(.45,.05,.2,1) infinite}
@keyframes ca5-rise{0%{transform:translate(0,9px);opacity:0}34%{opacity:.85}
 64%{transform:translate(3px,-12px)}100%{transform:translate(-2.4px,-28px);opacity:0}}
.ca5-bubble{transform-box:fill-box;transform-origin:center;filter:drop-shadow(0 0 3px rgba(42,107,168,.6));
 animation:ca5-bub 2s cubic-bezier(.45,.05,.2,1) infinite}
@keyframes ca5-bub{0%{transform:translate(0,7px) scale(.55);opacity:0}28%{opacity:.95}
 58%{transform:translate(3px,-28px) scale(1)}84%{opacity:.9}
 100%{transform:translate(-2.4px,-54px) scale(1.28);opacity:0}}
.ca5-drop{filter:drop-shadow(0 0 3px rgba(127,176,138,.9));
 animation:ca5-fall 1.15s cubic-bezier(.5,0,.8,.4) infinite}
@keyframes ca5-fall{0%{transform:translateY(0) scaleY(.9);opacity:0}22%{opacity:1}
 78%{transform:translateY(48px) scaleY(1.18);opacity:.95}
 92%{transform:translateY(56px) scaleY(.72);opacity:.5}
 100%{transform:translateY(58px) scaleY(.6);opacity:0}}
.ca5-wheelspin{animation:ca5-dash 1.05s linear infinite}
@keyframes ca5-dash{to{stroke-dashoffset:-44}}
.ca5-spark{transform-box:fill-box;transform-origin:center;filter:drop-shadow(0 0 4px rgba(246,196,83,.95));
 animation:ca5-tw 1.5s cubic-bezier(.34,1.4,.5,1) infinite alternate}
@keyframes ca5-tw{0%,26%{opacity:.12;transform:scale(.55) rotate(0deg)}
 78%,100%{opacity:1;transform:scale(1.28) rotate(28deg)}}
.ca5-strip{display:flex;gap:10px;align-items:stretch;margin-top:6px}
.ca5-cmp{flex:1;display:flex;gap:10px;align-items:center;background:#FFFCFB;
 border:1.3px solid #E8CFC4;border-radius:12px;padding:4px 14px 4px 8px}
.ca5-cmp svg{width:64px;height:48px;flex:none;filter:drop-shadow(0 3px 4px rgba(34,50,59,.22))}
.ca5-cmp b{display:block;font-size:15px}
.ca5-cmp span{display:block;font-size:13px;color:#5A6E78;margin-top:2px}
.ca5-dev{flex:.72;display:flex;align-items:center;justify-content:center;text-align:center;
 background:#F7FBFC;border:1.3px solid #CFE3E8;border-radius:12px;padding:6px 10px;
 font-size:14px;font-weight:600;color:#3A5563;line-height:1.55}
@media(max-width:640px){.ca5-strip{flex-direction:column}.ca5-btn{padding:4px 9px;font-size:13px}}
@media (prefers-reduced-motion:reduce){.ca5-anim{animation:none!important}}
</style>
<div class="ca5-ctl" role="group" aria-label="陶瓷制作六步动画控制">
<button class="ca5-btn ca5-play" id="ca5-play" type="button">❚❚ 暂停</button>
<button class="ca5-btn ca5-step ca5-on" type="button" data-s="1">1 揉泥</button>
<button class="ca5-btn ca5-step" type="button" data-s="2">2 拉坯制坯</button>
<button class="ca5-btn ca5-step" type="button" data-s="3">3 干燥</button>
<button class="ca5-btn ca5-step" type="button" data-s="4">4 素烧</button>
<button class="ca5-btn ca5-step" type="button" data-s="5">5 施釉</button>
<button class="ca5-btn ca5-step" type="button" data-s="6">6 烧制</button>
<div class="ca5-prog"><i id="ca5-prog"></i></div>
</div>
<svg class="ca5-stage" viewBox="0 0 1000 368" xmlns="http://www.w3.org/2000/svg" role="img"
 aria-label="梅瓶制作六步：揉泥、拉坯制坯、干燥、素烧800到900摄氏度、施釉、烧制1200摄氏度以上">
<defs>
<linearGradient id="ca5-paper" x1="0" y1="0" x2="0" y2="1">
<stop offset="0%" stop-color="#FFFDF8"/><stop offset="100%" stop-color="#F6EFE2"/></linearGradient>
<linearGradient id="ca5-wall" x1="0" y1="0" x2="0" y2="1">
<stop offset="0%" stop-color="#F7EEDD"/><stop offset="100%" stop-color="#EBDCC0"/></linearGradient>
<linearGradient id="ca5-kilng" x1="0" y1="0" x2="0" y2="1">
<stop offset="0%" stop-color="#FFE9A8"/><stop offset="55%" stop-color="#F29A3C"/>
<stop offset="100%" stop-color="#C94F2E"/></linearGradient>
<linearGradient id="ca5-glg" x1="0" y1="0" x2="1" y2="0">
<stop offset="0%" stop-color="#FFFFFF" stop-opacity=".6"/><stop offset="35%" stop-color="#FFFFFF" stop-opacity="0"/>
<stop offset="100%" stop-color="#1D4E63" stop-opacity=".3"/></linearGradient>
<linearGradient id="ca5-wood" x1="0" y1="0" x2="0" y2="1">
<stop offset="0%" stop-color="#DCBE93"/><stop offset="100%" stop-color="#B98F5C"/></linearGradient>
<clipPath id="ca5-glazec"><rect id="ca5-glazeclip" x="420" y="108" width="224" height="0"/></clipPath>
<clipPath id="ca5-vesselc"><path d="M510 118 H554 Q557 138 570 150 Q622 170 630 218 Q636 266 604 288 L600 304 H464 L460 288 Q428 266 434 218 Q442 170 494 150 Q507 138 510 118 Z"/></clipPath>
</defs>
<rect x="2" y="2" width="996" height="364" rx="18" fill="url(#ca5-paper)" stroke="#E2D6BE" stroke-width="1.6"/>
<!-- 左：信息卡 -->
<g data-part="步骤说明">
<rect x="24" y="24" width="248" height="320" rx="16" fill="#FFFFFF" stroke="#EADFCB" stroke-width="1.6"/>
<rect x="24" y="24" width="248" height="6" rx="3" fill="#B97213"/>
<circle cx="62" cy="72" r="19" fill="#FCF3E4" stroke="#B97213" stroke-width="1.8"/>
<text id="ca5-num" x="62" y="80" font-size="19" font-weight="700" fill="#B97213" text-anchor="middle">1</text>
<text id="ca5-title" x="94" y="84" font-size="31" font-weight="700" fill="#22323B">揉泥</text>
<text id="ca5-desc1" x="44" y="132" font-size="16.5" fill="#3A5563">反复揉压泥团，</text>
<text id="ca5-desc2" x="44" y="160" font-size="16.5" fill="#3A5563">排出气泡、使泥均匀。</text>
<rect x="44" y="182" width="208" height="38" rx="19" fill="#FCF3E4" stroke="#E3CDA6"/>
<text id="ca5-note" x="148" y="207" font-size="15.5" font-weight="700" fill="#B97213" text-anchor="middle">常温 · 先把泥揉匀</text>
<path d="M44 248 H252" stroke="#EFE6D8" stroke-width="2"/>
<text x="44" y="278" font-size="14" fill="#5A6E78">当前温度</text>
<text id="ca5-tnum2" x="252" y="282" font-size="27" font-weight="700" fill="#B23A2C" text-anchor="end">25 ℃</text>
<text x="44" y="322" font-size="13.5" fill="#8FA3AD">同一只梅瓶，走完六步</text>
</g>
<!-- 中：舞台 -->
<g data-part="制作舞台">
<rect x="292" y="24" width="480" height="320" rx="16" fill="url(#ca5-wall)" stroke="#EADFCB" stroke-width="1.6"/>
<path d="M292 250 H772 M292 306 H772" stroke="#DCC9A4" stroke-width="1.6" opacity=".7"/>
<path d="M372 24 V306 M532 24 V120 M692 24 V306" stroke="#DCC9A4" stroke-width="1.2" opacity=".45"/>
<ellipse cx="532" cy="322" rx="168" ry="11" fill="#8C6B45" opacity=".18"/>
</g>
<!-- 窑（素烧 / 烧制） -->
<g id="ca5-kiln" data-part="窑" opacity="0">
<rect x="506" y="34" width="52" height="40" rx="6" fill="#D9B98C" stroke="#B98A63" stroke-width="2"/>
<path d="M380 314 V164 Q380 70 532 70 Q684 70 684 164 V314 Z" fill="#F0DCC4" stroke="#B98A63" stroke-width="2.6"/>
<path d="M412 314 V172 Q412 100 532 100 Q652 100 652 172 V314 Z" fill="#43291D"/>
<path d="M380 164 Q532 108 684 164 M396 122 Q532 74 668 122" fill="none" stroke="#B98A63" stroke-width="1.8" opacity=".75"/>
<path d="M380 210 H412 M652 210 H684 M380 256 H412 M652 256 H684 M380 296 H412 M652 296 H684" stroke="#B98A63" stroke-width="1.6" opacity=".6"/>
<path d="M396 186 v24 M396 232 v24 M396 274 v20 M668 186 v24 M668 232 v24 M668 274 v20" stroke="#B98A63" stroke-width="1.6" opacity=".5"/>
<g id="ca5-flames">
<path class="ca5-anim ca5-flame" d="M432 314 q-17-36 0-62 q17 26 0 62" fill="url(#ca5-kilng)"/>
<path class="ca5-anim ca5-flame" style="animation-delay:.14s" d="M472 316 q-19-44 0-74 q19 30 0 74" fill="url(#ca5-kilng)"/>
<path class="ca5-anim ca5-flame" style="animation-delay:.28s" d="M592 316 q-19-44 0-74 q19 30 0 74" fill="url(#ca5-kilng)"/>
<path class="ca5-anim ca5-flame" style="animation-delay:.07s" d="M632 314 q-17-36 0-62 q17 26 0 62" fill="url(#ca5-kilng)"/>
<path class="ca5-anim ca5-flame" style="animation-delay:.2s" d="M532 316 q-14-32 0-54 q14 22 0 54" fill="#F6C453"/>
</g>
<ellipse cx="532" cy="308" rx="118" ry="12" fill="#F6C453" opacity=".3"/>
</g>
<!-- 工作台 -->
<g id="ca5-bench" data-part="工作台">
<rect x="376" y="302" width="312" height="14" rx="5" fill="url(#ca5-wood)" stroke="#8C6B45" stroke-width="1.6"/>
<path d="M388 307 q72 3 144 0 t140 0 M396 312 q66-3 132 0 t134 0" fill="none" stroke="#A97E46" stroke-width="1.4" opacity=".7"/>
<path d="M404 316 v22 M660 316 v22" stroke="#8C6B45" stroke-width="8" stroke-linecap="round"/>
</g>
<!-- 干燥：太阳与水汽 -->
<g id="ca5-sun" data-part="阳光" opacity="0">
<circle cx="706" cy="72" r="23" fill="#F6C453" stroke="#E0A52E" stroke-width="2"/>
<g stroke="#E0A52E" stroke-width="3.4" stroke-linecap="round">
<path d="M706 36 v-11 M706 108 v11 M670 72 h-11 M742 72 h11 M681 47 l-8-8 M731 47 l8-8 M681 97 l-8 8 M731 97 l8 8"/></g>
</g>
<g id="ca5-vapor" data-part="水汽" opacity="0" fill="none" stroke="#2A6BA8" stroke-width="3.4" stroke-linecap="round">
<path class="ca5-anim ca5-vapor" d="M474 104 q-10-14 0-27 q10-13 0-26"/>
<path class="ca5-anim ca5-vapor" style="animation-delay:.7s" d="M532 96 q-10-14 0-27 q10-13 0-26"/>
<path class="ca5-anim ca5-vapor" style="animation-delay:1.4s" d="M590 104 q-10-14 0-27 q10-13 0-26"/>
</g>
<!-- 拉坯转盘 -->
<g id="ca5-wheel" data-part="拉坯转盘" opacity="0">
<ellipse cx="532" cy="304" rx="134" ry="17" fill="#9AA7B1" stroke="#6E7C87" stroke-width="2"/>
<ellipse class="ca5-anim ca5-wheelspin" cx="532" cy="304" rx="106" ry="12" fill="none"
 stroke="#5A6E78" stroke-width="4" stroke-dasharray="16 12"/>
<path d="M502 318 h60 l11 20 h-82 Z" fill="#6E7C87"/>
</g>
<!-- 揉泥：泥团与气泡 -->
<g id="ca5-lump" data-part="泥团">
<ellipse id="ca5-clay" cx="532" cy="250" rx="100" ry="55" fill="#B99A7A" stroke="#8C6B45" stroke-width="2.2"/>
<path d="M472 234 q17 15 34 0 M518 222 q17 15 34 0 M560 238 q15 13 30 0" fill="none" stroke="#8C6B45" stroke-width="2.6"/>
<path d="M490 264 q21 11 44 0 M540 270 q19 9 38 0" fill="none" stroke="#8C6B45" stroke-width="2.2" opacity=".7"/>
<ellipse cx="496" cy="218" rx="35" ry="13" fill="#FFFFFF" opacity=".22" transform="rotate(-14 496 218)"/>
<circle cx="480" cy="254" r="2.6" fill="#8C6B45" opacity=".5"/><circle cx="546" cy="242" r="2.2" fill="#8C6B45" opacity=".5"/>
<circle cx="578" cy="264" r="2.8" fill="#8C6B45" opacity=".45"/><circle cx="514" cy="280" r="2.2" fill="#8C6B45" opacity=".45"/>
</g>
<g id="ca5-bubbles" data-part="气泡" fill="#EAF4FB" stroke="#2A6BA8" stroke-width="1.6">
<circle class="ca5-anim ca5-bubble" cx="480" cy="214" r="8"/>
<circle class="ca5-anim ca5-bubble" style="animation-delay:.45s" cx="524" cy="202" r="10"/>
<circle class="ca5-anim ca5-bubble" style="animation-delay:.9s" cx="568" cy="212" r="7"/>
<circle class="ca5-anim ca5-bubble" style="animation-delay:1.25s" cx="504" cy="208" r="6"/>
<circle class="ca5-anim ca5-bubble" style="animation-delay:.2s" cx="552" cy="200" r="5.4"/>
</g>
<!-- 梅瓶（同一器型贯穿六步） -->
<g id="ca5-vessel" data-part="梅瓶" opacity="0">
<path id="ca5-body" d="M510 118 H554 Q557 138 570 150 Q622 170 630 218 Q636 266 604 288 L600 304 H464 L460 288 Q428 266 434 218 Q442 170 494 150 Q507 138 510 118 Z"
 fill="#C8A87E" stroke="#8C6B45" stroke-width="2.2"/>
<g clip-path="url(#ca5-vesselc)">
<g clip-path="url(#ca5-glazec)">
<rect id="ca5-glaze" x="420" y="108" width="224" height="202" fill="#A8C8A8" opacity=".9"/>
<path d="M470 160 q4 26 -2 44 M532 168 q4 30 0 52 M594 160 q-4 26 2 44" fill="none" stroke="#7FB08A" stroke-width="5" stroke-linecap="round" opacity=".7"/>
<rect id="ca5-gloss" x="420" y="108" width="224" height="202" fill="url(#ca5-glg)" opacity="0"/>
<path id="ca5-shine" d="M474 158 q-16 62 2 122" fill="none" stroke="#FFFFFF" stroke-width="11"
 stroke-linecap="round" opacity="0"/>
</g>
</g>
<ellipse cx="532" cy="118" rx="22" ry="5.4" fill="#FFFDF8" stroke="#8C6B45" stroke-width="1.8"/>
<path d="M464 304 h136" stroke="#8C6B45" stroke-width="3"/>
</g>
<g id="ca5-sparks" data-part="釉面光泽" opacity="0" fill="#F6C453">
<path class="ca5-anim ca5-spark" d="M442 146 l4 12 12 4-12 4-4 12-4-12-12-4 12-4Z"/>
<path class="ca5-anim ca5-spark" style="animation-delay:.4s" d="M628 184 l3.4 10 10 3.4-10 3.4-3.4 10-3.4-10-10-3.4 10-3.4Z"/>
<path class="ca5-anim ca5-spark" style="animation-delay:.8s" d="M608 104 l3 9 9 3-9 3-3 9-3-9-9-3 9-3Z"/>
</g>
<!-- 施釉：釉勺与淋釉 -->
<g id="ca5-ladle" data-part="釉勺" opacity="0">
<path d="M608 50 l66-21 8 15-60 27Z" fill="#8C6B45"/>
<path d="M560 58 q45-16 68 6 q-4 31-39 33 q-31-2-29-39Z" fill="#7A9A6B" stroke="#4E6B45" stroke-width="2"/>
<ellipse cx="593" cy="68" rx="28" ry="9" fill="#A8C8A8"/>
<path d="M568 92 q-14 27-20 54" fill="none" stroke="#7FB08A" stroke-width="6" stroke-linecap="round"/>
<circle class="ca5-anim ca5-drop" cx="544" cy="146" r="5" fill="#7FB08A"/>
<circle class="ca5-anim ca5-drop" style="animation-delay:.35s" cx="564" cy="138" r="4.2" fill="#7FB08A"/>
<circle class="ca5-anim ca5-drop" style="animation-delay:.7s" cx="526" cy="152" r="4.6" fill="#7FB08A"/>
</g>
<!-- 双手（揉泥 / 拉坯） -->
<g id="ca5-handL" data-part="双手">
<path d="M-66-17 h35 q10 0 12 12 l2 23 q1 12-11 13 h-38Z" fill="#2A6BA8"/>
<ellipse cx="6" cy="8" rx="31" ry="25" fill="#F2C49B" stroke="#C98F5F" stroke-width="2"/>
<path d="M23-9 q17 2 16 13 M27 6 q16 3 14 14 M21 21 q14 4 10 14" fill="none"
 stroke="#C98F5F" stroke-width="5.6" stroke-linecap="round"/>
</g>
<g id="ca5-handR" data-part="双手">
<path d="M66-17 h-35 q-10 0-12 12 l-2 23 q-1 12 11 13 h38Z" fill="#2A6BA8"/>
<ellipse cx="-6" cy="8" rx="31" ry="25" fill="#F2C49B" stroke="#C98F5F" stroke-width="2"/>
<path d="M-23-9 q-17 2-16 13 M-27 6 q-16 3-14 14 M-21 21 q-14 4-10 14" fill="none"
 stroke="#C98F5F" stroke-width="5.6" stroke-linecap="round"/>
</g>
<!-- 右：温度计 -->
<g data-part="温度计">
<rect x="792" y="24" width="184" height="320" rx="16" fill="#FFFFFF" stroke="#EADFCB" stroke-width="1.6"/>
<text x="884" y="56" font-size="16" font-weight="700" fill="#3A5563" text-anchor="middle">温度</text>
<rect x="854" y="70" width="22" height="226" rx="11" fill="#EDF3F8" stroke="#8FA3AD" stroke-width="2"/>
<rect id="ca5-tfill" x="859" y="291" width="12" height="5" rx="6" fill="#2A6BA8"/>
<circle cx="865" cy="308" r="19" fill="#EDF3F8" stroke="#8FA3AD" stroke-width="2"/>
<circle id="ca5-tbulb" cx="865" cy="308" r="13" fill="#2A6BA8"/>
<g font-size="13" fill="#5A6E78">
<text x="892" y="300">0</text><text x="892" y="248">300</text><text x="892" y="196">600</text>
<text x="892" y="144">900</text><text x="892" y="92">1200</text></g>
<g stroke="#8FA3AD" stroke-width="1.6">
<path d="M876 296 h8 M876 244 h8 M876 192 h8 M876 140 h8 M876 88 h8"/></g>
<text id="ca5-tnum" x="884" y="342" font-size="18" font-weight="700" fill="#B23A2C" text-anchor="middle">25 ℃</text>
</g>
</svg>
<script>
(function(){
var root=document.getElementById('ca5-wrap');if(!root)return;
function $(id){return document.getElementById(id);}
var STEPS=[
 {t:'揉泥',d:['反复揉压泥团，','排出气泡、使泥均匀。'],note:'常温 · 先把泥揉匀',tf:25,tt:25,c0:'#B99A7A',c1:'#B99A7A'},
 {t:'拉坯制坯',d:['泥团放上转盘旋转，','双手提拉成梅瓶坯体。'],note:'常温 · 转盘拉坯成型',tf:25,tt:25,c0:'#B98A5E',c1:'#C8A87E'},
 {t:'干燥',d:['坯体自然晾干，','水分蒸发、颜色变浅。'],note:'常温 · 水分蒸发',tf:25,tt:35,c0:'#C8A87E',c1:'#E4D3B2'},
 {t:'素烧',d:['入窑素烧，坯体变牢固，','便于后续施釉。'],note:'素烧 800~900 ℃',tf:35,tt:850,c0:'#E4D3B2',c1:'#D9A06B'},
 {t:'施釉',d:['冷却后浸、淋、刷、荡、喷，','给坯体披上一层釉浆。'],note:'冷却后施釉 · 常温',tf:850,tt:40,c0:'#D9A06B',c1:'#E9EFE4'},
 {t:'烧制',d:['再次入窑高温烧制，','釉熔融玻化、光亮如镜。'],note:'烧制 1200 ℃以上',tf:40,tt:1250,c0:'#E9EFE4',c1:'#F4EFE2'}];
var step=1,playing=true,start=performance.now(),pausedAt=0,DUR=3000,HOLD=1400;
function lerp(a,b,t){return a+(b-a)*t;}
function hex(c){return [parseInt(c.slice(1,3),16),parseInt(c.slice(3,5),16),parseInt(c.slice(5,7),16)];}
function mix(c0,c1,t){var a=hex(c0),b=hex(c1);return 'rgb('+a.map(function(v,i){
 return Math.round(lerp(v,b[i],t));}).join(',')+')';}
function ease(t){var u=Math.min(1,t/.8);return 1-Math.pow(1-u,3);}
function clamp(v){return Math.max(0,Math.min(1,v));}
var btns=root.querySelectorAll('.ca5-step'),playBtn=$('ca5-play');
function render(t){
 var s=STEPS[step-1],e=ease(t),now=performance.now();
 root.setAttribute('data-step',step);
 $('ca5-num').textContent=step;$('ca5-title').textContent=s.t;
 $('ca5-desc1').textContent=s.d[0];$('ca5-desc2').textContent=s.d[1];
 $('ca5-note').textContent=s.note;
 btns.forEach(function(b){b.classList.toggle('ca5-on',+b.getAttribute('data-s')===step);});
 $('ca5-prog').style.width=((step-1+t)/6*100)+'%';
 var press=(Math.sin(now/340)+Math.sin(now/127)*.22+1.22)/2.44;
 $('ca5-lump').setAttribute('opacity',step===1?1:(step===2?clamp(1-t*3):0));
 $('ca5-clay').setAttribute('transform','translate(532 305) scale('+(1+.07*press)+' '+(1-.13*press)+') translate(-532 -305)');
 $('ca5-bubbles').setAttribute('opacity',step===1?1:0);
 var vo=step===1?0:(step===2?clamp(t*3):1);
 var sy=step===2?.32+.68*e:1,sx=step===2?1.18-.18*e:1;
 var wob=step===2?(Math.sin(now/260)+Math.sin(now/113)*.3)*1.15*(1-t):0;
 $('ca5-vessel').setAttribute('opacity',vo);
 $('ca5-vessel').setAttribute('transform','translate(532 304) rotate('+wob+') scale('+sx+' '+sy+') translate(-532 -304)');
 $('ca5-body').setAttribute('fill',mix(s.c0,s.c1,e));
 $('ca5-wheel').setAttribute('opacity',step===2?1:(step===3?clamp(1-t*2.5):0));
 $('ca5-sun').setAttribute('opacity',step===3?clamp(t*3)*clamp((1-t)*4+.4):0);
 $('ca5-vapor').setAttribute('opacity',step===3?clamp(t*3):0);
 var ko=(step===4||step===6)?clamp(t*2.2):(step===5?clamp(1-t*2.5):0);
 $('ca5-kiln').setAttribute('opacity',ko);
 $('ca5-flames').setAttribute('transform','translate(532 316) scale(1 '+(step===6?1.22:.9)+') translate(-532 -316)');
 $('ca5-bench').setAttribute('opacity',1-ko*.85);
 $('ca5-glazeclip').setAttribute('height',step<5?0:(step===5?202*e:202));
 $('ca5-glaze').setAttribute('fill',step===6?mix('#A8C8A8','#6FA8C0',e):'#A8C8A8');
 $('ca5-gloss').setAttribute('opacity',step===6?.95*e:0);
 $('ca5-shine').setAttribute('opacity',step===6?.75*e:0);
 $('ca5-sparks').setAttribute('opacity',step===6?e:0);
 $('ca5-ladle').setAttribute('opacity',step===5?clamp(t*4)*clamp((1-t)*5+.25):0);
 var hx,hy,ho=1;
 if(step===1){hx=106-press*20;hy=234+press*7;}
 else if(step===2){hx=114-14*e+Math.sin(now/300)*3;hy=274-86*e;}
 else{ho=0;hx=106;hy=234;}
 $('ca5-handL').setAttribute('opacity',ho);
 $('ca5-handR').setAttribute('opacity',ho);
 $('ca5-handL').setAttribute('transform','translate('+(532-hx)+' '+hy+')');
 $('ca5-handR').setAttribute('transform','translate('+(532+hx)+' '+hy+')');
 var temp=lerp(s.tf,s.tt,e),frac=clamp(temp/1300),fh=Math.max(5,frac*226);
 $('ca5-tfill').setAttribute('y',296-fh);$('ca5-tfill').setAttribute('height',fh);
 var tc=mix('#2A6BA8','#C94F2E',clamp(frac*1.25));
 $('ca5-tfill').setAttribute('fill',tc);$('ca5-tbulb').setAttribute('fill',tc);
 $('ca5-tnum').textContent=Math.round(temp)+' ℃';
 $('ca5-tnum2').textContent=Math.round(temp)+' ℃';
}
function frame(now){
 if(!playing)return;
 var el=now-start,lim=DUR+(step===6?HOLD:0);
 if(el>=lim){step=step%6+1;start=now;el=0;}
 render(clamp(el/DUR));
 requestAnimationFrame(frame);
}
function setPlaying(p){
 playing=p;root.classList.toggle('ca5-paused',!p);
 playBtn.textContent=p?'❚❚ 暂停':'▶ 播放';
 if(p){start=performance.now()-pausedAt;requestAnimationFrame(frame);}
 else{pausedAt=performance.now()-start;}
}
playBtn.addEventListener('click',function(){setPlaying(!playing);});
btns.forEach(function(b){b.addEventListener('click',function(){
 step=+b.getAttribute('data-s');pausedAt=0;start=performance.now();render(0);});});
render(0);
if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches){setPlaying(false);}
else{requestAnimationFrame(frame);}
})();
</script>
'''
