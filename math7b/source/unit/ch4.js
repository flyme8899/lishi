/* ================= 第 4 章 因式分解 · 绘制 ================= */
function rxW(parts, fs){
  var w = 0;
  parts.forEach(function(p){
    if (typeof p === 'string') w += textW(p, fs) * 1.02 + fs * 0.10;
    else if (p.fr) w += Math.max(textW(p.fr[0], fs * 0.84), textW(p.fr[1], fs * 0.84)) * 1.04 + 18 + fs * 0.12;
    else w += textW(p[0], fs) + textW(p[1], fs * 0.62) + fs * 0.10;
  });
  return w;
}
function richExpr(cx, y, parts, o){
  o = o || {};
  var fs = o.size || 40, fill = o.fill || INK, op = (o.op == null ? 1 : o.op), wt = o.weight || 600;
  var x = o.center === false ? cx : cx - rxW(parts, fs) / 2;
  parts.forEach(function(p){
    if (typeof p === 'string'){
      txt(x, y, p, { anchor: 'start', size: fs, fill: fill, weight: wt, op: op, num: true });
      x += textW(p, fs) * 1.02 + fs * 0.10;
    } else if (p.fr){
      var w = Math.max(textW(p.fr[0], fs * 0.84), textW(p.fr[1], fs * 0.84)) * 1.04 + 18;
      var g = el('g', null, activeSvg); g.setAttribute('opacity', op);
      sfrac(x + w / 2, y - fs * 0.30, p.fr[0], p.fr[1], { size: Math.round(fs * 0.8), fill: fill, parent: g, weight: wt });
      x += w + fs * 0.12;
    } else {
      var g2 = el('g', null, activeSvg); g2.setAttribute('opacity', op);
      g2.setAttribute('transform', 'translate(' + x + ',0)');
      pw(0, y, p[0], p[1], { size: fs, fill: fill, align: 'left', weight: wt, parent: g2 });
      x += textW(p[0], fs) + textW(p[1], fs * 0.62) + fs * 0.17;
    }
  });
  return x;
}
function ubr(x1, x2, y, label, color){
  path('M ' + x1 + ' ' + (y - 11) + ' L ' + x1 + ' ' + y + ' L ' + x2 + ' ' + y + ' L ' + x2 + ' ' + (y - 11),
    { stroke: color || BRZ, w: 2.4, cap: 'round', join: 'round' });
  txt((x1 + x2) / 2, y + 34, label, { size: 26, fill: color || BRZ, weight: 600 });
}
function rbr(x, y1, y2, label, color){
  path('M ' + (x + 11) + ' ' + y1 + ' L ' + x + ' ' + y1 + ' L ' + x + ' ' + y2 + ' L ' + (x + 11) + ' ' + y2,
    { stroke: color || BRZ, w: 2.4, cap: 'round', join: 'round' });
  txt(x - 12, (y1 + y2) / 2 + 9, label, { anchor: 'end', size: 26, fill: color || BRZ, weight: 600 });
}

