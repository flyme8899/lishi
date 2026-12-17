# -*- coding: utf-8 -*-
"""历史七年级下册第15—23课互动模块（原创示意图，无外部素材）。"""

from map_overlay import nested as _nested, city as _mcity, route as _mroute, label as _mlabel
INK = "#33261a"; RED = "#b03a2e"; GOLD = "#c9971c"; TEAL = "#1f7a6d"; BLUE = "#2e5f8a"; PAPER = "#fff8e6"
_uid = [0]
def PHOTO(name, x, y, w, h, credit):
    _uid[0] += 1; cid = f"ph{_uid[0]}"
    return (f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14"/></clipPath>'
            f'<image href="assets/img/{name}.jpg" x="{x}" y="{y}" width="{w}" height="{h}" '
            f'preserveAspectRatio="xMidYMid slice" clip-path="url(#{cid})"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="none" stroke="#a98a56" stroke-width="2"/>'
            f'<rect x="{x+8}" y="{y+h-30}" width="{min(w-16, len(credit)*11+16)}" height="22" rx="7" fill="rgba(40,28,16,.72)"/>'
            f'<text x="{x+16}" y="{y+h-14}" font-size="13" fill="#fff8e6">{credit}</text>')


def T(x, y, s, sz=20, c=INK, a="middle", w=700, extra=""):
    sz = max(17, sz)
    halo = "#43301c" if c in ("#fff", "#ffffff") else "rgba(255,248,230,.9)"
    extra = (extra + f' style="paint-order:stroke;stroke:{halo};stroke-width:3.5px;stroke-linejoin:round"')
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


def _svg(n, body, h=600):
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
    frame = (f'<rect x="4" y="4" width="952" height="{h-8}" rx="22" fill="url(#m{n}-bg)" stroke="#a98a56" stroke-width="3"/>'
             f'<rect x="18" y="18" width="924" height="{h-36}" rx="16" fill="none" stroke="#d8bd8a" stroke-width="2" stroke-dasharray="3 7"/>')
    return f'<svg class="m{n}s" viewBox="0 0 960 {h}" role="img" aria-label="第{n}课互动示意图"><style>{css}</style>{defs}{frame}{body}</svg>'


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
        x = 530 + i * 60
        right += P(f"M714,316 L{x+27},392", RED, 3.5, "8 6", "m15-arr", anim="m15kflow 1s linear infinite")
        right += _box(x, 398, 52, 62, nm + "部", "", "#fbe3d5", INK, 20)
    right += T(714, 492, "六部直接对皇帝负责", 21, RED)
    b += G(2, right + HOT(2, 872, 430))
    tail = R(560, 500, 308, 24, "none", 8, "none", 0)
    tail += T(714, 522, "后设内阁：票拟顾问，无决策权", 18, "#6b5433", "middle", 600)
    tail += PERSON(84, 560, BLUE, 0.72) + T(150, 568, "皇权集中，皇帝负担大增", 19, INK, "start")
    tail += T(600, 568, "地方三司分权 · 厂卫监察 · 八股取士", 18, INK, "start", 600)
    b += G(3, tail + HOT(3, 884, 560))
    return _svg(15, b)


