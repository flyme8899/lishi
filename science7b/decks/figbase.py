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


# ---------------------------------------------------------------------------
# 增量辅助件（2026-12-16 追加）：渐变 / 阴影 / 标注 / 网格 / 图例。
# 既有 API 与配色不变；新件 id 统一带 fb- 前缀，避免与页面其它 defs 撞名。
# 用法：把 fx_defs(...) 的返回值拼进 svg body 最前面，再引用 url(#fb-...)。
# ---------------------------------------------------------------------------

def _stops(stops):
    """stops: [(offset0..1, color)] 或 [(offset, color, opacity)] -> <stop> 串。"""
    out = []
    for s in stops:
        op = f' stop-opacity="{s[2]}"' if len(s) > 2 else ''
        out.append(f'<stop offset="{s[0]}" stop-color="{s[1]}"{op}/>')
    return ''.join(out)


def linear_gradient(gid, stops, x1=0, y1=0, x2=0, y2=1):
    """线性渐变定义（objectBoundingBox 坐标，默认自上而下）。"""
    return (f'<linearGradient id="{gid}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">'
            f'{_stops(stops)}</linearGradient>')


def radial_gradient(gid, stops, cx=0.5, cy=0.5, r=0.5, fx=None, fy=None):
    """径向渐变定义（高光球体/光晕用，fx/fy 为焦点）。"""
    f = f' fx="{fx}" fy="{fy}"' if fx is not None and fy is not None else ''
    return (f'<radialGradient id="{gid}" cx="{cx}" cy="{cy}" r="{r}"{f}>'
            f'{_stops(stops)}</radialGradient>')


def soft_shadow(fid='fb-shadow', dx=0, dy=3, blur=4, op=0.18, color='#22323B'):
    """柔和投影滤镜定义，元素上加 filter="url(#fb-shadow)" 即可。"""
    return (f'<filter id="{fid}" x="-30%" y="-30%" width="160%" height="160%">'
            f'<feDropShadow dx="{dx}" dy="{dy}" stdDeviation="{blur}" '
            f'flood-color="{color}" flood-opacity="{op}"/></filter>')


def glow(fid='fb-glow', blur=5, op=0.55, color=TEAL):
    """发光滤镜定义（高亮选中元素用）。"""
    return (f'<filter id="{fid}" x="-60%" y="-60%" width="220%" height="220%">'
            f'<feDropShadow dx="0" dy="0" stdDeviation="{blur}" '
            f'flood-color="{color}" flood-opacity="{op}"/></filter>')


def dot_grid(pid='fb-dots', step=18, r=1.1, color=LINE):
    """点阵底纹 pattern 定义，fill="url(#fb-dots)" 铺底。"""
    return (f'<pattern id="{pid}" width="{step}" height="{step}" patternUnits="userSpaceOnUse">'
            f'<circle cx="{r}" cy="{r}" r="{r}" fill="{color}"/></pattern>')


def hatch(pid='fb-hatch', step=7, color=GRAY, w=1.2, angle=45):
    """斜线剖面填充 pattern 定义（地层/截面用）。"""
    return (f'<pattern id="{pid}" width="{step}" height="{step}" patternUnits="userSpaceOnUse" '
            f'patternTransform="rotate({angle})">'
            f'<line x1="0" y1="0" x2="0" y2="{step}" stroke="{color}" stroke-width="{w}"/></pattern>')


def fx_defs(gradients=(), shadow=True, glow_color=None, dots=False, hatch_color=None):
    """一站式 defs：gradients 为 linear/radial_gradient 的返回值序列。

    例：fx_defs([linear_gradient('fb-sky', [(0, SOFT), (1, '#DCEFF5')])], dots=True)
    """
    out = ['<defs>']
    out.extend(gradients)
    if shadow:
        out.append(soft_shadow())
    if glow_color:
        out.append(glow(color=glow_color))
    if dots:
        out.append(dot_grid())
    if hatch_color:
        out.append(hatch(color=hatch_color))
    out.append('</defs>')
    return ''.join(out)


