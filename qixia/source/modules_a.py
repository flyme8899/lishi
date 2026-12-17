# -*- coding: utf-8 -*-
"""历史七下 1-7 课互动模块（原创示意图，非测绘图）。"""
import math

F = "style=\"font-family:'Noto Serif SC','Songti SC',serif\""

def T(x, y, s, size=20, anchor="middle", fill="#3a2c1c", weight="normal", extra=""):
    return (f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" '
            f'fill="{fill}" font-weight="{weight}" {extra}>{s}</text>')

def city(x, y, name, dx=14, dy=-10, anchor="start", r=7, fill="#b3392e", size=20):
    return (f'<circle cx="{x}" cy="{y}" r="{r+4}" fill="#fff8e7" opacity=".85"/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="#fff8e7" stroke-width="2.5"/>'
            + T(x+dx, y+dy, name, size, anchor, "#33261a", "bold",
                'style="paint-order:stroke" stroke="#fff6df" stroke-width="4"'))

def hot(n, i, x, y, label=""):
    return (f'<g class="hot" data-step="{i}"><circle cx="{x}" cy="{y}" r="30" fill="transparent"/>'
            f'<circle class="an" style="animation:m{n}k2 1.6s ease-in-out infinite alternate" '
            f'cx="{x}" cy="{y}" r="15" fill="#c8432b" stroke="#fff8e7" stroke-width="3"/>'
            + T(x, y+6, str(i+1), 17, "middle", "#ffffff", "bold")
            + (T(x, y+42, label, 17, "middle", "#7a2d1e", "bold",
                 'style="paint-order:stroke" stroke="#fff6df" stroke-width="4"') if label else "")
            + '</g>')

def compass(x, y, n):
    return (f'<g><circle cx="{x}" cy="{y}" r="34" fill="#fff8e7" opacity=".88" stroke="#a98a5f" stroke-width="2"/>'
            f'<path d="M{x},{y-28} L{x+8},{y} L{x},{y+28} L{x-8},{y} Z" fill="#b3392e"/>'
            f'<path d="M{x-28},{y} L{x},{y-8} L{x+28},{y} L{x},{y+8} Z" fill="#8a6d45" opacity=".7"/>'
            + T(x, y-40, "北", 19, "middle", "#5a4326", "bold") + '</g>')

def style(n):
    css = (".an{transform-box:fill-box;transform-origin:center}"
           "@keyframes mNk1{to{stroke-dashoffset:-48}}"
           "@keyframes mNk2{from{opacity:.65;transform:scale(.9)}to{opacity:1;transform:scale(1.12)}}"
           "@keyframes mNk3{from{transform:translateY(-4px)}to{transform:translateY(5px)}}"
           "@keyframes mNk4{from{opacity:.35}to{opacity:1}}"
           "@keyframes mNk5{from{transform:translateX(-7px)}to{transform:translateX(9px)}}")
    return "<style>" + css.replace("mN", f"m{n}") + "</style>"

def frame(n, title, sub, body, defs=""):
    return (f'<svg viewBox="0 0 960 600" {F} role="img" aria-label="{title}">'
            f'<defs>{defs}</defs>{style(n)}'
            f'<rect x="4" y="4" width="952" height="592" rx="18" fill="url(#m{n}-bg)" stroke="#b99b6b" stroke-width="3"/>'
            + T(36, 48, title, 29, "start", "#43301c", "bold")
            + T(36, 78, sub, 18, "start", "#7a6440")
            + body + '</svg>')

def bgdef(n, c1="#f7ecd2", c2="#e9d7ae"):
    return (f'<linearGradient id="m{n}-bg" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>')

def legend(x, y, items, w=238):
    h = 34 + 30*len(items)
    s = (f'<g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#fffaf0" opacity=".92" '
         f'stroke="#b99b6b" stroke-width="2"/>' + T(x+16, y+27, "图例", 19, "start", "#5a4326", "bold"))
    for i, (kind, color, label) in enumerate(items):
        yy = y + 52 + 30*i
        if kind == "line":
            s += f'<path d="M{x+16},{yy-6} H{x+58}" stroke="{color}" stroke-width="6" stroke-linecap="round" fill="none"/>'
        elif kind == "dash":
            s += f'<path d="M{x+16},{yy-6} H{x+58}" stroke="{color}" stroke-width="5" stroke-dasharray="9 7" fill="none"/>'
        elif kind == "dot":
            s += f'<circle cx="{x+37}" cy="{yy-6}" r="8" fill="{color}" stroke="#fff8e7" stroke-width="2"/>'
        else:
            s += f'<rect x="{x+16}" y="{yy-15}" width="42" height="18" rx="4" fill="{color}" stroke="#8a6d45"/>'
        s += T(x+68, yy, label, 18, "start", "#43301c")
    return s + '</g>'

def river(pts, color="#5b93b8", w=7, dash=""):
    d = "M" + " L".join(f"{x},{y}" for x, y in pts)
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity=".75" {dash}/>'

def route(n, pts, color, w=8, dash="14 10", dur=1.1):
    d = "M" + " L".join(f"{x},{y}" for x, y in pts)
    return (f'<path d="{d}" fill="none" stroke="#fff8e7" stroke-width="{w+6}" stroke-linecap="round" stroke-linejoin="round" opacity=".8"/>'
            f'<path class="an" style="animation:m{n}k1 {dur}s linear infinite" d="{d}" fill="none" stroke="{color}" '
            f'stroke-width="{w}" stroke-dasharray="{dash}" stroke-linecap="round" stroke-linejoin="round"/>')

