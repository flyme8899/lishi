# -*- coding: utf-8 -*-
"""第 6 章各课时互动课件的公共构建模块。"""
import os, subprocess, json, shutil

ROOT = os.path.dirname(os.path.abspath(__file__))
SKILL = os.environ.get('INLINE_PY') or os.path.join(ROOT, 'tools', 'inline.py')

HEAD = open(os.path.join(ROOT, 'head_base.html'), encoding='utf-8').read()
PREFIX = open(os.path.join(ROOT, 'prefix.txt'), encoding='utf-8').read()

EXTRA_CSS = """<style>
  .qa{padding:16px 2px 12px;border-top:1px dashed rgba(185,155,107,.4);}
  .qa:first-child{border-top:0;padding-top:4px;}
  .qa .qs{font-size:21px;line-height:1.65;color:#2B2620;}
  .qa .qs b{color:#7A4FA3;font-weight:600;}
  .qa .reveal{margin-top:10px;border:1px solid rgba(122,79,163,.42);background:rgba(122,79,163,.08);
    color:#7A4FA3;border-radius:999px;padding:10px 20px;min-height:44px;font-size:15px;cursor:pointer;letter-spacing:.5px;
    transition:transform .16s,box-shadow .16s,background .16s;}
  .qa .reveal:hover{background:rgba(122,79,163,.14);}
  @media (hover:hover) and (min-width:769px){.qa .reveal:hover{transform:translateY(-2px);box-shadow:0 10px 22px rgba(90,70,40,.12);}}
  .qa .ans{display:none;margin-top:10px;font-size:19px;color:#3E6B5B;line-height:1.7;}
  .qa .ans.on{display:block;}
  .q-hero{font-size:29px;line-height:1.7;color:#2B2620;letter-spacing:.3px;}
  .q-hero em{color:#7A4FA3;font-style:normal;font-weight:700;}
  .sub-q{font-size:19px;color:#5A5242;line-height:1.8;margin-top:10px;}
  .num-big{font-size:56px;line-height:1;color:#7A4FA3;font-family:Georgia,"Times New Roman",serif;}
  .law-item{font-size:18px;line-height:1.8;}
  .law-item b{margin-right:12px;}
  .warn>div span{font-size:17.5px;line-height:1.75;}
  .warn>div{margin-bottom:2px;}
  .mini-note{font-size:16.5px;line-height:1.7;}
  .note-band{font-size:18px;line-height:1.75;}
  .cmp th,.cmp td{font-size:17px;padding:11px 14px;}
  .kp-list div{justify-content:flex-start;gap:14px;}
  .kp-list div span{margin-left:0;}
  .kp-wide{display:grid;grid-template-columns:1fr 1fr;column-gap:48px;}
  @media (max-width:768px){
    .qa{padding:14px 14px 12px;}
    .qa .qs{font-size:18px;line-height:1.65;}
    .qa .reveal{min-height:48px;padding:12px 20px;font-size:16px;}
    .qa .ans{font-size:17px;}
    .q-hero{font-size:21px;line-height:1.65;}
    .sub-q{font-size:16px;}
    .num-big{font-size:42px;}
    .law-item{font-size:17px;}
    .warn>div span{font-size:15.5px;}
    .mini-note{font-size:14.5px;}
    .note-band{font-size:16px;}
    .cmp th,.cmp td{font-size:15px;padding:8px 6px;}
    .kp-wide{grid-template-columns:1fr;column-gap:0;}
  }
</style>"""

