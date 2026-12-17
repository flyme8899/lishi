# -*- coding: utf-8 -*-
"""历史七下 第8-14课 互动模块（原创示意绘图，非教材原图复刻）。
API: MODULES = {n: dict(title, stage, steps=[(label,text)...], note)}
共享 JS/CSS 约定: .stage svg 全宽; .hot 指针; [data-step].dim 透明度 .25; .paused 暂停动画。
"""
from map_overlay import nested as _nested, city as _mcity, route as _mroute, label as _mlabel, hot as _mhot

def _hot(i, x, y):
    return (f'<g class="hot" data-step="{i}" transform="translate({x},{y})">'
            f'<circle r="23" fill="#b03a2e" fill-opacity=".92" stroke="#fff8e7" stroke-width="4"/>'
            f'<circle r="28" fill="none" stroke="#b03a2e" stroke-width="3" opacity=".55">'
            f'<animate attributeName="r" values="23;30;23" dur="2.4s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values=".55;0;.55" dur="2.4s" repeatCount="indefinite"/></circle>'
            f'<text y="7" text-anchor="middle" font-size="21" font-weight="700" fill="#fff">{i+1}</text></g>')

def _t(x, y, s, size=20, anchor="middle", fill="#3a2c1c", weight="400", extra=""):
    halo = "#43301c" if fill in ("#fff", "#ffffff") else "#fff8e7"
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" style="paint-order:stroke;stroke:{halo};stroke-width:4px;stroke-linejoin:round" {extra}>{s}</text>')

def _city(x, y, name, sub="", fill="#8c4a2f", scale=1.0):
    s = scale
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<rect x="-30" y="-6" width="60" height="26" rx="3" fill="{fill}"/>'
            f'<path d="M-34 -6 L-22 -22 L-10 -6 M-12 -6 L0 -26 L12 -6 M10 -6 L22 -22 L34 -6" fill="none" stroke="{fill}" stroke-width="6" stroke-linejoin="round"/>'
            f'<rect x="-7" y="4" width="14" height="16" rx="6" fill="#fff3d6"/>'
            f'{_t(0,48,name,21,weight="700")}'
            + (_t(0,72,sub,17,fill="#6b5636") if sub else "") + '</g>')

def _compass(x, y):
    return (f'<g transform="translate({x},{y})"><circle r="34" fill="#fff8e7" fill-opacity=".85" stroke="#8a6d3b" stroke-width="2"/>'
            f'<path d="M0 -30 L8 0 L0 30 L-8 0 Z" fill="#b03a2e"/><path d="M-30 0 L0 -8 L30 0 L0 8 Z" fill="#8a6d3b" opacity=".7"/>'
            f'{_t(0,-42,"北",20,weight="700")}</g>')

def _frame(n, title, sub):
    return (f'<rect width="960" height="600" fill="url(#m{n}-paper)"/>'
            f'<rect x="14" y="14" width="932" height="572" rx="18" fill="none" stroke="#8a6d3b" stroke-width="3"/>'
            f'<rect x="24" y="24" width="912" height="552" rx="12" fill="none" stroke="#c9a86a" stroke-width="1.5"/>'
            + _t(480, 62, title, 30, weight="700", fill="#4a2f1b")
            + _t(480, 92, sub, 18, fill="#7a5c33"))

def _style(n, extra=""):
    return (f'<style>'
            f'@keyframes m{n}k1{{to{{stroke-dashoffset:-56}}}}'
            f'@keyframes m{n}k2{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-8px)}}}}'
            f'@keyframes m{n}k3{{0%,100%{{opacity:.35}}50%{{opacity:1}}}}'
            f'@keyframes m{n}k4{{0%{{transform:rotate(-3deg)}}50%{{transform:rotate(3deg)}}100%{{transform:rotate(-3deg)}}}}'
            f'.m{n}-flow{{stroke-dasharray:14 10;animation:m{n}k1 1.6s linear infinite}}'
            f'.m{n}-float{{animation:m{n}k2 3s ease-in-out infinite}}'
            f'.m{n}-glow{{animation:m{n}k3 2.2s ease-in-out infinite}}'
            f'.m{n}-sway{{transform-origin:center;transform-box:fill-box;animation:m{n}k4 3.4s ease-in-out infinite}}'
            f'text{{font-family:"Noto Serif SC","Songti SC",serif}}'
            + extra + '</style>')

def _defs(n, c1="#f7ead0", c2="#e9d3a8"):
    return (f'<defs><linearGradient id="m{n}-paper" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
            f'<linearGradient id="m{n}-land" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0" stop-color="#e6cf9e"/><stop offset="1" stop-color="#cfa96e"/></linearGradient>'
            f'<linearGradient id="m{n}-sea" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="#a8cfd8"/><stop offset="1" stop-color="#5f97a8"/></linearGradient>'
            f'<radialGradient id="m{n}-sun"><stop offset="0" stop-color="#ffe9a8"/><stop offset="1" stop-color="#e8a33d"/></radialGradient>'
            f'<marker id="m{n}-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0 0 L10 5 L0 10 z" fill="#b03a2e"/></marker>'
            f'<marker id="m{n}-arr2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0 0 L10 5 L0 10 z" fill="#2e6b7a"/></marker></defs>')