def card(x, y, w, h, title='', lines=(), color=TEAL, fill='#FFFFFF', r=14,
         fs=16, lfs=12.5, lh=18, shadow=True):
    """带投影的圆角卡片（box 的立体版，需 fx_defs() 在场才有阴影）。"""
    f = ' filter="url(#fb-shadow)"' if shadow else ''
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" '
         f'stroke="{color}" stroke-width="1.4"{f}/>']
    if title:
        o.append(txt(x + w / 2, y + 28, title, fs=fs, fill=color, weight=600))
    if lines:
        o.append(multi(x + w / 2, y + 28 + (24 if title else 0), lines, fs=lfs, lh=lh))
    return ''.join(o)


def pill(x, y, t, color=TEAL, fill=None, fs=12.5, pad_x=11, h=24, tcolor=None):
    """小标签胶囊，(x, y) 为中心；宽度按字数估算（CJK 约 1em/字）。"""
    w = pad_x * 2 + fs * sum(1.0 if ord(c) > 0x2E7F else 0.58 for c in t)
    return (f'<rect x="{x - w / 2:.1f}" y="{y - h / 2}" width="{w:.1f}" height="{h}" '
            f'rx="{h / 2}" fill="{fill or SOFT}" stroke="{color}" stroke-width="1.2"/>'
            + txt(x, y + fs * 0.36, t, fs=fs, fill=tcolor or color, weight=600))


def callout(x, y, tx, ty, t, color=TEAL, fs=13, anchor='middle', dot_r=3.2, dash=None):
    """引线标注：从被注点 (x, y) 拉线到文字 (tx, ty)，文字带白描边光晕。"""
    da = f' stroke-dasharray="{dash}"' if dash else ''
    mx = (x + tx) / 2
    return (f'<path d="M {x} {y} L {mx} {y} L {mx} {ty - fs * 0.35} L {tx} {ty - fs * 0.35}" '
            f'fill="none" stroke="{color}" stroke-width="1.4"{da}/>'
            f'<circle cx="{x}" cy="{y}" r="{dot_r}" fill="{color}" stroke="#FFFFFF" stroke-width="1.4"/>'
            + txt(tx, ty, t, fs=fs, fill=INK, anchor=anchor, weight=600, halo=True))


def ring(x, y, r, color=RED, w=2.4, dash='6 5', op=0.95):
    """虚线高亮圈（圈出关键部位，可配合 sp() 点选）。"""
    da = f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{color}" '
            f'stroke-width="{w}" opacity="{op}"{da}/>')


def badge(x, y, n, color=RED, r=11, fs=12):
    """编号徽标圆点（步骤 1/2/3…），(x, y) 为中心。"""
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}" stroke="#FFFFFF" stroke-width="2"/>'
            + txt(x, y + fs * 0.36, str(n), fs=fs, fill='#FFFFFF', weight=700))


def legend(x, y, items, fs=12.5, gap=22, sw=14, anchor='start'):
    """图例行：items=[(color, label)]，自 (x, y) 向右排（anchor 仅作文字对齐保留）。"""
    out, cx = [], x
    for color, label in items:
        out.append(f'<rect x="{cx}" y="{y - sw + 3}" width="{sw}" height="{sw}" rx="3.5" '
                   f'fill="{color}" stroke="{INK}" stroke-opacity="0.18"/>')
        out.append(txt(cx + sw + 6, y, label, fs=fs, fill='#4B6472', anchor='start'))
        cx += sw + 6 + fs * sum(1.0 if ord(c) > 0x2E7F else 0.58 for c in label) + gap
    return ''.join(out)


def axis(x, y, w, h, xlabel='', ylabel='', color=GRAY, ticks_x=(), ticks_y=(), fs=11.5):
    """坐标轴：原点 (x, y) 左下，w/h 为轴长；ticks 为 [(位置比例0..1, 标签)]。"""
    o = [f'<path d="M {x} {y - h} L {x} {y} L {x + w} {y}" fill="none" stroke="{color}" '
         f'stroke-width="1.6"/>',
         f'<path d="M {x + w} {y} l -8 -3.5 l 0 7 z" fill="{color}"/>',
         f'<path d="M {x} {y - h} l -3.5 8 l 7 0 z" fill="{color}"/>']
    for t, lab in ticks_x:
        tx = x + w * t
        o.append(f'<line x1="{tx}" y1="{y}" x2="{tx}" y2="{y + 5}" stroke="{color}"/>')
        o.append(txt(tx, y + 19, lab, fs=fs, fill='#4B6472'))
    for t, lab in ticks_y:
        ty = y - h * t
        o.append(f'<line x1="{x - 5}" y1="{ty}" x2="{x}" y2="{ty}" stroke="{color}"/>')
        o.append(txt(x - 9, ty + fs * 0.36, lab, fs=fs, fill='#4B6472', anchor='end'))
    if xlabel:
        o.append(txt(x + w, y + 36, xlabel, fs=fs + 1, fill=INK, anchor='end', weight=600))
    if ylabel:
        o.append(txt(x - 9, y - h - 8, ylabel, fs=fs + 1, fill=INK, anchor='end', weight=600))
    return ''.join(o)


