# -*- coding: utf-8 -*-
"""第五章图解（以真实器物/设备/材料结构为参照的原创 SVG）。

结构依据：芯片引脚、整车/船体/齿轮/烧瓶/成衣等实物轮廓；金属成型按真实
工装（轧辊、挤压模、拉拔模、锻锤砧座、冲压凸凹模）绘制；塑料按分子链
结构（线型链 vs 交联网络）与真实设备（螺杆挤出机、注射机）绘制；陶瓷
六步保持同一器型演进。所有文字 ≥13。
"""
import math

from figbase import (AMBER, BLUE, GREEN, GRAY, INK, LINE, PAPER, PURPLE, RED, SOFT, TEAL,
                     arrow, box, defs, multi, sp, svg, txt)

MUT = '#5A6E78'
STEEL = '#9AA7B1'
STEEL_D = '#6E7C87'


def _card(x, y, w, h, col, fill='#FFFFFF'):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" '
            f'stroke="{col}" stroke-width="1.3"/>')


def _grads(prefix, stops):
    out = ['<defs>']
    for gid, ss in stops:
        out.append(f'<linearGradient id="{prefix}-{gid}" x1="0" y1="0" x2="0" y2="1">')
        for off, col in ss:
            out.append(f'<stop offset="{off}" stop-color="{col}"/>')
        out.append('</linearGradient>')
    out.append('</defs>')
    return ''.join(out)


# ---------- 5.1 制造的门类与升级 ----------
def _icon(kind, cx, cy, col):
    """以实物为参照的小图标，中心 (cx,cy)，约 64×44。"""
    o = []
    if kind == 'chip':  # 芯片：方形封装 + 四边引脚 + 中心标记
        o.append(f'<rect x="{cx - 20}" y="{cy - 20}" width="40" height="40" rx="4" fill="#2E3A42" stroke="{col}" stroke-width="1.6"/>')
        o.append(f'<rect x="{cx - 10}" y="{cy - 10}" width="20" height="20" rx="2" fill="none" stroke="#8FD0DC" stroke-width="1.6"/>')
        for k in range(-1, 2):
            o.append(f'<path d="M {cx + k * 13} {cy - 20} v -8 M {cx + k * 13} {cy + 20} v 8 '
                     f'M {cx - 20} {cy + k * 13} h -8 M {cx + 20} {cy + k * 13} h 8" stroke="{STEEL_D}" stroke-width="2.6"/>')
    elif kind == 'car':  # 轿车侧影：车顶、车窗、双轮
        o.append(f'<path d="M {cx - 34} {cy + 12} q 2 -12 16 -14 l 10 -12 q 3 -4 10 -4 h 14 q 7 0 11 5 l 8 9 '
                 f'q 14 2 15 10 q 1 6 -6 6 Z" fill="#BFD9F0" stroke="{col}" stroke-width="1.8"/>')
        o.append(f'<path d="M {cx - 6} {cy - 15} h 20 l 7 11 h -32 Z" fill="#EAF4FB" stroke="{col}"/>')
        for dx in (-20, 20):
            o.append(f'<circle cx="{cx + dx}" cy="{cy + 13}" r="8" fill="#2E3A42"/><circle cx="{cx + dx}" cy="{cy + 13}" r="3.4" fill="#D7DEE4"/>')
    elif kind == 'ship':  # 船：船体、上层建筑、集装箱、水线
        o.append(f'<path d="M {cx - 36} {cy + 2} h 72 l -10 16 h -50 Z" fill="#7A4A3A" stroke="{col}" stroke-width="1.6"/>')
        for i, c in enumerate(('#C4667E', '#2A8FB8', '#2C8355')):
            o.append(f'<rect x="{cx - 30 + i * 17}" y="{cy - 12}" width="15" height="13" fill="{c}" opacity=".85"/>')
        o.append(f'<rect x="{cx + 22}" y="{cy - 20}" width="12" height="21" fill="#EAF0F4" stroke="{STEEL_D}"/>')
        o.append(f'<path d="M {cx - 40} {cy + 24} q 12 -6 24 0 q 12 6 24 0 q 12 -6 24 0" fill="none" stroke="{BLUE}" stroke-width="2.2"/>')
    elif kind == 'gear':  # 齿轮
        pts = []
        for k in range(16):
            a = k * math.pi / 8
            r = 26 if k % 2 == 0 else 20
            pts.append(f'{cx + r * math.cos(a):.0f},{cy + r * math.sin(a):.0f}')
        o.append(f'<polygon points="{" ".join(pts)}" fill="#C9D4DC" stroke="{STEEL_D}" stroke-width="1.8"/>')
        o.append(f'<circle cx="{cx}" cy="{cy}" r="9" fill="#FFF" stroke="{STEEL_D}" stroke-width="2"/>')
    elif kind == 'flask':  # 锥形瓶 + 液面气泡
        o.append(f'<path d="M {cx - 7} {cy - 24} h 14 v 14 l 16 26 q 3 6 -5 6 h -36 q -8 0 -5 -6 l 16 -26 Z" '
                 f'fill="#EAF4FB" stroke="{col}" stroke-width="1.8"/>')
        o.append(f'<path d="M {cx - 15} {cy + 6} h 30 l 8 14 q 2 4 -4 4 h -38 q -6 0 -4 -4 Z" fill="#8FD0DC" opacity=".8"/>')
        for dx, dy, r in ((-6, 12, 3), (5, 16, 2.4), (0, 2, 2)):
            o.append(f'<circle cx="{cx + dx}" cy="{cy + dy}" r="{r}" fill="#FFF" opacity=".85"/>')
    elif kind == 'food':  # 面包 + 麦穗
        o.append(f'<path d="M {cx - 30} {cy + 16} q -4 -26 30 -26 q 34 0 30 26 q -30 8 -60 0 Z" fill="#E3B26B" stroke="#B97F45" stroke-width="1.8"/>')
        for dx in (-16, 0, 16):
            o.append(f'<path d="M {cx + dx - 6} {cy - 4} q 6 -6 12 0" fill="none" stroke="#B97F45" stroke-width="2"/>')
    elif kind == 'shirt':  # T 恤
        o.append(f'<path d="M {cx - 12} {cy - 22} q 12 8 24 0 l 18 12 l -10 12 l -6 -4 v 24 h -28 v -24 l -6 4 l -10 -12 Z" '
                 f'fill="#CDE8DA" stroke="{col}" stroke-width="1.8"/>')
    elif kind == 'pill':  # 胶囊 + 药片
        o.append(f'<g transform="rotate(-32 {cx} {cy})"><rect x="{cx - 26}" y="{cy - 10}" width="52" height="20" rx="10" '
                 f'fill="#F2B8C6" stroke="{col}" stroke-width="1.6"/><path d="M {cx} {cy - 10} h 16 a 10 10 0 0 1 0 20 h -16 Z" fill="#E88CA0"/></g>')
        o.append(f'<circle cx="{cx + 24}" cy="{cy + 16}" r="9" fill="#FFF" stroke="{STEEL_D}" stroke-width="1.6"/>'
                 f'<path d="M {cx + 17} {cy + 16} h 14" stroke="{STEEL_D}" stroke-width="1.6"/>')
    return ''.join(o)


