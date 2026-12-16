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
# 每个图形的渐变/标记 id 带图形前缀，避免同一页面多图时 id 冲突。
INK = '#22323B'
MUT = '#4B6472'
FAINT = '#7A8C95'
LINE = '#DCE8EE'


def _esc(t):
    return str(t).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def _fit_fs(text, max_w, fs):
    """按中文字宽≈字号估算，超宽时缩小字号（下限 13）。"""
    est = sum(fs if ord(c) > 0x2E7F else fs * 0.58 for c in str(text))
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


def _card(x, y, w, h, col=LINE, fill='#FFFFFF', r=16):
    return (f'<rect x="{x:.1f}" y="{y + 4:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="#122A36" opacity=".06"/>'
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{fill}" stroke="{col}" stroke-width="1.4"/>')


def _marker(uid, col):
    return (f'<defs><marker id="{uid}" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" '
            f'markerHeight="6.5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="{col}"/></marker></defs>')


def _ball_grad(uid, light, mid, dark):
    return (f'<radialGradient id="{uid}" cx="35%" cy="30%" r="80%">'
            f'<stop offset="0%" stop-color="{light}"/><stop offset="55%" stop-color="{mid}"/>'
            f'<stop offset="100%" stop-color="{dark}"/></radialGradient>')


def _electron(cx, cy, r=9, col=BLUE):
    return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{col}" stroke="#FFFFFF" stroke-width="1.5"/>'
            f'<text x="{cx:.1f}" y="{cy + 4.5:.1f}" text-anchor="middle" font-size="13" font-weight="700" fill="#FFFFFF">−</text>')


def fig_flow(steps, w=980, h=300, note=''):
    """横向流程条，steps=[(主文, 副文)]，副文可用 | 分行。"""
    n = len(steps)
    gap = 34
    cw = (w - 40 - gap * (n - 1)) / n
    out = [f'<svg viewBox="0 0 {w} {h}" class="fig-svg">', _marker('flow-ar', TEAL2)]
    ch = 132
    y = (h - ch) / 2 - (16 if note else 0)
    for i, (main, sub) in enumerate(steps):
        x = 20 + i * (cw + gap)
        out.append(_card(x, y, cw, ch))
        out.append(f'<rect x="{x + 3:.1f}" y="{y + 10:.1f}" width="6" height="{ch - 20}" rx="3" fill="{TEAL2}" opacity="{0.4 + 0.12 * i:.2f}"/>')
        out.append(f'<circle cx="{x + 30:.1f}" cy="{y + 30:.1f}" r="14" fill="{TEAL}"/>')
        out.append(f'<text x="{x + 30:.1f}" y="{y + 35:.1f}" text-anchor="middle" font-size="14" font-weight="800" fill="#fff">{i + 1}</text>')
        fs = _fit_fs(main, cw - 36, 25)
        out.append(f'<text x="{x + cw / 2 + 8:.1f}" y="{y + 62:.1f}" text-anchor="middle" font-size="{fs}" font-weight="700" fill="{INK}">{_esc(main)}</text>')
        lines = []
        for part in str(sub).split('|'):
            lines += _wrap(part, cw - 32, 15)
        for k, line in enumerate(lines[:2]):
            out.append(f'<text x="{x + cw / 2 + 4:.1f}" y="{y + 92 + k * 23:.1f}" text-anchor="middle" font-size="15" fill="{MUT}">{_esc(line)}</text>')
        if i < n - 1:
            out.append(f'<line x1="{x + cw + 5:.1f}" y1="{y + ch / 2:.1f}" x2="{x + cw + gap - 6:.1f}" y2="{y + ch / 2:.1f}" '
                       f'stroke="{TEAL2}" stroke-width="2.8" marker-end="url(#flow-ar)"/>')
    if note:
        out.append(f'<text x="{w / 2}" y="{h - 26}" text-anchor="middle" font-size="{_fit_fs(note, w - 60, 16)}" fill="{FAINT}">{_esc(note)}</text>')
    out.append('</svg>')
    return ''.join(out)


def fig_cycle(nodes, w=760, h=560, cx=380, cy=272, r=185, note=''):
    import math
    n = len(nodes)
    pct = 100 / max(n, 1)  # 每节点高亮占整圈的百分比；类名带 n 防同页多环图样式互覆
    fcyc_style = (
        '<style>'
        f'.fcyc{n}-arc{{stroke-dasharray:2.5 13.5;animation:fcyc{n}-dash var(--dur-flow,1s) linear infinite}}'
        f'@keyframes fcyc{n}-dash{{to{{stroke-dashoffset:-16}}}}'
        f'.fcyc{n}-dot{{transform-box:view-box;will-change:transform;animation:fcyc{n}-spin {n * 2}s linear infinite}}'
        f'@keyframes fcyc{n}-spin{{to{{transform:rotate(360deg)}}}}'
        f'.fcyc{n}-node{{opacity:0;animation:fcyc{n}-node {n * 2}s var(--ease-in-out,ease-in-out) infinite}}'
        f'@keyframes fcyc{n}-node{{0%{{opacity:0}}3%,{max(pct - 3, 4):.1f}%{{opacity:1}}'
        f'{min(pct + 2, 99):.1f}%,100%{{opacity:0}}}}'
        f'.fcyc{n}-badge{{transform-box:fill-box;transform-origin:center;'
        f'animation:fcyc{n}-badge {n * 2}s var(--ease-in-out,ease-in-out) infinite}}'
        f'@keyframes fcyc{n}-badge{{0%,100%{{transform:scale(1)}}'
        f'{min(pct / 2, 12):.1f}%{{transform:scale(1.35)}}'
        f'{min(pct, 24):.1f}%{{transform:scale(1)}}}}'
        f'@media (prefers-reduced-motion:reduce){{[class*="fcyc{n}-"]{{animation:none!important}}}}'
        '</style>')
    out = [f'<svg viewBox="0 0 {w} {h}" class="fig-svg">', fcyc_style, _marker('cycle-ar', TEAL2)]
    # 先画环形箭头（在节点卡片之下），再画节点，避免箭头压字
    for i in range(n):
        a0 = -math.pi / 2 + 2 * math.pi * (i + 0.16) / n
        a1 = -math.pi / 2 + 2 * math.pi * (i + 0.80) / n
        rr = r - 6
        x0, y0 = cx + rr * math.cos(a0), cy + rr * math.sin(a0)
        x1, y1 = cx + rr * math.cos(a1), cy + rr * math.sin(a1)
        out.append(f'<path d="M{x0:.1f} {y0:.1f} A{rr} {rr} 0 0 1 {x1:.1f} {y1:.1f}" fill="none" '
                   f'stroke="{TEAL2}" stroke-width="3" opacity=".8" marker-end="url(#cycle-ar)"/>')
        # 沿环流动的虚线点，指示循环方向
        out.append(f'<path class="fcyc{n}-arc" d="M{x0:.1f} {y0:.1f} A{rr} {rr} 0 0 1 {x1:.1f} {y1:.1f}" '
                   f'fill="none" stroke="{TEAL}" stroke-width="3.6" stroke-linecap="round"/>')
    for i, (main, sub) in enumerate(nodes):
        a = -math.pi / 2 + 2 * math.pi * i / n
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        bw, bh = 168, 88
        out.append(_card(x - bw / 2, y - bh / 2, bw, bh, '#CFE2E8'))
        out.append(f'<circle class="fcyc{n}-badge" style="animation-delay:{i * 2}s" '
                   f'cx="{x - bw / 2 + 22:.1f}" cy="{y - bh / 2 + 22:.1f}" r="12" fill="{TEAL}"/>')
        out.append(f'<text x="{x - bw / 2 + 22:.1f}" y="{y - bh / 2 + 27:.1f}" text-anchor="middle" font-size="13" font-weight="800" fill="#fff">{i + 1}</text>')
        out.append(f'<text x="{x:.1f}" y="{y - 4:.1f}" text-anchor="middle" font-size="{_fit_fs(main, bw - 24, 23)}" font-weight="700" fill="{INK}">{_esc(main)}</text>')
        lines = _wrap(sub, bw - 24, 14.5)
        for k, line in enumerate(lines[:2]):
            out.append(f'<text x="{x:.1f}" y="{y + 24 + k * 20:.1f}" text-anchor="middle" font-size="14.5" fill="{MUT}">{_esc(line)}</text>')
        # 当前节点依次高亮（与旅行点同步，2 秒/节点）
        out.append(f'<rect class="fcyc{n}-node" style="animation-delay:{i * 2}s" x="{x - bw / 2:.1f}" '
                   f'y="{y - bh / 2:.1f}" width="{bw}" height="{bh}" rx="16" fill="none" '
                   f'stroke="{TEAL}" stroke-width="3.2"/>')
    # 沿环旅行的圆点（自顶部节点起顺时针）
    out.append(f'<circle class="fcyc{n}-dot" style="transform-origin:{cx}px {cy}px" '
               f'cx="{cx}" cy="{cy - (r - 6)}" r="7" fill="{TEAL}" stroke="#FFFFFF" stroke-width="2"/>')
    if note:
        lines = _wrap(note, 240, 16)
        for k, line in enumerate(lines[:3]):
            out.append(f'<text x="{cx}" y="{cy + 6 + (k - (len(lines[:3]) - 1) / 2) * 24:.1f}" text-anchor="middle" '
                       f'font-size="16" font-weight="600" fill="{TEAL}">{_esc(line)}</text>')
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
        out.append(_card(x, 10, cw, h - 40, '#DCE8EE', r=18))
        out.append(f'<path d="M{x + 18:.1f} 10 h{cw - 36:.1f} a18 18 0 0 1 18 18 v40 h-{cw:.1f} v-40 a18 18 0 0 1 18 -18 z" fill="{color}" opacity=".12"/>')
        out.append(f'<text x="{x + cw / 2:.1f}" y="54" text-anchor="middle" font-size="{_fit_fs(title, cw - 30, 24)}" font-weight="700" fill="{color}">{_esc(title)}</text>')
        # 要点先折行，再按总行数均布，避免长要点溢出卡片
        wrapped = [_wrap(it, cw - 64, 16.5) for it in items]
        total = sum(len(v) for v in wrapped)
        step = min(108, (h - 168) / max(1, total))
        ty = 108
        for lines in wrapped:
            out.append(f'<circle cx="{x + 28:.1f}" cy="{ty - 6}" r="4.5" fill="{color}"/>')
            for line in lines:
                out.append(f'<text x="{x + 44:.1f}" y="{ty}" font-size="16.5" fill="#1F3A46">{_esc(line)}</text>')
                ty += step
            ty += 8
    out.append('</svg>')
    return ''.join(out)


