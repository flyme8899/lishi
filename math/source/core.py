# -*- coding: utf-8 -*-
"""全册课时课件的公共构建模块（复用第六章课时模板的样式与脚本框架）。"""
import os, sys, subprocess, re

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
from common import HEAD, PREFIX, EXTRA_CSS, FW_A, FW_B, law, warn, card, bar, page, quiz_page, nav, breadcrumb  # noqa

SKILL = os.environ.get('INLINE_PY') or os.path.join(ROOT, 'tools', 'inline.py')
TABS = ['导入', '探究', '例题', '归纳', '练习', '小测']

EXTRA = """<style>
  .tree-row{display:grid;grid-template-columns:132px 1fr;gap:14px;align-items:center;
    padding:10px 0;border-bottom:1px dashed rgba(185,155,107,.45);}
  .tree-row:last-child{border-bottom:0;}
  .tree-row b{font-size:20px;color:#7A4FA3;font-weight:600;text-align:right;}
  .tree-row span{font-size:18.5px;line-height:1.7;color:#3A3427;}
  .step-line{display:grid;grid-template-columns:56px 1fr;gap:16px;align-items:start;padding:9px 0;}
  .step-line i{width:38px;height:38px;border-radius:50%;background:rgba(122,79,163,.08);
    border:1px solid rgba(122,79,163,.35);color:#7A4FA3;font-style:normal;font-size:17px;
    display:flex;align-items:center;justify-content:center;font-family:Georgia,serif;margin-top:2px;}
  .step-line div{font-size:19px;line-height:1.7;color:#2C271D;}
  .step-line div em{color:#7A4FA3;font-style:normal;}
  .formula{font-family:Georgia,"Times New Roman",serif;font-size:24px;color:#2B2620;letter-spacing:.5px;}
  .qa .formula{font-size:21px;}
  .badge{display:inline-block;padding:2px 10px;border-radius:20px;background:rgba(62,107,91,.1);
    color:#3E6B5B;font-size:15px;margin-left:8px;letter-spacing:.5px;}
  @media (max-width:768px){
    .tree-row{grid-template-columns:88px 1fr;gap:10px;}
    .tree-row b{font-size:17px;}
    .tree-row span{font-size:16.5px;}
    .step-line{grid-template-columns:44px 1fr;gap:10px;padding:8px 14px;}
    .step-line div{font-size:17px;}
    .formula{font-size:20px;}
    .qa .formula{font-size:18px;}
    .badge{font-size:13.5px;}
  }
</style>"""


EXTRA_JS = r"""
    /* ============ 通用数轴引擎 ============ */
    function nl(svg, W, H, o){
      o = o || {};
      var y = o.y || Math.round(H * 0.60), padL = o.padL || 86, padR = o.padR || 86;
      var mn = o.min, mx = o.max, X = function(v){ return padL + (v - mn) * (W - padL - padR) / (mx - mn); };
      seg(svg, padL - 40, y, W - padR + 30, y, { color: INK, w: 2.6 });
      arrowEnd(svg, W - padR + 28, y, W - padR + 30, y, INK, 2.6);
      var step = o.step || 1;
      for (var v = Math.ceil(mn / step) * step; v <= mx + 1e-9; v += step){
        var x = X(v);
        seg(svg, x, y - 7, x, y + 7, { color: INK, w: 2 });
        if (o.labels !== false) svg.appendChild(txt(x, y + 32, fmt(v), { size: 17, fill: INK2, anchor: 'middle', num: false }));
      }
      return { x: X, y: y, W: W, H: H };
    }
    function nlPt(svg, n, v, lab, c, open, dy){
      var x = n.x(v), y = n.y;
      if (open) circle(x, y, 7, { fill: PAPER, stroke: c || RED, w: 2.4 });
      else circle(x, y, 7, { fill: c || RED, stroke: c || RED, w: 2 });
      if (lab) svg.appendChild(txt(x, y + (dy === undefined ? -18 : dy), lab, { size: 20, fill: c || RED, anchor: 'middle', weight: 600 }));
    }
    function jump(svg, n, a, b, c, lab, lift){
      var x1 = n.x(a), x2 = n.x(b), y = n.y - 12, h = (lift || 58) + Math.min(80, Math.abs(x2 - x1) * 0.18);
      var mx = (x1 + x2) / 2;
      svg.appendChild(path('M' + x1 + ' ' + y + ' Q' + mx + ' ' + (y - h) + ' ' + x2 + ' ' + y,
        { stroke: c, w: 2.6, fill: 'none' }));
      arrowEnd(svg, mx + (x2 - x1) * 0.18, y - h * 0.72, x2, y, c, 2.6);
      if (lab) svg.appendChild(txt(mx, y - h - 10, lab, { size: 20, fill: c, anchor: 'middle', num: false }));
    }
    function bracket(svg, x1, x2, y, h, lab, c){
      c = c || BRZ;
      seg(svg, x1, y, x1, y - h, { color: c, w: 2 }); seg(svg, x2, y, x2, y - h, { color: c, w: 2 });
      seg(svg, x1, y - h, x2, y - h, { color: c, w: 2 });
      svg.appendChild(txt((x1 + x2) / 2, y - h - 10, lab, { size: 19, fill: c, anchor: 'middle', num: false }));
    }
"""


