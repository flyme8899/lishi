# -*- coding: utf-8 -*-
"""第五章补充图解。"""
from figbase import (AMBER, BLUE, GREEN, GRAY, INK, LINE, PAPER, PURPLE, RED, SOFT, TEAL,
                     arrow, box, defs, multi, sp, svg, txt)


# ---------- 5.1 制造的门类与升级 ----------
def fig_makecat(w=1000, h=400):
    b = [defs(TEAL, BLUE, AMBER, GREEN, PURPLE, RED)]
    b.append(txt(500, 34, '制造：把原材料转化为人类所需产品的工程技术', fs=15.5, fill=INK, weight=700))
    cats = [('电子', '芯片、手机'), ('汽车', '整车、零部件'), ('船舶', '船体、配套'), ('机械', '机床、农机'),
            ('化学', '化肥、药品'), ('食品', '粮油、饮料'), ('纺织', '纱线、成衣'), ('医药', '制剂、器械')]
    for i, (name, ex) in enumerate(cats):
        x = 40 + (i % 4) * 236
        y = 60 + (i // 4) * 78
        b.append(f'<rect x="{x}" y="{y}" width="212" height="62" rx="12" fill="#FCFEFD" stroke="{TEAL}" stroke-width="1.2"/>')
        b.append(txt(x + 18, y + 26, name + '制造', fs=13.6, fill=TEAL, weight=700, anchor='start'))
        b.append(txt(x + 18, y + 46, '如 ' + ex, fs=11.4, fill='#7A8C95', anchor='start'))
    b.append(txt(500, 244, '门类之间的共同点：都要经过设计—选材—加工—检验', fs=12.4, fill='#93A5AE'))

    b.append(box(40, 268, 920, 108, '', color=AMBER, fill='#FFFCF5'))
    b.append(txt(72, 296, '从制造大国到制造强国', fs=15, fill=AMBER, weight=700, anchor='start'))
    b.append(arrow(72, 344, 300, 344, color=GRAY, w=2.4))
    b.append(txt(186, 334, '规模大、门类全', fs=11.8, fill='#7A8C95'))
    b.append(arrow(320, 344, 560, 344, color=AMBER, w=2.8))
    b.append(txt(440, 334, '关键技术自主可控', fs=11.8, fill=AMBER))
    b.append(arrow(580, 344, 820, 344, color=GREEN, w=2.8))
    b.append(txt(700, 334, '智能化、绿色化', fs=11.8, fill=GREEN))
    b.append(txt(350, 362, '手撕钢 0.015 mm · 9000 t 一体化压铸 · 增材制造', fs=11.6, fill='#8A7A5E'))
    return svg(w, h, ''.join(b))


# ---------- 5.2 金属制品的制造 ----------
def fig_metal(w=1000, h=492):
    b = [defs(AMBER, BLUE, RED, GREEN, PURPLE)]
    b.append(txt(240, 32, '成型技术：让材料发生永久形变', fs=14.5, fill=INK, weight=700, anchor='start'))
    # 五种成型
    items = [('轧制', '钢轨、钢板'), ('挤压', '铝合金窗'), ('拉拔', '铜丝'), ('锻造', '马蹄铁'), ('冲压', '车架')]
    for i, (name, ex) in enumerate(items):
        x = 20 + (i % 3) * 166
        y = 50 + (i // 3) * 132
        b.append(f'<rect x="{x}" y="{y}" width="152" height="118" rx="12" fill="#FFFFFF" stroke="{AMBER}" stroke-width="1.2"/>')
        b.append(txt(x + 76, y + 24, name, fs=13.4, fill=AMBER, weight=700))
        if i == 0:
            b.append(f'<rect x="{x + 26}" y="{y + 46}" width="100" height="10" rx="3" fill="#C9A24A"/>')
            b.append(f'<circle cx="{x + 46}" cy="{y + 84}" r="12" fill="#E4D6BC" stroke="#8C7A5B"/>')
            b.append(f'<circle cx="{x + 108}" cy="{y + 84}" r="12" fill="#E4D6BC" stroke="#8C7A5B"/>')
        elif i == 1:
            b.append(f'<rect x="{x + 26}" y="{y + 44}" width="34" height="40" rx="4" fill="#DCEBF7" stroke="{BLUE}"/>')
            b.append(f'<path d="M {x + 62} {y + 64} L {x + 116} {y + 64}" stroke="{BLUE}" stroke-width="7" stroke-linecap="round"/>')
        elif i == 2:
            b.append(f'<path d="M {x + 30} {y + 62} L {x + 122} {y + 62}" stroke="#C9A24A" stroke-width="4"/>')
            b.append(f'<circle cx="{x + 126}" cy="{y + 62}" r="9" fill="none" stroke="#8C7A5B"/>')
        elif i == 3:
            b.append(f'<rect x="{x + 40}" y="{y + 54}" width="34" height="16" rx="4" fill="#C9CBCE" stroke="#8C959C"/>')
            b.append(f'<rect x="{x + 56}" y="{y + 44}" width="16" height="40" rx="4" fill="#9AA0A6"/>')
        else:
            b.append(f'<path d="M {x + 28} {y + 88} L {x + 42} {y + 46} L {x + 112} {y + 46} L {x + 124} {y + 88} Z" fill="#DCEBF7" stroke="{BLUE}"/>')
        b.append(txt(x + 76, y + 108, ex, fs=10.8, fill='#7A8C95'))

    # 铸造流程
    b.append(txt(560, 300, '铸造：液态金属注入模具，凝固后脱模', fs=14.5, fill=INK, weight=700, anchor='start'))
    steps = [('熔化', '铁水、铝液'), ('浇注', '注入砂型'), ('凝固', '冷却成形'), ('脱模', '得到铸件')]
    for i, (t, d) in enumerate(steps):
        x = 536 + i * 112
        y = 320
        b.append(f'<rect x="{x}" y="{y}" width="98" height="76" rx="10" fill="#FFFDF8" stroke="{RED}" stroke-width="1.2"/>')
        if i == 0:
            b.append(f'<path d="M {x + 28} {y + 44} h 40 v 26 h -40 Z" fill="#F6D9C8" stroke="{RED}"/>')
            b.append(f'<path d="M {x + 34} {y + 36} q 6 -12 12 0 M {x + 50} {y + 34} q 6 -12 12 0" stroke="#C9A24A" stroke-width="2" fill="none"/>')
        elif i == 1:
            b.append(f'<path d="M {x + 26} {y + 34} h 44 l 8 34 h -60 Z" fill="#D8CDB6" stroke="#8C7A5B"/>')
            b.append(f'<rect x="{x + 30}" y="{y + 56}" width="36" height="14" fill="#C9A24A"/>')
        elif i == 2:
            b.append(f'<rect x="{x + 26}" y="{y + 40}" width="44" height="30" rx="4" fill="#C9CBCE" stroke="#8C959C"/>')
            b.append(f'<path d="M {x + 22} {y + 76} l 52 0" stroke="{BLUE}" stroke-width="2" stroke-dasharray="4 3"/>')
        else:
            b.append(f'<path d="M {x + 30} {y + 40} h 36 l 6 30 h -48 Z" fill="#C9CBCE" stroke="#8C959C"/>')
            b.append(f'<path d="M {x + 24} {y + 78} l 16 -14 M {x + 72} {y + 78} l -16 -14" stroke="{GREEN}" stroke-width="2"/>')
        b.append(txt(x + 49, y + 96, t, fs=12, fill=RED, weight=700))
        b.append(txt(x + 49, y + 114, d, fs=10, fill='#7A8C95'))
        if i < 3:
            b.append(arrow(x + 100, y + 38, x + 108, y + 38, color=GRAY, w=1.8))
    b.append(box(20, 320, 480, 116, '', color=TEAL, fill='#F7FBFC'))
    b.append(txt(260, 346, '成型 vs 铸造', fs=13, fill=TEAL, weight=700))
    b.append(txt(260, 370, '成型：靠压力使固态金属变形，适合型材、板材、锻件', fs=11.2, fill='#5A6E78'))
    b.append(txt(260, 392, '铸造：靠液态充型，适合形状复杂的构件，成本较低', fs=11.2, fill='#5A6E78'))
    b.append(txt(260, 416, '手撕钢靠轧制做到 0.015 mm，一体化压铸把几十个零件合成一件', fs=10.8, fill='#8A7A5E'))
    return svg(w, h, ''.join(b))


# ---------- 5.2 塑料品的制造 ----------
def fig_plastic(w=1000, h=486):
    b = [defs(BLUE, RED, GREEN, AMBER, PURPLE)]
    b.append(txt(250, 32, '两类塑料：受热后的表现不同', fs=14.5, fill=INK, weight=700, anchor='start'))
    b.append(box(20, 48, 214, 164, '', color=BLUE, fill='#FBFDFF'))
    b.append(txt(127, 74, '热塑性塑料', fs=14, fill=BLUE, weight=700))
    b.append(f'<path d="M 66 96 q 30 -22 60 0 q 30 22 60 0" stroke="{BLUE}" stroke-width="3" fill="none"/>')
    b.append(txt(127, 132, '加热软化，冷却硬化', fs=11.6, fill='#5A6E78'))
    b.append(txt(127, 152, '可反复重塑', fs=11.6, fill='#5A6E78'))
    b.append(txt(127, 176, 'PE、PP、PVC、PS', fs=11.4, fill='#7A8C95'))
    b.append(txt(127, 196, '塑料袋、水管、盆', fs=11.4, fill='#7A8C95'))

    b.append(box(20, 226, 214, 182, '', color=RED, fill='#FFFCFB'))
    b.append(txt(127, 252, '热固性塑料', fs=14, fill=RED, weight=700))
    b.append(f'<path d="M 62 276 h 60 M 62 288 h 60 M 62 300 h 60" stroke="{RED}" stroke-width="3" opacity=".7"/>')
    b.append(f'<path d="M 130 276 q 20 12 0 24" stroke="{RED}" stroke-width="3" fill="none"/>')
    b.append(txt(127, 330, '受热发生化学变化而硬化', fs=11.6, fill='#5A6E78'))
    b.append(txt(127, 350, '再加热不软化，不能重塑', fs=11.6, fill='#5A6E78'))
    b.append(txt(127, 374, '酚醛树脂、环氧树脂', fs=11.2, fill='#7A8C95'))
    b.append(txt(127, 392, '插座、餐具手柄', fs=11.2, fill='#7A8C95'))

    b.append(txt(270, 32, '', fs=1))
    # 四种成型
    b.append(txt(680, 32, '四种成型方法', fs=14.5, fill=INK, weight=700))
    methods = [('模压成型', '粉状/粒状料填入模具，加热加压', AMBER),
               ('挤出成型', '加热成泥状，螺杆由细孔挤出', GREEN),
               ('注射成型', '熔化后注入模腔，冷却定型', BLUE),
               ('浇铸成型', '液态塑料倒入模具硬化', PURPLE)]
    for i, (name, note, col) in enumerate(methods):
        x = 264 + (i % 2) * 366
        y = 56 + (i // 2) * 142
        b.append(f'<rect x="{x}" y="{y}" width="342" height="126" rx="12" fill="#FFFFFF" stroke="{col}" stroke-width="1.3"/>')
        b.append(txt(x + 18, y + 28, name, fs=13.6, fill=col, weight=700, anchor='start'))
        if i == 0:
            b.append(f'<path d="M {x + 40} {y + 44} l 0 12" stroke="{col}" stroke-width="3" marker-end="url(#ah-B97213)"/>')
            b.append(f'<rect x="{x + 18}" y="{y + 58}" width="52" height="14" fill="#E4D6BC" stroke="#8C7A5B"/>')
            b.append(f'<rect x="{x + 18}" y="{y + 74}" width="52" height="24" fill="#F6E7C9" stroke="#8C7A5B"/>')
            b.append(f'<rect x="{x + 18}" y="{y + 98}" width="52" height="8" fill="#C9A24A" opacity=".7"/>')
        elif i == 1:
            b.append(f'<rect x="{x + 18}" y="{y + 50}" width="60" height="34" rx="6" fill="#F6E7C9" stroke="#8C7A5B"/>')
            b.append(f'<path d="M {x + 80} {y + 66} l 26 0" stroke="{col}" stroke-width="6" stroke-linecap="round"/>')
            b.append(f'<path d="M {x + 106} {y + 60} q 8 6 0 12 M {x + 112} {y + 56} q 10 10 0 20" stroke="{col}" stroke-width="2" fill="none"/>')
        elif i == 2:
            b.append(f'<rect x="{x + 18}" y="{y + 48}" width="40" height="26" rx="4" fill="#DCEBF7" stroke="{col}"/>')
            b.append(f'<path d="M {x + 58} {y + 60} l 24 0" stroke="{col}" stroke-width="4"/>')
            b.append(f'<path d="M {x + 82} {y + 46} h 30 v 28 h -30 Z" fill="#EDF3F8" stroke="{col}"/>')
        else:
            b.append(f'<path d="M {x + 24} {y + 48} h 44 l 6 26 h -56 Z" fill="#EDE7F8" stroke="{col}"/>')
            b.append(f'<path d="M {x + 46} {y + 42} l 0 -10" stroke="{col}" stroke-width="3" marker-end="url(#ah-5B4F9E)"/>')
            b.append(f'<rect x="{x + 26}" y="{y + 86}" width="44" height="14" fill="#C9BEE6" opacity=".8"/>')
        b.append(txt(x + 18, y + 118, note, fs=10.8, fill='#7A8C95', anchor='start'))
    b.append(txt(500, 440, '选哪种：看塑料类型、制品形状与批量——热固性塑料多用模压、浇铸，热塑性塑料多用挤出、注射', fs=12.2, fill='#93A5AE'))
    return svg(w, h, ''.join(b))


# ---------- 5.2 陶瓷器的制造 ----------
def fig_ceramic(w=1000, h=468):
    b = [defs(AMBER, RED, BLUE, GREEN)]
    steps = [('揉泥', '排空气泡', '—'), ('制坯', '按器型成型', '—'), ('干燥', '自然晾干', '—'),
             ('素烧', '使坯体牢固、易吸釉', '800～900 ℃'), ('施釉', '浸、淋、刷、荡、喷', '—'),
             ('烧制', '釉熔于坯体表面', '陶 900 ℃ / 瓷 >1200 ℃')]
    for i, (name, note, temp) in enumerate(steps):
        x = 30 + i * 162
        y = 62
        b.append(f'<rect x="{x}" y="{y}" width="146" height="176" rx="12" fill="#FFFFFF" stroke="{AMBER}" stroke-width="1.3"/>')
        b.append(f'<circle cx="{x + 26}" cy="{y + 26}" r="13" fill="#FCF3E4" stroke="{AMBER}" stroke-width="1.2"/>')
        b.append(txt(x + 26, y + 31, str(i + 1), fs=12, fill=AMBER, weight=700))
        b.append(txt(x + 73, y + 32, name, fs=14, fill=AMBER, weight=700, anchor='start'))
        # 小图
        if i == 0:
            b.append(f'<ellipse cx="{x + 73}" cy="{y + 82}" rx="34" ry="20" fill="#E4D6BC" stroke="#8C7A5B"/>')
            b.append(f'<path d="M {x + 45} {y + 82} q 14 -12 28 0 q 14 12 28 0" stroke="#8C7A5B" stroke-width="1.4" fill="none"/>')
        elif i == 1:
            b.append(f'<path d="M {x + 46} {y + 104} q 6 -44 27 -44 q 21 0 27 44 Z" fill="#E4D6BC" stroke="#8C7A5B"/>')
        elif i == 2:
            b.append(f'<path d="M {x + 46} {y + 104} q 6 -44 27 -44 q 21 0 27 44 Z" fill="#EFE3C8" stroke="#8C7A5B"/>')
            b.append(f'<path d="M {x + 38} {y + 66} q 8 -10 16 0 M {x + 96} {y + 66} q 8 -10 16 0" stroke="{BLUE}" stroke-width="1.6" fill="none"/>')
        elif i == 3:
            b.append(f'<path d="M {x + 46} {y + 104} q 6 -44 27 -44 q 21 0 27 44 Z" fill="#DCCBA8" stroke="#8C7A5B"/>')
            b.append(f'<path d="M {x + 56} {y + 110} q 10 -12 18 -12 q 8 0 18 12" stroke="{RED}" stroke-width="2.4" fill="none"/>')
        elif i == 4:
            b.append(f'<path d="M {x + 46} {y + 104} q 6 -44 27 -44 q 21 0 27 44 Z" fill="#CFE3D2" stroke="#5F8C34"/>')
            b.append(f'<path d="M {x + 60} {y + 54} l 0 14" stroke="{GREEN}" stroke-width="3" marker-end="url(#ah-2C8355)"/>')
        else:
            b.append(f'<path d="M {x + 46} {y + 104} q 6 -44 27 -44 q 21 0 27 44 Z" fill="#F2E2C4" stroke="#8C7A5B"/>')
            b.append(f'<path d="M {x + 52} {y + 74} q 12 -10 22 0 q 10 10 20 0" stroke="{RED}" stroke-width="2" fill="none"/>')
        b.append(txt(x + 73, y + 132, note, fs=10.8, fill='#7A8C95'))
        if temp != '—':
            b.append(txt(x + 73, y + 162, temp, fs=10.8, fill=RED, weight=600))
        if i < 5:
            b.append(arrow(x + 148, y + 70, x + 158, y + 70, color=GRAY, w=1.8))
    b.append(box(60, 262, 880, 88, '', color=RED, fill='#FFFCFB'))
    b.append(txt(500, 286, '陶器与瓷器：工艺相近，成品不同', fs=13.4, fill=RED, weight=700))
    b.append(txt(500, 310, '陶土含氧化铁多、烧成约 900 ℃、表面无釉或低温釉；瓷土氧化铁少、氧化铝高、烧成 1200 ℃以上、表面高温釉', fs=11.8, fill='#8A7A5E'))
    b.append(txt(500, 334, '中国瓷器的发展：陶器 → 瓷器；青瓷 → 白瓷 → 彩瓷', fs=11.8, fill='#8A7A5E'))
    b.append(txt(500, 392, '关键在“温”与“土”：原料决定胎质，温度决定致密度与釉的熔融', fs=12.2, fill='#93A5AE'))
    return svg(w, h, ''.join(b))