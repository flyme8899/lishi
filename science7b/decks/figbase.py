# -*- coding: utf-8 -*-
"""补充页专用的 SVG 绘图基础件。"""

TEAL = '#0E6E7E'
BLUE = '#2A6BA8'
RED = '#B23A2C'
GREEN = '#2C8355'
AMBER = '#B97213'
PURPLE = '#5B4F9E'
GRAY = '#8FA3AD'
INK = '#22323B'
SOFT = '#F4FAFC'
LINE = '#DCE8EE'
PAPER = '#FFFDF8'

FONT = "'Noto Sans CJK SC','PingFang SC','Microsoft YaHei',sans-serif"


def svg(w, h, body, cls=''):
    return (f'<svg class="{cls}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" '
            f'font-family="{FONT}">{body}</svg>')


def txt(x, y, t, fs=14, fill='#3A5563', anchor='middle', weight=400, ls=0, op=1, halo=False):
    h = ' paint-order="stroke" stroke="#FFFFFF" stroke-width="4" stroke-linejoin="round"' if halo else ''
    return (f'<text x="{x}" y="{y}" font-size="{fs}" fill="{fill}" text-anchor="{anchor}" '
            f'font-weight="{weight}" letter-spacing="{ls}" opacity="{op}"{h}>{t}</text>')


def multi(x, y, lines, fs=13, lh=19, fill='#4B6472', anchor='middle', weight=400):
    out = []
    for i, ln in enumerate(lines):
        out.append(txt(x, y + i * lh, ln, fs=fs, fill=fill, anchor=anchor, weight=weight))
    return ''.join(out)


def box(x, y, w, h, title='', lines=(), color=TEAL, fill='#FFFFFF', fs=16, r=12,
        tcolor=None, lfs=12.5, lh=18, op=1, stroke_w=1.4):
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" '
         f'stroke="{color}" stroke-width="{stroke_w}" opacity="{op}"/>']
    if title:
        o.append(txt(x + w / 2, y + 26, title, fs=fs, fill=tcolor or color, weight=600))
    if lines:
        o.append(multi(x + w / 2, y + 26 + (24 if title else 0), lines, fs=lfs, lh=lh, fill='#4B6472'))
    return ''.join(o)


def arrow(x1, y1, x2, y2, color=GRAY, w=2.2, dash=None, head=7.5, curve=None):
    d = f'M {x1} {y1} L {x2} {y2}' if not curve else f'M {x1} {y1} Q {curve[0]} {curve[1]} {x2} {y2}'
    da = f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}"{da} '
            f'marker-end="url(#ah-{color.strip("#")})"/>')


def defs(*colors):
    out = ['<defs>']
    for c in set(colors):
        cid = c.strip('#')
        out.append(f'<marker id="ah-{cid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" '
                   f'markerHeight="6.5" orient="auto-start-reverse">'
                   f'<path d="M 0 0 L 10 5 L 0 10 z" fill="{c}"/></marker>')
    out.append('</defs>')
    return ''.join(out)


def sp(sid, inner):
    """可点选高亮的图形元素。"""
    return f'<g class="sp" id="{sid}">{inner}</g>'


def chip_row(items):
    """items: [(data_sp, label)]"""
    return ''.join(f'<button class="chip" data-sp="{k}">{v}</button>' for k, v in items)


def caption_note(t):
    return f'<div class="capnote">{t}</div>'