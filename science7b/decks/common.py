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
# 统一风格：figbase 色板、白卡片+柔和投影、字号 ≥13、原创 SVG。
# 每个图形的渐变/标记/动画类名带实例唯一前缀，避免同页多图 id/样式冲突。
# data-part 用复合中文组名（标题+说明），与右侧 step-card 的 key 子串匹配高亮；
# data-part 组互不嵌套，避免父组变暗时子组高亮被压暗。
INK = '#22323B'
MUT = '#4B6472'
FAINT = '#7A8C95'
LINE = '#DCE8EE'

import itertools as _it
import math as _math
_FIG_SEQ = _it.count(1)


def _uid(prefix):
    return f'{prefix}{next(_FIG_SEQ)}'


def _esc(t):
    return str(t).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')


def _textw(text, fs):
    return sum(fs if ord(c) > 0x2E7F else fs * 0.58 for c in str(text))


def _fit_fs(text, max_w, fs):
    """按中文字宽≈字号估算，超宽时缩小字号（下限 13）。"""
    est = _textw(text, fs)
    if est <= max_w:
        return fs
    return max(13, round(fs * max_w / est, 1))


def _wrap(text, max_w, fs):
    """按估算字宽折行（中英文混排）。"""
    lines, cur, cur_w = [], '', 0.0
    for c in str(text):
        cw = fs if ord(c) > 0x2E7F else fs * 0.58
        if cur and cur_w + cw > max_w:
            lines.append(cur)
            cur, cur_w = c, cw
        else:
            cur += c
            cur_w += cw
    if cur:
        lines.append(cur)
    return lines or ['']


def _mix(c1, c2, t):
    """两色混合，t=0 取 c1，t=1 取 c2。"""
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return '#%02X%02X%02X' % tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))


def _light(c, t=0.55):
    return _mix(c, '#FFFFFF', t)


def _dark(c, t=0.35):
    return _mix(c, '#122A36', t)


def _stage_style(uid, extra=''):
    """分阶段入场 + 流动/呼吸等循环动画；只动 transform/opacity/dashoffset。"""
    css = (
        '.U-in{animation:U-in .65s var(--ease-out,ease-out) both}'
        '.U-pop{transform-box:fill-box;transform-origin:center;animation:U-pop .55s var(--ease-spring,ease-out) both}'
        '.U-flow{stroke-dasharray:7 6;animation:U-flow var(--dur-flow,1s) linear infinite}'
        '.U-flow-r{stroke-dasharray:7 6;animation:U-flow-r var(--dur-flow,1s) linear infinite}'
        '.U-draw{stroke-dasharray:100;animation:U-draw .9s var(--ease-out,ease-out) both}'
        '.U-grow{transform-box:fill-box;transform-origin:left center;animation:U-grow .9s var(--ease-out,ease-out) both}'
        '.U-growy{transform-box:fill-box;transform-origin:center bottom;animation:U-growy .9s var(--ease-out,ease-out) both}'
        '.U-bob{animation:U-bob 3.2s var(--ease-in-out,ease-in-out) infinite alternate}'
        '.U-pulse{transform-box:fill-box;transform-origin:center;animation:U-pulse 2.4s var(--ease-in-out,ease-in-out) infinite}'
        '.U-spin{transform-box:view-box;will-change:transform;animation:U-spin 9s linear infinite}'
        '.U-jit{animation:U-jit 2.6s var(--ease-in-out,ease-in-out) infinite alternate}'
        '@keyframes U-in{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}'
        '@keyframes U-pop{from{opacity:0;transform:scale(.72)}to{opacity:1;transform:scale(1)}}'
        '@keyframes U-flow{to{stroke-dashoffset:-13}}'
        '@keyframes U-flow-r{to{stroke-dashoffset:13}}'
        '@keyframes U-draw{from{stroke-dashoffset:100}to{stroke-dashoffset:0}}'
        '@keyframes U-grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}'
        '@keyframes U-growy{from{transform:scaleY(0)}to{transform:scaleY(1)}}'
        '@keyframes U-bob{from{transform:translateY(-2.5px)}to{transform:translateY(2.5px)}}'
        '@keyframes U-pulse{0%,100%{transform:scale(1);opacity:.55}50%{transform:scale(1.14);opacity:1}}'
        '@keyframes U-spin{to{transform:rotate(360deg)}}'
        '@keyframes U-jit{from{transform:translate(-3px,2px)}to{transform:translate(3px,-3px)}}'
        '@media (prefers-reduced-motion:reduce){[class*="U-"]{animation:none!important}}'
    ).replace('U-', uid + '-').replace('U-in', uid + '-in')
    return f'<style>{css}{extra}</style>'


def _defs(uid, colors=()):
    """卡片/主色渐变、柔和投影、点阵底纹、各色箭头标记。"""
    o = ['<defs>',
         f'<linearGradient id="{uid}-card" x1="0" y1="0" x2="0" y2="1">'
         '<stop offset="0%" stop-color="#FFFFFF"/><stop offset="100%" stop-color="#F4FAFC"/></linearGradient>',
         f'<linearGradient id="{uid}-teal" x1="0" y1="0" x2="1" y2="1">'
         f'<stop offset="0%" stop-color="{TEAL2}"/><stop offset="100%" stop-color="{TEAL}"/></linearGradient>',
         f'<radialGradient id="{uid}-glow" cx="50%" cy="42%" r="65%">'
         f'<stop offset="0%" stop-color="{TEAL2}" stop-opacity=".16"/>'
         f'<stop offset="100%" stop-color="{TEAL2}" stop-opacity="0"/></radialGradient>',
         f'<filter id="{uid}-sh" x="-25%" y="-25%" width="150%" height="160%">'
         '<feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#122A36" flood-opacity="0.14"/></filter>',
         f'<pattern id="{uid}-dots" width="20" height="20" patternUnits="userSpaceOnUse">'
         f'<circle cx="2" cy="2" r="1.3" fill="{LINE}"/></pattern>']
    for i, c in enumerate(colors):
        o.append(f'<marker id="{uid}-ar{i}" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" '
                 f'markerHeight="6.5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="{c}"/></marker>')
        o.append(f'<linearGradient id="{uid}-g{i}" x1="0" y1="0" x2="1" y2="1">'
                 f'<stop offset="0%" stop-color="{_light(c, .38)}"/><stop offset="100%" stop-color="{c}"/></linearGradient>')
        o.append(f'<radialGradient id="{uid}-b{i}" cx="35%" cy="30%" r="82%">'
                 f'<stop offset="0%" stop-color="{_light(c, .72)}"/><stop offset="55%" stop-color="{_light(c, .18)}"/>'
                 f'<stop offset="100%" stop-color="{_dark(c, .22)}"/></radialGradient>')
    o.append('</defs>')
    return ''.join(o)


def _marker(uid, col):
    return (f'<defs><marker id="{uid}" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" '
            f'markerHeight="6.5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="{col}"/></marker></defs>')


def _ball_grad(uid, light, mid, dark):
    return (f'<radialGradient id="{uid}" cx="35%" cy="30%" r="80%">'
            f'<stop offset="0%" stop-color="{light}"/><stop offset="55%" stop-color="{mid}"/>'
            f'<stop offset="100%" stop-color="{dark}"/></radialGradient>')


def _card(x, y, w, h, col=LINE, fill='#FFFFFF', r=16):
    return (f'<rect x="{x:.1f}" y="{y + 4:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="#122A36" opacity=".06"/>'
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{fill}" stroke="{col}" stroke-width="1.4"/>')


def _card2(uid, x, y, w, h, col=LINE, fill=None, r=16):
    """渐变+投影+顶部高光的立体卡片。"""
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" '
            f'fill="{fill or f"url(#{uid}-card)"}" stroke="{col}" stroke-width="1.4" filter="url(#{uid}-sh)"/>'
            f'<path d="M{x + r:.1f} {y + 1.2:.1f} h{w - 2 * r:.1f}" stroke="#FFFFFF" stroke-width="1.6" opacity=".85"/>')


def _txt(x, y, t, fs=15, fill=INK, anchor='middle', weight=400, halo=False, ls=0):
    h = ' paint-order="stroke" stroke="#FFFFFF" stroke-width="3" stroke-linejoin="round"' if halo else ''
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{fs}" '
            f'font-weight="{weight}" letter-spacing="{ls}" fill="{fill}"{h}>{_esc(t)}</text>')


def _pill(cx, cy, t, col=TEAL, fs=13.5, fill='#FFFFFF', tcol=None):
    w = _textw(t, fs) + 24
    return (f'<rect x="{cx - w / 2:.1f}" y="{cy - 14:.1f}" width="{w:.1f}" height="28" rx="14" '
            f'fill="{fill}" stroke="{col}" stroke-width="1.3"/>'
            + _txt(cx, cy + fs * 0.36, t, fs, tcol or col, weight=700))


def _badge(cx, cy, n, col=TEAL, r=14):
    return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{col}" stroke="#FFFFFF" stroke-width="2.2"/>'
            f'<ellipse cx="{cx - r * .34:.1f}" cy="{cy - r * .4:.1f}" rx="{r * .36:.1f}" ry="{r * .2:.1f}" '
            f'fill="#FFFFFF" opacity=".45" transform="rotate(-28 {cx - r * .34:.1f} {cy - r * .4:.1f})"/>'
            + _txt(cx, cy + 5, str(n), 14, '#FFFFFF', weight=800))


def _sphere(cx, cy, r, grad, stroke, label='', fs=13):
    o = [f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="url(#{grad})" stroke="{stroke}" stroke-width="1.3"/>',
         f'<ellipse cx="{cx - r * .36:.1f}" cy="{cy - r * .42:.1f}" rx="{r * .34:.1f}" ry="{r * .19:.1f}" '
         f'fill="#FFFFFF" opacity=".6" transform="rotate(-28 {cx - r * .36:.1f} {cy - r * .42:.1f})"/>']
    if label:
        o.append(_txt(cx, cy + fs * 0.36, label, fs, '#FFFFFF', weight=800))
    return ''.join(o)


def _ground(cx, cy, rx, op=.14):
    return f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{rx * .16:.1f}" fill="#122A36" opacity="{op}"/>'


def _leader(x1, y1, x2, y2, col='#8FA3AD'):
    """折线引线：先水平后竖直再水平，端点带圆点，避免斜线压字。"""
    mx = (x1 + x2) / 2
    return (f'<path d="M{x1:.1f} {y1:.1f} H{mx:.1f} V{y2:.1f} H{x2:.1f}" fill="none" '
            f'stroke="{col}" stroke-width="1.4" stroke-dasharray="1 0"/>'
            f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="3.4" fill="{col}" stroke="#FFFFFF" stroke-width="1.4"/>')


def _electron(cx, cy, r=9, col=BLUE):
    return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{col}" stroke="#FFFFFF" stroke-width="1.5"/>'
            f'<text x="{cx:.1f}" y="{cy + 4.5:.1f}" text-anchor="middle" font-size="13" font-weight="700" fill="#FFFFFF">−</text>')


def _part(name, inner, cls='', delay=None):
    st = f' style="animation-delay:{delay:.2f}s"' if delay is not None else ''
    cl = f' class="{cls}"' if cls else ''
    return f'<g data-part="{_esc(name)}"{cl}{st}>{inner}</g>'


def _bg(uid, w, h):
    return (f'<rect x="4" y="4" width="{w - 8}" height="{h - 8}" rx="20" fill="url(#{uid}-dots)" opacity=".5"/>'
            f'<ellipse cx="{w / 2}" cy="{h * .46}" rx="{w * .44}" ry="{h * .44}" fill="url(#{uid}-glow)"/>')