def _legend(items, x=52, y=520):
    out = [f'<g><rect x="{x-16}" y="{y-30}" width="330" height="{34*len(items)+18}" rx="10" fill="#fff8e7" fill-opacity=".88" stroke="#8a6d3b"/>']
    for i, (col, lab) in enumerate(items):
        yy = y + i*34
        out.append(f'<line x1="{x}" y1="{yy-6}" x2="{x+44}" y2="{yy-6}" stroke="{col}" stroke-width="6" stroke-linecap="round"/>'
                   + _t(x+56, yy, lab, 18, anchor="start"))
    out.append('</g>')
    return "".join(out)

# ---------------- 8 北宋分化事权 ----------------
def _s8():
    n = 8
    box = lambda x,y,w,h,fill,title,lines: (
        f'<g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{fill}" stroke="#6b4a26" stroke-width="3"/>'
        f'<rect x="{x}" y="{y}" width="{w}" height="44" rx="14" fill="#000" opacity=".16"/>'
        + _t(x+w/2, y+31, title, 23, weight="700", fill="#43301c")
        + "".join(_t(x+w/2, y+76+i*28, ln, 19) for i, ln in enumerate(lines)) + '</g>')
    return f'''<svg viewBox="0 0 960 600" role="img" aria-label="北宋分化事权拆分图">{_defs(n)}{_style(n)}{_frame(n,"北宋：分化事权，互相牵制","示意图 · 一权拆给多衙门，皇帝居中裁决")}
<g data-step="0"><circle cx="480" cy="170" r="58" fill="url(#m8-sun)" stroke="#8a5a1d" stroke-width="4" class="m8-glow"/>
<path d="M448 150 l10-26 12 18 10-30 10 30 12-18 10 26 z" fill="#c98a1d" stroke="#7a4d10" stroke-width="2"/>
{_t(480,196,"皇帝",26,weight="700")}{_t(392,262,"最终裁决权",19,fill="#7a5c33",anchor="end")}</g>
<g data-step="1">{box(70,300,240,150,"#d9e4c5","中书门下",["行政：宰相议政","但无兵权、无财权"])}
<path d="M390 190 C300 230 240 260 205 296" fill="none" stroke="#5a7a3a" stroke-width="6" class="m8-flow" marker-end="url(#m8-arr2)"/></g>
<g data-step="2">{box(360,300,240,150,"#e8c9b8","枢密院",["军政：调兵遣将","但不统兵作战"])}
<path d="M480 232 L480 296" fill="none" stroke="#b03a2e" stroke-width="6" class="m8-flow" marker-end="url(#m8-arr)"/></g>
<g data-step="3">{box(650,300,240,150,"#f2dfae","三司",["财政：盐铁·度支·户部","号称“计相”"])}
<path d="M570 190 C660 230 720 260 755 296" fill="none" stroke="#c98a1d" stroke-width="6" class="m8-flow" marker-end="url(#m8-arr)"/>
<g transform="translate(770,478)"><circle r="20" fill="#e8c85a" stroke="#8a6d1d" stroke-width="3"/><rect x="-7" y="-7" width="14" height="14" fill="#f7ead0" stroke="#8a6d1d" stroke-width="2"/></g></g>
<g data-step="4"><path d="M190 452 C190 500 300 512 390 505 M770 452 C770 500 660 512 570 505" fill="none" stroke="#2e6b7a" stroke-width="5" class="m8-flow" marker-end="url(#m8-arr2)"/>
<rect x="330" y="472" width="300" height="72" rx="12" fill="#cfe0e2" stroke="#2e6b7a" stroke-width="3"/>
{_t(480,502,"地方：通判监督知州",21,weight="700")}{_t(480,530,"转运使掌一路财赋，收归中央",19)}</g>
<g data-step="5"><g class="banner"><path d="M310 360 L356 360 M604 360 L646 360" stroke="#6b4a26" stroke-width="5" stroke-dasharray="4 7"/>
{_t(480,140,"",17)}<rect x="596" y="112" width="300" height="86" rx="12" fill="#fff8e7" stroke="#b03a2e" stroke-width="3"/>
{_t(746,146,"利：防割据、防专权",20,weight="700",fill="#b03a2e")}{_t(746,178,"弊：机构臃肿、效率低下",20)}</g></g>
{_hot(0,404,140)}{_hot(1,100,300)}{_hot(2,390,300)}{_hot(3,680,300)}{_hot(4,360,472)}{_hot(5,620,140)}
</svg>'''

