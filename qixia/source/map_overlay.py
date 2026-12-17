# -*- coding: utf-8 -*-
"""真实地形底图 SVG 叠加层：标题牌/城市/路线/热点/图例，坐标用经纬度。"""
from maps_real import P, base

F = "font-family:'Noto Serif SC','Songti SC',serif"
INK = "#33261a"

def T(x, y, s, size=20, anchor="middle", fill=INK, weight="bold"):
    halo = "#43301c" if fill in ("#fff", "#ffffff") else "rgba(255,250,238,.96)"
    return (f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" '
            f'font-weight="{weight}" style="paint-order:stroke;stroke:{halo};stroke-width:5px;stroke-linejoin:round">{s}</text>')

def frame(key, title, sub, body, uid=None):
    plate_w = max(len(title) * 29 + 36, len(sub) * 18 + 36)
    plate = (f'<rect x="18" y="16" width="{plate_w}" height="76" rx="14" fill="rgba(255,250,240,.93)" stroke="#a98a56" stroke-width="2"/>'
             + T(36, 50, title, 27, "start", "#43301c")
             + T(36, 78, sub, 17, "start", "#6d5636", "600"))
    compass = ('<g><circle cx="916" cy="52" r="30" fill="rgba(255,248,231,.9)" stroke="#a98a5f" stroke-width="2"/>'
               '<path d="M916,28 L923,52 L916,76 L909,52 Z" fill="#b3392e"/>'
               + T(916, 20, "北", 17, "middle", "#5a4326") + '</g>')
    return (f'<svg viewBox="0 0 960 600" style="{F}" role="img" aria-label="{title}">'
            f'<style>.an{{transform-box:fill-box;transform-origin:center}}'
            f'@keyframes mkflow{{to{{stroke-dashoffset:-48}}}}'
            f'@keyframes mkpulse{{from{{opacity:.6;transform:scale(.9)}}to{{opacity:1;transform:scale(1.14)}}}}'
            f'@keyframes mkfade{{from{{opacity:.35}}to{{opacity:1}}}}</style>'
            + base(key, uid) + body + plate + compass + '</svg>')

def city(key, lon, lat, name, dx=14, dy=-10, anchor="start", r=7, fill="#b3392e", size=20):
    x, y = P(key, lon, lat)
    return (f'<circle cx="{x}" cy="{y}" r="{r+4}" fill="#fff8e7" opacity=".85"/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="#fff8e7" stroke-width="2.5"/>'
            + T(x + dx, y + dy, name, size, anchor))

def route(key, pts, color, w=8, dash="14 10", dur=1.1):
    xy = [P(key, lon, lat) for lon, lat in pts]
    d = "M" + " L".join(f"{x},{y}" for x, y in xy)
    return (f'<path d="{d}" fill="none" stroke="#fff8e7" stroke-width="{w+6}" stroke-linecap="round" stroke-linejoin="round" opacity=".8"/>'
            f'<path class="an" style="animation:mkflow {dur}s linear infinite" d="{d}" fill="none" stroke="{color}" '
            f'stroke-width="{w}" stroke-dasharray="{dash}" stroke-linecap="round" stroke-linejoin="round"/>')

def hot(i, x, y):
    return (f'<g class="hot" data-step="{i}"><circle cx="{x}" cy="{y}" r="28" fill="transparent"/>'
            f'<circle class="an" style="animation:mkpulse 1.6s ease-in-out infinite alternate" cx="{x}" cy="{y}" r="15" '
            f'fill="#c8432b" stroke="#fff8e7" stroke-width="3"/>' + T(x, y + 6, str(i + 1), 17, "middle", "#ffffff") + '</g>')

def hot_ll(key, i, lon, lat, dx=26, dy=-26):
    x, y = P(key, lon, lat)
    return hot(i, x + dx, y + dy)

def label(key, lon, lat, s, size=20, fill=INK, anchor="middle"):
    x, y = P(key, lon, lat)
    return T(x, y, s, size, anchor, fill)

def region(key, pts, fill, opacity=.5, stroke=None):
    xy = [P(key, lon, lat) for lon, lat in pts]
    d = "M" + " L".join(f"{x},{y}" for x, y in xy) + " Z"
    return (f'<path d="{d}" fill="none" stroke="rgba(255,250,238,.75)" stroke-width="9" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="{fill}" fill-opacity="{opacity}" stroke="{stroke or fill}" '
            f'stroke-width="4.5" stroke-linejoin="round"/>')