# ---------------- 关键词实物小景 ----------------
def _motif_draw(text, cx, cy, s=1.0, col=TEAL):
    """按关键词画细致小景（约 68s 见方，中心 cx,cy）；无匹配时画分层节点。"""
    t = str(text)
    g = []

    def P(d, fill='none', stroke=col, sw=2.4, op=1, cap='round'):
        g.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw * s:.1f}" '
                 f'stroke-linecap="{cap}" stroke-linejoin="round" opacity="{op}"/>')

    def C(x, y, r, fill, stroke='none', sw=1.4, op=1):
        g.append(f'<circle cx="{cx + x * s:.1f}" cy="{cy + y * s:.1f}" r="{r * s:.1f}" fill="{fill}" '
                 f'stroke="{stroke}" stroke-width="{sw * s:.1f}" opacity="{op}"/>')

    def E(x, y, rx, ry, fill, rot=0, op=1, stroke='none'):
        g.append(f'<ellipse cx="{cx + x * s:.1f}" cy="{cy + y * s:.1f}" rx="{rx * s:.1f}" ry="{ry * s:.1f}" '
                 f'fill="{fill}" stroke="{stroke}" opacity="{op}" transform="rotate({rot} {cx + x * s:.1f} {cy + y * s:.1f})"/>')

    def R(x, y, w, h, fill, r=3, stroke='none', op=1):
        g.append(f'<rect x="{cx + x * s:.1f}" y="{cy + y * s:.1f}" width="{w * s:.1f}" height="{h * s:.1f}" '
                 f'rx="{r * s:.1f}" fill="{fill}" stroke="{stroke}" opacity="{op}"/>')

    def leaf(x, y, ln, ang, fill=GREEN):
        a = _math.radians(ang)
        x2, y2 = x + ln * _math.cos(a), y + ln * _math.sin(a)
        mx, my = x + ln * .5 * _math.cos(a) - ln * .22 * _math.sin(a), y + ln * .5 * _math.sin(a) + ln * .22 * _math.cos(a)
        P(f'M{cx + x * s:.1f} {cy + y * s:.1f} Q{cx + mx * s:.1f} {cy + my * s:.1f} {cx + x2 * s:.1f} {cy + y2 * s:.1f} '
          f'Q{cx + (x + ln * .55 * _math.cos(a) + ln * .1 * _math.sin(a)) * s:.1f} '
          f'{cy + (y + ln * .55 * _math.sin(a) - ln * .1 * _math.cos(a)) * s:.1f} {cx + x * s:.1f} {cy + y * s:.1f} Z',
          fill=fill, stroke=_dark(fill, .2), sw=1.2)
        P(f'M{cx + x * s:.1f} {cy + y * s:.1f} L{cx + x2 * s:.1f} {cy + y2 * s:.1f}', stroke='#FFFFFF', sw=1.3, op=.75)

    def flower(x, y, r, petal='#E88BB0'):
        for k in range(6):
            a = _math.radians(k * 60 + 12)
            E(x + r * .72 * _math.cos(a), y + r * .72 * _math.sin(a), r * .62, r * .4,
              _light(petal, .18), rot=k * 60 + 12, stroke=_dark(petal, .15))
        C(x, y, r * .42, '#F2C14E', _dark('#F2C14E', .25))
        for dx, dy in [(-3, -2), (3, -3), (0, 3), (-4, 3), (4, 2)]:
            C(x + dx * r / 14, y + dy * r / 14, 1.5, AMBER)

    def gear(x, y, r, fill):
        for k in range(8):
            a = _math.radians(k * 45)
            R(x + r * .92 * _math.cos(a) - 3.4, y + r * .92 * _math.sin(a) - 3.4, 6.8, 6.8, fill, r=1.6)
        C(x, y, r * .86, fill, _dark(fill, .25))
        C(x, y, r * .38, '#FFFFFF', _dark(fill, .25))

    if '幼虫' in t or '毛毛虫' in t:
        leaf(-30, 16, 58, -8, '#7FB069')
        for i in range(6):
            x = -22 + i * 8.6
            y = 4 - _math.sin(i * .9) * 5
            C(x, y, 8.6 - abs(i - 2.5) * .7, _light(GREEN, .12 + i * .05), _dark(GREEN, .3))
            P(f'M{cx + x * s:.1f} {cy + (y - 8) * s:.1f} q {2 * s:.1f} {-6 * s:.1f} {5 * s:.1f} {-8 * s:.1f}', stroke=_dark(GREEN, .3), sw=1.4)
        C(27, -2, 7.5, '#8A5A3B', _dark('#8A5A3B', .3))
        C(29.5, -4, 1.7, INK)
        P(f'M{cx + 31 * s:.1f} {cy - 8 * s:.1f} q {5 * s:.1f} {-7 * s:.1f} {9 * s:.1f} {-7 * s:.1f}', stroke='#8A5A3B', sw=1.6)
    elif '蛹' in t:
        P(f'M{cx - 30 * s:.1f} {cy - 24 * s:.1f} Q{cx:.1f} {cy - 30 * s:.1f} {cx + 30 * s:.1f} {cy - 22 * s:.1f}', stroke='#8A5A3B', sw=4)
        leaf(12, -26, 26, -38)
        P(f'M{cx:.1f} {cy - 25 * s:.1f} V{cy - 14 * s:.1f}', stroke='#8A5A3B', sw=1.8)
        P(f'M{cx:.1f} {cy - 14 * s:.1f} C{cx - 13 * s:.1f} {cy - 4 * s:.1f} {cx - 11 * s:.1f} {cy + 18 * s:.1f} {cx:.1f} {cy + 27 * s:.1f} '
          f'C{cx + 11 * s:.1f} {cy + 18 * s:.1f} {cx + 13 * s:.1f} {cy - 4 * s:.1f} {cx:.1f} {cy - 14 * s:.1f} Z',
          fill='#A8B56B', stroke=_dark('#A8B56B', .35), sw=1.6)
        for yy in (-2, 6, 14):
            P(f'M{cx - 10 * s:.1f} {cy + yy * s:.1f} Q{cx:.1f} {cy + (yy + 5) * s:.1f} {cx + 10 * s:.1f} {cy + yy * s:.1f}',
              stroke=_dark('#A8B56B', .35), sw=1.5, op=.8)
        E(-5, 2, 3.4, 9, '#FFFFFF', rot=14, op=.35)
    elif '成虫' in t or '蝴蝶' in t:
        for sgn in (-1, 1):
            E(sgn * 16, -12, 17, 11, '#7E6BC4', rot=sgn * -32, stroke=_dark('#7E6BC4', .3))
            E(sgn * 14, 10, 13, 9, '#E88BB0', rot=sgn * 28, stroke=_dark('#E88BB0', .3))
            C(sgn * 20, -14, 3.6, '#F2C14E'); C(sgn * 13, 11, 2.8, '#FFFFFF', op=.9)
            P(f'M{cx + sgn * 2 * s:.1f} {cy - 16 * s:.1f} q {sgn * 8 * s:.1f} {-12 * s:.1f} {sgn * 15 * s:.1f} {-13 * s:.1f}', stroke=INK, sw=1.7)
            C(sgn * 17, -29, 2.4, INK)
        E(0, 2, 4.6, 19, '#3A3348')
        C(0, -18, 5.4, '#3A3348')
    elif '卵' in t and '受精' not in t:
        for dx, dy, a in [(-24, 18, -18), (0, 22, 0), (24, 18, 18), (-14, 24, -8), (14, 24, 8)]:
            P(f'M{cx + (dx - 16) * s:.1f} {cy + dy * s:.1f} Q{cx + dx * s:.1f} {cy + (dy + 7) * s:.1f} {cx + (dx + 16) * s:.1f} {cy + (dy - 3) * s:.1f}',
              stroke='#8A5A3B', sw=3.4)
        E(0, -2, 17, 22, '#FDF6E3', stroke='#D9C08A')
        for dx, dy in [(-8, -12), (6, -6), (-4, 4), (9, 8), (-10, 10), (2, -17)]:
            C(dx, dy, 2.1, '#C9A86A', op=.75)
        E(-6, -12, 5, 9, '#FFFFFF', rot=18, op=.65)
    elif '传粉' in t or '蜜蜂' in t:
        P(f'M{cx - 12 * s:.1f} {cy + 30 * s:.1f} Q{cx - 16 * s:.1f} {cy + 6 * s:.1f} {cx - 12 * s:.1f} {cy - 4 * s:.1f}', stroke=GREEN, sw=3.4)
        leaf(-14, 18, 26, 168)
        flower(-12, -14, 16)
        E(18, -16, 13, 10, '#F2C14E', rot=-18, stroke=_dark('#F2C14E', .3))
        for dx in (13, 19, 25):
            P(f'M{cx + dx * s:.1f} {cy - 25 * s:.1f} q {2 * s:.1f} {9 * s:.1f} {0:.1f} {18 * s:.1f}', stroke=INK, sw=3)
        E(14, -28, 11, 5.5, '#DCEFF5', rot=-28, op=.9, stroke='#A9C6D8')
        C(7, -19, 4.6, INK)
        for dx, dy in [(2, -2), (8, 4), (-2, 8), (14, 10)]:
            C(dx, dy, 2.2, '#F2C14E', op=.95)
    elif '受精' in t:
        C(-4, 2, 21, '#FBE3EC', '#E88BB0', sw=2)
        C(-4, 2, 10.5, '#F3B8CF', '#D96C9B', sw=1.6)
        C(-7, -1, 3.4, '#D96C9B')
        for dx, dy in [(-18, -12), (8, -15), (-16, 14), (10, 13)]:
            C(dx, dy, 2.4, '#E88BB0', op=.8)
        E(22, -18, 7, 5, BLUE, rot=-38, stroke=_dark(BLUE, .3))
        P(f'M{cx + 27 * s:.1f} {cy - 22 * s:.1f} q {10 * s:.1f} {-3 * s:.1f} {9 * s:.1f} {-11 * s:.1f}', stroke=BLUE, sw=2.4)
        P(f'M{cx + 16 * s:.1f} {cy - 13 * s:.1f} l {-6 * s:.1f} {6 * s:.1f}', stroke=BLUE, sw=2.2)
        for dx, dy in [(14, 16), (24, 8), (20, 24)]:
            P(f'M{cx + dx * s:.1f} {cy + (dy - 5) * s:.1f} v{10 * s:.1f} M{cx + (dx - 5) * s:.1f} {cy + dy * s:.1f} h{10 * s:.1f}',
              stroke='#F2C14E', sw=2.2)
    elif '果实' in t or '结果' in t or '苹果' in t:
        P(f'M{cx:.1f} {cy - 14 * s:.1f} q {2 * s:.1f} {-12 * s:.1f} {9 * s:.1f} {-16 * s:.1f}', stroke='#8A5A3B', sw=4)
        leaf(4, -24, 28, -24)
        P(f'M{cx:.1f} {cy - 13 * s:.1f} C{cx - 24 * s:.1f} {cy - 22 * s:.1f} {cx - 30 * s:.1f} {cy + 8 * s:.1f} {cx - 15 * s:.1f} {cy + 24 * s:.1f} '
          f'C{cx - 7 * s:.1f} {cy + 31 * s:.1f} {cx - 3 * s:.1f} {cy + 28 * s:.1f} {cx:.1f} {cy + 28 * s:.1f} '
          f'C{cx + 3 * s:.1f} {cy + 28 * s:.1f} {cx + 7 * s:.1f} {cy + 31 * s:.1f} {cx + 15 * s:.1f} {cy + 24 * s:.1f} '
          f'C{cx + 30 * s:.1f} {cy + 8 * s:.1f} {cx + 24 * s:.1f} {cy - 22 * s:.1f} {cx:.1f} {cy - 13 * s:.1f} Z',
          fill='#D64541', stroke=_dark('#D64541', .3), sw=1.6)
        E(-13, -4, 6, 12, '#FFFFFF', rot=16, op=.4)
    elif '萌发' in t or '种子' in t or '幼苗' in t:
        P(f'M{cx - 32 * s:.1f} {cy + 18 * s:.1f} Q{cx:.1f} {cy + 10 * s:.1f} {cx + 32 * s:.1f} {cy + 18 * s:.1f} '
          f'L{cx + 28 * s:.1f} {cy + 30 * s:.1f} H{cx - 28 * s:.1f} Z', fill='#8C7A5B', stroke=_dark('#8C7A5B', .3), sw=1.4)
        for dx, dy in [(-18, 22), (2, 25), (18, 21)]:
            C(dx, dy, 2.4, '#6E5B3E', op=.8)
        E(-7, 12, 10, 7, '#C9A86A', rot=-24, stroke=_dark('#C9A86A', .35))
        E(8, 13, 10, 7, '#B98F4E', rot=24, stroke=_dark('#B98F4E', .35))
        P(f'M{cx:.1f} {cy + 12 * s:.1f} Q{cx - 2 * s:.1f} {cy - 6 * s:.1f} {cx + 2 * s:.1f} {cy - 18 * s:.1f}', stroke=GREEN, sw=3.6)
        leaf(2, -16, 27, -52); leaf(0, -10, 24, 196)
        P(f'M{cx:.1f} {cy + 16 * s:.1f} q {-8 * s:.1f} {6 * s:.1f} {-13 * s:.1f} {8 * s:.1f} M{cx + 2 * s:.1f} {cy + 16 * s:.1f} q {7 * s:.1f} {6 * s:.1f} {12 * s:.1f} {7 * s:.1f}',
          stroke='#E8DCC2', sw=2)
    elif '细菌' in t:
        R(-24, -11, 48, 22, _light(RED, .25), r=11, stroke=_dark(RED, .25))
        for k in range(9):
            a = _math.radians(k * 40 + 8)
            x, y = 26 * _math.cos(a), 13 * _math.sin(a)
            P(f'M{cx + x * s:.1f} {cy + y * s:.1f} q {7 * _math.cos(a) * s:.1f} {7 * _math.sin(a) * s:.1f} '
              f'{12 * _math.cos(a + .5) * s:.1f} {12 * _math.sin(a + .5) * s:.1f}', stroke=_dark(RED, .2), sw=1.5, op=.85)
        P(f'M{cx - 16 * s:.1f} {cy:.1f} q {8 * s:.1f} {-9 * s:.1f} {16 * s:.1f} {0:.1f} q {8 * s:.1f} {9 * s:.1f} {16 * s:.1f} {0:.1f}',
          stroke='#7E241A', sw=2.6)
        for dx, dy in [(-14, -5), (12, 5), (4, -6)]:
            C(dx, dy, 2.6, '#F6C9BC')
        P(f'M{cx + 24 * s:.1f} {cy + 4 * s:.1f} q {14 * s:.1f} {2 * s:.1f} {10 * s:.1f} {14 * s:.1f}', stroke=_dark(RED, .2), sw=2)
    elif '真菌' in t or '蘑菇' in t or '酵母' in t:
        P(f'M{cx - 26 * s:.1f} {cy - 2 * s:.1f} C{cx - 22 * s:.1f} {cy - 26 * s:.1f} {cx + 22 * s:.1f} {cy - 26 * s:.1f} {cx + 26 * s:.1f} {cy - 2 * s:.1f} '
          f'Q{cx:.1f} {cy + 5 * s:.1f} {cx - 26 * s:.1f} {cy - 2 * s:.1f} Z', fill='#C96F4A', stroke=_dark('#C96F4A', .3), sw=1.6)
        for dx, dy, r in [(-13, -14, 4.5), (8, -19, 5.5), (16, -8, 3.6), (-3, -9, 3)]:
            C(dx, dy, r, '#FFF3E2', op=.95)
        P(f'M{cx - 7 * s:.1f} {cy + 2 * s:.1f} h{14 * s:.1f} l{3 * s:.1f} {22 * s:.1f} h{-20 * s:.1f} Z',
          fill='#F3E5CF', stroke='#C9B28A', sw=1.4)
        for dx in (-16, -6, 6, 16):
            P(f'M{cx + dx * s:.1f} {cy + 26 * s:.1f} q {dx * .4 * s:.1f} {5 * s:.1f} {dx * .8 * s:.1f} {6 * s:.1f}', stroke='#E8DCC2', sw=1.8)
    elif '病毒' in t:
        for k in range(12):
            a = _math.radians(k * 30 + 10)
            x1, y1 = 17 * _math.cos(a), 17 * _math.sin(a)
            x2, y2 = 27 * _math.cos(a), 27 * _math.sin(a)
            P(f'M{cx + x1 * s:.1f} {cy + y1 * s:.1f} L{cx + x2 * s:.1f} {cy + y2 * s:.1f}', stroke=VIOLET, sw=2.6)
            C(x2, y2, 4, _light(VIOLET, .3), _dark(VIOLET, .25))
        C(0, 0, 19, _light(VIOLET, .35), _dark(VIOLET, .25), sw=1.8)
        P(f'M{cx - 11 * s:.1f} {cy + 4 * s:.1f} q {6 * s:.1f} {-13 * s:.1f} {12 * s:.1f} {-2 * s:.1f} q {6 * s:.1f} {11 * s:.1f} {11 * s:.1f} {1 * s:.1f}',
          stroke='#3E3573', sw=2.8)
        E(-7, -9, 6, 3.6, '#FFFFFF', rot=-28, op=.55)
    elif '植物细胞' in t:
        R(-28, -21, 56, 42, '#EAF6EC', r=8, stroke=GREEN)
        R(-23, -16, 46, 32, '#F4FBF2', r=6, stroke=_light(GREEN, .3))
        E(3, 0, 15, 11, '#CFE7F5', stroke=BLUE)
        C(-15, -8, 6.5, AMBER, _dark(AMBER, .3)); C(-15, -8, 2.6, _dark(AMBER, .3))
        for dx, dy in [(-16, 10), (17, -11), (18, 10)]:
            E(dx, dy, 7, 4.2, GREEN, rot=-24)
    elif '细胞' in t:
        E(0, 0, 29, 22, '#FDF1E4', stroke=AMBER)
        E(0, 0, 25, 18.5, 'none', stroke=_light(AMBER, .35))
        C(-5, 0, 9.5, _light(AMBER, .2), _dark(AMBER, .3)); C(-5, 0, 3.6, _dark(AMBER, .25))
        for dx, dy, r in [(14, -8, 4), (12, 8, 3.2), (-18, 10, 2.8), (19, 1, 2.4)]:
            C(dx, dy, r, _light(AMBER, .45), AMBER)
    elif '组织' in t:
        for r_ in range(3):
            for c_ in range(4):
                x = -27 + c_ * 18 + (8 if r_ % 2 else 0)
                y = -18 + r_ * 18
                R(x - 8, y - 7.5, 16, 15, _light(col, .78), r=5, stroke=col)
                C(x, y, 2.8, col)
    elif '植物器官' in t or '叶片' in t:
        leaf(-26, 24, 62, -42)
        P(f'M{cx - 26 * s:.1f} {cy + 24 * s:.1f} q {-7 * s:.1f} {6 * s:.1f} {-12 * s:.1f} {7 * s:.1f}', stroke=GREEN, sw=3.6)
    elif '器官' in t or '心脏' in t:
        P(f'M{cx:.1f} {cy + 24 * s:.1f} C{cx - 36 * s:.1f} {cy + 2 * s:.1f} {cx - 27 * s:.1f} {cy - 25 * s:.1f} {cx - 11 * s:.1f} {cy - 23 * s:.1f} '
          f'C{cx - 3 * s:.1f} {cy - 22 * s:.1f} {cx:.1f} {cy - 14 * s:.1f} {cx:.1f} {cy - 10 * s:.1f} '
          f'C{cx:.1f} {cy - 14 * s:.1f} {cx + 3 * s:.1f} {cy - 22 * s:.1f} {cx + 11 * s:.1f} {cy - 23 * s:.1f} '
          f'C{cx + 27 * s:.1f} {cy - 25 * s:.1f} {cx + 36 * s:.1f} {cy + 2 * s:.1f} {cx:.1f} {cy + 24 * s:.1f} Z',
          fill='#D64541', stroke=_dark('#D64541', .3), sw=1.6)
        P(f'M{cx - 24 * s:.1f} {cy + 2 * s:.1f} h{13 * s:.1f} l{5 * s:.1f} {-11 * s:.1f} l{7 * s:.1f} {19 * s:.1f} l{5 * s:.1f} {-8 * s:.1f} h{13 * s:.1f}',
          stroke='#FFFFFF', sw=2.6, op=.92)
        E(-14, -12, 6, 3.6, '#FFFFFF', rot=-28, op=.45)
    elif '系统' in t:
        pts = [(-26, -15), (0, -24), (26, -13), (-15, 13), (17, 15), (0, 0)]
        for x, y in pts[:-1]:
            P(f'M{cx:.1f} {cy:.1f} L{cx + x * s:.1f} {cy + y * s:.1f}', stroke=_light(col, .3), sw=2.4)
        for i, (x, y) in enumerate(pts):
            C(x, y, 9 if i == 5 else 7.5, col if i == 5 else _light(col, .25), '#FFFFFF', sw=2)
            C(x - 2.4, y - 2.6, 2, '#FFFFFF', op=.65)
    elif '个体' in t or '人体' in t:
        C(0, -21, 9.5, _light(col, .25), _dark(col, .25))
        P(f'M{cx:.1f} {cy - 11 * s:.1f} V{cy + 10 * s:.1f} M{cx - 19 * s:.1f} {cy - 3 * s:.1f} L{cx + 19 * s:.1f} {cy - 3 * s:.1f} '
          f'M{cx:.1f} {cy + 10 * s:.1f} L{cx - 15 * s:.1f} {cy + 27 * s:.1f} M{cx:.1f} {cy + 10 * s:.1f} L{cx + 15 * s:.1f} {cy + 27 * s:.1f}',
          stroke=col, sw=5.5)
        C(-3, -23, 1.6, INK); C(3, -23, 1.6, INK)
        P(f'M{cx - 3.4 * s:.1f} {cy - 17.5 * s:.1f} q {3.4 * s:.1f} {2.6 * s:.1f} {6.8 * s:.1f} {0:.1f}', stroke=INK, sw=1.5)
    elif '根' in t:
        P(f'M{cx - 32 * s:.1f} {cy - 8 * s:.1f} H{cx + 32 * s:.1f} V{cy + 30 * s:.1f} H{cx - 32 * s:.1f} Z',
          fill='#A68F66', stroke=_dark('#A68F66', .3), sw=1.4)
        for dx, dy in [(-22, 4), (18, 0), (-8, 20), (24, 18), (6, 8)]:
            C(dx, dy, 3, '#8C7A5B', op=.8)
        P(f'M{cx:.1f} {cy - 26 * s:.1f} V{cy - 8 * s:.1f}', stroke=GREEN, sw=4)
        leaf(0, -22, 24, -50); leaf(0, -18, 21, 198)
        P(f'M{cx:.1f} {cy - 8 * s:.1f} Q{cx - 3 * s:.1f} {cy + 10 * s:.1f} {cx - 1 * s:.1f} {cy + 27 * s:.1f}', stroke='#F3E5CF', sw=3.6)
        for yy, ln in [(0, 20), (8, 17), (16, 13)]:
            P(f'M{cx - 2 * s:.1f} {cy + yy * s:.1f} q {-ln * .6 * s:.1f} {3 * s:.1f} {-ln * s:.1f} {9 * s:.1f} '
              f'M{cx:.1f} {cy + yy * s:.1f} q {ln * .6 * s:.1f} {3 * s:.1f} {ln * s:.1f} {9 * s:.1f}', stroke='#F3E5CF', sw=2.2)
            for sgn in (-1, 1):
                for k in range(3):
                    P(f'M{cx + sgn * (ln * .45 + k * 4) * s:.1f} {cy + (yy + 4 + k * 2) * s:.1f} l{sgn * 4 * s:.1f} {4 * s:.1f}',
                      stroke='#FFFFFF', sw=1.2, op=.85)
    elif '空隙' in t or '孔隙' in t:
        R(-30, -24, 60, 48, '#C2AB84', r=8, stroke=_dark('#C2AB84', .3))
        for dx, dy, r, c in [(-18, -12, 12, '#8C7A5B'), (8, -15, 13, '#A68F66'), (20, 8, 11, '#8C7A5B'),
                             (-14, 13, 12, '#9A8560'), (2, 2, 9, '#B49B72')]:
            E(dx, dy, r, r * .76, c, rot=dx, stroke=_dark(c, .3))
        for dx, dy in [(-2, -13), (17, -4), (-20, 2)]:
            C(dx, dy, 6.5, '#EAF4FA', '#A9C6D8', sw=1.6); C(dx - 2, dy - 2, 1.8, '#FFFFFF')
        P(f'M{cx - 4 * s:.1f} {cy + 8 * s:.1f} q {7 * s:.1f} {9 * s:.1f} {7 * s:.1f} {13 * s:.1f} a{7 * s:.1f} {6.5 * s:.1f} 0 1 1 {-14 * s:.1f} {0:.1f} q {0:.1f} {-4 * s:.1f} {7 * s:.1f} {-13 * s:.1f} Z',
          fill=BLUE, stroke=_dark(BLUE, .25), sw=1.2)
    elif '土壤' in t or '颗粒' in t or '矿物质' in t:
        for dx, dy, r, c in [(-19, 8, 15, '#8C7A5B'), (4, -4, 18, '#A68F66'), (22, 10, 13, '#B49B72'),
                             (-4, 18, 13, '#9A8560'), (-24, -12, 10, '#C2AB84'), (20, -16, 10, '#8C7A5B')]:
            E(dx, dy, r, r * .76, c, rot=dx * 1.4, stroke=_dark(c, .32))
            E(dx - r * .3, dy - r * .32, r * .36, r * .17, '#FFFFFF', rot=-18, op=.38)
            C(dx + r * .3, dy + r * .2, 2.2, _dark(c, .35), op=.6)
        leaf(-26, -22, 22, -128, '#5E7C36')
    elif '有机质' in t or '腐殖质' in t:
        for dx, dy, a in [(-16, 8, 200), (2, -6, -30), (16, 12, 160), (-4, 18, 190)]:
            leaf(dx, dy, 30, a, '#5E7C36')
        for dx, dy in [(-20, -14), (18, -18), (24, 2)]:
            C(dx, dy, 3.4, '#4A3B28', op=.85)
    elif '植株' in t or '植物' in t or '花' in t:
        C(23, -22, 8, '#F2C14E', _dark('#F2C14E', .25))
        for k in range(8):
            a = _math.radians(k * 45)
            P(f'M{cx + (23 + 11 * _math.cos(a)) * s:.1f} {cy + (-22 + 11 * _math.sin(a)) * s:.1f} '
              f'L{cx + (23 + 15 * _math.cos(a)) * s:.1f} {cy + (-22 + 15 * _math.sin(a)) * s:.1f}', stroke='#F2C14E', sw=2.4)
        P(f'M{cx - 6 * s:.1f} {cy + 28 * s:.1f} Q{cx - 9 * s:.1f} {cy + 2 * s:.1f} {cx - 6 * s:.1f} {cy - 12 * s:.1f}', stroke=GREEN, sw=4)
        leaf(-8, 12, 30, 172); leaf(-7, 2, 27, -18)
        flower(-6, -20, 13)
        P(f'M{cx - 30 * s:.1f} {cy + 29 * s:.1f} Q{cx:.1f} {cy + 24 * s:.1f} {cx + 30 * s:.1f} {cy + 29 * s:.1f}', stroke='#8C7A5B', sw=4)
    elif '明确' in t or '问题' in t or '需求' in t:
        R(-20, -27, 40, 54, '#FFFFFF', r=6, stroke=col)
        R(-9, -32, 18, 11, col, r=4)
        for i, ww in enumerate((26, 26, 17)):
            R(-13, -12 + i * 11, ww, 4.5, _light(col, .55), r=2.2)
        C(15, 15, 13, 'none', INK, sw=3.4)
        C(15, 15, 12, '#DCEFF5', op=.45)
        P(f'M{cx + 24 * s:.1f} {cy + 24 * s:.1f} l{9 * s:.1f} {9 * s:.1f}', stroke=INK, sw=5)
        P(f'M{cx + 15 * s:.1f} {cy + 9 * s:.1f} v{9 * s:.1f}', stroke=RED, sw=3.4); C(15, 22, 2.2, RED)
    elif '设计' in t or '方案' in t:
        R(-30, -24, 60, 48, '#EAF3FA', r=6, stroke=BLUE)
        for i in range(4):
            P(f'M{cx - 30 * s:.1f} {cy + (-12 + i * 12) * s:.1f} H{cx + 30 * s:.1f}', stroke=_light(BLUE, .72), sw=1.2)
        for i in range(5):
            P(f'M{cx + (-18 + i * 12) * s:.1f} {cy - 24 * s:.1f} V{cy + 24 * s:.1f}', stroke=_light(BLUE, .72), sw=1.2)
        gear(-9, -2, 15, BLUE)
        P(f'M{cx + 12 * s:.1f} {cy + 20 * s:.1f} l{16 * s:.1f} {-26 * s:.1f} l{7 * s:.1f} {4 * s:.1f} l{-16 * s:.1f} {26 * s:.1f} l{-9 * s:.1f} {3 * s:.1f} Z',
          fill='#F2C14E', stroke=_dark('#F2C14E', .35), sw=1.4)
    elif '制作' in t or '打印' in t or '样件' in t or '制造' in t:
        R(-30, -28, 60, 8, '#5A6E78', r=3)
        R(-30, -28, 7, 52, '#5A6E78', r=3); R(23, -28, 7, 52, '#5A6E78', r=3)
        R(-8, -24, 16, 13, AMBER, r=3, stroke=_dark(AMBER, .3))
        P(f'M{cx:.1f} {cy - 11 * s:.1f} l{-4 * s:.1f} {8 * s:.1f} h{8 * s:.1f} Z', fill=INK)
        for i, ww in enumerate((34, 30, 24, 17)):
            R(-ww / 2, 18 - i * 7, ww, 5.6, _light(TEAL2, i * .13), r=2.4, stroke=_dark(TEAL2, .15))
        R(-32, 24, 64, 6, '#8FA3AD', r=3)
        C(0, -17, 2.6, '#FFFFFF', op=.8)
    elif '测试' in t or '评估' in t or '评价' in t:
        R(-24, -28, 48, 56, '#FFFFFF', r=7, stroke=col)
        for i in range(3):
            R(-17, -18 + i * 15, 11, 11, '#EAF6F0', r=3, stroke=GREEN)
            P(f'M{cx - 14.5 * s:.1f} {cy + (-12.5 + i * 15) * s:.1f} l{3.4 * s:.1f} {3.6 * s:.1f} l{6 * s:.1f} {-7 * s:.1f}',
              stroke=GREEN, sw=2.6)
            R(-1, -15 + i * 15, 19 - i * 4, 4.6, _light(col, .55), r=2.3)
        C(19, 20, 11, GREEN, '#FFFFFF', sw=2.4)
        P(f'M{cx + 13.5 * s:.1f} {cy + 20 * s:.1f} l{4 * s:.1f} {4.2 * s:.1f} l{7.5 * s:.1f} {-8.4 * s:.1f}', stroke='#FFFFFF', sw=3)
    elif '改进' in t or '迭代' in t or '优化' in t:
        gear(-8, 4, 19, col)
        gear(19, -15, 12, AMBER)
        P(f'M{cx + 24 * s:.1f} {cy + 22 * s:.1f} A{27 * s:.1f} {27 * s:.1f} 0 0 1 {cx - 26 * s:.1f} {cy + 18 * s:.1f}',
          stroke=AMBER, sw=3.2)
        P(f'M{cx - 26 * s:.1f} {cy + 18 * s:.1f} l{-1 * s:.1f} {-10 * s:.1f} l{10 * s:.1f} {4 * s:.1f} Z', fill=AMBER, stroke=AMBER)
    elif '物理' in t:
        R(-26, -8, 30, 30, '#CFE7F5', r=6, stroke=BLUE)
        P(f'M{cx - 26 * s:.1f} {cy - 8 * s:.1f} l{9 * s:.1f} {-13 * s:.1f} h{30 * s:.1f} l{-9 * s:.1f} {13 * s:.1f} '
          f'M{cx + 4 * s:.1f} {cy - 8 * s:.1f} l{9 * s:.1f} {-13 * s:.1f} v{30 * s:.1f} l{-9 * s:.1f} {13 * s:.1f}',
          fill='#EAF4FA', stroke=BLUE, sw=1.8)
        P(f'M{cx - 19 * s:.1f} {cy - 1 * s:.1f} l{8 * s:.1f} {8 * s:.1f} M{cx - 11 * s:.1f} {cy - 1 * s:.1f} l{-8 * s:.1f} {8 * s:.1f}',
          stroke='#FFFFFF', sw=2.2, op=.9)
        P(f'M{cx + 18 * s:.1f} {cy - 2 * s:.1f} q {9 * s:.1f} {12 * s:.1f} {9 * s:.1f} {17 * s:.1f} a{9 * s:.1f} {8.5 * s:.1f} 0 1 1 {-18 * s:.1f} {0:.1f} q {0:.1f} {-5 * s:.1f} {9 * s:.1f} {-17 * s:.1f} Z',
          fill=BLUE, stroke=_dark(BLUE, .25), sw=1.3)
        E(14.5, 13, 2.6, 4.4, '#FFFFFF', rot=14, op=.6)
    elif '化学' in t:
        P(f'M{cx - 6 * s:.1f} {cy - 28 * s:.1f} h{12 * s:.1f} v{16 * s:.1f} l{15 * s:.1f} {26 * s:.1f} a{6 * s:.1f} {6 * s:.1f} 0 0 1 {-5 * s:.1f} {9 * s:.1f} '
          f'h{-32 * s:.1f} a{6 * s:.1f} {6 * s:.1f} 0 0 1 {-5 * s:.1f} {-9 * s:.1f} l{15 * s:.1f} {-26 * s:.1f} Z',
          fill='#FDF3F1', stroke=RED, sw=2.2)
        P(f'M{cx - 15 * s:.1f} {cy + 8 * s:.1f} h{30 * s:.1f} l{7 * s:.1f} {12 * s:.1f} h{-44 * s:.1f} Z', fill=_light(RED, .35), stroke='none', op=.9)
        for dx, dy, r in [(-8, 14, 3.4), (4, 10, 2.6), (10, 17, 3), (-2, -2, 2.4), (6, -12, 3.2), (-7, -20, 2.4)]:
            C(dx, dy, r, '#FFFFFF', _light(RED, .3), op=.95)
        R(-9, -32, 18, 6, RED, r=3)
    elif '判断' in t or '依据' in t:
        P(f'M{cx:.1f} {cy - 26 * s:.1f} V{cy + 20 * s:.1f} M{cx - 26 * s:.1f} {cy - 18 * s:.1f} H{cx + 26 * s:.1f}', stroke=INK, sw=3.4)
        C(0, -26, 5, AMBER, _dark(AMBER, .3))
        for sgn in (-1, 1):
            P(f'M{cx + sgn * 26 * s:.1f} {cy - 18 * s:.1f} l{-11 * s:.1f} {18 * s:.1f} M{cx + sgn * 26 * s:.1f} {cy - 18 * s:.1f} l{11 * s:.1f} {18 * s:.1f}',
              stroke=INK, sw=1.8)
            P(f'M{cx + (sgn * 26 - 14) * s:.1f} {cy:.1f} a{14 * s:.1f} {8 * s:.1f} 0 0 0 {28 * s:.1f} {0:.1f} Z',
              fill=AMBER, stroke=_dark(AMBER, .3), sw=1.4)
        R(-16, 20, 32, 7, INK, r=3.5)
    elif '威胁' in t or '流失' in t or '荒漠' in t:
        P(f'M{cx - 32 * s:.1f} {cy + 26 * s:.1f} L{cx - 14 * s:.1f} {cy + 2 * s:.1f} L{cx - 4 * s:.1f} {cy + 12 * s:.1f} '
          f'L{cx + 8 * s:.1f} {cy - 4 * s:.1f} L{cx + 32 * s:.1f} {cy + 26 * s:.1f} Z', fill='#D9BE8C', stroke=_dark('#D9BE8C', .35), sw=1.5)
        P(f'M{cx - 8 * s:.1f} {cy + 26 * s:.1f} l{5 * s:.1f} {-12 * s:.1f} l{-6 * s:.1f} {-7 * s:.1f} M{cx + 14 * s:.1f} {cy + 26 * s:.1f} l{-4 * s:.1f} {-10 * s:.1f} l{7 * s:.1f} {-6 * s:.1f}',
          stroke='#8A6D3B', sw=2.2)
        C(20, -20, 9, '#F2C14E', _dark('#F2C14E', .3))
        for k in range(8):
            a = _math.radians(k * 45)
            P(f'M{cx + (20 + 12 * _math.cos(a)) * s:.1f} {cy + (-20 + 12 * _math.sin(a)) * s:.1f} '
              f'L{cx + (20 + 16 * _math.cos(a)) * s:.1f} {cy + (-20 + 16 * _math.sin(a)) * s:.1f}', stroke='#F2C14E', sw=2.4)
        P(f'M{cx - 22 * s:.1f} {cy + 4 * s:.1f} q {3 * s:.1f} {-16 * s:.1f} {-4 * s:.1f} {-24 * s:.1f}', stroke='#8A5A3B', sw=3.4)
    elif '原因' in t or '成因' in t:
        R(-28, 2, 34, 26, '#B9C2C9', r=3, stroke='#7E8A92')
        R(-24, -24, 9, 28, '#8FA3AD', r=2, stroke='#6E8A96'); R(-9, -18, 9, 22, '#8FA3AD', r=2, stroke='#6E8A96')
        for dx, dy, r in [(-19, -31, 6), (-12, -38, 8), (2, -27, 5.5)]:
            C(dx, dy, r, '#D8DEE2', op=.92)
        for i in range(3):
            R(-23 + i * 11, 10, 7, 8, '#F2C14E', r=1.6)
        P(f'M{cx + 12 * s:.1f} {cy + 28 * s:.1f} q {10 * s:.1f} {-14 * s:.1f} {20 * s:.1f} {-16 * s:.1f}', stroke=RED, sw=3.2)
        P(f'M{cx + 32 * s:.1f} {cy + 12 * s:.1f} l{-11 * s:.1f} {0:.1f} l{6 * s:.1f} {9 * s:.1f} Z', fill=RED, stroke=RED)
    elif '措施' in t or '对策' in t or '保护' in t:
        P(f'M{cx:.1f} {cy - 29 * s:.1f} L{cx + 24 * s:.1f} {cy - 20 * s:.1f} V{cy + 4 * s:.1f} '
          f'C{cx + 24 * s:.1f} {cy + 19 * s:.1f} {cx + 12 * s:.1f} {cy + 26 * s:.1f} {cx:.1f} {cy + 30 * s:.1f} '
          f'C{cx - 12 * s:.1f} {cy + 26 * s:.1f} {cx - 24 * s:.1f} {cy + 19 * s:.1f} {cx - 24 * s:.1f} {cy + 4 * s:.1f} '
          f'V{cy - 20 * s:.1f} Z', fill=_light(GREEN, .72), stroke=GREEN, sw=2.4)
        P(f'M{cx:.1f} {cy + 16 * s:.1f} V{cy - 4 * s:.1f}', stroke=GREEN, sw=3.6)
        leaf(0, -2, 24, -54); leaf(0, 4, 21, 198)
        P(f'M{cx - 13 * s:.1f} {cy + 17 * s:.1f} Q{cx:.1f} {cy + 13 * s:.1f} {cx + 13 * s:.1f} {cy + 17 * s:.1f}', stroke='#8C7A5B', sw=3.4)
    elif '水' in t:
        P(f'M{cx:.1f} {cy - 28 * s:.1f} q {17 * s:.1f} {23 * s:.1f} {17 * s:.1f} {33 * s:.1f} a{17 * s:.1f} {16 * s:.1f} 0 1 1 {-34 * s:.1f} {0:.1f} '
          f'q {0:.1f} {-10 * s:.1f} {17 * s:.1f} {-33 * s:.1f} Z', fill=_light(BLUE, .3), stroke=_dark(BLUE, .2), sw=1.8)
        E(-7, 6, 4.4, 8, '#FFFFFF', rot=16, op=.65)
        P(f'M{cx - 9 * s:.1f} {cy + 15 * s:.1f} q {9 * s:.1f} {6 * s:.1f} {18 * s:.1f} {0:.1f}', stroke='#FFFFFF', sw=2.4, op=.8)
    elif '空气' in t or '气' in t:
        for i, yy in enumerate((-16, 0, 16)):
            P(f'M{cx - 30 * s:.1f} {cy + yy * s:.1f} h{(38 - i * 6) * s:.1f} a{8 * s:.1f} {8 * s:.1f} 0 1 1 {-8 * s:.1f} {-8 * s:.1f}',
              stroke=_light(BLUE, .25), sw=3.6)
        for dx, dy in [(24, -22), (28, 12), (-24, 24)]:
            C(dx, dy, 3, _light(BLUE, .45), BLUE)
    elif '单质' in t or '纯净物' in t:
        for dx, dy in [(-18, -12), (14, -16), (-6, 8), (20, 12), (-24, 14)]:
            C(dx - 8, dy, 9, _light(col, .3), _dark(col, .25)); C(dx + 8, dy, 9, _light(col, .3), _dark(col, .25))
            E(dx - 11, dy - 3.4, 3.2, 1.9, '#FFFFFF', rot=-28, op=.6)
    elif '化合物' in t:
        for dx, dy in [(-18, -12), (14, -16), (-6, 8), (20, 12), (-24, 14)]:
            C(dx - 8, dy, 9.5, _light(AMBER, .3), _dark(AMBER, .25)); C(dx + 8, dy, 7.5, _light(BLUE, .3), _dark(BLUE, .25))
    elif '混合物' in t or '物质' in t:
        for dx, dy, r, c in [(-20, -10, 10, TEAL2), (2, -18, 8, AMBER), (22, -6, 11, BLUE),
                             (-12, 12, 9, RED), (14, 14, 8, GREEN), (-28, 16, 6.5, VIOLET)]:
            C(dx, dy, r, _light(c, .3), _dark(c, .25)); E(dx - r * .36, dy - r * .42, r * .34, r * .19, '#FFFFFF', rot=-28, op=.6)
    else:
        C(0, 0, 27, _light(col, .82), _light(col, .35), sw=1.8)
        C(0, 0, 19, _light(col, .55), col, sw=1.6)
        C(0, 0, 10.5, col, _dark(col, .25))
        E(-4, -5, 4, 2.4, '#FFFFFF', rot=-28, op=.6)
        for k in range(6):
            a = _math.radians(k * 60 + 20)
            C(23 * _math.cos(a), 23 * _math.sin(a), 3.2, _light(col, .2), '#FFFFFF', sw=1.4)
    return ''.join(g)


