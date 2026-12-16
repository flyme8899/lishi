# -*- coding: utf-8 -*-
"""历史七年级下册第15—23课互动模块（原创示意图，无外部素材）。"""

INK = "#33261a"; RED = "#b03a2e"; GOLD = "#c9971c"; TEAL = "#1f7a6d"; BLUE = "#2e5f8a"; PAPER = "#fff8e6"


def T(x, y, s, sz=20, c=INK, a="middle", w=700, extra=""):
    sz = max(17, sz)
    lines = str(s).split("\n")
    if len(lines) == 1:
        return f'<text x="{x}" y="{y}" font-size="{sz}" fill="{c}" text-anchor="{a}" font-weight="{w}" {extra}>{s}</text>'
    tsp = "".join(f'<tspan x="{x}" dy="{0 if i == 0 else sz + 4}">{ln}</tspan>' for i, ln in enumerate(lines))
    return f'<text x="{x}" y="{y}" font-size="{sz}" fill="{c}" text-anchor="{a}" font-weight="{w}" {extra}>{tsp}</text>'


def R(x, y, w, h, fill="#fffdf4", rx=14, stroke="#a98a56", sw=2, op=1, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" opacity="{op}" {extra}/>'


def P(d, stroke=RED, sw=4, dash="", marker="", fill="none", op=1, anim="", extra=""):
    m = f' marker-end="url(#{marker})"' if marker else ""
    da = f' stroke-dasharray="{dash}"' if dash else ""
    st = f' style="animation:{anim}"' if anim else ""
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"{da}{m}{st} {extra}/>'


def CIRC(x, y, r, fill, stroke="#8a6d3b", sw=2, op=1, extra=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" opacity="{op}" {extra}/>'


def HOT(step, x, y):
    return (f'<circle class="hot" data-step="{step}" cx="{x}" cy="{y}" r="28" fill="rgba(255,255,255,0.03)" '
            f'stroke="{RED}" stroke-width="2.5" stroke-dasharray="6 5"/>'
            + CIRC(x + 20, y - 20, 14, RED, "#fff", 2) + T(x + 20, y - 14, step + 1, 17, "#fff"))


def G(step, inner):
    return f'<g data-step="{step}">{inner}</g>'


def HEAD(n, title, sub=""):
    return (R(28, 22, 560, 58, "rgba(255,253,244,0.92)", 16, "#a98a56", 2)
            + T(52, 60, title, 27, INK, "start", 800)
            + (T(612, 60, sub, 18, "#7a5c2e", "start", 600) if sub else "")
            + R(838, 24, 94, 42, RED, 21, RED, 1) + T(885, 52, "示意图", 20, "#fff"))


def PERSON(x, y, c=BLUE, s=1.0, hat="#2b2b2b"):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<circle cx="0" cy="-26" r="11" fill="#f2c79b" stroke="#8a6d3b" stroke-width="2"/>'
            f'<path d="M-13,-32 Q0,-46 13,-32 L9,-27 L-9,-27 Z" fill="{hat}"/>'
            f'<path d="M-14,28 L-9,-14 Q0,-20 9,-14 L14,28 L4,28 L2,6 L-2,6 L-4,28 Z" fill="{c}" stroke="#5d4a2f" stroke-width="2"/>'
            f'<path d="M-9,-10 L-24,8 M9,-10 L24,8" stroke="{c}" stroke-width="7" stroke-linecap="round"/></g>')


def HOUSE(x, y, w, h, roof="#8a4b2f", wall="#f6e3bd"):
    return (f'<path d="M{x-14},{y} L{x+w/2},{y-42} L{x+w+14},{y} L{x+w-6},{y+4} L{x+6},{y+4} Z" fill="{roof}" stroke="#5d3a22" stroke-width="2"/>'
            + R(x, y, w, h, wall, 4, "#8a6d3b", 2)
            + R(x + w/2 - 15, y + h - 52, 30, 52, "#7a3b2e", 3, "#5d2a20", 2)
            + R(x + 14, y + 18, 30, 30, "#ffe9a8", 3, "#8a6d3b", 2)
            + R(x + w - 44, y + 18, 30, 30, "#ffe9a8", 3, "#8a6d3b", 2))


def TREE(x, y, s=1.0, c="#4d8a4f"):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M0,0 L0,-44" stroke="#7a5230" stroke-width="9" stroke-linecap="round"/>'
            f'<circle cx="-24" cy="-58" r="26" fill="{c}"/><circle cx="24" cy="-58" r="26" fill="{c}"/>'
            f'<circle cx="0" cy="-84" r="30" fill="{c}"/></g>')


def MTN(x, y, w, h, c="#9db8a4"):
    return f'<path d="M{x},{y} L{x+w/2},{y-h} L{x+w},{y} Z" fill="{c}" stroke="#6d8a74" stroke-width="2"/><path d="M{x+w/2-16},{y-h+28} L{x+w/2},{y-h} L{x+w/2+16},{y-h+28} L{x+w/2+5},{y-h+20} L{x+w/2-5},{y-h+28} Z" fill="#fff"/>'


def FLAG(x, y, c, label, sz=19):
    return (P(f"M{x},{y} L{x},{y-74}", "#5d4a2f", 5)
            + f'<path d="M{x},{y-74} L{x+58},{y-62} L{x},{y-48} Z" fill="{c}" stroke="#5d4a2f" stroke-width="2"/>'
            + T(x + 24, y - 56, label, sz, "#fff"))


def LANTERN(x, y, c=RED, s=1.0, anim=""):
    st = f' style="animation:{anim};transform-box:fill-box;transform-origin:top center"' if anim else ""
    return (f'<g transform="translate({x},{y}) scale({s})"{st}><path d="M0,-34 L0,-16" stroke="#7a5c2e" stroke-width="3"/>'
            f'<ellipse cx="0" cy="4" rx="24" ry="20" fill="{c}" stroke="#8a2f24" stroke-width="2"/>'
            f'<path d="M-12,-13 Q-18,4 -12,21 M12,-13 Q18,4 12,21" fill="none" stroke="#f2c14e" stroke-width="2"/>'
            f'<path d="M0,24 L0,42" stroke="{GOLD}" stroke-width="4"/></g>')


def SCROLL(x, y, w, h, lines, fill="#fff6dc"):
    body = R(x, y, w, h, fill, 8, "#a98a56", 2)
    body += CIRC(x + 4, y + h/2, 10, "#c9a86a") + CIRC(x + w - 4, y + h/2, 10, "#c9a86a")
    for i, ln in enumerate(lines):
        body += T(x + w/2, y + 34 + i * 27, ln, 19, INK, "middle", 650)
    return body