# ---------------- 9 辽夏宋 ----------------
def _s9():
    n = 9
    return f'''<svg viewBox="0 0 960 600" role="img" aria-label="辽夏宋三方并立示意地图">{_defs(n)}{_style(n)}{_frame(n,"辽 · 西夏 · 北宋 三方并立","示意图 · 疆域为约略色块，非精确边界")}
<g data-step="0"><path d="M60 300 L60 150 Q300 105 560 130 Q820 110 900 180 L900 300 Q700 345 480 325 Q240 345 60 300Z" fill="#b9c9a8" stroke="#5a7a3a" stroke-width="3"/>
{_t(640,190,"辽（契丹）",30,weight="700",fill="#3f5c2a")}{_t(640,222,"燕云十六州",19)}{_city(760,255,"上京","辽都城","#5a7a3a")}
<path d="M120 210 q30-34 62 0 q30-34 62 0 M650 150 q26-28 52 0" fill="none" stroke="#7a9a5a" stroke-width="5" stroke-linecap="round"/></g>
<g data-step="1"><path d="M60 300 Q240 345 430 328 L430 470 Q220 500 60 455Z" fill="#e3c39a" stroke="#a87a3a" stroke-width="3"/>
{_t(220,392,"西夏（党项）",28,weight="700",fill="#7a4d10")}{_city(300,440,"兴庆府","西夏都城","#a87a3a",.9)}
<path d="M110 330 q60 26 130 8" fill="none" stroke="#c98a3d" stroke-width="7" stroke-linecap="round" opacity=".6"/></g>
<g data-step="2"><path d="M430 328 Q700 345 900 300 L900 520 Q640 555 430 470Z" fill="#e8b8a8" stroke="#b03a2e" stroke-width="3"/>
{_t(680,405,"北宋",32,weight="700",fill="#8c2b20")}{_city(620,455,"开封","北宋都城","#b03a2e")}
<path d="M470 430 Q620 405 780 435 Q860 448 895 430" fill="none" stroke="#5f97a8" stroke-width="9" stroke-linecap="round" opacity=".75"/>{_t(820,418,"黄河",19,fill="#2e6b7a")}</g>
<g data-step="3"><circle cx="545" cy="322" r="16" fill="#b03a2e" stroke="#fff" stroke-width="4" class="m9-glow"/>
{_t(545,292,"澶渊之盟 1005",22,weight="700",fill="#b03a2e")}
<path d="M600 440 C580 400 562 365 550 338" fill="none" stroke="#c98a1d" stroke-width="6" class="m9-flow" marker-end="url(#m9-arr)"/>
{_t(500,398,"岁币北送",19,fill="#8a5a1d")}</g>
<g data-step="4"><g transform="translate(448,352)"><rect x="-34" y="-22" width="68" height="44" rx="6" fill="#fff3d6" stroke="#6b4a26" stroke-width="3"/><path d="M-40 -22 L0 -46 L40 -22Z" fill="#8c4a2f"/></g>
{_t(448,392,"榷场互市",21,weight="700")}
<path d="M470 340 C540 320 640 315 730 330 M730 352 C640 368 540 368 472 362" fill="none" stroke="#2e6b7a" stroke-width="5" class="m9-flow" marker-end="url(#m9-arr2)"/>
{_t(600,300,"茶·丝绸 ⇄ 马·毛皮",19,fill="#2e6b7a")}</g>
{_compass(878,150)}{_legend([("#c98a1d","岁币流向"),("#2e6b7a","榷场贸易")],60,520)}
{_hot(0,760,200)}{_hot(1,140,330)}{_hot(2,830,470)}{_hot(3,590,322)}{_hot(4,400,320)}
</svg>'''

# ---------------- 10 金南宋 ----------------
def _s10():
    n = 10
    return f'''<svg viewBox="0 0 960 600" role="img" aria-label="金与南宋对峙及岳飞北伐示意地图">{_defs(n)}{_style(n)}{_frame(n,"金与南宋：淮水—大散关一线","示意图 · 界线与路线为约略位置")}
<g data-step="0"><path d="M55 320 L55 140 Q480 100 905 150 L905 315 Q700 285 520 310 Q300 338 55 320Z" fill="#c3b2d9" stroke="#6a549a" stroke-width="3"/>
{_t(560,205,"金",36,weight="700",fill="#4a3670")}{_city(740,240,"会宁","金上京","#6a549a")}{_city(500,262,"开封","旧都沦陷","#6a549a",.85)}</g>
<g data-step="1"><path d="M55 320 Q300 338 520 310 Q700 285 905 315 L905 525 Q480 560 55 515Z" fill="#e8b8a8" stroke="#b03a2e" stroke-width="3"/>
{_t(300,445,"南宋",34,weight="700",fill="#8c2b20")}{_city(700,455,"临安","南宋都城","#b03a2e")}
<path d="M90 500 Q360 470 620 505 Q800 522 900 500" fill="none" stroke="#5f97a8" stroke-width="10" stroke-linecap="round" opacity=".7"/>{_t(170,488,"长江",20,fill="#2e6b7a")}</g>
<g data-step="2"><path d="M110 330 Q330 345 520 318 Q720 292 880 322" fill="none" stroke="#2e6b7a" stroke-width="11" stroke-linecap="round" opacity=".8"/>
<path d="M110 330 Q330 345 520 318 Q720 292 880 322" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="16 12" class="m10-flow"/>
{_t(650,352,"淮水",22,weight="700",fill="#2e6b7a")}
<g transform="translate(150,318)"><path d="M-42 22 L-18-30 L8 8 L26-22 L48 22Z" fill="#8a7a5a" stroke="#5c4d33" stroke-width="3"/></g>
{_t(150,372,"大散关",22,weight="700")}{_t(480,290,"绍兴和议界线",20,fill="#4a3670")}</g>
<g data-step="3"><path d="M665 430 C600 385 555 360 520 330 C500 312 498 300 500 282" fill="none" stroke="#b03a2e" stroke-width="7" class="m10-flow" marker-end="url(#m10-arr)"/>
<circle cx="505" cy="300" r="15" fill="#b03a2e" stroke="#fff" stroke-width="4" class="m10-glow"/>
{_t(430,300,"郾城大捷 1140",23,weight="700",fill="#b03a2e")}{_t(585,398,"岳飞北伐",21,weight="700")}
<g class="m10-float"><path d="M600 350 l34-12 -8 26 -18 4z" fill="#b03a2e"/><rect x="598" y="338" width="5" height="52" fill="#6b4a26"/>{_t(640,338,"岳",20,weight="700",fill="#fff")}</g></g>
<g data-step="4"><rect x="64" y="118" width="300" height="104" rx="12" fill="#fff8e7" stroke="#b03a2e" stroke-width="3"/>
{_t(214,152,"“直捣黄龙”未成",22,weight="700",fill="#b03a2e")}{_t(214,184,"十二道金牌召回",20)}{_t(214,210,"风波亭遇害 1142",19,fill="#6b5636")}
<path d="M520 330 C580 375 630 405 668 432" fill="none" stroke="#6b5636" stroke-width="5" stroke-dasharray="6 9" marker-end="url(#m10-arr2)"/></g>
{_compass(878,150)}{_legend([("#b03a2e","岳飞北伐路线"),("#2e6b7a","淮水—大散关界线")],60,520)}
{_hot(0,740,185)}{_hot(1,700,400)}{_hot(2,150,282)}{_hot(3,548,300)}{_hot(4,330,140)}
</svg>'''