_MOTIF_KEYS = ('幼虫', '蛹', '成虫', '蝴蝶', '卵', '传粉', '受精', '果实', '结果', '萌发', '种子',
               '细菌', '真菌', '病毒', '细胞', '组织', '器官', '系统', '个体', '根', '土壤', '颗粒',
               '空隙', '有机质', '植株', '植物', '花', '明确', '问题', '需求', '设计', '方案', '制作',
               '打印', '样件', '制造', '测试', '评估', '评价', '改进', '迭代', '优化', '物理', '化学',
               '判断', '依据', '威胁', '原因', '成因', '措施', '对策', '保护', '单质', '化合物',
               '纯净物', '混合物', '物质', '水', '空气')


def _motif(text, cx, cy, s=1.0, col=TEAL):
    """text 可为 '标题|说明'：标题含关键词时只按标题选景，避免说明抢匹配。"""
    head, _, tail = str(text).partition('|')
    use = head if any(k in head for k in _MOTIF_KEYS) else head + tail
    return _motif_draw(use, cx, cy, s, col)


# ---------------- 通用图形 ----------------
_PALETTE = [TEAL, BLUE, GREEN, AMBER, RED, VIOLET, '#8C7A5B', '#C96F9B']


def fig_flow(steps, w=980, h=300, note=''):
    """横向流程条，steps=[(主文, 副文)]，副文可用 | 分行。卡片依次入场，箭头带流动点。"""
    uid = _uid('flow')
    n = max(len(steps), 1)
    gap = 36
    cw = (w - 44 - gap * (n - 1)) / n
    ch = h - (78 if note else 52)
    y = 18
    cols = [_PALETTE[i % len(_PALETTE)] for i in range(n)]
    out = [f'<svg viewBox="0 0 {w} {h}" class="fig-svg">', _stage_style(uid),
           _defs(uid, cols + [TEAL2]), _bg(uid, w, h)]
    # 进度轨道（卡片之下）
    out.append(f'<line x1="{22 + cw / 2:.1f}" y1="{y + ch + 16}" x2="{w - 22 - cw / 2:.1f}" y2="{y + ch + 16}" '
               f'stroke="{LINE}" stroke-width="5" stroke-linecap="round"/>')
    out.append(f'<line class="{uid}-grow" x1="{22 + cw / 2:.1f}" y1="{y + ch + 16}" x2="{w - 22 - cw / 2:.1f}" '
               f'y2="{y + ch + 16}" stroke="{TEAL2}" stroke-width="5" stroke-linecap="round" opacity=".75"/>')
    for i, (main, sub) in enumerate(steps):
        x = 22 + i * (cw + gap)
        col = cols[i]
        lines = []
        for part in str(sub).split('|'):
            lines += _wrap(part, cw - 34, 14.5)
        lines = lines[:3]
        inner = [_ground(x + cw / 2, y + ch + 7, cw * .42, .10),
                 _card2(uid, x, y, cw, ch, _light(col, .55)),
                 f'<path d="M{x:.1f} {y + 16:.1f} a16 16 0 0 1 16 -16 h{cw - 32:.1f} a16 16 0 0 1 16 16 v10 h{-cw:.1f} Z" '
                 f'fill="url(#{uid}-g{i})" opacity=".92"/>',
                 f'<circle cx="{x + cw / 2:.1f}" cy="{y + 62:.1f}" r="40" fill="{_light(col, .88)}"/>',
                 f'<circle cx="{x + cw / 2:.1f}" cy="{y + 62:.1f}" r="40" fill="none" stroke="{_light(col, .5)}" '
                 f'stroke-width="1.4" stroke-dasharray="3 6"/>',
                 f'<g class="{uid}-bob" style="animation-delay:{-i * .7:.1f}s">'
                 + _motif(f'{main}|{sub}', x + cw / 2, y + 62, min(1.02, cw / 190), col) + '</g>',
                 _badge(x + 24, y + 24, i + 1, col),
                 _txt(x + cw / 2, y + 132, main, _fit_fs(main, cw - 30, 23), INK, weight=800)]
        for k, line in enumerate(lines):
            inner.append(_txt(x + cw / 2, y + 158 + k * 21, line, 14.5, MUT))
        inner.append(f'<circle cx="{x + cw / 2:.1f}" cy="{y + ch + 16}" r="7" fill="{col}" stroke="#FFFFFF" stroke-width="2.4"/>')
        out.append(_part(f'{main}{sub}', ''.join(inner), f'{uid}-in', i * 0.28))
        if i < n - 1:
            ax1, ax2, ay = x + cw + 4, x + cw + gap - 5, y + ch / 2
            out.append(f'<path class="{uid}-flow" d="M{ax1:.1f} {ay:.1f} H{ax2:.1f}" fill="none" stroke="{TEAL2}" '
                       f'stroke-width="3" marker-end="url(#{uid}-ar{n})"/>'
                       f'<circle r="4" fill="{TEAL}"><animateMotion dur="1.6s" begin="{i * .28:.2f}s" '
                       f'repeatCount="indefinite" path="M{ax1:.1f} {ay:.1f} H{ax2:.1f}"/></circle>')
    if note:
        out.append(_txt(w / 2, h - 14, note, _fit_fs(note, w - 70, 15.5), FAINT, weight=600))
    out.append('</svg>')
    return ''.join(out)