# ---------------- 1 大运河 ----------------
def m1():
    n = 1
    defs = bgdef(n) + ('<radialGradient id="m1-land"><stop offset="0" stop-color="#e7d29a"/>'
                       '<stop offset="1" stop-color="#cdb276"/></radialGradient>'
                       '<linearGradient id="m1-sea" x1="0" y1="0" x2="1" y2="0">'
                       '<stop offset="0" stop-color="#bcd9e2"/><stop offset="1" stop-color="#7fb2c4"/></linearGradient>')
    b = ""
    # 海洋与陆地（示意轮廓）
    b += '<path d="M690,84 Q820,110 905,190 L905,560 L760,560 Q800,470 745,420 Q800,350 740,300 Q795,215 690,170 Z" fill="url(#m1-sea)" opacity=".85"/>'
    b += T(845, 330, "东海", 24, "middle", "#2e6379", "bold") + T(838, 150, "渤海", 20, "middle", "#2e6379", "bold")
    b += '<path d="M70,150 Q240,86 470,100 Q650,96 720,170 Q790,225 735,300 Q805,355 745,425 Q805,480 755,552 L90,552 Q55,380 70,150 Z" fill="url(#m1-land)" stroke="#a98a5f" stroke-width="3"/>'
    # 地形阴影：山地弧纹
    for (x, y, s) in [(150,210,1),(215,180,.8),(150,330,1.1),(205,430,.9),(300,150,.7),(120,470,.8)]:
        b += (f'<g stroke="#9a7c4c" stroke-width="4" fill="none" stroke-linecap="round" opacity=".65">'
              f'<path d="M{x-34*s},{y} L{x},{y-38*s} L{x+34*s},{y}"/>'
              f'<path d="M{x-18*s},{y} L{x+8*s},{y-26*s} L{x+40*s},{y}"/></g>')
    b += T(160, 255, "太行山", 18, "middle", "#7a5c33") + T(150, 392, "秦岭", 18, "middle", "#7a5c33")
    # 五大水系
    rivers = [
        ([(430,205),(560,180),(660,168),(735,185)], "海河", 600, 158),
        ([(120,300),(300,268),(470,292),(620,262),(735,282)], "黄河", 330, 252),
        ([(300,372),(470,350),(620,368),(740,352)], "淮河", 545, 340),
        ([(110,462),(300,432),(500,455),(650,428),(770,448)], "长江", 360, 425),
        ([(470,528),(590,505),(680,520),(760,500)], "钱塘江", 565, 498),
    ]
    for pts, name, lx, ly in rivers:
        b += river(pts, "#4f8fb5", 8)
        b += T(lx, ly, name, 19, "middle", "#245d7d", "bold",
               'style="paint-order:stroke" stroke="#f7ecd2" stroke-width="4"')
    # 长安与洛阳
    b += city(268, 322, "长安（大兴）", -14, -14, "end")
    # 四段运河（分步）
    segs = [
        (1, [(520,300),(585,248),(640,205),(688,132)], "#c8432b", "永济渠"),
        (2, [(520,300),(585,330),(640,362),(668,392)], "#d97b29", "通济渠"),
        (3, [(668,392),(672,425),(668,452)], "#2e8b6e", "邗沟"),
        (4, [(668,452),(672,492),(668,522)], "#7a4fa3", "江南河"),
    ]
    for i, pts, col, name in segs:
        b += f'<g data-step="{i}">' + route(n, pts, col, 9) + '</g>'
    b += T(632, 228, "永济渠", 21, "start", "#a52f1f", "bold",
           'style="paint-order:stroke" stroke="#f7ecd2" stroke-width="5"')
    b += T(612, 338, "通济渠", 21, "end", "#b35c14", "bold",
           'style="paint-order:stroke" stroke="#f7ecd2" stroke-width="5"')
    b += T(690, 428, "邗沟", 21, "start", "#1f6b52", "bold",
           'style="paint-order:stroke" stroke="#f7ecd2" stroke-width="5"')
    b += T(690, 492, "江南河", 21, "start", "#5d3785", "bold",
           'style="paint-order:stroke" stroke="#f7ecd2" stroke-width="5"')
    # 洛阳中心（step0）
    b += ('<g data-step="0"><circle class="an" style="animation:m1k2 1.8s ease-in-out infinite alternate" '
          'cx="520" cy="300" r="34" fill="none" stroke="#c8432b" stroke-width="4" stroke-dasharray="8 7"/></g>')
    b += city(520, 300, "洛阳（中心）", -16, 34, "end", 10)
    b += city(688, 132, "涿郡", 16, -8)
    b += city(668, 392, "淮安", 16, 6)
    b += city(668, 452, "江都", 16, 6)
    b += city(668, 522, "余杭", 16, 8)
    # 五水系贯通标注（step5）
    b += ('<g data-step="5"><rect x="96" y="96" width="330" height="52" rx="14" fill="#fffaf0" opacity=".94" stroke="#b3392e" stroke-width="3"/>'
          + T(261, 130, "贯通五大水系 · 全长两千多千米", 20, "middle", "#8c2b1d", "bold") + '</g>')
    b += legend(52, 448, [("dash", "#c8432b", "大运河四段"), ("line", "#4f8fb5", "天然水系"), ("dot", "#b3392e", "重要城市")], 232)
    b += compass(872, 92, n)
    b += T(905, 575, "示意图 · 非比例尺", 17, "end", "#7a6440")
    b += hot(n, 0, 520, 248) + hot(n, 1, 716, 140) + hot(n, 2, 598, 318) + hot(n, 3, 716, 420) + hot(n, 4, 716, 512) + hot(n, 5, 261, 176)
    return frame(n, "隋朝大运河", "605 年起开凿 · 以洛阳为中心，北达涿郡，南至余杭", b, defs)

# ---------------- 2 三省六部 ----------------
def box(x, y, w, h, title, sub, fill, tcol="#43301c", tsize=25):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{fill}" stroke="#8a6d45" stroke-width="3"/>'
            + T(x+w/2, y+h/2-4, title, tsize, "middle", tcol, "bold")
            + (T(x+w/2, y+h/2+30, sub, 18, "middle", "#6d5636") if sub else ""))

def arrow(n, pts, color="#8a5a2b", w=6):
    d = "M" + " L".join(f"{x},{y}" for x, y in pts)
    x2, y2 = pts[-1]; x1, y1 = pts[-2]
    ang = math.atan2(y2-y1, x2-x1)
    a1 = ang + 2.65; a2 = ang - 2.65
    head = (f'<path d="M{x2},{y2} L{x2+20*math.cos(a1)},{y2+20*math.sin(a1)} '
            f'L{x2+20*math.cos(a2)},{y2+20*math.sin(a2)} Z" fill="{color}"/>')
    return (f'<path class="an" style="animation:m{n}k1 1s linear infinite" d="{d}" fill="none" stroke="{color}" '
            f'stroke-width="{w}" stroke-dasharray="13 9" stroke-linecap="round" stroke-linejoin="round"/>' + head)