def fig_bars(items, w=900, h=460, unit='%', title=''):
    """items=[(名称, 百分比, 颜色)]"""
    out = [f'<svg viewBox="0 0 {w} {h}" class="fig-svg">']
    if title:
        out.append(f'<text x="20" y="36" font-size="{_fit_fs(title, w - 40, 20)}" font-weight="700" fill="{INK}">{_esc(title)}</text>')
    maxv = max(i[1] for i in items) or 1
    name_w = min(240, max(120, max(len(str(i[0])) for i in items) * 18 + 24))
    bar_x = 20 + name_w
    bar_w = w - bar_x - 130
    top = 72 if title else 40
    bh = 44
    gap = max(16, min(34, (h - top - 30) / max(1, len(items)) - bh))
    for k, (name, v, color) in enumerate(items):
        y = top + k * (bh + gap)
        bw = (v / maxv) * bar_w
        out.append(f'<text x="20" y="{y + 29}" font-size="{_fit_fs(name, name_w - 14, 17)}" fill="#1F3A46">{_esc(name)}</text>')
        out.append(f'<rect x="{bar_x}" y="{y}" width="{bar_w}" height="{bh}" rx="10" fill="#EEF5F8"/>')
        out.append(f'<rect x="{bar_x}" y="{y}" width="{bw:.1f}" height="{bh}" rx="10" fill="{color}" opacity=".85"/>')
        out.append(f'<rect x="{bar_x + 5}" y="{y + 5}" width="{max(bw - 10, 0):.1f}" height="11" rx="5.5" fill="#FFFFFF" opacity=".32"/>')
        out.append(f'<text x="{bar_x + bw + 14:.1f}" y="{y + 30}" font-size="18" font-weight="700" fill="{color}">{v}{unit}</text>')
    out.append('</svg>')
    return ''.join(out)


def fig_mind(center, branches, w=1340, h=360):
    """中心概念 + 左右分支的知识网络。branches=[(标题, 说明, 颜色)]"""
    n = len(branches)
    cx, cy = w / 2, h / 2
    out = [f'<svg viewBox="0 0 {w} {h}" class="fig-svg">',
           '<defs><linearGradient id="mind-c" x1="0" y1="0" x2="1" y2="1">'
           f'<stop offset="0%" stop-color="{TEAL2}"/><stop offset="100%" stop-color="{TEAL}"/></linearGradient></defs>']
    left = [b for i, b in enumerate(branches) if i % 2 == 0]
    right = [b for i, b in enumerate(branches) if i % 2 == 1]
    out.append(f'<rect x="{cx - 116}" y="{cy - 42}" width="232" height="92" rx="18" fill="#122A36" opacity=".10"/>')
    out.append(f'<rect x="{cx - 116}" y="{cy - 46}" width="232" height="92" rx="18" fill="url(#mind-c)"/>')
    clines = _wrap(center, 204, 24)
    for k, line in enumerate(clines[:2]):
        out.append(f'<text x="{cx}" y="{cy + 8 + (k - (len(clines[:2]) - 1) / 2) * 30:.1f}" text-anchor="middle" '
                   f'font-size="{_fit_fs(line, 204, 24)}" font-weight="700" fill="#fff">{_esc(line)}</text>')

    def col(items, side):
        if not items:
            return
        spacing = min(92, (h - 84) / max(1, len(items) - 1)) if len(items) > 1 else 0
        wbox, hbox = 330, 70
        bx = cx + 196 if side > 0 else cx - 196 - wbox
        for k, (t, d, c) in enumerate(items):
            y = cy + (k - (len(items) - 1) / 2) * spacing
            x_edge = bx if side > 0 else bx + wbox
            x_c = cx + 116 if side > 0 else cx - 116
            mx = (x_c + x_edge) / 2
            out.append(f'<path d="M{x_c} {cy} C {mx} {cy}, {mx} {y}, {x_edge} {y}" fill="none" stroke="{c}" stroke-width="2.2" opacity=".55"/>')
            out.append(_card(bx, y - hbox / 2, wbox, hbox, '#DCE8EE', r=12))
            out.append(f'<rect x="{bx + 3}" y="{y - hbox / 2 + 9}" width="6" height="{hbox - 18}" rx="3" fill="{c}"/>')
            out.append(f'<text x="{bx + 22}" y="{y - 5}" font-size="{_fit_fs(t, wbox - 40, 17)}" font-weight="700" fill="{INK}">{_esc(t)}</text>')
            dlines = _wrap(d, wbox - 40, 14)
            out.append(f'<text x="{bx + 22}" y="{y + 20}" font-size="14" fill="{MUT}">{_esc(dlines[0] if dlines else "")}</text>')
    col(left, -1)
    col(right, 1)
    out.append('</svg>')
    return ''.join(out)