FW_A = r"""
    /* ================= 框架 ================= */
    var canvas = $('#canvas'), page = 0, TOTAL = 6;
    var INK = '#2B2620', INK2 = '#5A5242', INK3 = '#8B8170', RED = '#7A4FA3',
        BRZ = '#A9793F', JADE = '#3E6B5B', BLUE = '#3E6378', LN = '#DACDB2', PAPER = '#FBF5E8';
    var ST = { k: 0, qi: 0, ans: [] };

    function scaleCanvas(){
      if (window.innerWidth <= 768) { canvas.style.transform = 'none'; return; }
      var s = Math.min(window.innerWidth / 1920, (window.innerHeight - 44) / 1080);
      canvas.style.transform = 'translate(' + Math.round((window.innerWidth - 1920 * s) / 2) + 'px,' +
        Math.round((window.innerHeight - 44 - 1080 * s) / 2) + 'px) scale(' + s + ')';
    }
    function go(i){
      page = clamp(i, 0, TOTAL - 1);
      $$('.page').forEach(function(p, k){ p.classList.toggle('on', k === page); });
      $$('#tabs button').forEach(function(b, k){ b.classList.toggle('on', k === page); });
      $('#pg-now').textContent = (page + 1) + ' / ' + TOTAL;
      draw();
      barAll();
      if (typeof refreshRadMetrics === 'function') refreshRadMetrics();
    }
    function draw(){
      if (page === 1 && typeof drawFig === 'function') drawFig();
      else if (page === 2 && typeof drawEx === 'function') drawEx();
      else if (page === 5) drawQuiz();
    }
    $$('#tabs button').forEach(function(b){ b.addEventListener('click', function(){ go(+b.dataset.p); }); });
    $$('.cover-btns button').forEach(function(b){ b.addEventListener('click', function(){ go(+b.dataset.go); }); });
    $('#pg-prev').addEventListener('click', function(){ go(page - 1); });
    $('#pg-next').addEventListener('click', function(){ go(page + 1); });
    $('#pg-full').addEventListener('click', function(){
      if (!document.fullscreenElement) { if (document.documentElement.requestFullscreen) document.documentElement.requestFullscreen(); }
      else if (document.exitFullscreen) document.exitFullscreen();
    });
    window.addEventListener('resize', function(){ scaleCanvas(); draw(); });
    document.addEventListener('keydown', function(e){
      if (e.target && /INPUT|TEXTAREA/.test(e.target.tagName)) return;
      if (e.key === 'ArrowRight' || e.key === 'PageDown' || e.key === ' ') { e.preventDefault(); go(page + 1); }
      if (e.key === 'ArrowLeft' || e.key === 'PageUp') { e.preventDefault(); go(page - 1); }
    });
    $$('.reveal').forEach(function(b){
      b.addEventListener('click', function(){
        var a = b.parentNode.querySelector('.ans');
        if (!a) return;
        var on = a.classList.toggle('on');
        b.textContent = on ? '收起答案' : '点这里看答案';
      });
    });

    /* ================= 几何小件 ================= */
    var D2R = Math.PI / 180;
    function pt(cx, cy, r, deg){ return { x: cx + r * Math.cos(deg * D2R), y: cy - r * Math.sin(deg * D2R) }; }
    function arcD(cx, cy, r, a1, a2){
      var p1 = pt(cx, cy, r, a1), p2 = pt(cx, cy, r, a2);
      var large = (a2 - a1) > 180 ? 1 : 0;
      return 'M' + p1.x + ',' + p1.y + ' A' + r + ',' + r + ' 0 ' + large + ' 0 ' + p2.x + ',' + p2.y;
    }
    function sectorD(cx, cy, r1, r2, a1, a2){
      var i1 = pt(cx, cy, r1, a1), i2 = pt(cx, cy, r1, a2),
          o1 = pt(cx, cy, r2, a1), o2 = pt(cx, cy, r2, a2);
      var large = (a2 - a1) > 180 ? 1 : 0;
      return 'M' + i1.x + ',' + i1.y + ' L' + o1.x + ',' + o1.y +
        ' A' + r2 + ',' + r2 + ' 0 ' + large + ' 0 ' + o2.x + ',' + o2.y +
        ' L' + i2.x + ',' + i2.y +
        ' A' + r1 + ',' + r1 + ' 0 ' + large + ' 1 ' + i1.x + ',' + i1.y + ' Z';
    }
    function seg(svg, x1, y1, x2, y2, o){
      o = o || {};
      svg.appendChild(line(x1, y1, x2, y2, { stroke: o.color || INK, w: o.w || 3, dash: o.dash, cap: 'round' }));
    }
    function arrowEnd(svg, x1, y1, x2, y2, color, w){
      var a = Math.atan2(y2 - y1, x2 - x1), L = 13;
      svg.appendChild(path('M' + (x2 - L * Math.cos(a - 0.42)) + ',' + (y2 - L * Math.sin(a - 0.42)) +
        ' L' + x2 + ',' + y2 + ' L' + (x2 - L * Math.cos(a + 0.42)) + ',' + (y2 - L * Math.sin(a + 0.42)),
        { stroke: color || INK, w: w || 3, fill: 'none' }));
    }
    function dotP(svg, x, y, name, dx, dy, color){
      svg.appendChild(circle(x, y, 6.5, { fill: color || RED, stroke: '#FFFCF4', w: 2 }));
      if (name) svg.appendChild(txt(x + (dx || 0), y + (dy || 0), name, { size: 22, fill: INK, weight: 600 }));
    }
    function tag(svg, cx, cy, str, color){
      var w = measureW(str, { size: 19 }) + 26;
      svg.appendChild(rect(cx - w / 2, cy - 20, w, 40, { rx: 20, fill: 'rgba(255,250,238,.92)', stroke: color || RED, w: 1.4 }));
      svg.appendChild(txt(cx, cy + 7, str, { size: 19, fill: color || RED, num: false }));
    }
    function rightMark(svg, x, y, sx, sy, size){
      svg.appendChild(path('M' + (x + sx * (size || 26)) + ',' + y + ' L' + (x + sx * (size || 26)) + ',' + (y + sy * (size || 26)) +
        ' L' + x + ',' + (y + sy * (size || 26)), { stroke: RED, w: 2.2, fill: 'none' }));
    }

    /* ================= 课堂小测 ================= */
    function drawQuiz(){
      var stem = $('#q-stem'); if (!stem) return;
      var q = QUIZ[ST.qi], picked = ST.ans[ST.qi];
      $('#q-kp').textContent = q.kp;
      stem.textContent = '第 ' + (ST.qi + 1) + ' 题　' + q.stem;
      var box = $('#q-opts');
      box.textContent = '';
      var L = ['A', 'B', 'C', 'D'];
      q.opts.forEach(function(t, i){
        var b = document.createElement('button');
        b.className = 'opt';
        if (picked >= 0) {
          if (i === q.ans) b.classList.add('ok');
          else if (i === picked) b.classList.add('no');
        }
        var ic = document.createElement('i');
        ic.textContent = L[i];
        var sp = document.createElement('span');
        sp.textContent = t;
        b.appendChild(ic); b.appendChild(sp);
        b.addEventListener('click', function(){
          if (ST.ans[ST.qi] >= 0) return;
          ST.ans[ST.qi] = i;
          drawQuiz();
        });
        box.appendChild(b);
      });
      var ex = $('#q-explain');
      if (picked >= 0) {
        ex.querySelector('p').textContent = q.exp;
        ex.classList.toggle('bad', picked !== q.ans);
      } else {
        ex.querySelector('p').textContent = '先独立作答，再点选项看解析。';
        ex.classList.remove('bad');
      }
      var done = 0, right = 0;
      ST.ans.forEach(function(a, i){
        if (a >= 0) { done++; if (a === QUIZ[i].ans) right++; }
      });
      $('#q-score').textContent = right * 25;
      $('#q-count').textContent = done + ' / 4';
      var dots = $('#q-dots');
      if (!dots.dataset.built) {
        dots.dataset.built = '1';
        for (var i = 0; i < 4; i++) {
          var d = document.createElement('i');
          d.textContent = i + 1;
          (function(idx){
            d.addEventListener('click', function(){ ST.qi = idx; drawQuiz(); });
          })(i);
          dots.appendChild(d);
        }
      }
      $$('#q-dots i').forEach(function(d, i){
        d.className = ST.ans[i] < 0 ? '' : (ST.ans[i] === QUIZ[i].ans ? 'ok' : 'no');
        d.classList.toggle('cur', i === ST.qi);
      });
      var lv = '';
      if (done === 0) lv = '开始作答后给出分档评价';
      else if (right * 25 < 60) lv = '当前 ' + right * 25 + ' 分：需要巩固，回看本课例题';
      else if (right * 25 < 80) lv = '当前 ' + right * 25 + ' 分：基本掌握，重点补错题';
      else lv = '当前 ' + right * 25 + ' 分：熟练，可以进入下一课';
      $('#q-level').textContent = lv;
      $$('#q-band div').forEach(function(d){
        var b = d.dataset.b;
        var on = done > 0 && ((b === 'low' && right * 25 < 60) || (b === 'mid' && right * 25 >= 60 && right * 25 < 80) || (b === 'high' && right * 25 >= 80));
        d.classList.toggle('on', on);
      });
    }
    if ($('#q-next')) {
      $('#q-next').addEventListener('click', function(){ ST.qi = Math.min(3, ST.qi + 1); drawQuiz(); });
      $('#q-prev').addEventListener('click', function(){ ST.qi = Math.max(0, ST.qi - 1); drawQuiz(); });
      $('#q-reset').addEventListener('click', function(){ ST.ans = []; ST.qi = 0; for (var k = 0; k < QUIZ.length; k++) ST.ans.push(-1); drawQuiz(); });
    }
"""

