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
    return (f'<rect x="{x + 2}" y="{y + 5}" width="{w - 4}" height="{h - 2}" rx="12" '
            f'fill="#22323B" opacity=".07"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" '
            f'stroke="{col}" stroke-width="1.3"/>'
            f'<path d="M {x + 12} {y + 1.6} h {w - 24}" stroke="#FFFFFF" stroke-width="1.6" '
            f'opacity=".65" stroke-linecap="round"/>')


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
    o = [f'<ellipse cx="{cx + 2}" cy="{cy + 27}" rx="34" ry="5.5" fill="#22323B" opacity=".11"/>']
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
    b = [defs(TEAL, BLUE, AMBER, GREEN, PURPLE, RED, GRAY),
         '<style>'
         '.mk-card{animation:mk-card 4.8s cubic-bezier(.45,.05,.2,1) infinite}'
         '.mk-flow{animation:mk-flow 2.1s cubic-bezier(.22,1,.36,1) infinite}'
         '@keyframes mk-card{0%,14%,100%{transform:translateY(0)}30%,52%{transform:translateY(-3px)}68%{transform:translateY(0)}}'
         '@keyframes mk-flow{0%,100%{opacity:.4;transform:translateX(-2px)}36%,64%{opacity:1;transform:translateX(3px)}86%{opacity:.6}}'
         '@media (prefers-reduced-motion:reduce){[class*="mk-"]{animation:none!important}}'
         '</style>']
    b.append(txt(500, 34, '制造：把原材料转化为所需产品的工程技术', fs=16, fill=INK, weight=700))
    cats = [('电子', '芯片、手机', 'chip'), ('汽车', '整车、零部件', 'car'),
            ('船舶', '船体、配套', 'ship'), ('机械', '机床、农机', 'gear'),
            ('化学', '化肥、药品', 'flask'), ('食品', '粮油、饮料', 'food'),
            ('纺织', '纱线、成衣', 'shirt'), ('医药', '制剂、器械', 'pill')]
    for i, (name, ex, kind) in enumerate(cats):
        x = 40 + (i % 4) * 236
        y = 52 + (i // 4) * 86
        b.append(f'<g class="mk-card" style="animation-delay:{i * .42}s">'
                 + _card(x, y, 212, 76, TEAL, '#FCFEFD')
                 + _icon(kind, x + 44, y + 38, TEAL)
                 + txt(x + 88, y + 34, name + '制造', fs=15, fill=TEAL, weight=700, anchor='start')
                 + txt(x + 88, y + 58, '如 ' + ex, fs=13, fill=MUT, anchor='start') + '</g>')
    b.append(txt(500, 252, '共同流程：设计 → 选材 → 加工 → 检验', fs=14, fill=MUT, weight=600))
    b.append(box(40, 268, 920, 112, '', color=AMBER, fill='#FFFCF5'))
    b.append(txt(72, 298, '从制造大国到制造强国', fs=15.5, fill=AMBER, weight=700, anchor='start'))
    for x0, x1, lab, col in ((72, 300, '规模大 · 门类全', GRAY), (330, 580, '关键技术自主可控', AMBER),
                             (610, 880, '智能化 · 绿色化', GREEN)):
        b.append(f'<g class="mk-flow" style="animation-delay:{x0 / 420:.2f}s">'
                 + arrow(x0, 336, x1, 336, color=col, w=3) + '</g>')
        b.append(txt((x0 + x1) / 2, 324, lab, fs=13.5, fill=col if col != GRAY else MUT, weight=600))
    b.append(txt(500, 366, '手撕钢 0.015 mm · 9000 t 一体化压铸 · 增材制造', fs=13.5, fill='#8A6A2E'))
    return svg(w, h, ''.join(b))


# ---------- 5.2 金属制品的制造 ----------
def fig_metal(w=1000, h=492):
    b = [defs(AMBER, BLUE, RED, GREEN, PURPLE, TEAL, GRAY, '#FFFFFF'),
         _grads('m', [('steel', [('0%', '#D7DEE4'), ('55%', '#A9B7C2'), ('100%', '#7E8F9C')]),
                      ('hot', [('0%', '#F6C453'), ('60%', '#E07B39'), ('100%', '#B84A24')])]),
         '<style>'
         '.mt-roll{transform-box:fill-box;transform-origin:center;animation:mt-spin 2.6s linear infinite}'
         '.mt-roll-r{transform-box:fill-box;transform-origin:center;animation:mt-spin-r 2.6s linear infinite}'
         '.mt-feed{animation:mt-feed 3s cubic-bezier(.45,.05,.2,1) infinite}'
         '.mt-hammer{animation:mt-hammer 1.7s cubic-bezier(.45,.05,.2,1) infinite}'
         '.mt-spark{filter:drop-shadow(0 0 3px rgba(242,169,59,.95));animation:mt-spark 1.7s cubic-bezier(.22,1,.36,1) infinite}'
         '.mt-punch{animation:mt-hammer 2.2s cubic-bezier(.45,.05,.2,1) infinite}'
         '.mt-hl{opacity:0;transform-box:fill-box;transform-origin:center;filter:drop-shadow(0 3px 8px rgba(178,58,44,.35));animation:mt-hl 8s cubic-bezier(.22,1,.36,1) infinite}'
         '.mt-lab{transform-box:fill-box;transform-origin:center;animation:mt-lab 8s cubic-bezier(.22,1,.36,1) infinite}'
         '.mt-flame{transform-box:fill-box;transform-origin:50% 100%;filter:drop-shadow(0 0 4px rgba(242,169,59,.8));animation:mt-flame .8s cubic-bezier(.45,.05,.2,1) infinite alternate}'
         '.mt-pour{stroke-dasharray:7 6;filter:drop-shadow(0 0 3px rgba(224,123,57,.9));animation:mt-pour .75s linear infinite}'
         '.mt-drop{filter:drop-shadow(0 0 3px rgba(224,123,57,.9));animation:mt-drop 1s cubic-bezier(.5,0,.8,.4) infinite}'
         '.mt-steam{animation:mt-steam 2.7s cubic-bezier(.45,.05,.2,1) infinite}'
         '.mt-pop{transform-box:fill-box;transform-origin:center;filter:drop-shadow(0 3px 5px rgba(34,50,59,.3));animation:mt-pop 8s cubic-bezier(.34,1.4,.5,1) infinite}'
         '.mt-flow{animation:mt-flow 1.7s cubic-bezier(.22,1,.36,1) infinite}'
         '@keyframes mt-spin{to{transform:rotate(360deg)}}'
         '@keyframes mt-spin-r{to{transform:rotate(-360deg)}}'
         '@keyframes mt-feed{0%,16%{transform:translateX(-4px)}52%,74%{transform:translateX(6px)}100%{transform:translateX(-4px)}}'
         '@keyframes mt-hammer{0%,30%{transform:translateY(-8px)}44%{transform:translateY(5.6px)}52%,64%{transform:translateY(5px)}88%,100%{transform:translateY(-8px)}}'
         '@keyframes mt-spark{0%,40%{opacity:0;transform:scale(.5)}50%{opacity:1;transform:scale(1.25)}72%,100%{opacity:0;transform:scale(1.6)}}'
         '@keyframes mt-hl{0%{opacity:0;transform:scale(.992)}4%{opacity:1;transform:scale(1.005)}8%,21%{opacity:1;transform:scale(1)}27%,100%{opacity:0;transform:scale(.996)}}'
         '@keyframes mt-lab{0%,100%{opacity:.55}4%,21%{opacity:1}30%{opacity:.55}}'
         '@keyframes mt-flame{0%{transform:scaleY(.8) skewX(-4.5deg)}36%{transform:scaleY(1.12) skewX(2deg)}68%{transform:scaleY(.94) skewX(5deg)}100%{transform:scaleY(1.22) skewX(-1.5deg)}}'
         '@keyframes mt-pour{to{stroke-dashoffset:-13}}'
         '@keyframes mt-drop{0%{transform:translateY(0) scaleY(.9);opacity:0}22%{opacity:1}78%{transform:translateY(30px) scaleY(1.18);opacity:.95}100%{transform:translateY(36px) scaleY(.7);opacity:0}}'
         '@keyframes mt-steam{0%{transform:translate(0,7px);opacity:0}36%{opacity:.85}66%{transform:translate(2.4px,-6px)}100%{transform:translate(-2px,-14px);opacity:0}}'
         '@keyframes mt-pop{0%,74%{transform:scale(.94) rotate(-2deg)}83%{transform:scale(1.07) rotate(1.5deg)}89%{transform:scale(.99)}93%,97%{transform:scale(1.04)}100%{transform:scale(.94)}}'
         '@keyframes mt-flow{0%,100%{opacity:.32}34%,64%{opacity:1}84%{opacity:.55}}'
         '@media (prefers-reduced-motion:reduce){[class*="mt-"]{animation:none!important}}'
         '</style>']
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
            b.append(f'<g class="mt-feed"><path d="M {x + 14} {cy - 4} h 34 l 66 0" stroke="url(#m-steel)" stroke-width="16"/>'
                     f'<path d="M {x + 48} {cy} h 90" stroke="url(#m-steel)" stroke-width="6"/></g>')
            for dy in (-22, 22):
                cls = 'mt-roll' if dy < 0 else 'mt-roll-r'
                b.append(f'<g class="{cls}"><circle cx="{cx - 6}" cy="{cy + dy}" r="17" fill="url(#m-steel)" stroke="{STEEL_D}" stroke-width="1.6"/>'
                         f'<path d="M {cx - 20} {cy + dy} h 28 M {cx - 6} {cy + dy - 14} v 28" stroke="{STEEL_D}" stroke-width="2" opacity=".65"/>'
                         f'<circle cx="{cx - 6}" cy="{cy + dy}" r="4" fill="{STEEL_D}"/></g>')
            b.append(f'<g class="mt-flow">' + arrow(x + 118, cy - 16, x + 136, cy - 16, color=AMBER, w=2.2) + '</g>')
        elif i == 1:  # 挤压：冲头推坯料穿过模具孔，成型材截面
            b.append(f'<g class="mt-feed"><rect x="{x + 14}" y="{cy - 18}" width="46" height="36" rx="4" fill="url(#m-hot)" stroke="#9E3B1E"/>'
                     + arrow(x + 20, cy, x + 52, cy, color='#FFFFFF', w=3) + '</g>')
            b.append(f'<path d="M {x + 62} {cy - 26} h 14 v 16 h -6 v 20 h 6 v 16 h -14 Z" fill="{STEEL_D}"/>')
            b.append(f'<g class="mt-feed"><path d="M {x + 76} {cy - 6} h 58 M {x + 76} {cy + 6} h 58 M {x + 122} {cy - 6} v 12" '
                     f'stroke="{BLUE}" stroke-width="5" fill="none"/></g>')
        elif i == 2:  # 拉拔：粗丝穿过拉丝模孔变细
            b.append(f'<path d="M {x + 12} {cy} h 44" stroke="#C97B3D" stroke-width="11" stroke-linecap="round"/>')
            b.append(f'<path d="M {x + 58} {cy - 24} h 16 l -6 18 h -4 l -6 -18 Z M {x + 58} {cy + 24} h 16 l -6 -18 h -4 l -6 18 Z" fill="{STEEL_D}"/>')
            b.append(f'<g class="mt-feed"><path d="M {x + 72} {cy} h 62" stroke="#C97B3D" stroke-width="3.4" stroke-linecap="round"/></g>')
            b.append(f'<g class="mt-flow">' + arrow(x + 112, cy - 18, x + 134, cy - 18, color=AMBER, w=2.2) + '</g>')
        elif i == 3:  # 锻造：锻锤 + 砧座 + 红热坯料
            b.append(f'<g class="mt-hammer"><rect x="{cx - 26}" y="{cy - 34}" width="52" height="26" rx="4" fill="url(#m-steel)" stroke="{STEEL_D}"/>'
                     f'<rect x="{cx - 7}" y="{cy - 44}" width="14" height="12" fill="{STEEL_D}"/></g>')
            b.append(f'<g class="mt-flow">' + arrow(cx + 42, cy - 34, cx + 42, cy - 12, color=RED, w=2.6) + '</g>')
            b.append(f'<rect x="{cx - 30}" y="{cy - 2}" width="60" height="13" rx="5" fill="url(#m-hot)" stroke="#9E3B1E"/>')
            b.append(f'<path d="M {cx - 20} {cy + 11} h 40 l 8 12 h -56 Z" fill="{STEEL_D}"/>')
            for dx, dy in ((-36, 2), (36, 2), (-28, -4), (28, -4), (-42, 8), (42, 8)):
                b.append(f'<path class="mt-spark" style="transform-box:fill-box;transform-origin:center" '
                         f'd="M {cx + dx} {cy + dy} l {dx // 3} {-8 if dy < 6 else -3}" '
                         f'stroke="#F2A93B" stroke-width="2.4" stroke-linecap="round" opacity="0"/>')
        else:  # 冲压：凸模压入凹模，板料成形
            b.append(f'<g class="mt-punch"><path d="M {cx - 18} {cy - 40} h 36 v 22 l -8 14 h -20 l -8 -14 Z" fill="url(#m-steel)" stroke="{STEEL_D}" stroke-width="1.6"/></g>')
            b.append(f'<g class="mt-flow">' + arrow(cx + 44, cy - 38, cx + 44, cy - 16, color=RED, w=2.6) + '</g>')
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
            for k, dx in enumerate((-16, 0, 16)):
                b.append(f'<path class="mt-flame" style="animation-delay:{-k * .18:.2f}s" '
                         f'd="M {cx + dx} {cy - 12} q -7 -14 0 -24 q 7 10 0 24" fill="#F2A93B" opacity=".9"/>')
        elif i == 1:  # 浇包倾倒金属液入砂型浇口
            b.append(f'<path d="M {cx - 42} {cy - 30} l 34 10 l -8 24 l -30 -8 Z" fill="{STEEL_D}"/>')
            b.append(f'<path class="mt-pour" d="M {cx - 8} {cy - 14} q 4 20 2 34" stroke="#E07B39" stroke-width="5" fill="none" stroke-linecap="round"/>')
            for k in range(3):
                b.append(f'<circle class="mt-drop" style="animation-delay:{k * .33}s" cx="{cx - 6}" '
                         f'cy="{cy - 12}" r="3.2" fill="#E07B39" opacity="0"/>')
            b.append(f'<path d="M {cx - 26} {cy + 20} h 64 v 18 h -64 Z" fill="#D8CDB6" stroke="#8C7A5B"/>')
            b.append(f'<path d="M {cx - 4} {cy + 20} h 14 l -3 10 h -8 Z" fill="#E07B39"/>')
        elif i == 2:  # 砂型内铸件冷却
            b.append(f'<rect x="{cx - 38}" y="{cy - 24}" width="76" height="52" rx="4" fill="#D8CDB6" stroke="#8C7A5B" stroke-width="1.6"/>')
            b.append(f'<path d="M {cx - 22} {cy + 14} v -22 h 16 v 12 h 28 v 10 Z" fill="url(#m-hot)" stroke="#9E3B1E"/>')
            for k, dx in enumerate((-24, 0, 24)):
                b.append(f'<path class="mt-steam" style="animation-delay:{-k * .75:.2f}s" '
                         f'd="M {cx + dx} {cy - 32} q -6 -8 0 -15" fill="none" stroke="{BLUE}" stroke-width="2.2" opacity=".7"/>')
        else:  # 脱模：铸件（齿轮毛坯）+ 破碎砂型
            pts = []
            for k in range(16):
                a = k * math.pi / 8
                r = 27 if k % 2 == 0 else 21
                pts.append(f'{cx + r * math.cos(a):.0f},{cy - 4 + r * math.sin(a):.0f}')
            b.append(f'<g class="mt-pop"><polygon points="{" ".join(pts)}" fill="url(#m-steel)" stroke="{STEEL_D}" stroke-width="1.8"/>'
                     f'<circle cx="{cx}" cy="{cy - 4}" r="8" fill="#FFF" stroke="{STEEL_D}" stroke-width="2"/></g>')
            for dx in (-34, -14, 16, 34):
                b.append(f'<path d="M {cx + dx} {cy + 30} l 8 -8 l 8 8 Z" fill="#D8CDB6" stroke="#8C7A5B"/>')
        b.append(f'<g class="mt-lab" style="animation-delay:{i * 2}s">'
                 + txt(x + 140, y + 52, t, fs=16, fill=RED, weight=700)
                 + txt(x + 140, y + 78, d, fs=13, fill=MUT) + '</g>')
        b.append(f'<rect class="mt-hl" style="animation-delay:{i * 2}s" x="{x}" y="{y}" width="210" '
                 f'height="116" rx="12" fill="none" stroke="{RED}" stroke-width="3" opacity="0"/>')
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
                      ('steel', [('0%', '#D7DEE4'), ('55%', '#A9B7C2'), ('100%', '#7E8F9C')])]),
         '<defs><clipPath id="pl-barrel"><rect x="694" y="0" width="150" height="486"/></clipPath></defs>',
         '<style>'
         '.pl-chain{animation:pl-chain 4.2s cubic-bezier(.45,.05,.2,1) infinite}'
         '.pl-chain-r{animation:pl-chain-r 4.7s cubic-bezier(.45,.05,.2,1) infinite}'
         '.pl-lock{animation:pl-lock 3.4s cubic-bezier(.45,.05,.2,1) infinite}'
         '.pl-press{animation:pl-press 2.6s cubic-bezier(.45,.05,.2,1) infinite}'
         '.pl-screw{animation:pl-screw 1.15s linear infinite}'
         '.pl-out{stroke-dasharray:9 7;filter:drop-shadow(0 0 2.5px rgba(44,131,85,.7));animation:pl-out .85s linear infinite}'
         '.pl-pellet{animation:pl-pellet 2s cubic-bezier(.5,0,.8,.4) infinite}'
         '.pl-fill{transform-box:fill-box;transform-origin:0 50%;filter:drop-shadow(0 0 3px rgba(224,123,57,.65));animation:pl-fill 4.2s cubic-bezier(.45,.05,.2,1) infinite}'
         '.pl-pour{stroke-dasharray:7 6;filter:drop-shadow(0 0 3px rgba(91,79,158,.75));animation:pl-pour .75s linear infinite}'
         '.pl-drop{filter:drop-shadow(0 0 3px rgba(91,79,158,.8));animation:pl-drop 1.05s cubic-bezier(.5,0,.8,.4) infinite}'
         '.pl-flow{animation:pl-flow 1.7s cubic-bezier(.22,1,.36,1) infinite}'
         '.pl-hl{opacity:0;transform-box:fill-box;transform-origin:center;filter:drop-shadow(0 3px 8px rgba(34,50,59,.3));animation:pl-hl 8s cubic-bezier(.22,1,.36,1) infinite}'
         '.pl-lab{transform-box:fill-box;transform-origin:center;animation:pl-lab 8s cubic-bezier(.22,1,.36,1) infinite}'
         '@keyframes pl-chain{0%,14%{transform:translate(-9px,0) rotate(-.5deg)}50%{transform:translate(4px,-2.4px) rotate(.4deg)}66%,84%{transform:translate(10px,0)}100%{transform:translate(-9px,0)}}'
         '@keyframes pl-chain-r{0%,14%{transform:translate(9px,0) rotate(.5deg)}50%{transform:translate(-4px,2.4px) rotate(-.4deg)}66%,84%{transform:translate(-10px,0)}100%{transform:translate(9px,0)}}'
         '@keyframes pl-lock{0%,100%{transform:translate(-1.2px,.8px)}28%{transform:translate(.7px,-1.3px)}54%{transform:translate(1.3px,.5px)}80%{transform:translate(-.6px,1.4px)}}'
         '@keyframes pl-press{0%,28%{transform:translateY(-7px)}46%{transform:translateY(4.8px)}54%,68%{transform:translateY(4px)}90%,100%{transform:translateY(-7px)}}'
         '@keyframes pl-screw{from{transform:translateX(-22px)}to{transform:translateX(0)}}'
         '@keyframes pl-out{to{stroke-dashoffset:-16}}'
         '@keyframes pl-pellet{0%{transform:translateY(-17px) scale(.85);opacity:0}24%{opacity:1}72%{transform:translateY(17px) scale(1);opacity:1}84%{transform:translateY(14px)}94%,100%{transform:translateY(19px);opacity:0}}'
         '@keyframes pl-fill{0%,10%{transform:scaleX(.16)}52%{transform:scaleX(1.02)}60%,86%{transform:scaleX(1)}100%{transform:scaleX(.16)}}'
         '@keyframes pl-pour{to{stroke-dashoffset:-13}}'
         '@keyframes pl-drop{0%{transform:translateY(0) scaleY(.9);opacity:0}22%{opacity:1}78%{transform:translateY(32px) scaleY(1.18);opacity:.95}100%{transform:translateY(38px) scaleY(.7);opacity:0}}'
         '@keyframes pl-flow{0%,100%{opacity:.32}34%,64%{opacity:1}84%{opacity:.55}}'
         '@keyframes pl-hl{0%{opacity:0;transform:scale(.992)}4%{opacity:1;transform:scale(1.005)}8%,21%{opacity:1;transform:scale(1)}27%,100%{opacity:0;transform:scale(.996)}}'
         '@keyframes pl-lab{0%,100%{opacity:.55}4%,21%{opacity:1}30%{opacity:.55}}'
         '@media (prefers-reduced-motion:reduce){[class*="pl-"]{animation:none!important}}'
         '</style>']
    b.append(txt(20, 34, '两类塑料：分子结构不同', fs=16, fill=INK, weight=700, anchor='start'))
    # 热塑性：线型长链，受热链间滑动
    b.append(box(20, 48, 300, 176, '', color=BLUE, fill='#FBFDFF'))
    b.append(txt(170, 76, '热塑性塑料', fs=16, fill=BLUE, weight=700))
    for r in range(3):
        y = 102 + r * 22
        pts = ' '.join(f'{52 + k * 30},{y + (8 if k % 2 else -8)}' for k in range(9))
        cls = 'pl-chain' if r % 2 == 0 else 'pl-chain-r'
        beads = ''.join(f'<circle cx="{52 + k * 30}" cy="{y + (8 if k % 2 else -8)}" r="4.4" fill="#BFD9F0" stroke="{BLUE}"/>'
                        for k in range(9))
        b.append(f'<g class="{cls}" style="animation-delay:{-r * .8:.2f}s">'
                 f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="3" stroke-linejoin="round"/>{beads}</g>')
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
        b.append(f'<circle class="pl-lock" cx="{x1}" cy="{y1}" r="5" fill="#F6D9C8" stroke="{RED}" stroke-width="1.4"/>')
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
        b.append(f'<g class="pl-lab" style="animation-delay:{i * 2}s">'
                 + txt(x + 20, y + 30, name, fs=15.5, fill=col, weight=700, anchor='start') + '</g>')
        cx, cy = x + 151, y + 92
        if i == 0:  # 模压：上模下压粉料
            b.append(f'<rect class="pl-press" x="{cx - 62}" y="{cy - 44}" width="124" height="26" rx="4" fill="{STEEL_D}"/>')
            b.append(f'<g class="pl-flow">' + arrow(cx + 86, cy - 42, cx + 86, cy - 18, color=RED, w=2.6) + '</g>')
            b.append(f'<rect x="{cx - 56}" y="{cy - 14}" width="112" height="16" fill="url(#p-melt)"/>')
            b.append(f'<path d="M {cx - 72} {cy + 2} h 144 v 26 h -144 Z" fill="#D8CDB6" stroke="#8C7A5B" stroke-width="1.6"/>')
            b.append(f'<path d="M {cx - 56} {cy + 2} h 112 v 12 h -112 Z" fill="#C9A24A"/>')
        elif i == 1:  # 挤出：料斗—螺杆机筒—口模—管材
            b.append(f'<path d="M {x + 36} {cy - 46} h 44 l -10 26 h -24 Z" fill="#D8CDB6" stroke="#8C7A5B"/>')
            for k in range(3):
                b.append(f'<circle class="pl-pellet" style="animation-delay:{-k * .6:.2f}s" '
                         f'cx="{x + 50 + k * 9}" cy="{cy - 34}" r="4" fill="{GREEN}"/>')
            b.append(f'<rect x="{x + 28}" y="{cy - 18}" width="150" height="38" rx="8" fill="url(#p-steel)" stroke="{STEEL_D}" stroke-width="1.6"/>')
            threads = ''.join(f'<path d="M {x + 44 + k * 22} {cy + 14} l 12 -30" stroke="{STEEL_D}" stroke-width="3.4"/>'
                              for k in range(7))  # 螺杆螺纹（多画一节供循环推进）
            b.append(f'<g clip-path="url(#pl-barrel)"><g class="pl-screw">{threads}</g></g>')
            b.append(f'<path d="M {x + 178} {cy - 14} h 22 l 8 15 l -8 15 h -22 Z" fill="{STEEL_D}"/>')
            b.append(f'<path class="pl-out" d="M {x + 208} {cy - 7} h 74 M {x + 208} {cy + 9} h 74" stroke="{GREEN}" stroke-width="6"/>')
            b.append(f'<ellipse cx="{x + 284}" cy="{cy + 1}" rx="6" ry="11" fill="#CDE8DA" stroke="{GREEN}" stroke-width="2"/>')
        elif i == 2:  # 注射：注射机喷嘴—模具—成型件
            b.append(f'<rect x="{x + 24}" y="{cy - 26}" width="92" height="52" rx="8" fill="url(#p-steel)" stroke="{STEEL_D}" stroke-width="1.6"/>')
            for k in range(4):
                sx = x + 38 + k * 20
                b.append(f'<path d="M {sx} {cy + 18} l 10 -36" stroke="{STEEL_D}" stroke-width="3.2"/>')
            b.append(f'<path d="M {x + 116} {cy - 8} l 26 8 l -26 8 Z" fill="{STEEL_D}"/>')
            b.append(f'<rect x="{x + 144}" y="{cy - 42}" width="52" height="84" rx="4" fill="#DCEBF7" stroke="{BLUE}" stroke-width="1.8"/>')
            b.append(f'<rect x="{x + 196}" y="{cy - 42}" width="52" height="84" rx="4" fill="#EDF3F8" stroke="{BLUE}" stroke-width="1.8"/>')
            b.append(f'<path class="pl-fill" d="M {x + 158} {cy - 24} h 76 v 48 h -76 Z" fill="url(#p-melt)" opacity=".9"/>')
        else:  # 浇铸：浇壶倒入敞口模具
            b.append(f'<path d="M {cx - 66} {cy - 46} l 44 8 l -10 28 l -38 -6 Z" fill="{PURPLE}" opacity=".85"/>')
            b.append(f'<path class="pl-pour" d="M {cx - 18} {cy - 22} q 6 24 2 40" stroke="{PURPLE}" stroke-width="5" fill="none" stroke-linecap="round"/>')
            for k in range(3):
                b.append(f'<circle class="pl-drop" style="animation-delay:{k * .35}s" cx="{cx - 15}" '
                         f'cy="{cy - 18}" r="3.2" fill="{PURPLE}" opacity="0"/>')
            b.append(f'<path d="M {cx - 52} {cy + 18} h 118 l -12 30 h -94 Z" fill="#EDE7F8" stroke="{PURPLE}" stroke-width="1.8"/>')
            b.append(f'<path d="M {cx - 44} {cy + 26} h 102 l -6 14 h -90 Z" fill="#C9BEE6"/>')
        b.append(f'<g class="pl-lab" style="animation-delay:{i * 2}s">'
                 + txt(cx, y + 160, note, fs=13.5, fill=MUT) + '</g>')
        b.append(f'<rect class="pl-hl" style="animation-delay:{i * 2}s" x="{x}" y="{y}" width="302" '
                 f'height="180" rx="12" fill="none" stroke="{col}" stroke-width="3" opacity="0"/>')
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
    """陶瓷六步可播放动画：同一梅瓶 揉泥→拉坯制坯→干燥→素烧→施釉→烧制。

    单舞台 SVG + 内联 CSS/JS（ca- 前缀，无外部资源）；播放/暂停与
    1–6 步按钮可点选跳转。底部保留陶 vs 瓷对比与发展线静态条。
    """
    strip = (
        '<div class="ca-strip">'
        '<div class="ca-cmp"><svg viewBox="0 0 140 105" aria-hidden="true">'
        + _vessel(70, 98, '#C8A87E', '#8C6B45')
        + '<circle cx="52" cy="52" r="3.4" fill="#8C6B45" opacity=".55"/>'
          '<circle cx="76" cy="66" r="3" fill="#8C6B45" opacity=".55"/>'
          '<circle cx="62" cy="80" r="2.6" fill="#8C6B45" opacity=".55"/>'
          '<circle cx="88" cy="46" r="2.4" fill="#8C6B45" opacity=".55"/></svg>'
          '<div><b style="color:#B23A2C">陶 · 约 900 ℃</b><span>陶土含铁多 · 胎体多孔粗糙</span></div></div>'
        '<div class="ca-cmp"><svg viewBox="0 0 140 105" aria-hidden="true">'
        + _vessel(70, 98, '#F4EFE2', '#8C7A5B', glaze='#7FB3C8')
        + '</svg><div><b style="color:#2A6BA8">瓷 · 1200 ℃以上</b>'
          '<span>瓷土含铝高 · 胎体致密 · 釉层玻化光亮</span></div></div>'
        '<div class="ca-dev">发展：陶器 → 瓷器<br>青瓷 → 白瓷 → 彩瓷</div>'
        '</div>'
    )
    return _CA_HTML + strip + '</div>'


_CA_HTML = r'''
<div class="ca-wrap" id="ca-wrap" data-step="1">
<style>
.ca-wrap{max-width:1000px;margin:0 auto;font-family:'Noto Sans CJK SC','PingFang SC','Microsoft YaHei',sans-serif;color:#22323B}
.ca-ctl{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin:2px 0 6px}
.ca-btn{border:1.4px solid #D8C3A5;background:#FFFDF8;color:#8C6B45;border-radius:999px;
 padding:5px 13px;font-size:14px;font-weight:600;cursor:pointer;line-height:1.35}
.ca-btn:hover{border-color:#B97213;color:#B97213}
.ca-btn.ca-on{background:#B97213;border-color:#B97213;color:#fff}
.ca-play{background:#0E6E7E;border-color:#0E6E7E;color:#fff;min-width:92px}
.ca-play:hover{background:#0A5A68;color:#fff}
.ca-prog{flex:1 1 90px;height:6px;border-radius:3px;background:#EFE6D8;overflow:hidden;min-width:70px}
.ca-prog i{display:block;height:100%;width:0;background:linear-gradient(90deg,#B97213,#B23A2C)}
.ca-stage{width:100%;height:auto;display:block}
.ca-paused .ca-anim{animation-play-state:paused!important}
.ca-flame{transform-box:fill-box;transform-origin:50% 100%;filter:drop-shadow(0 0 5px rgba(242,169,59,.85));animation:ca-flick .85s cubic-bezier(.45,.05,.2,1) infinite alternate}
@keyframes ca-flick{0%{transform:scaleY(.82) skewX(-4.5deg)}34%{transform:scaleY(1.14) skewX(2deg)}66%{transform:scaleY(.95) skewX(5deg)}100%{transform:scaleY(1.2) skewX(-1.5deg)}}
.ca-vapor{animation:ca-rise 2.7s cubic-bezier(.45,.05,.2,1) infinite}
@keyframes ca-rise{0%{transform:translate(0,9px);opacity:0}34%{opacity:.85}64%{transform:translate(3px,-12px)}100%{transform:translate(-2.4px,-28px);opacity:0}}
.ca-bubble{transform-box:fill-box;transform-origin:center;filter:drop-shadow(0 0 3px rgba(42,107,168,.6));animation:ca-bub 2s cubic-bezier(.45,.05,.2,1) infinite}
@keyframes ca-bub{0%{transform:translate(0,7px) scale(.55);opacity:0}28%{opacity:.95}58%{transform:translate(3px,-28px) scale(1)}84%{opacity:.9}100%{transform:translate(-2.4px,-54px) scale(1.28);opacity:0}}
.ca-drop{filter:drop-shadow(0 0 3px rgba(127,176,138,.9));animation:ca-fall 1.15s cubic-bezier(.5,0,.8,.4) infinite}
@keyframes ca-fall{0%{transform:translateY(0) scaleY(.9);opacity:0}22%{opacity:1}78%{transform:translateY(50px) scaleY(1.18);opacity:.95}92%{transform:translateY(58px) scaleY(.72);opacity:.5}100%{transform:translateY(60px) scaleY(.6);opacity:0}}
.ca-wheelspin{animation:ca-dash 1.05s linear infinite}
@keyframes ca-dash{to{stroke-dashoffset:-44}}
.ca-spark{transform-box:fill-box;transform-origin:center;filter:drop-shadow(0 0 4px rgba(246,196,83,.95));animation:ca-tw 1.5s cubic-bezier(.34,1.4,.5,1) infinite alternate}
@keyframes ca-tw{0%,26%{opacity:.12;transform:scale(.55) rotate(0deg)}78%,100%{opacity:1;transform:scale(1.28) rotate(28deg)}}
.ca-cmp svg{filter:drop-shadow(0 3px 4px rgba(34,50,59,.22))}
.ca-btn{transition:background .25s ease,color .25s ease,border-color .25s ease,transform .25s cubic-bezier(.34,1.4,.5,1)}
.ca-btn:active{transform:scale(.96)}
.ca-strip{display:flex;gap:10px;align-items:stretch;margin-top:6px}
.ca-cmp{flex:1;display:flex;gap:10px;align-items:center;background:#FFFCFB;border:1.3px solid #E8CFC4;
 border-radius:12px;padding:4px 14px 4px 8px}
.ca-cmp svg{width:64px;height:48px;flex:none}
.ca-cmp b{display:block;font-size:15px}
.ca-cmp span{display:block;font-size:13px;color:#5A6E78;margin-top:2px}
.ca-dev{flex:.72;display:flex;align-items:center;justify-content:center;text-align:center;
 background:#F7FBFC;border:1.3px solid #CFE3E8;border-radius:12px;padding:6px 10px;
 font-size:14px;font-weight:600;color:#3A5563;line-height:1.55}
@media(max-width:640px){.ca-strip{flex-direction:column}.ca-btn{padding:4px 9px;font-size:13px}}
</style>
<div class="ca-ctl" role="group" aria-label="陶瓷制作六步动画控制">
<button class="ca-btn ca-play" id="ca-play" type="button">❚❚ 暂停</button>
<button class="ca-btn ca-step ca-on" type="button" data-s="1">1 揉泥</button>
<button class="ca-btn ca-step" type="button" data-s="2">2 拉坯制坯</button>
<button class="ca-btn ca-step" type="button" data-s="3">3 干燥</button>
<button class="ca-btn ca-step" type="button" data-s="4">4 素烧</button>
<button class="ca-btn ca-step" type="button" data-s="5">5 施釉</button>
<button class="ca-btn ca-step" type="button" data-s="6">6 烧制</button>
<div class="ca-prog"><i id="ca-prog"></i></div>
</div>
<svg class="ca-stage" viewBox="0 0 1000 350" xmlns="http://www.w3.org/2000/svg" role="img"
 aria-label="梅瓶制作六步：揉泥、拉坯制坯、干燥、素烧800到900摄氏度、施釉、烧制1200摄氏度以上">
<defs>
<linearGradient id="ca-kilng" x1="0" y1="0" x2="0" y2="1">
<stop offset="0%" stop-color="#F6C453"/><stop offset="100%" stop-color="#C94F2E"/></linearGradient>
<linearGradient id="ca-glg" x1="0" y1="0" x2="1" y2="0">
<stop offset="0%" stop-color="#FFFFFF" stop-opacity=".55"/><stop offset="35%" stop-color="#FFFFFF" stop-opacity="0"/>
<stop offset="100%" stop-color="#1D4E63" stop-opacity=".28"/></linearGradient>
<clipPath id="ca-glazec"><rect id="ca-glazeclip" x="408" y="104" width="224" height="0"/></clipPath>
<clipPath id="ca-vesselc"><path d="M498 110 H542 Q545 130 558 142 Q610 162 618 210 Q624 258 592 280 L588 296 H452 L448 280 Q416 258 422 210 Q430 162 482 142 Q495 130 498 110 Z"/></clipPath>
</defs>
<rect x="8" y="8" width="984" height="334" rx="16" fill="#FFFDF8" stroke="#EADFCB" stroke-width="1.4"/>
<!-- 左侧说明 -->
<circle cx="58" cy="58" r="17" fill="#FCF3E4" stroke="#B97213" stroke-width="1.6"/>
<text id="ca-num" x="58" y="65" font-size="17" font-weight="700" fill="#B97213" text-anchor="middle">1</text>
<text id="ca-title" x="88" y="68" font-size="30" font-weight="700" fill="#22323B">揉泥</text>
<text id="ca-desc1" x="40" y="112" font-size="17" fill="#3A5563">反复揉压泥团，</text>
<text id="ca-desc2" x="40" y="140" font-size="17" fill="#3A5563">排出气泡、使泥均匀。</text>
<rect x="40" y="162" width="252" height="36" rx="18" fill="#FCF3E4" stroke="#E3CDA6"/>
<text id="ca-note" x="166" y="186" font-size="16" font-weight="700" fill="#B97213" text-anchor="middle">常温 · 先把泥揉匀</text>
<text x="40" y="318" font-size="13.5" fill="#8FA3AD">同一只梅瓶，走完六步</text>
<!-- 地面与工作台 -->
<ellipse cx="526" cy="318" rx="150" ry="12" fill="#8C6B45" opacity=".16"/>
<path d="M330 314 H730" stroke="#D8C3A5" stroke-width="3" stroke-linecap="round"/>
<g id="ca-bench">
<rect x="372" y="300" width="296" height="13" rx="4" fill="#C8A87E" stroke="#8C6B45" stroke-width="1.4"/>
<path d="M382 304.5 q70 3 140 0 t136 0 M390 309.5 q64-3 128 0 t130 0" fill="none" stroke="#A97E46" stroke-width="1.3" opacity=".65"/>
<path d="M398 313 v20 M642 313 v20" stroke="#8C6B45" stroke-width="7" stroke-linecap="round"/>
</g>
<!-- 窑（素烧 / 烧制） -->
<g id="ca-kiln" opacity="0">
<path d="M372 314 V150 Q372 62 520 62 Q668 62 668 150 V314 Z" fill="#F3E2D2" stroke="#B98A63" stroke-width="2.4"/>
<path d="M402 314 V158 Q402 92 520 92 Q638 92 638 158 V314 Z" fill="#4A2E22"/>
<path d="M372 150 Q520 96 668 150 M386 112 Q520 66 654 112" fill="none" stroke="#B98A63" stroke-width="1.6" opacity=".7"/>
<path d="M372 196 H402 M638 196 H668 M372 244 H402 M638 244 H668 M372 288 H402 M638 288 H668" stroke="#B98A63" stroke-width="1.5" opacity=".55"/>
<path d="M387 172 v24 M387 220 v24 M387 266 v22 M653 172 v24 M653 220 v24 M653 266 v22" stroke="#B98A63" stroke-width="1.5" opacity=".45"/>
<rect x="496" y="34" width="48" height="36" rx="5" fill="#D9B98C" stroke="#B98A63" stroke-width="1.8"/>
<g id="ca-flames">
<path class="ca-anim ca-flame" d="M424 312 q-16-34 0-58 q16 24 0 58" fill="url(#ca-kilng)"/>
<path class="ca-anim ca-flame" style="animation-delay:.14s" d="M462 314 q-18-42 0-70 q18 28 0 70" fill="url(#ca-kilng)"/>
<path class="ca-anim ca-flame" style="animation-delay:.28s" d="M578 314 q-18-42 0-70 q18 28 0 70" fill="url(#ca-kilng)"/>
<path class="ca-anim ca-flame" style="animation-delay:.07s" d="M616 312 q-16-34 0-58 q16 24 0 58" fill="url(#ca-kilng)"/>
<path class="ca-anim ca-flame" style="animation-delay:.2s" d="M520 314 q-13-30 0-50 q13 20 0 50" fill="#F6C453"/>
</g>
<ellipse cx="520" cy="306" rx="112" ry="12" fill="#F6C453" opacity=".28"/>
</g>
<!-- 干燥：太阳与水汽 -->
<g id="ca-sun" opacity="0">
<circle cx="648" cy="66" r="24" fill="#F6C453" stroke="#E0A52E" stroke-width="2"/>
<g stroke="#E0A52E" stroke-width="3.4" stroke-linecap="round">
<path d="M648 28 v-12 M648 104 v12 M610 66 h-12 M686 66 h12 M621 39 l-9-9 M675 39 l9-9 M621 93 l-9 9 M675 93 l9 9"/></g>
</g>
<g id="ca-vapor" opacity="0" fill="none" stroke="#2A6BA8" stroke-width="3.4" stroke-linecap="round">
<path class="ca-anim ca-vapor" d="M462 96 q-10-14 0-27 q10-13 0-26"/>
<path class="ca-anim ca-vapor" style="animation-delay:.7s" d="M520 88 q-10-14 0-27 q10-13 0-26"/>
<path class="ca-anim ca-vapor" style="animation-delay:1.4s" d="M578 96 q-10-14 0-27 q10-13 0-26"/>
</g>
<!-- 拉坯转盘 -->
<g id="ca-wheel" opacity="0">
<ellipse cx="520" cy="300" rx="132" ry="17" fill="#9AA7B1" stroke="#6E7C87" stroke-width="2"/>
<ellipse class="ca-anim ca-wheelspin" cx="520" cy="300" rx="104" ry="12" fill="none"
 stroke="#5A6E78" stroke-width="4" stroke-dasharray="16 12"/>
<path d="M492 314 h56 l10 20 h-76 Z" fill="#6E7C87"/>
</g>
<!-- 揉泥：泥团与气泡 -->
<g id="ca-lump">
<ellipse id="ca-clay" cx="520" cy="248" rx="98" ry="56" fill="#B99A7A" stroke="#8C6B45" stroke-width="2.2"/>
<path d="M462 232 q16 14 32 0 M506 220 q16 14 32 0 M548 236 q14 12 28 0" fill="none" stroke="#8C6B45" stroke-width="2.6"/>
<path d="M478 262 q20 10 42 0 M528 268 q18 8 36 0" fill="none" stroke="#8C6B45" stroke-width="2.2" opacity=".7"/>
<ellipse cx="484" cy="216" rx="34" ry="13" fill="#FFFFFF" opacity=".22" transform="rotate(-14 484 216)"/>
<circle cx="468" cy="252" r="2.6" fill="#8C6B45" opacity=".5"/><circle cx="534" cy="240" r="2.2" fill="#8C6B45" opacity=".5"/>
<circle cx="566" cy="262" r="2.8" fill="#8C6B45" opacity=".45"/><circle cx="502" cy="278" r="2.2" fill="#8C6B45" opacity=".45"/>
</g>
<g id="ca-bubbles" fill="#EAF4FB" stroke="#2A6BA8" stroke-width="1.6">
<circle class="ca-anim ca-bubble" cx="468" cy="212" r="8"/>
<circle class="ca-anim ca-bubble" style="animation-delay:.45s" cx="512" cy="200" r="10"/>
<circle class="ca-anim ca-bubble" style="animation-delay:.9s" cx="556" cy="210" r="7"/>
<circle class="ca-anim ca-bubble" style="animation-delay:1.25s" cx="492" cy="206" r="6"/>
<circle class="ca-anim ca-bubble" style="animation-delay:.2s" cx="540" cy="198" r="5.4"/>
</g>
<!-- 梅瓶（同一器型贯穿六步） -->
<g id="ca-vessel" opacity="0">
<path id="ca-body" d="M498 110 H542 Q545 130 558 142 Q610 162 618 210 Q624 258 592 280 L588 296 H452 L448 280 Q416 258 422 210 Q430 162 482 142 Q495 130 498 110 Z"
 fill="#C8A87E" stroke="#8C6B45" stroke-width="2.2"/>
<g clip-path="url(#ca-vesselc)">
<g clip-path="url(#ca-glazec)">
<rect id="ca-glaze" x="408" y="100" width="224" height="202" fill="#A8C8A8" opacity=".88"/>
<rect id="ca-gloss" x="408" y="100" width="224" height="202" fill="url(#ca-glg)" opacity="0"/>
<path id="ca-shine" d="M462 150 q-16 62 2 122" fill="none" stroke="#FFFFFF" stroke-width="11"
 stroke-linecap="round" opacity="0"/>
</g>
</g>
<ellipse cx="520" cy="110" rx="22" ry="5.4" fill="#FFFDF8" stroke="#8C6B45" stroke-width="1.8"/>
</g>
<g id="ca-sparks" opacity="0" fill="#F6C453">
<path class="ca-anim ca-spark" d="M430 138 l4 12 12 4-12 4-4 12-4-12-12-4 12-4Z"/>
<path class="ca-anim ca-spark" style="animation-delay:.4s" d="M616 176 l3.4 10 10 3.4-10 3.4-3.4 10-3.4-10-10-3.4 10-3.4Z"/>
<path class="ca-anim ca-spark" style="animation-delay:.8s" d="M596 96 l3 9 9 3-9 3-3 9-3-9-9-3 9-3Z"/>
</g>
<!-- 施釉：釉勺与淋釉 -->
<g id="ca-ladle" opacity="0">
<path d="M596 44 l64-20 8 14-58 26Z" fill="#8C6B45"/>
<path d="M548 52 q44-16 66 6 q-4 30-38 32 q-30-2-28-38Z" fill="#7A9A6B" stroke="#4E6B45" stroke-width="2"/>
<ellipse cx="580" cy="62" rx="27" ry="9" fill="#A8C8A8"/>
<path d="M556 86 q-14 26-20 52" fill="none" stroke="#7FB08A" stroke-width="6" stroke-linecap="round"/>
<circle class="ca-anim ca-drop" cx="532" cy="140" r="5" fill="#7FB08A"/>
<circle class="ca-anim ca-drop" style="animation-delay:.35s" cx="552" cy="132" r="4.2" fill="#7FB08A"/>
<circle class="ca-anim ca-drop" style="animation-delay:.7s" cx="514" cy="146" r="4.6" fill="#7FB08A"/>
</g>
<!-- 双手（揉泥 / 拉坯） -->
<g id="ca-handL">
<path d="M-64-16 h34 q10 0 12 12 l2 22 q1 12-11 13 h-37Z" fill="#2A6BA8"/>
<ellipse cx="6" cy="8" rx="30" ry="24" fill="#F2C49B" stroke="#C98F5F" stroke-width="2"/>
<path d="M22-8 q16 2 15 12 M26 6 q15 3 13 13 M20 20 q13 4 9 13" fill="none"
 stroke="#C98F5F" stroke-width="5.4" stroke-linecap="round"/>
</g>
<g id="ca-handR">
<path d="M64-16 h-34 q-10 0-12 12 l-2 22 q-1 12 11 13 h37Z" fill="#2A6BA8"/>
<ellipse cx="-6" cy="8" rx="30" ry="24" fill="#F2C49B" stroke="#C98F5F" stroke-width="2"/>
<path d="M-22-8 q-16 2-15 12 M-26 6 q-15 3-13 13 M-20 20 q-13 4-9 13" fill="none"
 stroke="#C98F5F" stroke-width="5.4" stroke-linecap="round"/>
</g>
<!-- 温度计 -->
<g>
<text x="868" y="44" font-size="16" font-weight="700" fill="#3A5563" text-anchor="middle">温度</text>
<rect x="857" y="58" width="22" height="238" rx="11" fill="#EDF3F8" stroke="#8FA3AD" stroke-width="2"/>
<rect id="ca-tfill" x="862" y="291" width="12" height="5" rx="6" fill="#2A6BA8"/>
<circle cx="868" cy="306" r="19" fill="#EDF3F8" stroke="#8FA3AD" stroke-width="2"/>
<circle id="ca-tbulb" cx="868" cy="306" r="13" fill="#2A6BA8"/>
<g font-size="13" fill="#5A6E78">
<text x="890" y="310">0</text><text x="890" y="256">300</text><text x="890" y="201">600</text>
<text x="890" y="147">900</text><text x="890" y="92">1200</text></g>
<g stroke="#8FA3AD" stroke-width="1.6">
<path d="M879 306 h7 M879 252 h7 M879 197 h7 M879 143 h7 M879 88 h7"/></g>
<text id="ca-tnum" x="868" y="342" font-size="19" font-weight="700" fill="#B23A2C" text-anchor="middle">25 ℃</text>
</g>
</svg>
<script>
(function(){
var root=document.getElementById('ca-wrap');if(!root)return;
function $(id){return document.getElementById(id);}
var STEPS=[
 {t:'揉泥',d:['反复揉压泥团，','排出气泡、使泥均匀。'],note:'常温 · 先把泥揉匀',tf:25,tt:25,c0:'#B99A7A',c1:'#B99A7A'},
 {t:'拉坯制坯',d:['泥团放上转盘旋转，','双手提拉成梅瓶坯体。'],note:'常温 · 转盘拉坯成型',tf:25,tt:25,c0:'#B98A5E',c1:'#C8A87E'},
 {t:'干燥',d:['坯体自然晾干，','水分慢慢蒸发、颜色变浅。'],note:'常温 · 水分蒸发',tf:25,tt:35,c0:'#C8A87E',c1:'#E4D3B2'},
 {t:'素烧',d:['入窑素烧，坯体变牢固，','便于后续施釉。'],note:'素烧 800~900 ℃',tf:35,tt:850,c0:'#E4D3B2',c1:'#D9A06B'},
 {t:'施釉',d:['冷却后浸、淋、刷、荡、喷，','给坯体披上一层釉浆。'],note:'冷却后施釉 · 常温',tf:850,tt:40,c0:'#D9A06B',c1:'#E9EFE4'},
 {t:'烧制',d:['再次入窑高温烧制，','釉熔融玻化、光亮如镜。'],note:'烧制 1200 ℃以上',tf:40,tt:1250,c0:'#E9EFE4',c1:'#F4EFE2'}];
var step=1,playing=true,start=performance.now(),pausedAt=0,DUR=3000,HOLD=1400;
function lerp(a,b,t){return a+(b-a)*t;}
function hex(c){return [parseInt(c.slice(1,3),16),parseInt(c.slice(3,5),16),parseInt(c.slice(5,7),16)];}
function mix(c0,c1,t){var a=hex(c0),b=hex(c1);return 'rgb('+a.map(function(v,i){
 return Math.round(lerp(v,b[i],t));}).join(',')+')';}
function ease(t){ // easeOutCubic 推进 + 末段停顿保持，步与步之间不赶场
 var u=Math.min(1,t/.8);return 1-Math.pow(1-u,3);}
function clamp(v){return Math.max(0,Math.min(1,v));}
var btns=root.querySelectorAll('.ca-step'),playBtn=$('ca-play');
function render(t){
 var s=STEPS[step-1],e=ease(t),now=performance.now();
 root.setAttribute('data-step',step);
 $('ca-num').textContent=step;$('ca-title').textContent=s.t;
 $('ca-desc1').textContent=s.d[0];$('ca-desc2').textContent=s.d[1];
 $('ca-note').textContent=s.note;
 btns.forEach(function(b){b.classList.toggle('ca-on',+b.getAttribute('data-s')===step);});
 $('ca-prog').style.width=((step-1+t)/6*100)+'%';
 // 泥团与气泡（第1步，压扁回弹）
 var press=(Math.sin(now/340)+Math.sin(now/127)*.22+1.22)/2.44;
 $('ca-lump').setAttribute('opacity',step===1?1:(step===2?clamp(1-t*3):0));
 $('ca-clay').setAttribute('transform','translate(520 304) scale('+(1+.07*press)+' '+(1-.13*press)+') translate(-520 -304)');
 $('ca-bubbles').setAttribute('opacity',step===1?1:0);
 // 梅瓶：拉坯时由矮胖长高，之后保持同一器型
 var vo=step===1?0:(step===2?clamp(t*3):1);
 var sy=step===2?.32+.68*e:1,sx=step===2?1.18-.18*e:1;
 var wob=step===2?(Math.sin(now/260)+Math.sin(now/113)*.3)*1.15*(1-t):0;
 $('ca-vessel').setAttribute('opacity',vo);
 $('ca-vessel').setAttribute('transform','translate(520 300) rotate('+wob+') scale('+sx+' '+sy+') translate(-520 -300)');
 $('ca-body').setAttribute('fill',mix(s.c0,s.c1,e));
 // 转盘 / 太阳水汽 / 窑与火焰
 $('ca-wheel').setAttribute('opacity',step===2?1:(step===3?clamp(1-t*2.5):0));
 $('ca-sun').setAttribute('opacity',step===3?clamp(t*3)*clamp((1-t)*4+.4):0);
 $('ca-vapor').setAttribute('opacity',step===3?clamp(t*3):0);
 var ko=(step===4||step===6)?clamp(t*2.2):(step===5?clamp(1-t*2.5):0);
 $('ca-kiln').setAttribute('opacity',ko);
 $('ca-flames').setAttribute('transform','translate(520 314) scale(1 '+(step===6?1.22:.9)+') translate(-520 -314)');
 $('ca-bench').setAttribute('opacity',1-ko*.85);
 // 釉层：第5步自上而下披覆，第6步熔融变色发亮
 $('ca-glazeclip').setAttribute('height',step<5?0:(step===5?202*e:202));
 $('ca-glaze').setAttribute('fill',step===6?mix('#A8C8A8','#6FA8C0',e):'#A8C8A8');
 $('ca-gloss').setAttribute('opacity',step===6?.95*e:0);
 $('ca-shine').setAttribute('opacity',step===6?.75*e:0);
 $('ca-sparks').setAttribute('opacity',step===6?e:0);
 $('ca-ladle').setAttribute('opacity',step===5?clamp(t*4)*clamp((1-t)*5+.25):0);
 // 双手：揉泥挤压 / 拉坯扶壁上提
 var hx,hy,ho=1;
 if(step===1){hx=104-press*20;hy=232+press*7;}
 else if(step===2){hx=112-14*e+Math.sin(now/300)*3;hy=272-86*e;}
 else{ho=0;hx=104;hy=232;}
 $('ca-handL').setAttribute('opacity',ho);
 $('ca-handR').setAttribute('opacity',ho);
 $('ca-handL').setAttribute('transform','translate('+(520-hx)+' '+hy+')');
 $('ca-handR').setAttribute('transform','translate('+(520+hx)+' '+hy+')');
 // 温度计：计数 + 液柱填充
 var temp=lerp(s.tf,s.tt,e),frac=clamp(temp/1300),fh=Math.max(5,frac*238);
 $('ca-tfill').setAttribute('y',306-fh);$('ca-tfill').setAttribute('height',fh);
 var tc=mix('#2A6BA8','#C94F2E',clamp(frac*1.25));
 $('ca-tfill').setAttribute('fill',tc);$('ca-tbulb').setAttribute('fill',tc);
 $('ca-tnum').textContent=Math.round(temp)+' ℃';
}
function frame(now){
 if(!playing)return;
 var el=now-start,lim=DUR+(step===6?HOLD:0);
 if(el>=lim){step=step%6+1;start=now;el=0;}
 render(clamp(el/DUR));
 requestAnimationFrame(frame);
}
function setPlaying(p){
 playing=p;root.classList.toggle('ca-paused',!p);
 playBtn.textContent=p?'❚❚ 暂停':'▶ 播放';
 if(p){start=performance.now()-pausedAt;requestAnimationFrame(frame);}
 else{pausedAt=performance.now()-start;}
}
playBtn.addEventListener('click',function(){setPlaying(!playing);});
btns.forEach(function(b){b.addEventListener('click',function(){
 step=+b.getAttribute('data-s');pausedAt=0;start=performance.now();render(0);});});
render(0);
if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches){setPlaying(false);}
else{requestAnimationFrame(frame);}
})();
</script>
'''