def _svg(n, body):
    css = (f".m{n}s text{{font-family:'Noto Sans SC','PingFang SC','Microsoft YaHei',sans-serif}}"
           f"@keyframes m{n}kflow{{to{{stroke-dashoffset:-30}}}}"
           f"@keyframes m{n}kbob{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-9px)}}}}"
           f"@keyframes m{n}kpulse{{0%,100%{{transform:scale(1);opacity:1}}50%{{transform:scale(1.13);opacity:.82}}}}"
           f"@keyframes m{n}ksway{{0%,100%{{transform:rotate(-4deg)}}50%{{transform:rotate(4deg)}}}}"
           f"@keyframes m{n}kspin{{to{{transform:rotate(360deg)}}}}"
           f"@keyframes m{n}kflicker{{0%,100%{{opacity:1}}50%{{opacity:.35}}}}"
           f"@keyframes m{n}kdrift{{0%,100%{{transform:translateX(0)}}50%{{transform:translateX(16px)}}}}")
    defs = (f'<defs>'
            f'<linearGradient id="m{n}-bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff8e6"/><stop offset="1" stop-color="#f0dcb4"/></linearGradient>'
            f'<linearGradient id="m{n}-gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6d67c"/><stop offset="1" stop-color="#c9971c"/></linearGradient>'
            f'<linearGradient id="m{n}-red" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d95f4b"/><stop offset="1" stop-color="#9c2f23"/></linearGradient>'
            f'<linearGradient id="m{n}-teal" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5fb3a1"/><stop offset="1" stop-color="#1f7a6d"/></linearGradient>'
            f'<linearGradient id="m{n}-blue" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fb2d9"/><stop offset="1" stop-color="#2e5f8a"/></linearGradient>'
            f'<linearGradient id="m{n}-sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bfe0ea"/><stop offset="1" stop-color="#7fb8cf"/></linearGradient>'
            f'<marker id="m{n}-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 Z" fill="{RED}"/></marker>'
            f'<marker id="m{n}-arrb" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 Z" fill="{BLUE}"/></marker>'
            f'</defs>')
    frame = (f'<rect x="4" y="4" width="952" height="592" rx="22" fill="url(#m{n}-bg)" stroke="#a98a56" stroke-width="3"/>'
             f'<rect x="18" y="18" width="924" height="564" rx="16" fill="none" stroke="#d8bd8a" stroke-width="2" stroke-dasharray="3 7"/>')
    return f'<svg class="m{n}s" viewBox="0 0 960 600" role="img" aria-label="第{n}课互动示意图"><style>{css}</style>{defs}{frame}{body}</svg>'


def _box(x, y, w, h, title, sub, fill, tc="#fff", sz=23):
    return R(x, y, w, h, fill, 14, "#7a5c2e", 2) + T(x + w/2, y + h/2 - 2, title, sz, tc) + (T(x + w/2, y + h/2 + 27, sub, 17, tc, "middle", 600) if sub else "")


# ---------- 15 废相：权力流向对比 ----------
def _s15():
    b = HEAD(15, "废丞相 · 权力流向对比", "唐宋 ↔ 明")
    b += R(42, 104, 408, 428, "#fdf3da", 18, "#b98d4f", 2) + R(510, 104, 408, 428, "#fdeee4", 18, "#b98d4f", 2)
    b += T(246, 140, "唐宋：经丞相（中枢）", 24, BLUE) + T(714, 140, "明：废相，六部直达皇帝", 24, RED)
    # left
    left = _box(166, 156, 160, 58, "皇帝", "", "url(#m15-gold)", INK, 26)
    left += P("M246,214 L246,246", RED, 5, "9 7", "m15-arr", anim="m15kflow 1s linear infinite")
    left += _box(146, 252, 200, 66, "丞相 · 三省", "议政 · 审核 · 执行", "url(#m15-blue)")
    left += P("M200,318 L128,368 M246,318 L246,368 M292,318 L364,368", RED, 4, "9 7", "m15-arr", anim="m15kflow 1s linear infinite")
    for i, nm in enumerate(["吏部", "户部", "礼部"]):
        left += _box(62 + i * 128, 374, 108, 54, nm, "", "#e8f0f7", INK, 22)
    for i, nm in enumerate(["兵部", "刑部", "工部"]):
        left += _box(62 + i * 128, 442, 108, 54, nm, "", "#e8f0f7", INK, 22)
    left += T(246, 522, "奏章上行、政令下行，都过中枢", 18, "#6b5433", "middle", 600)
    b += G(0, left + HOT(0, 392, 282))
    # right: crossed chancellor
    cross = R(634, 156, 160, 54, "#efe6d4", 12, "#9a8a72", 2, 0.75, 'stroke-dasharray="7 6"')
    cross += T(714, 191, "丞相（废）", 22, "#8a7a62") + P("M640,160 L788,206 M788,160 L640,206", RED, 5)
    cross += T(714, 238, "1380 年明太祖废丞相", 20, RED)
    b += G(1, cross + HOT(1, 830, 182))
    right = _box(624, 252, 180, 64, "皇帝", "亲自裁决", "url(#m15-gold)", INK, 26)
    names = ["吏", "户", "礼", "兵", "刑", "工"]
    for i, nm in enumerate(names):
        x = 536 + i * 62
        right += P(f"M714,316 L{x+27},392", RED, 3.5, "8 6", "m15-arr", anim="m15kflow 1s linear infinite")
        right += _box(x, 398, 54, 62, nm + "部", "", "#fbe3d5", INK, 20)
    right += T(714, 492, "六部直接对皇帝负责", 21, RED)
    b += G(2, right + HOT(2, 872, 430))
    tail = R(560, 500, 308, 24, "none", 8, "none", 0)
    tail += T(714, 522, "后设内阁：票拟顾问，无决策权", 18, "#6b5433", "middle", 600)
    tail += PERSON(84, 560, BLUE, 0.72) + T(150, 568, "皇权集中，皇帝负担大增", 19, INK, "start")
    tail += T(620, 568, "地方三司分权 · 厂卫监察 · 八股取士", 19, INK, "start", 600)
    b += G(3, tail + HOT(3, 884, 560))
    return _svg(15, b)