# ---------- 16 郑和航线 + 宝船剖面 ----------
def _s16():
    b = HEAD(16, "郑和下西洋 · 航线与宝船", "1405—1433 · 七次")
    from map_overrides import m16_map
    # 整块加长：地图纵向放大，南京至非洲东海岸/红海沿岸完整入画
    b += _nested("zhenghe", 36, 96, 888, 520, (20, 15, 920, 515), m16_map(), "m16")
    # treasure ship cutaway bottom
    ship = R(36, 632, 888, 118, "#fdf3da", 18, "#b98d4f", 2) + T(66, 664, "宝船剖面（结构示意）", 21, INK, "start")
    ship += T(66, 692, "船队二百余艘", 17, "#6b5433", "start", 600) + T(66, 716, "两万余人", 17, "#6b5433", "start", 600)
    ship += P("M250,718 Q540,744 820,698 L786,674 L300,674 Q262,692 250,718 Z", "#7a4b2f", 3, fill="#a9744f")
    ship += P("M360,674 L360,722 M480,674 L480,728 M600,674 L600,722 M705,674 L705,710", "#5d3a22", 3)
    ship += T(420, 706, "货舱", 17, "#fff") + T(540, 708, "粮食淡水", 17, "#fff") + T(652, 706, "水密隔舱", 17, "#fff") + T(752, 700, "货舱", 17, "#fff")
    for mx, mh in [(400, 34), (560, 42), (700, 34)]:
        ship += P(f"M{mx},674 L{mx},{674-mh}", "#5d3a22", 5)
        ship += P(f"M{mx+4},{674-mh+4} L{mx+52},{674-mh+20} L{mx+4},{674-mh+34} Z", "#f6e3bd", 2, fill="#fff3d6")
    ship += T(800, 664, "多桅风帆", 17, "#6b5433", "middle", 600)
    ship += P("M812,692 L842,726", "#5d3a22", 6) + T(856, 714, "舵", 18, INK)
    b += G(4, ship + HOT(4, 540, 690))  # 热点5落在宝船船体上，不悬空角
    return _svg(16, b, 780)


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
    # 奏折沿箭头循环流动：上奏→军机处→皇帝朱批→廷寄→执行再上奏
    def _doc(begin):
        path = "M150,118 L380,118 L610,118 L832,118 L832,330 L150,330 Z"
        return (f'<g><g>' + R(-38, -21, 76, 42, "#fff6dc", 6, RED, 3)
                + P("M-36,-17 L0,7 L36,-17", RED, 3) + T(0, -28, "奏折", 18, RED)
                + f'<animateMotion dur="14s" begin="-{begin}s" calcMode="paced" repeatCount="indefinite" path="{path}"/></g></g>')
    b += _doc(0) + _doc(7)
    g0 = PERSON(150, 292, TEAL, 0.95) + T(150, 132, "① 上奏", 19, TEAL)
    b += G(0, g0 + HOT(0, 84, 128))
    g1 = PERSON(380, 292, BLUE, 0.95) + SCROLL(316, 252, 128, 54, ["承旨办事"]) + T(380, 132, "② 军机大臣无决策权", 19, BLUE)
    b += G(1, g1 + HOT(1, 380, 104))
    g2 = PERSON(610, 292, RED, 1.05, GOLD) + T(610, 128, "③ 皇帝一人决断", 19, RED)
    g2 += CIRC(682, 262, 24, "none", RED, 4) + T(682, 270, "朱批", 17, RED)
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
    bot += T(800, 462, "外商只准在广州", 18, BLUE, "middle", 600)
    for px in (716, 884):
        bot += P(f"M{px},452 L{px},540", "#8a7a62", 6) + CIRC(px, 446, 10, RED, "#fff", 2)
    bot += T(800, 556, "其余口岸关闭", 17, "#6b5433", "middle", 600)
    b += G(4, bot + HOT(4, 884, 420))
    return _svg(19, b)