# ---------------- 11 元行省 ----------------
def _s11():
    n = 11
    prov = [("岭北",480,168,"#b9c9a8"),("辽阳",790,225,"#c3b2d9"),("甘肃",190,265,"#e3c39a"),
            ("陕西",345,330,"#e8c9b8"),("河南江北",560,345,"#f2dfae"),("四川",300,425,"#cfe0c5"),
            ("云南",270,505,"#a8cfb8"),("湖广",520,460,"#f0c8c0"),("江西",665,445,"#cfe0e2"),
            ("江浙",790,400,"#f2dfae")]
    blobs = "".join(
        f'<g><ellipse cx="{x}" cy="{y}" rx="86" ry="46" fill="{c}" stroke="#6b5636" stroke-width="2.5" opacity=".92"/>'
        + _t(x, y+7, name+"行省", 19, weight="700") + '</g>' for name,x,y,c in prov)
    return f'''<svg viewBox="0 0 960 600" role="img" aria-label="元朝疆域与行省示意地图">{_defs(n)}{_style(n)}{_frame(n,"元朝疆域：行省制分层图","示意图 · 色块为约略分区，非精确边界")}
<g data-step="0"><path d="M70 470 Q60 220 300 140 Q560 95 800 150 Q905 210 885 360 Q850 520 600 545 Q300 560 130 525 Q75 515 70 470Z" fill="url(#m11-land)" stroke="#8a6d3b" stroke-width="4"/>
{_t(480,132,"空前辽阔的疆域",24,weight="700")}</g>
<g data-step="1">{_city(640,255,"大都","元都城 · 中书省直辖","#b03a2e",1.1)}
<circle cx="640" cy="250" r="52" fill="none" stroke="#b03a2e" stroke-width="4" stroke-dasharray="8 7" class="m11-glow"/></g>
<g data-step="2">{blobs}</g>
<g data-step="3"><ellipse cx="175" cy="425" rx="72" ry="42" fill="#e8d8f0" stroke="#6a549a" stroke-width="4"/>
{_t(175,418,"宣政院",22,weight="700",fill="#4a3670")}{_t(175,446,"辖吐蕃地区",18)}
<path d="M240 405 C380 340 520 300 600 272" fill="none" stroke="#6a549a" stroke-width="5" class="m11-flow" marker-end="url(#m11-arr2)"/></g>
<g data-step="4"><path d="M700 545 Q800 520 900 545 L900 575 L700 575Z" fill="url(#m11-sea)" opacity=".85"/>
<g transform="translate(822,500)"><path d="M-38 18 Q0-16 42 14 Q20 34-20 32Z" fill="#7ab08a" stroke="#3f6b4a" stroke-width="3"/></g>
{_t(822,472,"台湾岛",20,weight="700")}{_t(822,560,"澎湖巡检司",20,weight="700",fill="#1d4a5c")}
<circle cx="778" cy="512" r="11" fill="#b03a2e" stroke="#fff" stroke-width="3" class="m11-glow"/></g>
<g data-step="5"><rect x="64" y="108" width="292" height="96" rx="12" fill="#fff8e7" stroke="#8a6d3b" stroke-width="3"/>
{_t(210,142,"行省：中央派出机构",21,weight="700")}{_t(210,172,"省制沿用至今",20,fill="#b03a2e")}</g>
{_compass(880,150)}
{_hot(0,120,180)}{_hot(1,700,205)}{_hot(2,480,168)}{_hot(3,175,378)}{_hot(4,862,500)}{_hot(5,330,140)}
</svg>'''