# ---------- 16 郑和航线 + 宝船剖面 ----------
def _s16():
    b = HEAD(16, "郑和下西洋 · 航线与宝船", "1405—1433 · 七次")
    b += R(36, 96, 888, 300, "url(#m16-sea)", 18, "#7aa7ba", 2)
    # stylised land masses
    b += P("M610,110 L900,110 L900,190 Q800,230 730,205 Q660,185 640,150 Z", "#8aa86b", 2, fill="#cfe0ae")
    b += T(790, 150, "中国", 23, "#4d6b35")
    b += P("M560,215 Q610,200 625,245 Q635,300 600,330 Q565,300 555,255 Z", "#8aa86b", 2, fill="#cfe0ae")
    b += T(592, 272, "东南亚", 18, "#4d6b35")
    b += P("M330,150 Q430,130 455,190 Q440,275 385,320 Q340,260 330,200 Z", "#8aa86b", 2, fill="#e3d9a8")
    b += T(392, 205, "印度", 21, "#6b5c2e")
    b += P("M60,120 Q190,100 215,180 Q225,300 150,375 Q70,330 55,220 Z", "#a98a56", 2, fill="#ecd9a8")
    b += T(140, 205, "非洲", 22, "#7a5c2e")
    for wx, wy in [(250, 350), (480, 345), (700, 340), (300, 150)]:
        b += P(f"M{wx},{wy} q18,-12 36,0 q18,12 36,0", "#ffffff", 3, op=0.8, anim="m16kdrift 3s ease-in-out infinite")
    route = "M812,196 Q720,250 640,262 Q560,300 505,300 Q440,300 408,282 Q300,300 232,300"
    b += P(route, RED, 5, "12 9", "m16-arr", anim="m16kflow 1.1s linear infinite")
    nodes = [(812, 196, "南京"), (640, 262, "占城"), (560, 302, "爪哇"), (505, 300, "锡兰"), (408, 282, "印度古里"), (232, 300, "非洲东海岸")]
    # step0 departure, step1 SE Asia, step2 Indian ocean, step3 Africa
    b += G(0, CIRC(812, 196, 13, RED, "#fff", 3) + T(812, 176, "南京出发", 20, RED) + FLAG(836, 252, RED, "明", 18) + HOT(0, 884, 150))
    g1 = ""
    for x, y, nm in nodes[1:3]:
        g1 += CIRC(x, y, 11, GOLD, "#fff", 3) + T(x, y + 36, nm, 19, INK)
    b += G(1, g1 + HOT(1, 596, 222))
    g2 = ""
    for x, y, nm in nodes[3:5]:
        g2 += CIRC(x, y, 11, GOLD, "#fff", 3) + T(x, y + 36, nm, 19, INK)
    b += G(2, g2 + HOT(2, 452, 240))
    g3 = CIRC(232, 300, 13, TEAL, "#fff", 3) + T(232, 340, "非洲东海岸", 20, TEAL)
    g3 += T(140, 368, "最远抵此与红海沿岸", 17, "#6b5433", "middle", 600)
    # little treasure ship on route
    g3 += (f'<g transform="translate(700,300)" style="animation:m16kbob 2.4s ease-in-out infinite;transform-box:fill-box;transform-origin:center">'
           f'<path d="M-42,18 L42,18 L28,38 L-28,38 Z" fill="#7a4b2f" stroke="#5d3a22" stroke-width="2"/>'
           f'<path d="M0,18 L0,-44 M-24,18 L-24,-28 M24,18 L24,-28" stroke="#5d3a22" stroke-width="4"/>'
           f'<path d="M2,-42 L34,-30 L2,-16 Z M-22,-26 L4,-16 L-22,-4 Z" fill="#f6e3bd" stroke="#a98a56" stroke-width="2"/></g>')
    b += G(3, g3 + HOT(3, 232, 252))
    # treasure ship cutaway bottom
    ship = R(36, 412, 888, 164, "#fdf3da", 18, "#b98d4f", 2) + T(66, 448, "宝船剖面（结构示意）", 22, INK, "start")
    ship += P("M150,540 Q480,584 820,520 L780,478 L210,478 Q165,505 150,540 Z", "#7a4b2f", 3, fill="#a9744f")
    ship += P("M215,478 L215,540 M330,478 L330,552 M460,478 L460,556 M590,478 L590,548 M705,478 L705,532", "#5d3a22", 3)
    ship += T(272, 518, "货舱", 18, "#fff") + T(395, 520, "粮食淡水", 18, "#fff") + T(525, 520, "水密隔舱", 18, "#fff") + T(648, 514, "货舱", 18, "#fff")
    for mx, mh in [(300, 86), (480, 104), (650, 86)]:
        ship += P(f"M{mx},478 L{mx},{478-mh}", "#5d3a22", 5)
        ship += P(f"M{mx+4},{478-mh+6} L{mx+64},{478-mh+30} L{mx+4},{478-mh+52} Z", "#f6e3bd", 2, fill="#fff3d6")
    ship += T(480, 452, "多桅风帆", 18, "#6b5433", "middle", 600)
    ship += P("M812,512 L848,556", "#5d3a22", 6) + T(858, 540, "舵", 19, INK)
    ship += PERSON(240, 462, RED, 0.8) + T(240, 430, "船队二百余艘 · 两万余人", 18, "#6b5433", "middle", 600)
    b += G(4, ship + HOT(4, 884, 448))
    return _svg(16, b)


# ---------- 17 明灭清兴双线地图 ----------
def _s17():
    b = HEAD(17, "明灭清兴 · 双线进京", "1644 年")
    b += R(36, 96, 888, 452, "#f3ead2", 18, "#b98d4f", 2)
    b += P("M60,470 Q300,410 520,455 Q760,500 900,440 L900,548 L60,548 Z", "#8aa86b", 2, fill="#dfe6bd", op=0.9)
    b += P("M60,505 Q360,455 620,500 Q800,528 900,495", BLUE, 7, op=0.55) + T(300, 532, "黄河（示意）", 18, BLUE, "middle", 600)
    # Great Wall
    wall = "M90,300 L240,268 L400,282 L560,250 L700,262 L850,225"
    b += P(wall, "#8a7a62", 10, op=0.85)
    for wx, wy in [(240, 268), (400, 282), (560, 250), (700, 262)]:
        b += R(wx - 14, wy - 26, 28, 30, "#a98a56", 3, "#7a5c2e", 2)
    b += T(330, 238, "长城", 20, "#6b5433")
    for mx, my, mw in [(110, 420, 130), (430, 420, 110), (760, 400, 120)]:
        b += MTN(mx, my, mw, 72)
    # cities
    def city(x, y, nm, c):
        return CIRC(x, y, 15, c, "#fff", 3) + R(x - 52, y + 20, 104, 38, "#fffdf4", 10, "#a98a56", 2) + T(x, y + 46, nm, 20, INK)
    b += city(190, 392, "西安", RED) + city(360, 330, "太原", RED) + city(600, 318, "北京", GOLD)
    b += city(742, 300, "山海关", BLUE) + city(846, 178, "盛京", BLUE)
    # step0 background / Xi'an
    g0 = FLAG(140, 392, RED, "顺", 18) + SCROLL(64, 128, 250, 92, ["明末：腐败 · 党争", "“均田免粮”起义", "1644 西安建大顺"])
    b += G(0, g0 + HOT(0, 190, 340))
    # step1 Li route
    g1 = P("M206,384 Q290,340 344,332 Q480,322 584,318", RED, 6, "12 9", "m17-arr", anim="m17kflow 1s linear infinite")
    g1 += T(430, 300, "李自成东进", 21, RED) + T(600, 272, "攻入北京 · 明亡", 20, RED)
    g1 += PERSON(500, 368, RED, 0.9)
    b += G(1, g1 + HOT(1, 600, 226))
    # step2 Manchu rise
    g2 = SCROLL(646, 110, 258, 92, ["1616 努尔哈赤建后金", "八旗：兵民合一", "1636 改国号为清"])
    g2 += FLAG(812, 178, BLUE, "清", 18)
    b += G(2, g2 + HOT(2, 846, 128))
    # step3 Qing route
    g3 = P("M832,192 Q800,250 756,292 Q690,312 618,316", BLUE, 6, "12 9", "m17-arrb", anim="m17kflow 1s linear infinite")
    g3 += T(742, 252, "吴三桂降清 · 引清军入关", 19, BLUE)
    g3 += PERSON(700, 352, BLUE, 0.9)
    b += G(3, g3 + HOT(3, 742, 352))
    # step4 outcome
    g4 = R(386, 462, 428, 66, "url(#m17-gold)", 16, "#a98a56", 2)
    g4 += T(600, 490, "清定都北京", 24, INK) + T(600, 518, "随后南下，逐步统一全国", 18, "#6b5433", "middle", 600)
    b += G(4, g4 + HOT(4, 858, 494))
    return _svg(17, b)