# ---------- 20 作物 · 商帮 · 手工工场 ----------
def _s20():
    b = HEAD(20, "高产作物 · 商帮 · 手工工场", "明清社会经济")
    # left crops: real photos
    left = R(36, 100, 292, 448, "#eef3da", 18, "#8aa86b", 2)
    left += T(182, 138, "玉米 · 甘薯传入", 24, "#4d6b35")
    left += T(182, 166, "美洲 → 中国 · 高产耐旱", 18, TEAL, "middle", 600)
    left += PHOTO("m20-corn", 52, 180, 260, 150, "Asbestos · CC BY-SA 2.0")
    left += T(182, 358, "玉米", 21, INK)
    left += PHOTO("m20-sweet", 52, 370, 260, 118, "Llez · CC BY-SA 3.0")
    left += T(182, 516, "甘薯 · 山地丘陵也能种", 19, INK)
    left += T(182, 540, "养活更多人口", 17, "#4d6b35", "middle", 600)
    b += G(0, left + HOT(0, 84, 140))
    # middle merchant routes（真实地形嵌图）
    mid = R(344, 100, 300, 448, "#fdf3da", 18, "#b98d4f", 2)
    mid += T(494, 140, "商帮走天下", 24, RED)
    _inner = (_mroute("frontier", [(112.55,37.87),(109,43),(106.45,50.35)], "#b03a2e", 9)
              + _mcity("frontier", 112.55, 37.87, "山西", -16, -14, "end", 9)
              + _mcity("frontier", 106.45, 50.35, "恰克图", 16, -10, "start", 9)
              + _mlabel("frontier", 105.5, 44.5, "晋商茶路·票号", 24, "#8c2b1d")
              + _mroute("frontier", [(118.43,29.87),(119.41,32.39)], "#2e5f8a", 9)
              + _mcity("frontier", 118.43, 29.87, "徽州", -16, 30, "end", 9, "#2e5f8a")
              + _mcity("frontier", 119.41, 32.39, "扬州", 16, -12, "start", 9, "#2e5f8a")
              + _mlabel("frontier", 113.5, 30.2, "徽商盐粮", 24, "#1d4066")
              + _mlabel("frontier", 112, 52.5, "白银成主要货币", 22, "#5a4326"))
    mid += _nested("frontier", 356, 152, 276, 384, (420, 30, 330, 460), _inner, "m20")
    b += G(1, mid + HOT(1, 596, 140))
    # right workshop
    right = R(660, 100, 264, 448, "#f7ead9", 18, "#b98d4f", 2)
    right += T(792, 140, "手工工场", 24, "#8a4b2f")
    right += PHOTO("m20-hongcun", 676, 156, 232, 140, "Tom Thai · CC BY 2.0")
    right += T(792, 322, "徽商故里 · 宏村", 18, "#6b5433", "middle", 600)
    # loom
    right += R(716, 356, 152, 96, "#e8d5ae", 8, "#8a6d3b", 3)
    for lx in range(732, 860, 16):
        right += P(f"M{lx},362 L{lx},446", "#b03a2e" if lx % 32 == 0 else "#2e5f8a", 3, op=0.8)
    right += P("M716,404 L868,404", GOLD, 7, anim="m20kdrift 1.8s ease-in-out infinite")
    right += T(792, 482, "苏州丝织 · 景德镇瓷", 18, "#6b5433", "middle", 600)
    b += G(2, right + HOT(2, 884, 140))
    # employment relation + population
    g3 = PERSON(692, 548, RED, 0.72) + T(716, 556, "机户出资", 19, RED, "start")
    g3 += PERSON(806, 548, BLUE, 0.72) + T(830, 556, "机工出力", 19, BLUE, "start")
    b += G(3, g3 + HOT(3, 792, 548))
    g4 = R(52, 552, 560, 30, "none", 8, "none", 0)
    g4 += T(64, 574, "人口增长 ↔ 人地矛盾：盛世之下，压力渐生", 19, INK, "start")
    b += G(4, g4 + HOT(4, 640, 562))
    return _svg(20, b)