def m2():
    n = 2
    defs = bgdef(n, "#f8efdb", "#ead9b4")
    b = ""
    # 背景卷轴纹
    for x in range(90, 920, 84):
        b += f'<path d="M{x},104 V556" stroke="#d9c08d" stroke-width="2" opacity=".5"/>'
    # 皇帝
    b += ('<g data-step="4">' + box(380, 96, 200, 74, "皇帝", "政令源头 · 批复", "#f3d9a4") + '</g>')
    b += '<path d="M452,96 L480,66 L508,96 Z" fill="#c8432b"/><circle cx="480" cy="62" r="8" fill="#d9a441"/>'
    # 三省
    b += '<g data-step="0">' + box(96, 238, 216, 104, "中书省", "草拟诏令", "#f6e3bd") + '</g>'
    b += '<g data-step="1">' + box(372, 238, 216, 104, "门下省", "审核 · 封驳", "#e8efd2") + '</g>'
    b += '<g data-step="2">' + box(648, 238, 216, 104, "尚书省", "执行政令", "#dbe9f2") + '</g>'
    # 流转箭头
    b += arrow(n, [(430,170),(300,205),(230,232)])
    b += arrow(n, [(312,290),(366,290)])
    b += arrow(n, [(588,290),(642,290)])
    b += arrow(n, [(480,238),(480,178)], "#7a8b4f")   # 封驳回奏
    b += T(508, 212, "封驳回奏", 18, "start", "#5d6e38", "bold")
    b += arrow(n, [(756,342),(756,398)])
    # 六部
    depts = [("吏部","官员任免"),("户部","户籍赋税"),("礼部","礼仪科举"),
              ("兵部","军事"),("刑部","司法刑狱"),("工部","工程营造")]
    b += '<g data-step="3">'
    b += f'<path d="M118,398 H858" stroke="#8a5a2b" stroke-width="5" stroke-linecap="round"/>'
    for i, (name, sub) in enumerate(depts):
        x = 52 + i*148
        b += f'<path d="M{x+66},398 V428" stroke="#8a5a2b" stroke-width="4"/>'
        b += box(x, 428, 132, 92, name, sub, "#fff6df", tsize=24)
    b += '</g>'
    b += T(480, 552, "六部分理政务 → 政令下达地方州县", 20, "middle", "#5a4326", "bold")
    # 制衡标注
    b += ('<g data-step="4"><g class="banner"><rect x="96" y="352" width="430" height="40" rx="12" fill="#fffaf0" opacity=".94" stroke="#7a8b4f" stroke-width="2.5"/>'
          + T(311, 379, "分工合作 · 相互制衡，减少决策失误", 19, "middle", "#4d5e2c", "bold") + '</g></g>')
    # 政令卷轴动画
    b += ('<g class="an" style="animation:m2k3 1.7s ease-in-out infinite alternate">'
          '<rect x="168" y="196" width="54" height="30" rx="8" fill="#fffaf0" stroke="#b3392e" stroke-width="3"/>'
          + T(195, 219, "诏令", 17, "middle", "#8c2b1d", "bold") + '</g>')
    b += legend(52, 96, [("dash", "#8a5a2b", "政令流转"), ("box", "#e8efd2", "审核把关")], 218)
    b += T(905, 575, "流程示意图", 17, "end", "#7a6440")
    b += hot(n,0,204,222)+hot(n,1,480,222)+hot(n,2,756,222)+hot(n,3,480,410)+hot(n,4,640,140)
    return frame(n, "三省六部制 · 政令如何流转", "隋确立、唐完善：草拟—审核—执行，分工而制衡", b, defs)

# ---------------- 3 长安平面 ----------------
def m3():
    n = 3
    defs = bgdef(n, "#f6ecd4", "#e6d3a8") + ('<linearGradient id="m3-lake" x1="0" y1="0" x2="0" y2="1">'
          '<stop offset="0" stop-color="#a8cfdd"/><stop offset="1" stop-color="#6fa8bf"/></linearGradient>')
    halo = 'style="paint-order:stroke" stroke="#f7ecd2" stroke-width="5"'
    b = ""
    # 城墙（右移，图例在墙外左栏，不压城墙）
    b += '<rect x="212" y="104" width="656" height="452" rx="10" fill="#eeddb4" stroke="#8a6d45" stroke-width="10"/>'
    b += '<rect x="212" y="104" width="656" height="452" rx="10" fill="none" stroke="#c8a86a" stroke-width="3" stroke-dasharray="16 8"/>'
    # 里坊网格（step1）：8 列，中间两列为朱雀大街
    b += '<g data-step="1">'
    for row in range(6):
        for col in range(8):
            x = 230 + col*78; y = 252 + row*48
            if col in (3, 4):
                continue
            if (row, col) in [(1,1),(1,6)]:
                continue
            if row == 5 and col >= 6:
                continue
            fill = "#f3e2b8" if (row+col) % 2 else "#ecd9ac"
            b += f'<rect x="{x}" y="{y}" width="68" height="38" rx="5" fill="{fill}" stroke="#b99b6b" stroke-width="2"/>'
            b += f'<path d="M{x+8},{y+19} H{x+60}" stroke="#cbb27e" stroke-width="2"/>'
    b += T(300, 486, "里坊（住宅区）", 19, "middle", "#7a5c33", "bold", halo)
    b += '</g>'
    # 朱雀大街（step0）
    b += ('<g data-step="0"><rect x="508" y="210" width="64" height="346" fill="#fff3d6" stroke="#c8a86a" stroke-width="3"/>'
          '<path class="an" style="animation:m3k1 1.2s linear infinite" d="M540,222 V540" stroke="#c8432b" '
          'stroke-width="5" stroke-dasharray="14 11" stroke-linecap="round"/></g>')
    b += T(540, 404, "朱雀", 20, "middle", "#8c2b1d", "bold", halo)
    b += T(540, 430, "大街", 20, "middle", "#8c2b1d", "bold", halo)
    b += T(540, 456, "中轴线", 17, "middle", "#8c2b1d", "bold", halo)
    # 宫城皇城
    b += ('<g data-step="0"><rect x="428" y="104" width="224" height="62" fill="#e8c98f" stroke="#8a6d45" stroke-width="4"/>'
          '<rect x="428" y="166" width="224" height="44" fill="#f0d9a8" stroke="#8a6d45" stroke-width="3"/>'
          + T(540, 144, "宫城（太极宫）", 21, "middle", "#5a4326", "bold")
          + T(540, 196, "皇城（官署）", 19, "middle", "#5a4326", "bold") + '</g>')
    # 大明宫（step3）东北
    b += ('<g data-step="3"><path d="M700,104 H868 V196 H748 Q700,160 700,104 Z" fill="#e2c184" stroke="#8a6d45" stroke-width="4"/>'
          '<path d="M764,146 L802,114 L840,146 Z" fill="#b3392e"/>'
          '<rect x="772" y="146" width="60" height="24" fill="#f6e3bd" stroke="#8a6d45" stroke-width="2"/>'
          + T(802, 192, "大明宫", 21, "middle", "#5a4326", "bold") + '</g>')
    # 东西市（step2）：字在框下空行，不压格子
    for cx, name in [(342, "西市"), (738, "东市")]:
        b += f'<g data-step="2"><rect x="{cx-56}" y="296" width="112" height="74" rx="8" fill="#f8dcc0" stroke="#c46a3a" stroke-width="4"/>'
        for i in range(3):
            for j in range(2):
                b += (f'<rect x="{cx-44+i*32}" y="{304+j*32}" width="24" height="22" rx="3" '
                      f'fill="#fff6df" stroke="#c46a3a" stroke-width="2"/>')
        b += T(cx, 392, name, 22, "middle", "#8c451f", "bold", halo) + '</g>'
    b += T(300, 240, "坊市分明", 18, "middle", "#7a6440", "bold", halo)
    b += T(780, 240, "市设市令管理", 18, "middle", "#7a6440", "bold", halo)
    # 曲江（step4）东南
    b += ('<g data-step="4"><path d="M706,470 Q766,440 830,466 Q852,510 802,542 Q726,554 700,522 Q686,494 706,470 Z" '
          'fill="url(#m3-lake)" stroke="#4f8fb5" stroke-width="3"/>'
          '<path class="an" style="animation:m3k5 2.2s ease-in-out infinite alternate" d="M724,508 Q762,494 800,508" '
          'fill="none" stroke="#eaf6fa" stroke-width="5" stroke-linecap="round"/>'
          + T(772, 492, "曲江池", 21, "middle", "#245d7d", "bold", halo) + '</g>')
    # 城门（字在墙下，图注移左下不相压）
    for x, name in [(342,"安化门"),(540,"明德门"),(738,"启夏门")]:
        b += f'<rect x="{x-24}" y="544" width="48" height="24" fill="#8a6d45"/>'
        b += T(x, 590, name, 17, "middle", "#5a4326", "bold")
    b += T(232, 132, "外郭城", 19, "start", "#7a5c33", "bold", halo)
    b += legend(36, 104, [("box", "#f3e2b8", "里坊"), ("box", "#f8dcc0", "市"), ("box", "#a8cfdd", "曲江")], 156)
    b += compass(916, 140, n)
    b += T(36, 590, "平面示意图 · 非比例尺", 16, "start", "#7a6440")
    b += hot(n,0,540,238)+hot(n,1,300,442)+hot(n,2,738,282)+hot(n,3,802,214)+hot(n,4,772,452)
    return frame(n, "唐长安城平面", "百万人口的国际都市：中轴对称，坊市分明", b, defs)