# ---------- 18 边疆治理四方向 ----------
def _s18():
    b = HEAD(18, "清朝边疆治理 · 四个方向", "因地制宜 · 加强管辖")
    # central stylised territory
    b += P("M300,180 Q480,120 660,175 Q760,250 720,390 Q640,505 480,512 Q320,505 250,395 Q215,265 300,180 Z",
           "#8aa86b", 3, fill="#e2e8c4")
    b += T(480, 300, "清朝疆域", 26, "#4d6b35") + T(480, 332, "（轮廓示意）", 17, "#6b7a4d", "middle", 600)
    b += CIRC(590, 262, 14, GOLD, "#fff", 3) + T(590, 238, "北京", 20, INK)
    for mx, my in [(330, 420), (400, 455), (620, 430)]:
        b += MTN(mx, my, 90, 54, "#b5c9a8")
    b += P("M250,470 Q480,530 720,465", BLUE, 6, op=0.45)
    # SE Taiwan
    g0 = P("M618,278 Q700,360 742,448", TEAL, 5, "10 8", "m18-arr", anim="m18kflow 1.1s linear infinite")
    g0 += P("M742,428 Q786,440 778,500 Q748,540 724,498 Q716,452 742,428 Z", TEAL, 3, fill="#a8d8c8")
    g0 += _box(640, 478, 252, 78, "东南 · 台湾府", "1662 郑成功收复 → 1684 设府隶闽", "url(#m18-teal)", "#fff", 23)
    g0 += FLAG(748, 486, TEAL, "府", 17)
    b += G(0, g0 + HOT(0, 872, 452))
    # NE Nerchinsk
    g1 = P("M604,250 Q700,190 756,150", BLUE, 5, "10 8", "m18-arrb", anim="m18kflow 1.1s linear infinite")
    g1 += SCROLL(622, 104, 286, 96, ["东北 · 雅克萨之战", "1689《尼布楚条约》", "划定中俄东段边界"])
    g1 += P("M640,232 Q760,205 880,228", BLUE, 6, op=0.6) + T(760, 258, "黑龙江流域", 18, BLUE, "middle", 600)
    b += G(1, g1 + HOT(1, 884, 122))
    # Tibet
    g2 = P("M560,292 Q430,350 300,392", "#8a5aa0", 5, "10 8", "m18-arr", anim="m18kflow 1.1s linear infinite")
    g2 += HOUSE(96, 392, 150, 92, "#8a5aa0", "#f3e8f7")
    g2 += P("M140,392 L171,338 L202,392 Z", "#c9a8d8", 2, fill="#e8d5f2")
    g2 += _box(52, 492, 300, 78, "西藏 · 驻藏大臣", "1727 设置 · 册封达赖班禅 · 金瓶掣签", "#8a5aa0", "#fff", 23)
    b += G(2, g2 + HOT(2, 84, 356))
    # NW Ili
    g3 = P("M562,252 Q420,200 300,196", RED, 5, "10 8", "m18-arr", anim="m18kflow 1.1s linear infinite")
    g3 += R(96, 150, 150, 92, "#fbe3d5", 10, "#a98a56", 2)
    g3 += P("M86,152 L171,104 L256,152 Z", RED, 2, fill="url(#m18-red)")
    g3 += T(171, 196, "伊犁将军府", 21, INK) + FLAG(228, 150, RED, "伊犁", 17)
    g3 += _box(52, 252, 300, 78, "西北 · 伊犁将军", "平定准噶尔、大小和卓 → 1762 设置", "url(#m18-red)", "#fff", 23)
    b += G(3, g3 + HOT(3, 84, 122))
    # outcome
    g4 = R(386, 522, 330, 52, "url(#m18-gold)", 16, "#a98a56", 2)
    g4 += T(551, 556, "西跨葱岭 · 东临太平洋 · 多民族统一国家巩固", 19, INK)
    b += G(4, g4 + HOT(4, 884, 548))
    return _svg(18, b)


# ---------- 19 军机处奏折流转 ----------
def _s19():
    b = HEAD(19, "军机处 · 奏折流转", "君主专制达到顶峰")
    # flow nodes
    nodes = [(70, "地方奏折", "密折直达"), (300, "军机处", "跪受笔录"), (530, "皇帝", "朱批决断"), (752, "廷寄", "直达地方")]
    for i, (x, t1, t2) in enumerate(nodes):
        fill = "url(#m19-gold)" if i == 2 else ("url(#m19-blue)" if i % 2 else "url(#m19-teal)")
        tc = INK if i == 2 else "#fff"
        b += _box(x, 150, 160, 92, t1, t2, fill, tc, 25)
    for x in (232, 462, 692):
        b += P(f"M{x},196 L{x+62},196", RED, 6, "11 8", "m19-arr", anim="m19kflow 0.9s linear infinite")
    b += P("M832,242 Q832,330 150,330 Q96,330 96,248", RED, 4, "10 8", "m19-arr", op=0.75, anim="m19kflow 1.2s linear infinite")
    b += T(480, 362, "执行结果再上奏 —— 循环往复，事事经皇帝之手", 19, "#6b5433", "middle", 600)
    # animated memorial envelope
    env = (f'<g style="animation:m19kdrift 2.6s ease-in-out infinite">'
           + R(238, 104, 76, 42, "#fff6dc", 6, RED, 3) + P("M240,108 L276,132 L312,108", RED, 3)
           + T(276, 98, "奏折", 18, RED) + '</g>')
    g0 = env + PERSON(150, 292, TEAL, 0.95) + T(150, 128, "① 上奏", 19, TEAL)
    b += G(0, g0 + HOT(0, 84, 128))
    g1 = PERSON(380, 292, BLUE, 0.95) + SCROLL(316, 252, 128, 54, ["承旨办事"]) + T(380, 128, "② 军机大臣无决策权", 19, BLUE)
    b += G(1, g1 + HOT(1, 380, 104))
    g2 = PERSON(610, 292, RED, 1.05, GOLD) + T(610, 128, "③ 皇帝一人决断", 19, RED)
    g2 += CIRC(668, 262, 24, "none", RED, 4) + T(668, 270, "朱批", 17, RED)
    b += G(2, g2 + HOT(2, 610, 104))
    g3 = PERSON(832, 292, "#8a5aa0", 0.95) + T(832, 128, "④ 廷寄不经内阁", 19, "#8a5aa0")
    b += G(3, g3 + HOT(3, 884, 104))
    # bottom: literary inquisition + one-port trade
    bot = R(42, 392, 428, 176, "#f7ead9", 18, "#b98d4f", 2) + R(490, 392, 428, 176, "#e6f0f5", 18, "#7aa7ba", 2)
    bot += T(256, 430, "文字狱：思想控制", 23, RED)
    bot += SCROLL(84, 448, 190, 76, ["诗文片语", "罗织罪名"])
    bot += P("M92,456 L266,516 M266,456 L92,516", RED, 5)
    bot += PERSON(356, 500, "#6b5433", 0.95) + T(356, 556, "士人噤声", 19, INK)
    bot += T(704, 430, "闭关：一口通商", 23, BLUE)
    bot += HOUSE(540, 468, 130, 74, BLUE, "#eef5fa") + T(605, 462, "广州十三行", 18, BLUE)
    bot += P("M720,540 L872,540 L842,568 L748,568 Z", "#7a4b2f", 2, fill="#a9744f")
    bot += P("M796,540 L796,478", "#5d3a22", 5) + P("M800,482 L846,502 L800,522 Z", "#f6e3bd", 2, fill="#fff3d6")
    bot += T(796, 462, "外商只准在广州", 18, BLUE, "middle", 600)
    for px in (716, 884):
        bot += P(f"M{px},452 L{px},540", "#8a7a62", 6) + CIRC(px, 446, 10, RED, "#fff", 2)
    bot += T(800, 556, "其余口岸关闭", 17, "#6b5433", "middle", 600)
    b += G(4, bot + HOT(4, 884, 420))
    return _svg(19, b)