def fig_makecat(w=1000, h=400):
    b = [defs(TEAL, BLUE, AMBER, GREEN, PURPLE, RED, GRAY)]
    b.append(txt(500, 34, '制造：把原材料转化为所需产品的工程技术', fs=16, fill=INK, weight=700))
    cats = [('电子', '芯片、手机', 'chip'), ('汽车', '整车、零部件', 'car'),
            ('船舶', '船体、配套', 'ship'), ('机械', '机床、农机', 'gear'),
            ('化学', '化肥、药品', 'flask'), ('食品', '粮油、饮料', 'food'),
            ('纺织', '纱线、成衣', 'shirt'), ('医药', '制剂、器械', 'pill')]
    for i, (name, ex, kind) in enumerate(cats):
        x = 40 + (i % 4) * 236
        y = 52 + (i // 4) * 86
        b.append(_card(x, y, 212, 76, TEAL, '#FCFEFD'))
        b.append(_icon(kind, x + 44, y + 38, TEAL))
        b.append(txt(x + 88, y + 34, name + '制造', fs=15, fill=TEAL, weight=700, anchor='start'))
        b.append(txt(x + 88, y + 58, '如 ' + ex, fs=13, fill=MUT, anchor='start'))
    b.append(txt(500, 252, '共同流程：设计 → 选材 → 加工 → 检验', fs=14, fill=MUT, weight=600))
    b.append(box(40, 268, 920, 112, '', color=AMBER, fill='#FFFCF5'))
    b.append(txt(72, 298, '从制造大国到制造强国', fs=15.5, fill=AMBER, weight=700, anchor='start'))
    for x0, x1, lab, col in ((72, 300, '规模大 · 门类全', GRAY), (330, 580, '关键技术自主可控', AMBER),
                             (610, 880, '智能化 · 绿色化', GREEN)):
        b.append(arrow(x0, 336, x1, 336, color=col, w=3))
        b.append(txt((x0 + x1) / 2, 324, lab, fs=13.5, fill=col if col != GRAY else MUT, weight=600))
    b.append(txt(500, 366, '手撕钢 0.015 mm · 9000 t 一体化压铸 · 增材制造', fs=13.5, fill='#8A6A2E'))
    return svg(w, h, ''.join(b))


# ---------- 5.2 金属制品的制造 ----------
def fig_metal(w=1000, h=492):
    b = [defs(AMBER, BLUE, RED, GREEN, PURPLE, TEAL, GRAY, '#FFFFFF'),
         _grads('m', [('steel', [('0%', '#D7DEE4'), ('55%', '#A9B7C2'), ('100%', '#7E8F9C')]),
                      ('hot', [('0%', '#F6C453'), ('60%', '#E07B39'), ('100%', '#B84A24')])])]
    b.append(txt(20, 34, '成型：固态金属受压永久变形', fs=16, fill=INK, weight=700, anchor='start'))
    items = [('轧制', '钢板、钢轨'), ('挤压', '铝合金型材'), ('拉拔', '铜丝、钢丝'),
             ('锻造', '曲轴、马蹄铁'), ('冲压', '车身覆盖件')]
    for i, (name, ex) in enumerate(items):
        x = 20 + (i % 3) * 166
        y = 48 + (i // 3) * 128
        b.append(_card(x, y, 152, 116, AMBER))
        b.append(txt(x + 76, y + 24, name, fs=15, fill=AMBER, weight=700))
        cx, cy = x + 76, y + 62
        if i == 0:  # 轧制：上下轧辊夹压，板坯由厚变薄
            b.append(f'<path d="M {x + 14} {cy - 4} h 34 l 66 0" stroke="url(#m-steel)" stroke-width="16"/>')
            b.append(f'<path d="M {x + 48} {cy} h 90" stroke="url(#m-steel)" stroke-width="6"/>')
            for dy in (-22, 22):
                b.append(f'<circle cx="{cx - 6}" cy="{cy + dy}" r="17" fill="url(#m-steel)" stroke="{STEEL_D}" stroke-width="1.6"/>')
                b.append(f'<circle cx="{cx - 6}" cy="{cy + dy}" r="4" fill="{STEEL_D}"/>')
            b.append(arrow(x + 118, cy - 16, x + 136, cy - 16, color=AMBER, w=2.2))
        elif i == 1:  # 挤压：冲头推坯料穿过模具孔，成型材截面
            b.append(f'<rect x="{x + 14}" y="{cy - 18}" width="46" height="36" rx="4" fill="url(#m-hot)" stroke="#9E3B1E"/>')
            b.append(arrow(x + 20, cy, x + 52, cy, color='#FFFFFF', w=3))
            b.append(f'<path d="M {x + 62} {cy - 26} h 14 v 16 h -6 v 20 h 6 v 16 h -14 Z" fill="{STEEL_D}"/>')
            b.append(f'<path d="M {x + 76} {cy - 6} h 58 M {x + 76} {cy + 6} h 58 M {x + 122} {cy - 6} v 12" '
                     f'stroke="{BLUE}" stroke-width="5" fill="none"/>')
        elif i == 2:  # 拉拔：粗丝穿过拉丝模孔变细
            b.append(f'<path d="M {x + 12} {cy} h 44" stroke="#C97B3D" stroke-width="11" stroke-linecap="round"/>')
            b.append(f'<path d="M {x + 58} {cy - 24} h 16 l -6 18 h -4 l -6 -18 Z M {x + 58} {cy + 24} h 16 l -6 -18 h -4 l -6 18 Z" fill="{STEEL_D}"/>')
            b.append(f'<path d="M {x + 72} {cy} h 62" stroke="#C97B3D" stroke-width="3.4" stroke-linecap="round"/>')
            b.append(arrow(x + 112, cy - 18, x + 134, cy - 18, color=AMBER, w=2.2))
        elif i == 3:  # 锻造：锻锤 + 砧座 + 红热坯料
            b.append(f'<rect x="{cx - 26}" y="{cy - 34}" width="52" height="26" rx="4" fill="url(#m-steel)" stroke="{STEEL_D}"/>')
            b.append(f'<rect x="{cx - 7}" y="{cy - 44}" width="14" height="12" fill="{STEEL_D}"/>')
            b.append(arrow(cx + 42, cy - 34, cx + 42, cy - 12, color=RED, w=2.6))
            b.append(f'<rect x="{cx - 30}" y="{cy - 2}" width="60" height="13" rx="5" fill="url(#m-hot)" stroke="#9E3B1E"/>')
            b.append(f'<path d="M {cx - 20} {cy + 11} h 40 l 8 12 h -56 Z" fill="{STEEL_D}"/>')
            for dx in (-36, 36):
                b.append(f'<path d="M {cx + dx} {cy + 2} l {dx // 3} -8" stroke="#F2A93B" stroke-width="2.4" stroke-linecap="round"/>')
        else:  # 冲压：凸模压入凹模，板料成形
            b.append(f'<path d="M {cx - 18} {cy - 40} h 36 v 22 l -8 14 h -20 l -8 -14 Z" fill="url(#m-steel)" stroke="{STEEL_D}" stroke-width="1.6"/>')
            b.append(arrow(cx + 44, cy - 38, cx + 44, cy - 16, color=RED, w=2.6))
            b.append(f'<path d="M {x + 16} {cy + 8} h 34 l 10 16 h 32 l 10 -16 h 34" fill="none" stroke="{BLUE}" stroke-width="5"/>')
            b.append(f'<path d="M {x + 14} {cy + 30} h 40 v -14 h 8 l 8 14 h 12 l 8 -14 h 8 v 14 h 40 v 10 h -124 Z" fill="{STEEL_D}"/>')
        b.append(txt(cx, y + 106, ex, fs=13, fill=MUT))

    # 铸造四步（右侧下半）
    b.append(txt(540, 34, '铸造：液态金属充型凝固', fs=16, fill=INK, weight=700, anchor='start'))
    steps = [('熔化', '铁水、铝液'), ('浇注', '注入砂型'), ('凝固', '冷却成形'), ('脱模', '得到铸件')]
    for i, (t, d) in enumerate(steps):
        x = 540 + (i % 2) * 226
        y = 48 + (i // 2) * 128
        b.append(_card(x, y, 210, 116, RED, '#FFFDFB'))
        cx, cy = x + 62, y + 58
        if i == 0:  # 熔炉 + 火焰
            b.append(f'<path d="M {cx - 30} {cy - 6} h 60 l -8 34 h -44 Z" fill="#5A4630"/>')
            b.append(f'<ellipse cx="{cx}" cy="{cy - 6}" rx="30" ry="7" fill="url(#m-hot)"/>')
            for dx in (-16, 0, 16):
                b.append(f'<path d="M {cx + dx} {cy - 12} q -7 -14 0 -24 q 7 10 0 24" fill="#F2A93B" opacity=".9"/>')
        elif i == 1:  # 浇包倾倒金属液入砂型浇口
            b.append(f'<path d="M {cx - 42} {cy - 30} l 34 10 l -8 24 l -30 -8 Z" fill="{STEEL_D}"/>')
            b.append(f'<path d="M {cx - 8} {cy - 14} q 4 20 2 34" stroke="#E07B39" stroke-width="5" fill="none" stroke-linecap="round"/>')
            b.append(f'<path d="M {cx - 26} {cy + 20} h 64 v 18 h -64 Z" fill="#D8CDB6" stroke="#8C7A5B"/>')
            b.append(f'<path d="M {cx - 4} {cy + 20} h 14 l -3 10 h -8 Z" fill="#E07B39"/>')
        elif i == 2:  # 砂型内铸件冷却
            b.append(f'<rect x="{cx - 38}" y="{cy - 24}" width="76" height="52" rx="4" fill="#D8CDB6" stroke="#8C7A5B" stroke-width="1.6"/>')
            b.append(f'<path d="M {cx - 22} {cy + 14} v -22 h 16 v 12 h 28 v 10 Z" fill="url(#m-hot)" stroke="#9E3B1E"/>')
            for dx in (-24, 0, 24):
                b.append(f'<path d="M {cx + dx} {cy - 32} q -6 -8 0 -15" fill="none" stroke="{BLUE}" stroke-width="2.2" opacity=".7"/>')
        else:  # 脱模：铸件（齿轮毛坯）+ 破碎砂型
            pts = []
            for k in range(16):
                a = k * math.pi / 8
                r = 27 if k % 2 == 0 else 21
                pts.append(f'{cx + r * math.cos(a):.0f},{cy - 4 + r * math.sin(a):.0f}')
            b.append(f'<polygon points="{" ".join(pts)}" fill="url(#m-steel)" stroke="{STEEL_D}" stroke-width="1.8"/>')
            b.append(f'<circle cx="{cx}" cy="{cy - 4}" r="8" fill="#FFF" stroke="{STEEL_D}" stroke-width="2"/>')
            for dx in (-34, -14, 16, 34):
                b.append(f'<path d="M {cx + dx} {cy + 30} l 8 -8 l 8 8 Z" fill="#D8CDB6" stroke="#8C7A5B"/>')
        b.append(txt(x + 140, y + 52, t, fs=16, fill=RED, weight=700))
        b.append(txt(x + 140, y + 78, d, fs=13, fill=MUT))
        if i in (0, 2):
            b.append(arrow(x + 212, y + 58, x + 224, y + 58, color=GRAY, w=2.4))
    b.append(arrow(872, 166, 872, 174, color=GRAY, w=2.4))
    b.append(box(20, 332, 960, 132, '', color=TEAL, fill='#F7FBFC'))
    b.append(txt(500, 362, '成型 vs 铸造', fs=15.5, fill=TEAL, weight=700))
    b.append(txt(500, 392, '成型靠压力变形 · 适合型材、板材、锻件', fs=13.5, fill='#3A5563'))
    b.append(txt(500, 420, '铸造靠液态充型 · 适合形状复杂的构件', fs=13.5, fill='#3A5563'))
    b.append(txt(500, 448, '一体化压铸把几十个零件合成一件', fs=13.5, fill='#8A6A2E'))
    return svg(w, h, ''.join(b))


# ---------- 5.2 塑料品的制造 ----------
def fig_plastic(w=1000, h=486):
    b = [defs(BLUE, RED, GREEN, AMBER, PURPLE, GRAY),
         _grads('p', [('melt', [('0%', '#F6C453'), ('100%', '#E07B39')]),
                      ('steel', [('0%', '#D7DEE4'), ('55%', '#A9B7C2'), ('100%', '#7E8F9C')])])]
    b.append(txt(20, 34, '两类塑料：分子结构不同', fs=16, fill=INK, weight=700, anchor='start'))
    # 热塑性：线型长链，受热链间滑动
    b.append(box(20, 48, 300, 176, '', color=BLUE, fill='#FBFDFF'))
    b.append(txt(170, 76, '热塑性塑料', fs=16, fill=BLUE, weight=700))
    for r in range(3):
        y = 102 + r * 22
        pts = ' '.join(f'{52 + k * 30},{y + (8 if k % 2 else -8)}' for k in range(9))
        b.append(f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="3" stroke-linejoin="round"/>')
        for k in range(9):
            b.append(f'<circle cx="{52 + k * 30}" cy="{y + (8 if k % 2 else -8)}" r="4.4" fill="#BFD9F0" stroke="{BLUE}"/>')
    b.append(txt(170, 182, '线型长链 · 加热软化', fs=13.5, fill='#3A5563'))
    b.append(txt(170, 206, '可反复重塑 · PE、PP、PVC', fs=13.5, fill=MUT))
    # 热固性：交联网络
    b.append(box(20, 240, 300, 176, '', color=RED, fill='#FFFCFB'))
    b.append(txt(170, 268, '热固性塑料', fs=16, fill=RED, weight=700))
    nodes = [(70 + i * 50, 300 + j * 30) for j in range(3) for i in range(5)]
    for (x1, y1) in nodes:
        for (x2, y2) in nodes:
            if (x2 - x1, y2 - y1) in ((50, 0), (0, 30), (50, 30)):
                b.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{RED}" stroke-width="2.2" opacity=".65"/>')
    for x1, y1 in nodes:
        b.append(f'<circle cx="{x1}" cy="{y1}" r="5" fill="#F6D9C8" stroke="{RED}" stroke-width="1.4"/>')
    b.append(txt(170, 392, '交联网络 · 受热硬化', fs=13.5, fill='#3A5563'))
    b.append(txt(170, 416, '不能重塑 · 酚醛、环氧树脂', fs=13.5, fill=MUT))

    b.append(txt(660, 34, '四种成型方法', fs=16, fill=INK, weight=700))
    methods = [('模压成型', '粉料入模 · 加热加压', AMBER),
               ('挤出成型', '螺杆挤出 · 管材型材', GREEN),
               ('注射成型', '熔料注入模腔 · 冷却定型', BLUE),
               ('浇铸成型', '液态料入模 · 硬化成形', PURPLE)]
    for i, (name, note, col) in enumerate(methods):
        x = 348 + (i % 2) * 318
        y = 48 + (i // 2) * 196
        b.append(_card(x, y, 302, 180, col))
        b.append(txt(x + 20, y + 30, name, fs=15.5, fill=col, weight=700, anchor='start'))
        cx, cy = x + 151, y + 92
        if i == 0:  # 模压：上模下压粉料
            b.append(f'<rect x="{cx - 62}" y="{cy - 44}" width="124" height="26" rx="4" fill="{STEEL_D}"/>')
            b.append(arrow(cx + 86, cy - 42, cx + 86, cy - 18, color=RED, w=2.6))
            b.append(f'<rect x="{cx - 56}" y="{cy - 14}" width="112" height="16" fill="url(#p-melt)"/>')
            b.append(f'<path d="M {cx - 72} {cy + 2} h 144 v 26 h -144 Z" fill="#D8CDB6" stroke="#8C7A5B" stroke-width="1.6"/>')
            b.append(f'<path d="M {cx - 56} {cy + 2} h 112 v 12 h -112 Z" fill="#C9A24A"/>')
        elif i == 1:  # 挤出：料斗—螺杆机筒—口模—管材
            b.append(f'<path d="M {x + 36} {cy - 46} h 44 l -10 26 h -24 Z" fill="#D8CDB6" stroke="#8C7A5B"/>')
            b.append(f'<rect x="{x + 28}" y="{cy - 18}" width="150" height="38" rx="8" fill="url(#p-steel)" stroke="{STEEL_D}" stroke-width="1.6"/>')
            for k in range(6):  # 螺杆螺纹
                sx = x + 44 + k * 22
                b.append(f'<path d="M {sx} {cy + 14} l 12 -30" stroke="{STEEL_D}" stroke-width="3.4"/>')
            b.append(f'<path d="M {x + 178} {cy - 14} h 22 l 8 15 l -8 15 h -22 Z" fill="{STEEL_D}"/>')
            b.append(f'<path d="M {x + 208} {cy - 7} h 74 M {x + 208} {cy + 9} h 74" stroke="{GREEN}" stroke-width="6"/>')
            b.append(f'<ellipse cx="{x + 284}" cy="{cy + 1}" rx="6" ry="11" fill="#CDE8DA" stroke="{GREEN}" stroke-width="2"/>')
        elif i == 2:  # 注射：注射机喷嘴—模具—成型件
            b.append(f'<rect x="{x + 24}" y="{cy - 26}" width="92" height="52" rx="8" fill="url(#p-steel)" stroke="{STEEL_D}" stroke-width="1.6"/>')
            for k in range(4):
                sx = x + 38 + k * 20
                b.append(f'<path d="M {sx} {cy + 18} l 10 -36" stroke="{STEEL_D}" stroke-width="3.2"/>')
            b.append(f'<path d="M {x + 116} {cy - 8} l 26 8 l -26 8 Z" fill="{STEEL_D}"/>')
            b.append(f'<rect x="{x + 144}" y="{cy - 42}" width="52" height="84" rx="4" fill="#DCEBF7" stroke="{BLUE}" stroke-width="1.8"/>')
            b.append(f'<rect x="{x + 196}" y="{cy - 42}" width="52" height="84" rx="4" fill="#EDF3F8" stroke="{BLUE}" stroke-width="1.8"/>')
            b.append(f'<path d="M {x + 158} {cy - 24} h 76 v 48 h -76 Z" fill="url(#p-melt)" opacity=".9"/>')
        else:  # 浇铸：浇壶倒入敞口模具
            b.append(f'<path d="M {cx - 66} {cy - 46} l 44 8 l -10 28 l -38 -6 Z" fill="{PURPLE}" opacity=".85"/>')
            b.append(f'<path d="M {cx - 18} {cy - 22} q 6 24 2 40" stroke="{PURPLE}" stroke-width="5" fill="none" stroke-linecap="round"/>')
            b.append(f'<path d="M {cx - 52} {cy + 18} h 118 l -12 30 h -94 Z" fill="#EDE7F8" stroke="{PURPLE}" stroke-width="1.8"/>')
            b.append(f'<path d="M {cx - 44} {cy + 26} h 102 l -6 14 h -90 Z" fill="#C9BEE6"/>')
        b.append(txt(cx, y + 160, note, fs=13.5, fill=MUT))
    b.append(txt(500, 462, '热固性多用模压、浇铸；热塑性多用挤出、注射', fs=14, fill=MUT, weight=600))
    return svg(w, h, ''.join(b))


# ---------- 5.2 陶瓷器的制造 ----------
def _vessel(cx, base, fill, stroke, glaze=None, crack=False):
    """同一梅瓶器型：小口、短颈、丰肩、收腹、圈足。"""
    d = (f'M {cx - 13} {base - 92} h 26 q 2 10 8 16 q 26 10 30 34 q 3 24 -12 36 '
         f'l -2 8 h -50 l -2 -8 q -15 -12 -12 -36 q 4 -24 30 -34 q 6 -6 8 -16 Z')
    o = [f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="1.8"/>',
         f'<ellipse cx="{cx}" cy="{base - 92}" rx="13" ry="3.6" fill="#FFF" stroke="{stroke}"/>']
    if glaze:
        o.append(f'<path d="M {cx - 40} {base - 52} q 40 14 80 0 q 2 20 -8 32 q -32 10 -64 0 q -10 -12 -8 -32 Z" '
                 f'fill="{glaze}" opacity=".75"/>')
        o.append(f'<path d="M {cx - 24} {base - 66} q -6 26 2 44" fill="none" stroke="#FFF" stroke-width="4" opacity=".65" stroke-linecap="round"/>')
    if crack:
        o.append(f'<path d="M {cx - 6} {base - 78} l 8 16 l -10 14 l 8 16" fill="none" stroke="{stroke}" stroke-width="1.4" opacity=".7"/>')
    return ''.join(o)


def fig_ceramic(w=1000, h=468):
    b = [defs(AMBER, RED, BLUE, GREEN, GRAY),
         _grads('c', [('kiln', [('0%', '#F6C453'), ('100%', '#C94F2E')])])]
    steps = [('揉泥', '排出气泡', ''), ('制坯', '拉坯成型', ''), ('干燥', '自然晾干', ''),
             ('素烧', '坯体变牢固', '800~900 ℃'), ('施釉', '浸淋刷荡喷', ''),
             ('烧制', '釉熔于表面', '瓷 >1200 ℃')]
    for i, (name, note, temp) in enumerate(steps):
        x = 24 + i * 160
        y = 36
        b.append(_card(x, y, 146, 216, AMBER))
        b.append(f'<circle cx="{x + 24}" cy="{y + 24}" r="13" fill="#FCF3E4" stroke="{AMBER}" stroke-width="1.4"/>')
        b.append(txt(x + 24, y + 29, str(i + 1), fs=13, fill=AMBER, weight=700))
        b.append(txt(x + 46, y + 30, name, fs=16, fill=AMBER, weight=700, anchor='start'))
        cx, base = x + 73, y + 152
        if i == 0:  # 泥团 + 双手挤压示意（压痕）
            b.append(f'<ellipse cx="{cx}" cy="{base - 34}" rx="42" ry="34" fill="#B99A7A" stroke="#8C6B45" stroke-width="1.8"/>')
            for dx in (-20, 0, 20):
                b.append(f'<path d="M {cx + dx - 8} {base - 52} q 8 10 16 0" fill="none" stroke="#8C6B45" stroke-width="2"/>')
            b.append(arrow(cx - 52, base - 70, cx - 34, base - 54, color=AMBER, w=2.4))
            b.append(arrow(cx + 52, base - 70, cx + 34, base - 54, color=AMBER, w=2.4))
        elif i == 1:  # 拉坯机转盘
            b.append(_vessel(cx, base - 8, '#C8A87E', '#8C6B45'))
            b.append(f'<ellipse cx="{cx}" cy="{base - 4}" rx="48" ry="9" fill="{STEEL}" stroke="{STEEL_D}" stroke-width="1.6"/>')
            b.append(f'<path d="M {cx - 30} {base + 14} q 30 10 60 0" fill="none" stroke="{STEEL_D}" stroke-width="2.4"/>')
        elif i == 2:  # 干燥：水汽逸出、坯色变浅
            b.append(_vessel(cx, base, '#E4D3B2', '#A98F63'))
            for dx in (-30, 0, 30):
                b.append(f'<path d="M {cx + dx} {base - 104} q -7 -10 0 -19 q 7 -9 0 -18" fill="none" stroke="{BLUE}" stroke-width="2.2" opacity=".7"/>')
        elif i == 3:  # 素烧：窑火
            b.append(f'<path d="M {cx - 52} {base + 6} v -62 q 0 -34 52 -34 q 52 0 52 34 v 62 Z" fill="#F3E2D2" stroke="#B98A63" stroke-width="1.8"/>')
            b.append(_vessel(cx, base, '#D9B98C', '#8C6B45'))
            for dx in (-34, 34):
                b.append(f'<path d="M {cx + dx} {base + 2} q -8 -16 0 -28 q 8 12 0 28" fill="url(#c-kiln)"/>')
        elif i == 4:  # 施釉：釉浆淋下
            b.append(_vessel(cx, base, '#E9EFE4', '#7A9A6B', glaze='#9CC4A4'))
            for dx in (-22, 0, 22):
                b.append(f'<path d="M {cx + dx} {base - 128} v 22" stroke="{GREEN}" stroke-width="3" stroke-linecap="round"/>')
                b.append(f'<circle cx="{cx + dx}" cy="{base - 100}" r="3.6" fill="{GREEN}"/>')
        else:  # 烧制：高温窑 + 成瓷光泽
            b.append(f'<path d="M {cx - 52} {base + 6} v -62 q 0 -34 52 -34 q 52 0 52 34 v 62 Z" fill="#F6D9C8" stroke="{RED}" stroke-width="1.8"/>')
            b.append(_vessel(cx, base, '#F4EFE2', '#8C7A5B', glaze='#7FB3C8'))
            for dx in (-36, 0, 36):
                b.append(f'<path d="M {cx + dx} {base + 4} q -9 -18 0 -32 q 9 14 0 32" fill="url(#c-kiln)"/>')
        b.append(txt(cx, y + 182, note, fs=13.5, fill=MUT))
        if temp:
            b.append(txt(cx, y + 204, temp, fs=13.5, fill=RED, weight=700))
        if i < 5:
            b.append(arrow(x + 148, y + 100, x + 158, y + 100, color=GRAY, w=2.2))
    # 陶 vs 瓷：胎体剖面（多孔粗糙 vs 致密玻化 + 釉层）
    b.append(box(24, 272, 952, 128, '', color=RED, fill='#FFFCFB'))
    b.append(txt(500, 300, '陶器与瓷器：原料与温度决定成品', fs=15.5, fill=RED, weight=700))
    for cx, name, note, porous in ((250, '陶 · 约 900 ℃', '陶土含铁多 · 胎体多孔', True),
                                   (750, '瓷 · 1200 ℃以上', '瓷土含铝高 · 胎体致密', False)):
        b.append(f'<rect x="{cx - 110}" y="318" width="120" height="52" rx="6" fill="{"#C8A87E" if porous else "#EFE8D8"}" '
                 f'stroke="#8C6B45" stroke-width="1.6"/>')
        if porous:
            for dx, dy in ((-84, 332), (-52, 352), (-24, 330), (-66, 362), (-36, 344)):
                b.append(f'<circle cx="{cx + dx}" cy="{dy}" r="4" fill="#8C6B45" opacity=".55"/>')
        else:
            b.append(f'<rect x="{cx - 110}" y="318" width="120" height="12" rx="6" fill="#7FB3C8"/>')
            b.append(txt(cx - 50, 312, '釉层', fs=13, fill='#2A6BA8', weight=600))
        b.append(txt(cx + 78, 340, name, fs=15, fill=RED if porous else BLUE, weight=700, anchor='start'))
        b.append(txt(cx + 78, 364, note, fs=13, fill=MUT, anchor='start'))
    b.append(txt(500, 436, '发展：陶器 → 瓷器；青瓷 → 白瓷 → 彩瓷', fs=14, fill=MUT, weight=600))
    return svg(w, h, ''.join(b))