# ---------------- 4 安史藩镇 ----------------
def m4():
    n = 4
    defs = bgdef(n) + ('<radialGradient id="m4-tang"><stop offset="0" stop-color="#e9d79e"/>'
                       '<stop offset="1" stop-color="#d3b96f"/></radialGradient>')
    b = ""
    # 唐疆域示意轮廓
    terr = ("M150,190 Q300,110 520,118 Q720,110 812,190 Q860,290 790,360 Q830,450 720,512 "
            "Q520,556 330,528 Q170,520 128,420 Q96,300 150,190 Z")
    b += f'<path d="{terr}" fill="url(#m4-tang)" stroke="#a98a5f" stroke-width="3.5"/>'
    for (x, y, s) in [(215,300,1),(250,420,.9),(650,450,.8)]:
        b += (f'<path d="M{x-36*s},{y} L{x},{y-40*s} L{x+36*s},{y}" fill="none" stroke="#9a7c4c" '
              f'stroke-width="4" stroke-linecap="round" opacity=".6"/>')
    # step0 盛世：统一色 + 节度使镇
    towns = [(700,168,"范阳"),(772,205,"平卢"),(610,205,"河东"),(430,190,"朔方"),
             (250,250,"陇右"),(330,205,"河西"),(300,420,"剑南"),(560,470,"岭南")]
    b += '<g data-step="0">'
    for x, y, name in towns:
        b += city(x, y, name, 13, -8, "start", 6, "#7a8b4f", 18)
    b += ('<rect x="120" y="96" width="300" height="46" rx="13" fill="#fffaf0" opacity=".94" stroke="#7a8b4f" stroke-width="3"/>'
          + T(270, 127, "开元盛世 · 边镇节度使布防", 19, "middle", "#4d5e2c", "bold") + '</g>')
    b += city(415, 300, "长安", -14, 6, "end", 9)
    b += city(520, 315, "洛阳", 14, 26, "start", 8)
    # step1 叛乱路线
    b += '<g data-step="1">'
    b += route(n, [(700,168),(612,258),(520,315)], "#c0392b", 9)
    b += route(n, [(520,315),(415,300)], "#c0392b", 9)
    b += T(640, 240, "755 安禄山范阳起兵", 20, "middle", "#8c2b1d", "bold",
           'style="paint-order:stroke" stroke="#f7ecd2" stroke-width="5"')
    b += T(468, 272, "两京失守", 19, "middle", "#8c2b1d", "bold",
           'style="paint-order:stroke" stroke="#f7ecd2" stroke-width="5"')
    b += '</g>'
    # step2 藩镇色块
    fanzhen = [(640,180,150,86,"#d98c7a","卢龙·成德·魏博"),(470,230,150,80,"#a8bf8a","河东等镇"),
               (250,270,160,86,"#93b5c9","陇右·朔方"),(520,350,170,84,"#d9bd7a","淮西·淄青等"),
               (290,400,170,84,"#b49ac9","剑南等镇"),(560,445,170,70,"#8fc0ae","岭南等镇")]
    b += '<g data-step="2">'
    for x, y, w, h, col, name in fanzhen:
        b += (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{col}" opacity=".78" '
              f'stroke="#fff8e7" stroke-width="3"/>'
              + T(x+w/2, y+h/2+7, name, 18, "middle", "#43301c", "bold"))
    b += T(480, 150, "763 平叛后：内地遍设藩镇，兵财之权下移", 20, "middle", "#6d3b1f", "bold",
           'style="paint-order:stroke" stroke="#f7ecd2" stroke-width="5"')
    b += '</g>'
    # step3 黄巢与唐亡
    b += '<g data-step="3">'
    b += route(n, [(650,430),(560,380),(470,340),(415,300)], "#7a2d6e", 8, "12 9", 1.3)
    b += T(585, 442, "875 黄巢起义转战南北", 20, "middle", "#5d2154", "bold",
           'style="paint-order:stroke" stroke="#f7ecd2" stroke-width="5"')
    b += ('<rect x="560" y="96" width="330" height="48" rx="13" fill="#3a2c1c" opacity=".92"/>'
          + T(725, 128, "907 朱温废唐 → 五代十国", 20, "middle", "#f7ecd2", "bold") + '</g>')
    # 时间轴
    b += '<path d="M110,562 H850" stroke="#8a6d45" stroke-width="5" stroke-linecap="round"/>'
    for x, yr, lab in [(150,"713","开元"),(360,"755","安史之乱"),(545,"763","藩镇割据"),(700,"875","黄巢起义"),(835,"907","唐亡")]:
        b += f'<circle cx="{x}" cy="562" r="9" fill="#b3392e" stroke="#fff8e7" stroke-width="3"/>'
        b += T(x, 540, yr, 18, "middle", "#8c2b1d", "bold")
        b += T(x, 590, lab, 17, "middle", "#5a4326")
    b += compass(884, 110, n)
    b += T(52, 575, "示意图", 17, "start", "#7a6440")
    b += hot(n,0,270,158)+hot(n,1,700,140)+hot(n,2,480,182)+hot(n,3,725,160)
    return frame(n, "安史之乱与藩镇割据", "755 → 907：由盛转衰的四阶段（点选下方步骤）", b, defs)