# ---------- 20 作物 · 商帮 · 手工工场 ----------
def _s20():
    b = HEAD(20, "高产作物 · 商帮 · 手工工场", "明清社会经济")
    # left crops
    left = R(36, 100, 292, 448, "#eef3da", 18, "#8aa86b", 2)
    left += T(182, 140, "玉米 · 甘薯传入", 24, "#4d6b35")
    left += P("M84,196 Q182,168 280,196", TEAL, 5, "10 8", "m20-arr", anim="m20kflow 1.1s linear infinite")
    left += T(182, 182, "美洲 → 中国", 18, TEAL, "middle", 600)
    # corn
    left += (f'<g transform="translate(128,300)" style="animation:m20ksway 3s ease-in-out infinite;transform-box:fill-box;transform-origin:bottom center">'
             f'<ellipse cx="0" cy="0" rx="30" ry="74" fill="#f2c14e" stroke="#c9971c" stroke-width="3"/>'
             + "".join(f'<circle cx="{cx}" cy="{cy}" r="7" fill="#f8dc8a" stroke="#c9971c"/>' for cy in (-48, -24, 0, 24, 48) for cx in (-14, 0, 14))
             + f'<path d="M-28,60 Q-64,10 -44,-52 Q-16,6 -8,66 Z M28,60 Q64,10 44,-52 Q16,6 8,66 Z" fill="#5d9a52" stroke="#3f7038" stroke-width="2"/></g>')
    left += T(128, 408, "玉米", 21, INK)
    # sweet potato
    left += P("M206,330 Q262,292 292,332 Q282,392 226,398 Q192,372 206,330 Z", "#b56545", 3, fill="#d98a63")
    left += P("M248,306 Q236,262 268,238 Q286,276 262,308 Q300,292 316,262 Q322,308 272,326", "#5d9a52", 5, fill="#7fb069", op=0.95)
    left += T(248, 430, "甘薯", 21, INK)
    left += MTN(66, 532, 110, 56) + MTN(196, 532, 110, 56)
    left += T(182, 522, "山地丘陵也能种 · 养活更多人口", 17, "#4d6b35", "middle", 600)
    b += G(0, left + HOT(0, 84, 140))
    # middle merchant routes
    mid = R(344, 100, 300, 448, "#fdf3da", 18, "#b98d4f", 2)
    mid += T(494, 140, "商帮走天下", 24, RED)
    mid += P("M420,470 Q400,340 452,240 Q480,190 540,158", RED, 5, "11 8", "m20-arr", anim="m20kflow 1s linear infinite")
    mid += CIRC(452, 252, 12, RED, "#fff", 3) + T(452, 228, "山西", 20, RED)
    mid += CIRC(540, 158, 12, RED, "#fff", 3) + T(560, 150, "恰克图", 18, RED, "start")
    mid += T(398, 330, "晋商", 23, RED) + T(398, 360, "茶路 · 票号", 17, "#6b5433", "middle", 600)
    mid += P("M470,486 Q540,430 586,356 Q606,316 560,282", BLUE, 5, "11 8", "m20-arrb", anim="m20kflow 1s linear infinite")
    mid += CIRC(470, 486, 12, BLUE, "#fff", 3) + T(470, 522, "徽州", 20, BLUE)
    mid += CIRC(586, 356, 12, BLUE, "#fff", 3) + T(596, 348, "扬州", 18, BLUE, "start")
    mid += T(560, 452, "徽商", 23, BLUE) + T(560, 482, "盐粮 · 江南市镇", 17, "#6b5433", "middle", 600)
    # camel / boat icons
    mid += (f'<g transform="translate(500,300)"><ellipse cx="0" cy="0" rx="34" ry="17" fill="#c9a86a" stroke="#8a6d3b" stroke-width="2"/>'
            f'<path d="M28,-8 Q46,-30 58,-24 M-22,14 L-26,36 M20,14 L24,36" stroke="#8a6d3b" stroke-width="6" fill="none" stroke-linecap="round"/>'
            f'<path d="M-16,-14 Q0,-32 16,-14 Z" fill="#a98a56"/></g>')
    mid += T(494, 196, "白银成主要货币", 18, "#6b5433", "middle", 600)
    b += G(1, mid + HOT(1, 596, 140))
    # right workshop
    right = R(660, 100, 264, 448, "#f7ead9", 18, "#b98d4f", 2)
    right += T(792, 140, "手工工场", 24, "#8a4b2f")
    right += HOUSE(692, 196, 200, 120, "#8a4b2f", "#fff3d6")
    # loom
    right += R(716, 356, 152, 96, "#e8d5ae", 8, "#8a6d3b", 3)
    for lx in range(732, 860, 16):
        right += P(f"M{lx},362 L{lx},446", "#b03a2e" if lx % 32 == 0 else "#2e5f8a", 3, op=0.8)
    right += P("M716,404 L868,404", GOLD, 7, anim="m20kdrift 1.8s ease-in-out infinite")
    right += T(792, 482, "苏州丝织 · 景德镇瓷", 18, "#6b5433", "middle", 600)
    b += G(2, right + HOT(2, 884, 140))
    # employment relation + population
    g3 = PERSON(700, 548, RED, 0.72) + T(728, 556, "机户出资", 19, RED, "start")
    g3 += PERSON(826, 548, BLUE, 0.72) + T(852, 556, "机工出力", 19, BLUE, "start")
    b += G(3, g3 + HOT(3, 792, 548))
    g4 = R(52, 552, 560, 30, "none", 8, "none", 0)
    g4 += T(64, 574, "人口增长 ↔ 人地矛盾：盛世之下，压力渐生", 19, INK, "start")
    b += G(4, g4 + HOT(4, 640, 562))
    return _svg(20, b)


# ---------- 21 北京城中轴线伪3D剖切 ----------
def _iso(cx, cy, w, d, h, top, side, label="", lc=INK):
    """Isometric-ish layered slab: diamond top + extruded sides."""
    pts_top = f"{cx},{cy-d} {cx+w},{cy} {cx},{cy+d} {cx-w},{cy}"
    left = f"{cx-w},{cy} {cx},{cy+d} {cx},{cy+d+h} {cx-w},{cy+h}"
    right = f"{cx},{cy+d} {cx+w},{cy} {cx+w},{cy+h} {cx},{cy+d+h}"
    s = (f'<polygon points="{left}" fill="{side}" stroke="#7a5c2e" stroke-width="2"/>'
         f'<polygon points="{right}" fill="{side}" stroke="#7a5c2e" stroke-width="2" opacity="0.82"/>'
         f'<polygon points="{pts_top}" fill="{top}" stroke="#7a5c2e" stroke-width="2.5"/>')
    if label:
        s += T(cx - w + 58, cy + 6, label, 20, lc, "middle")
    return s