FW_B = r"""
    /* ================= 启动 ================= */
    function buildChips(sel, arr, cur, cb){
      var box = $(sel);
      if (!box || box.dataset.built) return;
      box.dataset.built = '1';
      arr.forEach(function(t, k){
        var b = document.createElement('button');
        b.textContent = t;
        if (k === cur) b.className = 'on';
        b.addEventListener('click', function(){
          cb(k);
          $$(sel + ' button').forEach(function(x, j){ x.classList.toggle('on', j === k); });
        });
        box.appendChild(b);
      });
    }
    if (typeof QUIZ !== 'undefined') { ST.ans = []; for (var _q = 0; _q < QUIZ.length; _q++) ST.ans.push(-1); }
    scaleCanvas();
    fixRadDom();
    if (typeof initChips === 'function') initChips();
    go(0);
  })();
  </script>
  """



CHAPTER_NAMES = {1: '有理数', 2: '有理数的运算', 3: '实数', 4: '代数式',
                 5: '一元一次方程', 6: '图形的初步知识'}


def breadcrumb(ch, lesson_label):
    """统一瘦面包屑：初中三年 | 门户 / 数学 / 第N章·章名 / 课时。
    课时页位于 math/source/，故门户=../../、数学主页=../、本章=../#unit-N。
    target=_top 使其在主页 iframe 内打开时也能跳出。"""
    name = CHAPTER_NAMES.get(ch, '')
    return ('<nav class="crumb" aria-label="面包屑">'
            '<a class="home" href="../../" target="_top">初中三年</a>'
            '<a href="../../" target="_top">门户</a><span class="sep">/</span>'
            '<a href="../" target="_top">数学</a><span class="sep">/</span>'
            '<a href="../#unit-%s" target="_top">第%s章 · %s</a><span class="sep">/</span>'
            '<span class="cur">%s</span><span class="sp"></span>'
            '<span class="meta">七年级上册 · 浙教版</span></nav>' % (ch, ch, name, lesson_label))