# ---------------- 12 交子与经济重心 ----------------
def _s12():
    n = 12
    # 地图底图常亮（不进 data-step 组）：旧版每步各嵌一张底图，非当前步
    # 被 layout 的 .dim 压到 16% 不透明度，整图发灰、标注看不清。
    # 现在底图只嵌一次，分步组只叠城市/路线/标签。
    MX, MY, MW, MH, VB = 505, 148, 430, 400, (235, 150, 500, 465)
    def ov(inner):
        vx, vy, vw, vh = VB
        return (f'<svg x="{MX}" y="{MY}" width="{MW}" height="{MH}" '
                f'viewBox="{vx} {vy} {vw} {vh}" preserveAspectRatio="xMidYMid slice">{inner}</svg>')
    def pill(x, y, s, size=25, fill="#33261a", stroke="#8a6d3b"):
        w = len(s) * size + 26
        return (f'<g><rect x="{x-w/2:.0f}" y="{y-size-8:.0f}" width="{w:.0f}" height="{size+20}" rx="{(size+20)//2}" '
                f'fill="rgba(255,250,240,.95)" stroke="{stroke}" stroke-width="2.5"/>'
                + _t(x, y, s, size, weight="700", fill=fill) + '</g>')
    return f'''<svg viewBox="0 0 960 600" role="img" aria-label="交子票面与经济重心南移示意图">{_defs(n)}{_style(n)}{_frame(n,"交子与经济重心南移","交子原件未见存世 · 左为宋代纸币印版实拍")}
{_nested("merchants",MX,MY,MW,MH,VB,"","m12map")}
{_t(720,132,"经济重心南移（真实地形）",22,weight="700")}
<g data-step="0">
<image href="assets/img/m12-jiaozi-plate.jpg" x="92" y="140" width="212" height="265" preserveAspectRatio="xMidYMid slice"/>
<rect x="92" y="140" width="212" height="265" fill="none" stroke="#8a5a1d" stroke-width="3.5"/>
{_t(198,432,"宋代纸币印版实拍",19,weight="700")}
{_t(198,458,"中国印刷博物馆展品",16,fill="#5a4326")}
{_t(198,482,"Popolon 摄 · CC BY-SA 4.0",15,fill="#8a6d3b")}
<path d="M304 178 L336 178" stroke="#b03a2e" stroke-width="3"/>
{_t(344,186,"上：十枚铜钱纹",19,"start",weight="700")}
<path d="M304 252 L336 252" stroke="#b03a2e" stroke-width="3"/>
{_t(344,260,"中：行用文字",19,"start",weight="700")}
<path d="M304 340 L336 340" stroke="#b03a2e" stroke-width="3"/>
{_t(344,348,"下：屋木人物",19,"start",weight="700")}
{_t(344,392,"“千斯仓”版印版",18,"start",fill="#8c2b1d",weight="700")}
{_t(344,420,"学界多断为南宋会子版",17,"start",fill="#5a4326")}
{_t(344,446,"不是北宋交子原件",17,"start",fill="#5a4326")}
{_t(344,486,"交子：世界最早纸币",20,"start",weight="700")}
{_t(344,514,"北宋四川商人首创",17,"start",fill="#5a4326")}
{_t(344,540,"1024 年官府发行",17,"start",fill="#5a4326")}</g>
<g data-step="1">{ov(
  _mcity("merchants",114.31,34.8,"开封（北宋都城）",0,-26,"middle",9,"#8a6d3b",25)
  + '<path d="M539 232 L585 300" stroke="#fff8e7" stroke-width="17" stroke-linecap="round" opacity=".85"/>'
  + '<path d="M539 232 L585 300" stroke="#b03a2e" stroke-width="9" stroke-linecap="round" marker-end="url(#m12arr)"/>'
  + pill(628,282,"经济重心南移",26,"#8c2b1d","#b03a2e")
  + pill(585,368,"江南富庶",26,"#33511f","#5a7a3a")
  + _mlabel("merchants",110,29.6,"长江",23,"#1d4a6e"))}</g>
<g data-step="2">{ov(
  _mcity("merchants",120.58,31.3,"苏州·湖州",-18,-20,"end",9,"#5a7a3a",25)
  + pill(600,300,"“苏湖熟，天下足”",25,"#33511f","#5a7a3a")
  + _mlabel("merchants",119.6,30.2,"太湖流域稻米产区",22,"#33511f"))}</g>
<g data-step="3">{ov(
  _mcity("merchants",117.18,29.27,"景德镇",-18,-18,"end",9,"#2e6b7a",25)
  + pill(612,452,"瓷都 · 青白瓷",25,"#1d4a5c","#2e6b7a"))}</g>
<g data-step="4">{ov(
  _mcity("merchants",118.68,24.87,"泉州港",-18,8,"end",9,"#b03a2e",25)
  + _mroute("merchants",[(118.68,24.87),(121.5,23.2),(124,22.2)],"#b03a2e",8)
  + pill(618,470,"市舶司 · 海贸出海",25,"#8c2b1d","#b03a2e"))}</g>
<defs><marker id="m12arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="3.2" markerHeight="3.2" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#b03a2e"/></marker></defs>
{_hot(0,120,180)}{_hot(1,628,238)}{_hot(2,760,300)}{_hot(3,560,420)}{_hot(4,905,520)}
</svg>'''