def _roof(x, y, w, c="#c9971c"):
    return (f'<path d="M{x-w/2-10},{y} Q{x},{y-26} {x+w/2+10},{y} L{x+w/2-8},{y+8} L{x-w/2+8},{y+8} Z" fill="{c}" stroke="#8a6d1c" stroke-width="2"/>'
            + R(x - w/2 + 8, y + 8, w - 16, 30, "#b03a2e", 3, "#7a2a20", 2))


def _s21():
    b = HEAD(21, "北京城 · 层层相套与中轴线", "剖切示意 · 非比例")
    b += R(36, 96, 888, 452, "#eef3da", 18, "#8aa86b", 2)
    for tx, ty in [(96, 180), (864, 180), (96, 500), (864, 500), (150, 330), (810, 330)]:
        b += TREE(tx, ty, 0.8)
    cx = 480
    # step0 outer city (south bulge)
    g0 = _iso(cx, 330, 330, 150, 34, "#e6ddba", "#c9bd92", "外城")
    g0 += P("M330,452 Q480,512 630,452", "#8a7a62", 9, op=0.8)
    g0 += T(480, 540, "外城（明嘉靖时加筑南部）", 18, "#6b5433", "middle", 600)
    b += G(0, g0 + HOT(0, 150, 452))
    # step1 inner city
    g1 = _iso(cx, 312, 268, 122, 40, "#dfe6bd", "#b3c48f", "内城")
    for wx, wy in [(268, 312), (692, 312), (380, 238), (580, 238)]:
        g1 += R(wx - 15, wy - 30, 30, 34, "#a98a56", 3, "#7a5c2e", 2) + P(f"M{wx-20},{wy-30} L{wx},{wy-48} L{wx+20},{wy-30} Z", "#8a4b2f", 2, fill="#a9744f")
    b += G(1, g1 + HOT(1, 212, 312))
    # step2 imperial city
    g2 = _iso(cx, 296, 198, 92, 46, "#f6e3bd", "#d8bd8a", "皇城")
    g2 += P("M330,330 Q480,392 630,330", BLUE, 7, op=0.5) + T(630, 372, "护城河", 17, BLUE, "start", 600)
    b += G(2, g2 + HOT(2, 282, 296))
    # step3 palace city
    g3 = _iso(cx, 282, 128, 62, 52, "#fbe3d5", "#e0a184", "宫城")
    g3 += _roof(480, 252, 120) + T(480, 232, "紫禁城 · 太和殿", 20, RED)
    g3 += R(404, 292, 30, 34, "#b03a2e", 3, "#7a2a20", 2) + R(526, 292, 30, 34, "#b03a2e", 3, "#7a2a20", 2)
    b += G(3, g3 + HOT(3, 352, 282))
    # step4 axis
    g4 = P("M480,548 L480,128", RED, 5, "12 9", anim="m21kflow 1s linear infinite")
    axis = [(548, "永定门"), (438, "天安门"), (300, "太和殿"), (196, "景山"), (128, "钟鼓楼")]
    for y, nm in axis:
        g4 += CIRC(480, y, 11, RED, "#fff", 3)
        g4 += R(502, y - 20, 104, 38, "#fffdf4", 10, "#a98a56", 2) + T(554, y + 6, nm, 19, INK)
    g4 += P("M452,196 Q480,168 508,196 Z", "#5d9a52", 2, fill="#7fb069")
    g4 += R(462, 104, 36, 30, "#8a4b2f", 3, "#5d3a22", 2)
    g4 += T(480, 574, "中轴线：南 → 北，贯穿全城", 19, RED)
    b += G(4, g4 + HOT(4, 640, 150))
    return _svg(21, b)


# ---------- 22 岁朝村庆热点 + 节日年轮 ----------
def _s22():
    b = HEAD(22, "乡村年节 · 村庆场景与节日年轮", "原创示意 · 非原画")
    b += R(36, 96, 612, 452, "#fdeee4", 18, "#b98d4f", 2)
    b += CIRC(570, 150, 34, "#f6d67c", GOLD, 3)
    b += HOUSE(70, 210, 170, 128, "#8a4b2f", "#fff3d6") + HOUSE(430, 200, 180, 138, "#7a3b2e", "#fdf3da")
    # couplets on door
    g2 = R(138, 268, 22, 66, RED, 3, "#7a2a20", 2) + R(172, 268, 22, 66, RED, 3, "#7a2a20", 2)
    g2 += T(149, 292, "春", 17, "#f6d67c") + T(183, 292, "联", 17, "#f6d67c")
    g2 += PERSON(250, 322, RED, 0.95) + PERSON(300, 322, TEAL, 0.9)
    g2 += T(275, 382, "贴春联 · 拜年", 19, RED)
    g2 += LANTERN(96, 196, RED, 0.9, "m22ksway 2.6s ease-in-out infinite") + LANTERN(590, 190, GOLD, 0.9, "m22ksway 2.2s ease-in-out infinite")
    # dragon dance
    g0 = P("M120,452 Q210,392 300,442 Q390,492 480,428 Q540,388 596,420", RED, 26, op=0.95,
           anim="m22kdrift 2.8s ease-in-out infinite")
    g0 += P("M120,452 Q210,392 300,442 Q390,492 480,428 Q540,388 596,420", GOLD, 8, "4 26", op=0.95)
    g0 += CIRC(606, 418, 30, "url(#m22-red)", "#7a2a20", 3)
    g0 += CIRC(596, 408, 7, "#fff", RED, 2) + CIRC(618, 408, 7, "#fff", RED, 2)
    g0 += P("M588,392 L576,366 M624,392 L638,368", GOLD, 6)
    g0 += T(606, 432, "龙", 20, "#fff")
    for px in (170, 300, 430, 540):
        g0 += PERSON(px, 512, BLUE, 0.82)
    g0 += T(330, 548, "舞龙 · 社火闹新春", 20, RED)
    # stilt / shehuo performer
    g0 += PERSON(392, 300, "#8a5aa0", 0.9) + P("M382,326 L376,382 M402,326 L410,382", "#8a6d3b", 6)
    g0 += T(392, 412, "踩高跷", 17, "#8a5aa0", "middle", 600)
    b += G(0, g0 + HOT(0, 606, 366))
    # market stalls
    g1 = R(452, 356, 168, 78, "#fff3d6", 8, "#a98a56", 2)
    g1 += P("M442,358 L536,318 L630,358 Z", TEAL, 2, fill="url(#m22-teal)")
    for i, c in enumerate([RED, GOLD, TEAL, "#8a5aa0"]):
        g1 += CIRC(482 + i * 36, 398, 15, c, "#fff", 2)
    g1 += T(536, 462, "市集年货", 19, TEAL)
    g1 += PERSON(120, 470, GOLD, 0.7) + CIRC(150, 448, 12, "#f6d67c", GOLD, 3, extra='style="animation:m22kflicker 0.9s ease-in-out infinite"')
    g1 += T(120, 522, "儿童放爆竹", 17, "#6b5433", "middle", 600)
    b += G(1, g1 + HOT(1, 536, 318))
    b += G(2, g2 + HOT(2, 84, 262))
    # festival wheel right
    wheel = R(664, 96, 260, 452, "#fdf3da", 18, "#b98d4f", 2) + T(794, 140, "节日年轮", 25, INK)
    cx, cy, rr = 794, 318, 104
    segs = [("春节", "正月初一", RED, -90), ("清明", "扫墓踏青", TEAL, 0), ("端午", "龙舟粽子", BLUE, 90), ("中秋", "赏月团圆", "#8a5aa0", 180)]
    import math
    for nm, sub, c, ang in segs:
        a1, a2 = math.radians(ang - 42), math.radians(ang + 42)
        x1, y1 = cx + rr * math.cos(a1), cy + rr * math.sin(a1)
        x2, y2 = cx + rr * math.cos(a2), cy + rr * math.sin(a2)
        wheel += f'<path d="M{cx},{cy} L{x1:.0f},{y1:.0f} A{rr},{rr} 0 0 1 {x2:.0f},{y2:.0f} Z" fill="{c}" opacity="0.85" stroke="#fff8e6" stroke-width="4"/>'
        lx, ly = cx + 66 * math.cos(math.radians(ang)), cy + 66 * math.sin(math.radians(ang))
        wheel += T(lx, ly + 2, nm, 21, "#fff") + T(lx, ly + 26, sub, 17, "#fff", "middle", 600)
    wheel += CIRC(cx, cy, 34, "#fff8e6", GOLD, 3) + T(cx, cy + 7, "岁时", 20, INK)
    wheel += (f'<g style="animation:m22kspin 24s linear infinite;transform-box:fill-box;transform-origin:center">'
              + CIRC(cx, cy - rr - 14, 9, GOLD, "#fff", 2) + '</g>')
    wheel += T(794, 486, "祭祖 · 祈福 · 驱疫 · 庆丰收", 18, "#6b5433", "middle", 600)
    wheel += T(794, 520, "傣族泼水节 · 火把节等", 17, "#6b5433", "middle", 600)
    b += G(3, wheel + HOT(3, 884, 140))
    g4 = T(342, 574, "几百年前的年味，今天仍在延续", 19, INK)
    b += G(4, g4 + HOT(4, 620, 560))
    return _svg(22, b)