# ---------------- 5 民族交往 ----------------
def m5():
    n = 5
    defs = bgdef(n) + ('<linearGradient id="m5-plateau" x1="0" y1="0" x2="0" y2="1">'
                       '<stop offset="0" stop-color="#d9c493"/><stop offset="1" stop-color="#b89a63"/></linearGradient>')
    b = ""
    b += '<path d="M70,150 Q330,92 620,112 Q830,120 900,220 L900,552 L80,552 Q52,330 70,150 Z" fill="#e7d29a" stroke="#a98a5f" stroke-width="3"/>'
    # 青藏高原
    b += ('<path d="M110,360 Q260,300 430,330 Q520,380 470,470 Q380,545 220,530 Q110,500 110,360 Z" '
          'fill="url(#m5-plateau)" stroke="#9a7c4c" stroke-width="3" opacity=".95"/>')
    for (x, y, s) in [(190,420,1),(285,395,.85),(380,430,.9),(240,480,.75)]:
        b += (f'<path d="M{x-38*s},{y} L{x},{y-44*s} L{x+38*s},{y}" fill="none" stroke="#7a5c33" '
              f'stroke-width="4.5" stroke-linecap="round"/>'
              f'<path d="M{x-12*s},{y-30*s} L{x},{y-44*s} L{x+12*s},{y-30*s}" fill="#fffaf0"/>')
    b += T(290, 352, "吐蕃（青藏高原）", 21, "middle", "#5a4326", "bold")
    # 天山与塔里木
    b += '<path d="M150,215 Q330,165 520,205" fill="none" stroke="#9a7c4c" stroke-width="9" stroke-linecap="round" opacity=".7"/>'
    b += T(330, 180, "天山", 20, "middle", "#7a5c33", "bold")
    b += '<ellipse cx="320" cy="272" rx="150" ry="42" fill="#e2c184" opacity=".8"/>'
    b += T(320, 280, "塔里木盆地", 18, "middle", "#8a6d45")
    b += river([(560,330),(700,318),(850,340)], "#4f8fb5", 7)
    b += T(760, 306, "黄河", 18, "middle", "#245d7d", "bold")
    # 文成公主路线 step0
    b += '<g data-step="0">'
    b += route(n, [(700,345),(610,360),(520,392),(430,430),(345,468)], "#c8432b", 8)
    b += T(548, 420, "641 文成公主入藏", 20, "middle", "#8c2b1d", "bold",
           'style="paint-order:stroke" stroke="#f7ecd2" stroke-width="5"')
    b += '</g>'
    b += city(700, 345, "长安", 15, -10, "start", 9)
    b += city(345, 468, "逻些", -14, 28, "end", 8)
    # 交融标注 step1
    b += ('<g data-step="1"><rect x="96" y="96" width="392" height="50" rx="13" fill="#fffaf0" opacity=".94" stroke="#c8432b" stroke-width="3"/>'
          + T(292, 129, "带去技术 · 历法 · 佛教，唐蕃“和同为一家”", 19, "middle", "#8c2b1d", "bold") + '</g>')
    # 安西 step2 / 北庭 step3
    b += '<g data-step="2"><circle class="an" style="animation:m5k2 1.8s ease-in-out infinite alternate" cx="268" cy="258" r="42" fill="#2e8b6e" opacity=".28"/></g>'
    b += city(268, 258, "安西都护府（龟兹）", 0, 52, "middle", 8, "#1f6b52", 19)
    b += '<g data-step="3"><circle class="an" style="animation:m5k2 1.8s ease-in-out infinite alternate" cx="452" cy="196" r="42" fill="#2e6ea3" opacity=".28"/></g>'
    b += city(452, 196, "北庭都护府（庭州）", 0, -26, "middle", 8, "#245d7d", 19)
    b += T(360, 150, "分治天山南北 · 丝绸之路畅通", 19, "middle", "#4d5e2c", "bold")
    # 会盟碑 step4：碑体小图
    b += ('<g data-step="4"><rect x="716" y="392" width="196" height="138" rx="14" fill="#fffaf0" opacity=".95" stroke="#8a6d45" stroke-width="3"/>'
          '<path d="M786,420 Q814,402 842,420 L842,492 L786,492 Z" fill="#cbb27e" stroke="#7a5c33" stroke-width="3"/>'
          '<path d="M796,436 H832 M796,454 H832 M796,472 H824" stroke="#7a5c33" stroke-width="3" stroke-linecap="round"/>'
          + T(814, 520, "823 唐蕃会盟碑", 18, "middle", "#5a4326", "bold") + '</g>')
    b += legend(52, 448, [("dash", "#c8432b", "和亲路线"), ("dot", "#1f6b52", "都护府治所")], 226)
    b += compass(884, 104, n)
    b += T(905, 575, "示意图 · 非比例尺", 17, "end", "#7a6440")
    b += hot(n,0,520,392)+hot(n,1,292,162)+hot(n,2,268,216)+hot(n,3,452,238)+hot(n,4,814,404)
    return frame(n, "民族交往与交融", "和亲、册封、都护府、互市：开明的民族政策", b, defs)