# ---------------- HTML 片段 ----------------
def law(items):
    out = []
    for b, h in items:
        out.append('<div class="law-item"><b>%s</b><span>%s</span></div>' % (b, h))
    return '<div class="law">' + ''.join(out) + '</div>'


def warn(items):
    out = []
    for b, h in items:
        out.append('<div><i>%s</i><span>%s</span></div>' % (b, h))
    return '<div class="warn">' + ''.join(out) + '</div>'


def card(h, sub, inner, note=None, attr=''):
    head = '<div class="card-head"><h3>%s</h3><span class="sub">%s</span></div>' % (h, sub)
    note = ('<div class="mini-note">%s</div>' % note) if note else ''
    return '<div class="card" %s>%s%s%s</div>' % (attr, head, inner, note)


def bar(title, desc, chips):
    acts = ''.join('<span class="chip">%s</span>' % c for c in chips)
    return ('<div class="bar"><span class="mark"></span><h2>%s</h2>'
            '<span class="desc">%s</span><div class="acts">%s</div></div>' % (title, desc, acts))


def page(i, inner, on=False):
    return '<section class="page%s" id="p%d">%s</section>' % (' on' if on else '', i, inner)


def cover(no, title_html, sub, sub2, stats, btns, cap, tags):
    st = ''.join('<div class="stat"><b>%s</b><span>%s</span></div>' % (a, b) for a, b in stats)
    bs = ''.join('<button data-go="%d">%s</button>' % (g, t) for g, t in btns)
    tg = ''.join('<span>%s</span>' % t for t in tags)
    return ('<div class="cover"><div class="cover-left">'
            '<div class="eyebrow">浙教版 · 2024 秋版 · 七年级上册 · 第 6 章</div>'
            '<div class="cover-ch">6.%s 节</div><h1>%s</h1>'
            '<div class="cover-sub">%s</div>'
            '<div class="cover-sub" style="margin-top:6px;font-size:18px;color:var(--ink3);">%s</div>'
            '<div class="stats">%s</div><div class="cover-btns">%s</div></div>'
            '<div class="hero-frame"><img src="@image:img/hero.jpg" alt="折扇、圆规与几何草图的水墨插画">'
            '<div class="hero-tags">%s</div>'
            '<div class="hero-caption"><b>%s</b><em>AI 生成示意图，非实景照片</em></div>'
            '</div></div>') % (no, title_html, sub, sub2, st, bs, tg, cap)