# ---------- 23 史料互证操作台 ----------
def _s23():
    b = HEAD(23, "史料互证操作台 · 三镜与靖康之变", "文献 · 实物 · 图像")
    # three mirrors top
    mirrors = [("铜镜", "正衣冠", GOLD), ("史镜", "知兴替", TEAL), ("人镜", "明得失", RED)]
    g0 = R(52, 100, 856, 104, "#fdf3da", 18, "#b98d4f", 2)
    g0 += T(84, 142, "唐太宗“三镜”", 22, INK, "start") + T(84, 176, "读史先明出处", 17, "#6b5433", "start", 600)
    for i, (nm, sub, c) in enumerate(mirrors):
        x = 330 + i * 190
        g0 += CIRC(x, 142, 38, "#e8eef2", c, 5, extra='style="animation:m23kpulse 3s ease-in-out infinite;transform-box:fill-box;transform-origin:center"')
        g0 += T(x, 138, nm, 21, INK) + T(x, 164, sub, 17, c, "middle", 600)
    g0 += T(872, 176, "问题：1127 靖康之变\n北宋如何灭亡？", 18, RED, "end")
    b += G(0, g0 + HOT(0, 884, 122))
    # three source cards
    cards = [
        (52, "文献史料", BLUE, ["《宋史》《金史》记载", "看出处 · 作者 · 年代", "金军攻破开封", "徽钦二帝被俘"]),
        (344, "实物史料", TEAL, ["城墙遗址 · 兵器钱币", "（示意，非原件）", "年代测定 · 出土地点", "印证战争与生活"]),
        (636, "图像史料", "#8a5aa0", ["后世绘画描绘", "先辨创作年代", "画家是否亲历？", "想象成分要剔除"]),
    ]
    for idx, (x, title, c, lines) in enumerate(cards):
        card = R(x, 226, 272, 232, "#fffdf4", 18, c, 3)
        card += R(x, 226, 272, 52, c, 18, c, 1) + T(x + 136, 261, title, 24, "#fff")
        if idx == 0:
            card += SCROLL(x + 36, 292, 200, 62, ["靖康二年……"])
        elif idx == 1:
            card += P(f"M{x+40},354 L{x+86},300 L{x+132},354 L{x+178},300 L{x+224},354", "#8a7a62", 10)
            card += CIRC(x + 200, 330, 22, "url(#m23-gold)", "#8a6d1c", 3) + T(x + 200, 337, "钱", 17, INK)
        else:
            card += R(x + 36, 292, 200, 62, "#e8d5f2", 8, c, 2)
            card += MTN(x + 52, 350, 80, 42, "#b5a8d8") + CIRC(x + 196, 314, 15, "#f6d67c", GOLD, 2)
        for j, ln in enumerate(lines):
            card += T(x + 136, 386 + j * 27, ln, 18, INK, "middle", 650)
        b += G(idx + 1, card + HOT(idx + 1, x + 236, 252))
    # cross-check arrows + conclusion
    g4 = P("M188,458 Q480,512 772,458", RED, 5, "11 8", "m23-arr", anim="m23kflow 1s linear infinite")
    g4 += R(252, 492, 456, 58, "url(#m23-gold)", 16, "#a98a56", 2)
    g4 += T(480, 518, "互证结论：三类史料指向一致", 22, INK)
    g4 += T(480, 542, "1127 年金灭北宋 —— 可信", 18, "#6b5433", "middle", 600)
    # magnifier
    g4 += (f'<g style="animation:m23kdrift 2.6s ease-in-out infinite">'
           + CIRC(806, 512, 30, "rgba(191,224,234,0.45)", INK, 5)
           + P("M828,534 L862,568", INK, 9) + '</g>')
    b += G(4, g4 + HOT(4, 884, 520))
    g5 = T(64, 574, "真伪辨析：孤证不立 · 后出材料要降格使用 · 与常识冲突先存疑", 19, RED, "start")
    b += G(5, g5 + HOT(5, 884, 562))
    return _svg(23, b)


