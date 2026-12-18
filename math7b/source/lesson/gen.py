# -*- coding: utf-8 -*-
"""七下单课时生成器：每课用一份数据表描述 6 页内容（导入 / 探究 / 例题 / 归纳 / 练习 / 小测）。"""
import json
from core import *

RENDER = r"""
    var SCENE_FN = {};
    function drawItems(svg, W, H, items){
      function add(e){ svg.appendChild(e); }
      items.forEach(function(o){
        var t = o.t;
        if (t === 'seg'){
          add(line(o.x1, o.y1, o.x2, o.y2, { stroke: o.c || INK, w: o.w || 3, dash: o.dash || '' }));
          if (o.lab){
            var lx = (o.lx !== undefined) ? o.lx : (o.x1 + o.x2) / 2;
            var ly = (o.ly !== undefined) ? o.ly : (o.y1 + o.y2) / 2 - 10;
            add(txt(lx, ly, o.lab, { size: o.fs || 21, fill: o.lc || INK, anchor: o.a || 'middle', weight: o.bold === false ? 400 : 600, num: false }));
          }
        } else if (t === 'arrow'){
          add(line(o.x1, o.y1, o.x2, o.y2, { stroke: o.c || INK, w: o.w || 3 }));
          arrowEnd(svg, o.x1, o.y1, o.x2, o.y2, o.c || INK, o.w || 3);
        } else if (t === 'arrowEnd'){
          arrowEnd(svg, o.x1, o.y1, o.x2, o.y2, o.c || INK, o.w || 3);
        } else if (t === 'txt'){
          add(txt(o.x, o.y, o.s, { size: o.fs || 21, fill: o.c || INK, anchor: o.a || 'middle', weight: o.bold === false ? 400 : 600, num: false }));
        } else if (t === 'dot'){
          add(circle(o.x, o.y, o.r || 6.5, { fill: o.c || RED, stroke: '#FFFCF4', w: 2 }));
        } else if (t === 'rect'){
          add(rect(o.x, o.y, o.w, o.h, { rx: o.rx || 4, fill: o.fill || 'rgba(62,107,91,.06)', stroke: o.c || 'rgba(120,100,70,.45)', w: o.w2 || 2, dash: o.dash || '' }));
        } else if (t === 'box'){
          var bw = o.w || 220, bh = o.h || 56;
          add(rect(o.x - bw / 2, o.y - bh / 2, bw, bh, { rx: o.rx || 9, fill: o.fill || 'rgba(255,250,238,.96)', stroke: o.c || 'rgba(120,100,70,.5)', w: o.w2 || 1.8 }));
          add(txt(o.x, o.y + (o.fs || 22) * 0.36, o.s, { size: o.fs || 22, fill: o.tc || o.c || INK, anchor: 'middle', weight: 600, num: false }));
        } else if (t === 'arc'){
          add(path(arcD(o.cx, o.cy, o.r, o.a1, o.a2), { stroke: o.c || RED, w: o.w || 2.6, fill: 'none' }));
          if (o.lab){
            var m = (o.a1 + o.a2) / 2 * D2R, lr = o.lr || o.r + 26;
            add(txt(o.cx + lr * Math.cos(m), o.cy - lr * Math.sin(m) + 7, o.lab, { size: o.fs || 20, fill: o.lc || o.c || RED, anchor: 'middle', weight: 600, num: false }));
          }
        } else if (t === 'right'){
          rightMark(svg, o.x, o.y, o.sx || 1, o.sy || -1, o.s || 24);
        } else if (t === 'poly'){
          var d = 'M' + o.pts.map(function(p){ return p[0] + ',' + p[1]; }).join(' L') + (o.open ? '' : ' Z');
          add(path(d, { stroke: o.c || INK, w: o.w || 2.4, fill: o.fill || 'none', dash: o.dash || '' }));
        } else if (t === 'path'){
          add(path(o.d, { stroke: o.c || INK, w: o.w || 2.6, fill: o.fill || 'none', dash: o.dash || '' }));
        } else if (t === 'sector'){
          add(path(sectorD(o.cx, o.cy, o.r1 || 0, o.r2 || o.r, o.a1, o.a2), { fill: o.fill, stroke: o.stroke || '#FFFDF6', w: o.w || 2 }));
        } else if (t === 'frac'){
          var fs = o.fs || 28, wn = measureW(o.num, { size: fs }), wd = measureW(o.den, { size: fs }), fw = Math.max(wn, wd) + 18;
          add(txt(o.x, o.y - 8, o.num, { size: fs, fill: o.c || INK, anchor: 'middle', weight: 600, num: false }));
          add(line(o.x - fw / 2, o.y, o.x + fw / 2, o.y, { stroke: o.c || INK, w: 2.2 }));
          add(txt(o.x, o.y + fs + 2, o.den, { size: fs, fill: o.c || INK, anchor: 'middle', weight: 600, num: false }));
        } else if (t === 'brace'){
          bracket(svg, o.x1, o.x2, o.y, o.h || 50, o.lab, o.c);
        }
      });
    }
    function scen(svg, W, H, s){
      if (s.fn && SCENE_FN[s.fn]) { SCENE_FN[s.fn](svg, W, H, s); return; }
      if (s.items){
        drawItems(svg, W, H, s.items);
        if (s.badge) svg.appendChild(txt(W - 24, 30, s.badge, { size: 18, fill: INK3, anchor: 'end', num: false }));
        return;
      }
      var n = null;
      if (s.axis){
        var a = s.axis;
        n = nl(svg, W, H, { min: a.min, max: a.max, step: a.step || 1, y: Math.round(H * (a.y || 0.62)) });
        if (a.tag) svg.appendChild(txt(W - 26, 26, a.tag, { size: 17, fill: INK3, anchor: 'end', num: false }));
      }
      (s.bars || []).forEach(function(b){
        var y = H * b.y, x1 = W * b.x1, x2 = W * b.x2;
        seg(svg, x1, y, x2, y, { color: b.c || BRZ, w: b.w || 3 });
        if (b.lab) svg.appendChild(txt((x1 + x2) / 2, y - 10, b.lab, { size: 18, fill: b.c || BRZ, anchor: 'middle', num: false }));
      });
      (s.sq || []).forEach(function(q){
        var x = W * q.x, y = H * q.y, w = q.w || 120;
        svg.appendChild(rect(x, y, w, w, { rx: 3, fill: q.fill || 'rgba(62,107,91,.06)', stroke: q.c || JADE, w: 2 }));
        if (q.area) svg.appendChild(txt(x + w / 2, y + w / 2 + 10, q.area, { size: 26, fill: q.c || JADE, anchor: 'middle', num: false }));
        if (q.side) svg.appendChild(txt(x + w / 2, y + w + 30, q.side, { size: 21, fill: INK2, anchor: 'middle', num: false }));
      });
      (s.jumps || []).forEach(function(j){ jump(svg, n, j.a, j.b, j.c || RED, j.lab, j.lift || 62); });
      (s.pts || []).forEach(function(p){ nlPt(svg, n, p.v, p.lab, p.c || RED, p.open, p.dy); });
      (s.boxes || []).forEach(function(b){
        var x = W * (b.x || 0.5) + (b.dx || 0), y = H * (b.y || 0.2) + (b.dy || 0), w = b.w || 200, h = b.h || 54;
        svg.appendChild(rect(x - w / 2, y - h / 2, w, h, { rx: 8, fill: b.fill || 'rgba(255,250,238,.96)', stroke: b.c || 'rgba(120,100,70,.45)', w: 1.4 }));
        svg.appendChild(txt(x, y + 9, b.t, { size: b.fs || 21, fill: b.c || INK, anchor: 'middle', num: false }));
      });
      (s.links || []).forEach(function(l){
        svg.appendChild(line(W * l.x1, H * l.y1, W * l.x2, H * l.y2, { stroke: 'rgba(120,100,70,.5)', w: 1.6 }));
      });
      (s.arrows || []).forEach(function(l){
        arrowEnd(svg, W * l.x1, H * l.y1, W * l.x2, H * l.y2, l.c || INK3, 2.2);
      });
      (s.brackets || []).forEach(function(b){
        bracket(svg, W * b.x1, W * b.x2, H * b.y, b.h || 60, b.lab, b.c);
      });
      (s.texts || []).forEach(function(t){
        svg.appendChild(txt(W * (t.x || 0.5), H * (t.y || 0.1) + (t.dy || 0), t.t,
          { size: t.fs || 19, fill: t.c || INK2, anchor: t.a || 'middle', num: false }));
      });
    }
"""