# ---------- 21 北京城：实景照片 + 平面层层相套 ----------
def _s21():
    b = HEAD(21, "北京城 · 层层相套与中轴线", "正南北地图 · 北在上")
    # 正南北投影：经纬度 -> 地图坐标（北上南下，轴线竖直）
    def X(lon): return 86 + (lon - 116.33) / 0.14 * 520
    def Y(lat): return 126 + (39.955 - lat) / 0.10 * 588
    def rect(lon0, lat1, lon1, lat0, fill, stroke, sw=3, op=1):
        return R(X(lon0), Y(lat1), X(lon1)-X(lon0), Y(lat0)-Y(lat1), fill, 6, stroke, sw, op)
    b += R(36, 96, 620, 648, "#eef0dc", 18, "#b98d4f", 2)
    # 街区肌理（示意网格）+ 水系
    for i in range(13):
        x = 86 + i * 43
        b += P(f"M{x},126 L{x},714", "#d8d2b8", 5, op=0.7)
    for i in range(15):
        y = 126 + i * 42
        b += P(f"M86,{y} L606,{y}", "#d8d2b8", 5, op=0.7)
    b += P(f"M{X(116.345)},{Y(39.945)} Q{X(116.37)},{Y(39.92)} {X(116.355)},{Y(39.885)}", BLUE, 9, op=0.45)
    b += T(X(116.352), Y(39.932), "什刹海", 17, BLUE)
    # 城墙层套（真实经纬度约略范围）
    b += rect(116.355, 39.888, 116.442, 39.862, "#efe6c4", "#c9bd92")          # 外城
    b += rect(116.352, 39.947, 116.445, 39.888, "#f3ecd2", "#b9a86f")          # 内城
    b += rect(116.378, 39.936, 116.422, 39.902, "#f8ecc9", "#d8bd8a")          # 皇城
    b += rect(116.390, 39.926, 116.405, 39.908, "#fbe3d5", "#c94f3d")          # 紫禁城
    b += rect(116.3935, 39.9185, 116.401, 39.9145, "#c94f3d", "#8c2b1d", 2)    # 太和殿
    b += P(f"M{X(116.388)},{Y(39.928)} Q{X(116.397)},{Y(39.934)} {X(116.407)},{Y(39.928)} L{X(116.405)},{Y(39.923)} L{X(116.390)},{Y(39.923)} Z", "#7a9a3e", 2, fill="#a9c48a")  # 景山
    layers = [
        (0, rect(116.355, 39.888, 116.442, 39.862, "none", RED, 6) + T(X(116.362), Y(39.874), "外城", 20, RED, "start"), 250, 673),
        (1, rect(116.352, 39.947, 116.445, 39.888, "none", "#5d7d2e", 6) + T(X(116.360), Y(39.941), "内城", 20, "#4d6b35", "start"), 250, 173),
        (2, rect(116.378, 39.936, 116.422, 39.902, "none", "#b8860b", 6) + T(X(116.380), Y(39.904), "皇城", 19, "#8a6508", "start"), 264, 430),
        (3, rect(116.390, 39.926, 116.405, 39.908, "none", RED, 6) + T(478, Y(39.917), "紫禁城", 19, RED, "start"), 365, 350),
    ]
    for i, g, hx, hy in layers:
        b += G(i, g + HOT(i, hx, hy))
    # 中轴线五点（真实纬度，同一经度竖线）
    pts = [(39.865, "永定门", -1), (39.908, "天安门", -1), (39.9165, "太和殿", 1), (39.925, "景山", -1), (39.940, "钟鼓楼", 1)]
    ax = X(116.397)
    g4 = P(f"M{ax},{Y(39.862)} L{ax},{Y(39.947)}", RED, 5, "12 9", anim="m21kflow 1s linear infinite")
    for lat, nm, side in pts:
        y = Y(lat)
        g4 += CIRC(ax, y, 10, RED, "#fff", 3)
        lx = ax + side * 26
        g4 += P(f"M{ax},{y} L{lx},{y}", RED, 3)
        g4 += R(lx if side > 0 else lx - 104, y - 20, 104, 40, "rgba(255,253,244,.96)", 10, "#c94f3d", 2)
        g4 += T(lx + side * 52, y + 7, nm, 20, RED)
    b += G(4, g4 + HOT(4, 334, 190))
    # 指北针 + 比例说明
    b += CIRC(612, 140, 26, "rgba(255,248,231,.95)", "#a98a5f", 2)
    b += P("M612,120 L619,142 L612,160 L605,142 Z", RED, 2, fill=RED) + T(612, 112, "北", 19, INK)
    b += T(346, 736, "正南北向地图（经纬度落点）· 城墙范围约略", 17, "#6b5433", "middle", 600)
    # 右侧：2025 Sentinel-2 卫星图（EOX cloudless, CC BY 4.0）+ 图例
    b += R(680, 96, 244, 648, "#fdf6e0", 18, "#b98d4f", 2)
    b += PHOTO("m21-aerial", 692, 108, 220, 296, "2025 卫星图 · Sentinel-2")
    b += P("M802,392 L802,128", RED, 3.5, "9 7", op=0.9)
    for ly, nm in [(265, "紫禁城"), (332, "天安门广场"), (370, "正阳门")]:
        b += R(812, ly - 17, len(nm) * 17 + 18, 34, "rgba(255,253,244,.94)", 9, "#c94f3d", 2)
        b += T(821 + len(nm) * 8.5, ly + 6, nm, 17, RED)
    b += T(802, 432, "卫星看中轴线：南 → 北", 19, RED)
    b += T(802, 478, "层层相套", 24, RED)
    for i, (nm, ds, c) in enumerate([("外城", "嘉靖加筑", "#efe6c4"), ("内城", "明城主体", "#f3ecd2"),
                                     ("皇城", "宫殿衙署", "#f8ecc9"), ("紫禁城", "皇帝居所", "#fbe3d5")]):
        x = 700 + (i % 2) * 118; y = 496 + (i // 2) * 74
        b += R(x, y, 104, 62, c, 10, "#a98a56", 2) + T(x + 52, y + 27, nm, 20, INK) + T(x + 52, y + 52, ds, 15, "#6b5433", "middle", 600)
    b += T(802, 676, "中轴线五点", 22, RED)
    b += T(802, 708, "永定门→天安门→太和殿", 17, INK, "middle", 650)
    b += T(802, 734, "→景山→钟鼓楼", 17, INK, "middle", 650)
    return _svg(21, b, 780)


# ---------- 22 乡村年节：实景照片 + 节日年轮 ----------
def _s22():
    b = HEAD(22, "乡村年节 · 实景与节日年轮", "照片为今日年俗")
    # dragon dance photo (step0)
    g0 = PHOTO("m22-dragon", 36, 96, 612, 316, "龙女 · CC BY 2.5 cn")
    g0 += R(56, 116, 230, 42, "rgba(255,253,244,.94)", 11, "#a98a56", 2) + T(171, 145, "舞龙 · 社火闹新春", 20, RED)
    b += G(0, g0 + HOT(0, 620, 124))
    # market card (step1)
    g1 = R(36, 424, 396, 212, "#fdf3da", 16, TEAL, 2)
    g1 += T(60, 464, "市集年货 · 踩高跷", 21, TEAL, "start")
    g1 += T(60, 498, "赶集置办年货，社火表演", 18, INK, "start", 650)
    g1 += T(60, 528, "儿童放爆竹，村村热闹", 18, INK, "start", 650)
    b += G(1, g1 + HOT(1, 404, 452))
    # couplets photo (step2): 竖幅完整入画，署名在图下不遮挡
    g2 = R(448, 416, 200, 220, "#fdf3da", 16, "#b98d4f", 2)
    g2 += T(548, 444, "贴春联 · 拜年", 19, RED)
    g2 += ('<clipPath id="ph-chunlian"><rect x="490" y="454" width="116" height="140" rx="10"/></clipPath>'
           '<image href="assets/img/m22-chunlian.jpg" x="490" y="454" width="116" height="140" '
           'preserveAspectRatio="xMidYMid meet" clip-path="url(#ph-chunlian)"/>'
           '<rect x="490" y="454" width="116" height="140" rx="10" fill="none" stroke="#a98a56" stroke-width="2"/>')
    g2 += T(548, 618, "Aaaatu · CC BY-SA 4.0", 17, "#6b5433", "middle", 600)
    b += G(2, g2 + HOT(2, 620, 452))
    # festival wheel right (step3)
    wheel = R(664, 96, 260, 540, "#fdf3da", 18, "#b98d4f", 2) + T(794, 140, "节日年轮", 25, INK)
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
    wheel += T(794, 560, "祭祖 · 祈福 · 驱疫 · 庆丰收", 18, "#6b5433", "middle", 600)
    wheel += T(794, 594, "傣族泼水节 · 火把节等", 17, "#6b5433", "middle", 600)
    b += G(3, wheel + HOT(3, 884, 140))
    g4 = T(342, 672, "几百年前的年味，今天仍在延续", 19, INK)
    b += G(4, g4 + HOT(4, 620, 658))
    return _svg(22, b, 700)


# ---------- 23 史料互证：实物照片卡片 ----------
def _s23():
    b = HEAD(23, "史料互证操作台 · 三镜与靖康之变", "文献 · 实物 · 图像")
    mirrors = [("铜镜", "正衣冠", GOLD), ("史镜", "知兴替", TEAL), ("人镜", "明得失", RED)]
    g0 = R(52, 100, 856, 104, "#fdf3da", 18, "#b98d4f", 2)
    g0 += T(84, 142, "唐太宗“三镜”", 22, INK, "start") + T(84, 176, "读史先明出处", 17, "#6b5433", "start", 600)
    for i, (nm, sub, c) in enumerate(mirrors):
        x = 300 + i * 165
        g0 += CIRC(x, 142, 38, "#e8eef2", c, 5, extra='style="animation:m23kpulse 3s ease-in-out infinite;transform-box:fill-box;transform-origin:center"')
        g0 += T(x, 138, nm, 21, INK) + T(x, 164, sub, 17, c, "middle", 600)
    g0 += T(872, 148, "问题：1127 靖康之变", 18, RED, "end") + T(872, 178, "北宋如何灭亡？", 18, RED, "end")
    b += G(0, g0 + HOT(0, 884, 122))
    cards = [
        (52, "文献史料", BLUE, "m23-beilin", "碑林石碑 Gary Todd CC0",
         ["《宋史》《金史》记载", "看出处 · 作者 · 年代", "金军攻破开封，徽钦被俘"]),
        (344, "实物史料", TEAL, "m23-compass", "木罗盘 Gary Todd CC0",
         ["遗址 · 兵器 · 钱币器物", "年代测定 · 出土地点", "印证战争与生活"]),
        (636, "图像史料", "#8a5aa0", "m23-qingming", "《清明上河图》公版",
         ["后世绘画描绘", "先辨创作年代与亲历", "想象成分要剔除"]),
    ]
    for idx, (x, title, c, img, credit, lines) in enumerate(cards):
        card = R(x, 226, 272, 272, "#fffdf4", 18, c, 3)
        card += R(x, 226, 272, 52, c, 18, c, 1) + T(x + 136, 261, title, 24, "#fff")
        card += PHOTO(img, x + 16, 290, 240, 86, credit)
        for j, ln in enumerate(lines):
            card += T(x + 136, 432 + j * 30, ln, 18, INK, "middle", 650)
        b += G(idx + 1, card + HOT(idx + 1, x + 236, 252))
    g4 = P("M188,498 Q480,548 772,498", RED, 5, "11 8", "m23-arr", anim="m23kflow 1s linear infinite")
    g4 += R(252, 532, 456, 58, "url(#m23-gold)", 16, "#a98a56", 2)
    g4 += T(480, 558, "互证结论：三类史料指向一致", 22, INK)
    g4 += T(480, 582, "1127 年金灭北宋 —— 可信", 18, "#6b5433", "middle", 600)
    g4 += (f'<g style="animation:m23kdrift 2.6s ease-in-out infinite">'
           + CIRC(806, 552, 30, "rgba(191,224,234,0.45)", INK, 5)
           + P("M828,574 L862,608", INK, 9) + '</g>')
    b += G(4, g4 + HOT(4, 884, 560))
    g5 = T(52, 648, "真伪辨析：孤证不立 · 后出材料降格使用 · 与常识冲突先存疑", 18, RED, "start")
    b += G(5, g5 + HOT(5, 884, 636))
    return _svg(23, b, 700)


# 真实地形版覆盖
from map_overrides import m17 as _rm17, m18 as _rm18
_s17, _s18 = _rm17, _rm18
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
