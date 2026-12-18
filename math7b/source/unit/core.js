/* ================= 框架（七下整章课件通用） ================= */
var NS = 'http://www.w3.org/2000/svg';
var NUMF = 'Georgia,"Times New Roman",serif';
var SANSF = '"Noto Sans CJK SC","Source Han Sans SC","PingFang SC","Microsoft YaHei",sans-serif';
var INK = '#1F1B14', INK2 = '#5A5242', INK3 = '#8B8170', RED = '#A8402D', RED2 = '#C2563F',
    BRZ = '#A9793F', GOLD = '#C6A15B', JADE = '#3E6B5B', BLUE = '#3E6378', LN = '#DACDB2', LN2 = '#C7B493',
    PAPER = '#FBF5E8', SOFT_RED = '#F3E0D7', SOFT_JADE = '#DFEDE4', SOFT_BLUE = '#DFEAF0', SOFT_GOLD = '#F4E7CA';
var M = '−';

function $(s, r){ return (r || document).querySelector(s); }
function $$(s, r){ return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
function el(tag, attrs, parent){
  var e = document.createElementNS(NS, tag);
  if (attrs) for (var k in attrs) { if (attrs[k] !== null && attrs[k] !== undefined) e.setAttribute(k, attrs[k]); }
  if (parent) parent.appendChild(e);
  return e;
}
function txt(x, y, str, o){
  o = o || {};
  var a = { x: x, y: y, 'text-anchor': o.anchor || 'middle', 'font-size': o.size || 22, fill: o.fill || INK2 };
  if (o.weight) a['font-weight'] = o.weight;
  if (o.op != null) a.opacity = o.op;
  if (o.num) a['font-family'] = NUMF;
  if (o.italic) a['font-style'] = 'italic';
  if (o.ls) a['letter-spacing'] = o.ls;
  var t = el('text', a);
  t.textContent = str;
  if (o.parent) o.parent.appendChild(t); else if (activeSvg) activeSvg.appendChild(t);
  return t;
}
function line(x1, y1, x2, y2, o){
  o = o || {};
  var a = { x1: x1, y1: y1, x2: x2, y2: y2, stroke: o.stroke || LN2, 'stroke-width': o.w || 1.6 };
  if (o.dash) a['stroke-dasharray'] = o.dash;
  if (o.cap) a['stroke-linecap'] = o.cap;
  if (o.op != null) a.opacity = o.op;
  var e = el('line', a);
  if (o.parent) o.parent.appendChild(e); else if (activeSvg) activeSvg.appendChild(e);
  return e;
}
function rect(x, y, w, h, o){
  o = o || {};
  var a = { x: x, y: y, width: w, height: h, fill: o.fill || 'none', stroke: o.stroke || 'none', 'stroke-width': o.w || 1.5 };
  if (o.rx) a.rx = o.rx;
  if (o.dash) a['stroke-dasharray'] = o.dash;
  if (o.op != null) a.opacity = o.op;
  var e = el('rect', a);
  if (o.parent) o.parent.appendChild(e); else if (activeSvg) activeSvg.appendChild(e);
  return e;
}
function circle(cx, cy, r, o){
  o = o || {};
  var a = { cx: cx, cy: cy, r: r, fill: o.fill || 'none', stroke: o.stroke || 'none', 'stroke-width': o.w || 2 };
  if (o.op != null) a.opacity = o.op;
  if (o.dash) a['stroke-dasharray'] = o.dash;
  var e = el('circle', a);
  if (o.parent) o.parent.appendChild(e); else if (activeSvg) activeSvg.appendChild(e);
  return e;
}
function path(d, o){
  o = o || {};
  var a = { d: d, fill: o.fill || 'none', stroke: o.stroke || 'none', 'stroke-width': o.w || 2 };
  if (o.dash) a['stroke-dasharray'] = o.dash;
  if (o.op != null) a.opacity = o.op;
  if (o.cap) a['stroke-linecap'] = o.cap;
  if (o.join) a['stroke-linejoin'] = o.join;
  var e = el('path', a);
  if (o.parent) o.parent.appendChild(e); else if (activeSvg) activeSvg.appendChild(e);
  return e;
}
function fmt(v){
  var s = String(Math.round(v * 1000) / 1000);
  if (s.indexOf('.') >= 0) s = s.replace(/\.?0+$/, '');
  if (s === '-0') s = '0';
  return s.replace('-', M);
}
function clamp(v, a, b){ return v < a ? a : v > b ? b : v; }
var activeSvg = null;
function view(svg, baseW){
  var r = svg.getBoundingClientRect();
  var W = baseW || 1800;
  var H = (r.width > 40 && r.height > 40) ? Math.round(W * r.height / r.width) : Math.round(W * 0.3);
  svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H);
  svg.textContent = '';
  activeSvg = svg;
  return { W: W, H: H };
}