# ---------------- 6 中外交流 ----------------
def m6():
    n = 6
    defs = bgdef(n) + ('<linearGradient id="m6-sea" x1="0" y1="0" x2="1" y2="1">'
                       '<stop offset="0" stop-color="#c3dde8"/><stop offset="1" stop-color="#7fb2c4"/></linearGradient>')
    b = ""
    b += '<rect x="40" y="92" width="880" height="464" rx="16" fill="url(#m6-sea)"/>'
    # 陆地：唐（中）天竺（西）新罗/日本（东）
    b += ('<path d="M330,120 Q520,96 640,160 Q700,250 640,350 Q660,470 540,540 L360,540 Q300,430 330,330 Q290,210 330,120 Z" '
          'fill="#e7d29a" stroke="#a98a5f" stroke-width="3"/>')
    b += T(500, 210, "唐", 34, "middle", "#7a5c33", "bold")
    b += ('<path d="M70,220 Q190,180 280,250 Q300,380 210,470 Q120,520 76,430 Q52,310 70,220 Z" '
          'fill="#dcc48e" stroke="#a98a5f" stroke-width="3"/>')
    b += T(172, 330, "天竺", 26, "middle", "#7a5c33", "bold")
    # 日本列岛
    for (x, y, rx, ry, rot) in [(806,300,26,52,-24),(848,222,22,44,-30),(872,152,18,36,-34)]:
        b += f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#dcc48e" stroke="#a98a5f" stroke-width="3" transform="rotate({rot} {x} {y})"/>'
    b += T(850, 368, "日本", 23, "middle", "#7a5c33", "bold")
    b += '<ellipse cx="718" cy="252" rx="34" ry="48" fill="#dcc48e" stroke="#a98a5f" stroke-width="3" transform="rotate(-18 718 252)"/>'
    b += T(718, 322, "新罗", 20, "middle", "#7a5c33", "bold")
    # 海浪
    for (x, y) in [(120,140),(250,140),(700,430),(780,470),(120,520),(700,140)]:
        b += (f'<path class="an" style="animation:m6k5 2.4s ease-in-out infinite alternate" '
              f'd="M{x},{y} q16,-12 32,0 q16,12 32,0" fill="none" stroke="#eaf6fa" stroke-width="4" stroke-linecap="round"/>')
    b += city(505, 300, "长安", -14, -12, "end", 9)
    b += city(612, 392, "扬州", 14, 6, "start", 7)
    b += city(392, 262, "高昌", 0, -18, "middle", 6, "#7a8b4f", 18)
    b += city(205, 382, "那烂陀寺", 0, 34, "middle", 7, "#7a4fa3", 18)
    b += city(806, 300, "奈良", -16, 6, "end", 7, "#2e6ea3", 18)
    # 玄奘西行 step0 / 归国 step1
    b += '<g data-step="0">' + route(n, [(505,300),(452,278),(392,262),(300,300),(205,382)], "#c8432b", 8) + '</g>'
    b += T(352, 330, "玄奘西行 627", 20, "middle", "#8c2b1d", "bold",
           'style="paint-order:stroke" stroke="#f7ecd2" stroke-width="5"')
    b += '<g data-step="1">' + route(n, [(205,410),(320,452),(430,392),(505,322)], "#d97b29", 7, "10 9", 1.3)
    b += T(350, 486, "645 携经归国 · 译经 · 《大唐西域记》", 19, "middle", "#9c5510", "bold",
           'style="paint-order:stroke" stroke="#f7ecd2" stroke-width="5"') + '</g>'
    # 鉴真东渡 step2
    b += '<g data-step="2">' + route(n, [(612,392),(668,420),(736,398),(806,318)], "#2e6ea3", 8)
    b += T(706, 452, "鉴真东渡 753 到达日本", 20, "middle", "#1f4f73", "bold",
           'style="paint-order:stroke" stroke="#eaf6fa" stroke-width="5"') + '</g>'
    # 遣唐使 step3（日本→唐）
    b += '<g data-step="3">' + route(n, [(848,240),(760,300),(672,362),(612,392),(545,332),(505,300)], "#2e8b6e", 8)
    b += T(742, 262, "遣唐使来唐学习", 20, "middle", "#1f6b52", "bold",
           'style="paint-order:stroke" stroke="#eaf6fa" stroke-width="5"') + '</g>'
    # 成果 step4
    b += ('<g data-step="4"><rect x="70" y="96" width="430" height="50" rx="13" fill="#fffaf0" opacity=".95" stroke="#7a8b4f" stroke-width="3"/>'
          + T(285, 129, "制度 · 文字 · 建筑 · 佛学双向传播", 20, "middle", "#4d5e2c", "bold") + '</g>')
    b += legend(52, 448, [("dash", "#c8432b", "玄奘西行"), ("dash", "#2e6ea3", "鉴真东渡"), ("dash", "#2e8b6e", "遣唐使")], 224)
    b += compass(884, 104, n)
    b += T(905, 575, "示意图 · 非比例尺", 17, "end", "#2e6379")
    b += hot(n,0,392,226)+hot(n,1,430,428)+hot(n,2,736,362)+hot(n,3,848,200)+hot(n,4,285,162)
    return frame(n, "中外文化交流", "陆上丝路与海上航线：有人来学习，也有人去传法", b, defs)