def caption(x, y, t, fs=12, anchor='middle'):
    """图注小字（灰、居中默认）。"""
    return txt(x, y, t, fs=fs, fill=GRAY, anchor=anchor)



# ---------------------------------------------------------------------------
# 写实基座增量（2026-12-16 追加，与 common.py fig_* 同风格）：
# 颜色混合 / 文字度量 / 球体 / 地面影 / 折线引线 / 分阶段动画 / data-part 组。
# 既有 API 不变；动画类名带调用方传入的 uid 前缀，避免同页多图冲突。
# ---------------------------------------------------------------------------

def esc_text(t):
    return (str(t).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
            .replace('"', '&quot;'))


def mix_color(c1, c2, t):
    """两色混合，t=0 取 c1，t=1 取 c2。"""
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return '#%02X%02X%02X' % tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))


def light_color(c, t=0.55):
    return mix_color(c, '#FFFFFF', t)


def dark_color(c, t=0.35):
    return mix_color(c, '#122A36', t)


def text_width(t, fs):
    """估算字宽：CJK 约 1em/字，其余约 0.58em。"""
    return sum(fs if ord(c) > 0x2E7F else fs * 0.58 for c in str(t))


def fit_font(t, max_w, fs, floor=12):
    est = text_width(t, fs)
    return fs if est <= max_w else max(floor, round(fs * max_w / est, 1))


def wrap_text(t, max_w, fs):
    """按估算字宽折行，避免标注溢出/重叠。"""
    lines, cur, cur_w = [], '', 0.0
    for c in str(t):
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


def ball_gradient(gid, color):
    """球体径向渐变（高光在左上），配合 sphere() 用。"""
    return radial_gradient(gid, [(0, light_color(color, .72)), (.55, light_color(color, .18)),
                                 (1, dark_color(color, .22))], cx=.35, cy=.3, r=.82)


def sphere(cx, cy, r, grad_id, stroke, label='', fs=13):
    """带高光的立体球，grad_id 为 ball_gradient 的 id。"""
    o = [f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="url(#{grad_id})" '
         f'stroke="{stroke}" stroke-width="1.3"/>',
         f'<ellipse cx="{cx - r * .36:.1f}" cy="{cy - r * .42:.1f}" rx="{r * .34:.1f}" '
         f'ry="{r * .19:.1f}" fill="#FFFFFF" opacity=".6" '
         f'transform="rotate(-28 {cx - r * .36:.1f} {cy - r * .42:.1f})"/>']
    if label:
        o.append(txt(cx, cy + fs * 0.36, label, fs=fs, fill='#FFFFFF', weight=800))
    return ''.join(o)


def ground_shadow(cx, cy, rx, op=0.13):
    return (f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{rx * .16:.1f}" '
            f'fill="#122A36" opacity="{op}"/>')


def elbow_leader(x1, y1, x2, y2, color=GRAY):
    """折线引线（水平-竖直-水平），端点圆点；比斜线更不易压字。"""
    mx = (x1 + x2) / 2
    return (f'<path d="M{x1:.1f} {y1:.1f} H{mx:.1f} V{y2:.1f} H{x2:.1f}" fill="none" '
            f'stroke="{color}" stroke-width="1.4"/>'
            f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="3.4" fill="{color}" '
            f'stroke="#FFFFFF" stroke-width="1.4"/>')