MODULES = {
    15: dict(title="废丞相：权力流向对比",
             stage=_s15(),
             steps=[("唐宋经丞相", "唐宋政令经丞相、三省中枢审核执行，皇帝与六部之间隔着一层，丞相权力大，也能制约皇权。"),
                    ("1380 年废相", "明太祖朱元璋借胡惟庸案废除丞相，并规定子孙不许再立，沿袭一千五百多年的丞相制度终结。"),
                    ("六部直达皇帝", "吏、户、礼、兵、刑、工六部直接对皇帝负责，奏章与政令不再经中枢转手。"),
                    ("皇权集中", "皇权空前集中，但皇帝负担大增，后来设内阁票拟顾问；同时以厂卫监察、八股取士强化控制。")],
             note="流向为制度示意：唐宋中枢形态各有变化，图中以丞相/三省概括；内阁始终只是顾问机构，无决策权。"),
    16: dict(title="郑和航线与宝船剖面",
             stage=_s16(),
             steps=[("南京出发", "1405 年郑和率船队从南京出发，七次远航（1405—1433），船队二百余艘、两万余人。"),
                    ("东南亚诸国", "经占城、爪哇等地，访问三十多个国家和地区，以和平往来、宣扬国威为主。"),
                    ("横渡印度洋", "经锡兰、印度古里，靠季风与指南针导航，展现当时领先的航海技术。"),
                    ("非洲东海岸", "最远到达非洲东海岸与红海沿岸，比欧洲远航早数十年，规模也大得多。"),
                    ("宝船与往来", "宝船多桅风帆、水密隔舱；但远航以朝贡贸易为主、耗费巨大，后来被迫停止。")],
             note="航线与陆地轮廓为示意、非精确海图；宝船具体尺寸史料记载有争议，本图只作结构示意，不作复原结论。"),
    17: dict(title="明灭清兴：双线进京",
             stage=_s17(),
             steps=[("明末起义", "明末政治腐败、赋税沉重，李自成以“均田免粮”号召农民，1644 年在西安建立大顺政权。"),
                    ("李自成入北京", "起义军经太原东进攻入北京，崇祯帝自缢，明朝灭亡——明不是被清军直接打败的。"),
                    ("满洲兴起", "1616 年努尔哈赤建立后金，八旗兵民合一；1636 年皇太极改国号为清，统一东北。"),
                    ("清军入关", "山海关守将吴三桂降清，引清军入关，击败李自成。"),
                    ("定都北京", "清朝定都北京，随后南下逐步统一全国，开启清朝统治。")],
             note="地图为方位示意：长城、黄河与进军路线均经简化，不代表精确地理与行军路线。"),
    18: dict(title="清朝边疆治理：四个方向",
             stage=_s18(),
             steps=[("东南·台湾", "1662 年郑成功收复台湾，驱逐荷兰殖民者；1684 年清朝设台湾府，隶属福建，正式纳入行政管辖。"),
                    ("东北·尼布楚", "雅克萨之战后，1689 年中俄签订《尼布楚条约》，划定东段边界，黑龙江、乌苏里江流域属于中国。"),
                    ("西藏·驻藏大臣", "册封达赖、班禅，1727 年设驻藏大臣代表中央管理西藏，后以金瓶掣签确定转世灵童。"),
                    ("西北·伊犁将军", "平定准噶尔与大小和卓叛乱后，1762 年设伊犁将军，统辖新疆军政。"),
                    ("疆域格局", "清朝疆域西跨葱岭、东临太平洋，多民族统一国家得到巩固。")],
             note="疆域轮廓为示意，不作国界依据；各方向治理方式因地制宜，图中只标代表性举措。"),
    19: dict(title="军机处：奏折流转",
             stage=_s19(),
             steps=[("奏折上行", "地方官员的奏折（包括密折）直达京城，皇帝掌握一手信息。"),
                    ("军机处承旨", "雍正时设军机处，军机大臣跪受笔录、承旨办事，只是传述缮写，没有决策权。"),
                    ("皇帝决断", "一切重大决策由皇帝一人裁决，君主专制达到顶峰。"),
                    ("廷寄直达", "谕旨由军机处以廷寄直接发往地方，不经内阁，快速而保密。"),
                    ("控制与闭关", "文字狱使士人噤声；对外严格限制贸易，1757 年后只留广州一口通商，由十三行经营。")],
             note="流程为简化示意：实际奏折分题本、奏本、密折等渠道，图中合并呈现军机处的中枢作用。"),
    20: dict(title="作物、商帮与手工工场",
             stage=_s20(),
             steps=[("高产作物传入", "明清时期玉米、甘薯等高产作物从美洲传入并推广，山地丘陵也能种植，粮食产量提高。"),
                    ("商帮走天下", "晋商经营茶路与票号，徽商经营盐粮，商帮跨区域活动，白银成为主要货币，工商业市镇兴起。"),
                    ("手工工场", "苏州丝织、景德镇制瓷等手工业发达，出现规模较大的手工工场。"),
                    ("雇佣关系", "“机户出资，机工出力”：机户雇佣机工劳动，出现资本主义萌芽性质的雇佣关系。"),
                    ("人口与压力", "人口迅速增长（乾隆时突破三亿），人地矛盾突出，盛世之下危机渐生。")],
             note="路线与作物形象为示意：商帮经营范围远不止图中两条线，玉米、甘薯传入的具体路径学界仍有讨论。"),
    21: dict(title="北京城：层层相套与中轴线",
             stage=_s21(),
             steps=[("外城", "北京城最外层是外城，明嘉靖时加筑南部外城，形成“凸”字形格局。"),
                    ("内城", "内城在外城北侧，城墙高大、角楼巍峨，是京城的主体。"),
                    ("皇城", "内城之中是皇城，环绕宫城，有护城河与城门层层设防。"),
                    ("宫城·紫禁城", "最中心是宫城即紫禁城，太和殿等三大殿是皇帝举行大典、处理政务的场所。"),
                    ("中轴线", "永定门—天安门—太和殿—景山—钟鼓楼一线贯穿南北，是北京城规划的灵魂。")],
             note="剖切图为层套关系示意、非比例复原：各层形状与中轴线节点位置经简化，勿按图量测。"),
    22: dict(title="乡村年节与节日年轮",
             stage=_s22(),
             steps=[("舞龙社火", "春节乡村舞龙、踩高跷、闹社火，热闹庆新春——明代《岁朝村庆图》里已有这样的场景。"),
                    ("市集年货", "赶集置办年货、儿童燃放爆竹，节日也是乡村经济与社交的盛会。"),
                    ("贴春联拜年", "贴春联、挂灯笼、亲友互访拜年、饮茶叙谈，几百年前的年味与今天几乎一样。"),
                    ("节日年轮", "春节、清明、端午、中秋落在岁时节点上：祭祖、祈福、驱疫、庆丰收，各有主题。"),
                    ("传承至今", "傣族泼水节、彝白火把节等民族节日各具特色；习俗的延续体现中华文明的连续性。")],
             note="村庆场景为原创示意、非《岁朝村庆图》原画或摹本，只借其题材表现春节习俗的延续。"),
    23: dict(title="史料互证操作台",
             stage=_s23(),
             steps=[("提出问题", "先明确要回答的问题，如“1127 年靖康之变，北宋如何灭亡？”再去找史料。唐太宗“三镜”提醒我们读史明得失。"),
                    ("文献史料", "查《宋史》《金史》等记载，先看出处、作者与年代，再读内容：金军攻破开封，徽钦二帝被俘。"),
                    ("实物史料", "城墙遗址、兵器、钱币等实物要看年代测定与出土地点，可印证战争与当时的社会生活。"),
                    ("图像史料", "后世绘画描绘靖康之变，要先辨创作年代与画家是否亲历，想象成分不能当事实。"),
                    ("互证结论", "文献、实物、图像三类史料指向一致时，结论才可靠：1127 年金灭北宋。"),
                    ("真伪辨析", "孤证不立；后出的材料要降格使用；与常识冲突的说法先存疑，再找旁证。")],
             note="卡片为操作示意、非史料原件影印；实物与图像只举类型示例，具体结论须查原始出处。"),
}