def fig_wrap(inner, w=900, h=520):
    return f'<svg viewBox="0 0 {w} {h}" class="fig-svg">{inner}</svg>'


def fig_atom(w=760, h=520):
    """氧原子结构示意：8 质子 + 8 中子，核外电子 2,6 分层（未按真实比例）。"""
    import math
    cx, cy = 330, 258
    s = ['<style>'
         '.atom-orb1{transform-box:view-box;transform-origin:330px 258px;will-change:transform;animation:atom-spin 6s linear infinite}'
         '.atom-orb2{transform-box:view-box;transform-origin:330px 258px;will-change:transform;animation:atom-spin 11s linear infinite}'
         '@keyframes atom-spin{to{transform:rotate(360deg)}}'
         '@media (prefers-reduced-motion:reduce){[class*="atom-"]{animation:none!important}}'
         '</style>',
         '<defs>' + _ball_grad('atom-p', '#F6C9BC', '#E08A72', RED)
         + _ball_grad('atom-n', '#EDEFF1', '#B9C2C9', '#7E8A92')
         + _ball_grad('atom-cloud', '#EAF1FA', '#C4D9EE', '#8FB4D8') + '</defs>']
    s.append(f'<circle cx="{cx}" cy="{cy}" r="212" fill="url(#atom-cloud)" opacity=".30"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="212" fill="none" stroke="{LINE}" stroke-width="1.6"/>')
    for rr in (104, 178):
        s.append(f'<circle cx="{cx}" cy="{cy}" r="{rr}" fill="none" stroke="{TEAL2}" stroke-width="1.6" stroke-dasharray="6 7" opacity=".75"/>')
    # 原子核：质子与中子交错堆积
    nucleus = []
    for row, count in enumerate([4, 5, 4, 3]):
        for k in range(count):
            nucleus.append(((k - (count - 1) / 2) * 27, (row - 1.5) * 25))
    for i, (dx, dy) in enumerate(nucleus[:16]):
        is_p = i % 2 == 0
        s.append(f'<circle cx="{cx + dx:.0f}" cy="{cy + dy:.0f}" r="14.5" fill="url(#atom-{"p" if is_p else "n"})" '
                 f'stroke="{RED if is_p else "#7E8A92"}" stroke-width="1.2"/>')
        if is_p:
            s.append(f'<text x="{cx + dx:.0f}" y="{cy + dy + 5:.0f}" text-anchor="middle" font-size="13" font-weight="800" fill="#fff">+</text>')
    inner = ''.join(_electron(cx + 104 * math.cos(math.radians(50 + k * 180)),
                              cy + 104 * math.sin(math.radians(50 + k * 180)), 10, BLUE)
                    for k in range(2))
    outer = ''.join(_electron(cx + 178 * math.cos(math.radians(k * 60 + 18)),
                              cy + 178 * math.sin(math.radians(k * 60 + 18)), 10, BLUE)
                    for k in range(6))
    s.append(f'<g class="atom-orb1">{inner}</g><g class="atom-orb2">{outer}</g>')
    # 引线标注（全部落在画布内）
    def leader(x1, y1, x2, y2, col=GRAY if False else '#8FA3AD'):
        return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="1.3"/>'
                f'<circle cx="{x1}" cy="{y1}" r="3.2" fill="{col}"/>')
    s.append(leader(cx + 42, cy - 38, 548, 92, RED))
    s.append(f'<text x="556" y="88" font-size="15" font-weight="700" fill="{RED}">质子 ×8（正电）</text>')
    s.append(leader(cx + 30, cy + 44, 548, 140, '#7E8A92'))
    s.append(f'<text x="556" y="136" font-size="15" font-weight="700" fill="#5A6E78">中子 ×8（不带电）</text>')
    s.append(f'<text x="556" y="164" font-size="13.5" fill="{FAINT}">质子与中子构成原子核</text>')
    s.append(leader(cx + 150, cy + 96, 548, 392, BLUE))
    s.append(f'<text x="556" y="388" font-size="15" font-weight="700" fill="{BLUE}">核外电子 ×8（负电）</text>')
    s.append(f'<text x="556" y="416" font-size="13.5" fill="{FAINT}">分两层排布：2, 6</text>')
    s.append(f'<text x="556" y="444" font-size="13.5" fill="{FAINT}">质子数 = 电子数</text>')
    s.append(f'<text x="556" y="468" font-size="13.5" fill="{FAINT}">原子不显电性</text>')
    s.append(f'<text x="{cx}" y="500" text-anchor="middle" font-size="15" font-weight="700" fill="{INK}">氧原子（示意，未按真实比例：原子核实际极小）</text>')
    return fig_wrap(''.join(s), w, h)