def label_pill(cx, cy, t, color=TEAL, fs=13.5, fill='#FFFFFF'):
    """白底胶囊标签，压在图形上也不与底纹打架。"""
    w = text_width(t, fs) + 24
    return (f'<rect x="{cx - w / 2:.1f}" y="{cy - 14:.1f}" width="{w:.1f}" height="28" '
            f'rx="14" fill="{fill}" stroke="{color}" stroke-width="1.3"/>'
            + txt(cx, cy + fs * 0.36, esc_text(t), fs=fs, fill=color, weight=700))


def glass_panel(x, y, w, h, color=TEAL, r=16):
    """玻璃容器/面板：浅色内腔 + 左侧高光条 + 顶部边框（需 fx_defs 阴影在场更佳）。"""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="#FDFEFE" '
            f'stroke="{light_color(color, .4)}" stroke-width="2.2" filter="url(#fb-shadow)"/>'
            f'<rect x="{x + 10}" y="{y + 10}" width="{w - 20}" height="{h - 20}" rx="{max(r - 5, 4)}" '
            f'fill="{light_color(color, .94)}" opacity=".65"/>'
            f'<path d="M{x + 22} {y + 16} q 10 {h * .42:.0f} 2 {h - 32}" fill="none" '
            f'stroke="#FFFFFF" stroke-width="9" stroke-linecap="round" opacity=".55"/>')


def stage_style(uid):
    """分阶段动画样式：.{uid}-in 入场 / -pop 弹出 / -flow 虚线流 / -draw 描绘 /
    -grow 横向生长 / -bob 浮动 / -pulse 脉冲；元素上加 style="animation-delay:..s" 排阶段。
    只动 transform/opacity/dashoffset，并尊重 prefers-reduced-motion。"""
    css = (
        '.U-in{animation:U-in .65s var(--ease-out,ease-out) both}'
        '.U-pop{transform-box:fill-box;transform-origin:center;animation:U-pop .55s var(--ease-spring,ease-out) both}'
        '.U-flow{stroke-dasharray:7 6;animation:U-flow var(--dur-flow,1s) linear infinite}'
        '.U-draw{stroke-dasharray:100;animation:U-draw .9s var(--ease-out,ease-out) both}'
        '.U-grow{transform-box:fill-box;transform-origin:left center;animation:U-grow .9s var(--ease-out,ease-out) both}'
        '.U-bob{animation:U-bob 3.2s var(--ease-in-out,ease-in-out) infinite alternate}'
        '.U-pulse{transform-box:fill-box;transform-origin:center;animation:U-pulse 2.4s var(--ease-in-out,ease-in-out) infinite}'
        '@keyframes U-in{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}'
        '@keyframes U-pop{from{opacity:0;transform:scale(.72)}to{opacity:1;transform:scale(1)}}'
        '@keyframes U-flow{to{stroke-dashoffset:-13}}'
        '@keyframes U-draw{from{stroke-dashoffset:100}to{stroke-dashoffset:0}}'
        '@keyframes U-grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}'
        '@keyframes U-bob{from{transform:translateY(-2.5px)}to{transform:translateY(2.5px)}}'
        '@keyframes U-pulse{0%,100%{transform:scale(1);opacity:.55}50%{transform:scale(1.14);opacity:1}}'
        '@media (prefers-reduced-motion:reduce){[class*="U-"]{animation:none!important}}'
    ).replace('U-', uid + '-')
    return f'<style>{css}</style>'


def part_group(name, inner, cls='', delay=None):
    """data-part 中文组：与右侧 step-card 的 key 子串匹配高亮；组间勿嵌套。"""
    st = f' style="animation-delay:{delay:.2f}s"' if delay is not None else ''
    cl = f' class="{cls}"' if cls else ''
    return f'<g data-part="{esc_text(name)}"{cl}{st}>{inner}</g>'


def flow_arrow(x1, y1, x2, y2, uid, color=TEAL, w=3):
    """虚线流动箭头 + 沿线旅行点（需 defs(color) 提供 marker、stage_style(uid) 提供动画）。"""
    return (f'<path class="{uid}-flow" d="M{x1} {y1} L{x2} {y2}" fill="none" stroke="{color}" '
            f'stroke-width="{w}" marker-end="url(#ah-{color.strip("#")})"/>'
            f'<circle r="4" fill="{color}"><animateMotion dur="1.6s" repeatCount="indefinite" '
            f'path="M{x1} {y1} L{x2} {y2}"/></circle>')