def cover(ch, no, title_html, sub, sub2, stats, btns, cap, tags):
    st = ''.join('<div class="stat"><b>%s</b><span>%s</span></div>' % (a, b) for a, b in stats)
    bs = ''.join('<button data-go="%d">%s</button>' % (g, t) for g, t in btns)
    tg = ''.join('<span>%s</span>' % t for t in tags)
    return ('<div class="cover"><div class="cover-left">'
            '<div class="eyebrow">浙教版 · 2024 秋版 · 七年级上册 · 第 %s 章</div>'
            '<div class="cover-ch">%s 节</div><h1>%s</h1>'
            '<div class="cover-sub">%s</div>'
            '<div class="cover-sub" style="margin-top:6px;font-size:18px;color:var(--ink3);">%s</div>'
            '<div class="stats">%s</div><div class="cover-btns">%s</div></div>'
            '<div class="hero-frame"><img src="@image:img/hero.jpg" alt="折扇、圆规与几何草图的水墨插画">'
            '<div class="hero-tags">%s</div>'
            '<div class="hero-caption"><b>%s</b><em>AI 生成示意图，非实景照片</em></div>'
            '</div></div>') % (ch, no, title_html, sub, sub2, st, bs, tg, cap)


def explore(title, kicker, label, chips, foot, cards, height=''):
    """第 2 页：一个自绘交互图 + 三张侧栏卡。chips 为按钮文字列表。"""
    ch = ''.join('<button%s>%s</button>' % (' class="on"' if i == 0 else '', t) for i, t in enumerate(chips))
    h = (' style="height:%s"' % height) if height else ''
    side = ''.join(cards)
    return ('<div class="stage-grid"><div class="card">'
            '<div class="card-head"><h3>%s</h3><span class="sub" id="fig-sub">%s</span></div>'
            '<svg id="fig-svg"%s aria-label="%s"></svg>'
            '<div class="num-chips" id="fig-chips"></div>'
            '<div class="stage-foot" id="fig-foot">%s</div></div>'
            '<div class="side">%s</div></div>') % (title, kicker, h, label, foot, side)


def examples(blocks, side_cards, band=''):
    """blocks: [(标题, 副标, [(标号, 文本), ...]), ...]，第 3 页。"""
    out = []
    for i, (h, sub, rows) in enumerate(blocks):
        pad = '' if i == 0 else ' style="padding-top:8px;"'
        out.append('<div class="card-head"%s><h3>%s</h3><span class="sub">%s</span></div>'
                   '<div class="law">%s</div>' % (
                       pad, h, sub,
                       ''.join('<div class="law-item"><b>%s</b><span>%s</span></div>' % (k, v) for k, v in rows)))
    main = ('<div class="card">%s%s</div>' % (''.join(out), ('<div class="note-band">%s</div>' % band) if band else ''))
    return '<div class="p7-grid">%s<div class="side">%s</div></div>' % (main, ''.join(side_cards))


def summary(cmp_html, steps, note, mind, side_cards):
    """第 4 页：对比表/结构 + 步骤 + 知识结构条 + 侧栏。"""
    st = ''.join('<div class="step-line"><i>%d</i><div>%s</div></div>' % (i + 1, s) for i, s in enumerate(steps))
    inner = ('<div class="card">%s<div class="card-head" style="padding-top:6px;"><h3>操作步骤</h3>'
             '<span class="sub">照着做一遍</span></div>%s%s<div class="mind">%s</div></div>'
             % (cmp_html, st, ('<div class="note-band">%s</div>' % note) if note else '',
                ''.join('<span><b>%s</b>%s</span>' % (a, b) for a, b in mind)))
    return '<div class="p7-grid">%s<div class="side">%s</div></div>' % (inner, ''.join(side_cards))


def practice(items, side=None):
    """第 5 页：4 道点击揭示答案的练习。items: [(题干, 答案), ...]"""
    out = []
    for i, (q, a) in enumerate(items):
        out.append('<div class="qa"><div class="qs"><b>%d.</b> %s</div>'
                   '<button class="reveal">看答案</button><div class="ans">%s</div></div>' % (i + 1, q, a))
    return ('<div class="p7-grid"><div class="card">'
            '<div class="card-head"><h3>当堂练习</h3><span class="sub">先做，再点“看答案”</span></div>%s</div>'
            '<div class="side">%s</div></div>') % (''.join(out), ''.join(side or []))


def lesson(ch, no, short, title, js, pages):
    tabs = TABS
    return {'ch': ch, 'no': no, 'short': short, 'title': title, 'tabs': tabs, 'pages': pages, 'js': js}


def build(L):
    no, short = L['no'], L['short']
    head = HEAD.replace('<title>第6章 图形的初步知识 · 七年级上册数学互动课件</title>',
                        '<title>%s %s · 七年级上册数学互动课件</title>' % (no, short))
    head = head.replace('</head>', EXTRA_CSS + EXTRA + '</head>')
    body = (breadcrumb(L['ch'], '%s %s' % (no, short)) +
            '<div id="viewport"><div id="canvas">' +
            nav('第 %s 章 · %s %s' % (L['ch'], no, L['short']), L['short'], L['tabs']) +
            ''.join(L['pages']) + '</div></div>')
    js = PREFIX + FW_A + EXTRA_JS + L['js'] + FW_B
    raw = head + '\n<body>\n' + body + '\n' + js + '\n</body>\n</html>\n'
    src = os.path.join(ROOT, 'r%s_raw.html' % no)
    open(src, 'w', encoding='utf-8').write(raw)
    out = os.path.join(ROOT, '%s %s·互动课件.html' % (no, short))
    if os.path.exists(SKILL):
        subprocess.run(['python3', SKILL, src, '-o', out], check=True, capture_output=True)
    else:
        import shutil; shutil.copyfile(src, out)
    return out