/* ---------- p1 因式分解的意义 ---------- */
function drawP1(){
  var svg = $('#p1-svg'); if (!svg) return; view(svg, 1800);
  var s = ST.p1 || 0;
  var EX = [
    { poly: 'a² ＋ a', prod: 'a(a ＋ 1)', foot: 'a(a＋1) ＝ a²＋a 与 a²＋a ＝ a(a＋1) 是同一个等式：从左到右是整式乘法，从右到左就是因式分解。' },
    { poly: 'a² − b²', prod: '(a＋b)(a−b)', foot: '平方差公式反过来用：a²−b² ＝ (a＋b)(a−b)，多项式化成了两个整式的积。' },
    { poly: 'a² ＋ 2a ＋ 1', prod: '(a＋1)²', foot: '完全平方公式反过来用：a²＋2a＋1 ＝ (a＋1)²，右边是一个整式的平方（也是积的形式）。' }
  ];
  var e = EX[s];
  rect(70, 96, 680, 220, { rx: 20, fill: '#FFFCF4', stroke: 'rgba(122,96,60,.28)', w: 1.6 });
  txt(410, 138, '多项式', { size: 26, fill: BRZ, weight: 600 });
  txt(410, 250, e.poly, { size: 64, fill: INK, num: true, weight: 600 });
  rect(1050, 96, 680, 220, { rx: 20, fill: '#FFF6E6', stroke: 'rgba(168,64,45,.32)', w: 2 });
  txt(1390, 138, '几个整式的积', { size: 26, fill: RED, weight: 600 });
  txt(1390, 250, e.prod, { size: 60, fill: RED, num: true, weight: 600 });
  /* 上方箭头：左 → 右（整式乘法） */
  arrow(766, 164, 1036, 164, { stroke: BRZ, w: 3.4, size: 13 });
  txt(900, 126, '整式乘法（展开）', { size: 26, fill: BRZ, weight: 600 });
  /* 下方箭头：右 → 左（因式分解） */
  arrow(1036, 262, 766, 262, { stroke: RED, w: 3.4, size: 13 });
  txt(900, 306, '因式分解（化成积）', { size: 26, fill: RED, weight: 600 });
  rect(160, 392, 1480, 76, { rx: 16, fill: '#FFFCF4', stroke: 'rgba(122,96,60,.2)', w: 1.4 });
  txt(900, 440, e.foot, { size: 26, fill: INK2 });
  $('#p1-foot').innerHTML = s === 0 ? '点另外两组式子：看同一个等式怎样“正着展开、反着还原”。' : (s === 1 ? '平方差公式的逆向使用，就是因式分解。' : '完全平方公式的逆向使用，也是因式分解。');
}

/* ---------- p2 提取公因式法 ---------- */
function drawP2(){
  var svg = $('#p2-svg'); if (!svg) return; view(svg, 1800);
  var EX = [
    { orig: '2x³ ＋ 6x²', gcd: '2x²', why: '系数 2、6 的最大公因数是 2；都含 x，取最低次幂 x²', quo: 'x ＋ 3', res: '2x²(x ＋ 3)' },
    { orig: '6pq³ ＋ 15p³q', gcd: '3pq', why: '系数 6、15 的最大公因数是 3；相同字母 p、q 都取最低次幂', quo: '2q² ＋ 5p²', res: '3pq(2q² ＋ 5p²)' },
    { orig: '−4x² ＋ 8ax ＋ 2x', gcd: '−2x', why: '首项系数为负，提负因数 −2；相同字母 x 取最低次幂 x', quo: '2x − 4a − 1', res: '−2x(2x − 4a − 1)' },
    { orig: '−3ab ＋ 6abx − 9aby', gcd: '−3ab', why: '首项系数为负，提 −3；相同字母 a、b 取最低次幂 ab', quo: '1 − 2x ＋ 3y', res: '−3ab(1 − 2x ＋ 3y)' }
  ];
  var s = ST.p2 || 0, e = EX[s];
  txt(900, 74, e.orig, { size: 54, fill: INK, num: true, weight: 600 });
  /* 两条分支箭头 */
  path('M 700 96 L 460 132', { stroke: BRZ, w: 2.6 }); arrow(460, 130, 448, 142, { stroke: BRZ, w: 2.6, size: 11 });
  path('M 1100 96 L 1340 132', { stroke: BRZ, w: 2.6 }); arrow(1340, 130, 1352, 142, { stroke: BRZ, w: 2.6, size: 11 });
  /* 左：公因式 */
  rect(90, 146, 740, 116, { rx: 16, fill: SOFT_JADE, stroke: JADE, w: 1.8 });
  txt(120, 182, '① 公因式', { anchor: 'start', size: 24, fill: JADE, weight: 600 });
  txt(460, 238, e.gcd, { size: 52, fill: INK, num: true, weight: 600 });
  txt(460, 300, e.why, { size: 23, fill: INK3 });
  /* 右：另一个因式 */
  rect(970, 146, 740, 116, { rx: 16, fill: SOFT_BLUE, stroke: BLUE, w: 1.8 });
  txt(1000, 182, '② 用公因式去除，商作另一个因式', { anchor: 'start', size: 24, fill: BLUE, weight: 600 });
  txt(1340, 238, e.quo, { size: 50, fill: INK, num: true, weight: 600 });
  txt(1340, 300, '（原式 ÷ 公因式）', { size: 23, fill: INK3 });
  arrow(900, 318, 900, 340, { stroke: BRZ, w: 2.6, size: 11 });
  /* 结果带 */
  rect(180, 344, 1440, 104, { rx: 18, fill: '#FFF6E6', stroke: 'rgba(168,64,45,.32)', w: 1.8 });
  txt(220, 408, '所以　原式 ＝', { anchor: 'start', size: 30, fill: INK2, weight: 600 });
  txt(560, 412, e.res, { anchor: 'start', size: 54, fill: RED, num: true, weight: 600 });
  $('#p2-foot').innerHTML = (s === 2 || s === 3)
    ? '首项系数为负：先提负因数，括号里每一项都要变号——对照结果逐项检查符号。'
    : '公因式＝各项系数的最大公因数 × 相同字母的最低次幂；提取后，商写在括号里。';
}