def fig_cycle(nodes, w=760, h=560, cx=380, cy=272, r=185, note=''):
    """环形循环：节点依次高亮，旅行点沿环运行，节点卡带实物小景。"""
    uid = _uid('cyc')
    n = max(len(nodes), 1)
    pct = 100 / n
    extra = (
        f'.{uid}-hl{{opacity:0;animation:{uid}-hl {n * 2}s var(--ease-in-out,ease-in-out) infinite}}'
        f'@keyframes {uid}-hl{{0%{{opacity:0}}3%,{max(pct - 3, 4):.1f}%{{opacity:1}}{min(pct + 2, 99):.1f}%,100%{{opacity:0}}}}'
        f'.{uid}-bdg{{transform-box:fill-box;transform-origin:center;animation:{uid}-bdg {n * 2}s var(--ease-in-out,ease-in-out) infinite}}'
        f'@keyframes {uid}-bdg{{0%,100%{{transform:scale(1)}}{min(pct / 2, 12):.1f}%{{transform:scale(1.32)}}{min(pct, 24):.1f}%{{transform:scale(1)}}}}')
    cols = [_PALETTE[i % len(_PALETTE)] for i in range(n)]
    out = [f'<svg viewBox="0 0 {w} {h}" class="fig-svg">', _stage_style(uid, extra),
           _defs(uid, cols + [TEAL2]), _bg(uid, w, h)]
    bw, bh = 184, 112
    # 中心：同心环 + 循环箭头 + 说明
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r - 62}" fill="url(#{uid}-glow)"/>')
    out.append(f'<g class="{uid}-spin" style="transform-origin:{cx}px {cy}px;animation-duration:26s">'
               f'<circle cx="{cx}" cy="{cy}" r="{r - 58}" fill="none" stroke="{_light(TEAL2, .45)}" '
               f'stroke-width="1.8" stroke-dasharray="4 9"/></g>')
    for k in range(3):
        a0 = _math.radians(k * 120 - 90)
        a1 = _math.radians(k * 120 + 62)
        rr = r - 76
        out.append(f'<path d="M{cx + rr * _math.cos(a0):.1f} {cy + rr * _math.sin(a0):.1f} '
                   f'A{rr} {rr} 0 0 1 {cx + rr * _math.cos(a1):.1f} {cy + rr * _math.sin(a1):.1f}" fill="none" '
                   f'stroke="{TEAL2}" stroke-width="3.4" stroke-linecap="round" opacity=".8" marker-end="url(#{uid}-ar{n})"/>')
    if note:
        lines = _wrap(note, 190, 16.5)[:3]
        for k, line in enumerate(lines):
            out.append(_txt(cx, cy + 6 + (k - (len(lines) - 1) / 2) * 25, line, 16.5, TEAL, weight=800))
    # 环形箭头（节点之下）
    for i in range(n):
        a0 = -_math.pi / 2 + 2 * _math.pi * (i + 0.17) / n
        a1 = -_math.pi / 2 + 2 * _math.pi * (i + 0.79) / n
        rr = r - 4
        x0, y0 = cx + rr * _math.cos(a0), cy + rr * _math.sin(a0)
        x1, y1 = cx + rr * _math.cos(a1), cy + rr * _math.sin(a1)
        out.append(f'<path d="M{x0:.1f} {y0:.1f} A{rr} {rr} 0 0 1 {x1:.1f} {y1:.1f}" fill="none" '
                   f'stroke="{_light(cols[i], .35)}" stroke-width="5" stroke-linecap="round" opacity=".65"/>')
        out.append(f'<path class="{uid}-flow" d="M{x0:.1f} {y0:.1f} A{rr} {rr} 0 0 1 {x1:.1f} {y1:.1f}" fill="none" '
                   f'stroke="{cols[i]}" stroke-width="3" marker-end="url(#{uid}-ar{i})"/>')
    for i, (main, sub) in enumerate(nodes):
        a = -_math.pi / 2 + 2 * _math.pi * i / n
        x = min(max(cx + r * _math.cos(a), bw / 2 + 8), w - bw / 2 - 8)
        y = min(max(cy + r * _math.sin(a), bh / 2 + 8), h - bh / 2 - 8)
        col = cols[i]
        lines = _wrap(sub, bw - 86, 13.5)[:2]
        inner = [_ground(x, y + bh / 2 + 6, bw * .4, .10),
                 _card2(uid, x - bw / 2, y - bh / 2, bw, bh, _light(col, .5)),
                 f'<circle cx="{x - bw / 2 + 42:.1f}" cy="{y:.1f}" r="36" fill="{_light(col, .88)}"/>',
                 _motif(f'{main}|{sub}', x - bw / 2 + 42, y, .92, col),
                 f'<g class="{uid}-bdg" style="animation-delay:{i * 2}s">'
                 + _badge(x - bw / 2 + 20, y - bh / 2 + 20, i + 1, col, 13) + '</g>',
                 _txt(x - bw / 2 + 86, y - 12, main, _fit_fs(main, bw - 94, 21), INK, anchor='start', weight=800)]
        for k, line in enumerate(lines):
            inner.append(_txt(x - bw / 2 + 86, y + 14 + k * 19, line, 13.5, MUT, anchor='start'))
        inner.append(f'<rect class="{uid}-hl" style="animation-delay:{i * 2}s" x="{x - bw / 2:.1f}" y="{y - bh / 2:.1f}" '
                     f'width="{bw}" height="{bh}" rx="16" fill="none" stroke="{col}" stroke-width="3.4"/>')
        out.append(_part(f'{main}{sub}', ''.join(inner), f'{uid}-in', i * 0.3))
    # 旅行点沿整环运行（自顶部顺时针）
    rr = r - 4
    circ = (f'M{cx} {cy - rr} A{rr} {rr} 0 1 1 {cx - .1} {cy - rr}')
    out.append(f'<circle r="7.5" fill="{TEAL}" stroke="#FFFFFF" stroke-width="2.4">'
               f'<animateMotion dur="{n * 2}s" repeatCount="indefinite" path="{circ}"/></circle>')
    out.append('</svg>')
    return ''.join(out)


def fig_compare(cols, w=980, h=560):
    """cols=[(标题, 颜色, [要点...])]；列头带小景，要点逐行入场。"""
    uid = _uid('cmp')
    n = max(len(cols), 1)
    gap = 20
    cw = (w - 24 - gap * (n - 1)) / n
    out = [f'<svg viewBox="0 0 {w} {h}" class="fig-svg">', _stage_style(uid),
           _defs(uid, [c[1] for c in cols]), _bg(uid, w, h)]
    for i, (title, color, items) in enumerate(cols):
        x = 12 + i * (cw + gap)
        inner = [_ground(x + cw / 2, h - 22, cw * .42, .10),
                 _card2(uid, x, 12, cw, h - 40, _light(color, .55), r=18),
                 f'<path d="M{x:.1f} 30 a18 18 0 0 1 18 -18 h{cw - 36:.1f} a18 18 0 0 1 18 18 v62 h{-cw:.1f} Z" '
                 f'fill="url(#{uid}-g{i})"/>',
                 f'<circle cx="{x + cw - 52:.1f}" cy="52" r="36" fill="#FFFFFF" opacity=".92"/>',
                 _motif(title + '|' + ''.join(items), x + cw - 52, 52, .88, color),
                 _txt(x + 24, 50, title, _fit_fs(title, cw - 126, 25), '#FFFFFF', anchor='start', weight=800),
                 _txt(x + 24, 78, f'{len(items)} 个要点', 13.5, '#FFFFFF', anchor='start', weight=600)]
        wrapped = [_wrap(it, cw - 78, 16) for it in items]
        total = sum(len(v) for v in wrapped)
        avail = h - 40 - 116
        row_gap = 12
        line_h = min(24, (avail - row_gap * max(len(items) - 1, 0)) / max(total, 1))
        ty = 116
        for j, lines in enumerate(wrapped):
            rh = len(lines) * line_h + 14
            row = [f'<rect x="{x + 14:.1f}" y="{ty:.1f}" width="{cw - 28:.1f}" height="{rh:.1f}" rx="12" '
                   f'fill="{_light(color, .92)}" stroke="{_light(color, .68)}" stroke-width="1.2"/>',
                   f'<circle cx="{x + 36:.1f}" cy="{ty + rh / 2:.1f}" r="11" fill="{color}"/>',
                   f'<path d="M{x + 31.5:.1f} {ty + rh / 2:.1f} l3.2 3.4 l6 -7" fill="none" stroke="#FFFFFF" '
                   f'stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>']
            for k, line in enumerate(lines):
                row.append(_txt(x + 56, ty + 7 + line_h * (k + .72), line,
                                _fit_fs(line, cw - 78, 16), '#1F3A46', anchor='start', weight=600))
            inner.append(f'<g class="{uid}-in" style="animation-delay:{i * .22 + j * .16:.2f}s">{"".join(row)}</g>')
            ty += rh + row_gap
        out.append(_part(title + ''.join(items), ''.join(inner), f'{uid}-in', i * 0.22))
    out.append('</svg>')
    return ''.join(out)


def fig_bars(items, w=900, h=460, unit='%', title=''):
    """items=[(名称, 数值, 颜色)]；网格线+渐变条生长动画+数值胶囊。"""
    uid = _uid('bar')
    out = [f'<svg viewBox="0 0 {w} {h}" class="fig-svg">', _stage_style(uid),
           _defs(uid, [c[2] for c in items]), _bg(uid, w, h)]
    if title:
        out.append(_txt(24, 40, title, _fit_fs(title, w - 160, 21), INK, anchor='start', weight=800))
        out.append(_pill(w - 76, 32, f'单位：{unit}', TEAL, 13))
    maxv = max([i[1] for i in items] + [1])
    # 漂亮刻度上限：向上取整到 1/2/5×10^k
    mag = 10 ** _math.floor(_math.log10(maxv)) if maxv > 0 else 1
    nice = next(m * mag for m in (1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10) if m * mag >= maxv)
    name_w = min(250, max(130, max(_textw(i[0], 17) for i in items) + 30))
    bar_x = 24 + name_w
    bar_w = w - bar_x - 118
    top = 78 if title else 44
    avail = h - top - 52
    bh = min(46, avail / max(len(items), 1) * .62)
    gap = (avail - bh * len(items)) / max(len(items) - 1, 1) if len(items) > 1 else 0
    # 竖网格线与刻度（条之下）
    for k in range(5):
        gx = bar_x + bar_w * k / 4
        val = nice * k / 4
        lab = f'{val:g}'
        out.append(f'<line x1="{gx:.1f}" y1="{top - 10}" x2="{gx:.1f}" y2="{top + avail + 6}" '
                   f'stroke="{LINE}" stroke-width="1.3" stroke-dasharray="4 5"/>')
        out.append(_txt(gx, top + avail + 30, lab, 13, FAINT))
    out.append(f'<line x1="{bar_x}" y1="{top - 10}" x2="{bar_x}" y2="{top + avail + 6}" stroke="#B9D2DC" stroke-width="2"/>')
    for k, (name, v, color) in enumerate(items):
        y = top + k * (bh + gap)
        bw = max(v / nice * bar_w, 6)
        inner = [_txt(bar_x - 16, y + bh / 2 + 6, name, _fit_fs(name, name_w - 22, 17),
                      '#1F3A46', anchor='end', weight=700),
                 f'<rect x="{bar_x}" y="{y:.1f}" width="{bar_w}" height="{bh:.1f}" rx="{bh / 2:.1f}" fill="#EEF5F8"/>',
                 f'<g class="{uid}-grow" style="animation-delay:{k * .22:.2f}s">'
                 f'<rect x="{bar_x}" y="{y:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="{bh / 2:.1f}" fill="url(#{uid}-g{k})"/>'
                 f'<rect x="{bar_x + 6}" y="{y + 5:.1f}" width="{max(bw - 12, 0):.1f}" height="{bh * .3:.1f}" '
                 f'rx="{bh * .15:.1f}" fill="#FFFFFF" opacity=".38"/></g>',
                 _sphere(bar_x + bw, y + bh / 2, min(10, bh * .3), f'{uid}-b{k}', _dark(color, .2)),
                 _pill(min(bar_x + bw + 52, w - 58), y + bh / 2, f'{v:g}{unit}', color, 15,
                       fill=_light(color, .9), tcol=_dark(color, .28))]
        out.append(_part(str(name), ''.join(inner), f'{uid}-in', k * 0.18))
    out.append('</svg>')
    return ''.join(out)


def fig_mind(center, branches, w=1340, h=360):
    """中心概念 + 左右分支的知识网络。branches=[(标题, 说明, 颜色)]"""
    uid = _uid('mind')
    cx, cy = w / 2, h / 2
    out = [f'<svg viewBox="0 0 {w} {h}" class="fig-svg">', _stage_style(uid),
           _defs(uid, [b[2] for b in branches]), _bg(uid, w, h)]
    left = [(i, b) for i, b in enumerate(branches) if i % 2 == 0]
    right = [(i, b) for i, b in enumerate(branches) if i % 2 == 1]
    wbox = min(322, (w / 2 - 196))
    # 先画连接线（卡片之下），带描绘动画与流动点
    placed = []
    for items, side in ((left, -1), (right, 1)):
        if not items:
            continue
        spacing = min(98, (h - 92) / max(1, len(items) - 1)) if len(items) > 1 else 0
        hbox = min(80, spacing - 14) if len(items) > 1 else 80
        bx = cx + 196 if side > 0 else cx - 196 - wbox
        for k, (i, (t, d, c)) in enumerate(items):
            y = cy + (k - (len(items) - 1) / 2) * spacing
            placed.append((i, t, d, c, bx, y, hbox, side))
            x_edge = bx if side > 0 else bx + wbox
            x_c = cx + 124 if side > 0 else cx - 124
            mx = (x_c + x_edge) / 2
            path = f'M{x_c:.1f} {cy:.1f} C {mx:.1f} {cy:.1f}, {mx:.1f} {y:.1f}, {x_edge:.1f} {y:.1f}'
            out.append(f'<path class="{uid}-draw" pathLength="100" style="animation-delay:{i * .16:.2f}s" d="{path}" '
                       f'fill="none" stroke="{c}" stroke-width="2.6" opacity=".6" stroke-linecap="round"/>')
            out.append(f'<circle r="4" fill="{c}"><animateMotion dur="2.8s" begin="{i * .35:.2f}s" '
                       f'repeatCount="indefinite" path="{path}"/></circle>')
    # 中心卡
    clines = _wrap(center, 216, 24)[:2]
    center_inner = [_ground(cx, cy + 58, 118, .16),
                    f'<rect x="{cx - 124}" y="{cy - 50}" width="248" height="100" rx="20" fill="url(#{uid}-teal)" '
                    f'filter="url(#{uid}-sh)"/>',
                    f'<rect x="{cx - 124}" y="{cy - 50}" width="248" height="100" rx="20" fill="url(#{uid}-dots)" opacity=".35"/>',
                    f'<circle cx="{cx}" cy="{cy - 50}" r="17" fill="#FFFFFF" stroke="{TEAL}" stroke-width="2.4"/>',
                    _motif(center, cx, cy - 50, .42, TEAL)]
    for k, line in enumerate(clines):
        center_inner.append(_txt(cx, cy + 10 + (k - (len(clines) - 1) / 2) * 31, line,
                                 _fit_fs(line, 216, 24), '#FFFFFF', weight=800))
    out.append(_part(center, ''.join(center_inner), f'{uid}-pop', 0))
    for i, t, d, c, bx, y, hbox, side in sorted(placed):
        dlines = _wrap(d, wbox - 104, 14)[:2]
        inner = [_ground(bx + wbox / 2, y + hbox / 2 + 5, wbox * .4, .09),
                 _card2(uid, bx, y - hbox / 2, wbox, hbox, _light(c, .55), r=14),
                 f'<rect x="{bx + 3:.1f}" y="{y - hbox / 2 + 9:.1f}" width="6" height="{hbox - 18:.1f}" rx="3" fill="{c}"/>',
                 f'<circle cx="{bx + 52:.1f}" cy="{y:.1f}" r="31" fill="{_light(c, .88)}"/>',
                 _motif(t + '|' + d, bx + 52, y, .8, c),
                 _txt(bx + 94, y - 6 if dlines else y + 6, t, _fit_fs(t, wbox - 110, 18),
                      INK, anchor='start', weight=800)]
        for k, line in enumerate(dlines):
            inner.append(_txt(bx + 94, y + 17 + k * 19, line, 14, MUT, anchor='start'))
        out.append(_part(t + d, ''.join(inner), f'{uid}-in', 0.25 + i * 0.16))
    out.append('</svg>')
    return ''.join(out)


def fig_wrap(inner, w=900, h=520):
    return f'<svg viewBox="0 0 {w} {h}" class="fig-svg">{inner}</svg>'


def fig_atom(w=760, h=520):
    """氧原子结构示意：8 质子 + 8 中子，核外电子 2,6 分层（未按真实比例）。"""
    uid = _uid('atom')
    cx, cy = 292, 252
    extra = (f'.{uid}-orb1{{transform-box:view-box;transform-origin:{cx}px {cy}px;will-change:transform;animation:{uid}-spin 6s linear infinite}}'
             f'.{uid}-orb2{{transform-box:view-box;transform-origin:{cx}px {cy}px;will-change:transform;animation:{uid}-spin 11s linear infinite}}'
             f'@keyframes {uid}-spin{{to{{transform:rotate(360deg)}}}}')
    cols = [RED, '#7E8A92', BLUE, TEAL]
    s = [_stage_style(uid, extra), _defs(uid, cols), _bg(uid, w, h)]
    # 电子云 + 轨道
    s.append(f'<circle cx="{cx}" cy="{cy}" r="216" fill="url(#{uid}-glow)"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="204" fill="{_light(BLUE, .93)}" opacity=".55"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="204" fill="none" stroke="{LINE}" stroke-width="1.6"/>')
    for rr in (102, 174):
        s.append(f'<circle cx="{cx}" cy="{cy}" r="{rr}" fill="none" stroke="{TEAL2}" stroke-width="1.7" '
                 f'stroke-dasharray="6 7" opacity=".8"/>')
    s.append(_pill(cx - 122, cy - 122, '第一层 2 个', TEAL, 13))
    s.append(_pill(cx + 138, cy + 192, '第二层 6 个', TEAL, 13))
    # 原子核：质子/中子分组（data-part 分开，互不嵌套）
    nucleus = []
    for row, count in enumerate([4, 5, 4, 3]):
        for k in range(count):
            nucleus.append(((k - (count - 1) / 2) * 28, (row - 1.5) * 26))
    protons, neutrons = [], []
    for i, (dx, dy) in enumerate(nucleus[:16]):
        if i % 2 == 0:
            protons.append(_sphere(cx + dx, cy + dy, 15, f'{uid}-b0', _dark(RED, .2), '+', 14))
        else:
            neutrons.append(_sphere(cx + dx, cy + dy, 15, f'{uid}-b1', '#7E8A92'))
    s.append(_ground(cx, cy + 66, 62, .18))
    s.append(_part('质子原子核正电', ''.join(protons), f'{uid}-pop', .15))
    s.append(_part('中子原子核不带电', ''.join(neutrons), f'{uid}-pop', .3))
    # 核外电子分层旋转
    inner_e = ''.join(_electron(cx + 102 * _math.cos(_math.radians(50 + k * 180)),
                                cy + 102 * _math.sin(_math.radians(50 + k * 180)), 11, BLUE) for k in range(2))
    outer_e = ''.join(_electron(cx + 174 * _math.cos(_math.radians(k * 60 + 18)),
                                cy + 174 * _math.sin(_math.radians(k * 60 + 18)), 11, BLUE) for k in range(6))
    s.append(_part('核外电子电子层负电',
                   f'<g class="{uid}-orb1">{inner_e}</g><g class="{uid}-orb2">{outer_e}</g>'))
    # 元素徽标
    s.append(f'<g class="{uid}-pop" style="animation-delay:.45s">'
             + _sphere(66, 62, 30, f'{uid}-b0', _dark(RED, .2), 'O', 24)
             + _txt(66, 116, '氧元素', 14.5, MUT, weight=700) + '</g>')
    # 右侧标注卡（引线到对应部位，文字不压线）
    notes = [('质子 ×8', '带正电', RED, 0, cx + 40, cy - 40, 96),
             ('中子 ×8', '不带电 · 构成原子核', '#5A6E78', 1, cx + 34, cy + 46, 196),
             ('核外电子 ×8', '带负电 · 两层 2, 6', BLUE, 2, cx + 148, cy + 92, 296),
             ('原子不显电性', '质子数 = 电子数 = 8', TEAL, 3, cx, cy, 396)]
    for i, (t1, t2, col, ci, lx, ly, ny) in enumerate(notes):
        inner = []
        if i < 3:
            inner.append(_leader(lx, ly, 540, ny + 34, col))
        inner += [_card2(uid, 540, ny, 204, 68, _light(col, .55), r=14),
                  _sphere(572, ny + 34, 15, f'{uid}-b{ci}', _dark(col, .2),
                          '+' if i == 0 else '−' if i == 2 else '', 14),
                  _txt(596, ny + 30, t1, _fit_fs(t1, 140, 16.5), col, anchor='start', weight=800),
                  _txt(596, ny + 53, t2, _fit_fs(t2, 142, 13), MUT, anchor='start')]
        s.append(_part(t1 + t2, ''.join(inner), f'{uid}-in', .35 + i * .22))
    s.append(_txt(cx, h - 18, '氧原子（示意，未按真实比例：原子核实际极小）', 15, INK, weight=700))
    return fig_wrap(''.join(s), w, h)


def fig_diffusion(w=900, h=470):
    """扩散：左右两种气体抽去隔板后均匀混合，微粒数守恒。"""
    uid = _uid('diff')
    extra = (f'.{uid}-mix-a{{animation:{uid}-mix-a 5s var(--ease-in-out,ease-in-out) infinite alternate}}'
             f'.{uid}-mix-b{{animation:{uid}-mix-b 6s var(--ease-in-out,ease-in-out) infinite alternate}}'
             f'.{uid}-mix-c{{animation:{uid}-mix-c 5.5s var(--ease-in-out,ease-in-out) infinite alternate}}'
             f'.{uid}-mix-d{{animation:{uid}-mix-d 6.5s var(--ease-in-out,ease-in-out) infinite alternate}}'
             f'@keyframes {uid}-mix-a{{from{{transform:translate(-13px,7px)}}to{{transform:translate(6px,-9px)}}}}'
             f'@keyframes {uid}-mix-b{{from{{transform:translate(6px,-11px)}}to{{transform:translate(-14px,10px)}}}}'
             f'@keyframes {uid}-mix-c{{from{{transform:translate(-10px,-13px)}}to{{transform:translate(6px,12px)}}}}'
             f'@keyframes {uid}-mix-d{{from{{transform:translate(6px,9px)}}to{{transform:translate(-14px,-11px)}}}}')
    s = [_stage_style(uid, extra), _defs(uid, [AMBER, TEAL, TEAL2]), _bg(uid, w, h)]

    def vessel(x, label, col):
        return (_ground(x + 186, 386, 168, .13)
                + f'<rect x="{x}" y="76" width="372" height="300" rx="18" fill="#FDFEFE" '
                  f'stroke="{_light(col, .4)}" stroke-width="2.2" filter="url(#{uid}-sh)"/>'
                + f'<rect x="{x + 10}" y="86" width="352" height="280" rx="13" fill="{_light(col, .94)}" opacity=".65"/>'
                + f'<path d="M{x + 22} 92 q 10 130 2 268" fill="none" stroke="#FFFFFF" stroke-width="9" '
                  f'stroke-linecap="round" opacity=".55"/>'
                + f'<rect x="{x - 6}" y="66" width="384" height="14" rx="7" fill="{_light(col, .55)}"/>'
                + _pill(x + 186, 42, label, col, 15))

    def scatter(x0, y0, x1, y1, seed, count):
        pts, cols = [], 4
        rows = _math.ceil(count / cols)
        for i in range(count):
            gx = x0 + (i % cols + 0.5) * (x1 - x0) / cols
            gy = y0 + (i // cols + 0.5) * (y1 - y0) / rows
            pts.append((gx + _math.sin(seed * 12.9898 + i * 78.233) * 6,
                        gy + _math.cos(seed * 26.651 + i * 41.317) * 8))
        return pts

    # 左箱：隔板分隔
    left = [vessel(36, '混合前：隔板分隔', AMBER)]
    for i, (x, y) in enumerate(scatter(62, 104, 196, 352, 3, 16)):
        left.append(f'<g class="{uid}-jit" style="animation-delay:{-i * .37:.2f}s">'
                    + _sphere(x, y, 13, f'{uid}-b0', _dark(AMBER, .2)) + '</g>')
    for i, (x, y) in enumerate(scatter(248, 104, 382, 352, 7, 16)):
        left.append(f'<g class="{uid}-jit" style="animation-delay:{-i * .43:.2f}s">'
                    + _sphere(x, y, 13, f'{uid}-b1', _dark(TEAL, .2)) + '</g>')
    left.append(f'<rect x="218" y="76" width="9" height="300" fill="#8FA9B5"/>'
                f'<rect x="211" y="56" width="23" height="20" rx="5" fill="#6E8A96"/>'
                f'<circle cx="222.5" cy="66" r="3.4" fill="#FFFFFF" opacity=".8"/>')
    s.append(_part('混合前隔板分隔气体甲气体乙扩散', ''.join(left), f'{uid}-in', 0))
    # 中间箭头 + 抽板说明
    s.append(_pill(450, 168, '抽去隔板', TEAL, 14))
    s.append(f'<path class="{uid}-flow" d="M424 226 H474" fill="none" stroke="{TEAL2}" stroke-width="3.4" '
             f'marker-end="url(#{uid}-ar2)"/>'
             f'<circle r="4.4" fill="{TEAL}"><animateMotion dur="1.4s" repeatCount="indefinite" '
             f'path="M424 226 H474"/></circle>')
    # 右箱：均匀混合（各 16 个守恒），带运动轨迹
    right = [vessel(492, '混合后：均匀混合', TEAL)]
    for i in range(32):
        col_i, row_i = i % 8, i // 8
        x = 528 + (col_i + 0.5) * 42 + _math.sin(i * 39.7) * 7
        y = 108 + (row_i + 0.5) * 64 + _math.cos(i * 27.3) * 10
        is_a = (col_i + row_i * 3) % 2 == 0
        mix = 'abcd'[i % 4]
        if is_a:
            a = i * 2.4
            right.append(f'<path d="M{x - 19 * _math.cos(a):.1f} {y - 19 * _math.sin(a):.1f} '
                         f'q {9 * _math.sin(a):.1f} {-9 * _math.cos(a):.1f} {19 * _math.cos(a):.1f} {19 * _math.sin(a):.1f}" '
                         f'fill="none" stroke="{AMBER}" stroke-width="1.7" opacity=".55"/>')
        right.append(f'<g class="{uid}-mix-{mix}" style="animation-delay:{-i * .53:.2f}s">'
                     + _sphere(x, y, 12, f'{uid}-b{0 if is_a else 1}',
                               _dark(AMBER if is_a else TEAL, .2)) + '</g>')
    s.append(_part('混合后均匀混合扩散微粒运动', ''.join(right), f'{uid}-in', .3))
    # 图例 + 定义
    s.append(_sphere(58, 416, 10, f'{uid}-b0', _dark(AMBER, .2)))
    s.append(_txt(76, 421, '气体甲微粒（16 个）', 14, MUT, anchor='start'))
    s.append(_sphere(248, 416, 10, f'{uid}-b1', _dark(TEAL, .2)))
    s.append(_txt(266, 421, '气体乙微粒（16 个）', 14, MUT, anchor='start'))
    s.append(_txt(686, 421, '微粒不停做无规则运动，彼此进入对方', 14, FAINT))
    s.append(_pill(450, 452, '扩散：不同物质的微粒自发地彼此进入对方的现象', TEAL, 14.5, fill=_light(TEAL, .92)))
    return fig_wrap(''.join(s), w, h)


def fig_formula(w=820, h=470):
    """化学式 H2O：符号读法 + 水分子真实弯曲结构（键角约 104.5°）。"""
    uid = _uid('fm')
    s = [_stage_style(uid), _defs(uid, [RED, '#9FB6C0', TEAL, AMBER]), _bg(uid, w, h)]
    # 左：大化学式，下标与 O 带脉冲圈
    s.append(f'<g class="{uid}-in">'
             + f'<text x="252" y="138" text-anchor="middle" font-size="104" font-weight="800" fill="{INK}">'
               f'H<tspan font-size="58" dy="30">2</tspan><tspan font-size="104" dy="-30">O</tspan></text>'
             + f'<circle class="{uid}-pulse" cx="272" cy="158" r="30" fill="none" stroke="{TEAL2}" stroke-width="2.6" stroke-dasharray="5 5"/>'
             + f'<circle class="{uid}-pulse" style="animation-delay:1.2s" cx="300" cy="102" r="44" fill="none" stroke="{AMBER}" stroke-width="2.6" stroke-dasharray="5 5"/>'
             + '</g>')
    s.append(f'<path class="{uid}-draw" pathLength="100" d="M262 186 C230 234 142 232 128 276" fill="none" '
             f'stroke="{TEAL2}" stroke-width="1.8" stroke-dasharray="5 5"/>'
             f'<path class="{uid}-draw" pathLength="100" style="animation-delay:.25s" d="M332 132 C388 190 406 232 406 276" '
             f'fill="none" stroke="{AMBER}" stroke-width="1.8" stroke-dasharray="5 5"/>')
    h_card = [_card2(uid, 28, 282, 202, 76, _light(TEAL, .5), r=14),
              _sphere(62, 320, 17, f'{uid}-b1', '#8FA9B5', 'H', 16),
              _sphere(92, 320, 17, f'{uid}-b1', '#8FA9B5', 'H', 16),
              _txt(122, 314, '下标 2', 17, TEAL, anchor='start', weight=800),
              _txt(122, 338, '2 个氢原子', 14, MUT, anchor='start'),
              _txt(128, 382, 'H 的相对原子质量 1', 13.5, FAINT)]
    s.append(_part('氢原子下标化学式', ''.join(h_card), f'{uid}-in', .3))
    o_card = [_card2(uid, 302, 282, 202, 76, _light(AMBER, .5), r=14),
              _sphere(340, 320, 19, f'{uid}-b0', _dark(RED, .2), 'O', 17),
              _txt(368, 314, '1 个氧原子', 17, AMBER, anchor='start', weight=800),
              _txt(368, 338, '无下标即 1', 14, MUT, anchor='start'),
              _txt(402, 382, 'O 的相对原子质量 16', 13.5, FAINT)]
    s.append(_part('氧原子化学式', ''.join(o_card), f'{uid}-in', .5))
    calc = [f'<rect x="66" y="398" width="400" height="52" rx="14" fill="url(#{uid}-teal)" filter="url(#{uid}-sh)"/>',
            _txt(266, 431, '相对分子质量 = 1×2 + 16 = 18', 19, '#FFFFFF', weight=800)]
    s.append(_part('相对分子质量计算', ''.join(calc), f'{uid}-pop', .75))
    # 右：水分子球棍模型（弯曲形，键角 104.5°，含孤对电子与极性标注）
    mol = [_card2(uid, 524, 28, 272, 414, _light(TEAL, .5), '#FBFDFE', r=16),
           _txt(660, 64, '一个水分子', 16.5, INK, weight=800),
           _pill(660, 92, '球棍模型 · 弯曲形', TEAL, 12.5, fill=_light(TEAL, .92))]
    ox, oy = 660, 198
    half = _math.radians(104.5 / 2)
    bond = 106
    hs = [(ox - bond * _math.sin(half), oy + bond * _math.cos(half)),
          (ox + bond * _math.sin(half), oy + bond * _math.cos(half))]
    for hx, hy in hs:
        mol.append(f'<line x1="{ox}" y1="{oy}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="#8FA9B5" '
                   f'stroke-width="12" stroke-linecap="round"/>'
                   f'<line x1="{ox}" y1="{oy}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="#FFFFFF" '
                   f'stroke-width="3.6" stroke-linecap="round" opacity=".55"/>')
    mol.append(f'<path d="M {ox - 46 * _math.sin(half):.1f} {oy + 46 * _math.cos(half):.1f} '
               f'A 46 46 0 0 0 {ox + 46 * _math.sin(half):.1f} {oy + 46 * _math.cos(half):.1f}" '
               f'fill="none" stroke="{AMBER}" stroke-width="2" stroke-dasharray="4 4"/>')
    mol.append(_pill(ox, oy + 72, '键角约 104.5°', AMBER, 13, fill='#FCF1DC'))
    # 氧的孤对电子（两对小点，位于键的反侧）
    for ang in (-52, -128):
        a = _math.radians(ang)
        for off in (-7, 7):
            px = ox + 40 * _math.cos(a) - off * _math.sin(a)
            py = oy + 40 * _math.sin(a) + off * _math.cos(a)
            mol.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3.6" fill="{_dark(RED, .1)}"/>')
    mol.append(f'<g class="{uid}-bob">' + _sphere(ox, oy, 45, f'{uid}-b0', _dark(RED, .2), 'O', 25) + '</g>')
    mol.append(_txt(ox + 52, oy - 34, 'δ−', 16, RED, weight=800, halo=True))
    for hx, hy in hs:
        mol.append(_sphere(hx, hy, 28, f'{uid}-b1', '#8FA9B5', 'H', 20))
        mol.append(_txt(hx + (34 if hx > ox else -34), hy + 6, 'δ+', 15, BLUE, weight=800, halo=True))
    mol.append(_txt(660, 362, '氧原子与 2 个氢原子结合', 14.5, MUT, weight=600))
    mol.append(_txt(660, 388, '氢、氧原子个数比 2∶1', 14.5, MUT, weight=600))
    mol.append(_txt(660, 418, 'δ− / δ+ 表示电子偏向氧一侧', 13, FAINT))
    s.append(_part('水分子键角球棍模型', ''.join(mol), f'{uid}-in', .45))
    return fig_wrap(''.join(s), w, h)


def fig_soil(w=900, h=470):
    """土壤体积组成：环形图 + 颗粒空隙放大示意。"""
    uid = _uid('soil')
    cx, cy, r = 218, 228, 152
    parts = [('矿物质', 45, '#8C7A5B'), ('有机质', 5, '#5E7C36'), ('水', 25, BLUE), ('空气', 25, '#A9C6D8')]
    s = [_stage_style(uid), _defs(uid, [p[2] for p in parts] + [TEAL]), _bg(uid, w, h)]
    s.append(_ground(cx, cy + r + 14, r * .8, .12))
    a0 = -90
    for idx, (name, v, color) in enumerate(parts):
        a1 = a0 + v * 3.6
        x0, y0 = cx + r * _math.cos(_math.radians(a0)), cy + r * _math.sin(_math.radians(a0))
        x1, y1 = cx + r * _math.cos(_math.radians(a1)), cy + r * _math.sin(_math.radians(a1))
        large = 1 if v * 3.6 > 180 else 0
        inner = [f'<path d="M{cx} {cy} L{x0:.1f} {y0:.1f} A{r} {r} 0 {large} 1 {x1:.1f} {y1:.1f} z" '
                 f'fill="url(#{uid}-g{idx})" stroke="#FFFFFF" stroke-width="2.5"/>']
        mid = _math.radians((a0 + a1) / 2)
        if v >= 40:
            lx = cx + r * .74 * _math.cos(mid)
            ly = cy + r * .74 * _math.sin(mid)
            inner.append(_txt(lx, ly - 2, name, 16.5, '#FFFFFF', weight=800))
            inner.append(_txt(lx, ly + 22, f'{v}%', 16.5, '#FFFFFF', weight=800))
        else:
            lx = min(max(cx + (r + 34) * _math.cos(mid), 62), 448)
            ly = min(max(cy + (r + 30) * _math.sin(mid), 34), h - 44)
            inner.append(_leader(cx + r * _math.cos(mid), cy + r * _math.sin(mid),
                                 lx + (52 if lx < cx else -52) * .0 + (46 if _math.cos(mid) < -0.2 else -46 if _math.cos(mid) > 0.2 else 0), ly, color))
            inner.append(_pill(lx, ly, f'{name} {v}%', color, 15, fill=_light(color, .9)))
        s.append(_part(f'{name}土壤组成', ''.join(inner), f'{uid}-pop', idx * .22))
        a0 = a1
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{r * .46:.0f}" fill="#FFFFFF" stroke="{LINE}" stroke-width="1.6" '
             f'filter="url(#{uid}-sh)"/>')
    s.append(_motif('土壤颗粒', cx, cy - 16, .62, '#8C7A5B'))
    s.append(_txt(cx, cy + 34, '土壤', 19, INK, weight=800))
    s.append(_txt(cx, cy + 56, '体积占比', 13, FAINT))
    s.append(_txt(cx, h - 16, '不同土壤比例差异较大，图中为常见典型值', 13.5, FAINT))
    # 右：放大土壤剖面（地表植株 + 根毛 + 颗粒/水膜/气泡/有机质）
    box = [_card2(uid, 492, 40, 380, 356, _light(TEAL, .5), '#FBFDFE', r=16),
           _txt(682, 72, '放大看：颗粒与空隙', 16.5, INK, weight=800),
           f'<clipPath id="{uid}-clip"><rect x="508" y="150" width="348" height="196" rx="12"/></clipPath>',
           f'<g clip-path="url(#{uid}-clip)">',
           f'<rect x="508" y="150" width="348" height="196" fill="#E9DCC4"/>',
           f'<rect x="508" y="150" width="348" height="34" fill="#7A6248"/>',
           f'<rect x="508" y="292" width="348" height="54" fill="#C9B28A"/>']
    grains = [(562, 214, 36, '#B49B72'), (640, 196, 28, '#8C7A5B'), (720, 212, 38, '#C2AB84'),
              (806, 200, 27, '#9A8560'), (596, 288, 32, '#A68F66'), (688, 282, 40, '#8C7A5B'),
              (790, 290, 34, '#B49B72'), (640, 332, 27, '#9A8560'), (748, 334, 29, '#A68F66'),
              (548, 330, 24, '#8C7A5B'), (824, 330, 25, '#A68F66')]
    for gi, (gx, gy, gr, col) in enumerate(grains):
        rot = (gi * 37) % 70 - 35
        box.append(f'<ellipse cx="{gx}" cy="{gy}" rx="{gr}" ry="{gr * .76:.0f}" fill="{col}" '
                   f'stroke="#6E5B3E" stroke-width="1.3" transform="rotate({rot} {gx} {gy})"/>'
                   f'<ellipse cx="{gx - gr * .32:.0f}" cy="{gy - gr * .34:.0f}" rx="{gr * .36:.0f}" ry="{gr * .17:.0f}" '
                   f'fill="#FFFFFF" opacity=".38" transform="rotate({rot - 18} {gx - gr * .32:.0f} {gy - gr * .34:.0f})"/>'
                   f'<circle cx="{gx + gr * .3:.0f}" cy="{gy + gr * .22:.0f}" r="2.6" fill="#6E5B3E" opacity=".55"/>')
    for wx, wy in [(612, 248), (758, 252), (668, 316), (820, 258)]:
        box.append(f'<path d="M {wx} {wy - 17} q 14 18 14 27 a 14 13 0 1 1 -28 0 q 0 -9 14 -27 Z" '
                   f'fill="{BLUE}" opacity=".78"/>'
                   f'<ellipse cx="{wx - 5}" cy="{wy + 8}" rx="3.4" ry="5.4" fill="#FFFFFF" opacity=".6"/>')
    for ax, ay in [(688, 232), (820, 240), (574, 326), (730, 308)]:
        box.append(f'<circle cx="{ax}" cy="{ay}" r="11.5" fill="#EAF4FA" stroke="#A9C6D8" stroke-width="1.7"/>'
                   f'<circle cx="{ax - 3.6}" cy="{ay - 3.6}" r="3.1" fill="#FFFFFF"/>')
    for ox_, oy_ in [(604, 176), (768, 170), (556, 268), (830, 300), (700, 340)]:
        box.append(f'<path d="M {ox_} {oy_} q 13 -8 24 2 q -9 10 -24 7 q -8 -3 0 -9 Z" fill="#5E7C36" opacity=".88"/>')
    # 根系自地表伸入空隙
    box.append(f'<path d="M682 150 q -4 44 -22 78 M682 150 q 8 40 26 70 M682 150 q 1 36 -6 62" fill="none" '
               f'stroke="#F3E5CF" stroke-width="3.4" stroke-linecap="round"/>')
    for yy in (176, 198, 220):
        box.append(f'<path d="M{682 - (yy - 150) * .28:.0f} {yy} l-13 7 M{682 + (yy - 150) * .34:.0f} {yy} l13 7" '
                   f'stroke="#FFFFFF" stroke-width="1.7" stroke-linecap="round" opacity=".9"/>')
    box.append('</g>')
    box.append(f'<rect x="508" y="150" width="348" height="196" rx="12" fill="none" stroke="{LINE}" stroke-width="1.6"/>')
    # 地表植株
    box.append(_motif('植株', 682, 122, .78, GREEN))
    box.append(_txt(682, 376, '矿物质与有机质构成颗粒，水和空气在空隙中', 14, MUT, weight=600))
    s.append(_part('颗粒空隙水空气根毛土壤结构', ''.join(box), f'{uid}-in', .4))
    s.append(_txt(682, 428, '根毛伸入空隙，吸收水分和无机盐、进行呼吸', 14, FAINT))
    s.append(_txt(682, 452, '水多则气少，浇水过多根会缺氧', 13.5, TEAL, weight=600))
    return fig_wrap(''.join(s), w, h)


def fig_tree(w=980, h=470):
    """物质分类树：物质 → 纯净物 / 混合物 → 单质 / 化合物（附微粒示意）。"""
    uid = _uid('tree')
    cols = [TEAL, '#1F7A5C', '#8A5A3B', AMBER, BLUE]
    s = [_stage_style(uid), _defs(uid, cols), _bg(uid, w, h)]

    def link(x1, y1, x2, y2, delay, q=''):
        mid = (y1 + y2) / 2
        o = [f'<path class="{uid}-draw" pathLength="100" style="animation-delay:{delay:.2f}s" '
             f'd="M{x1} {y1} V{mid:.0f} H{x2} V{y2}" fill="none" stroke="#9FC3D1" stroke-width="2.6" '
             f'stroke-linecap="round"/>']
        if q:
            o.append(_pill((x1 + x2) / 2, mid, q, TEAL, 12.5, fill='#FFFFFF'))
        return ''.join(o)

    def box(x, y, bw, bh, title, sub, color, ci, fs=22, motif=True):
        o = [_card2(uid, x, y, bw, bh, _light(color, .5), _light(color, .9), r=14)]
        if motif:
            o.append(f'<circle cx="{x + 38}" cy="{y + bh / 2}" r="27" fill="#FFFFFF" opacity=".9"/>')
            o.append(_motif(title + '|' + sub, x + 38, y + bh / 2, .72, color))
            tx = x + 76
            o.append(_txt(tx, y + 34, title, _fit_fs(title, bw - 88, fs), color, anchor='start', weight=800))
            if sub:
                o.append(_txt(tx, y + 58, sub, _fit_fs(sub, bw - 88, 13.5), MUT, anchor='start'))
        else:
            o.append(_txt(x + bw / 2, y + 38, title, fs, color, weight=800))
            if sub:
                o.append(_txt(x + bw / 2, y + 62, sub, 13.5, MUT))
        return ''.join(o)

    def dots(cx, cy, units):
        cmap = {'a': TEAL2, 'b': AMBER, 'c': BLUE}
        o = [f'<rect x="{cx - 104}" y="{cy - 42}" width="208" height="84" rx="14" fill="#FFFFFF" '
             f'stroke="{LINE}" stroke-width="1.4"/>']
        for k, unit in enumerate(units):
            ux = cx + (k % 3 - 1) * 64
            uy = cy + (k // 3 - 0.5) * 38
            for j, kind in enumerate(unit):
                o.append(_sphere(ux + (j - (len(unit) - 1) / 2) * 20, uy, 11,
                                 f'{uid}-b{0 if kind == "a" else 3 if kind == "b" else 4}', _dark(cmap[kind], .2)))
        return ''.join(o)

    s.append(link(490, 72, 300, 104, .15, '只含一种物质？'))
    s.append(link(490, 72, 680, 104, .3))
    s.append(link(300, 176, 165, 212, .55, '只含一种元素？'))
    s.append(link(300, 176, 435, 212, .7))
    s.append(link(680, 176, 715, 212, .85))
    s.append(_part('物质分类', box(390, 8, 200, 64, '物质', '', TEAL, 0, 25, motif=False),
                   f'{uid}-pop', 0))
    s.append(_part('纯净物只含一种物质', box(170, 104, 260, 72, '纯净物', '只含一种物质', '#1F7A5C', 1, 21),
                   f'{uid}-in', .25))
    s.append(_part('混合物含两种或以上物质',
                   box(550, 104, 260, 72, '混合物', '含两种或以上物质', '#8A5A3B', 2, 21),
                   f'{uid}-in', .4))
    leaf_defs = [
        ('单质只含一种元素', 45, '单质', '只含一种元素', AMBER, 3, ['aa'] * 6,
         'O2、Fe、He', '同种原子构成'),
        ('化合物含两种或以上元素', 315, '化合物', '含两种或以上元素', BLUE, 4, ['ab'] * 6,
         'H2O、NaCl、CO2', '不同种原子构成'),
        ('空气海水合金混合物', 595, '空气、海水、合金', '由多种物质混合而成', '#8A5A3B', 2,
         ['aa', 'ab', 'c', 'ab', 'aa', 'bc'], '各成分保持原有性质', '多种微粒混在一起'),
    ]
    for i, (part, x, title, sub, color, ci, units, ex, cap) in enumerate(leaf_defs):
        inner = [box(x, 212, 240, 72, title, sub, color, ci, 20 if len(title) <= 4 else 16.5),
                 dots(x + 120, 330, units),
                 _chem_text(x + 120, 398, ex, _fit_fs(ex, 232, 16.5)),
                 _txt(x + 120, 422, cap, 13.5, FAINT)]
        s.append(_part(part, ''.join(inner), f'{uid}-in', .6 + i * .2))
    s.append(_txt(490, 452, '先看是否只含一种物质，再看纯净物中是否只含一种元素（质子数相同的一类原子）。',
                  _fit_fs('先看是否只含一种物质，再看纯净物中是否只含一种元素（质子数相同的一类原子）。', 920, 15),
                  FAINT, weight=600))
    return fig_wrap(''.join(s), w, h)


def _chem_text(cx, y, t, fs=16.5, fill='#1F3A46'):
    """化学式例子：字母后的数字降为下标；绝对坐标分段排字，不依赖 tspan 居中。"""
    import re as _re
    parts = [p for p in _re.split(r'(?<=\w)(\d+)', str(t)) if p]
    segs = [(p, fs * .72 if p.isdigit() else fs) for p in parts]
    total = sum(_textw(p, f) for p, f in segs)
    x = cx - total / 2
    o = []
    for p, f in segs:
        yy = y + fs * .28 if p.isdigit() else y
        o.append(_txt(x, yy, p, f, fill, anchor='start', weight=700))
        x += _textw(p, f)
    return ''.join(o)

def fig_states(w=960, h=552):
    """三态六变：左列微粒排列示意，中列吸热、右列放热。"""
    uid = _uid('st')
    rows = [('固', '液', '熔化', '凝固', '晶体熔化时温度不变（熔点）'),
            ('液', '气', '汽化', '液化', '汽化有蒸发和沸腾两种方式'),
            ('固', '气', '升华', '凝华', '如干冰升华、霜的形成（凝华）')]
    extra = (f'.{uid}-solid{{animation:{uid}-solid .9s var(--ease-in-out,ease-in-out) infinite alternate}}'
             f'.{uid}-liquid{{animation:{uid}-liquid 2.8s var(--ease-in-out,ease-in-out) infinite alternate}}'
             f'.{uid}-gas{{animation:{uid}-gas 1.7s var(--ease-in-out,ease-in-out) infinite alternate}}'
             f'@keyframes {uid}-solid{{from{{transform:translate(-1.6px,1px)}}to{{transform:translate(1.6px,-1.2px)}}}}'
             f'@keyframes {uid}-liquid{{from{{transform:translate(-5px,2.5px)}}to{{transform:translate(5px,-3px)}}}}'
             f'@keyframes {uid}-gas{{from{{transform:translate(-11px,6px)}}to{{transform:translate(12px,-7px)}}}}')
    cols = [BLUE, TEAL2, AMBER, RED]
    s = [f'<svg viewBox="0 0 {w} {h}" class="fig-svg">', _stage_style(uid, extra),
         _defs(uid, cols), _bg(uid, w, h)]
    state_col = {'固': (BLUE, 0), '液': (TEAL2, 1), '气': (AMBER, 2)}
    state_desc = {'固': '排列规则', '液': '无序可滑动', '气': '间距大自由'}

    def particles(cx, cy, state):
        col, ci = state_col[state]
        o = [f'<rect x="{cx - 58}" y="{cy - 44}" width="116" height="88" rx="12" fill="{_light(col, .93)}" '
             f'stroke="{_light(col, .5)}" stroke-width="1.6"/>',
             f'<path d="M{cx - 48} {cy - 36} q 4 36 0 72" fill="none" stroke="#FFFFFF" stroke-width="6" '
             f'stroke-linecap="round" opacity=".6"/>']
        if state == '固':
            for r_ in range(3):
                for c_ in range(4):
                    x, y = cx - 33 + c_ * 22, cy - 22 + r_ * 22
                    o.append(f'<g class="{uid}-solid" style="animation-delay:{-(r_ * 4 + c_) * .13:.2f}s">'
                             + _sphere(x, y, 8.5, f'{uid}-b{ci}', _dark(col, .2)) + '</g>')
                    o.append(f'<path d="M{x - 12} {y} h4 M{x + 8} {y} h4" stroke="{col}" stroke-width="1.6" opacity=".6"/>')
        elif state == '液':
            pts = [(-34, -18), (-10, -26), (16, -16), (36, -24), (-24, 2), (2, -4),
                   (28, 4), (-36, 22), (-8, 20), (18, 24), (38, 18)]
            for i, (dx, dy) in enumerate(pts):
                o.append(f'<g class="{uid}-liquid" style="animation-delay:{-i * .31:.2f}s">'
                         + _sphere(cx + dx, cy + dy, 8.5, f'{uid}-b{ci}', _dark(col, .2)) + '</g>')
            o.append(f'<path d="M{cx - 50} {cy - 34} q 25 7 50 0 q 25 -7 50 0" fill="none" stroke="{col}" '
                     f'stroke-width="2" opacity=".55"/>')
        else:
            pts = [(-40, -26), (6, -32), (42, -18), (-18, 6), (30, 14), (-42, 28), (12, 32)]
            for i, (dx, dy) in enumerate(pts):
                a = i * 2.1
                o.append(f'<line x1="{cx + dx - 17 * _math.cos(a):.1f}" y1="{cy + dy - 17 * _math.sin(a):.1f}" '
                         f'x2="{cx + dx - 9 * _math.cos(a):.1f}" y2="{cy + dy - 9 * _math.sin(a):.1f}" '
                         f'stroke="{col}" stroke-width="2" opacity=".7"/>')
                o.append(f'<g class="{uid}-gas" style="animation-delay:{-i * .23:.2f}s">'
                         + _sphere(cx + dx, cy + dy, 8, f'{uid}-b{ci}', _dark(col, .2)) + '</g>')
        return ''.join(o)

    def flame(cx, cy, s_=1.0):
        return (f'<path d="M{cx} {cy - 20 * s_:.1f} q {13 * s_:.1f} {15 * s_:.1f} {10 * s_:.1f} {25 * s_:.1f} '
                f'a{11 * s_:.1f} {11 * s_:.1f} 0 1 1 {-20 * s_:.1f} {0:.1f} q {-3 * s_:.1f} {-10 * s_:.1f} {10 * s_:.1f} {-25 * s_:.1f} Z" '
                f'fill="#E86A26" opacity=".92"/>'
                f'<path d="M{cx} {cy - 6 * s_:.1f} q {7 * s_:.1f} {8 * s_:.1f} {5 * s_:.1f} {13 * s_:.1f} '
                f'a{6 * s_:.1f} {6 * s_:.1f} 0 1 1 {-10 * s_:.1f} {0:.1f} q {-2 * s_:.1f} {-5 * s_:.1f} {5 * s_:.1f} {-13 * s_:.1f} Z" '
                f'fill="#F2C14E"/>')

    def snow(cx, cy, s_=1.0):
        o = []
        for k in range(6):
            a = _math.radians(k * 60)
            x2, y2 = cx + 17 * s_ * _math.cos(a), cy + 17 * s_ * _math.sin(a)
            o.append(f'<path d="M{cx} {cy} L{x2:.1f} {y2:.1f}" stroke="{BLUE}" stroke-width="{2.6 * s_:.1f}" stroke-linecap="round"/>')
            for sgn in (-1, 1):
                b = a + sgn * _math.radians(38)
                o.append(f'<path d="M{x2:.1f} {y2:.1f} L{x2 - 8 * s_ * _math.cos(b):.1f} {y2 - 8 * s_ * _math.sin(b):.1f}" '
                         f'stroke="{BLUE}" stroke-width="{2 * s_:.1f}" stroke-linecap="round"/>')
        return ''.join(o)

    c0, c1, c2 = 14, 330, 648
    wd = [300, 302, 298]
    s.append(_txt(c0 + 8, 40, '同种物质的两种状态（微粒排列）', 15, MUT, anchor='start', weight=600))
    s.append(_pill(c1 + 52, 32, '吸热变化', RED, 14.5, fill=_light(RED, .92)))
    s.append(_pill(c2 + 52, 32, '放热变化', BLUE, 14.5, fill=_light(BLUE, .92)))
    y = 58
    for ri, (st_a, st_b, h1, h2, note) in enumerate(rows):
        left = [_card2(uid, c0, y, wd[0], 132, LINE, '#F7FAFB'),
                particles(c0 + 70, y + 56, st_a),
                _txt(c0 + 70, y + 118, f'{st_a}态 · {state_desc[st_a]}', 13, INK, weight=700),
                f'<path class="{uid}-flow" d="M{c0 + 134} {y + 56} H{c0 + 166}" fill="none" stroke="{TEAL2}" '
                f'stroke-width="2.8" marker-end="url(#{uid}-ar1)"/>',
                particles(c0 + 230, y + 56, st_b),
                _txt(c0 + 230, y + 118, f'{st_b}态 · {state_desc[st_b]}', 13, INK, weight=700)]
        s.append(_part(f'{st_a}态{st_b}态微粒排列', ''.join(left), f'{uid}-in', ri * .3))
        absorb = [_card2(uid, c1, y, wd[1], 132, _light(RED, .55), '#FDF3F1'),
                  flame(c1 + 262, y + 42, .95),
                  _txt(c1 + 26, y + 52, h1, 28, RED, anchor='start', weight=800),
                  _txt(c1 + 108, y + 50, f'{st_a} → {st_b}', 18, '#8C5A50', anchor='start', weight=700),
                  _pill(c1 + 138, y + 76, '吸热', RED, 13, fill='#FFFFFF')]
        for k, line in enumerate(_wrap(note, wd[1] - 48, 13.5)[:2]):
            absorb.append(_txt(c1 + 26, y + 104 + k * 19, line, 13.5, FAINT, anchor='start'))
        absorb.append(f'<path class="{uid}-flow" d="M{c1 + 196} {y + 88} H{c1 + 268}" fill="none" stroke="{RED}" '
                      f'stroke-width="3" marker-end="url(#{uid}-ar3)"/>')
        s.append(_part(f'{h1}吸热{st_a}到{st_b}', ''.join(absorb), f'{uid}-in', ri * .3 + .15))
        release = [_card2(uid, c2, y, wd[2], 132, _light(BLUE, .55), '#F1F6FB'),
                   snow(c2 + 262, y + 42, .95),
                   _txt(c2 + 26, y + 52, h2, 28, BLUE, anchor='start', weight=800),
                   _txt(c2 + 108, y + 50, f'{st_b} → {st_a}', 18, '#4A6478', anchor='start', weight=700),
                   _pill(c2 + 138, y + 76, '放热', BLUE, 13, fill='#FFFFFF'),
                   _txt(c2 + 26, y + 112, f'与{h1}互为逆过程', 13.5, FAINT, anchor='start'),
                   f'<path class="{uid}-flow-r" d="M{c2 + 268} {y + 88} H{c2 + 196}" fill="none" stroke="{BLUE}" '
                   f'stroke-width="3" marker-end="url(#{uid}-ar0)"/>']
        s.append(_part(f'{h2}放热{st_b}到{st_a}', ''.join(release), f'{uid}-in', ri * .3 + .3))
        y += 148
    s.append(_txt(w / 2, y + 28, '物态变化中微粒本身不变，改变的是微粒的间距与排列；吸热向“更活”的状态变，放热反之。',
                  _fit_fs('物态变化中微粒本身不变，改变的是微粒的间距与排列；吸热向“更活”的状态变，放热反之。', w - 60, 15),
                  MUT, weight=600))
    s.append('</svg>')
    return ''.join(s)


def fig_process(w=900, h=430):
    """工程设计流程：五步卡片 + 测试不达标迭代回路。"""
    uid = _uid('proc')
    steps = [('明确需求', '要解决什么问题'), ('设计方案', '画图、选材料'), ('动手制作', '按图加工、装配'),
             ('测试评价', '是否达到要求'), ('改进优化', '迭代再制造')]
    cols = [BLUE, VIOLET, TEAL, GREEN, AMBER]
    s = [_stage_style(uid), _defs(uid, cols + [AMBER]), _bg(uid, w, h)]
    n = len(steps)
    bw, bh, gap = 154, 168, 22
    x0 = (w - (n * bw + (n - 1) * gap)) / 2
    y = 44
    for i, (t, d) in enumerate(steps):
        x = x0 + i * (bw + gap)
        col = cols[i]
        inner = [_ground(x + bw / 2, y + bh + 7, bw * .42, .10),
                 _card2(uid, x, y, bw, bh, _light(col, .55)),
                 f'<circle cx="{x + bw / 2}" cy="{y + 56}" r="42" fill="{_light(col, .88)}"/>',
                 f'<g class="{uid}-bob" style="animation-delay:{-i * .6:.1f}s">'
                 + _motif(t + '|' + d, x + bw / 2, y + 56, 1.02, col) + '</g>',
                 _badge(x + 24, y + 24, i + 1, col),
                 _txt(x + bw / 2, y + 128, t, _fit_fs(t, bw - 26, 21), INK, weight=800),
                 _txt(x + bw / 2, y + 152, d, _fit_fs(d, bw - 24, 13.5), MUT)]
        s.append(_part(t + d, ''.join(inner), f'{uid}-in', i * .28))
        if i < n - 1:
            ax1, ax2, ay = x + bw + 3, x + bw + gap - 4, y + bh / 2
            s.append(f'<path class="{uid}-flow" d="M{ax1} {ay} H{ax2}" fill="none" stroke="{TEAL2}" '
                     f'stroke-width="3" marker-end="url(#{uid}-ar2)"/>'
                     f'<circle r="4" fill="{TEAL}"><animateMotion dur="1.6s" begin="{i * .28:.2f}s" '
                     f'repeatCount="indefinite" path="M{ax1} {ay} H{ax2}"/></circle>')
    # 迭代回路：改进优化 → 回到设计方案
    x_last = x0 + (n - 1) * (bw + gap) + bw / 2
    x_back = x0 + (bw + gap) + bw / 2
    loop = (f'M{x_last:.0f} {y + bh + 8} V 308 H {x_back:.0f} V {y + bh + 16}')
    s.append(f'<path class="{uid}-flow-r" d="{loop}" fill="none" stroke="{AMBER}" stroke-width="3" '
             f'marker-end="url(#{uid}-ar5)"/>'
             f'<circle r="5" fill="{AMBER}" stroke="#FFFFFF" stroke-width="1.8">'
             f'<animateMotion dur="3.6s" repeatCount="indefinite" path="{loop}"/></circle>')
    s.append(_pill((x_last + x_back) / 2, 308, '测试不达标 → 改进后再测', AMBER, 14.5, fill='#FCF1DC'))
    s.append(_txt(450, 372, '制造不是一次成功，测试后的改进会让产品更接近需求', 15, FAINT, weight=600))
    s.append(_txt(450, 400, '每一轮迭代都要记录：改了什么、为什么改、效果如何', 13.5, TEAL, weight=600))
    return fig_wrap(''.join(s), w, h)


def fig_levels(w=980, h=470):
    """动植物结构层次链，附各层次的真实结构小图；植物无系统以虚线空位对照。"""
    uid = _uid('lvl')
    cols = [BLUE, GREEN, AMBER, RED]
    s = [_stage_style(uid), _defs(uid, cols), _bg(uid, w, h)]
    rows = [('动物体', ['细胞', '组织', '器官', '系统', '个体'], BLUE, 0, 36),
            ('植物体', ['细胞', '组织', '器官', None, '植物体'], GREEN, 1, 240)]
    n = 5
    gap = 24
    cw = (w - 136 - gap * (n - 1)) / n
    for label, items, color, ci, y0 in rows:
        s.append(_pill(56, y0 + 66, label, color, 16, fill=_light(color, .9)))
        for i, it in enumerate(items):
            x = 120 + i * (cw + gap)
            if it is None:
                inner = [f'<rect x="{x:.1f}" y="{y0}" width="{cw:.1f}" height="132" rx="16" fill="#FFFFFF" '
                         f'stroke="{_light(GREEN, .45)}" stroke-width="1.8" stroke-dasharray="7 6" opacity=".85"/>',
                         _txt(x + cw / 2, y0 + 58, '无', 24, FAINT, weight=800),
                         _txt(x + cw / 2, y0 + 88, '系统', 19, FAINT, weight=700),
                         _txt(x + cw / 2, y0 + 112, '植物没有这一层', 12.5, FAINT)]
                s.append(_part('植物无系统', ''.join(inner), f'{uid}-in', .9))
            else:
                motif_key = ('植物细胞' if it == '细胞' and label == '植物体' else
                             '植物器官' if it == '器官' and label == '植物体' else it)
                inner = [_ground(x + cw / 2, y0 + 139, cw * .4, .09),
                         _card2(uid, x, y0, cw, 132, _light(color, .55)),
                         f'<circle cx="{x + cw / 2:.1f}" cy="{y0 + 50}" r="40" fill="{_light(color, .88)}"/>',
                         f'<g class="{uid}-bob" style="animation-delay:{-(i * .5 + ci):.1f}s">'
                         + _motif(motif_key, x + cw / 2, y0 + 50, 1.0, color) + '</g>',
                         _badge(x + 22, y0 + 22, i + 1, color, 12.5),
                         _txt(x + cw / 2, y0 + 116, it, 21, INK, weight=800)]
                if it == '系统':
                    inner.append(_pill(x + cw / 2, y0 - 2, '动物特有', RED, 12, fill=_light(RED, .92)))
                s.append(_part(label + it, ''.join(inner), f'{uid}-in', ci * .35 + i * .22))
            if i < n - 1:
                ax1, ax2, ay = x + cw + 3, x + cw + gap - 4, y0 + 66
                s.append(f'<path class="{uid}-flow" d="M{ax1:.1f} {ay} H{ax2:.1f}" fill="none" stroke="{color}" '
                         f'stroke-width="3" marker-end="url(#{uid}-ar{ci})"/>')
    s.append(_txt(490, 424, '植物没有“系统”这一层次；动物体的结构层次比植物体多“系统”', 15, FAINT, weight=600))
    s.append(_txt(490, 450, '由小到大：细胞 → 组织 → 器官 →（系统）→ 个体', 13.5, TEAL, weight=600))
    return fig_wrap(''.join(s), w, h)


def fig_flower_cycle(w=760, h=520):
    return fig_cycle([('传粉', '花粉落到柱头'), ('受精', '精子与卵细胞结合'), ('结果', '子房发育成果实'), ('萌发', '种子长成幼苗')],
                     w, h, cx=380, cy=260, r=178, note='有性生殖的完整链条')


# ---------------- 页面模板 ----------------
CSS = """
/* ===== 共享动画设计系统（令牌）=====
   缓动/时长/阴影/渐变/标签色只在此定义，各页与内嵌 SVG 图形共用；
   动画只动 transform/opacity（虚线流为 stroke-dashoffset），不触发布局。 */
:root{
  --teal:#0E6E7E; --teal2:#16909F; --ink:#122A36; --mut:#4B6472;
  --faint:#8397A1; --line:#DCE8EE; --line-soft:#E1EDF1;
  --label-ink:#6E8794; --caption-ink:#7C929E;
  --label-bg:#F1F8FA; --label-border:#DCE8EE;
  --ease-out:cubic-bezier(.22,1,.36,1);
  --ease-in-out:cubic-bezier(.65,0,.35,1);
  --ease-spring:cubic-bezier(.34,1.35,.64,1);
  --dur-fast:140ms; --dur:220ms; --dur-slow:440ms; --dur-flow:1s;
  --shadow-card:0 1px 2px rgba(18,42,54,.04),0 8px 24px rgba(18,42,54,.06);
  --shadow-fig:0 1px 2px rgba(18,42,54,.05),0 14px 36px rgba(14,110,126,.10),
               inset 0 1px 0 rgba(255,255,255,.9);
  --shadow-hover:0 2px 4px rgba(18,42,54,.05),0 16px 40px rgba(14,110,126,.13),
                 inset 0 1px 0 rgba(255,255,255,.9);
  --shadow-pop:0 8px 24px rgba(18,42,54,.14);
  --grad-card:linear-gradient(180deg,#FFFFFF 0%,#FBFDFE 100%);
  --grad-fig:radial-gradient(circle at 88% 0%,rgba(22,144,159,.07),transparent 46%),
             linear-gradient(180deg,#FFFFFF 0%,#F8FCFD 100%);
  --grad-teal:linear-gradient(140deg,var(--teal),var(--teal2));
  --grad-label:linear-gradient(180deg,#FFFFFF,var(--label-bg));
  --ring:0 0 0 3px rgba(22,144,159,.30);
}
*{box-sizing:border-box;}
/* 焦点：键盘可见、鼠标不打扰；outline 不占布局 */
button,input,[tabindex]{-webkit-tap-highlight-color:transparent;}
button:focus-visible,input:focus-visible,[tabindex]:focus-visible{
  outline:2px solid var(--teal2);outline-offset:2px;box-shadow:var(--ring);}
button:focus:not(:focus-visible),input:focus:not(:focus-visible){outline:none;}
/* 离屏/切后台暂停（JS 给 .anim-off；未激活页本身 display:none） */
.anim-off *,body.anim-off *,.page:not(.on) *{animation-play-state:paused!important;}
/* 悬停/聚焦图内暂停，便于读标注（触屏无 hover，不受影响） */
@media (hover:hover) and (pointer:fine){
  .figbox:hover svg *,.figbox:focus-within svg *{animation-play-state:paused!important;}
}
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
.brand .logo{width:38px;height:38px;border-radius:11px;background:var(--grad-teal);
  box-shadow:0 6px 16px rgba(14,110,126,.28),inset 0 1px 0 rgba(255,255,255,.35);
  color:#fff;display:flex;align-items:center;justify-content:center;font-size:19px;font-weight:700;}
.brand b{display:block;font-size:16.5px;letter-spacing:.4px;}
.brand small{display:block;font-size:11.5px;color:var(--faint);letter-spacing:1.4px;margin-top:2px;}
.tabs{display:flex;gap:5px;flex:1;overflow-x:auto;scrollbar-width:none;}
.tabs::-webkit-scrollbar{display:none;}
.tabs button{border:0;background:transparent;padding:7px 10px;border-radius:9px;font-size:13px;color:var(--mut);cursor:pointer;white-space:nowrap;flex:none;
  transition:background-color var(--dur-fast) var(--ease-out),color var(--dur-fast) var(--ease-out),transform var(--dur-fast) var(--ease-out);}
.tabs button:hover{background:#EAF4F7;}
.tabs button:active{transform:scale(.96);}
.tabs button.on{background:var(--grad-teal);color:#fff;font-weight:600;box-shadow:0 4px 12px rgba(14,110,126,.25);}
.pager{display:flex;align-items:center;gap:8px;}
.pager button{border:1px solid var(--line);background:var(--grad-card);border-radius:9px;height:34px;min-width:34px;cursor:pointer;color:var(--mut);font-size:15px;
  transition:border-color var(--dur-fast) var(--ease-out),color var(--dur-fast) var(--ease-out),transform var(--dur-fast) var(--ease-out);}
.pager button:hover{border-color:var(--teal2);color:var(--teal);}
.pager button:active{transform:scale(.94);}
.pager #pager{font-size:13px;color:var(--faint);letter-spacing:1px;min-width:64px;text-align:center;font-variant-numeric:tabular-nums;}
main{position:absolute;inset:76px 0 0 0;}
.page{position:absolute;inset:0;padding:34px 54px 26px;display:none;flex-direction:column;}
.page.on{display:flex;}
/* 入场：仅 transform/opacity，backwards 填充以免压住后续 hover 位移 */
@keyframes rise-in{from{opacity:0;transform:translateY(10px);}to{opacity:1;transform:none;}}
.page.on .phead,.page.on .cover>div{animation:rise-in var(--dur-slow) var(--ease-out) backwards;}
.page.on .cards>.card,.page.on .cards>.tip,.page.on .steps li,.page.on .quiz>.q{
  animation:rise-in var(--dur-slow) var(--ease-out) backwards;}
.page.on .figbox{animation:rise-in var(--dur-slow) var(--ease-out) 70ms backwards;}
.page.on .cards>:nth-child(2),.page.on .steps li:nth-child(2),.page.on .quiz>.q:nth-child(2){animation-delay:45ms;}
.page.on .cards>:nth-child(3),.page.on .steps li:nth-child(3),.page.on .quiz>.q:nth-child(3){animation-delay:90ms;}
.page.on .cards>:nth-child(n+4),.page.on .steps li:nth-child(n+4),.page.on .quiz>.q:nth-child(n+4){animation-delay:135ms;}
.phead{flex:none;margin-bottom:18px;}
.kick{display:flex;align-items:center;gap:10px;font-size:13px;letter-spacing:3px;color:#16909F;font-weight:600;}
.kick i{display:block;width:30px;height:2px;background:#16909F;}
.phead h2{margin:10px 0 8px;font-size:42px;line-height:1.18;font-weight:800;letter-spacing:.5px;}
.phead .lead{margin:0;font-size:17.5px;line-height:1.75;color:#4B6472;max-width:1360px;}
.pbody{flex:1;min-height:0;display:grid;grid-template-columns:720px 1fr;gap:26px;}
.pbody.wide{grid-template-columns:1fr;}
.cards{display:flex;flex-direction:column;gap:14px;min-height:0;}
.cards .tip{margin-top:auto;}
.card.task{background:linear-gradient(180deg,#F7FCFD,#F0F8FA);border-style:dashed;border-color:#BFDCE6;}
.card.task h3 em{color:var(--teal);background:#DDF0F4;}
.card{background:var(--grad-card);border:1px solid var(--line-soft);border-radius:16px;padding:18px 20px;box-shadow:var(--shadow-card);}
.card:only-of-type{flex:0 0 auto;}
.card h3{margin:0 0 7px;font-size:20.5px;display:flex;align-items:center;gap:9px;}
.card h3 em{font-style:normal;font-size:12px;letter-spacing:1px;color:var(--teal2);background:var(--grad-label);border:1px solid var(--label-border);border-radius:6px;padding:2px 7px;font-weight:600;}
.card p{margin:0;font-size:16px;line-height:1.78;color:#3A5563;}
.card p b{color:#0E6E7E;}
.card.amber h3 em{color:#B97213;background:#FCF1DC;}
.card.blue h3 em{color:#2A6BA8;background:#E7F0F9;}
.card.green h3 em{color:#2C8355;background:#E3F2EA;}
.tip{background:linear-gradient(180deg,#FFFDF6,#FFF8E8);border:1px solid #F0E2C2;border-radius:14px;padding:14px 18px;font-size:15px;line-height:1.72;color:#6B5327;box-shadow:var(--shadow-card);}
.tip b{color:#B97213;letter-spacing:1px;margin-right:6px;}
.figbox{background:var(--grad-fig);border:1px solid var(--line-soft);border-radius:18px;padding:16px 18px 12px;display:flex;flex-direction:column;min-height:0;box-shadow:var(--shadow-fig);
  transition:box-shadow var(--dur) var(--ease-out);}
@media (hover:hover) and (pointer:fine){.figbox:hover{box-shadow:var(--shadow-hover);}}
.figbox .fig-title{font-size:14px;font-weight:600;color:var(--label-ink);letter-spacing:1.6px;margin-bottom:6px;}
.figbox .fig-title:before{content:"";display:inline-block;width:18px;height:2px;border-radius:2px;
  background:var(--grad-teal);vertical-align:middle;margin-right:9px;}
.figbox svg{width:100%;flex:1;min-height:0;}
/* 图注/注记/图例共用同一标签色阶，避免各页深浅不一 */
.cap{margin-top:8px;font-size:13.5px;color:var(--caption-ink);line-height:1.6;border-top:1px dashed var(--line-soft);padding-top:8px;}
.cap b,.capnote b{color:var(--teal);font-weight:600;}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px;}
.chips .chip{border:1px solid var(--line);background:var(--grad-label);color:#3A5563;font-size:13px;padding:6px 12px;border-radius:20px;cursor:pointer;
  transition:transform var(--dur-fast) var(--ease-spring),background-color var(--dur-fast) var(--ease-out),
             border-color var(--dur-fast) var(--ease-out),color var(--dur-fast) var(--ease-out);}
.chips .chip:hover{border-color:var(--teal2);color:var(--teal);transform:translateY(-1px);}
.chips .chip:active{transform:scale(.96);}
.chips .chip.on{background:var(--grad-teal);border-color:var(--teal);color:#fff;font-weight:600;box-shadow:0 4px 12px rgba(14,110,126,.25);}
.sp{transition:filter var(--dur) var(--ease-out),opacity var(--dur) var(--ease-out);}
.sp.hl{filter:drop-shadow(0 0 7px rgba(224,106,38,.85));}
.capnote{font-size:12.5px;color:var(--caption-ink);line-height:1.6;margin-top:6px;}
.kps{flex:none;margin-top:16px;display:flex;gap:14px;align-items:flex-start;background:linear-gradient(90deg,#FDF6E6,#FBFDFE 60%);
  border:1px solid #F0E2C2;border-radius:14px;padding:14px 18px;box-shadow:var(--shadow-card);}
.kps b{flex:none;font-size:13px;letter-spacing:2px;color:#B97213;background:linear-gradient(180deg,#FFF8E8,#FCF1DC);border:1px solid #F0E2C2;border-radius:6px;padding:3px 8px;}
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
.stat{background:var(--grad-card);border:1px solid var(--line-soft);border-radius:14px;padding:14px 20px;min-width:150px;box-shadow:var(--shadow-card);}
.stat b{display:block;font-size:30px;color:var(--teal);font-weight:800;line-height:1.1;}
.stat span{font-size:13px;color:var(--faint);letter-spacing:.6px;}
.cover .art{position:relative;height:620px;border-radius:26px;overflow:hidden;border:1px solid var(--line);background:#fff;
  box-shadow:0 24px 60px rgba(14,110,126,.16),inset 0 1px 0 rgba(255,255,255,.9);}
.cover .art img{width:100%;height:100%;object-fit:cover;display:block;}
.cover .art img.art-bg{position:absolute;inset:0;filter:blur(26px) brightness(.92);transform:scale(1.15);}
.cover .art img.art-fg{position:relative;object-fit:contain;}
.cover .art .tag{position:absolute;left:18px;bottom:18px;background:linear-gradient(180deg,rgba(10,36,46,.78),rgba(8,28,36,.72));
  border:1px solid rgba(255,255,255,.22);box-shadow:var(--shadow-pop);color:#fff;font-size:13px;letter-spacing:2px;padding:6px 12px;border-radius:8px;}
/* 3D */
.viewer{position:relative;flex:1;min-height:0;border-radius:14px;overflow:hidden;
  background:radial-gradient(circle at 50% 42%,#FDFEFF 0,#E8F2F6 78%);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.9),inset 0 0 0 1px rgba(220,232,238,.7);}
.viewer canvas{display:block;width:100%;height:100%;}
.viewer .hint{position:absolute;right:10px;bottom:8px;font-size:12px;color:var(--label-ink);
  background:rgba(255,255,255,.86);border:1px solid var(--label-border);padding:3px 8px;border-radius:6px;}

.viewer .vpanel{position:absolute;left:10px;bottom:10px;z-index:5;
  background:linear-gradient(180deg,rgba(255,255,255,.95),rgba(248,252,253,.92));
  border:1px solid var(--line);border-radius:12px;padding:10px 12px;max-width:340px;
  box-shadow:var(--shadow-pop);font-size:13px;color:#3A5563;}
.viewer .vpanel .row{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin:4px 0;}
.viewer .vpanel button{border:1px solid #C8DCE4;background:var(--grad-label);color:#33586B;border-radius:16px;
  padding:5px 12px;font-size:13px;cursor:pointer;
  transition:transform var(--dur-fast) var(--ease-spring),background-color var(--dur-fast) var(--ease-out),
             border-color var(--dur-fast) var(--ease-out),color var(--dur-fast) var(--ease-out);}
.viewer .vpanel button:hover{border-color:var(--teal2);color:var(--teal);transform:translateY(-1px);}
.viewer .vpanel button:active{transform:scale(.96);}
.viewer .vpanel button.on{background:var(--grad-teal);border-color:var(--teal);color:#fff;font-weight:600;box-shadow:0 4px 12px rgba(14,110,126,.25);}
.viewer .vpanel input[type=range]{flex:1;min-width:110px;accent-color:#0E6E7E;}
.viewer .vpanel .stat{font-size:13px;line-height:1.55;}
.viewer .vpanel .stat b{color:#0E6E7E;}
.viewer .vpanel .ok{color:#1E7A46;font-weight:700;}
.legend{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px;}
.legend span{font-size:12.5px;color:var(--mut);background:var(--grad-label);border:1px solid var(--label-border);border-radius:20px;padding:3px 10px;}
.legend i{display:inline-block;width:8px;height:8px;border-radius:50%;margin-right:6px;box-shadow:inset 0 1px 1px rgba(255,255,255,.55);}
/* 评价页 */
.steps ol{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:14px;counter-reset:s;}
.steps li{display:flex;gap:14px;background:var(--grad-card);border:1px solid var(--line-soft);border-radius:14px;padding:16px 18px;box-shadow:var(--shadow-card);}
.steps li .n{flex:none;width:30px;height:30px;border-radius:50%;background:var(--grad-teal);box-shadow:0 4px 10px rgba(14,110,126,.25);color:#fff;font-size:15px;display:flex;align-items:center;justify-content:center;font-weight:700;}
.steps li b{display:block;font-size:17px;margin-bottom:4px;}
.steps li em{font-style:normal;font-size:14.5px;line-height:1.7;color:#4B6472;}
.objs{list-style:none;margin:26px 0 0;padding:0;display:flex;flex-direction:column;gap:10px;}
.objs li{font-size:16px;color:#3A5563;display:flex;gap:10px;align-items:flex-start;line-height:1.6;}
.objs li i{flex:none;width:18px;height:18px;border-radius:50%;background:#E4F3F6;border:1px solid #16909F;margin-top:3px;position:relative;}
.objs li i:after{content:"";position:absolute;left:5px;top:3px;width:5px;height:9px;border:2px solid var(--teal2);border-top:0;border-left:0;transform:rotate(42deg);}
.quiz{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;align-items:start;}
.q{background:var(--grad-card);border:1px solid var(--line-soft);border-radius:16px;padding:20px;display:flex;flex-direction:column;gap:12px;box-shadow:var(--shadow-card);}
.q h4{margin:0;font-size:17px;line-height:1.7;}
.q .opts{display:flex;flex-direction:column;gap:8px;}
.q .opts button{text-align:left;border:1px solid var(--line);background:var(--grad-label);border-radius:9px;padding:9px 12px;font-size:14.5px;cursor:pointer;color:#3A5563;
  transition:transform var(--dur-fast) var(--ease-out),background-color var(--dur-fast) var(--ease-out),border-color var(--dur-fast) var(--ease-out);}
.q .opts button:hover{border-color:var(--teal2);transform:translateX(2px);}
.q .opts button:active{transform:scale(.99);}
.q .opts button.ok{border-color:#2C8355;background:#E3F2EA;color:#1E6B43;font-weight:600;}
.q .opts button.no{border-color:#B23A2C;background:#FBE7E3;color:#8E2E22;}
.q .ans{margin-top:6px;font-size:13.5px;color:var(--caption-ink);line-height:1.65;min-height:20px;}
.q .ans b{color:var(--teal);}
#toast{position:absolute;left:50%;bottom:34px;transform:translate(-50%,20px);
  background:linear-gradient(180deg,rgba(13,42,52,.94),rgba(10,32,40,.92));
  border:1px solid rgba(255,255,255,.16);box-shadow:var(--shadow-pop);color:#fff;
  padding:10px 18px;border-radius:10px;font-size:14px;opacity:0;pointer-events:none;z-index:50;
  transition:opacity var(--dur) var(--ease-out),transform var(--dur) var(--ease-spring);}
#toast.on{opacity:1;transform:translate(-50%,0);}
/* 减少动态：全局兜底（覆盖各章内嵌 SVG 动画与入场/过渡），内容仍完整静态呈现 */
@media (prefers-reduced-motion:reduce){
  *,*:before,*:after{animation-duration:.01ms!important;animation-iteration-count:1!important;
    transition-duration:.01ms!important;scroll-behavior:auto!important;}
  /* SVG 动画不设 none：缩短时长可保留 forwards 填充的最终可见状态 */
  .page.on .phead,.page.on .cover>div,.page.on .cards>.card,.page.on .cards>.tip,
  .page.on .figbox,.page.on .steps li,.page.on .quiz>.q{animation:none!important;}
  .tabs button:active,.pager button:active,.chips .chip:hover,.chips .chip:active,
  .viewer .vpanel button:hover,.viewer .vpanel button:active,
  .q .opts button:hover,.q .opts button:active{transform:none;}
  #toast{transform:translate(-50%,0);}
}
"""

CSS += """
/* ===== 整模块重做：小册版式（左舞台 / 右讲解） ===== */
#canvas{background:linear-gradient(155deg,#FBF7EE 0%,#F6F1E7 52%,#EDF3F0 100%);}
.phead h2{font-family:"Songti SC","STSong","SimSun",serif;font-size:40px;}
.pbody{grid-template-columns:minmax(0,1fr) 560px;gap:24px;}
.figbox{order:1;border-radius:22px;padding:18px 20px 14px;background:radial-gradient(circle at 85% 0%,rgba(22,144,159,.10),transparent 48%),linear-gradient(180deg,#FFFFFF,#F7FBF9);}
.rail{order:2;display:flex;flex-direction:column;gap:12px;min-height:0;overflow-y:auto;padding-right:4px;scrollbar-width:thin;}
.rail-head{display:flex;align-items:baseline;gap:10px;padding:2px 2px 0;}
.rail-head b{font-family:"Songti SC","STSong","SimSun",serif;font-size:21px;letter-spacing:2px;color:var(--teal);}
.rail-head span{font-size:12.5px;color:var(--faint);letter-spacing:1px;}
.step-card{position:relative;background:var(--grad-card);border:1px solid var(--line-soft);border-radius:16px;
  padding:15px 18px 15px 58px;box-shadow:var(--shadow-card);cursor:default;
  transition:border-color var(--dur) var(--ease-out),transform var(--dur) var(--ease-out),box-shadow var(--dur) var(--ease-out);}
.step-card:hover,.step-card:focus-visible{border-color:var(--teal2);transform:translateX(-3px);box-shadow:var(--shadow-hover);}
.step-card .num{position:absolute;left:16px;top:16px;width:30px;height:30px;border-radius:50%;
  background:var(--grad-teal);color:#fff;font-weight:800;font-size:15px;display:flex;align-items:center;justify-content:center;
  box-shadow:0 5px 12px rgba(14,110,126,.28);}
.step-card h3{margin:0 0 6px;font-size:19px;display:flex;gap:8px;align-items:center;flex-wrap:wrap;}
.step-card h3 em{font-style:normal;font-size:11.5px;letter-spacing:1px;color:var(--teal2);background:var(--grad-label);
  border:1px solid var(--label-border);border-radius:6px;padding:2px 7px;font-weight:600;}
.step-card p{margin:0;font-size:15.5px;line-height:1.75;color:#3A5563;}
.step-card p b{color:var(--teal);}
.think,.remember{border-radius:16px;padding:15px 18px 15px 58px;position:relative;box-shadow:var(--shadow-card);}
.think{background:linear-gradient(180deg,#F2F8FC,#EAF3F9);border:1px dashed #A9CBDD;}
.remember{background:linear-gradient(180deg,#FFFDF4,#FFF6DE);border:1px solid #EED9A8;margin-top:auto;}
.think .badge,.remember .badge{position:absolute;left:14px;top:14px;width:32px;height:32px;border-radius:10px;
  display:flex;align-items:center;justify-content:center;font-size:17px;font-weight:800;color:#fff;}
.think .badge{background:linear-gradient(140deg,#2A6BA8,#4A90C4);}
.remember .badge{background:linear-gradient(140deg,#B97213,#D9A24A);}
.think b.t,.remember b.t{display:block;font-size:16px;letter-spacing:3px;margin-bottom:5px;}
.think b.t{color:#2A6BA8;} .remember b.t{color:#B97213;}
.think p,.remember p{margin:0;font-size:15px;line-height:1.72;color:#43586A;}
.stage-bar{display:flex;align-items:center;gap:8px;margin-top:10px;padding-top:10px;border-top:1px dashed var(--line-soft);}
.stage-bar button{border:1px solid var(--line);background:var(--grad-label);color:#33586B;border-radius:18px;
  min-height:36px;padding:6px 16px;font-size:13.5px;cursor:pointer;
  transition:transform var(--dur-fast) var(--ease-spring),border-color var(--dur-fast),background-color var(--dur-fast),color var(--dur-fast);}
.stage-bar button:hover{border-color:var(--teal2);color:var(--teal);transform:translateY(-1px);}
.stage-bar button.on{background:var(--grad-teal);color:#fff;border-color:var(--teal);font-weight:600;}
.stage-bar .hint2{margin-left:auto;font-size:12px;color:var(--faint);letter-spacing:.5px;}
.figbox.paused svg *{animation-play-state:paused!important;}
.figbox.hide-labels svg text{opacity:.06!important;}
[data-part]{transition:filter var(--dur) var(--ease-out),opacity var(--dur) var(--ease-out);}
.hl-part{filter:drop-shadow(0 0 8px rgba(224,106,38,.95))!important;}
.dim-part{opacity:.35!important;}
.kps b{letter-spacing:1px;}
.rail .steps ol{gap:8px;} .rail .steps li{padding:10px 14px;} .rail .steps em{font-size:13.5px;line-height:1.6;}
/* 手机：舞台上、讲解下，整页滚动，触控≥44px */
@media (max-width:820px){
  html,body{overflow:auto;}
  #viewport{position:static;display:block;background:#F6F1E7;}
  #canvas{width:100%!important;height:auto!important;min-height:100dvh;transform:none!important;left:0!important;top:0!important;position:relative!important;}
  .nav{position:sticky;height:auto;min-height:56px;padding:8px 12px;flex-wrap:wrap;gap:8px;}
  .brand{min-width:0;} .tabs{order:3;flex-basis:100%;}
  .tabs button{min-height:44px;padding:10px 12px;}
  .pager button{min-height:44px;min-width:44px;}
  main{position:static;}
  .page{position:static;padding:18px 14px 22px;display:none;}
  .page.on{display:flex;}
  .phead h2{font-size:27px;} .phead .lead{font-size:15px;}
  .pbody{grid-template-columns:1fr;gap:16px;}
  .figbox{min-height:62vw;}
  .figbox svg{min-height:52vw;}
  .viewer{min-height:62vw;}
  .rail{overflow:visible;}
  .stage-bar button{min-height:44px;padding:10px 16px;}
  .chips .chip{min-height:44px;padding:10px 14px;}
  .cover{grid-template-columns:1fr;height:auto;gap:18px;}
  .cover .art{height:56vw!important;}
  .cover h1{font-size:34px;} .cover .no{font-size:72px;}
  .quiz{grid-template-columns:1fr;}
  .q .opts button{min-height:44px;}
}
"""

CSS += """
/* ===== 统一版面（2026-12-16）：目录/章/单课/补充页同一设计系统 =====
   纸面 #F6F1E7、白卡 #FFFDF8 圆角 18、墨色 #2B2620、衬线标题、
   科学蓝 #2563A8、左舞台右讲解、控件 >=44px（1920 画布尺度）。 */
:root{--paper:#F6F1E7;--card:#FFFDF8;--ink:#2B2620;--sci:#2563A8;
  --serif:"Songti SC","STSong","Noto Serif CJK SC","SimSun",serif;}
body{color:var(--ink);}
#canvas{background:radial-gradient(circle at 88% 0%,rgba(37,99,168,.10),transparent 42%),
  radial-gradient(circle at 4% 96%,rgba(185,114,19,.08),transparent 40%),
  linear-gradient(160deg,#FBF7EE,#F6F1E7 54%,#EEF2EC);}
.nav{height:76px;padding:0 44px;background:rgba(255,253,248,.86);
  border-bottom:1px solid #E3D9C6;}
.brand{min-width:360px;}
.brand .logo{background:linear-gradient(140deg,var(--sci),var(--teal2));
  font-family:var(--serif);border-radius:10px;}
.brand b{font-family:var(--serif);font-size:17px;}
.brand small{letter-spacing:.5px;color:var(--faint);}
.tabs button{min-height:44px;padding:10px 13px;border-radius:12px;font-size:13.5px;}
.pager button{height:44px;min-width:44px;border-radius:12px;background:var(--card);}
.page{padding:32px 54px 26px;}
.phead{margin-bottom:16px;}
.kick{color:var(--sci);}
.kick i{background:var(--sci);}
.phead h2,.cover h1,.rail-head b,.step-card h3,.card h3,.q h4{font-family:var(--serif);}
.phead .lead{color:#5F574C;}
.figbox,.card,.step-card,.think,.remember,.q,.steps li,.stat,.kps,.tip{border-radius:18px;}
.figbox{background:radial-gradient(circle at 88% 0%,rgba(37,99,168,.08),transparent 46%),
  linear-gradient(180deg,#FFFDF8,#F8F5EC);}
.card,.step-card,.q,.steps li,.stat{background:linear-gradient(180deg,#FFFDF8,#FBF7EE);}
.cover .art{border-radius:18px;height:600px;}
.cover .art.lesson-art{height:520px;}
.cover-kick{font-size:13px;letter-spacing:4px;color:var(--sci);font-weight:700;}
.cover .no.lesson-no{font-size:104px;line-height:1;letter-spacing:-2px;
  color:rgba(37,99,168,.16);opacity:1;margin:10px 0 -6px;}
.cover h1.lesson-title{font-size:56px;margin:2px 0 10px;}
.cover .sub.lesson-sub{margin:0;}
.photo-panel{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;
  background:#F7F3E9;border-radius:14px;overflow:hidden;}
.photo-panel img{width:100%;height:100%;object-fit:cover;display:block;}
.quiz-fig{flex:none;margin-top:16px;}
.stage-bar button{min-height:44px;padding:10px 18px;}
.chips .chip{min-height:44px;padding:10px 15px;}
.viewer .vpanel button{min-height:44px;padding:10px 14px;}
.q .opts button{min-height:44px;padding:11px 14px;border-radius:12px;}
.kps{border-radius:18px;}

/* 与七上课件壳对齐：44px uni-crumb 顶栏占位不遮挡 */
:root{--uni-accent:#2563A8;--uni-paper:#F6F1E7;--uni-surface:#FFFDF8;--uni-ink:#2B2620;--uni-muted:#6B6257;--uni-line:#E3D9C8;}
.uni-crumb{position:fixed;top:0;left:0;right:0;height:44px;z-index:70;display:flex;align-items:center;gap:8px;padding:0 20px;border-bottom:1px solid var(--uni-line);background:rgba(246,241,231,.95);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);font-family:"PingFang SC","Microsoft YaHei","Noto Sans CJK SC",sans-serif;font-size:13px;line-height:1.4;color:var(--uni-muted);white-space:nowrap;overflow:hidden;}
.uni-crumb a{color:var(--uni-muted);text-decoration:none;white-space:nowrap;display:inline-flex;align-items:center;min-height:44px;}
.uni-crumb a:hover{color:var(--uni-accent);}
.uni-crumb a.uni-brand{font-family:"Noto Serif CJK SC","Songti SC",serif;font-size:15px;font-weight:700;color:var(--uni-ink);letter-spacing:1px;margin-right:8px;gap:7px;}
.uni-crumb a.uni-brand::before{content:"";width:8px;height:8px;border-radius:50%;background:var(--uni-accent);flex:none;}
.uni-crumb i{font-style:normal;color:var(--uni-line);}
.uni-crumb .uni-cur{color:var(--uni-accent);font-weight:700;white-space:nowrap;}
@media (min-width:821px){#viewport{inset:44px 0 0!important;}}
@media (max-width:820px){.uni-crumb{position:sticky;top:0;padding:0 12px;font-size:12.5px;}}
.brand .logo{background:linear-gradient(150deg,#3A7BC0,#1D4E82);box-shadow:0 3px 10px rgba(37,99,168,.3);}
.tabs button.on{background:#2563A8;color:#FFFDF8;box-shadow:0 4px 14px rgba(37,99,168,.3);}
.pager button{border:1px solid #D5C8B0;background:#FFFDF8;color:#2B2620;border-radius:999px;}
.pager button:hover{background:#E3EDF7;border-color:#2563A8;color:#2563A8;}
.nav{background:rgba(255,253,248,.92);border-bottom:1px solid #E3D9C8;}
@media (max-width:820px){
  .nav{padding:8px 12px;}
  .brand{min-width:0;}
  .brand small{display:none;}
  .page{padding:18px 14px 22px;}
  .cover .art,.cover .art.lesson-art{height:56vw!important;}
  .cover .no.lesson-no{font-size:64px;}
  .cover h1.lesson-title{font-size:34px;}
  .stats{flex-wrap:wrap;}
  .stat{min-width:calc(50% - 8px);flex:1;}
  .kps{flex-direction:column;gap:8px;}
  .stage-bar{flex-wrap:wrap;}
  .stage-bar .hint2{margin-left:0;flex-basis:100%;}
  .viewer .vpanel{left:8px;right:8px;bottom:8px;max-width:none;}
}
/* 导航栏与 main 七上课件壳原值对齐（science7a 章课件 .nav/.brand/.tabs/.pager） */
.nav{height:78px;padding:0 26px;gap:16px;}
main{inset:78px 0 0 0;}
.brand{display:flex;align-items:center;gap:12px;flex:none;min-width:0;}
.brand .logo{width:42px;height:42px;border-radius:12px;font-size:22px;font-weight:700;
  display:grid;place-items:center;}
.brand b{display:block;font-size:17.3px;letter-spacing:1.6px;font-weight:700;white-space:nowrap;}
.brand small{display:block;margin-top:3px;font-size:11.3px;letter-spacing:2.4px;color:#8A7F6F;}
.tabs-wrap{position:relative;flex:1;min-width:0;margin-left:10px;display:flex;}
.tabs{display:flex;gap:6px;flex:1;min-width:0;overflow-x:auto;scrollbar-width:none;padding-right:52px;
  -webkit-mask-image:linear-gradient(90deg,#000 calc(100% - 64px),transparent);
  mask-image:linear-gradient(90deg,#000 calc(100% - 64px),transparent);}
.tabs::-webkit-scrollbar{display:none;}
.tabs-more{position:absolute;right:0;top:50%;transform:translateY(-50%);z-index:2;
  min-width:44px;height:44px;border:0;border-radius:999px;cursor:pointer;
  background:linear-gradient(90deg,rgba(246,241,231,0),#F6F1E7 45%);color:#2563A8;
  font-size:22px;font-weight:700;line-height:1;display:none;align-items:center;justify-content:flex-end;padding-right:6px;}
.tabs-wrap.has-more .tabs-more{display:inline-flex;}
.tabs button{flex:none;min-height:44px;padding:9px 16px;border-radius:999px;font-size:16.2px;
  color:#6B6257;white-space:nowrap;}
.tabs button:hover{background:#E3EDF7;color:#2563A8;}
.tabs button.on{background:#2563A8;color:#FFFDF8;font-weight:700;box-shadow:0 4px 14px rgba(37,99,168,.3);}
.pager{margin-left:auto;display:flex;align-items:center;gap:8px;color:#8A7F6F;
  font-size:13px;letter-spacing:1px;flex:none;}
.pager button{min-width:44px;height:44px;padding:0 12px;border-radius:999px;font-size:17.3px;line-height:1;}
.pager #pager{font-size:13px;letter-spacing:1px;min-width:64px;text-align:center;color:#8A7F6F;}
@media (max-width:820px){
  .nav{height:auto;min-height:56px;padding:10px 12px;flex-wrap:wrap;gap:6px 8px;}
  .brand{flex:1 1 auto;min-width:0;gap:9px;}
  .brand .logo{width:36px;height:36px;font-size:18px;}
  .brand b{font-size:15px;letter-spacing:.6px;overflow:hidden;text-overflow:ellipsis;}
  .brand small{font-size:10px;letter-spacing:1.2px;}
  .pager{margin-left:auto;gap:6px;font-size:12.5px;}
  .pager button{min-width:44px;height:44px;}
  .tabs-wrap{order:3;flex:1 1 100%;margin-left:0;}
  .tabs{gap:4px;padding-bottom:2px;-webkit-overflow-scrolling:touch;}
  .tabs button{min-height:44px;padding:10px 12px;font-size:14px;}
}
"""

JS = r"""
(function(){
  var pages=[].slice.call(document.querySelectorAll('.page'));
  var tabs=[].slice.call(document.querySelectorAll('.tabs button'));
  var cur=0, built={};
  function fit(){
    var _h=innerWidth>820?innerHeight-44:innerHeight; var s=Math.min(innerWidth/1920,_h/1080);
    var c=document.getElementById('canvas');
    c.style.transform='scale('+s+')';
    c.style.left=((innerWidth-1920*s)/2)+'px';
    c.style.top=((_h-1080*s)/2)+'px';
    c.style.position='absolute';
  }
  addEventListener('resize',fit); fit();
  function go(i){
    i=Math.max(0,Math.min(pages.length-1,i));
    pages.forEach(function(p,k){p.classList.toggle('on',k===i);});
    tabs.forEach(function(t,k){t.classList.toggle('on',k===i);});
    if(tabs[i]&&tabs[i].scrollIntoView)tabs[i].scrollIntoView({block:'nearest',inline:'nearest'});
    cur=i;
    document.getElementById('pager').textContent=String(i+1).padStart(2,'0')+' / '+String(pages.length).padStart(2,'0');
    var v=pages[i].querySelector('.viewer');
    if(v && !built[v.id]){ built[v.id]=1; initViewer(v); }
    if(v && built[v.id] && window['_v_'+v.id]) window['_v_'+v.id].resize();
  }
  window.go=go;
  tabs.forEach(function(t,k){t.addEventListener('click',function(){go(k);});});
  var tabsEl=document.getElementById('tabs'),tabsWrap=document.getElementById('tabs-wrap'),
      tabsMore=document.getElementById('tabs-more');
  function tabsHint(){
    if(!tabsEl||!tabsWrap)return;
    var more=tabsEl.scrollWidth-tabsEl.clientWidth-tabsEl.scrollLeft>8;
    tabsWrap.classList.toggle('has-more',more);
  }
  if(tabsEl){tabsEl.addEventListener('scroll',tabsHint,{passive:true});
    addEventListener('resize',tabsHint);setTimeout(tabsHint,60);tabsHint();}
  if(tabsMore)tabsMore.onclick=function(){tabsEl.scrollBy({left:260,behavior:'smooth'});};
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

  /* ---------- 3D 互动面板（分子/天平/桃花/打印机） ---------- */
  function findNode(root,name){ var hit=null;
    root.traverse(function(o){ if(!hit && o.name===name) hit=o; }); return hit; }
  function vpanel(box){
    var d=document.createElement('div'); d.className='vpanel';
    ['pointerdown','pointermove','wheel','touchstart'].forEach(function(ev){
      d.addEventListener(ev,function(e){ e.stopPropagation(); }); });
    box.appendChild(d); return d;
  }
  function vbtn(parent,text,fn){
    var b=document.createElement('button'); b.textContent=text;
    b.onclick=function(){ fn(b); }; parent.appendChild(b); return b;
  }
  function vrow(parent){ var r=document.createElement('div');
    r.className='row'; parent.appendChild(r); return r; }

  function moleculeUI(box,root){
    var bs=findNode(root,'mode_ballstick'), sf=findNode(root,'mode_spacefill');
    if(!bs||!sf) return;
    var panel=vpanel(box), row=vrow(panel);
    var stat=document.createElement('div'); stat.className='stat';
    function set(mode){
      bs.visible = mode==='bs'; sf.visible = mode==='sf';
      b1.classList.toggle('on',mode==='bs'); b2.classList.toggle('on',mode==='sf');
      stat.innerHTML = mode==='bs'
        ? '球棍模型看<b>连接关系</b>：水分子键角 104.5°；金色键是中心 Na⁺ 与 6 个 Cl⁻ 的配位。'
        : '比例模型看<b>真实大小与堆积</b>：Cl⁻ 明显大于 Na⁺，离子相切、交替排列，个数比 1∶1。';
    }
    var b1=vbtn(row,'球棍模型',function(){ set('bs'); });
    var b2=vbtn(row,'比例模型',function(){ set('sf'); });
    panel.appendChild(stat); set('bs');
  }

  function balanceUI(box,root){
    var beam=findNode(root,'横梁组'), lp=findNode(root,'左盘组'),
        rp=findNode(root,'右盘组'), rider=findNode(root,'游码');
    if(!beam||!lp||!rp||!rider) return;
    var defs=[['砝码50g',50],['砝码20g甲',20],['砝码20g乙',20],['砝码10g',10],['砝码5g',5]];
    var weights=defs.map(function(d){ return {node:findNode(root,d[0]),g:d[1],on:false}; })
                    .filter(function(w){ return w.node; });
    var target=52.4, riderG=2.4, angle=0, vel=0;
    var lp0=lp.position.clone(), rp0=rp.position.clone();
    var arm=Math.abs(rp0.x-beam.position.x);
    var panel=vpanel(box);
    var row=vrow(panel);
    var label=document.createElement('span'); label.textContent='砝码(g)：'; row.appendChild(label);
    var btns=weights.map(function(w){
      return vbtn(row,String(w.g),function(b){
        w.on=!w.on; w.node.visible=w.on; b.classList.toggle('on',w.on); update(); });
    });
    var row2=vrow(panel);
    var rl=document.createElement('span'); rl.textContent='游码'; row2.appendChild(rl);
    var slider=document.createElement('input');
    slider.type='range'; slider.min='0'; slider.max='5'; slider.step='0.1'; slider.value='2.4';
    row2.appendChild(slider);
    var stat=document.createElement('div'); stat.className='stat'; panel.appendChild(stat);
    var row3=vrow(panel);
    vbtn(row3,'换一个物体',function(){
      target=Math.round((8+Math.random()*72)*10)/10;
      weights.forEach(function(w,i){ w.on=false; w.node.visible=false;
        btns[i].classList.remove('on'); });
      riderG=0; slider.value='0'; update();
    });
    function rightMass(){
      return weights.reduce(function(a,w){ return a+(w.on?w.g:0); },0)+riderG;
    }
    function update(){
      riderG=parseFloat(slider.value);
      rider.position.x=0.12*(riderG-2.4);
      var m=rightMass(), diff=m-target;
      var state=Math.abs(diff)<0.05 ? '<span class="ok">平衡 ✓ 读数就是物体质量</span>'
        : (diff>0 ? '右盘偏重（指针偏左）' : '右盘偏轻（指针偏右）');
      stat.innerHTML='读数 = 砝码 + 游码 = <b>'+m.toFixed(1)+' g</b>（游码 '+riderG.toFixed(1)+' g）<br>'+state;
    }
    slider.addEventListener('input',update);
    weights.forEach(function(w,i){
      w.on = w.g===50; w.node.visible=w.on; btns[i].classList.toggle('on',w.on); });
    update();
    (function anim(){
      requestAnimationFrame(anim);
      var diff=rightMass()-target;
      var want=Math.max(-0.085,Math.min(0.085,diff*0.007));
      vel += (want-angle)*0.045 - vel*0.10;   /* 阻尼摆动 */
      angle += vel;
      beam.rotation.z=-angle;
      var dy=Math.sin(angle)*arm, dx=(1-Math.cos(angle))*arm;
      rp.position.set(rp0.x-dx, rp0.y-dy, rp0.z);
      lp.position.set(lp0.x+dx, lp0.y+dy, lp0.z);
    })();
  }

  function flowerUI(box,root,api){
    var info={'花瓣':'<b>花瓣</b>：5 枚，颜色鲜艳，吸引昆虫来传粉。',
      '萼片':'<b>萼片</b>：5 枚绿色，保护未开放的花蕾。',
      '雄蕊':'<b>雄蕊</b>：花药里有花粉，花丝支撑花药。',
      '雌蕊':'<b>雌蕊</b>：柱头接受花粉，花柱连接子房；子房内有胚珠，受精后子房→果实、胚珠→种子。',
      '花托':'<b>花托</b>：连接花柄，支撑整朵花。'};
    var groups={}; Object.keys(info).forEach(function(k){ groups[k]=findNode(root,k); });
    if(!groups['花瓣']) return;
    var base={};
    Object.keys(groups).forEach(function(k){ var g=groups[k]; if(!g) return;
      base[k]={g:g.position.clone(),kids:g.children.map(function(c){ return c.position.clone(); })}; });
    var panel=vpanel(box);
    var row=vrow(panel);
    var dl=document.createElement('span'); dl.textContent='分解视图'; row.appendChild(dl);
    var slider=document.createElement('input');
    slider.type='range'; slider.min='0'; slider.max='100'; slider.value='0';
    row.appendChild(slider);
    var stat=document.createElement('div'); stat.className='stat';
    stat.innerHTML='点选花的部位看说明，或拖动分解视图。';
    var row2=vrow(panel);
    var pollenBtn=vbtn(row2,'传粉演示',function(){ pollinate(); });
    panel.appendChild(stat);
    function explode(f){
      ['花瓣','萼片'].forEach(function(k){ var g=groups[k]; if(!g) return;
        g.children.forEach(function(c,i){ var b=base[k].kids[i];
          var len=Math.hypot(b.x,b.z)||1;
          c.position.set(b.x+b.x/len*0.34*f,
                         b.y+(k==='花瓣'?0.30:-0.20)*f,
                         b.z+b.z/len*0.34*f); }); });
      if(groups['雄蕊']) groups['雄蕊'].position.y=base['雄蕊'].g.y+0.20*f;
      if(groups['雌蕊']) groups['雌蕊'].position.y=base['雌蕊'].g.y+0.46*f;
      if(groups['花托']) groups['花托'].position.y=base['花托'].g.y-0.30*f;
    }
    slider.addEventListener('input',function(){ explode(slider.value/100); });
    /* 点选部位高亮 */
    var selected=null;
    function highlight(name){
      Object.keys(groups).forEach(function(k){ var g=groups[k]; if(!g) return;
        g.traverse(function(o){ if(o.isMesh){
          if(!o.userData._mat){ o.material=o.material.clone(); o.userData._mat=1; }
          if(o.material.emissive) o.material.emissive.setHex(k===name?0x7A3A10:0x000000);
        }}); });
      selected=name;
      if(name) stat.innerHTML=info[name];
    }
    var downPos=null;
    api.renderer.domElement.addEventListener('pointerdown',function(e){
      downPos=[e.clientX,e.clientY]; });
    api.renderer.domElement.addEventListener('pointerup',function(e){
      if(!downPos) return;
      var moved=Math.hypot(e.clientX-downPos[0],e.clientY-downPos[1]); downPos=null;
      if(moved>6) return;
      var r=api.renderer.domElement.getBoundingClientRect();
      var ray=new THREE.Raycaster();
      ray.setFromCamera(new THREE.Vector2(
        ((e.clientX-r.left)/r.width)*2-1, -((e.clientY-r.top)/r.height)*2+1), api.camera);
      var hits=ray.intersectObject(root,true);
      if(!hits.length){ highlight(null); return; }
      var o=hits[0].object;
      while(o && !info[o.name]) o=o.parent;
      highlight(o?o.name:null);
    });
    /* 传粉：花粉粒从花药飞向柱头，随后花粉管沿花柱生长 */
    var pollen=null, tube=null, animating=false;
    function pollinate(){
      if(animating) return; animating=true;
      slider.value='0'; explode(0); highlight('雌蕊');
      root.updateMatrixWorld(true);
      var stigma=findNode(root,'雌蕊-柱头'), ovary=findNode(root,'雌蕊-胚珠1');
      var sPos=new THREE.Vector3(), oPos=new THREE.Vector3();
      if(stigma) stigma.getWorldPosition(sPos);
      if(ovary) ovary.getWorldPosition(oPos);
      var N=70, pos=new Float32Array(N*3), starts=[];
      for(var i=0;i<N;i++){
        var a=Math.random()*Math.PI*2, rr=0.20+Math.random()*0.16;
        starts.push(new THREE.Vector3(Math.cos(a)*rr, sPos.y-0.34+Math.random()*0.10,
                                      Math.sin(a)*rr));
      }
      if(pollen) api.scene.remove(pollen);
      var geo=new THREE.BufferGeometry();
      geo.setAttribute('position',new THREE.BufferAttribute(pos,3));
      pollen=new THREE.Points(geo,new THREE.PointsMaterial(
        {color:0xF2A93B,size:0.045,transparent:true,opacity:0.95}));
      api.scene.add(pollen);
      if(tube) api.scene.remove(tube);
      var tGeo=new THREE.BufferGeometry().setFromPoints([sPos,oPos]);
      tube=new THREE.Line(tGeo,new THREE.LineBasicMaterial({color:0x2C8355}));
      tube.geometry.setDrawRange(0,0); api.scene.add(tube);
      var t0=performance.now();
      stat.innerHTML='<b>传粉</b>：昆虫把花粉带到柱头上…';
      (function step(now){
        var t=(now-t0)/4200;
        if(t<0.55){
          var f=t/0.55, e=f*f*(3-2*f);
          for(var i=0;i<N;i++){
            var p=starts[i].clone().lerp(sPos,e);
            p.y+=Math.sin(e*Math.PI)*0.16;
            pos.set([p.x,p.y,p.z],i*3);
          }
          geo.attributes.position.needsUpdate=true;
          requestAnimationFrame(step);
        } else if(t<1){
          stat.innerHTML='<b>受精</b>：花粉萌发花粉管，精子沿花柱进入胚珠…';
          tube.geometry.setDrawRange(0,2);
          pollen.material.opacity=Math.max(0,0.95-(t-0.55)*2.2);
          requestAnimationFrame(step);
        } else {
          stat.innerHTML='<b>传粉受精完成</b>：此后子房发育成果实，胚珠发育成种子。';
          animating=false;
        }
      })(t0);
    }
  }

  function printerUI(box,root,g){
    if(!B3D.animation) return;
    var anim=B3D.animation(g,root,'逐层打印');
    if(!anim) return;
    var panel=vpanel(box), row=vrow(panel);
    var playing=false, t=anim.duration, last=0;
    var playBtn=vbtn(row,'▶ 逐层打印',function(){
      if(!playing && t>=anim.duration-0.001) t=0;
      playing=!playing;
      playBtn.textContent=playing?'⏸ 暂停':'▶ 逐层打印';
      last=performance.now();
      if(playing) requestAnimationFrame(step);
    });
    var slider=document.createElement('input');
    slider.type='range'; slider.min='0'; slider.max='1000'; slider.value='1000';
    row.appendChild(slider);
    var stat=document.createElement('div'); stat.className='stat'; panel.appendChild(stat);
    function show(){
      anim.setTime(t);
      slider.value=String(Math.round(t/anim.duration*1000));
      var layer=Math.min(26,Math.max(0,Math.ceil(t/anim.duration*26)));
      stat.innerHTML='打印进度 <b>'+Math.round(t/anim.duration*100)+'%</b> · 第 '+layer+' / 26 层'
        +(t>=anim.duration-0.001?' · <span class="ok">打印完成</span>':'');
    }
    function step(now){
      if(!playing) return;
      t+=(now-last)/1000*(anim.duration/14); last=now;   /* 全程约 14 秒 */
      if(t>=anim.duration){ t=anim.duration; playing=false;
        playBtn.textContent='▶ 逐层打印'; }
      show();
      if(playing) requestAnimationFrame(step);
    }
    slider.addEventListener('input',function(){
      playing=false; playBtn.textContent='▶ 逐层打印';
      t=slider.value/1000*anim.duration; show();
    });
    show();
  }

  function initViewer(box){
    var key=box.dataset.model, data=window.B3D_ASSETS&&window.B3D_ASSETS[key];
    if(!data||!window.B3D){box.innerHTML='<div style="padding:30px;color:#8397A1">3D 资源未加载</div>';return;}
    B3D.load(data,function(root,g){
      var api=B3D.make(box,{autoRotate:(key==='molecule'||key==='terrain'),
                            exposure:1.0,fov:34});
      api.add(root);
      root.updateMatrixWorld(true);
      var box3=new THREE.Box3().setFromObject(root), size=new THREE.Vector3(), ctr=new THREE.Vector3();
      box3.getSize(size); box3.getCenter(ctr);
      var maxd=Math.max(size.x,size.y,size.z);
      api.target([ctr.x,ctr.y,ctr.z]);
      api.view({dist:maxd*2.05,phi:1.25,theta:0.6});
      var hint=document.createElement('div'); hint.className='hint'; hint.textContent='拖动旋转 · 滚轮缩放';
      box.appendChild(hint);
      if(key==='molecule') moleculeUI(box,root);
      else if(key==='balance'){ api.view({dist:maxd*2.05,phi:1.22,theta:0.35}); balanceUI(box,root); }
      else if(key==='flower') flowerUI(box,root,api);
      else if(key==='printer') printerUI(box,root,g);
      window['_v_'+box.id]=api;
      setTimeout(function(){api.resize();},80);
    });
  }
  /* 离屏暂停 CSS/SVG 动画：图框滚出视口或切到后台时挂 .anim-off，
     回到视口自动续播；不支持 IntersectionObserver 时保持原行为。 */
  if('IntersectionObserver' in window){
    var animIO=new IntersectionObserver(function(entries){
      entries.forEach(function(e){
        e.target.classList.toggle('anim-off',!e.isIntersecting);
      });
    },{threshold:0.02});
    document.querySelectorAll('.figbox,.cover .art').forEach(function(el){
      animIO.observe(el);
    });
  }
  document.addEventListener('visibilitychange',function(){
    document.body.classList.toggle('anim-off',document.hidden);
  });
  /* 整模块重做：舞台控制 + 标注联动 */
  var _fit0=fit;
  fit=function(){ if(innerWidth<820){var c=document.getElementById('canvas');
    c.style.transform='none';} else _fit0(); };
  addEventListener('resize',fit); fit();
  document.querySelectorAll('.stage-bar').forEach(function(bar){
    var box=bar.closest('.figbox'); if(!box) return;
    bar.querySelectorAll('button').forEach(function(b){
      b.addEventListener('click',function(){
        var act=b.dataset.act;
        if(act==='pause'){ var on=box.classList.toggle('paused');
          b.classList.toggle('on',on); b.textContent=on?'▶ 播放':'⏸ 暂停'; }
        if(act==='labels'){ var on2=box.classList.toggle('hide-labels');
          b.classList.toggle('on',on2); }
        if(act==='replay'){
          box.querySelectorAll('svg').forEach(function(sv){
            if(sv.setCurrentTime) try{sv.setCurrentTime(0);}catch(e){}
            var cl=sv.cloneNode(true); sv.parentNode.replaceChild(cl,sv); });
          box.classList.remove('paused');
          var pb=bar.querySelector('[data-act=pause]');
          if(pb){pb.classList.remove('on');pb.textContent='⏸ 暂停';}
        }
      });
    });
  });
  document.querySelectorAll('.page').forEach(function(pg){
    var box=pg.querySelector('.figbox'); if(!box) return;
    pg.querySelectorAll('.step-card[data-key]').forEach(function(card){
      function on(){
        var key=card.dataset.key; if(!key) return;
        var parts=box.querySelectorAll('[data-part]');
        var hit=false;
        parts.forEach(function(el){
          var m=el.dataset.part && (key.indexOf(el.dataset.part)>=0||el.dataset.part.indexOf(key)>=0);
          el.classList.toggle('hl-part',!!m); el.classList.toggle('dim-part',!m);
          if(m) hit=true; });
        if(!hit) parts.forEach(function(el){el.classList.remove('hl-part','dim-part');});
      }
      function off(){ box.querySelectorAll('[data-part]').forEach(function(el){
        el.classList.remove('hl-part','dim-part'); }); }
      card.addEventListener('mouseenter',on); card.addEventListener('mouseleave',off);
      card.addEventListener('focus',on); card.addEventListener('blur',off);
      card.addEventListener('click',on);
    });
  });

  go(0);
})();
"""



def _stage_bar():
    return ('<div class="stage-bar">'
            '<button data-act="pause" type="button">⏸ 暂停</button>'
            '<button data-act="replay" type="button">↺ 重播</button>'
            '<button data-act="labels" type="button">标注开关</button>'
            '<span class="hint2">悬停右侧步骤可高亮对应部位</span></div>')


def _rail(cards, tip=None, task=None, extra=''):
    """右讲解栏：分步卡 + 想一想 + 记一记。"""
    out = ['<div class="rail"><div class="rail-head"><b>分步讲解</b><span>STEP BY STEP</span></div>']
    for i, (h, tag, body, cls) in enumerate(cards):
        key = re.split(r'[：:，,、·]', h)[0].strip()
        out.append(f'<div class="step-card {cls}" tabindex="0" data-key="{_esc(key)}">'
                   f'<span class="num">{i + 1}</span><h3><em>{tag}</em>{h}</h3><p>{body}</p></div>')
    if extra:
        out.append(extra)
    think = task or '先盯住舞台看一遍：哪些部位或量在变化？变化的方向和原因是什么？'
    out.append(f'<div class="think"><span class="badge">?</span><b class="t">想一想</b><p>{think}</p></div>')
    if tip:
        out.append(f'<div class="remember"><span class="badge">记</span><b class="t">记一记</b><p>{tip}</p></div>')
    out.append('</div>')
    return ''.join(out)


def page_section(kick, title, lead, cards, fig, caption, kps, fig_title='结构示意', tip=None, task=None, chips=None):
    kp_html = ''.join(f'<li>{k}</li>' for k in kps)
    chip_html = f'<div class="chips">{chips}</div>' if chips else ''
    stage = (f'<div class="figbox"><div class="fig-title">{fig_title}</div>{fig}{chip_html}'
             f'<div class="cap">{caption}</div>{_stage_bar()}</div>')
    if cards:
        body = f'<div class="pbody">{stage}{_rail(cards, tip, task)}</div>'
    else:
        body = f'<div class="pbody wide">{stage}</div>'
    return f'''<section class="page">
  <div class="phead"><div class="kick"><i></i>{kick}</div><h2>{title}</h2><p class="lead">{lead}</p></div>
  {body}
  <div class="kps"><b>记一记 · 考点</b><ul>{kp_html}</ul></div>
</section>'''

def page_viewer(kick, title, lead, cards, model_key, legend, caption, kps, fig_title='三维模型 · 可旋转', tip=None, task=None):
    kp_html = ''.join(f'<li>{k}</li>' for k in kps)
    chips = ''.join(f'<span><i style="background:{c}"></i>{t}</span>' for t, c in legend)
    stage = (f'<div class="figbox"><div class="fig-title">{fig_title}</div>'
             f'<div class="viewer" id="v-{model_key}" data-model="{model_key}"></div>'
             f'<div class="legend">{chips}</div><div class="cap">{caption}</div>{_stage_bar()}</div>')
    return f'''<section class="page">
  <div class="phead"><div class="kick"><i></i>{kick}</div><h2>{title}</h2><p class="lead">{lead}</p></div>
  <div class="pbody">{stage}{_rail(cards, tip, task)}</div>
  <div class="kps"><b>记一记 · 考点</b><ul>{kp_html}</ul></div>
</section>'''

def _cover_art(img_b64, alt, tag, fit='cover', style='', cls=''):
    """封面图框。fit='contain' 时全景完整入画（模糊同图垫底），
    供天平双盘这类宽幅主体不被近方形框裁掉两侧。"""
    if fit == 'contain':
        return (f'<div class="art {cls}" style="{style}">'
                f'<img class="art-bg" src="data:image/jpeg;base64,{img_b64}" alt="" aria-hidden="true">'
                f'<img class="art-fg" src="data:image/jpeg;base64,{img_b64}" alt="{alt}">'
                f'<div class="tag">{tag}</div></div>')
    return (f'<div class="art {cls}" style="{style}">'
            f'<img src="data:image/jpeg;base64,{img_b64}" alt="{alt}">'
            f'<div class="tag">{tag}</div></div>')


def page_cover(no, chapter, title_html, sub, stats, img_b64, tag, fit='cover'):
    st = ''.join(f'<div class="stat"><b>{v}</b><span>{k}</span></div>' for v, k in stats)
    return f'''<section class="page">
  <div class="cover">
    <div>
      <div class="no">{no}</div>
      <h1>{title_html}</h1>
      <p class="sub">{sub}</p>
      <div class="stats">{st}</div>
    </div>
    {_cover_art(img_b64, chapter, tag, fit)}
  </div>
</section>'''


def page_activity(kick, title, lead, steps, cards, kps, tip=None, task=None, widget=None):
    rows = []
    for i, (t, d) in enumerate(steps):
        rows.append(f'<li><span class="n">{i + 1}</span><div><b>{t}</b><em>{d}</em></div></li>')
    kp_html = ''.join(f'<li>{k}</li>' for k in kps)
    steps_html = f'<div class="steps"><ol>{"".join(rows)}</ol></div>'
    if widget:
        # 虚拟实验占左舞台（与章/单课共用同一组件），探究步骤移入右讲解栏
        stage = (f'<div class="figbox"><div class="fig-title">虚拟实验 · 动手操作</div>'
                 f'{widget}{_stage_bar()}</div>')
        rail = _rail(cards, tip, task, extra=steps_html)
    else:
        stage = (f'<div class="figbox"><div class="fig-title">探究步骤 · 按顺序操作</div>'
                 f'{steps_html}{_stage_bar()}</div>')
        rail = _rail(cards, tip, task)
    return f'''<section class="page">
  <div class="phead"><div class="kick"><i></i>{kick}</div><h2>{title}</h2><p class="lead">{lead}</p></div>
  <div class="pbody">{stage}{rail}</div>
  <div class="kps"><b>记一记 · 考点</b><ul>{kp_html}</ul></div>
</section>'''

def photo_panel(b64data, caption, tag=''):
    return (f'<div class="photo-panel">'
            f'<img src="data:image/jpeg;base64,{b64data}" alt="">'
            f'</div>')


def lesson_cover(no, chapter, title, sub, objectives, img_b64, tag, fit='cover'):
    objs = ''.join(f'<li><i></i>{o}</li>' for o in objectives)
    return f'''<section class="page">
  <div class="cover">
    <div>
      <div class="cover-kick">{chapter}</div>
      <div class="no lesson-no">{no}</div>
      <h1 class="lesson-title">{title}</h1>
      <p class="sub lesson-sub">{sub}</p>
      <ul class="objs">{objs}</ul>
    </div>
    {_cover_art(img_b64, title, tag, fit, '', 'lesson-art')}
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
        fig_html = f'<div class="figbox quiz-fig"><div class="fig-title">{fig_title}</div>{fig}</div>'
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
    '培养并观察微生物': '观察微生物',
    '土壤含水量与植物生长': '土壤含水量',
    '在显微镜下找组织': '显微找组织',
    '完成一件班级作品': '班级作品',
    '搭一个分子模型': '搭分子',
    '有没有新物质生成，是唯一的判断标准': '判断标准',
    '比较三种土壤的渗水性': '土壤渗水',
    '比较蝗虫与蝴蝶的发育': '蝗虫蝴蝶',
    '测一块橡皮的密度': '测密度',
    '温度对扩散快慢的影响': '扩散温度',
    '物质由微粒构成，微粒在不停运动': '微粒运动',
    '用橡皮泥做一座山，再画它的等高线': '等高线',
    '设计并打印一枚姓名牌': '姓名牌',
}


def build(ch, out_dir, out_name, pages, models):
    tabs = []
    for p in pages:
        t = p.split('<h2>')[1].split('</h2>')[0] if '<h2>' in p else '单元首页'
        full = t
        t = NAV_ALIAS.get(t, re.split(r'[，。、：；！？]', t)[0])
        tabs.append((t, full))
    tabs_html = ''.join(f'<button{" class=\"on\"" if i == 0 else ""} title="{full}">{t}</button>'
                        for i, (t, full) in enumerate(tabs))
    assets = {}
    for k, path in models.items():
        with open(path, 'rb') as f:
            assets[k] = 'data:model/gltf-binary;base64,' + base64.b64encode(f.read()).decode()
    libs = ''
    if assets:
        libs = ('<script>' + THREE + '</script>\n<script>' + B3D + '</script>\n'
                '<script>window.B3D_ASSETS=' + json.dumps(assets) + ';</script>')
    _cn = {'一': 1, '二': 2, '三': 3, '四': 4, '五': 5}
    _m = re.match(r'第([一二三四五])章', ch)
    _lesson = re.match(r'(\d)\.\d+ ', ch)
    if _m:
        _num, _up = _cn[_m.group(1)], '../'
    elif _lesson:
        _num, _up = int(_lesson.group(1)), '../../'
    else:
        _num, _up = 1, '../'
    crumb_html = (f'<nav class="uni-crumb" aria-label="面包屑">'
                  f'<a class="uni-brand" href="{_up}../../">初中三年</a>'
                  f'<a href="{_up}../../">门户</a><i>/</i>'
                  f'<a href="{_up}index.html">科学</a><i>/</i>'
                  f'<a class="uni-cur" href="{_up}index.html">第{_num}章</a></nav>')
    html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{ch}</title>
<style>{CSS}</style>
</head>
<body>
{crumb_html}
<div id="viewport"><div id="canvas">
<header class="nav">
  <div class="brand"><span class="logo">科</span><div><b>{ch}</b><small>浙教版 · 七年级下册</small></div></div>
  <div class="tabs-wrap" id="tabs-wrap"><nav class="tabs" id="tabs" aria-label="章节导航">{tabs_html}</nav><button class="tabs-more" id="tabs-more" type="button" title="更多导航" aria-label="滚动查看更多导航">›</button></div>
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