def fig_diffusion(w=900, h=470):
    """扩散：左右两种气体抽去隔板后均匀混合，微粒数守恒。"""
    import math
    s = ['<style>'
         '.diff-jit{animation:diff-jit 2.6s var(--ease-in-out,ease-in-out) infinite alternate}'
         '.diff-mix-a{animation:diff-mix-a 5s var(--ease-in-out,ease-in-out) infinite alternate}'
         '.diff-mix-b{animation:diff-mix-b 6s var(--ease-in-out,ease-in-out) infinite alternate}'
         '.diff-mix-c{animation:diff-mix-c 5.5s var(--ease-in-out,ease-in-out) infinite alternate}'
         '.diff-mix-d{animation:diff-mix-d 6.5s var(--ease-in-out,ease-in-out) infinite alternate}'
         '.diff-flow{stroke-dasharray:7 6;animation:diff-flow var(--dur-flow,1s) linear infinite}'
         '.diff-trail{animation:diff-trail 2.4s var(--ease-in-out,ease-in-out) infinite alternate}'
         '@keyframes diff-jit{from{transform:translate(-3px,2px)}to{transform:translate(3px,-3px)}}'
         '@keyframes diff-mix-a{from{transform:translate(-13px,7px)}to{transform:translate(6px,-9px)}}'
         '@keyframes diff-mix-b{from{transform:translate(6px,-11px)}to{transform:translate(-14px,10px)}}'
         '@keyframes diff-mix-c{from{transform:translate(-10px,-13px)}to{transform:translate(6px,12px)}}'
         '@keyframes diff-mix-d{from{transform:translate(6px,9px)}to{transform:translate(-14px,-11px)}}'
         '@keyframes diff-flow{to{stroke-dashoffset:-13}}'
         '@keyframes diff-trail{from{opacity:.2}to{opacity:.75}}'
         '@media (prefers-reduced-motion:reduce){[class*="diff-"]{animation:none!important}}'
         '</style>', _marker('diff-ar', TEAL2),
         '<defs>' + _ball_grad('diff-a', '#F8D9AE', '#EEA15C', AMBER)
         + _ball_grad('diff-b', '#BFE6EC', '#5FB3C2', TEAL) + '</defs>']
    boxes = [(36, '混合前：隔板分隔'), (492, '混合后：均匀混合')]
    for x, label in boxes:
        s.append(_card(x, 64, 372, 308, '#CFE2E8', r=14))
        s.append(f'<text x="{x + 4}" y="46" font-size="16" font-weight="700" fill="{MUT}">{label}</text>')

    def scatter(x0, y0, x1, y1, seed, count):
        # 确定性伪随机 + 网格抖动，避免微粒重叠
        pts, cols = [], 4
        rows = math.ceil(count / cols)
        for i in range(count):
            gx = x0 + (i % cols + 0.5) * (x1 - x0) / cols
            gy = y0 + (i // cols + 0.5) * (y1 - y0) / rows
            jx = math.sin(seed * 12.9898 + i * 78.233) * 6
            jy = math.cos(seed * 26.651 + i * 41.317) * 8
            pts.append((gx + jx, gy + jy))
        return pts

    # 左箱：左半橙、右半青，中间隔板
    for i, (x, y) in enumerate(scatter(62, 92, 196, 344, 3, 16)):
        s.append(f'<g class="diff-jit" style="animation-delay:{-i * .37:.2f}s">'
                 f'<circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="url(#diff-a)" stroke="{AMBER}" stroke-width="1.3"/></g>')
    for i, (x, y) in enumerate(scatter(248, 92, 382, 344, 7, 16)):
        s.append(f'<g class="diff-jit" style="animation-delay:{-i * .43:.2f}s">'
                 f'<circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="url(#diff-b)" stroke="{TEAL}" stroke-width="1.3"/></g>')
    s.append(f'<rect x="218" y="64" width="8" height="308" fill="#8FA9B5"/>')
    s.append(f'<rect x="212" y="52" width="20" height="16" rx="4" fill="#6E8A96"/>')
    s.append(f'<text x="238" y="46" font-size="14" font-weight="700" fill="{FAINT}">↑ 抽去隔板</text>')
    s.append(f'<line class="diff-flow" x1="424" y1="218" x2="474" y2="218" stroke="{TEAL2}" stroke-width="3" marker-end="url(#diff-ar)"/>')
    # 右箱：统一网格交错排布两种微粒（各 16 个，与混合前守恒），带运动轨迹
    for i in range(32):
        col_i, row_i = i % 8, i // 8
        x = 528 + (col_i + 0.5) * 42 + math.sin(i * 39.7) * 7
        y = 96 + (row_i + 0.5) * 64 + math.cos(i * 27.3) * 10
        is_a = (col_i + row_i * 3) % 2 == 0
        mix = 'abcd'[i % 4]
        if is_a:
            a = i * 2.4
            s.append(f'<path class="diff-trail" style="animation-delay:{-i * .29:.2f}s" d="M{x - 19 * math.cos(a):.1f} {y - 19 * math.sin(a):.1f} q {9 * math.sin(a):.1f} {-9 * math.cos(a):.1f} {19 * math.cos(a):.1f} {19 * math.sin(a):.1f}" '
                     f'fill="none" stroke="{AMBER}" stroke-width="1.6" opacity=".55"/>')
            s.append(f'<g class="diff-mix-{mix}" style="animation-delay:{-i * .53:.2f}s">'
                     f'<circle cx="{x:.1f}" cy="{y:.1f}" r="12" fill="url(#diff-a)" stroke="{AMBER}" stroke-width="1.3"/></g>')
        else:
            s.append(f'<g class="diff-mix-{mix}" style="animation-delay:{-i * .61:.2f}s">'
                     f'<circle cx="{x:.1f}" cy="{y:.1f}" r="12" fill="url(#diff-b)" stroke="{TEAL}" stroke-width="1.3"/></g>')
    s.append(f'<circle cx="60" cy="410" r="9" fill="url(#diff-a)" stroke="{AMBER}"/>')
    s.append(f'<text x="78" y="415" font-size="14" fill="{MUT}">气体甲微粒</text>')
    s.append(f'<circle cx="196" cy="410" r="9" fill="url(#diff-b)" stroke="{TEAL}"/>')
    s.append(f'<text x="214" y="415" font-size="14" fill="{MUT}">气体乙微粒</text>')
    s.append(f'<text x="678" y="415" text-anchor="middle" font-size="14" fill="{FAINT}">微粒不停做无规则运动，彼此进入对方</text>')
    s.append(f'<text x="450" y="452" text-anchor="middle" font-size="14.5" fill="{TEAL}">扩散：不同物质的微粒自发地彼此进入对方的现象</text>')
    return fig_wrap(''.join(s), w, h)


def fig_formula(w=820, h=470):
    """化学式 H2O：符号读法 + 水分子真实弯曲结构（键角约 104.5°）。"""
    import math
    s = ['<defs>' + _ball_grad('fm-o', '#F6C9BC', '#E08A72', RED)
         + _ball_grad('fm-h', '#FFFFFF', '#DCE6EC', '#9FB6C0') + '</defs>']
    s.append(f'<text x="268" y="142" text-anchor="middle" font-size="104" font-weight="800" fill="{INK}">'
             f'H<tspan font-size="58" dy="30">2</tspan><tspan font-size="104" dy="-30">O</tspan></text>')
    s.append(f'<path d="M264 188 C232 242 140 236 128 288" fill="none" stroke="{TEAL2}" stroke-width="1.6" stroke-dasharray="5 5"/>')
    s.append(f'<path d="M356 104 C404 170 420 226 412 288" fill="none" stroke="{AMBER}" stroke-width="1.6" stroke-dasharray="5 5"/>')
    s.append(f'<circle cx="264" cy="186" r="4.5" fill="{TEAL2}"/><circle cx="356" cy="100" r="4.5" fill="{AMBER}"/>')
    s.append(f'<text x="128" y="322" text-anchor="middle" font-size="18" font-weight="700" fill="{TEAL}">下标 2：2 个氢原子</text>')
    s.append(f'<text x="128" y="350" text-anchor="middle" font-size="14" fill="{FAINT}">H 的相对原子质量 1</text>')
    s.append(f'<text x="412" y="322" text-anchor="middle" font-size="18" font-weight="700" fill="{AMBER}">1 个氧原子</text>')
    s.append(f'<text x="412" y="350" text-anchor="middle" font-size="14" fill="{FAINT}">O 的相对原子质量 16</text>')
    s.append(f'<rect x="92" y="384" width="356" height="54" rx="13" fill="{TEAL}" opacity=".09"/>')
    s.append(f'<text x="270" y="419" text-anchor="middle" font-size="19" font-weight="700" fill="{TEAL}">相对分子质量 = 1×2 + 16 = 18</text>')
    # 右：水分子球棍模型（弯曲形，键角 104.5°）
    s.append(_card(496, 36, 292, 402, '#CFE2E8', '#FBFDFE', r=16))
    s.append(f'<text x="642" y="74" text-anchor="middle" font-size="16" font-weight="700" fill="{INK}">一个水分子</text>')
    ox, oy = 642, 196
    half = math.radians(104.5 / 2)
    bond = 104
    hs = [(ox - bond * math.sin(half), oy + bond * math.cos(half)),
          (ox + bond * math.sin(half), oy + bond * math.cos(half))]
    for hx, hy in hs:
        s.append(f'<line x1="{ox}" y1="{oy}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="#8FA9B5" stroke-width="11" stroke-linecap="round"/>')
        s.append(f'<line x1="{ox}" y1="{oy}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="#FFFFFF" stroke-width="3.4" stroke-linecap="round" opacity=".55"/>')
    s.append(f'<path d="M {ox - 44 * math.sin(half):.1f} {oy + 44 * math.cos(half):.1f} A 44 44 0 0 0 {ox + 44 * math.sin(half):.1f} {oy + 44 * math.cos(half):.1f}" '
             f'fill="none" stroke="{AMBER}" stroke-width="1.8" stroke-dasharray="4 4"/>')
    s.append(f'<text x="{ox}" y="{oy + 66}" text-anchor="middle" font-size="13.5" fill="{AMBER}" font-weight="700">键角约 104.5°</text>')
    s.append(f'<circle cx="{ox}" cy="{oy}" r="44" fill="url(#fm-o)" stroke="{RED}" stroke-width="1.6"/>')
    s.append(f'<ellipse cx="{ox - 15}" cy="{oy - 17}" rx="13" ry="8" fill="#FFFFFF" opacity=".55" transform="rotate(-28 {ox - 15} {oy - 17})"/>')
    s.append(f'<text x="{ox}" y="{oy + 8}" text-anchor="middle" font-size="24" font-weight="800" fill="#fff">O</text>')
    for hx, hy in hs:
        s.append(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="27" fill="url(#fm-h)" stroke="#8FA9B5" stroke-width="1.6"/>')
        s.append(f'<ellipse cx="{hx - 9:.1f}" cy="{hy - 11:.1f}" rx="8" ry="5" fill="#FFFFFF" opacity=".8" transform="rotate(-28 {hx - 9:.1f} {hy - 11:.1f})"/>')
        s.append(f'<text x="{hx:.1f}" y="{hy + 7:.1f}" text-anchor="middle" font-size="19" font-weight="800" fill="{MUT}">H</text>')
    s.append(f'<text x="642" y="352" text-anchor="middle" font-size="14.5" fill="{MUT}">氧原子与 2 个氢原子结合</text>')
    s.append(f'<text x="642" y="378" text-anchor="middle" font-size="14.5" fill="{MUT}">氢、氧原子个数比 2∶1</text>')
    s.append(f'<text x="642" y="412" text-anchor="middle" font-size="13.5" fill="{FAINT}">球棍模型（弯曲形，非直线）</text>')
    return fig_wrap(''.join(s), w, h)


def fig_soil(w=900, h=470):
    """土壤体积组成：环形图 + 颗粒空隙放大示意。"""
    import math
    cx, cy, r = 222, 232, 158
    parts = [('矿物质', 45, '#8C7A5B'), ('有机质', 5, '#5E7C36'), ('水', 25, BLUE), ('空气', 25, '#A9C6D8')]
    s = []
    a0 = -90
    for name, v, color in parts:
        a1 = a0 + v * 3.6
        x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
        x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
        large = 1 if v * 3.6 > 180 else 0
        s.append(f'<path d="M{cx} {cy} L{x0:.1f} {y0:.1f} A{r} {r} 0 {large} 1 {x1:.1f} {y1:.1f} z" fill="{color}" opacity=".92" stroke="#FFFFFF" stroke-width="2.5"/>')
        mid = math.radians((a0 + a1) / 2)
        if v >= 40:  # 大扇区标注在扇区内，避免与右侧卡片相撞
            lx2 = cx + (r * 0.76) * math.cos(mid)
            ly2 = cy + (r * 0.76) * math.sin(mid)
            s.append(f'<text x="{lx2:.1f}" y="{ly2 - 2:.1f}" text-anchor="middle" font-size="16" font-weight="700" fill="#FFFFFF">{name}</text>')
            s.append(f'<text x="{lx2:.1f}" y="{ly2 + 22:.1f}" text-anchor="middle" font-size="16" font-weight="700" fill="#FFFFFF">{v}%</text>')
        else:
            lx, ly = cx + (r + 24) * math.cos(mid), cy + (r + 24) * math.sin(mid)
            anchor = 'start' if math.cos(mid) > 0.25 else ('end' if math.cos(mid) < -0.25 else 'middle')
            s.append(f'<line x1="{cx + r * math.cos(mid):.1f}" y1="{cy + r * math.sin(mid):.1f}" x2="{lx:.1f}" y2="{ly:.1f}" stroke="{color}" stroke-width="1.6"/>')
            s.append(f'<text x="{lx + (6 if anchor == "start" else -6 if anchor == "end" else 0):.1f}" y="{ly + 6:.1f}" text-anchor="{anchor}" '
                     f'font-size="16" font-weight="700" fill="{color}">{name} {v}%</text>')
        a0 = a1
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{r * 0.46:.0f}" fill="#FFF" stroke="{LINE}"/>')
    s.append(f'<text x="{cx}" y="{cy - 4}" text-anchor="middle" font-size="19" font-weight="800" fill="{INK}">土壤</text>')
    s.append(f'<text x="{cx}" y="{cy + 24}" text-anchor="middle" font-size="14" fill="{FAINT}">体积占比（典型值）</text>')
    # 右：颗粒与空隙放大图
    s.append(_card(500, 56, 368, 300, '#CFE2E8', '#FBFDFE', r=16))
    s.append(f'<text x="684" y="92" text-anchor="middle" font-size="16" font-weight="700" fill="{INK}">放大看：颗粒与空隙</text>')
    grains = [(566, 160, 34, '#B49B72'), (640, 142, 27, '#8C7A5B'), (716, 158, 36, '#C2AB84'),
              (798, 146, 26, '#9A8560'), (596, 238, 30, '#A68F66'), (684, 232, 38, '#8C7A5B'),
              (782, 240, 32, '#B49B72'), (640, 304, 26, '#9A8560'), (740, 306, 28, '#A68F66')]
    for gi, (gx, gy, gr, col) in enumerate(grains):
        rot = (gi * 37) % 70 - 35
        s.append(f'<ellipse cx="{gx}" cy="{gy}" rx="{gr}" ry="{gr * 0.76:.0f}" fill="{col}" stroke="#6E5B3E" stroke-width="1.2" '
                 f'opacity=".95" transform="rotate({rot} {gx} {gy})"/>')
        s.append(f'<ellipse cx="{gx - gr * .32:.0f}" cy="{gy - gr * .34:.0f}" rx="{gr * .36:.0f}" ry="{gr * .17:.0f}" fill="#FFFFFF" opacity=".38" transform="rotate({rot - 18} {gx - gr * .32:.0f} {gy - gr * .34:.0f})"/>')
        s.append(f'<circle cx="{gx + gr * .3:.0f}" cy="{gy + gr * .22:.0f}" r="2.6" fill="#6E5B3E" opacity=".55"/>')
    # 空隙中的水膜与气泡、根毛
    for wx, wy in [(612, 196), (752, 200), (664, 278)]:
        s.append(f'<path d="M {wx} {wy - 16} q 13 17 13 26 a 13 12 0 1 1 -26 0 q 0 -9 13 -26 Z" fill="{BLUE}" opacity=".75"/>')
    for ax, ay in [(684, 182), (812, 206), (576, 292)]:
        s.append(f'<circle cx="{ax}" cy="{ay}" r="11" fill="#EAF4FA" stroke="#A9C6D8" stroke-width="1.6"/>')
        s.append(f'<circle cx="{ax - 3.5}" cy="{ay - 3.5}" r="3" fill="#FFFFFF"/>')
    for ox_, oy_ in [(604, 128), (764, 122), (560, 282), (824, 292)]:
        s.append(f'<path d="M {ox_} {oy_} q 12 -7 22 2 q -8 9 -22 6 q -7 -3 0 -8 Z" fill="#5E7C36" opacity=".85"/>')
    s.append(f'<path d="M 684 104 q -3 38 -18 64 M 684 104 q 7 34 22 58 M 684 104 q 0 30 -5 50" fill="none" stroke="#7A9A4E" stroke-width="2.6" stroke-linecap="round"/>')
    s.append(f'<text x="684" y="392" text-anchor="middle" font-size="14" fill="{MUT}">矿物质与有机质构成颗粒，水和空气在空隙中</text>')
    s.append(f'<text x="684" y="418" text-anchor="middle" font-size="14" fill="{FAINT}">根毛伸入空隙，吸收水分和无机盐、进行呼吸</text>')
    s.append(f'<text x="222" y="452" text-anchor="middle" font-size="14" fill="{FAINT}">不同土壤比例差异较大，图中为常见典型值</text>')
    return fig_wrap(''.join(s), w, h)


def fig_tree(w=980, h=470):
    """物质分类树：物质 → 纯净物 / 混合物 → 单质 / 化合物（附微粒示意）。"""
    s = []

    def box(x, y, bw, bh, title, sub, color, fill, fs=22):
        s.append(_card(x, y, bw, bh, color, fill, r=14))
        s.append(f'<text x="{x + bw / 2}" y="{y + 38}" text-anchor="middle" font-size="{fs}" font-weight="700" fill="{color}">{title}</text>')
        if sub:
            s.append(f'<text x="{x + bw / 2}" y="{y + 62}" text-anchor="middle" font-size="14" fill="{MUT}">{sub}</text>')

    def link(x1, y1, x2, y2):
        s.append(f'<path d="M{x1} {y1} V{(y1 + y2) / 2:.0f} H{x2} V{y2}" fill="none" stroke="#B9D2DC" stroke-width="2.2"/>')

    def dots(cx, cy, units):
        # 微粒单元示意：每组相切圆是一个微粒；同色=同种原子
        cols = {'a': TEAL2, 'b': AMBER, 'c': BLUE}
        for k, unit in enumerate(units):
            ux = cx + (k % 3 - 1) * 62
            uy = cy + (k // 3 - 0.5) * 34
            for j, kind in enumerate(unit):
                s.append(f'<circle cx="{ux + (j - (len(unit) - 1) / 2) * 19:.0f}" cy="{uy:.0f}" r="10.5" fill="{cols[kind]}" opacity=".9" stroke="#FFFFFF" stroke-width="1.4"/>')

    box(390, 8, 200, 64, '物质', '', TEAL, '#EAF5F7', 24)
    link(490, 72, 300, 104)
    link(490, 72, 680, 104)
    box(170, 104, 260, 72, '纯净物', '只含一种物质', '#1F7A5C', '#EAF6F0', 21)
    box(550, 104, 260, 72, '混合物', '含两种或以上物质', '#8A5A3B', '#F8F1EA', 21)
    link(300, 176, 165, 212)
    link(300, 176, 435, 212)
    link(680, 176, 715, 212)
    box(45, 212, 240, 72, '单质', '只含一种元素', AMBER, '#FBF2E4', 21)
    box(315, 212, 240, 72, '化合物', '含两种或以上元素', BLUE, '#EDF3FA', 21)
    box(595, 212, 240, 72, '空气、海水、合金', '由多种物质混合而成', '#8A5A3B', '#FBF7F2', 17)
    dots(165, 322, ['aa'] * 6)
    dots(435, 322, ['ab'] * 6)
    dots(715, 322, ['aa', 'ab', 'c', 'ab', 'aa', 'bc'])
    s.append(f'<text x="118" y="372" font-size="16" fill="#1F3A46">O</text>')
    s.append(f'<text x="131" y="376" font-size="13" fill="#1F3A46">2</text>')
    s.append(f'<text x="141" y="372" font-size="16" fill="#1F3A46">、Fe、He</text>')
    s.append(f'<text x="352" y="372" font-size="16" fill="#1F3A46">H</text>')
    s.append(f'<text x="364" y="376" font-size="13" fill="#1F3A46">2</text>')
    s.append(f'<text x="374" y="372" font-size="16" fill="#1F3A46">O、NaCl、CO</text>')
    s.append(f'<text x="480" y="376" font-size="13" fill="#1F3A46">2</text>')
    s.append(f'<text x="715" y="372" text-anchor="middle" font-size="16" fill="#1F3A46">各成分保持原有性质</text>')
    s.append(f'<text x="490" y="420" text-anchor="middle" font-size="15.5" fill="{FAINT}">先看是否只含一种物质，再看纯净物中是否只含一种元素。</text>')
    s.append(f'<text x="490" y="448" text-anchor="middle" font-size="15.5" fill="{FAINT}">元素＝质子数（核电荷数）相同的一类原子的总称。</text>')
    return fig_wrap(''.join(s), w, h)


def fig_states(w=960, h=552):
    """三态六变：左列微粒排列示意，中列吸热、右列放热。"""
    import math
    rows = [('固', '液', '熔化', '凝固', '晶体熔化时温度不变（熔点）'),
            ('液', '气', '汽化', '液化', '汽化有蒸发和沸腾两种方式'),
            ('固', '气', '升华', '凝华', '如干冰升华、霜的形成（凝华）')]
    s = [f'<svg viewBox="0 0 {w} {h}" class="fig-svg">', _marker('states-ar', TEAL2), _marker('states-ar-red', RED), _marker('states-ar-blue', BLUE),
         '<style>'
         '.states-solid{animation:states-solid .9s var(--ease-in-out,ease-in-out) infinite alternate}'
         '.states-liquid{animation:states-liquid 2.8s var(--ease-in-out,ease-in-out) infinite alternate}'
         '.states-gas{animation:states-gas 1.7s var(--ease-in-out,ease-in-out) infinite alternate}'
         '.states-flow{stroke-dasharray:7 6;animation:states-flow var(--dur-flow,.9s) linear infinite}'
         '.states-flow-r{stroke-dasharray:7 6;animation:states-flow-r var(--dur-flow,.9s) linear infinite}'
         '@keyframes states-solid{from{transform:translate(-1.6px,1px)}to{transform:translate(1.6px,-1.2px)}}'
         '@keyframes states-liquid{from{transform:translate(-5px,2.5px)}to{transform:translate(5px,-3px)}}'
         '@keyframes states-gas{from{transform:translate(-11px,6px)}to{transform:translate(12px,-7px)}}'
         '@keyframes states-flow{to{stroke-dashoffset:-13}}'
         '@keyframes states-flow-r{to{stroke-dashoffset:13}}'
         '@media (prefers-reduced-motion:reduce){[class*="states-"]{animation:none!important}}'
         '</style>']

    def particles(cx, cy, state):
        o = []
        if state == '固':      # 排列规则、间距小、原地振动
            for r_ in range(3):
                for c_ in range(4):
                    x, y = cx - 33 + c_ * 22, cy - 22 + r_ * 22
                    o.append(f'<g class="states-solid" style="animation-delay:{-(r_ * 4 + c_) * .13:.2f}s">'
                             f'<circle cx="{x}" cy="{y}" r="8.5" fill="{BLUE}" opacity=".88"/></g>')
                    o.append(f'<path d="M{x - 11} {y} h4 M{x + 7} {y} h4" stroke="{BLUE}" stroke-width="1.6" opacity=".6"/>')
        elif state == '液':    # 间距小、排列无序、可滑动
            pts = [(-34, -18), (-10, -26), (16, -16), (36, -24), (-24, 2), (2, -4),
                   (28, 4), (-36, 22), (-8, 20), (18, 24), (38, 18)]
            for i, (dx, dy) in enumerate(pts):
                o.append(f'<g class="states-liquid" style="animation-delay:{-i * .31:.2f}s">'
                         f'<circle cx="{cx + dx}" cy="{cy + dy}" r="8.5" fill="{TEAL2}" opacity=".88"/></g>')
        else:                  # 间距大、自由运动
            pts = [(-40, -26), (6, -32), (42, -18), (-18, 6), (30, 14), (-42, 28), (12, 32)]
            for i, (dx, dy) in enumerate(pts):
                a = i * 2.1
                o.append(f'<line x1="{cx + dx - 16 * math.cos(a):.1f}" y1="{cy + dy - 16 * math.sin(a):.1f}" '
                         f'x2="{cx + dx - 8 * math.cos(a):.1f}" y2="{cy + dy - 8 * math.sin(a):.1f}" stroke="{AMBER}" stroke-width="2" opacity=".7"/>')
                o.append(f'<g class="states-gas" style="animation-delay:{-i * .23:.2f}s">'
                         f'<circle cx="{cx + dx}" cy="{cy + dy}" r="8" fill="{AMBER}" opacity=".9"/></g>')
        return ''.join(o)

    c0, c1, c2 = 14, 330, 648
    wd = [300, 302, 298]
    s.append(f'<text x="{c0 + 8}" y="40" font-size="15" fill="{MUT}">同种物质的两种状态（微粒排列）</text>')
    s.append(f'<text x="{c1 + 16}" y="40" font-size="16" font-weight="700" fill="{RED}">吸热变化</text>')
    s.append(f'<text x="{c2 + 16}" y="40" font-size="16" font-weight="700" fill="{BLUE}">放热变化</text>')
    y = 58
    for st_a, st_b, h1, h2, note in rows:
        s.append(_card(c0, y, wd[0], 132, '#DCE8EC', '#F7FAFB'))
        s.append(particles(c0 + 72, y + 62, st_a))
        s.append(f'<text x="{c0 + 72}" y="{y + 118}" text-anchor="middle" font-size="15" font-weight="700" fill="{INK}">{st_a}态</text>')
        s.append(f'<line class="states-flow" x1="{c0 + 128}" y1="{y + 62}" x2="{c0 + 168}" y2="{y + 62}" stroke="{TEAL2}" stroke-width="2.6" marker-end="url(#states-ar)"/>')
        s.append(particles(c0 + 228, y + 62, st_b))
        s.append(f'<text x="{c0 + 228}" y="{y + 118}" text-anchor="middle" font-size="15" font-weight="700" fill="{INK}">{st_b}态</text>')
        s.append(_card(c1, y, wd[1], 132, '#EBC9C1', '#FDF3F1'))
        s.append(f'<text x="{c1 + 26}" y="{y + 52}" font-size="27" font-weight="800" fill="{RED}">{h1}</text>')
        s.append(f'<text x="{c1 + 26}" y="{y + 88}" font-size="18" fill="#8C5A50">{st_a} → {st_b}　吸热</text>')
        s.append(f'<text x="{c1 + 26}" y="{y + 116}" font-size="13.5" fill="{FAINT}">{note}</text>')
        s.append(f'<line class="states-flow" x1="{c1 + 196}" y1="{y + 40}" x2="{c1 + 272}" y2="{y + 40}" '
                 f'stroke="{RED}" stroke-width="3" marker-end="url(#states-ar-red)"/>')
        s.append(_card(c2, y, wd[2], 132, '#C6D8E8', '#F1F6FB'))
        s.append(f'<text x="{c2 + 26}" y="{y + 52}" font-size="27" font-weight="800" fill="{BLUE}">{h2}</text>')
        s.append(f'<text x="{c2 + 26}" y="{y + 88}" font-size="18" fill="#4A6478">{st_b} → {st_a}　放热</text>')
        s.append(f'<text x="{c2 + 26}" y="{y + 116}" font-size="13.5" fill="{FAINT}">与{h1}互为逆过程</text>')
        s.append(f'<line class="states-flow-r" x1="{c2 + 272}" y1="{y + 40}" x2="{c2 + 196}" y2="{y + 40}" '
                 f'stroke="{BLUE}" stroke-width="3" marker-end="url(#states-ar-blue)"/>')
        y += 148
    s.append(f'<text x="{w / 2}" y="{y + 26}" text-anchor="middle" font-size="15" fill="{MUT}">'
             '物态变化中微粒本身不变，改变的是微粒的间距与排列；吸热向“更活”的状态变，放热反之。</text>')
    s.append('</svg>')
    return ''.join(s)


def fig_process(w=900, h=430):
    steps = [('明确需求', '要解决什么问题'), ('设计方案', '画图、选材料'), ('动手制作', '按图加工、装配'),
             ('测试评价', '是否达到要求'), ('改进优化', '迭代再制造')]
    s = [_marker('process-ar', TEAL2), _marker('process-ar2', AMBER)]
    n = len(steps)
    bw, bh, gap = 152, 104, 22
    x0 = (w - (n * bw + (n - 1) * gap)) / 2
    y = 96
    for i, (t, d) in enumerate(steps):
        x = x0 + i * (bw + gap)
        s.append(_card(x, y, bw, bh, '#CFE2E8'))
        s.append(f'<circle cx="{x + 26}" cy="{y + 28}" r="13" fill="{TEAL}"/>')
        s.append(f'<text x="{x + 26}" y="{y + 33}" text-anchor="middle" font-size="13" font-weight="800" fill="#fff">{i + 1}</text>')
        s.append(f'<text x="{x + bw / 2}" y="{y + 62}" text-anchor="middle" font-size="20" font-weight="700" fill="{INK}">{t}</text>')
        s.append(f'<text x="{x + bw / 2}" y="{y + 88}" text-anchor="middle" font-size="14" fill="{MUT}">{d}</text>')
        if i < n - 1:
            s.append(f'<line x1="{x + bw + 3}" y1="{y + bh / 2}" x2="{x + bw + gap - 4}" y2="{y + bh / 2}" '
                     f'stroke="{TEAL2}" stroke-width="2.8" marker-end="url(#process-ar)"/>')
    # 迭代回路：测试不达标 → 回到设计/制作
    x_last = x0 + (n - 1) * (bw + gap) + bw / 2
    x_back = x0 + (bw + gap) + bw / 2
    s.append(f'<path d="M{x_last:.0f} {y + bh + 6} V 300 H {x_back:.0f} V {y + bh + 14}" fill="none" '
             f'stroke="{AMBER}" stroke-width="2.6" stroke-dasharray="7 6" marker-end="url(#process-ar2)"/>')
    s.append(f'<rect x="{(x_last + x_back) / 2 - 118:.0f}" y="284" width="236" height="32" rx="16" fill="#FCF1DC" stroke="{AMBER}"/>')
    s.append(f'<text x="{(x_last + x_back) / 2:.0f}" y="306" text-anchor="middle" font-size="14.5" font-weight="700" fill="{AMBER}">测试不达标 → 改进后再测</text>')
    s.append(f'<text x="450" y="392" text-anchor="middle" font-size="15" fill="{FAINT}">制造不是一次成功，测试后的改进会让产品更接近需求</text>')
    return fig_wrap(''.join(s), w, h)


def fig_levels(w=980, h=470):
    """动植物结构层次链，附各层次的真实结构小图。"""
    import math
    s = [_marker('levels-ar', TEAL2)]

    def icon(kind, cx, cy, col, plant=False):
        o = []
        if kind == '细胞' and plant:
            # 植物细胞：细胞壁（方框）+ 液泡 + 叶绿体
            o.append(f'<rect x="{cx - 28}" y="{cy - 20}" width="56" height="40" rx="7" fill="#EAF6EC" stroke="{GREEN}" stroke-width="2.4"/>')
            o.append(f'<ellipse cx="{cx + 2}" cy="{cy}" rx="15" ry="11" fill="#CFE7F5" stroke="{BLUE}" stroke-width="1.3"/>')
            o.append(f'<circle cx="{cx - 17}" cy="{cy - 9}" r="6" fill="{AMBER}" opacity=".85"/>')
            for dx, dy in [(-18, 10), (18, -12), (19, 11)]:
                o.append(f'<ellipse cx="{cx + dx}" cy="{cy + dy}" rx="6.5" ry="4" fill="{GREEN}" opacity=".85" transform="rotate(-24 {cx + dx} {cy + dy})"/>')
        elif kind == '细胞':
            o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="26" ry="19" fill="#FDF1E4" stroke="{AMBER}" stroke-width="2"/>')
            o.append(f'<circle cx="{cx - 4}" cy="{cy}" r="8" fill="{AMBER}" opacity=".8"/>')
            o.append(f'<circle cx="{cx + 13}" cy="{cy - 6}" r="3.4" fill="{AMBER}" opacity=".55"/>')
            o.append(f'<circle cx="{cx + 10}" cy="{cy + 8}" r="2.8" fill="{AMBER}" opacity=".55"/>')
        elif kind == '组织':
            for r_ in range(3):
                for c_ in range(4):
                    x = cx - 27 + c_ * 18 + (9 if r_ % 2 else 0)
                    y = cy - 17 + r_ * 17
                    o.append(f'<rect x="{x - 8}" y="{y - 7}" width="16" height="14" rx="5" fill="{col}" opacity=".28" stroke="{col}" stroke-width="1.3"/>')
                    o.append(f'<circle cx="{x}" cy="{y}" r="2.6" fill="{col}"/>')
        elif kind == '器官' and plant:
            # 植物器官：叶（叶柄、叶片、主脉与侧脉）
            o.append(f'<path d="M{cx - 24} {cy + 24} Q {cx - 30} {cy - 18} {cx + 26} {cy - 24} Q {cx + 30} {cy + 16} {cx - 24} {cy + 24} Z" fill="{GREEN}" opacity=".82"/>')
            o.append(f'<path d="M{cx - 24} {cy + 24} Q {cx} {cy} {cx + 24} {cy - 22}" fill="none" stroke="#FFFFFF" stroke-width="2.4" opacity=".8"/>')
            for t in (0.3, 0.55, 0.8):
                vx, vy = cx - 24 + 48 * t, cy + 24 - 46 * t
                o.append(f'<path d="M{vx:.0f} {vy:.0f} q 10 -2 16 -10 M{vx:.0f} {vy:.0f} q -2 10 -10 14" fill="none" stroke="#FFFFFF" stroke-width="1.6" opacity=".65"/>')
            o.append(f'<path d="M{cx - 24} {cy + 24} q -6 6 -12 8" fill="none" stroke="{GREEN}" stroke-width="3.4" stroke-linecap="round"/>')
        elif kind == '器官':
            o.append(f'<path d="M{cx} {cy + 22} C {cx - 34} {cy + 2} {cx - 26} {cy - 24} {cx - 10} {cy - 22} '
                     f'C {cx - 3} {cy - 21} {cx} {cy - 14} {cx} {cy - 10} C {cx} {cy - 14} {cx + 3} {cy - 21} {cx + 10} {cy - 22} '
                     f'C {cx + 26} {cy - 24} {cx + 34} {cy + 2} {cx} {cy + 22} Z" fill="{RED}" opacity=".82"/>')
            o.append(f'<path d="M{cx - 14} {cy - 12} q 6 -6 13 -4" fill="none" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" opacity=".7"/>')
        elif kind == '系统':
            pts = [(-26, -14), (0, -22), (26, -12), (-14, 12), (16, 14), (0, 0)]
            for (x1, y1), (x2, y2) in [(pts[0], pts[5]), (pts[1], pts[5]), (pts[2], pts[5]), (pts[3], pts[5]), (pts[4], pts[5])]:
                o.append(f'<line x1="{cx + x1}" y1="{cy + y1}" x2="{cx + x2}" y2="{cy + y2}" stroke="{col}" stroke-width="2.2" opacity=".7"/>')
            for dx, dy in pts:
                o.append(f'<circle cx="{cx + dx}" cy="{cy + dy}" r="7.5" fill="{col}"/>')
        elif kind == '个体':
            o.append(f'<circle cx="{cx}" cy="{cy - 20}" r="9" fill="{col}"/>')
            o.append(f'<path d="M{cx} {cy - 10} V {cy + 10} M{cx - 18} {cy - 2} L {cx + 18} {cy - 2} '
                     f'M{cx} {cy + 10} L {cx - 14} {cy + 26} M{cx} {cy + 10} L {cx + 14} {cy + 26}" '
                     f'stroke="{col}" stroke-width="5" stroke-linecap="round" fill="none"/>')
        else:  # 植物体
            o.append(f'<path d="M{cx} {cy + 26} V {cy - 6}" stroke="{GREEN}" stroke-width="4.5" stroke-linecap="round"/>')
            for sgn in (-1, 1):
                o.append(f'<path d="M{cx} {cy - 2} q {sgn * 26} -4 {sgn * 30} -24 q {-sgn * 24} 2 {-sgn * 30} 24 Z" fill="{GREEN}" opacity=".8"/>')
            o.append(f'<path d="M{cx} {cy - 6} q -3 -20 6 -28 q 8 12 -6 28 Z" fill="{GREEN}"/>')
            o.append(f'<path d="M{cx - 20} {cy + 28} h 40" stroke="#A98A68" stroke-width="4" stroke-linecap="round"/>')
        return ''.join(o)

    rows = [('动物体', ['细胞', '组织', '器官', '系统', '个体'], BLUE, 36),
            ('植物体', ['细胞', '组织', '器官', '植物体'], GREEN, 252)]
    for label, items, color, y0 in rows:
        s.append(f'<text x="14" y="{y0 + 62}" font-size="17" font-weight="800" fill="{color}">{label}</text>')
        n = len(items)
        gap = 26
        cw = (w - 128 - gap * (n - 1)) / n
        for i, it in enumerate(items):
            x = 112 + i * (cw + gap)
            s.append(_card(x, y0, cw, 122, '#CFE2E8'))
            s.append(icon(it, x + cw / 2, y0 + 44, color, plant=(label == '植物体')))
            s.append(f'<text x="{x + cw / 2:.1f}" y="{y0 + 104}" text-anchor="middle" font-size="21" font-weight="700" fill="{INK}">{it}</text>')
            if i < n - 1:
                s.append(f'<line x1="{x + cw + 3:.1f}" y1="{y0 + 61}" x2="{x + cw + gap - 5:.1f}" y2="{y0 + 61}" '
                         f'stroke="{color}" stroke-width="2.8" marker-end="url(#levels-ar)"/>')
    s.append(f'<text x="490" y="432" text-anchor="middle" font-size="15" fill="{FAINT}">植物没有“系统”这一层次；动物体的结构层次比植物体多“系统”</text>')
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