/* ---------- p3 添括号与整体思想 ---------- */
function drawP3(){
  var svg = $('#p3-svg'); if (!svg) return; view(svg, 1800);
  var s = ST.p3 || 0;
  if (s === 0){
    rect(90, 60, 780, 286, { rx: 20, fill: '#FFFCF4', stroke: 'rgba(122,96,60,.25)', w: 1.5 });
    circle(160, 116, 30, { fill: SOFT_JADE, stroke: JADE, w: 2 });
    txt(160, 130, '＋', { size: 40, fill: JADE, weight: 700 });
    txt(212, 126, '添“＋”号：括号里各项都不变号', { anchor: 'start', size: 27, fill: INK, weight: 600 });
    txt(130, 206, '1 − 2x ＝ ＋(1 − 2x)', { anchor: 'start', size: 36, fill: INK2, num: true, weight: 600 });
    txt(130, 276, 'a − b ＋ c ＝ ＋(a − b ＋ c)', { anchor: 'start', size: 36, fill: INK2, num: true, weight: 600 });
    rect(930, 60, 780, 286, { rx: 20, fill: '#FFFCF4', stroke: 'rgba(122,96,60,.25)', w: 1.5 });
    circle(1000, 116, 30, { fill: SOFT_RED, stroke: RED, w: 2 });
    txt(1000, 128, '−', { size: 40, fill: RED, weight: 700 });
    txt(1052, 126, '添“−”号：括号里各项都变号', { anchor: 'start', size: 27, fill: INK, weight: 600 });
    txt(970, 196, '−x − 2 ＝ −(x ＋ 2)', { anchor: 'start', size: 34, fill: INK2, num: true, weight: 600 });
    txt(970, 250, '−a ＋ b ＝ −(a − b)', { anchor: 'start', size: 34, fill: RED, num: true, weight: 600 });
    txt(970, 306, '−x² − 2x ＋ 1 ＝ −(x² ＋ 2x − 1)', { anchor: 'start', size: 34, fill: INK2, num: true, weight: 600 });
    rect(200, 384, 1400, 80, { rx: 16, fill: '#FFF6E6', stroke: 'rgba(168,64,45,.28)', w: 1.6 });
    txt(900, 434, '添括号与去括号互为逆过程：添“＋”不变号，添“−”全变号——目的都是把一部分“打包”成整体。', { size: 26, fill: INK2 });
    $('#p3-foot').innerHTML = '添括号法则：括号前面添“＋”号，括到括号里的各项都不变号；括号前面添“−”号，括到括号里的各项都变号。';
  } else if (s === 1){
    txt(900, 100, '2(a − b)² − a ＋ b', { size: 60, fill: INK, num: true, weight: 600 });
    arrow(900, 122, 900, 158, { stroke: BRZ, w: 2.8, size: 12 });
    txt(900, 222, '＝ 2(a − b)² − (a − b)', { size: 60, fill: JADE, num: true, weight: 600 });
    txt(900, 296, '把 −a＋b 添括号成 −(a−b)：值不变，却造出了相同的整体 (a−b)', { size: 27, fill: BRZ, weight: 600 });
    rect(500, 336, 800, 96, { rx: 18, fill: '#FFF6E6', stroke: 'rgba(168,64,45,.32)', w: 1.8 });
    txt(900, 396, '把 (a − b) 看成一个整体：两项都含 (a − b)，公因式就是 (a − b)', { size: 27, fill: RED, weight: 600 });
    $('#p3-foot').innerHTML = '例 2 的第一步：2(a−b)²−a＋b＝2(a−b)²−(a−b)。把 −a＋b 加上括号变形成 −(a−b)，不改变它的值——这就是添括号。';
  } else {
    txt(900, 86, '2(a − b)² − (a − b)', { size: 52, fill: INK, num: true, weight: 600 });
    txt(900, 168, '＝ (a − b)[2(a − b) − 1]', { size: 52, fill: JADE, num: true, weight: 600 });
    txt(1500, 168, '提公因式 (a−b)', { anchor: 'end', size: 24, fill: BRZ, weight: 600 });
    txt(900, 266, '＝ (a − b)(2a − 2b − 1)', { size: 58, fill: RED, num: true, weight: 600 });
    txt(900, 330, '括号里 2(a−b)−1 化简为 2a−2b−1', { size: 25, fill: INK3 });
    rect(300, 366, 1200, 86, { rx: 16, fill: '#FFFCF4', stroke: 'rgba(122,96,60,.22)', w: 1.5 });
    txt(900, 418, '检验：(a−b)(2a−2b−1) ＝ (a−b)·2(a−b) − (a−b) ＝ 2(a−b)² − a ＋ b ✓', { size: 26, fill: INK2 });
    $('#p3-foot').innerHTML = '例 2：2(a−b)²−a＋b＝2(a−b)²−(a−b)＝(a−b)[2(a−b)−1]＝(a−b)(2a−2b−1)。';
  }
}