/* ================= 几何小件 ================= */
function pt(cx, cy, r, deg){ var a = deg * Math.PI / 180; return { x: cx + r * Math.cos(a), y: cy + r * Math.sin(a) }; }
/* 圆弧：deg 以屏幕坐标计（0° 向右，90° 向下，逆时针为负） */
function arc(cx, cy, r, a1, a2, o){
  o = o || {};
  var p1 = pt(cx, cy, r, a1), p2 = pt(cx, cy, r, a2);
  var diff = a2 - a1, large = Math.abs(diff) > 180 ? 1 : 0, sweep = diff > 0 ? 1 : 0;
  return path('M ' + p1.x + ' ' + p1.y + ' A ' + r + ' ' + r + ' 0 ' + large + ' ' + sweep + ' ' + p2.x + ' ' + p2.y,
    { stroke: o.stroke || RED, w: o.w || 2.6, dash: o.dash, op: o.op, fill: o.fill || 'none', parent: o.parent });
}
/* 扇形填充：从圆心到弧 */
function sector(cx, cy, r, a1, a2, o){
  o = o || {};
  var p1 = pt(cx, cy, r, a1), p2 = pt(cx, cy, r, a2);
  var diff = a2 - a1, large = Math.abs(diff) > 180 ? 1 : 0, sweep = diff > 0 ? 1 : 0;
  return path('M ' + cx + ' ' + cy + ' L ' + p1.x + ' ' + p1.y + ' A ' + r + ' ' + r + ' 0 ' + large + ' ' + sweep + ' ' + p2.x + ' ' + p2.y + ' Z',
    { fill: o.fill || SOFT_GOLD, stroke: o.stroke || 'none', w: o.w || 0, op: o.op, parent: o.parent });
}
function dotp(x, y, o){
  o = o || {};
  return circle(x, y, o.r || 5.5, { fill: o.fill || RED, stroke: o.stroke || '#FFFCF4', w: o.w || 2, parent: o.parent });
}
function arrowHead(x, y, deg, size, color, parent){
  var s = size || 12, a1 = (deg + 180 - 24) * Math.PI / 180, a2 = (deg + 180 + 24) * Math.PI / 180;
  return path('M ' + x + ' ' + y + ' L ' + (x + s * Math.cos(a1)) + ' ' + (y + s * Math.sin(a1)) +
    ' L ' + (x + s * Math.cos(a2)) + ' ' + (y + s * Math.sin(a2)) + ' Z', { fill: color || RED, parent: parent });
}
function arrow(x1, y1, x2, y2, o){
  o = o || {};
  var ang = Math.atan2(y2 - y1, x2 - x1) * 180 / Math.PI, s = o.size || 12;
  line(x1, y1, x2 - (o.back || 0) * Math.cos(ang * Math.PI / 180), y2 - (o.back || 0) * Math.sin(ang * Math.PI / 180),
    { stroke: o.stroke || RED, w: o.w || 2.2, dash: o.dash, cap: 'round', parent: o.parent });
  arrowHead(x2, y2, ang, s, o.stroke || RED, o.parent);
}
/* 直角标记：顶点(x,y)，u、v 为两条边的单位方向 */
function rmark(x, y, ux, uy, vx, vy, s, o){
  o = o || {};
  s = s || 22;
  return path('M ' + (x + ux * s) + ' ' + (y + uy * s) + ' L ' + (x + (ux + vx) * s) + ' ' + (y + (uy + vy) * s) +
    ' L ' + (x + vx * s) + ' ' + (y + vy * s), { stroke: o.stroke || RED, w: o.w || 2.2, parent: o.parent });
}
/* 文字宽度粗估 */
function textW(str, fs){
  var w = 0; str = String(str);
  for (var i = 0; i < str.length; i++){ var c = str.charCodeAt(i); w += c > 255 ? fs * 1.0 : (c === 32 ? fs * 0.3 : fs * 0.56); }
  return w;
}
/* 幂：底数 + 右上角指数（文字居中） */
function pw(x, y, base, exp, o){
  o = o || {};
  var fs = o.size || 34, fill = o.fill || INK, g = el('g', null, o.parent || activeSvg);
  var tb = el('text', { x: 0, y: 0, 'font-size': fs, fill: fill, 'font-weight': o.weight || 600, 'font-family': o.sans ? SANSF : NUMF }, g);
  tb.textContent = base;
  var wb = textW(base, fs) * 1.0;
  var ts = el('text', { x: wb - fs * 0.02, y: -fs * 0.42, 'font-size': Math.round(fs * 0.62), fill: fill, 'font-weight': o.weight || 600, 'font-family': NUMF }, g);
  ts.textContent = exp;
  var we = textW(exp, fs * 0.62) * (o.sans ? 1.0 : 0.98);
  var total = wb + we;
  var dx = o.align === 'left' ? 0 : (x - total / 2);
  g.setAttribute('transform', 'translate(' + dx + ',' + y + ')');
  return g;
}
/* SVG 里的堆叠分数：cy 为分数线纵坐标 */
function sfrac(cx, cy, num, den, o){
  o = o || {};
  var fs = o.size || 30, col = o.fill || INK, w = Math.max(textW(num, fs), textW(den, fs)) * 1.04 + 16;
  var g = el('g', null, o.parent || activeSvg);
  var tn = el('text', { x: cx, y: cy - fs * 0.30, 'text-anchor': 'middle', 'font-size': fs, fill: col, 'font-family': NUMF, 'font-weight': o.weight || 500 }, g);
  tn.textContent = num;
  line(cx - w / 2, cy, cx + w / 2, cy, { stroke: col, w: o.bw || 2.2, parent: g });
  var td = el('text', { x: cx, y: cy + fs * 0.92, 'text-anchor': 'middle', 'font-size': fs, fill: col, 'font-family': NUMF, 'font-weight': o.weight || 500 }, g);
  td.textContent = den;
  return w;
}
/* 带下标的字母，例如 x₁ */
function subTxt(x, y, base, sub, o){
  o = o || {};
  var fs = o.size || 26, fill = o.fill || INK2, g = el('g', null, o.parent || activeSvg);
  var tb = el('text', { x: 0, y: 0, 'font-size': fs, fill: fill, 'font-family': o.num ? NUMF : SANSF, 'font-style': 'italic', 'font-weight': o.weight || 600 }, g);
  tb.textContent = base;
  var wb = textW(base, fs) * 0.95;
  var ts = el('text', { x: wb + 1, y: fs * 0.24, 'font-size': Math.round(fs * 0.64), fill: fill, 'font-family': NUMF }, g);
  ts.textContent = sub;
  var total = wb + textW(sub, fs * 0.64);
  g.setAttribute('transform', 'translate(' + (x - total / 2) + ',' + y + ')');
  return g;
}

