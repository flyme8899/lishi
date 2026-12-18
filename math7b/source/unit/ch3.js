/* ================= 第 3 章 整式的乘除 · 绘制 ================= */
/* 富文本数学式：字符串 / [底数, 指数] / {fr:[分子, 分母]}，居中或从 cx 左起 */
function rxW(parts, fs){
  var w = 0;
  parts.forEach(function(p){
    if (typeof p === 'string') w += textW(p, fs) * 1.02 + fs * 0.10;
    else if (p.fr) w += Math.max(textW(p.fr[0], fs * 0.84), textW(p.fr[1], fs * 0.84)) * 1.04 + 18 + fs * 0.12;
    else w += textW(p[0], fs) + textW(p[1], fs * 0.62) + fs * 0.17;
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
/* 下括号（口朝上）：标出 x1..x2 这一段 */
function ubr(x1, x2, y, label, color){
  path('M ' + x1 + ' ' + (y - 11) + ' L ' + x1 + ' ' + y + ' L ' + x2 + ' ' + y + ' L ' + x2 + ' ' + (y - 11),
    { stroke: color || BRZ, w: 2.4, cap: 'round', join: 'round' });
  txt((x1 + x2) / 2, y + 34, label, { size: 26, fill: color || BRZ, weight: 600 });
}
/* 右括号（口朝左）：标出 y1..y2 这一段，文字写在括号左侧 */
function rbr(x, y1, y2, label, color){
  path('M ' + (x + 11) + ' ' + y1 + ' L ' + x + ' ' + y1 + ' L ' + x + ' ' + y2 + ' L ' + (x + 11) + ' ' + y2,
    { stroke: color || BRZ, w: 2.4, cap: 'round', join: 'round' });
  txt(x - 12, (y1 + y2) / 2 + 9, label, { anchor: 'end', size: 26, fill: color || BRZ, weight: 600 });
}

var SUPM = {'0':'⁰','1':'¹','2':'²','3':'³','4':'⁴','5':'⁵','6':'⁶','7':'⁷','8':'⁸','9':'⁹','−':'⁻','-':'⁻','＋':'⁺','+':'⁺','m':'ᵐ','n':'ⁿ','p':'ᵖ','x':'ˣ'};
function sup(v){ return String(v).split('').map(function(c){ return SUPM[c] || c; }).join(''); }

/* ---------- p1 同底数幂的乘法 ---------- */
function drawP1(){
  var svg = $('#p1-svg'); if (!svg) return; view(svg, 1800);
  var ex = [[2, 5], [3, 4], [7, 3], [4, 1]][ST.p1 || 0], m = ex[0], n = ex[1], k = m + n;
  richExpr(900, 84, [['10', String(m)], '×', ['10', String(n)], '＝', ['10', m + '＋' + n], '＝', ['10', String(k)]], { size: 58 });
  var bw = 62, bh = 74, gap = 10, extra = 30;
  var wA = m * (bw + gap) - gap, wB = n * (bw + gap) - gap, total = wA + extra + wB, x0 = 900 - total / 2, y0 = 128;
  for (var i = 0; i < k; i++){
    var x = i < m ? x0 + i * (bw + gap) : x0 + wA + extra + (i - m) * (bw + gap);
    rect(x, y0, bw, bh, { rx: 10, fill: i < m ? SOFT_GOLD : SOFT_BLUE, stroke: i < m ? GOLD : BLUE, w: 1.8 });
    txt(x + bw / 2, y0 + 50, '10', { size: 36, fill: INK, num: true, weight: 600 });
  }
  ubr(x0, x0 + wA, y0 + bh + 22, m + ' 个 10', BRZ);
  ubr(x0 + wA + extra, x0 + total, y0 + bh + 22, n + ' 个 10', BLUE);
  ubr(x0, x0 + total, y0 + bh + 98, '一共 ' + m + '＋' + n + '＝' + k + ' 个 10 相乘', RED);
  rect(380, 404, 1040, 88, { rx: 18, fill: '#FFF6E6', stroke: 'rgba(168,64,45,.30)', w: 1.6 });
  richExpr(470, 460, [['a', 'm'], '·', ['a', 'n'], '＝', ['a', 'm＋n']], { size: 44, fill: RED, center: false });
  txt(810, 458, '同底数幂相乘：底数不变，指数相加', { anchor: 'start', size: 26, fill: INK2 });
  $('#p1-foot').innerHTML = [
    '10²×10⁵＝(10×10)×(10×10×10×10×10)＝10<sup>7</sup>：2 个 10 乘 5 个 10，一共 7 个 10。指数 2＋5＝7。',
    '10³×10⁴＝10<sup>3＋4</sup>＝10<sup>7</sup>：底数 10 不变，指数 3＋4＝7。',
    '10⁷×10³＝10<sup>7＋3</sup>＝10<sup>10</sup>：指数相加，不必把 10 的幂都算出来。',
    '10⁴×10＝10<sup>4</sup>×10<sup>1</sup>＝10<sup>4＋1</sup>＝10<sup>5</sup>：单独的 10 的指数是 1，别漏掉。'
  ][ST.p1 || 0];
}

/* ---------- p2 幂的乘方 ---------- */
function drawP2(){
  var svg = $('#p2-svg'); if (!svg) return; view(svg, 1800);
  var ex = [[10, 2, 3], [10, 4, 2], [10, 5, 3], [2, 3, 4]][ST.p2 || 0], bs = String(ex[0]), m = ex[1], n = ex[2];
  var top = '(' + bs + sup(m) + ')' + sup(n) + '＝', one = bs + sup(m);
  for (var i = 0; i < n; i++){ if (i) top += '·'; top += one; }
  txt(900, 72, top, { size: 46, fill: INK, num: true, weight: 600 });
  var bw = n >= 5 ? 150 : 116, bh = 76, gap = 20, total = n * bw + (n - 1) * gap, x0 = 900 - total / 2, y0 = 104;
  for (i = 0; i < n; i++){
    var x = x0 + i * (bw + gap);
    rect(x, y0, bw, bh, { rx: 12, fill: SOFT_GOLD, stroke: GOLD, w: 1.8 });
    pw(x + bw / 2, y0 + 50, bs, String(m), { size: 38, fill: INK });
  }
  ubr(x0, x0 + total, y0 + bh + 20, n + ' 个 ' + bs + ' 的 ' + m + ' 次方相乘', BRZ);
  var sum = []; for (i = 0; i < n; i++) sum.push(String(m));
  txt(900, 318, '＝' + bs + sup(sum.join('＋')) + '＝' + bs + sup(m + '×' + n) + '＝' + bs + sup(m * n), { size: 46, fill: INK, num: true, weight: 600 });
  rect(450, 366, 900, 92, { rx: 18, fill: '#FFF6E6', stroke: 'rgba(168,64,45,.30)', w: 1.6 });
  txt(560, 426, '(aᵐ)ⁿ＝aᵐⁿ', { anchor: 'start', size: 46, fill: RED, num: true, weight: 600 });
  txt(860, 424, '幂的乘方：底数不变，指数相乘', { anchor: 'start', size: 26, fill: INK2 });
  $('#p2-foot').innerHTML = [
    '(10²)³＝10²×10²×10²：3 个 2 相加得 6，所以 (10²)³＝10<sup>2×3</sup>＝10<sup>6</sup>。',
    '(10⁴)²＝10⁴×10⁴＝10<sup>4＋4</sup>＝10<sup>4×2</sup>＝10<sup>8</sup>。',
    '(10⁵)³＝10<sup>5×3</sup>＝10<sup>15</sup>：指数 5×3＝15。',
    '(2³)⁴＝2<sup>3×4</sup>＝2<sup>12</sup>＝4 096：底数 2 不变，指数 3×4＝12。'
  ][ST.p2 || 0];
}

/* ---------- p3 积的乘方 ---------- */
function drawP3(){
  var svg = $('#p3-svg'); if (!svg) return; view(svg, 1800);
  var s = ST.p3 || 0;
  txt(900, 62, '(ab)ⁿ＝(ab)(ab)…(ab)＝(a·a·…·a)(b·b·…·b)＝aⁿbⁿ（n 个 ab）', { size: 32, fill: INK2, num: true });
  var EX = [
    { orig: '(4×6)³', mid: '4³·6³', res: '64×216＝13 824', note: '4 和 6 都是因式，分别立方' },
    { orig: '(2b)⁵', mid: '2⁵·b⁵', res: '32b⁵', note: '系数 2 也要 5 次方：2⁵＝32' },
    { orig: '(3x³)⁶', mid: '3⁶·(x³)⁶', res: '729x¹⁸', note: '3⁶＝729，(x³)⁶＝x¹⁸（幂的乘方）' },
    { orig: '(−x³y²)³', mid: '−(x³)³·(y²)³', res: '−x⁹y⁶', note: '负号的奇次幂取负号' }
  ];
  var e = EX[s];
  rect(30, 132, 400, 176, { rx: 16, fill: '#FFFCF4', stroke: 'rgba(122,96,60,.25)', w: 1.5 });
  txt(230, 160, '原式', { size: 22, fill: BRZ, weight: 600 });
  txt(230, 250, e.orig, { size: 46, fill: INK, num: true, weight: 600 });
  arrow(438, 220, 520, 220, { stroke: BRZ, w: 3, size: 12 });
  rect(528, 132, 700, 176, { rx: 16, fill: '#FFF6E6', stroke: RED, w: 2.4 });
  txt(878, 160, '每个因式分别乘方', { size: 22, fill: RED, weight: 600 });
  txt(878, 250, e.mid, { size: 46, fill: RED, num: true, weight: 600 });
  arrow(1236, 220, 1318, 220, { stroke: BRZ, w: 3, size: 12 });
  rect(1326, 132, 444, 176, { rx: 16, fill: '#FFFCF4', stroke: 'rgba(122,96,60,.25)', w: 1.5 });
  txt(1548, 160, '再把幂相乘', { size: 22, fill: BRZ, weight: 600 });
  txt(1548, 250, e.res, { size: 46, fill: JADE, num: true, weight: 600 });
  txt(900, 344, e.note, { size: 25, fill: INK3 });
  rect(400, 368, 1000, 86, { rx: 18, fill: '#FFF6E6', stroke: 'rgba(168,64,45,.30)', w: 1.6 });
  txt(470, 424, '(ab)ⁿ＝aⁿbⁿ', { anchor: 'start', size: 44, fill: RED, num: true, weight: 600 });
  txt(800, 422, '积的乘方：每个因式分别乘方，再相乘', { anchor: 'start', size: 26, fill: INK2 });
  $('#p3-foot').innerHTML = [
    '(4×6)³＝(4×6)(4×6)(4×6)＝(4×4×4)(6×6×6)＝4³×6³＝64×216＝13 824。',
    '(2b)⁵＝2⁵·b⁵＝32b⁵：系数 2 是一个因式，必须一起乘方。',
    '(3x³)⁶＝3⁶·(x³)⁶＝729·x¹⁸＝729x¹⁸：先积的乘方，再幂的乘方。',
    '(−x³y²)³＝(−1)³·(x³)³·(y²)³＝−x⁹y⁶：负因式的奇次幂为负。'
  ][s];
}

/* ---------- p4 单项式的乘法 ---------- */
function drawP4(){
  var svg = $('#p4-svg'); if (!svg) return; view(svg, 1800);
  var EX = [
    { orig: [['3b', '3'], '×', { fr: ['5', '6'] }, ['b', '2']],
      c: ['3 × ', { fr: ['5', '6'] }, ' ＝ ', { fr: ['5', '2'] }],
      p: [['b', '3'], '·', ['b', '2'], '＝', ['b', '5']],
      o: ['没有只在某一个单项式里出现的字母'],
      res: [{ fr: ['5', '2'] }, ['b', '5']] },
    { orig: [['−6ay', '3'], '·(−', ['a', '2'], ')'],
      c: ['(−6) × (−1) ＝ 6'],
      p: ['a · ', ['a', '2'], ' ＝ ', ['a', '3']],
      o: ['y³ 照抄：', ['y', '3']],
      res: [['6a', '3'], ['y', '3']] },
    { orig: '(−3x)³·5x²y',
      c: ['先算 (−3x)³＝−27x³，再 (−27) × 5 ＝ −135'],
      p: [['x', '3'], '·', ['x', '2'], '＝', ['x', '5']],
      o: ['y 照抄：y'],
      res: '−135x⁵y' },
    { orig: '2×10⁴ × 6×10³ × 10⁷',
      c: ['2 × 6 ＝ 12'],
      p: [['10', '4'], '·', ['10', '3'], '·', ['10', '7'], '＝', ['10', '14']],
      o: ['没有其余字母'],
      res: '12×10¹⁴ ＝ 1.2×10¹⁵' }
  ];
  var s = ST.p4 || 0, e = EX[s];
  if (typeof e.orig === 'string') txt(900, 80, e.orig, { size: 48, fill: INK, num: true, weight: 600 }); else richExpr(900, 80, e.orig, { size: 46 });
  arrow(900, 94, 900, 118, { stroke: BRZ, w: 2.6, size: 11 });
  var rows = [['① 系数相乘', e.c], ['② 同底数幂相乘', e.p], ['③ 其余字母照抄', e.o]];
  for (var i = 0; i < 3; i++){
    var y = 124 + i * 78;
    rect(120, y, 1560, 68, { rx: 14, fill: '#FFFCF4', stroke: 'rgba(122,96,60,.22)', w: 1.4 });
    txt(150, y + 43, rows[i][0], { anchor: 'start', size: 26, fill: BRZ, weight: 600 });
    richExpr(380, y + 45, rows[i][1], { size: 36, center: false });
  }
  rect(120, 368, 1560, 92, { rx: 16, fill: '#FFF6E6', stroke: 'rgba(168,64,45,.32)', w: 1.8 });
  txt(150, 426, '所以，原式 ＝', { anchor: 'start', size: 30, fill: INK2, weight: 600 });
  if (typeof e.res === 'string') txt(480, 432, e.res, { anchor: 'start', size: 52, fill: RED, num: true, weight: 600 }); else richExpr(480, 432, e.res, { size: 50, fill: RED, center: false });
  $('#p4-foot').innerHTML = [
    '3b³×(5/6)b²＝(3×5/6)(b³·b²)＝(5/2)b⁵：系数相乘，同底数幂 b³·b²＝b⁵。',
    '(−6ay³)(−a²)＝[(−6)×(−1)](a·a²)y³＝6a³y³：负负得正，y³ 只在一个因式里，照抄。',
    '(−3x)³·(5x²y)：先算积的乘方得 −27x³，再乘 5x²y，得 −135x⁵y。',
    '(2×10⁴)(6×10³)×10⁷＝(2×6)(10⁴×10³×10⁷)＝12×10¹⁴＝1.2×10¹⁵。'
  ][s];
}

/* ---------- p5 单项式与多项式相乘 ---------- */
function drawP5(){
  var svg = $('#p5-svg'); if (!svg) return; view(svg, 1800);
  var s = ST.p5 || 0;
  if (s === 0){
    var x0 = 300, y0 = 64, wb = 440, wm = 300, h = 260, xs = x0 + wb;
    rect(x0, y0, wb, h, { fill: SOFT_GOLD, stroke: GOLD, w: 2.2 });
    rect(xs, y0, wm, h, { fill: SOFT_BLUE, stroke: BLUE, w: 2.2 });
    txt(x0 + wb / 2, y0 + h / 2 + 14, 'ab', { size: 46, fill: INK, num: true, weight: 600 });
    txt(xs + wm / 2, y0 + h / 2 + 14, 'am', { size: 46, fill: INK, num: true, weight: 600 });
    ubr(x0, xs, y0 + h + 20, 'b', BRZ);
    ubr(xs, xs + wm, y0 + h + 20, 'm', BLUE);
    ubr(x0, xs + wm, y0 + h + 94, '长 b＋m', RED);
    rbr(x0 - 24, y0, y0 + h, 'a', BRZ);
    txt(1120, 130, '整幅画是一个长方形：长 b＋m，宽 a', { anchor: 'start', size: 28, fill: INK2 });
    richExpr(1120, 216, ['面积 ＝ a(', 'b＋m', ')'], { size: 46, center: false });
    richExpr(1120, 300, ['＝ ab ＋ am'], { size: 46, fill: JADE, center: false });
    richExpr(1080, 404, ['a(b＋m) ＝ ab ＋ am'], { size: 46, fill: RED, center: false });
    $('#p5-foot').innerHTML = '把宽为 a、长为 b＋m 的长方形竖着切一刀，分成 a×b 与 a×m 两块：整块面积 a(b＋m) 等于两块面积之和 ab＋am——这就是分配律。';
  } else if (s === 1){
    richExpr(900, 84, [['2a', '2'], 'b', ' · ( ', { fr: ['1', '2'] }, 'ab − 3ab', ['', '2'], ' )'], { size: 50 });
    path('M 900 108 L 500 168', { stroke: BRZ, w: 2.6 }); arrow(500, 166, 500, 182, { stroke: BRZ, w: 2.6, size: 11 });
    path('M 900 108 L 1300 168', { stroke: BRZ, w: 2.6 }); arrow(1300, 166, 1300, 182, { stroke: BRZ, w: 2.6, size: 11 });
    rect(110, 186, 760, 116, { rx: 16, fill: SOFT_JADE, stroke: JADE, w: 1.6 });
    richExpr(490, 238, [['2a', '2'], 'b · ', { fr: ['1', '2'] }, 'ab'], { size: 38, fill: INK2 });
    richExpr(490, 286, ['＝ ', ['a', '3'], ['b', '2']], { size: 40, fill: JADE });
    rect(930, 186, 760, 116, { rx: 16, fill: SOFT_BLUE, stroke: BLUE, w: 1.6 });
    richExpr(1310, 238, [['2a', '2'], 'b · (−3ab', ['', '2'], ')'], { size: 38, fill: INK2 });
    richExpr(1310, 286, ['＝ −6', ['a', '3'], ['b', '3']], { size: 40, fill: BLUE });
    rect(380, 348, 1040, 96, { rx: 18, fill: '#FFF6E6', stroke: 'rgba(168,64,45,.32)', w: 1.8 });
    richExpr(900, 410, [['2a', '2'], 'b(', { fr: ['1', '2'] }, 'ab − 3ab', ['', '2'], ') ＝ ', ['a', '3'], ['b', '2'], ' − 6', ['a', '3'], ['b', '3']], { size: 42, fill: RED });
    $('#p5-foot').innerHTML = '2a²b·(½ab−3ab²)＝2a²b·½ab＋2a²b·(−3ab²)＝a³b²−6a³b³：单项式分别乘多项式的每一项，再把积相加。';
  } else {
    richExpr(900, 84, ['( ', { fr: ['1', '3'] }, 'x − ', { fr: ['3', '4'] }, 'xy ) · (−12y)'], { size: 50 });
    path('M 860 108 L 480 168', { stroke: BRZ, w: 2.6 }); arrow(480, 166, 480, 182, { stroke: BRZ, w: 2.6, size: 11 });
    path('M 940 108 L 1320 168', { stroke: BRZ, w: 2.6 }); arrow(1320, 166, 1320, 182, { stroke: BRZ, w: 2.6, size: 11 });
    rect(110, 186, 760, 116, { rx: 16, fill: SOFT_JADE, stroke: JADE, w: 1.6 });
    richExpr(490, 238, [{ fr: ['1', '3'] }, 'x · (−12y)'], { size: 40, fill: INK2 });
    richExpr(490, 286, ['＝ −4xy'], { size: 40, fill: JADE });
    rect(930, 186, 760, 116, { rx: 16, fill: SOFT_BLUE, stroke: BLUE, w: 1.6 });
    richExpr(1310, 238, ['(−', { fr: ['3', '4'] }, 'xy) · (−12y)'], { size: 40, fill: INK2 });
    richExpr(1310, 286, ['＝ ＋9xy', ['', '2']], { size: 40, fill: BLUE });
    rect(380, 348, 1040, 96, { rx: 18, fill: '#FFF6E6', stroke: 'rgba(168,64,45,.32)', w: 1.8 });
    richExpr(900, 410, ['( ', { fr: ['1', '3'] }, 'x − ', { fr: ['3', '4'] }, 'xy ) · (−12y) ＝ −4xy ＋ 9xy', ['', '2']], { size: 42, fill: RED });
    $('#p5-foot').innerHTML = '(⅓x−¾xy)·(−12y)＝⅓x·(−12y)＋(−¾xy)·(−12y)＝−4xy＋9xy²：每一项都乘 (−12y)，符号“负×负＝正”。';
  }
}

/* ---------- p6 多项式的乘法 ---------- */
function drawP6(){
  var svg = $('#p6-svg'); if (!svg) return; view(svg, 1800);
  var s = ST.p6 || 0;
  var x0 = 250, y0 = 70, wb = 330, wm = 220, ha = 170, hn = 120, xs = x0 + wb, ys = y0 + ha;
  var cells = [
    { x: x0, y: y0, w: wb, h: ha, t: 'ab', fill: SOFT_GOLD, stroke: GOLD, row: 0 },
    { x: xs, y: y0, w: wm, h: ha, t: 'am', fill: SOFT_BLUE, stroke: BLUE, row: 0 },
    { x: x0, y: ys, w: wb, h: hn, t: 'nb', fill: SOFT_JADE, stroke: JADE, row: 1 },
    { x: xs, y: ys, w: wm, h: hn, t: 'nm', fill: SOFT_RED, stroke: RED, row: 1 }
  ];
  cells.forEach(function(c){
    var dim = (s === 1 && c.row === 1) || (s === 2 && c.row === 0);
    var hi = (s === 1 && c.row === 0) || (s === 2 && c.row === 1);
    rect(c.x, c.y, c.w, c.h, { fill: c.fill, stroke: hi ? RED : c.stroke, w: hi ? 3 : 1.8, op: dim ? 0.24 : 1 });
    txt(c.x + c.w / 2, c.y + c.h / 2 + 12, c.t, { size: 40, fill: INK, num: true, weight: 600, op: dim ? 0.24 : 1 });
  });
  if (s === 0) rect(x0 - 4, y0 - 4, wb + wm + 8, ha + hn + 8, { rx: 6, stroke: RED, w: 3.4 });
  txt(x0 + wb / 2, y0 - 14, 'b', { size: 28, fill: BRZ, weight: 600 });
  txt(xs + wm / 2, y0 - 14, 'm', { size: 28, fill: BRZ, weight: 600 });
  rbr(x0 - 22, y0, ys, 'a', BRZ);
  rbr(x0 - 22, ys, ys + hn, 'n', BRZ);
  ubr(x0, x0 + wb + wm, ys + hn + 16, 'b＋m', BRZ);
  richExpr(1090, 130, ['(', 'a＋n', ')(', 'b＋m', ')'], { size: 44, op: s === 0 ? 1 : 0.32, fill: s === 0 ? RED : INK });
  richExpr(1080, 222, ['＝ a(', 'b＋m', ') ＋ n(', 'b＋m', ')'], { size: 40, op: s >= 1 ? 1 : 0.28, fill: s === 1 ? RED : INK });
  richExpr(1080, 314, ['＝ ab ＋ am ＋ nb ＋ nm'], { size: 40, op: s >= 2 ? 1 : 0.28, fill: s === 2 ? RED : INK });
  rect(1040, 358, 700, 86, { rx: 16, fill: s === 3 ? '#FFF6E6' : 'none', stroke: s === 3 ? 'rgba(168,64,45,.36)' : 'none', w: 1.8, op: s === 3 ? 1 : 0 });
  richExpr(1080, 412, ['(', 'a＋n', ')(', 'b＋m', ') ＝ ab＋am＋nb＋nm'], { size: 30, op: s === 3 ? 1 : 0.22, fill: s === 3 ? RED : INK });
  $('#p6-foot').innerHTML = [
    '整块看：长方形长为 b＋m、宽为 a＋n，面积是 (a＋n)(b＋m)。',
    '横切一刀：上面一块 a×(b＋m)，下面一块 n×(b＋m)，面积和 a(b＋m)＋n(b＋m)，仍是整块的两部分。',
    '再竖切一刀：上面的 a(b＋m) 分成 ab、am；下面的 n(b＋m) 分成 nb、nm。',
    '四块相加：ab＋am＋nb＋nm。比较两种算法，得 (a＋n)(b＋m)＝ab＋am＋nb＋nm。'
  ][s];
}

/* ---------- p7 平方差公式 ---------- */
function drawP7(){
  var svg = $('#p7-svg'); if (!svg) return; view(svg, 1800);
  var s = ST.p7 || 0, a = 210, b = 70, ax = 120, ay = 66;
  /* 图甲：L 形 */
  var d = 'M ' + ax + ' ' + ay + ' L ' + (ax + a - b) + ' ' + ay + ' L ' + (ax + a - b) + ' ' + (ay + b) +
    ' L ' + (ax + a) + ' ' + (ay + b) + ' L ' + (ax + a) + ' ' + (ay + a) + ' L ' + ax + ' ' + (ay + a) + ' Z';
  path(d, { fill: SOFT_RED, stroke: RED, w: s === 0 ? 3.2 : 1.8, op: s === 2 ? 0.55 : 1 });
  if (s === 0){ rect(ax + a - b, ay, b, b, { fill: 'none', stroke: RED, w: 1.6, dash: '6 5' }); txt(ax + a - b / 2, ay + b / 2 + 8, '剪去', { size: 20, fill: RED }); }
  txt(ax - 16, ay + a / 2 + 8, 'a', { size: 28, fill: BRZ, weight: 600 });
  txt(ax + a / 2, ay + a + 34, 'a', { size: 28, fill: BRZ, weight: 600 });
  txt(ax + a - b / 2, ay - 10, 'b', { size: 24, fill: BRZ, weight: 600 });
  txt(ax + a + 14, ay + b + 22, 'b', { size: 24, fill: BRZ, weight: 600 });
  txt(ax + 110, ay + a + 92, '图甲：阴影（L 形）', { size: 24, fill: INK3 });
  /* 图乙：拼成的长方形 */
  var bx = 560, by = 136, bw = a + b, bh = a - b, xs = bx + a;
  rect(bx, by, a, bh, { fill: SOFT_BLUE, stroke: BLUE, w: s === 1 || s === 2 ? 2.8 : 1.8 });
  rect(xs, by, b, bh, { fill: SOFT_GOLD, stroke: GOLD, w: s === 1 || s === 2 ? 2.8 : 1.8 });
  txt(bx - 16, by + bh / 2 + 8, 'a−b', { anchor: 'end', size: 26, fill: BRZ, weight: 600 });
  txt(bx + a / 2, by + bh + 34, 'a', { size: 28, fill: BRZ, weight: 600 });
  txt(xs + b / 2, by + bh + 34, 'b', { size: 28, fill: BRZ, weight: 600 });
  ubr(bx, bx + bw, by + bh + 58, '长 a＋b', RED);
  txt(bx + a / 2 - 30, by - 14, '宽 a−b', { size: 24, fill: BLUE });
  txt(bx + 150, by + bh + 144, '图乙：拼成长方形', { size: 24, fill: INK3 });
  /* 右栏 */
  function fbox(y, parts, on, dim){
    rect(960, y, 800, 84, { rx: 16, fill: on ? '#FFF6E6' : '#FFFCF4', stroke: on ? 'rgba(168,64,45,.40)' : 'rgba(122,96,60,.22)', w: on ? 2.2 : 1.4 });
    richExpr(1360, y + 54, parts, { size: 38, fill: on ? RED : INK, op: dim ? 0.36 : 1 });
  }
  fbox(56, ['S甲 ＝ ', ['a', '2'], ' − ', ['b', '2']], s === 0, false);
  fbox(160, ['S乙 ＝ (', 'a＋b', ')(', 'a−b', ')'], s === 1, false);
  fbox(300, ['(', 'a＋b', ')(', 'a−b', ') ＝ ', ['a', '2'], ' − ', ['b', '2']], s === 2, s !== 2);
  txt(1360, 442, [
    '图甲：大正方形 a² 剪去小正方形 b²，阴影面积 a²−b²',
    '图乙：L 形剪开拼成长方形，长 a＋b，宽 a−b，面积 (a＋b)(a−b)',
    '同一个阴影面积相等：(a＋b)(a−b)＝a²−b²'
  ][s], { size: 23, fill: INK3 });
  $('#p7-foot').innerHTML = [
    '图甲：边长为 a 的正方形剪去一个边长为 b 的小正方形，阴影（L 形）面积 S＝a²−b²。',
    '图乙：把 L 形剪开重新拼合，得到长 a＋b、宽 a−b 的长方形，面积 S＝(a＋b)(a−b)。',
    '两图阴影面积相等，所以 (a＋b)(a−b)＝a²−b²，这就是平方差公式。'
  ][s];
}

/* ---------- p8 完全平方公式 ---------- */
function drawP8(){
  var svg = $('#p8-svg'); if (!svg) return; view(svg, 1800);
  var s = ST.p8 || 0;
  if (s === 0){
    var a = 170, b = 120, x0 = 250, y0 = 66, xs = x0 + a, ys = y0 + a;
    rect(x0, y0, a, a, { fill: SOFT_RED, stroke: RED, w: 2 });
    rect(xs, y0, b, a, { fill: SOFT_GOLD, stroke: GOLD, w: 2 });
    rect(x0, ys, a, b, { fill: SOFT_BLUE, stroke: BLUE, w: 2 });
    rect(xs, ys, b, b, { fill: SOFT_JADE, stroke: JADE, w: 2 });
    txt(x0 + a / 2, y0 + a / 2 + 12, 'a²', { size: 40, fill: INK, num: true, weight: 600 });
    txt(xs + b / 2, y0 + a / 2 + 12, 'ab', { size: 36, fill: INK, num: true, weight: 600 });
    txt(x0 + a / 2, ys + b / 2 + 12, 'ab', { size: 36, fill: INK, num: true, weight: 600 });
    txt(xs + b / 2, ys + b / 2 + 12, 'b²', { size: 36, fill: INK, num: true, weight: 600 });
    txt(x0 + a / 2, y0 - 14, 'a', { size: 28, fill: BRZ, weight: 600 });
    txt(xs + b / 2, y0 - 14, 'b', { size: 28, fill: BRZ, weight: 600 });
    txt(x0 - 16, y0 + a / 2 + 8, 'a', { anchor: 'end', size: 28, fill: BRZ, weight: 600 });
    txt(x0 - 16, ys + b / 2 + 8, 'b', { anchor: 'end', size: 28, fill: BRZ, weight: 600 });
    ubr(x0, x0 + a + b, y0 + a + b + 14, 'a＋b', BRZ);
    txt(760, 128, '(a＋b)² ＝ a² ＋ ab ＋ ab ＋ b²', { anchor: 'start', size: 42, fill: INK, num: true, weight: 600 });
    txt(760, 220, '＝ a² ＋ 2ab ＋ b²', { anchor: 'start', size: 50, fill: RED, num: true, weight: 600 });
    txt(760, 296, '大正方形的边长是 a＋b，面积是 (a＋b)²；', { anchor: 'start', size: 26, fill: INK2 });
    txt(760, 334, '它分成四块：a²、ab、ab、b²，面积和 a²＋2ab＋b²。', { anchor: 'start', size: 26, fill: INK2 });
    txt(760, 396, '两数和的平方，等于这两数的平方和，加上这两数积的 2 倍。', { anchor: 'start', size: 25, fill: INK3 });
    $('#p8-foot').innerHTML = '大正方形边长为 a＋b，面积 (a＋b)²；它被分成 a²、ab、ab、b² 四块，所以 (a＋b)²＝a²＋2ab＋b²。';
  } else {
    var a2 = 280, b2 = 90, x0 = 250, y0 = 70, xs = x0 + a2 - b2, ys = y0 + a2 - b2;
    rect(x0, y0, a2 - b2, a2 - b2, { fill: SOFT_RED, stroke: RED, w: 2.4 });
    rect(xs, y0, b2, a2 - b2, { fill: SOFT_GOLD, stroke: GOLD, w: 2 });
    rect(x0, ys, a2 - b2, b2, { fill: SOFT_GOLD, stroke: GOLD, w: 2 });
    rect(xs, ys, b2, b2, { fill: SOFT_BLUE, stroke: BLUE, w: 2 });
    txt(x0 + (a2 - b2) / 2, y0 + (a2 - b2) / 2 + 12, '(a−b)²', { size: 40, fill: INK, num: true, weight: 600 });
    txt(xs + b2 / 2, ys + b2 / 2 + 10, 'b²', { size: 30, fill: INK, num: true, weight: 600 });
    txt(x0 + (a2 - b2) / 2, y0 - 14, 'a−b', { size: 26, fill: BRZ, weight: 600 });
    txt(xs + b2 / 2, y0 - 14, 'b', { size: 26, fill: BRZ, weight: 600 });
    txt(x0 - 16, y0 + (a2 - b2) / 2 + 8, 'a−b', { anchor: 'end', size: 24, fill: BRZ, weight: 600 });
    txt(x0 - 16, ys + b2 / 2 + 8, 'b', { anchor: 'end', size: 26, fill: BRZ, weight: 600 });
    txt(760, 128, '(a−b)² ＝ a² − ab − ab ＋ b²', { anchor: 'start', size: 42, fill: INK, num: true, weight: 600 });
    txt(760, 220, '＝ a² − 2ab ＋ b²', { anchor: 'start', size: 50, fill: RED, num: true, weight: 600 });
    txt(760, 296, '边长 a 的正方形被分成四块：(a−b)²、两块 b(a−b) 和 b²。', { anchor: 'start', size: 26, fill: INK2 });
    txt(760, 334, '所以 (a−b)²＝a² − 2b(a−b) − b²＝a² − 2ab ＋ b²。', { anchor: 'start', size: 26, fill: INK2 });
    txt(760, 372, '也可以把 (a−b)² 写成 [a＋(−b)]²，直接套用两数和的公式。', { anchor: 'start', size: 26, fill: INK2 });
    $('#p8-foot').innerHTML = '把 (a−b)² 看成边长 a 的正方形：去掉两条宽 b 的长方形，多减的 b² 加回来，得 (a−b)²＝a²−2ab＋b²。';
  }
}

/* ---------- p9 整式的化简 ---------- */
function drawP9(){
  var svg = $('#p9-svg'); if (!svg) return; view(svg, 1800);
  var s = ST.p9 || 0;
  var rows = [
    { tag: '原式', s: '(2x−1)(2x＋1) − (4x＋3)(x−6)' },
    { tag: '平方差 ＋ 多项式乘法', s: '＝ (4x² − 1) − (4x² − 24x ＋ 3x − 18)' },
    { tag: '去括号（括号前是“−”，逐项变号）', s: '＝ 4x² − 1 − 4x² ＋ 24x − 3x ＋ 18' },
    { tag: '合并同类项', s: '＝ 21x ＋ 17' }
  ];
  for (var i = 0; i < 4; i++){
    var y = 42 + i * 104, on = i === s, fut = i > s, op = fut ? 0.34 : 1;
    rect(90, y, 1620, 88, { rx: 16, fill: on ? '#FFF6E6' : '#FFFCF4', stroke: on ? RED : 'rgba(122,96,60,.22)', w: on ? 2.8 : 1.4, op: fut ? 0.5 : 1 });
    txt(130, y + 58, rows[i].s, { anchor: 'start', size: 46, fill: on ? RED : INK, op: op, num: true, weight: 600 });
    txt(1678, y + 32, rows[i].tag, { anchor: 'end', size: 22, fill: on ? RED : BRZ, weight: 600, op: op });
  }
  $('#p9-foot').innerHTML = [
    '要化简的式子：(2x−1)(2x＋1)−(4x＋3)(x−6)。',
    '(2x−1)(2x＋1) 用平方差公式得 4x²−1；(4x＋3)(x−6) 按多项式乘法得 4x²−24x＋3x−18，合并为 4x²−21x−18。',
    '去括号：括号前是“−”，括号里每一项都要变号：−1 不变，−21x 变 ＋21x，−18 变 ＋18。',
    '合并同类项：4x² 与 −4x² 抵消，21x＋17 就是最简结果。'
  ][s];
}

/* ---------- p10 同底数幂的除法 ---------- */
function drawP10(){
  var svg = $('#p10-svg'); if (!svg) return; view(svg, 1800);
  var ex = [
    { b: '2', m: 5, n: 3, val: ' ＝ 4' },
    { b: '10', m: 8, n: 5, val: ' ＝ 1 000' },
    { b: 'a', m: 6, n: 2, val: '' },
    { b: '(−x)', m: 4, n: 1, val: ' ＝ −x³' }
  ][ST.p10 || 0];
  var b = ex.b, m = ex.m, n = ex.n, k = m - n;
  var parts = [[b, String(m)], ' ÷ ', [b, String(n)], ' ＝ ', [b, m + '−' + n], ' ＝ ', [b, String(k)]];
  if (ex.val) parts.push(ex.val);
  richExpr(900, 62, parts, { size: 46 });
  var bw = 56, gap = 10, numW = m * (bw + gap) - gap, denW = n * (bw + gap) - gap;
  var nx0 = 900 - numW / 2, dx0 = 900 - denW / 2, ny = 96, dy = 204, bh = 56, fsz = b.length > 1 ? 24 : 30;
  for (var i = 0; i < m; i++){
    var x = nx0 + i * (bw + gap), cut = i < n;
    rect(x, ny, bw, bh, { rx: 8, fill: cut ? '#F1EBDD' : SOFT_GOLD, stroke: cut ? LN2 : GOLD, w: 1.6, op: cut ? 0.7 : 1 });
    txt(x + bw / 2, ny + 38, b, { size: fsz, fill: INK, num: true, weight: 600, op: cut ? 0.45 : 1 });
    if (cut) line(x + 8, ny + bh - 8, x + bw - 8, ny + 8, { stroke: RED, w: 2.6, cap: 'round' });
  }
  for (i = 0; i < n; i++){
    var xd = dx0 + i * (bw + gap);
    rect(xd, dy, bw, bh, { rx: 8, fill: '#F1EBDD', stroke: LN2, w: 1.6, op: 0.7 });
    txt(xd + bw / 2, dy + 38, b, { size: fsz, fill: INK, num: true, weight: 600, op: 0.45 });
    line(xd + 8, dy + bh - 8, xd + bw - 8, dy + 8, { stroke: RED, w: 2.6, cap: 'round' });
  }
  line(900 - Math.max(numW, denW) / 2 - 24, 176, 900 + Math.max(numW, denW) / 2 + 24, 176, { stroke: INK, w: 2.4 });
  txt(nx0 - 20, ny + 38, '分子', { anchor: 'end', size: 24, fill: INK3 });
  txt(dx0 - 20, dy + 38, '分母', { anchor: 'end', size: 24, fill: INK3 });
  txt(nx0 + numW + 22, ny + 38, m + ' 个', { anchor: 'start', size: 24, fill: INK3 });
  txt(dx0 + denW + 22, dy + 38, n + ' 个', { anchor: 'start', size: 24, fill: INK3 });
  txt(900, 320, '上下约去 ' + n + ' 对，分子还剩 ' + k + ' 个 ' + b + ' 相乘 —— 指数 ' + m + '−' + n + '＝' + k, { size: 30, fill: JADE, weight: 600 });
  rect(360, 358, 1080, 96, { rx: 18, fill: '#FFF6E6', stroke: 'rgba(168,64,45,.30)', w: 1.6 });
  richExpr(470, 420, [['a', 'm'], ' ÷ ', ['a', 'n'], '＝', ['a', 'm−n']], { size: 44, fill: RED, center: false });
  txt(880, 418, '同底数幂相除：底数不变，指数相减', { anchor: 'start', size: 28, fill: INK2 });
  $('#p10-foot').innerHTML = [
    '2⁵÷2³＝2<sup>5−3</sup>＝2²＝4：分子 5 个 2，分母 3 个 2，约去 3 对，还剩 2 个 2。',
    '10⁸÷10⁵＝10<sup>8−5</sup>＝10³＝1 000。',
    'a⁶÷a²＝a<sup>6−2</sup>＝a⁴（a≠0）。',
    '(−x)⁴÷(−x)＝(−x)<sup>4−1</sup>＝(−x)³＝−x³：把 −x 看成一个整体作底数。'
  ][ST.p10 || 0];
}

/* ---------- p11 零指数幂与负整数指数幂 ---------- */
function drawP11(){
  var svg = $('#p11-svg'); if (!svg) return; view(svg, 1800);
  var s = ST.p11 || 0;
  if (s === 0){
    txt(130, 88, '按除法法则算：', { anchor: 'start', size: 28, fill: BRZ, weight: 600 });
    txt(130, 156, '5³ ÷ 5³ ＝ 5³⁻³ ＝ 5⁰', { anchor: 'start', size: 50, fill: INK, num: true, weight: 600 });
    txt(130, 244, '按除法的意义算：两个相同的数（不为 0）相除，商是 1', { anchor: 'start', size: 28, fill: BRZ, weight: 600 });
    txt(130, 312, '5³ ÷ 5³ ＝ 1', { anchor: 'start', size: 50, fill: INK, num: true, weight: 600 });
    txt(130, 420, '所以　5⁰ ＝ 1', { anchor: 'start', size: 54, fill: RED, weight: 600 });
    rect(1080, 86, 640, 164, { rx: 22, fill: '#FFF6E6', stroke: 'rgba(168,64,45,.32)', w: 2 });
    txt(1150, 186, 'a⁰ ＝ 1', { anchor: 'start', size: 64, fill: RED, num: true, weight: 600 });
    txt(1510, 186, '（a ≠ 0）', { anchor: 'start', size: 30, fill: INK2 });
    txt(1400, 308, '任何不等于零的数的零次幂都等于 1。', { size: 27, fill: INK2 });
    txt(1400, 368, '底数不能为 0：0⁰ 没有意义。', { size: 26, fill: INK3 });
    txt(1400, 428, '这样 aᵐ÷aⁿ＝aᵐ⁻ⁿ 在 m＝n 时也成立。', { size: 26, fill: INK3 });
    $('#p11-foot').innerHTML = '规定 a⁰＝1（a≠0）。例：5³÷5³＝5³⁻³＝5⁰，而 5³÷5³＝1，所以 5⁰＝1。';
  } else if (s === 1){
    txt(130, 88, '按除法法则算：', { anchor: 'start', size: 28, fill: BRZ, weight: 600 });
    txt(130, 156, '3³ ÷ 3⁵ ＝ 3³⁻⁵ ＝ 3⁻²', { anchor: 'start', size: 50, fill: INK, num: true, weight: 600 });
    txt(130, 244, '按除法的意义算（约分）：', { anchor: 'start', size: 28, fill: BRZ, weight: 600 });
    txt(130, 322, '3³ ÷ 3⁵ ＝ ', { anchor: 'start', size: 50, fill: INK, num: true, weight: 600 });
    var xe = 130 + textW('3³ ÷ 3⁵ ＝ ', 50) * 1.04;
    sfrac(xe + 96, 300, '3×3×3', '3×3×3×3×3', { size: 30, fill: INK });
    richExpr(xe + 100, 322, ['＝ ', { fr: ['1', '3²'] }, ' ＝ ', { fr: ['1', '9'] }], { size: 48, fill: JADE, center: false });
    txt(130, 434, '所以　3⁻² ＝ ', { anchor: 'start', size: 54, fill: RED, weight: 600 });
    var xf = 130 + textW('所以　3⁻² ＝ ', 54) * 1.02;
    sfrac(xf + 40, 414, '1', '3²', { size: 44, fill: RED }); txt(xf + 100, 434, '＝', { anchor: 'start', size: 54, fill: RED });
    sfrac(xf + 160, 414, '1', '9', { size: 44, fill: RED });
    rect(1080, 96, 640, 176, { rx: 22, fill: '#FFF6E6', stroke: 'rgba(168,64,45,.32)', w: 2 });
    txt(1130, 196, 'a⁻ᵖ ＝ ', { anchor: 'start', size: 64, fill: RED, num: true, weight: 600 });
    sfrac(1510, 176, '1', 'aᵖ', { size: 42, fill: RED });
    txt(1400, 318, '（a ≠ 0，p 是正整数）', { size: 28, fill: INK2 });
    txt(1400, 378, '任何不等于零的数的 −p 次幂，等于这个数的 p 次幂的倒数。', { size: 25, fill: INK2 });
    txt(1400, 438, '负指数表示倒数，不是负数：2⁻²＝1/4，不是 −4。', { size: 25, fill: INK3 });
    $('#p11-foot').innerHTML = '规定 a⁻ᵖ＝1/aᵖ（a≠0，p 是正整数）。例：3⁻²＝1/3²＝1/9。指数从正整数推广到了整数，原有运算法则仍适用。';
  } else {
    txt(130, 88, '用科学记数法表示数：a×10ⁿ（1≤|a|＜10，n 为整数）', { anchor: 'start', size: 28, fill: BRZ, weight: 600 });
    txt(130, 172, '12 000 ＝ 1.2 × 10⁴', { anchor: 'start', size: 48, fill: INK, num: true, weight: 600 });
    txt(130, 262, '0.002 1 ＝ 2.1 × 10⁻³', { anchor: 'start', size: 48, fill: INK, num: true, weight: 600 });
    txt(130, 352, '0.000 050 1 ＝ 5.01 × 10⁻⁵', { anchor: 'start', size: 48, fill: INK, num: true, weight: 600 });
    txt(130, 440, '0.000 050 1 中第一个非零数字 5 的前面有 5 个 0，所以 n＝−5。', { anchor: 'start', size: 27, fill: JADE, weight: 600 });
    rect(1080, 106, 640, 190, { rx: 22, fill: '#FFF6E6', stroke: 'rgba(168,64,45,.32)', w: 2 });
    txt(1400, 182, 'a × 10ⁿ', { size: 58, fill: RED, num: true, weight: 600 });
    txt(1400, 252, '1 ≤ |a| ＜ 10，n 为整数', { size: 28, fill: INK2 });
    txt(1400, 352, '绝对值较大的数：n 为正整数，如 38 400＝3.84×10⁴', { size: 24, fill: INK2 });
    txt(1400, 412, '绝对值较小的数：n 为负整数，如 0.000 050 1＝5.01×10⁻⁵', { size: 24, fill: INK2 });
    $('#p11-foot').innerHTML = '有了负整数指数幂，就能用科学记数法表示绝对值较小的数：0.000 050 1＝5.01×10⁻⁵（小数点向右移 5 位，n＝−5）。';
  }
}

/* ---------- p12 整式的除法 ---------- */
function drawP12(){
  var svg = $('#p12-svg'); if (!svg) return; view(svg, 1800);
  var s = ST.p12 || 0;
  if (s === 0){
    richExpr(900, 82, [['14a', '3'], ['b', '2'], 'x ÷ 4a', ['b', '2']], { size: 54 });
    arrow(900, 98, 900, 128, { stroke: BRZ, w: 2.6, size: 11 });
    var rows = [
      ['系数：', '14 ÷ 4 ＝ ', { fr: ['7', '2'] }],
      ['a：', ['a', '3'], ' ÷ a ＝ ', ['a', '2']],
      ['b：', ['b', '2'], ' ÷ ', ['b', '2'], ' ＝ 1（不写）'],
      ['x：', '只在被除式里出现 → 照抄 x']
    ];
    for (var i = 0; i < 4; i++){
      var y = 140 + i * 68;
      rect(200, y, 1400, 58, { rx: 12, fill: '#FFFCF4', stroke: 'rgba(122,96,60,.22)', w: 1.4 });
      txt(230, y + 38, rows[i][0], { anchor: 'start', size: 30, fill: BRZ, weight: 600 });
      richExpr(420, y + 40, rows[i].slice(1), { size: 36, center: false });
    }
    rect(480, 424, 840, 84, { rx: 18, fill: '#FFF6E6', stroke: 'rgba(168,64,45,.32)', w: 1.8 });
    txt(520, 478, '所以　原式 ＝', { anchor: 'start', size: 32, fill: INK2, weight: 600 });
    richExpr(910, 482, [{ fr: ['7', '2'] }, ['a', '2'], 'x'], { size: 48, fill: RED });
    $('#p12-foot').innerHTML = '14a³b²x÷4ab²＝(14÷4)·a³⁻¹·b²⁻²·x＝(7/2)a²x：只把系数与同底数幂分别相除，只在被除式里含有的字母 x 连同指数照抄。';
  } else {
    richExpr(900, 76, ['(', ['14a', '3'], ' − ', ['7a', '2'], ') ÷ 7a'], { size: 54 });
    path('M 900 96 L 480 156', { stroke: BRZ, w: 2.6 }); arrow(480, 154, 480, 170, { stroke: BRZ, w: 2.6, size: 11 });
    path('M 900 96 L 1320 156', { stroke: BRZ, w: 2.6 }); arrow(1320, 154, 1320, 170, { stroke: BRZ, w: 2.6, size: 11 });
    rect(120, 174, 720, 108, { rx: 16, fill: SOFT_JADE, stroke: JADE, w: 1.6 });
    richExpr(480, 240, [['14a', '3'], ' ÷ 7a ＝ 2', ['a', '2']], { size: 42, fill: INK });
    rect(960, 174, 720, 108, { rx: 16, fill: SOFT_BLUE, stroke: BLUE, w: 1.6 });
    richExpr(1320, 240, ['(−', ['7a', '2'], ') ÷ 7a ＝ −a'], { size: 42, fill: INK });
    rect(300, 316, 1200, 80, { rx: 16, fill: '#FFF6E6', stroke: 'rgba(168,64,45,.32)', w: 1.8 });
    richExpr(900, 368, ['＝ 2', ['a', '2'], ' ＋ (−a) ＝ 2', ['a', '2'], ' − a'], { size: 42, fill: RED });
    richExpr(900, 452, ['再算一步：(15x', ['', '3'], ['y', '5'], ' − 10x', ['', '4'], ['y', '4'], ' − 20x', ['', '3'], ['y', '2'], ') ÷ (−5x', ['', '3'], ['y', '2'], ') ＝ −3y', ['', '3'], ' ＋ 2xy', ['', '2'], ' ＋ 4'], { size: 30, fill: INK2 });
    $('#p12-foot').innerHTML = '多项式除以单项式：先把这个多项式的每一项除以这个单项式，再把商相加。注意逐项带着符号去除，最后的常数项 4 不要漏。';
  }
}

/* ---------- 考点测评 ---------- */
var QS = [
  { kp: '3.1 同底数幂的乘法', stem: '计算 a³·a⁴ 的结果是（　）', opts: ['a¹²', 'a⁷', '2a⁷', 'a⁸¹'], ans: 1, exp: '同底数幂相乘，底数不变，指数相加：a³·a⁴＝a³⁺⁴＝a⁷。' },
  { kp: '3.1 幂的乘方', stem: '计算 (a²)³ 的结果是（　）', opts: ['a⁵', 'a⁶', 'a⁸', '3a²'], ans: 1, exp: '幂的乘方，底数不变，指数相乘：(a²)³＝a²ˣ³＝a⁶。' },
  { kp: '3.1 积的乘方', stem: '计算 (2x)³ 的结果是（　）', opts: ['2x³', '6x³', '8x³', '8x'], ans: 2, exp: '积的乘方，每个因式分别乘方：(2x)³＝2³·x³＝8x³。系数 2 也要立方，别写成 2x³。' },
  { kp: '3.1 幂的混合运算', stem: '计算 (x³)²·x⁴ 的结果是（　）', opts: ['x⁹', 'x¹⁰', 'x²⁴', 'x²'], ans: 1, exp: '(x³)²＝x⁶，再同底数幂相乘：x⁶·x⁴＝x⁶⁺⁴＝x¹⁰。' },
  { kp: '3.2 单项式的乘法', stem: '计算 3a²·2a³ 的结果是（　）', opts: ['6a⁵', '6a⁶', '5a⁵', '6a⁹'], ans: 0, exp: '系数相乘 3×2＝6，同底数幂相乘 a²·a³＝a⁵，结果是 6a⁵。' },
  { kp: '3.2 单项式与多项式相乘', stem: '计算 −2a(a−3b) 的结果是（　）', opts: ['−2a²−6ab', '−2a²＋6ab', '−2a²−3b', '2a²−6ab'], ans: 1, exp: '单项式乘多项式的每一项：−2a·a＋(−2a)·(−3b)＝−2a²＋6ab。注意符号“负负得正”。' },
  { kp: '3.3 多项式的乘法', stem: '计算 (x＋2)(x−3) 的结果是（　）', opts: ['x²−6', 'x²−x−6', 'x²＋x−6', 'x²−5x−6'], ans: 1, exp: '(x＋2)(x−3)＝x²−3x＋2x−6＝x²−x−6，有同类项要合并。' },
  { kp: '3.4 平方差公式', stem: '计算 102×98 的结果是（　）', opts: ['9 996', '9 900', '10 000', '9 994'], ans: 0, exp: '(100＋2)(100−2)＝100²−2²＝10 000−4＝9 996。' },
  { kp: '3.4 完全平方公式', stem: '下列计算正确的是（　）', opts: ['(a−2b)²＝a²−4b²', '(a＋b)²＝a²＋b²', '(a−2b)²＝a²−4ab＋4b²', '(2a＋1)²＝4a²＋2a＋1'], ans: 2, exp: '(a−2b)²＝a²−2·a·2b＋(2b)²＝a²−4ab＋4b²。完全平方有三项，不能漏掉 2ab 项。' },
  { kp: '3.6 同底数幂的除法', stem: '计算 a⁸÷a² 的结果是（　）', opts: ['a⁴', 'a⁶', 'a¹⁰', 'a¹⁶'], ans: 1, exp: '同底数幂相除，底数不变，指数相减：a⁸÷a²＝a⁸⁻²＝a⁶（a≠0）。' },
  { kp: '3.6 零指数与负整数指数幂', stem: '计算 2⁻² 的结果是（　）', opts: ['−4', '−1/4', '1/4', '4'], ans: 2, exp: 'a⁻ᵖ＝1/aᵖ：2⁻²＝1/2²＝1/4。负指数表示倒数，不是负数。' },
  { kp: '3.7 整式的除法', stem: '计算 (8x³−4x²)÷(2x) 的结果是（　）', opts: ['4x²−2x', '4x²−2x²', '4x²−2', '4x³−2x'], ans: 0, exp: '多项式除以单项式，逐项相除再相加：8x³÷2x＝4x²，−4x²÷2x＝−2x，所以结果是 4x²−2x。' }
];
var QUIZ_TIP = ['回看 3.1—3.4 的法则与公式', '重点补错题涉及的小节', '可以进入第 4 章的学习'];

DRAW[1] = drawP1; DRAW[2] = drawP2; DRAW[3] = drawP3; DRAW[4] = drawP4;
DRAW[5] = drawP5; DRAW[6] = drawP6; DRAW[7] = drawP7; DRAW[8] = drawP8;
DRAW[9] = drawP9; DRAW[10] = drawP10; DRAW[11] = drawP11; DRAW[12] = drawP12;