/* ---------- p4 平方差公式分解 ---------- */
function drawP4(){
  var svg = $('#p4-svg'); if (!svg) return; view(svg, 1800);
  var EX = [
    { orig: '16a² − 1', sq: '(4a)² − 1²', res: '(4a ＋ 1)(4a − 1)', note: 'a 表示 4a，b 表示 1' },
    { orig: '−m²n² ＋ 4l²', sq: '(2l)² − (mn)²', res: '(2l ＋ mn)(2l − mn)', note: '先交换位置，把正项写在前面：a 表示 2l，b 表示 mn' },
    { orig: '4x³y − 9xy³', sq: 'xy[(2x)² − (3y)²]', res: 'xy(2x ＋ 3y)(2x − 3y)', note: '先提公因式 xy，括号里的 4x²−9y² 再用平方差公式' },
    { orig: '(x ＋ z)² − (y ＋ z)²', sq: '[(x＋z)＋(y＋z)][(x＋z)−(y＋z)]', res: '(x ＋ y ＋ 2z)(x − y)', note: '把 (x＋z) 看成 a，(y＋z) 看成 b，整体套用公式' }
  ];
  var s = ST.p4 || 0, e = EX[s];
  txt(900, 74, e.orig, { size: 54, fill: INK, num: true, weight: 600 });
  arrow(900, 96, 900, 122, { stroke: BRZ, w: 2.8, size: 12 });
  rect(260, 130, 1280, 100, { rx: 16, fill: SOFT_JADE, stroke: JADE, w: 1.6 });
  txt(290, 164, '写成 a² − b² 的形式', { anchor: 'start', size: 23, fill: JADE, weight: 600 });
  txt(900, 204, e.sq, { size: 46, fill: INK, num: true, weight: 600 });
  arrow(900, 234, 900, 260, { stroke: BRZ, w: 2.8, size: 12 });
  rect(180, 268, 1440, 112, { rx: 18, fill: '#FFF6E6', stroke: 'rgba(168,64,45,.32)', w: 1.8 });
  txt(900, 342, e.res, { size: 58, fill: RED, num: true, weight: 600 });
  txt(900, 432, e.note, { size: 26, fill: INK3 });
  $('#p4-foot').innerHTML = e.orig + ' ＝ ' + e.sq + ' ＝ ' + e.res + '。' + e.note + '。';
}