/* ================= 页面切换 ================= */
var canvas = null, page = 0, TOTAL = 0, DRAW = {}, ST = {};
function scaleCanvas(){
  if (!canvas) return;
  var s = Math.min(window.innerWidth / 1920, window.innerHeight / 1080);
  canvas.style.transform = 'translate(' + Math.round((window.innerWidth - 1920 * s) / 2) + 'px,' +
    Math.round((window.innerHeight - 1080 * s) / 2) + 'px) scale(' + s + ')';
}
function render(){
  if (DRAW[page]) { try { DRAW[page](); } catch (e) { if (window.console) console.error('draw page ' + page + ': ' + e.message); } }
}
function go(i){
  page = clamp(i, 0, TOTAL - 1);
  $$('.page').forEach(function(p, k){ p.classList.toggle('on', k === page); });
  $$('#tabs button').forEach(function(b, k){ b.classList.toggle('on', k === page); });
  var now = $('#pg-now'); if (now) now.textContent = (page + 1) + ' / ' + TOTAL;
  render();
}
function boot(){
  canvas = $('#canvas');
  TOTAL = $$('.page').length;
  $$('#tabs button').forEach(function(b){ b.addEventListener('click', function(){ go(+b.dataset.p); }); });
  $$('.cover-btns button').forEach(function(b){ b.addEventListener('click', function(){ go(+b.dataset.go); }); });
  var pv = $('#pg-prev'), nx = $('#pg-next'), fu = $('#pg-full');
  if (pv) pv.addEventListener('click', function(){ go(page - 1); });
  if (nx) nx.addEventListener('click', function(){ go(page + 1); });
  if (fu) fu.addEventListener('click', function(){
    if (!document.fullscreenElement) { if (document.documentElement.requestFullscreen) document.documentElement.requestFullscreen(); }
    else if (document.exitFullscreen) document.exitFullscreen();
  });
  /* 分段按钮 / 数字按钮：容器带 data-state，按钮带 data-v */
  $$('[data-state]').forEach(function(box){
    var key = box.getAttribute('data-state');
    var btns = $$('[data-v]', box);
    if (btns.length && ST[key] === undefined) {
      var on = btns.filter(function(b){ return b.classList.contains('on'); })[0] || btns[0];
      ST[key] = +on.getAttribute('data-v');
      btns.forEach(function(b){ b.classList.toggle('on', b === on); });
    }
    btns.forEach(function(b){
      b.addEventListener('click', function(){
        ST[key] = +b.getAttribute('data-v');
        btns.forEach(function(x){ x.classList.toggle('on', x === b); });
        render();
      });
    });
  });
  /* 显示 / 隐藏答案 */
  $$('[data-show]').forEach(function(b){
    b.addEventListener('click', function(){
      var t = $(b.getAttribute('data-show')); if (!t) return;
      var hid = t.classList.toggle('hide');
      var lab = b.querySelector('span') || b;
      lab.textContent = hid ? (b.getAttribute('data-off') || '显示解答') : (b.getAttribute('data-on') || '收起解答');
    });
  });
  window.addEventListener('resize', function(){ scaleCanvas(); render(); });
  document.addEventListener('keydown', function(e){
    if (e.target && /INPUT|TEXTAREA/.test(e.target.tagName)) return;
    if (e.key === 'ArrowRight' || e.key === 'PageDown' || e.key === ' ') { e.preventDefault(); go(page + 1); }
    if (e.key === 'ArrowLeft' || e.key === 'PageUp') { e.preventDefault(); go(page - 1); }
  });
  scaleCanvas();
  go(0);
}