def build_spec(d):
    ch, no, short = d['ch'], d['no'], d['short']
    P0 = page(0, cover(ch, no, d['cover1'], d['lead'], d['sub2'],
                       [tuple(s) for s in d['stats']],
                       [(1, '开始：看情境'), (4, '练习：算一算'), (5, '小测：当堂检测')],
                       d['cap'], d['tags'],
                       img=d.get('img', 'img/hero_ch%d.jpg' % ch),
                       alt=d.get('alt', '水彩插画')), on=True)
    P1 = page(1, bar(d['bar1'], d['bar1sub'], ['%s 节 · <b>%s</b>' % (no, d['bar1tag']), '点按钮换一换']) + explore(
        d['figtitle'], d['figsub'], d.get('figlabel', d['figtitle'] + '示意图'), d['chips'], d['foot'],
        [card(*c[:4]) for c in d['cards']]))
    P2 = page(2, bar('例题精讲', d.get('exsub', '先看思路，再动笔'), ['%s 节 · <b>例题</b>' % no, '先做后看']) + examples(
        [(e[0], e[1], e[2]) for e in d['ex']], [card(*c[:4]) for c in d['excards']], band=d['band']))
    P3 = page(3, bar('归纳整理', d.get('sumsub', '对照着记'), ['%s 节 · <b>归纳</b>' % no, '对照记忆']) + summary(
        d['cmp'], d['steps'], d['note'], d['mind'], [card(*c[:4]) for c in d['sumcards']]))
    P4 = page(4, bar('当堂练习', d.get('prasub', '四道题，逐个过关'), ['%s 节 · <b>练习</b>' % no, '点“看答案”核对']) + practice(
        d['pra'], [card(*c[:4]) for c in d['pracards']]))
    P5 = page(5, bar('当堂小测', '四题，每题 25 分', ['%s 节 · <b>小测</b>' % no, '选完即判']) + quiz_page(
        d['quizkp'], d['guide'], d['review']))
    qz = json.dumps([{'kp': q[0], 'stem': q[1], 'opts': q[2], 'ans': q[3], 'exp': q[4]} for q in d['quiz']], ensure_ascii=False)
    scenes = json.dumps(d['scenes'], ensure_ascii=False)
    js = (RENDER + '\n    function barAll(){}\n' + d.get('extra_js', '') + '\n    var QUIZ = ' + qz + ';\n    var SC = ' + scenes + ';\n'
          '    function drawFig(){\n'
          '      var svg = $(\'#fig-svg\'); if (!svg) return;\n'
          '      var v = view(svg, 1200), W = v.W, H = v.H;\n'
          '      scen(svg, W, H, SC[ST.k]);\n'
          '      var s = $(\'#fig-sub\'), f = $(\'#fig-foot\');\n'
          '      if (s) s.textContent = SC[ST.k].sub || \'\';\n'
          '      if (f) f.textContent = SC[ST.k].foot || \'\';\n'
          '    }\n'
          '    function initChips(){\n'
          '      buildChips(\'#fig-chips\', ' + json.dumps(d['chips'], ensure_ascii=False) + ', ST.k, function(k){ ST.k = k; drawFig(); barAll(); });\n' + '    }\n')
    return lesson(ch, no, short, d['short'], js, [P0, P1, P2, P3, P4, P5], logo=d.get('logo', '数'))


def card(h, sub, items, note='', attr=''):
    from core import law, card as _card
    if isinstance(items, str):
        items = [('·', items)] if items else []
    return _card(h, sub, law(items), note)