/* ---------- p5 完全平方公式分解 ---------- */
function drawP5(){
  var svg = $('#p5-svg'); if (!svg) return; view(svg, 1800);
  var EX = [
    { orig: '4a² ＋ 12ab ＋ 9b²', lead: '', a: '2a', b: '3b', mid: '2·(2a)·(3b)', res: '(2a ＋ 3b)²', note: '三项都是“＋”：用两数和的完全平方公式' },
    { orig: '−x² ＋ 4xy − 4y²', lead: '＝ −(x² − 4xy ＋ 4y²)', a: 'x', b: '2y', mid: '−2·x·(2y)', res: '−(x − 2y)²', note: '首项为负，先提出负号，括号里变成 a²−2ab＋b²' },
    { orig: '3ax² ＋ 6axy ＋ 3ay²', lead: '＝ 3a(x² ＋ 2xy ＋ y²)', a: 'x', b: 'y', mid: '2·x·y', res: '3a(x ＋ y)²', note: '先提公因式 3a，再把括号里的三项用完 全平方公式' },
    { orig: '(2x ＋ y)² − 6(2x ＋ y) ＋ 9', lead: '', a: '2x＋y', b: '3', mid: '−2·(2x＋y)·3', res: '(2x ＋ y − 3)²', note: '把 (2x＋y) 看成一个整体，它就是一个完全平方式' }
  ];
  var s = ST.p5 || 0, e = EX[s];
  txt(900, 64, e.orig, { size: 46, fill: INK, num: true, weight: 600 });
  if (e.lead) txt(900, 128, e.lead, { size: 38, fill: JADE, num: true, weight: 600 });
  else txt(900, 126, '首尾两项是平方且同号，中间项是首尾两数积的 2 倍', { size: 25, fill: BRZ, weight: 600 });
  var bx = [195, 675, 1155], bw = 450, by = 190, bh = 100;
  txt(bx[0] + bw / 2, by - 12, '① 首项 a² 中的 a', { size: 23, fill: BRZ, weight: 600 });
  txt(bx[1] + bw / 2, by - 12, '② 中间项 2ab', { size: 23, fill: BRZ, weight: 600 });
  txt(bx[2] + bw / 2, by - 12, '③ 尾项 b² 中的 b', { size: 23, fill: BRZ, weight: 600 });
  rect(bx[0], by, bw, bh, { rx: 14, fill: SOFT_JADE, stroke: JADE, w: 1.6 });
  txt(bx[0] + bw / 2, by + 64, e.a, { size: 44, fill: INK, num: true, weight: 600 });
  rect(bx[1], by, bw, bh, { rx: 14, fill: SOFT_GOLD, stroke: GOLD, w: 1.6 });
  txt(bx[1] + bw / 2, by + 64, e.mid, { size: 40, fill: INK, num: true, weight: 600 });
  rect(bx[2], by, bw, bh, { rx: 14, fill: SOFT_BLUE, stroke: BLUE, w: 1.6 });
  txt(bx[2] + bw / 2, by + 64, e.b, { size: 44, fill: INK, num: true, weight: 600 });
  rect(220, 318, 1360, 98, { rx: 18, fill: '#FFF6E6', stroke: 'rgba(168,64,45,.32)', w: 1.8 });
  txt(900, 386, '＝ ' + e.res, { size: 54, fill: RED, num: true, weight: 600 });
  txt(900, 452, e.note, { size: 25, fill: INK3 });
  $('#p5-foot').innerHTML = '判断顺序：① 首尾两项能不能写成平方（且同号）；② 中间项是不是首尾两数积的 ±2 倍。';
}