/* ================= 考点测评（通用） ================= */
function drawQuiz(){
  var stem = $('#q-stem'); if (!stem || typeof QS === 'undefined') return;
  var q = QS[ST.qi || 0], picked = ST.ans[ST.qi || 0];
  var kp = $('#q-kp'); if (kp) kp.textContent = q.kp;
  stem.textContent = '第 ' + ((ST.qi || 0) + 1) + ' 题　' + q.stem;
  var box = $('#q-opts'); box.textContent = '';
  var L = ['A', 'B', 'C', 'D'];
  q.opts.forEach(function(t, i){
    var b = document.createElement('button');
    b.className = 'opt';
    if (picked >= 0) { if (i === q.ans) b.classList.add('ok'); else if (i === picked) b.classList.add('no'); }
    var ic = document.createElement('i'); ic.textContent = L[i];
    var sp = document.createElement('span'); sp.textContent = t;
    b.appendChild(ic); b.appendChild(sp);
    b.addEventListener('click', function(){
      if (ST.ans[ST.qi || 0] >= 0) return;
      ST.ans[ST.qi || 0] = i; drawQuiz();
    });
    box.appendChild(b);
  });
  var ex = $('#q-explain');
  if (ex) {
    if (picked >= 0) { ex.querySelector('p').textContent = q.exp; ex.classList.toggle('bad', picked !== q.ans); }
    else { ex.querySelector('p').textContent = '先独立作答，再点选项看解析。'; ex.classList.remove('bad'); }
  }
  var done = 0, right = 0, n = QS.length;
  ST.ans.forEach(function(a, i){ if (a >= 0) { done++; if (a === QS[i].ans) right++; } });
  var score = Math.round(right * 100 / n);
  if ($('#q-score')) $('#q-score').textContent = score;
  if ($('#q-count')) $('#q-count').textContent = done + ' / ' + n;
  var dots = $('#q-dots');
  if (dots && !dots.dataset.built) {
    dots.dataset.built = '1';
    for (var i = 0; i < n; i++) {
      var d = document.createElement('i'); d.textContent = i + 1;
      (function(idx){ d.addEventListener('click', function(){ ST.qi = idx; drawQuiz(); }); })(i);
      dots.appendChild(d);
    }
  }
  if (dots) $$('#q-dots i').forEach(function(d, i){
    d.className = ST.ans[i] < 0 ? '' : (ST.ans[i] === QS[i].ans ? 'ok' : 'no');
    d.classList.toggle('cur', i === (ST.qi || 0));
  });
  var lv = '';
  if (done === 0) lv = '开始作答后给出分档评价（满分 100 分）';
  else if (score < 60) lv = '当前 ' + score + ' 分：需要巩固，' + (typeof QUIZ_TIP ? QUIZ_TIP[0] : '回看对应小节的例题');
  else if (score < 80) lv = '当前 ' + score + ' 分：基本掌握，' + (typeof QUIZ_TIP ? QUIZ_TIP[1] : '重点补错题');
  else lv = '当前 ' + score + ' 分：熟练，' + (typeof QUIZ_TIP ? QUIZ_TIP[2] : '可以进入下一章');
  if ($('#q-level')) $('#q-level').textContent = lv;
  $$('#q-band div').forEach(function(d){
    var b = d.dataset.b;
    var on = done > 0 && ((b === 'low' && score < 60) || (b === 'mid' && score >= 60 && score < 80) || (b === 'high' && score >= 80));
    d.classList.toggle('on', on);
  });
  if (!$('#q-next')) { /* noop */ }
}
function initQuiz(){
  TOTAL = $$('.page').length;
  if (typeof QS === 'undefined') return;
  ST.ans = []; for (var i = 0; i < QS.length; i++) ST.ans.push(-1);
  ST.qi = 0;
  if ($('#q-next')) {
    $('#q-next').addEventListener('click', function(){ ST.qi = Math.min(QS.length - 1, (ST.qi || 0) + 1); drawQuiz(); });
    $('#q-prev').addEventListener('click', function(){ ST.qi = Math.max(0, (ST.qi || 0) - 1); drawQuiz(); });
    $('#q-reset').addEventListener('click', function(){ ST.ans = []; for (var k = 0; k < QS.length; k++) ST.ans.push(-1); ST.qi = 0; drawQuiz(); });
  }
  DRAW[TOTAL - 2] = drawQuiz;
}
function startApp(){ initQuiz(); boot(); }