# ---------------- 7 赵州桥 ----------------
def m7():
    n = 7
    defs = bgdef(n, "#f4ead0", "#e2d0a4") + (
        '<linearGradient id="m7-stone" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0" stop-color="#d8c9a8"/><stop offset="1" stop-color="#a8946f"/></linearGradient>'
        '<linearGradient id="m7-water" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0" stop-color="#8fc3d4"/><stop offset="1" stop-color="#4f8fb5"/></linearGradient>')
    b = ""
    # 远山与河岸
    b += '<path d="M40,300 Q180,190 340,262 Q520,170 700,252 Q840,196 920,282 L920,360 L40,360 Z" fill="#c9bd8f" opacity=".65"/>'
    b += '<path d="M40,430 L920,430 L920,560 L40,560 Z" fill="url(#m7-water)"/>'
    b += T(112, 512, "洨河", 23, "middle", "#eaf6fa", "bold")
    # 水流
    for y in (462, 492, 524):
        b += (f'<path class="an" style="animation:m7k1 1.1s linear infinite" d="M60,{y} H900" fill="none" '
              f'stroke="#eaf6fa" stroke-width="4" stroke-dasharray="26 20" stroke-linecap="round" opacity=".8"/>')
    # 桥台（step2）先画，位于两端
    b += '<g data-step="2">'
    for x in (84, 812):
        b += f'<path d="M{x},330 L{x+64},330 L{x+76},452 L{x-12},452 Z" fill="#9a8560" stroke="#6d5636" stroke-width="3"/>'
        for yy in (362, 392, 422):
            b += f'<path d="M{x-4},{yy} H{x+70}" stroke="#6d5636" stroke-width="2.5"/>'
    b += T(116, 486, "桥台", 19, "middle", "#43301c", "bold",
           'style="paint-order:stroke" stroke="#eaf6fa" stroke-width="4"')
    b += T(844, 486, "桥台", 19, "middle", "#43301c", "bold",
           'style="paint-order:stroke" stroke="#eaf6fa" stroke-width="4"')
    b += '</g>'
    # 桥身侧面（敞肩拱面，evenodd 挖拱洞）step0/1 叠加高亮在后
    outer = "M120,318 Q480,238 840,318 L840,448 L120,448 Z"
    main_hole = "M250,448 A230,148 0 0 1 710,448 Z"
    small = ""
    for cx, cy, r in [(186,378,27),(272,334,22),(688,334,22),(774,378,27)]:
        small += f"M{cx-r},{cy} A{r},{r} 0 1 0 {cx+r},{cy} A{r},{r} 0 1 0 {cx-r},{cy} Z "
    b += (f'<path d="{outer} {main_hole} {small}" fill="url(#m7-stone)" fill-rule="evenodd" '
          f'stroke="#6d5636" stroke-width="3.5"/>')
    # 石砌横缝
    for yy in (352, 388, 420):
        b += f'<path d="M126,{yy} Q480,{yy-34} 834,{yy}" fill="none" stroke="#8a7550" stroke-width="2" opacity=".55"/>'
    # 拱券：28 道券石示意（step0）
    b += '<g data-step="0">'
    b += '<path d="M250,448 A230,148 0 0 1 710,448" fill="none" stroke="#6d5636" stroke-width="5"/>'
    b += '<path d="M232,448 A248,164 0 0 1 728,448" fill="none" stroke="#6d5636" stroke-width="3.5"/>'
    for i in range(29):
        a = math.pi - i*math.pi/28
        x1 = 480 + 230*math.cos(a); y1 = 448 - 148*math.sin(a)
        x2 = 480 + 248*math.cos(a); y2 = 448 - 164*math.sin(a)
        b += f'<path d="M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}" stroke="#6d5636" stroke-width="2.5"/>'
    b += T(480, 372, "主拱 · 28 道拱券并列砌筑（示意）", 20, "middle", "#5a4326", "bold",
           'style="paint-order:stroke" stroke="#f4ead0" stroke-width="5"')
    b += '</g>'
    # 敞肩小拱高亮与泄洪箭头（step1）
    b += '<g data-step="1">'
    for cx, cy, r in [(186,378,27),(272,334,22),(688,334,22),(774,378,27)]:
        b += (f'<circle class="an" style="animation:m7k4 1.5s ease-in-out infinite alternate" cx="{cx}" cy="{cy}" '
              f'r="{r+5}" fill="none" stroke="#c8432b" stroke-width="4"/>')
        b += arrow(n, [(cx-34,cy),(cx+30,cy)], "#2e6ea3", 5)
    b += T(226, 300, "敞肩小拱 ×4", 20, "middle", "#8c2b1d", "bold",
           'style="paint-order:stroke" stroke="#f4ead0" stroke-width="5"')
    b += T(734, 300, "洪水期泄洪 · 减重", 20, "middle", "#8c2b1d", "bold",
           'style="paint-order:stroke" stroke="#f4ead0" stroke-width="5"')
    b += '</g>'
    # 桥面（伪 3D 纵深）与栏板望柱（step3）
    b += ('<path d="M120,318 Q480,238 840,318 L884,276 Q524,198 164,276 Z" fill="#e6d8b4" stroke="#6d5636" stroke-width="3"/>')
    b += '<path d="M840,318 L884,276 L884,404 L840,448 Z" fill="#b3a07a" stroke="#6d5636" stroke-width="3"/>'
    b += '<g data-step="3">'
    # 后侧栏杆（偏移）
    b += '<path d="M164,262 Q524,186 884,262" fill="none" stroke="#7a6440" stroke-width="5"/>'
    # 前侧栏板望柱：沿桥面曲线取点
    pts = []
    for i in range(15):
        t = i/14
        x = (1-t)**2*120 + 2*(1-t)*t*480 + t*t*840
        y = (1-t)**2*318 + 2*(1-t)*t*238 + t*t*318
        pts.append((x, y))
    rail = "M" + " L".join(f"{x:.0f},{y-40:.0f}" for x, y in pts)
    b += f'<path d="{rail}" fill="none" stroke="#6d5636" stroke-width="6" stroke-linecap="round"/>'
    for i in range(len(pts)-1):
        x1, y1 = pts[i]; x2, y2 = pts[i+1]
        b += (f'<path d="M{x1:.0f},{y1-6:.0f} L{x2:.0f},{y2-6:.0f} L{x2:.0f},{y2-34:.0f} L{x1:.0f},{y1-34:.0f} Z" '
              f'fill="#d8c9a8" stroke="#8a7550" stroke-width="2" opacity=".92"/>')
    for x, y in pts:
        b += (f'<rect x="{x-5:.0f}" y="{y-48:.0f}" width="10" height="48" rx="3" fill="#cbb98f" stroke="#6d5636" stroke-width="2"/>'
              f'<circle cx="{x:.0f}" cy="{y-54:.0f}" r="8" fill="#b3392e" stroke="#fff8e7" stroke-width="2"/>')
    b += T(480, 196, "栏板与望柱", 20, "middle", "#5a4326", "bold",
           'style="paint-order:stroke" stroke="#f4ead0" stroke-width="5"')
    b += '</g>'
    # 尺寸标注（step4）
    b += '<g data-step="4">'
    b += ('<path d="M250,500 H710 M250,488 V512 M710,488 V512" stroke="#43301c" stroke-width="3.5"/>'
          + T(480, 494, "净跨径 37.02 米", 21, "middle", "#43301c", "bold",
              'style="paint-order:stroke" stroke="#eaf6fa" stroke-width="6"'))
    b += ('<path d="M480,300 V448 M466,300 H494 M466,448 H494" stroke="#8c2b1d" stroke-width="3.5" stroke-dasharray="8 6"/>'
          + T(480, 428, "矢高 7.23 米", 20, "middle", "#8c2b1d", "bold",
              'style="paint-order:stroke" stroke="#f4ead0" stroke-width="6"'))
    b += ('<rect x="596" y="96" width="330" height="50" rx="13" fill="#fffaf0" opacity=".95" stroke="#8a6d45" stroke-width="3"/>'
          + T(761, 129, "隋 · 李春设计 · 全长 64.40 米", 20, "middle", "#5a4326", "bold") + '</g>')
    b += legend(52, 96, [("line", "#6d5636", "拱券券石"), ("line", "#c8432b", "敞肩小拱"), ("line", "#2e6ea3", "水流方向")], 232)
    b += T(905, 575, "示意复原 · 非测绘图", 17, "end", "#eaf6fa")
    b += hot(n,0,480,332)+hot(n,1,226,352)+hot(n,2,116,408)+hot(n,3,480,228)+hot(n,4,761,162)
    return frame(n, "赵州桥 · 敞肩石拱桥", "世界上现存最古老的石拱桥：大拱之上开小拱", b, defs)