/* ---------- p6 一般步骤 ---------- */
function drawP6(){
  var svg = $('#p6-svg'); if (!svg) return; view(svg, 1800);
  var s = ST.p6 || 0;
  if (s === 0){
    var bx = [60, 650, 1240], bw = 500, by = 78, bh = 330;
    var heads = ['① 提 · 提取公因式', '② 套 · 套用公式', '③ 查 · 检查是否彻底'];
    var cols = [JADE, BLUE, RED];
    for (var i = 0; i < 3; i++){
      rect(bx[i], by, bw, bh, { rx: 18, fill: i === 0 ? '#F2F8F4' : (i === 1 ? '#F0F6FA' : '#FFF6E6'), stroke: cols[i], w: 1.8 });
      txt(bx[i] + bw / 2, by + 48, heads[i], { size: 27, fill: cols[i], weight: 700 });
    }
    txt(310, 220, '4x³y − 9xy³', { size: 40, fill: INK, num: true, weight: 600 });
    txt(310, 274, '各项有公因式 xy', { size: 24, fill: INK3 });
    txt(310, 340, '＝ xy(4x² − 9y²)', { size: 40, fill: JADE, num: true, weight: 600 });
    arrow(572, 240, 640, 240, { stroke: BRZ, w: 3, size: 12 });
    txt(900, 220, 'xy(4x² − 9y²)', { size: 40, fill: INK, num: true, weight: 600 });
    txt(900, 274, '括号里是平方差', { size: 24, fill: INK3 });
    txt(900, 340, '＝ xy(2x＋3y)(2x−3y)', { size: 38, fill: BLUE, num: true, weight: 600 });
    arrow(1162, 240, 1230, 240, { stroke: BRZ, w: 3, size: 12 });
    txt(1490, 220, 'xy(2x＋3y)(2x−3y)', { size: 38, fill: INK, num: true, weight: 600 });
    txt(1490, 274, '每个因式都不能再分解', { size: 24, fill: INK3 });
    txt(1490, 340, '✓ 分解彻底', { size: 40, fill: RED, weight: 700 });
    txt(900, 450, '口诀：一提（公因式）、二套（乘法公式）、三检查（分解到不能再分解为止）', { size: 27, fill: INK2, weight: 600 });
    $('#p6-foot').innerHTML = '一提二套三检查：遇到多项式的因式分解，先想公因式，再想公式，最后核对是否分解彻底。';
  } else {
    txt(900, 88, '2 025² − 4 050×2 023 ＋ 2 023²', { size: 48, fill: INK, num: true, weight: 600 });
    txt(900, 164, '＝ 2 025² − 2×2 025×2 023 ＋ 2 023²', { size: 42, fill: INK2, num: true, weight: 600 });
    txt(900, 240, '＝ (2 025 − 2 023)²', { size: 46, fill: JADE, num: true, weight: 600 });
    txt(900, 318, '＝ 2² ＝ 4', { size: 54, fill: RED, num: true, weight: 600 });
    txt(1500, 164, '4 050＝2×2 025', { anchor: 'end', size: 24, fill: BRZ, weight: 600 });
    txt(1500, 240, '完全平方公式', { anchor: 'end', size: 24, fill: JADE, weight: 600 });
    rect(180, 366, 1440, 88, { rx: 16, fill: '#FFFCF4', stroke: 'rgba(122,96,60,.22)', w: 1.5 });
    txt(900, 420, '再用提取公因式：87² ＋ 87×13 ＝ 87×(87＋13) ＝ 87×100 ＝ 8 700', { size: 30, fill: INK2, num: true, weight: 600 });
    $('#p6-foot').innerHTML = '简便计算的关键：把式子凑成完全平方公式或提取公因式的形式，再算数。';
  }
}