def nav(brand_title, short, tabs):
    btns = ''.join('<button data-p="%d">%s</button>' % (i, t) for i, t in enumerate(tabs))
    return ('<div class="nav"><div class="brand"><div class="logo">数</div>'
            '<div><b>%s</b><small>浙教版 · 七年级上册</small></div></div>'
            '<div class="tabs" id="tabs">%s</div>'
            '<div class="pager"><button id="pg-prev" aria-label="上一页">‹</button>'
            '<span id="pg-now">1 / 6</span><button id="pg-next" aria-label="下一页">›</button>'
            '<button id="pg-full" aria-label="全屏" style="font-size:13px;padding:0 10px;">全屏</button>'
            '</div></div>' % (brand_title, btns))


def quiz_page(kp_items, guide, review):
    """kp_items: [(考点, 小节)]，guide/review: [str]"""
    kp = ''.join('<div><b>%s</b><span>%s</span></div>' % (a, b) for a, b in kp_items)
    gd = ''.join('<div><i>·</i><span>%s</span></div>' % s for s in guide)
    rv = ''.join('<div><i>·</i><span>%s</span></div>' % s for s in review)
    inner = (
        '<div class="p6-grid"><div class="q-col">'
        '<div class="card q-card"><div class="q-meta"><span id="q-kp">考点</span></div>'
        '<div class="q-stem" id="q-stem">题目</div>'
        '<div class="q-body"><div class="options" id="q-opts"></div>'
        '<div class="q-explain" id="q-explain"><div class="tag">解析</div>'
        '<p>选一个选项，这里会给出判断依据。</p></div></div>'
        '<div class="q-target"><span><b>了解</b>本课概念</span><span><b>理解</b>本课算理</span><span><b>掌握</b>本课方法</span></div>'
        '</div>'
        '<div class="card"><div class="card-head" style="padding-bottom:4px;"><h3>本课考点清单</h3>'
        '<span class="sub">四道题逐条对应，错哪条补哪条</span></div>'
        '<div class="kp-list">%s</div></div></div>'
        '<div class="card q-side"><div class="card-head"><h3>本次得分</h3><span class="sub" id="q-count">0 / 4</span></div>'
        '<div class="score"><b id="q-score">0</b><span>分（每题 25 分）</span></div>'
        '<div class="dots" id="q-dots"></div>'
        '<div class="level" id="q-level">开始作答后给出分档评价</div>'
        '<div class="band" id="q-band"><div data-b="low"><b>0—59 分</b>需要巩固：回看本课例题</div>'
        '<div data-b="mid"><b>60—79 分</b>基本掌握：重点补错题</div>'
        '<div data-b="high"><b>80—100 分</b>熟练：可以进入下一课</div></div>'
        '<div class="card-head" style="padding-top:0;"><h3>自测建议</h3><span class="sub">做完再看解析</span></div>'
        '<div class="q-guide">%s</div>'
        '<div class="card-head" style="padding-top:0;"><h3>错题回看</h3><span class="sub">按考点定位</span></div>'
        '<div class="q-guide" style="padding-bottom:4px;">%s</div>'
        '<div class="q-nav"><button class="btn" id="q-prev">上一题</button>'
        '<button class="btn primary" id="q-next">下一题</button>'
        '<button class="btn" id="q-reset" style="margin-left:auto;">重新开始</button></div>'
        '</div></div>' % (kp, gd, rv))
    return inner


def build(lesson):
    """lesson dict: no, title, short, desc, tabs, p0..p5(html inner), js"""
    title = lesson['title']
    head = HEAD.replace('<title>第6章 图形的初步知识 · 七年级上册数学互动课件</title>',
                        '<title>6.%s %s · 七年级上册数学互动课件</title>' % (lesson['no'], title))
    head = head.replace('</head>', EXTRA_CSS + '</head>')
    body = (breadcrumb(6, '6.%s %s' % (lesson['no'], lesson['short'])) +
            '<div id="viewport"><div id="canvas">' +
            nav('第 6 章 · 6.%s %s' % (lesson['no'], lesson['short']), lesson['short'], lesson['tabs']) +
            ''.join(lesson['pages']) +
            '</div></div>')
    js = PREFIX + FW_A + lesson['js'] + FW_B
    raw = head + '\n<body>\n' + body + '\n' + js + '\n</body>\n</html>\n'
    n = lesson['no']
    src = os.path.join(ROOT, 'l%s_raw.html' % n)
    open(src, 'w', encoding='utf-8').write(raw)
    out = os.path.join(ROOT, '6.%s %s·互动课件.html' % (n, lesson['short']))
    if os.path.exists(SKILL):
        subprocess.run(['python3', SKILL, src, '-o', out], check=True, capture_output=True)
    else:
        shutil.copyfile(src, out)
    return out