# ---------------- 13 海上丝路 ----------------
def _ship(x, y, s=1.0, flip=1):
    return (f'<g transform="translate({x},{y}) scale({s*flip},{s})" class="m13-sway">'
            f'<path d="M-52 22 Q0 44 56 18 L42 42 Q0 56-38 42Z" fill="#7a4a26" stroke="#4a2c14" stroke-width="3"/>'
            f'<rect x="-3" y="-58" width="6" height="84" fill="#4a2c14"/>'
            f'<path d="M4-56 L52-8 L4-8Z" fill="#fff3d6" stroke="#b03a2e" stroke-width="3"/>'
            f'<path d="M-4-48 L-40-10 L-4-10Z" fill="#f2dfae" stroke="#8a6d3b" stroke-width="3"/>'
            f'<path d="M4-56 h30 l-8 10 h-22z" fill="#b03a2e"/></g>')

def _s13():
    n = 13
    wave = lambda y: f'<path d="M60 {y} q30-16 60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0" fill="none" stroke="#dff2f5" stroke-width="4" opacity=".55"/>'
    return f'''<svg viewBox="0 0 960 600" role="img" aria-label="海上丝绸之路双向航线示意图">{_defs(n)}{_style(n)}{_frame(n,"海上丝绸之路：季风双向航行","示意图 · 航线为约略走向")}
<rect x="40" y="300" width="880" height="250" rx="16" fill="url(#m13-sea)"/>
{wave(360)}{wave(440)}{wave(515)}
<g data-step="0"><path d="M600 300 Q640 200 800 175 Q905 185 905 300Z" fill="url(#m13-land)" stroke="#8a6d3b" stroke-width="3"/>
{_t(790,215,"中国东南沿海",22,weight="700")}
{_city(660,272,"明州","","#8c4a2f",.8)}{_city(760,272,"泉州","","#b03a2e",.85)}{_city(855,272,"广州","","#8c4a2f",.8)}</g>
<g data-step="1"><path d="M760 315 C660 385 560 420 470 445" fill="none" stroke="#b03a2e" stroke-width="7" class="m13-flow" marker-end="url(#m13-arr)"/>
{_t(600,378,"出海：丝绸 · 瓷器 · 茶叶",21,weight="700",fill="#8c2b20")}
<ellipse cx="430" cy="468" rx="105" ry="42" fill="#a8cfb8" stroke="#3f6b4a" stroke-width="3"/>
{_t(430,462,"东南亚",24,weight="700")}{_t(430,490,"香料群岛",18)}</g>
<g data-step="2"><path d="M350 455 C280 440 225 420 185 395" fill="none" stroke="#b03a2e" stroke-width="7" class="m13-flow" marker-end="url(#m13-arr)"/>
<path d="M95 300 Q150 250 225 285 Q245 360 180 420 Q110 405 95 300Z" fill="#e3c39a" stroke="#a87a3a" stroke-width="3"/>
{_t(168,338,"印度",26,weight="700")}{_t(168,368,"棉布 · 香料",18)}</g>
<g data-step="3"><path d="M140 300 C110 255 105 215 118 180" fill="none" stroke="#b03a2e" stroke-width="7" class="m13-flow" marker-end="url(#m13-arr)"/>
<path d="M60 190 Q60 115 190 108 Q285 125 260 190 Q160 225 60 190Z" fill="#e8d8b0" stroke="#a87a3a" stroke-width="3"/>
{_t(160,152,"阿拉伯",26,weight="700")}{_t(160,182,"乳香 · 玻璃器",18)}
{_t(330,150,"→ 再转欧洲",20,fill="#7a5c33")}</g>
<g data-step="4"><path d="M185 425 C300 500 560 530 735 345" fill="none" stroke="#fff3d6" stroke-width="6" class="m13-flow" marker-end="url(#m13-arr2)"/>
{_t(480,545,"回程：香料 · 珍宝 · 药材（借夏季风北归）",21,weight="700",fill="#fff")}
<path d="M350 140 q60-26 120 0 M400 118 q45-20 90 0" fill="none" stroke="#2e6b7a" stroke-width="5" stroke-linecap="round" class="m13-glow"/>
{_t(460,175,"冬季风南下出海",20,fill="#2e6b7a")}</g>
{_ship(565,455,1.05)}{_ship(285,478,.85,-1)}
{_compass(880,150)}{_legend([("#b03a2e","出海航线"),("#2e6b7a","回程航线（图中浅色）")],60,520)}
{_hot(0,760,228)}{_hot(1,430,420)}{_hot(2,168,292)}{_hot(3,160,140)}{_hot(4,480,500)}
</svg>'''