/* ---------- 考点测评 ---------- */
var QS = [
  { kp: '4.1 因式分解的意义', stem: '下列变形中，是因式分解的是（　）', opts: ['a(x＋y)＝ax＋ay', 'x²−4＝(x＋2)(x−2)', 'x²−2x＋1＝x(x−2)＋1', '(x＋1)(x−1)＝x²−1'], ans: 1, exp: '因式分解是把多项式化成几个整式的积：x²−4＝(x＋2)(x−2) 右边是积的形式。A、D 是整式乘法；C 右边不是积的形式。' },
  { kp: '4.1 检验因式分解', stem: '下列因式分解正确的是（　）', opts: ['2x²−1＝(2x＋1)(2x−1)', 'x²y−xy²＝xy(x−y)', 'x²＋3x＋2＝(x＋1)(x＋3)', 'a²−b²＝(a−b)²'], ans: 1, exp: '把右边相乘检验：xy(x−y)＝x²y−xy² ✓；A 右边＝4x²−1；C 右边＝x²＋4x＋3；D 右边＝a²−2ab＋b²。' },
  { kp: '4.2 确定公因式', stem: '多项式 6a²b−3ab² 的公因式是（　）', opts: ['3ab', 'ab', '3a²b²', '6ab'], ans: 0, exp: '系数 6、3 的最大公因数是 3；字母 a、b 都取最低次幂 a¹b¹，所以公因式是 3ab。' },
  { kp: '4.2 提取公因式法', stem: '把 4x²−2x 分解因式，结果正确的是（　）', opts: ['2x(2x−1)', '2x·2x', 'x(4x−2)', '2x²(2x−1)'], ans: 0, exp: '公因式是 2x：4x²÷2x＝2x，−2x÷2x＝−1，所以 4x²−2x＝2x(2x−1)。x(4x−2) 没有提尽；C 型错误要避免。' },
  { kp: '4.2 首项为负的公因式', stem: '把 −3x²＋6x 分解因式，结果是（　）', opts: ['−3x(x＋2)', '−3x(x−2)', '3x(x−2)', '−3x(2−x)'], ans: 1, exp: '首项系数为负，提负因数 −3x：−3x²÷(−3x)＝x，6x÷(−3x)＝−2，得 −3x(x−2)。' },
  { kp: '4.2 添括号法则', stem: '在括号内填上适当的式子：−a＋b−c＝−(　)', opts: ['a−b＋c', 'a＋b＋c', 'a−b−c', '−a−b＋c'], ans: 0, exp: '括号前添“−”，括号里各项都要变号：−a→a，＋b→−b，−c→＋c，所以填 a−b＋c。' },
  { kp: '4.3 能用平方差公式的判断', stem: '下列多项式中，能用平方差公式分解因式的是（　）', opts: ['x²＋4y²', '−x²−4y²', '−x²＋4y²', 'x²−xy'], ans: 2, exp: '平方差要求两项符号相反且都能写成平方：−x²＋4y²＝(2y)²−x² 可分解；(1)(2) 两项同号，(4) 中 xy 不是平方项。' },
  { kp: '4.3 平方差公式分解', stem: '把 25−x² 分解因式，结果是（　）', opts: ['(5−x)²', '(5＋x)(5−x)', '(x＋5)(x−5)', '(25−x)(25＋x)'], ans: 1, exp: '25−x²＝5²−x²＝(5＋x)(5−x)。注意 (x＋5)(x−5)＝x²−25，符号相反了。' },
  { kp: '4.3 完全平方式的判断', stem: '下列多项式中，是完全平方式的是（　）', opts: ['x²＋9', 'x²−6x＋9', 'x²＋3x＋9', 'x²−6x−9'], ans: 1, exp: 'x²−6x＋9＝x²−2·x·3＋3²＝(x−3)²，是完全平方式。其余三项中间项不是首尾两数积的 2 倍，或首尾符号不同。' },
  { kp: '4.3 完全平方公式分解', stem: '把 −x²＋4xy−4y² 分解因式，结果是（　）', opts: ['−(x＋2y)²', '−(x−2y)²', '−(2x−y)²', '(x−2y)²'], ans: 1, exp: '先提出负号：−(x²−4xy＋4y²)＝−[x²−2·x·2y＋(2y)²]＝−(x−2y)²。' },
  { kp: '4.3 综合：先提再套', stem: '把 3x³−12x 分解因式，结果正确的是（　）', opts: ['3x(x²−4)', '3x(x＋2)(x−2)', '3x(x−2)²', '3(x＋2)(x−2)'], ans: 1, exp: '先提公因式 3x 得 3x(x²−4)，括号里再用平方差公式得 3x(x＋2)(x−2)。A 分解不彻底。' },
  { kp: '4.3 因式分解的简便计算', stem: '计算 2 025²−4 050×2 023＋2 023² 的结果是（　）', opts: ['2 025', '4', '4 048', '1'], ans: 1, exp: '4 050＝2×2 025，原式＝2 025²−2×2 025×2 023＋2 023²＝(2 025−2 023)²＝2²＝4。' }
];
var QUIZ_TIP = ['回看 4.1—4.3 的概念与例题', '重点补错题涉及的小节', '可以进入第 5 章的学习'];

DRAW[1] = drawP1; DRAW[2] = drawP2; DRAW[3] = drawP3; DRAW[4] = drawP4;
DRAW[5] = drawP5; DRAW[6] = drawP6;