# 真实地形版覆盖（map_overrides）
from map_overrides import m1 as _rm1, m4 as _rm4, m5 as _rm5, m6 as _rm6
m1, m4, m5, m6 = _rm1, _rm4, _rm5, _rm6
from bridge3d import stage_html as _bridge_html
_m7_svg = m7
def m7():
    return _bridge_html()
MODULES = {
    1: dict(title="大运河四段点亮", stage=m1(), steps=[
        ("洛阳为中心", "605 年起，隋炀帝征发民力开凿大运河，以洛阳为中心向南北延伸。"),
        ("永济渠", "北段永济渠由洛阳北达涿郡（今北京一带），连通海河水系。"),
        ("通济渠", "通济渠由洛阳东南至淮安，沟通黄河与淮河。"),
        ("邗沟", "邗沟由淮安南至江都（今扬州），沟通淮河与长江。"),
        ("江南河", "江南河由江都渡江至余杭（今杭州），沟通长江与钱塘江。"),
        ("贯通五水系", "四段连通海河、黄河、淮河、长江、钱塘江五大水系，全长两千多千米，促进南北经济文化交流。"),
    ], note="真实地形底图（Natural Earth+DEM）：城市按经纬度落点，河道走向为教学示意。"),
    2: dict(title="三省六部政令流转", stage=m2(), steps=[
        ("中书草拟", "中书省根据皇帝意旨草拟诏令，是政令的起草环节。"),
        ("门下审核", "门下省审核诏令，有不当之处可以封驳、退回重议。"),
        ("尚书执行", "审核通过后交尚书省执行，政令进入落实环节。"),
        ("六部分工", "尚书省下设吏、户、礼、兵、刑、工六部，分理官员、赋税、礼仪、军事、司法与工程。"),
        ("分工制衡", "三省分工合作、相互制衡，既提高效率，也减少决策失误，皇权在制度内运行。"),
    ], note="流程示意图：封驳回奏为门下省的重要职权。"),
    3: dict(title="长安坊市平面", stage=m3(), steps=[
        ("中轴与宫城", "宫城、皇城居北，朱雀大街纵贯南北构成中轴线，全城布局整齐对称。"),
        ("里坊", "居民住宅区称“坊”，坊有坊墙、坊门，夜间关闭，便于管理。"),
        ("东西两市", "商业区称“市”，东市、西市商铺林立，胡商云集，设市令管理交易。"),
        ("大明宫", "城东北的大明宫是唐后期政治中心，含元殿气势恢宏。"),
        ("曲江池", "城东南曲江池为游览胜地，折射盛世长安的繁华生活。"),
    ], note="平面示意图：坊格数量与位置经简化，非测绘复原图。"),
    4: dict(title="安史之乱到唐亡", stage=m4(), steps=[
        ("开元盛世", "唐玄宗前期政治清明、经济繁荣，但边镇节度使拥兵自重，外重内轻。"),
        ("安史叛乱", "755 年安禄山在范阳起兵，攻占洛阳、长安，战火延续八年，北方经济严重受损。"),
        ("藩镇割据", "763 年平叛后内地遍设藩镇，藩镇掌握兵权、财权，中央权威大为削弱。"),
        ("黄巢与唐亡", "875 年黄巢起义沉重打击唐朝统治；907 年朱温废唐建后梁，五代十国开始。"),
    ], note="真实地形底图：藩镇色块为教学示意，非历史疆界测绘。"),
    5: dict(title="文成公主与都护府", stage=m5(), steps=[
        ("文成入藏", "641 年文成公主入藏与松赞干布联姻，唐蕃关系日益密切。"),
        ("交融一家", "文成公主带去手工技术、历法与佛教经典；710 年金城公主再嫁吐蕃，唐蕃“和同为一家”。"),
        ("安西都护府", "640 年设安西都护府（治龟兹），管理西域天山以南地区。"),
        ("北庭都护府", "702 年设北庭都护府（治庭州），与安西分治天山南北，丝绸之路畅通。"),
        ("唐蕃会盟碑", "823 年唐蕃会盟立碑，约定互不侵犯，是汉藏友好交往的历史见证。"),
    ], note="真实地形底图：治所按经纬度落点，路线为教学示意。安西都护府设立年份教材作 640 年。"),
    6: dict(title="玄奘 · 鉴真 · 遣唐使", stage=m6(), steps=[
        ("玄奘西行", "627 年玄奘出发，经高昌等地西行天竺，在那烂陀寺研习佛法。"),
        ("携经归国", "645 年玄奘携大量佛经归国主持译经，口述《大唐西域记》。"),
        ("鉴真东渡", "鉴真六次东渡，753 年到达日本（754 年抵奈良），传戒律与唐文化，主持唐招提寺。"),
        ("遣唐使来唐", "日本先后派出十余次遣唐使，留学生、学问僧学习唐的制度、文字、建筑与艺术。"),
        ("双向交流", "制度、文字、建筑、佛学在东亚与南亚之间双向传播，长安成为世界性都市。"),
    ], note="真实地形底图：航线与陆路走向为教学示意，非实际航迹。鉴真到达日本年份教材有 753/754 两种表述。"),
    7: dict(title="赵州桥敞肩拱拆解", stage=m7(), steps=[
        ("主拱拱券", "主拱净跨径 37.02 米、矢高 7.23 米，由 28 道拱券并列砌筑（图中为示意分格）。"),
        ("敞肩小拱", "大拱两肩各开两个小拱，共四个：洪水期增加泄洪、减轻桥身自重、节省石料。"),
        ("桥台", "两端桥台承托拱脚推力，与地基共同把荷载传向两岸。"),
        ("栏板望柱", "桥面两侧栏板与望柱雕刻精美，兼具防护与装饰。"),
        ("李春与尺寸", "隋大业年间（约 605–618 年）工匠李春设计建造，全长 64.40 米，是世界上现存最古老的石拱桥。"),
    ], note="真3D示意复原、非测绘：拖动旋转、滚轮缩放、点部件按钮高亮；净跨径 37.02 米、矢高 7.23 米、全长 64.40 米为通行数据，拱券道数与栏板纹样为教学示意。"),
}