# ---------------- 14 活字印刷 ----------------
def _s14():
    n = 14
    cells = ""
    chars = "天地人和山水风月日星春夏秋冬文武"
    for i, ch in enumerate(chars):
        x = 110 + (i % 4) * 62; y = 215 + (i // 4) * 62
        cells += (f'<g><rect x="{x}" y="{y}" width="52" height="52" rx="7" fill="#9c5a2e" stroke="#6b3d1c" stroke-width="3"/>'
                  + _t(x+26, y+37, ch, 26, weight="700", fill="#fff") + '</g>')
    return f'''<svg viewBox="0 0 960 600" role="img" aria-label="泥活字印刷操作台示意图">{_defs(n)}{_style(n)}{_frame(n,"毕昇泥活字：印刷操作台","原创示意 · 非原物、非《清明上河图》原图")}
<g data-step="0"><rect x="78" y="150" width="330" height="330" rx="14" fill="#8a5a33" stroke="#4a2c14" stroke-width="4"/>
{_t(243,188,"泥活字盘",24,weight="700",fill="#fff")}{cells}
{_t(243,512,"胶泥刻字 · 火烧坚硬",19)}</g>
<g data-step="1"><rect x="455" y="165" width="215" height="215" rx="10" fill="#5c4d33" stroke="#33291a" stroke-width="4"/>
<rect x="472" y="182" width="181" height="181" fill="#e8dcc0"/>
{''.join(f'<line x1="{472+i*45}" y1="182" x2="{472+i*45}" y2="363" stroke="#8a6d3b" stroke-width="3"/>' for i in range(5))}
{''.join(f'<line x1="472" y1="{182+i*45}" x2="653" y2="{182+i*45}" stroke="#8a6d3b" stroke-width="3"/>' for i in range(5))}
{_t(517,222,"活",28,weight="700")}{_t(562,222,"字",28,weight="700")}{_t(607,222,"印",28,weight="700")}{_t(517,267,"刷",28,weight="700")}{_t(562,267,"术",28,weight="700")}
{_t(562,415,"① 排版：铁框排字",21,weight="700")}
<path d="M415 300 C435 295 445 290 452 282" fill="none" stroke="#b03a2e" stroke-width="6" class="m14-flow" marker-end="url(#m14-arr)"/></g>
<g data-step="2"><g class="m14-float"><rect x="700" y="200" width="120" height="34" rx="14" fill="#33291a"/>
<rect x="745" y="150" width="30" height="56" rx="10" fill="#8a5a33"/></g>
<ellipse cx="760" cy="285" rx="78" ry="30" fill="#2b2b2b"/><ellipse cx="735" cy="276" rx="30" ry="10" fill="#666" opacity=".8"/>
{_t(760,345,"② 刷墨",22,weight="700")}{_t(760,374,"松烟墨均匀刷版",19)}</g>
<g data-step="3"><g transform="rotate(-4 760 450)"><rect x="665" y="398" width="190" height="110" rx="6" fill="#fffaf0" stroke="#c9a86a" stroke-width="3"/>
<path d="M685 425 h150 M685 452 h150 M685 479 h105" stroke="#b9a888" stroke-width="5" stroke-linecap="round"/></g>
{_t(760,545,"③ 覆纸轻压",22,weight="700")}
<path d="M620 430 C645 435 655 440 662 448" fill="none" stroke="#2e6b7a" stroke-width="6" class="m14-flow" marker-end="url(#m14-arr2)"/></g>
<g data-step="4"><g transform="rotate(3 545 500)"><rect x="452" y="445" width="190" height="105" rx="6" fill="#fffaf0" stroke="#b03a2e" stroke-width="3"/>
{_t(547,488,"活字印刷术",27,weight="700")}{_t(547,522,"字迹清晰 · 可拆版再用",18)}</g>
{_t(345,560,"④ 揭印：一版多印，活字可重复使用",21,weight="700",fill="#b03a2e")}</g>
<g data-step="5"><rect x="78" y="118" width="0" height="0" fill="none"/>
<g><rect x="690" y="108" width="215" height="62" rx="10" fill="#e9dcc0" stroke="#8a6d3b" stroke-width="3"/>
<path d="M700 152 q22-26 44 0 q22-26 44 0 q22-26 44 0 q22-26 44 0" fill="none" stroke="#5a7a3a" stroke-width="4"/>
<path d="M712 152 v-18 h26 v18 M782 152 v-24 h30 v24 M845 152 v-16 h24 v16" fill="#9c5a2e" stroke="#6b3d1c" stroke-width="2"/>
{_t(797,132,"汴河市井（示意小图）",18,weight="700")}</g>
<rect x="430" y="105" width="235" height="42" rx="10" fill="#fff8e7" stroke="#b03a2e" stroke-width="3"/>
{_t(547,133,"宋朝：四大发明走向成熟",19,weight="700",fill="#b03a2e")}</g>
{_hot(0,100,150)}{_hot(1,470,165)}{_hot(2,825,205)}{_hot(3,680,398)}{_hot(4,470,445)}{_hot(5,705,140)}
</svg>'''

# 真实地形版覆盖
from map_overrides import m9 as _rm9, m10 as _rm10, m11 as _rm11, m13 as _rm13
_s9, _s10, _s11, _s13 = _rm9, _rm10, _rm11, _rm13
from huozi3d import stage_html as _huozi_html
def _s14():
    return _huozi_html()
MODULES = {
    8: dict(title="北宋的政治：分化事权",
            stage=_s8(),
            steps=[("皇帝居中", "赵匡胤加强中央集权：军政、行政、财政大权最终都收归皇帝裁决。"),
                   ("中书门下", "最高行政机构，宰相在此议政，但不再独揽大权——无兵权、无财权。"),
                   ("枢密院", "掌管军政，与中书门下对掌文武大权；调兵与统兵分离，防武将专权。"),
                   ("三司", "盐铁、度支、户部合称三司，掌全国财政，号称“计相”，宰相无权过问。"),
                   ("地方牵制", "知州之外设通判监督；转运使掌一路财赋并收归中央，地方难成割据。"),
                   ("利弊两面", "有效防止割据与专权，但机构重叠、官员冗滥，为“冗官”埋下隐患。")],
            note="示意图为原创绘制，机构位置仅表权力关系，非北宋衙署实景。"),
    9: dict(title="辽、西夏与北宋的并立",
            stage=_s9(),
            steps=[("辽据北方", "契丹族建辽，占燕云十六州，都城上京，与北宋长期对峙于北方。"),
                   ("西夏在西", "党项族建西夏，都城兴庆府，扼守西北，与宋、辽鼎足而立。"),
                   ("北宋都开封", "北宋都城开封，经济繁荣却军事积弱，燕云未复、西北受扰。"),
                   ("澶渊之盟", "1005年宋辽订澶渊之盟：宋每年送辽岁币，换取百余年和平。"),
                   ("榷场互市", "边境设榷场贸易：中原茶、丝绸换北方马匹、毛皮，和平往来成主流。")],
            note="真实地形底图：都城按经纬度落点，政权范围为约略示意，非精确历史边界。"),
    10: dict(title="金与南宋的对峙",
             stage=_s10(),
             steps=[("金灭北宋", "女真族建金，1127年攻破开封，北宋灭亡；金都城会宁（上京）。"),
                    ("南宋偏安", "赵构在临安重建宋朝，史称南宋，依长江天险与金对峙。"),
                    ("淮水—大散关", "绍兴和议划定界线：东起淮水、西至大散关，南宋向金称臣纳贡。"),
                    ("岳飞北伐", "岳飞率岳家军北伐，1140年郾城大捷，金军感叹“撼山易，撼岳家军难”。"),
                    ("功败垂成", "宋高宗与秦桧主和，十二道金牌召回岳飞，1142年岳飞在风波亭遇害。")],
             note="真实地形底图：界线与北伐路线为约略走向，非精确行军路线。"),
    11: dict(title="元朝的统治：行省制",
             stage=_s11(),
             steps=[("疆域空前", "元朝疆域空前辽阔，版图远超汉唐，统一多民族国家进一步发展。"),
                    ("大都与中书省", "都城大都，腹地由中书省直接管辖，是全国政治中心。"),
                    ("十大行省", "地方设行中书省，简称行省，是中央的派出机构；“省”制沿用至今。"),
                    ("宣政院辖吐蕃", "设宣政院管理吐蕃地区军政事务，西藏正式纳入中央行政管辖。"),
                    ("澎湖巡检司", "在澎湖设巡检司，负责巡逻、缉私，管辖澎湖与台湾地区。"),
                    ("制度影响", "行省制加强了中央对地方的管理，成为后世省级行政区划的开端。")],
             note="真实地形底图：行省色块为约略分区，非元代精确政区边界。"),
    12: dict(title="宋代经济的发展：交子与重心南移",
             stage=_s12(),
             steps=[("交子诞生", "北宋四川商人首创交子，后由官府发行，是世界上最早的纸币。"),
                    ("重心南移", "南方农业、手工业、商业全面超过北方，经济重心南移最终完成。"),
                    ("苏湖熟天下足", "太湖流域稻米高产，“苏湖熟，天下足”，江南成为全国粮仓。"),
                    ("景德镇瓷都", "景德镇青白瓷名扬天下，宋代五大名窑各具特色，瓷器远销海外。"),
                    ("泉州海贸", "泉州港商船云集，市舶司管理海外贸易，关税成为重要财源。")],
             note="北宋交子原件未见存世；左图为中国印刷博物馆宋代纸币印版实拍（Popolon，CC BY-SA 4.0），即“千斯仓”版，学界多断为南宋会子印版，并非北宋交子原件，借它看宋代纸币版式（铜钱纹、行用文字、屋木人物）；地图位置约略。"),
    13: dict(title="宋元时期的中外交通：海上丝绸之路",
             stage=_s13(),
             steps=[("三大港口", "泉州、广州、明州（宁波）是宋元最重要的对外贸易港口。"),
                    ("出海东南亚", "借冬季风南下，丝绸、瓷器、茶叶运往东南亚，换回香料。"),
                    ("远抵印度", "航线西行至印度，棉布、香料、宝石随船东来。"),
                    ("阿拉伯与欧洲", "最远抵达阿拉伯半岛，乳香、玻璃器输入，再转运欧洲。"),
                    ("季风往返", "冬季风出海、夏季风北归，季风规律决定了帆船的往返节奏。")],
             note="真实地形底图：航线走向与停靠点为约略标示，非实际航海图。"),
    14: dict(title="宋元时期的科技与文化：活字印刷",
             stage=_s14(),
             steps=[("泥活字", "北宋毕昇用胶泥刻字，火烧变硬，制成一个个可移动的单字。"),
                    ("排版", "按文稿把活字排入铁框，压平版面，一版排成即可开印。"),
                    ("刷墨", "在版面均匀刷上松烟墨，墨色浓淡决定印迹清晰程度。"),
                    ("覆纸", "把纸覆在版面上轻压，使字迹转印到纸面。"),
                    ("揭印再用", "揭下印好的纸；印完拆版，活字可重新排版、反复使用。"),
                    ("市井繁华", "印刷术推动书籍普及；张择端《清明上河图》描绘了汴京市井繁华。")],
             note="真3D示意复原：拖动旋转、点步骤按钮看排版刷墨覆纸揭印；活字字形为示意，非毕昇原物。"),
}