def blob(key, lon, lat, rx, ry, fill, name, size=18):
    """势力范围：不规则多边形色块 + 深色边界线（不用椭圆）。"""
    x, y = P(key, lon, lat)
    pts = [(-1,-.35),(-.62,-.85),(.05,-1),(.72,-.72),(1,-.18),(.86,.48),(.3,.92),(-.38,.85),(-.92,.4)]
    d = "M" + " L".join(f"{x+dx*rx:.0f},{y+dy*ry:.0f}" for dx, dy in pts) + " Z"
    edge = {"#e8d9ae": "#8a6d3b", "#d8c4e8": "#7a5aa0", "#a8d8c8": "#1f7a6d"}.get(fill, fill)
    return (f'<path d="{d}" fill="none" stroke="rgba(255,250,238,.8)" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="{fill}" fill-opacity=".58" stroke="{edge}" stroke-width="4" stroke-linejoin="round"/>'
            + (T(x, y + 6, name, size) if name else ""))

def callout(x, y, w, lines, stroke="#b3392e", fill="rgba(255,250,240,.97)", size=19, color="#8c2b1d"):
    h = 24 + 28 * len(lines)
    s = f'<g class="banner"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="13" fill="{fill}" stroke="{stroke}" stroke-width="3"/>'
    for i, ln in enumerate(lines):
        s += T(x + w / 2, y + 36 + i * 28, ln, size, "middle", color)
    return s + '</g>'

def legend(x, y, items, w=250):
    h = 34 + 30 * len(items)
    s = (f'<g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="rgba(255,250,240,.93)" stroke="#b99b6b" stroke-width="2"/>'
         + T(x + 16, y + 27, "图例", 18, "start", "#5a4326"))
    for i, (kind, color, lab) in enumerate(items):
        yy = y + 52 + 30 * i
        if kind == "dot":
            s += f'<circle cx="{x+37}" cy="{yy-6}" r="8" fill="{color}" stroke="#fff8e7" stroke-width="2"/>'
        elif kind == "box":
            s += f'<rect x="{x+16}" y="{yy-15}" width="42" height="18" rx="4" fill="{color}" opacity=".6" stroke="#8a6d45"/>'
        else:
            s += f'<path d="M{x+16},{yy-6} H{x+58}" stroke="{color}" stroke-width="6" stroke-dasharray="10 7" fill="none" stroke-linecap="round"/>'
        s += T(x + 68, yy, lab, 17, "start", INK, "600")
    return s + '</g>'

def ring(key, lon, lat, r=40, color="#c8432b"):
    x, y = P(key, lon, lat)
    return (f'<circle class="an" style="animation:mkpulse 1.8s ease-in-out infinite alternate" cx="{x}" cy="{y}" r="{r}" '
            f'fill="{color}" opacity=".22" stroke="{color}" stroke-width="3" stroke-dasharray="8 7"/>')

def nested(key, x, y, w, h, vb, inner, uid):
    """把真实地形图嵌进面板：vb=(vx,vy,vw,vh) 为 960x600 投影坐标裁剪窗。"""
    vx, vy, vw, vh = vb
    return (f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="{vx} {vy} {vw} {vh}" '
            f'preserveAspectRatio="xMidYMid slice"><image href="assets/maps/{key}.jpg" x="0" y="0" '
            f'width="960" height="600" preserveAspectRatio="none"/>{inner}</svg>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="none" stroke="#a98a56" stroke-width="2"/>')


def ship(key, pts, dur=14, sail="#fff3d6", hull="#7a4a26", begin=0):
    """帆船沿航线航行（SMIL animateMotion，路线为经纬度点列）。"""
    xy = [P(key, lon, lat) for lon, lat in pts]
    d = "M" + " L".join(f"{x},{y}" for x, y in xy)
    # 俯视船型：船头朝 +x、左右对称，rotate=auto 时任何航向船头顺航向、不倒置
    return (f'<g><g>'
            f'<path d="M20,0 Q10,-7 -14,-6 L-18,0 L-14,6 Q10,7 20,0 Z" fill="{hull}" stroke="#4a2c14" stroke-width="2"/>'
            f'<path d="M6,-5 L6,5 M-4,-5.5 L-4,5.5" stroke="{sail}" stroke-width="3.5"/>'
            f'<circle cx="-10" cy="0" r="2.6" fill="{sail}" stroke="#4a2c14" stroke-width="1.4"/>'
            f'<path d="M-18,-3 L-27,-7 M-18,3 L-27,7" stroke="#7fb3c8" stroke-width="2.4" stroke-linecap="round" opacity=".8"/>'
            f'<animateMotion dur="{dur}s" begin="-{begin}s" calcMode="paced" repeatCount="indefinite" rotate="auto" path="{d}"/></g></g>')
