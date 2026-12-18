/* ================= 第 5 章 分式 · 绘制 ================= */
function rxW(parts, fs){
  var w = 0;
  parts.forEach(function(p){
    if (typeof p === 'string') w += textW(p, fs) * 1.02 + fs * 0.10;
    else if (p.fr) w += Math.max(textW(p.fr[0], fs * 0.90) * 1.04, textW(p.fr[1], fs * 0.90) * 1.04) + 16 + fs * 0.14;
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
      var w = Math.max(textW(p.fr[0], fs * 0.90) * 1.04, textW(p.fr[1], fs * 0.90) * 1.04) + 16;
      sfrac(x + w / 2 + 4, y - fs * 0.28, p.fr[0], p.fr[1], { size: Math.round(fs * 0.86), fill: fill, weight: wt });
      x += w + fs * 0.22;
    }
  });
  return x;
}
function frW(n, d, fs){ return Math.max(textW(n, fs * 0.86), textW(d, fs * 0.86)) * 1.04 + 18; }

/* 通用“分式变形”舞台：原式 → 变形（因式分解/通分）→ 结果 */
function flow(ex, opt){
  opt = opt || {};
  var l1 = opt.l1 || '① 变形 · 因式分解', l2 = opt.l2 || '② 约分得最简分式';
  richExpr(900, 90, ex.orig, { size: 44 });
  arrow(900, 120, 900, 140, { stroke: BRZ, w: 2.6, size: 11 });
  var midY0 = 144, midH = ex.multi ? 142 : 120;
  rect(100, midY0, 1600, midH, { rx: 16, fill: SOFT_JADE, stroke: JADE, w: 1.6 });
  txt(130, midY0 + 30, l1, { anchor: 'start', size: 23, fill: JADE, weight: 600 });
  if (ex.multi){
    richExpr(900, midY0 + 62, ex.multi[0], { size: 31 });
    richExpr(900, midY0 + 118, ex.multi[1], { size: 31 });
  } else {
    richExpr(900, midY0 + 84, ex.mid, { size: 38 });
  }
  var y2 = midY0 + midH + 8;
  arrow(900, y2, 900, y2 + 18, { stroke: BRZ, w: 2.6, size: 11 });
  var by = y2 + 24, bh = 108;
  rect(220, by, 1360, bh, { rx: 18, fill: '#FFF6E6', stroke: 'rgba(168,64,45,.32)', w: 1.8 });
  txt(250, by + 28, l2, { anchor: 'start', size: 23, fill: RED, weight: 600 });
  richExpr(900, by + 82, ex.res, { size: 46, fill: RED });
  txt(900, by + bh + 32, ex.note, { size: 24, fill: INK3 });
}

/* ---------- p1 分式的意义 ---------- */
function drawP1(){
  var svg = $('#p1-svg'); if (!svg) return; view(svg, 1800);
  var s = ST.p1 || 0;
  if (s === 0){
    var BX = [80, 640, 1200], BW = 520;
    var TOP = ['b ÷ a', '7 ÷ p', '(2x－3) ÷ (x＋2)'];
    var LOW = [[{ fr: ['b', 'a'] }], [{ fr: ['7', 'p'] }], [{ fr: ['2x－3', 'x＋2'] }]];
    for (var i = 0; i < 3; i++){
      rect(BX[i], 66, BW, 224, { rx: 18, fill: '#FFFCF4', stroke: 'rgba(122,96,60,.26)', w: 1.5 });
      txt(BX[i] + BW / 2, 112, TOP[i], { size: 32, fill: INK2, num: true, weight: 600 });
      txt(BX[i] + BW / 2, 150, '↓', { size: 22, fill: BRZ });
      richExpr(BX[i] + BW / 2, 248, LOW[i], { size: 54, fill: INK });
    }
    rect(180, 318, 1440, 110, { rx: 18, fill: '#FFF6E6', stroke: 'rgba(168,64,45,.32)', w: 1.8 });
    txt(900, 366, '都表示两个整式相除，且除式中含有字母', { size: 28, fill: INK, weight: 600 });
    txt(900, 408, '像这样的代数式叫作分式', { size: 28, fill: RED, weight: 700 });
    $('#p1-foot').innerHTML = '判断分式三看：① 是 A÷B 的形式；② A、B 都是整式；③ 分母 B 中含有字母。';
  } else if (s === 1){
    richExpr(900, 122, [{ fr: ['2x＋1', '3x－5'] }], { size: 56, fill: INK });
    rect(180, 190, 1440, 96, { rx: 16, fill: '#FFFCF4', stroke: 'rgba(122,96,60,.22)', w: 1.5 });
    txt(220, 228, '有意义', { anchor: 'start', size: 25, fill: JADE, weight: 700 });
    richExpr(360, 236, ['分母 3x－5 ≠ 0　→　x ≠ ', { fr: ['5', '3'] }, '　时，分式有意义'], { size: 34, center: false });
    rect(180, 296, 1440, 96, { rx: 16, fill: '#FFFCF4', stroke: 'rgba(122,96,60,.22)', w: 1.5 });
    txt(220, 334, '值为零', { anchor: 'start', size: 25, fill: RED, weight: 700 });
    richExpr(360, 342, ['分子 2x＋1 ＝ 0　→　x ＝ －', { fr: ['1', '2'] }, '　（此时 3x－5 ≠ 0），分式的值为零'], { size: 34, center: false });
    txt(900, 446, '分母为 0 → 分式无意义；　分子为 0 且分母不为 0 → 分式的值为 0', { size: 27, fill: INK3 });
    $('#p1-foot').innerHTML = '分式中字母的取值不能使分母为零；当分母的值为零时，分式就没有意义。';
  } else {
    txt(900, 62, '当 x ＝ 1 时，求分式的值', { size: 30, fill: BRZ, weight: 600 });
    richExpr(900, 176, [{ fr: ['2x＋1', '3x－5'] }, ' ＝ ', { fr: ['2×1＋1', '3×1－5'] }, ' ＝ ', { fr: ['3', '－2'] }, ' ＝ －', { fr: ['3', '2'] }], { size: 52, fill: INK });
    rect(300, 268, 1200, 84, { rx: 16, fill: '#FFF6E6', stroke: 'rgba(168,64,45,.32)', w: 1.8 });
    txt(900, 320, '当 x＝1 时，分式的值是 －3/2', { size: 32, fill: RED, weight: 600 });
    txt(900, 412, '求值：把字母的值代入，按分式的运算算出结果（注意分母不能为 0）。', { size: 26, fill: INK3 });
    $('#p1-foot').innerHTML = '例 1 的第（3）问：代入求值。结论：x≠5/3 时才有意义；x＝－1/2 时值为零；x＝1 时值为 －3/2。';
  }
}

/* ---------- p2 基本性质 ---------- */
function drawP2(){
  var svg = $('#p2-svg'); if (!svg) return; view(svg, 1800);
  var s = ST.p2 || 0;
  if (s === 0){
    richExpr(900, 70, ['分数：', { fr: ['2', '3'] }, ' ＝ ', { fr: ['2×5', '3×5'] }, ' ＝ ', { fr: ['10', '15'] }, '　　', { fr: ['16', '42'] }, ' ＝ ', { fr: ['16÷2', '42÷2'] }, ' ＝ ', { fr: ['8', '21'] }], { size: 32, fill: INK2 });
    rect(250, 150, 1300, 190, { rx: 20, fill: '#FFF6E6', stroke: 'rgba(168,64,45,.32)', w: 2 });
    richExpr(900, 262, [{ fr: ['A', 'B'] }, ' ＝ ', { fr: ['A×M', 'B×M'] }, ' ＝ ', { fr: ['A÷M', 'B÷M'] }, '　（M 是不等于零的整式）'], { size: 52, fill: INK });
    txt(900, 398, '分式的分子与分母都乘（或除以）同一个不等于零的整式，分式的值不变。', { size: 29, fill: INK, weight: 600 });
    txt(900, 452, '类比分数：分数的分子、分母同乘或同除同一个不为零的数，分数的大小不变。', { size: 25, fill: INK3 });
    $('#p2-foot').innerHTML = '基本性质的两大应用：约分（同除以公因式）与通分（同乘适当的整式），通分、约分都要保证所乘（除）的整式不为零。';
  } else if (s === 1){
    txt(900, 56, '不改变分式的值，把分子与分母中各项的系数都化为整数', { size: 28, fill: BRZ, weight: 600 });
    richExpr(900, 150, ['(1)　', { fr: ['x＋⅓y', '½x－y'] }, ' ＝ ', { fr: ['6x＋2y', '3x－6y'] }], { size: 48, fill: INK });
    txt(1440, 132, '分子、分母同乘 6', { anchor: 'end', size: 25, fill: JADE, weight: 600 });
    richExpr(900, 286, ['(2)　', { fr: ['0.2a＋0.5b', '0.7a－b'] }, ' ＝ ', { fr: ['2a＋5b', '7a－10b'] }], { size: 48, fill: INK });
    txt(1440, 268, '分子、分母同乘 10', { anchor: 'end', size: 25, fill: JADE, weight: 600 });
    txt(900, 412, '系数化整的关键：找各系数分母的最小公倍数（或把小数同时扩大 10、100 倍）。', { size: 26, fill: INK3 });
    $('#p2-foot').innerHTML = '做一做第 1 题：分子、分母同乘一个适当的整数，把系数中的小数或分数化为整数，分式的值不变。';
  } else {
    txt(900, 56, '不改变分式的值，把分子与分母的最高次项的系数都化为正数', { size: 28, fill: BRZ, weight: 600 });
    richExpr(900, 150, ['(1)　', { fr: ['－2x－1', 'x－1'] }, ' ＝ ', { fr: ['2x＋1', '1－x'] }], { size: 48, fill: INK });
    txt(1440, 132, '分子、分母同乘 －1', { anchor: 'end', size: 25, fill: JADE, weight: 600 });
    richExpr(900, 286, ['(2)　', { fr: ['3－x', '－x²＋2'] }, ' ＝ ', { fr: ['x－3', 'x²－2'] }], { size: 48, fill: INK });
    txt(1440, 268, '分子、分母同乘 －1', { anchor: 'end', size: 25, fill: JADE, weight: 600 });
    txt(900, 412, '最高次项系数是负数时，分子、分母同乘 －1，各项都要变号。', { size: 26, fill: INK3 });
    $('#p2-foot').innerHTML = '做一做第 2 题：最高次项系数化正，就是分子、分母同乘 －1，分式的值不变。';
  }
}

/* ---------- p3 约分 ---------- */
var EX3 = [
  { orig: [{ fr: ['－8ab²c', '－12a²b'] }], mid: ['＝ ', { fr: ['－4ab·2bc', '－4ab·3a'] }], res: [{ fr: ['2bc', '3a'] }], note: '公因式是 －4ab：系数 8、12 的最大公因数是 4，相同字母 a、b 取最低次幂 ab。' },
  { orig: [{ fr: ['a²＋4a＋4', '－a²＋4'] }], mid: ['＝ ', { fr: ['(a＋2)²', '－(a＋2)(a－2)'] }], res: ['－', { fr: ['a＋2', 'a－2'] }], note: '分子是完全平方式 (a＋2)²；分母提出负号后用平方差公式：－(a＋2)(a－2)。' },
  { orig: [{ fr: ['2x²－16x＋32', '8－2x'] }], mid: ['＝ ', { fr: ['2(x－4)²', '2(4－x)'] }], res: ['4 － x'], note: '先提公因式 2 并约去；再由 (x－4)²＝(4－x)² 约去 (4－x)，结果是整式 4－x。' }
];
function drawP3(){
  var svg = $('#p3-svg'); if (!svg) return; view(svg, 1800);
  var s = ST.p3 || 0;
  flow(EX3[s], { l1: '① 分子、分母分别因式分解', l2: '② 约去公因式' });
  $('#p3-foot').innerHTML = ['公因式 －4ab 的确定：系数取最大公因数 4，字母 a、b 取最低次幂；分子、分母同时除以 －4ab。', '分母－a²＋4＝－(a²－4)＝－(a＋2)(a－2)，分子 a²＋4a＋4＝(a＋2)²——先分解，再约分。', '注意 (x－4)²＝(4－x)²：把 4－x 看作整体，约分后得到整式 4－x。'][s];
}

/* ---------- p4 求值与多项式除法 ---------- */
function drawP4(){
  var svg = $('#p4-svg'); if (!svg) return; view(svg, 1800);
  var s = ST.p4 || 0;
  if (s === 0){
    txt(900, 56, '例 2　已知 x － 3y ＝ 0，求分式的值', { size: 30, fill: BRZ, weight: 600 });
    richExpr(900, 142, [{ fr: ['x²－3xy＋y²', 'x²＋y²'] }], { size: 54, fill: INK });
    txt(900, 236, '由 x － 3y ＝ 0，得 x ＝ 3y', { size: 34, fill: JADE, weight: 600 });
    richExpr(900, 336, ['原式 ＝ ', { fr: ['(3y)²－3·3y·y＋y²', '(3y)²＋y²'] }, ' ＝ ', { fr: ['9y²－9y²＋y²', '9y²＋y²'] }], { size: 38, fill: INK });
    richExpr(900, 440, ['＝ ', { fr: ['y²', '10y²'] }, ' ＝ ', { fr: ['1', '10'] }], { size: 48, fill: RED });
    $('#p4-foot').innerHTML = '条件求值：由 x－3y＝0 得 x＝3y，代入后分子、分母都是 y 的式子，约去 y² 得到常数 1/10。';
  } else {
    richExpr(120, 64, ['(1)  (4x² － 9) ÷ (3 － 2x)'], { size: 36, center: false, fill: INK });
    richExpr(180, 146, ['＝ ', { fr: ['4x²－9', '3－2x'] }, ' ＝ ', { fr: ['(2x＋3)(2x－3)', '3－2x'] }, ' ＝ －(2x＋3) ＝ －2x － 3'], { size: 38, center: false, fill: JADE });
    richExpr(120, 262, ['(2)  (9a² ＋ 6ab ＋ b²) ÷ (9a²b － b³)'], { size: 36, center: false, fill: INK });
    richExpr(180, 348, ['＝ ', { fr: ['(3a＋b)²', 'b(3a＋b)(3a－b)'] }, ' ＝ ', { fr: ['3a＋b', 'b(3a－b)'] }, ' ＝ ', { fr: ['3a＋b', '3ab－b²'] }], { size: 38, center: false, fill: JADE });
    txt(900, 452, '把除法写成分式 → 分子、分母分别因式分解 → 约去公因式，商为整式或最简分式', { size: 26, fill: INK3 });
    $('#p4-foot').innerHTML = '例 3：两个多项式相除，先把被除式÷除式写成分式；3－2x＝－(2x－3)，约分后别丢负号。';
  }
}

/* ---------- p5 分式的乘除 ---------- */
var EX5 = [
  { orig: [{ fr: ['7b', '6a²'] }, ' · ', { fr: ['8a³', '7b²'] }],
    mid: ['＝ ', { fr: ['7b·8a³', '6a²·7b²'] }],
    res: [{ fr: ['4a', '3b'] }],
    note: '分子乘分子、分母乘分母，再约分：7b 与 7b² 约去 7b，8a³ 与 6a² 约去 2a²。' },
  { orig: ['2ab ÷ (', { fr: ['－3b²', 'a'] }, ')'],
    mid: ['＝ 2ab · (', { fr: ['－a', '3b²'] }, ')', ' ＝ ', { fr: ['－2ab·a', '3b²'] }],
    res: ['－', { fr: ['2a²', '3b'] }],
    note: '除以一个分式，乘它的倒数；整式 2ab 看成分母为 1 的式子，先定负号。' },
  { orig: [{ fr: ['a²＋2a', 'a²－6a＋9'] }, ' ÷ ', { fr: ['a²－4', 'a²－3a'] }],
    mid: [{ fr: ['a(a＋2)', '(a－3)²'] }, ' · ', { fr: ['a(a－3)', '(a＋2)(a－2)'] }],
    res: [{ fr: ['a²', '(a－3)(a－2)'] }, ' ＝ ', { fr: ['a²', 'a²－5a＋6'] }],
    note: '分子、分母先因式分解，再把除法变乘法：约去 (a＋2) 与一个 (a－3)，得 a²/((a－3)(a－2))。' },
  { orig: [{ fr: ['m²－16', '12－3m'] }, ' ÷ (m²＋4m)'],
    mid: ['＝ ', { fr: ['(m＋4)(m－4)', '3(4－m)'] }, ' · ', { fr: ['1', 'm(m＋4)'] }],
    res: ['－', { fr: ['1', '3m'] }],
    note: '12－3m＝3(4－m)，4－m＝－(m－4)，负号提到分式前面；约去 (m＋4) 与 (m－4)，得 －1/(3m)。' }
];
function drawP5(){
  var svg = $('#p5-svg'); if (!svg) return; view(svg, 1800);
  var s = ST.p5 || 0;
  flow(EX5[s], { l1: '① 除法变乘法 · 因式分解', l2: '② 约分得最简分式' });
  $('#p5-foot').innerHTML = ['分式乘法：分子、分母分别相乘，结果约分——系数、字母分别约。', '分式除法：乘除式的倒数；整式写成分母为 1 的式子，符号“先定后算”。', '分子、分母是多项式：先因式分解再约分，别把加减项直接约！', '4－m 与 m－4 互为相反数，提负号后约分，结果是 －1/(3m)。'][s];
}

/* ---------- p6 同分母加减 ---------- */
var EX6 = [
  { orig: [{ fr: ['a＋3b', 'a＋b'] }, ' ＋ ', { fr: ['a－b', 'a＋b'] }],
    mid: ['＝ ', { fr: ['a＋3b＋a－b', 'a＋b'] }, ' ＝ ', { fr: ['2(a＋b)', 'a＋b'] }],
    res: ['2'],
    note: '分母不变，分子相加减；(a＋3b)＋(a－b)＝2a＋2b＝2(a＋b)，约去 (a＋b) 得整式 2。' },
  { orig: [{ fr: ['2xy²＋1', '(x－y)²'] }, ' − ', { fr: ['1＋2x²y', '(y－x)²'] }],
    mid: ['＝ ', { fr: ['2xy²＋1－(1＋2x²y)', '(y－x)²'] }, ' ＝ ', { fr: ['2xy(y－x)', '(y－x)²'] }],
    res: [{ fr: ['2xy', 'y－x'] }],
    note: '(y－x)²＝(x－y)²，分母统一为 (y－x)²；分子相减要添括号：－(1＋2x²y)，得 2xy²－2x²y＝2xy(y－x)。' },
  { orig: [{ fr: ['x²－1', 'x²－2x'] }, ' ＋ ', { fr: ['x－1', '2x－x²'] }],
    mid: ['＝ ', { fr: ['x²－1', 'x²－2x'] }, ' − ', { fr: ['x－1', 'x²－2x'] }, ' ＝ ', { fr: ['x²－x', 'x²－2x'] }],
    res: [{ fr: ['x－1', 'x－2'] }],
    note: '2x－x²＝－(x²－2x)，分子添括号：x²－1－(x－1)＝x²－x；约分得 (x－1)/(x－2)，当 x＝3 时值为 2。' }
];
function drawP6(){
  var svg = $('#p6-svg'); if (!svg) return; view(svg, 1800);
  var s = ST.p6 || 0;
  flow(EX6[s], { l1: '① 分母不变，分子相加减', l2: '② 约分得最简分式' });
  $('#p6-foot').innerHTML = ['同分母分式相加：分母不变，分子相加，结果能约分就约分。', '若分子含分数线，把整个分子添括号看作一个整体：－(1＋2x²y)＝－1－2x²y。', '先化简，再求值：化简到最简分式或整式后再代入数值计算。'][s];
}

/* ---------- p7 通分与异分母 ---------- */
var EX7 = [
  { orig: [{ fr: ['7', '6x²y'] }, ' − ', { fr: ['1', '3xy²'] }],
    mid: ['＝ ', { fr: ['7y', '6x²y²'] }, ' − ', { fr: ['2x', '6x²y²'] }, ' ＝ ', { fr: ['7y－2x', '6x²y²'] }],
    res: [{ fr: ['7y－2x', '6x²y²'] }],
    note: '最简公分母 6x²y²：系数取 6、3 的最小公倍数 6，字母取 x²、y²。第一项分子分母同乘 y，第二项同乘 2x。' },
  { orig: [{ fr: ['x', 'x－3'] }, ' − ', { fr: ['x', 'x－2'] }],
    mid: ['＝ ', { fr: ['x(x－2)', '(x－3)(x－2)'] }, ' − ', { fr: ['x(x－3)', '(x－3)(x－2)'] }],
    res: [{ fr: ['x', '(x－3)(x－2)'] }, ' ＝ ', { fr: ['x', 'x²－5x＋6'] }],
    note: '最简公分母 (x－3)(x－2)。分子：x(x－2)－x(x－3)＝x²－2x－x²＋3x＝x，约分后为 x/((x－3)(x－2))。' },
  { orig: ['x − 2 − ', { fr: ['x²', 'x＋2'] }],
    mid: ['＝ ', { fr: ['(x－2)(x＋2)', 'x＋2'] }, ' − ', { fr: ['x²', 'x＋2'] }, ' ＝ ', { fr: ['x²－4－x²', 'x＋2'] }],
    res: ['－', { fr: ['4', 'x＋2'] }],
    note: '把整式 x－2 看成 (x－2)/1，与 1 一起以 x＋2 为公分母通分：(x－2)(x＋2)－x²＝x²－4－x²＝－4。' },
  { orig: [{ fr: ['4', 'a²－4'] }, ' ＋ ', { fr: ['1', '2－a'] }],
    multi: [
      ['＝ ', { fr: ['4', '(a－2)(a＋2)'] }, ' − ', { fr: ['1', 'a－2'] }, ' ＝ ', { fr: ['4', '(a－2)(a＋2)'] }, ' − ', { fr: ['a＋2', '(a－2)(a＋2)'] }],
      ['＝ ', { fr: ['4－(a＋2)', '(a－2)(a＋2)'] }, ' ＝ ', { fr: ['2－a', '(a－2)(a＋2)'] }, ' ＝ －', { fr: ['1', 'a＋2'] }]
    ],
    res: ['－', { fr: ['1', 'a＋2'] }],
    note: 'a²－4＝(a－2)(a＋2)，2－a＝－(a－2)；先把 1/(2－a) 变成 －1/(a－2)，再通分；当 a＝－3 时原式值为 1。' }
];
function drawP7(){
  var svg = $('#p7-svg'); if (!svg) return; view(svg, 1800);
  var s = ST.p7 || 0;
  flow(EX7[s], { l1: '① 找最简公分母 · 通分', l2: '② 同分母分式相加减 · 约分' });
  $('#p7-foot').innerHTML = [
    '最简公分母：系数的最小公倍数 × 各字母的最高次幂 → 6x²y²。',
    '分母是多项式：最简公分母取 (x－3)(x－2)，分子通分后合并同类项，能约分要约分。',
    '不含分母的整式项要看成“分母是 1”，与分式一起通分，别漏乘。',
    '式子中有互为相反数的分母（a－2 与 2－a），先变号成同一个因式再通分。'][s];
}

/* ---------- p8 分式方程 ---------- */
function drawP8(){
  var svg = $('#p8-svg'); if (!svg) return; view(svg, 1800);
  var s = ST.p8 || 0;
  if (s === 0){
    txt(900, 52, '下列方程中，哪些是分式方程？', { size: 30, fill: BRZ, weight: 600 });
    var BX = [60, 500, 940, 1380], BW = 400, BY = 84, BH = 250;
    var EQ = [
      ['2x ＋ ', { fr: ['1', '5'] }, ' ＝ 10'],
      ['x − ', { fr: ['1', 'x'] }, ' ＝ 2'],
      [{ fr: ['1', '2x＋1'] }, ' − 3 ＝ 0'],
      [{ fr: ['x＋3', '2x－3'] }, ' ＝ ', { fr: ['2', '7'] }]
    ];
    var OK = [false, true, true, true];
    var WHY = ['分母 5 不含未知数', '分母含有未知数 x', '分母含有未知数 x', '分母含有未知数 x'];
    for (var i = 0; i < 4; i++){
      rect(BX[i], BY, BW, BH, { rx: 16, fill: OK[i] ? '#F2F8F4' : '#FFFCF4', stroke: OK[i] ? JADE : 'rgba(122,96,60,.28)', w: 1.8 });
      txt(BX[i] + 24, BY + 36, '(' + (i + 1) + ')', { anchor: 'start', size: 24, fill: INK3, weight: 600 });
      richExpr(BX[i] + BW / 2, BY + 118, EQ[i], { size: 34, fill: INK });
      circle(BX[i] + BW / 2 - 60, BY + 190, 17, { fill: OK[i] ? SOFT_JADE : SOFT_RED, stroke: OK[i] ? JADE : RED, w: 1.8 });
      txt(BX[i] + BW / 2 - 60, BY + 198, OK[i] ? '✓' : '✗', { size: 24, fill: OK[i] ? JADE : RED, weight: 700 });
      txt(BX[i] + BW / 2 - 32, BY + 198, OK[i] ? '是分式方程' : '不是分式方程', { anchor: 'start', size: 24, fill: OK[i] ? JADE : RED, weight: 600 });
      txt(BX[i] + BW / 2, BY + 230, WHY[i], { size: 20, fill: INK3 });
    }
    rect(200, 360, 1400, 84, { rx: 16, fill: '#FFF6E6', stroke: 'rgba(168,64,45,.3)', w: 1.6 });
    txt(900, 410, '只含分式，或分式和整式，并且分母里含有未知数的方程叫作分式方程', { size: 28, fill: INK, weight: 600 });
    $('#p8-foot').innerHTML = '判断分式方程：看分母里有没有未知数（不是看有没有字母）；(2)(3)(4) 是分式方程，(1) 是一元一次方程。';
  } else if (s === 1){
    txt(900, 50, '例 1　解分式方程', { size: 28, fill: BRZ, weight: 600 });
    richExpr(900, 124, [{ fr: ['x＋3', '2x－3'] }, ' ＝ ', { fr: ['2', '7'] }], { size: 46, fill: INK });
    txt(900, 216, '方程两边同乘 7(2x－3)，得　7(x＋3) ＝ 2(2x－3)', { size: 34, fill: INK2 });
    txt(900, 280, '去括号：7x ＋ 21 ＝ 4x － 6', { size: 34, fill: INK2 });
    txt(900, 342, '移项、合并同类项：3x ＝ －27，　x ＝ －9', { size: 34, fill: INK, weight: 600 });
    rect(180, 368, 1440, 88, { rx: 16, fill: '#FFF6E6', stroke: 'rgba(168,64,45,.32)', w: 1.8 });
    richExpr(900, 428, ['检验：左边 ＝ ', { fr: ['－9＋3', '2×(－9)－3'] }, ' ＝ ', { fr: ['－6', '－21'] }, ' ＝ ', { fr: ['2', '7'] }, ' ＝ 右边　→　x＝－9 是原方程的根'], { size: 30, fill: RED });
    $('#p8-foot').innerHTML = '例 1：去分母（同乘最简公分母 7(2x－3)）→ 解一元一次方程 → 把根代入检验，左边＝右边，所以 x＝－9 是原方程的根。';
  } else {
    txt(900, 50, '例 2　解方程', { size: 28, fill: BRZ, weight: 600 });
    richExpr(900, 124, [{ fr: ['2－x', 'x－3'] }, ' ＝ ', { fr: ['1', '3－x'] }, ' － 2'], { size: 46, fill: INK });
    txt(900, 216, '方程两边同乘 (x－3)，得　2－x ＝ －1 － 2(x－3)', { size: 34, fill: INK2 });
    txt(900, 280, '去括号、整理：2－x ＝ 5 － 2x，　x ＝ 3', { size: 34, fill: INK2 });
    rect(180, 312, 1440, 118, { rx: 16, fill: SOFT_RED, stroke: RED, w: 1.8 });
    txt(900, 356, '检验：把 x＝3 代入原方程，分母 x－3＝0，分式没有意义', { size: 30, fill: RED, weight: 600 });
    txt(900, 404, '所以 x＝3 是增根，原方程无解', { size: 32, fill: RED, weight: 700 });
    $('#p8-foot').innerHTML = '例 2：去分母时 1/(3－x) 要去分母成 －1；解得 x＝3，但代入后分母为 0，x＝3 是增根，原方程无解——解分式方程必须验根。';
  }
}

/* ---------- p9 分式方程的应用 ---------- */
function drawP9(){
  var svg = $('#p9-svg'); if (!svg) return; view(svg, 1800);
  var s = ST.p9 || 0;
  if (s === 0){
    txt(900, 52, '两块试验田面积相同：巨型稻收获 16.8 吨，普通水稻收获 13.2 吨，巨型稻每公顷多收 3 吨', { size: 26, fill: BRZ, weight: 600 });
    txt(900, 96, '设巨型稻每公顷 x 吨，则普通水稻每公顷 (x－3) 吨', { size: 28, fill: INK2 });
    richExpr(900, 186, ['面积相同： ', { fr: ['16.8', 'x'] }, ' ＝ ', { fr: ['13.2', 'x－3'] }], { size: 46, fill: INK });
    txt(900, 270, '去分母：16.8(x－3) ＝ 13.2x', { size: 34, fill: INK2 });
    txt(900, 326, '16.8x － 50.4 ＝ 13.2x　→　3.6x ＝ 50.4　→　x ＝ 14', { size: 34, fill: INK2 });
    rect(180, 352, 1440, 88, { rx: 16, fill: '#FFF6E6', stroke: 'rgba(168,64,45,.32)', w: 1.8 });
    txt(900, 406, '检验：x＝14 时 x(x－3)≠0，是原方程的根且符合题意；普通水稻 14－3＝11（吨）', { size: 27, fill: RED, weight: 600 });
    $('#p9-foot').innerHTML = '例 3：两块试验田面积相同 → 巨型稻面积＝16.8/x，普通水稻面积＝13.2/(x－3)，列出方程并求解、检验、作答。';
  } else if (s === 1){
    txt(900, 52, '照相机成像：', { size: 28, fill: BRZ, weight: 600 });
    richExpr(900, 120, [{ fr: ['1', 'f'] }, ' ＝ ', { fr: ['1', 'u'] }, ' ＋ ', { fr: ['1', 'v'] }, '　（v ≠ f）'], { size: 46, fill: INK });
    txt(900, 196, 'f ＝ 35 mm，u ＝ 2 m ＝ 2 000 mm，求 v', { size: 30, fill: INK2 });
    richExpr(900, 282, ['由已知得　', { fr: ['1', '35'] }, ' ＝ ', { fr: ['1', '2000'] }, ' ＋ ', { fr: ['1', 'v'] }], { size: 40, fill: INK });
    richExpr(900, 372, ['移项：', { fr: ['1', 'v'] }, ' ＝ ', { fr: ['1', '35'] }, ' － ', { fr: ['1', '2000'] }, ' ＝ ', { fr: ['393', '14000'] }, '　　v ＝ ', { fr: ['14000', '393'] }, ' ≈ 35.6（mm）'], { size: 36, fill: JADE });
    rect(300, 410, 1200, 72, { rx: 16, fill: '#FFF6E6', stroke: 'rgba(168,64,45,.32)', w: 1.8 });
    txt(900, 456, '答：胶片到镜头的距离约为 35.6 mm。', { size: 28, fill: RED, weight: 600 });
    $('#p9-foot').innerHTML = '例 4：把公式看成含 v 的分式方程；1/35－1/2000＝(2000－35)/(35×2000)＝1965/70000＝393/14000，取倒数得 v≈35.6 mm。';
  } else {
    txt(900, 52, '节前语：每分钟费用降低 25%，6 元话费可比原来多通话 10 分钟', { size: 26, fill: BRZ, weight: 600 });
    txt(900, 96, '设原收费标准每分钟 x 元，则新标准每分钟 (1－25%)x 元', { size: 28, fill: INK2 });
    richExpr(900, 186, ['按新标准通话 － 按原标准通话： ', { fr: ['6', '(1－25%)x'] }, ' − ', { fr: ['6', 'x'] }, ' ＝ 10'], { size: 42, fill: INK });
    richExpr(900, 284, ['化简：', { fr: ['8', 'x'] }, ' − ', { fr: ['6', 'x'] }, ' ＝ 10，　', { fr: ['2', 'x'] }, ' ＝ 10，　x ＝ 0.2'], { size: 40, fill: JADE });
    rect(180, 330, 1440, 84, { rx: 16, fill: '#FFF6E6', stroke: 'rgba(168,64,45,.32)', w: 1.8 });
    txt(900, 382, '检验：x＝0.2 时 x≠0，是原方程的根。原标准 0.2 元/分，新标准 0.15 元/分', { size: 27, fill: RED, weight: 600 });
    $('#p9-foot').innerHTML = '节前语：原标准 6 元通话 6/x 分钟，新标准 6/(0.75x) 分钟，多 10 分钟 → 8/x－6/x＝10，解得 x＝0.2 元/分，新标准 0.15 元/分。';
  }
}

/* ---------- p10 探究与阅读 ---------- */
function drawP10(){
  var svg = $('#p10-svg'); if (!svg) return; view(svg, 1800);
  var s = ST.p10 || 0;
  if (s === 0){
    txt(900, 50, 'A 种糖单价 a 元/千克，B 种糖单价 b 元/千克，a ≠ b', { size: 28, fill: BRZ, weight: 600 });
    txt(900, 108, '甲：10 千克 A 种糖 ＋ 10 千克 B 种糖，平均单价＝', { size: 28, fill: INK2 });
    richExpr(900, 186, [{ fr: ['10a＋10b', '20'] }, ' ＝ ', { fr: ['a＋b', '2'] }], { size: 44, fill: JADE });
    txt(900, 252, '乙：100 元 A 种糖 ＋ 100 元 B 种糖，平均单价＝总价 ÷ 总质量', { size: 28, fill: INK2 });
    richExpr(900, 332, ['200 ÷ (', { fr: ['100', 'a'] }, ' ＋ ', { fr: ['100', 'b'] }, ') ＝ ', { fr: ['200ab', '100b＋100a'] }, ' ＝ ', { fr: ['2ab', 'a＋b'] }], { size: 40, fill: BLUE });
    richExpr(900, 436, ['作差：', { fr: ['a＋b', '2'] }, ' − ', { fr: ['2ab', 'a＋b'] }, ' ＝ ', { fr: ['(a＋b)²－4ab', '2(a＋b)'] }, ' ＝ ', { fr: ['(a－b)²', '2(a＋b)'] }, ' ≥ 0'], { size: 36, fill: RED });
    $('#p10-foot').innerHTML = '作差比较：(a＋b)/2－2ab/(a＋b)＝(a－b)²/[2(a＋b)]。当 a≠b 时差大于 0，甲种混合方法单价较高；当 a＝b 时两种方法相同。';
  } else {
    var cx = [180, 520, 860, 1200, 1540], cy = 148, R = 70;
    var cuts = [
      [],
      [[80, 260]],
      [[100, 300], [10, 150]],
      [[5, 120], [55, 215], [100, 300]],
      [[5, 110], [40, 185], [75, 245], [100, 300]]
    ];
    var CNT = [1, 2, 4, 7, 11];
    for (var i = 0; i < 5; i++){
      circle(cx[i], cy, R, { fill: '#FFF6E6', stroke: BRZ, w: 2.2 });
      cuts[i].forEach(function(c){
        var p1 = pt(cx[i], cy, R, c[0]), p2 = pt(cx[i], cy, R, c[1]);
        line(p1.x, p1.y, p2.x, p2.y, { stroke: RED, w: 2.2 });
      });
      txt(cx[i], cy + R + 36, i + ' 刀 → ' + CNT[i] + ' 块', { size: 26, fill: i === 4 ? RED : INK, weight: 600 });
      if (i > 0) txt(cx[i] - 170, cy + R + 36, '＋' + i, { size: 22, fill: BRZ });
    }
    rect(180, 284, 1440, 66, { rx: 14, fill: '#FFFCF4', stroke: 'rgba(122,96,60,.22)', w: 1.5 });
    txt(900, 326, '每多切一刀，增加的块数依次是 1，2，3，4，…，n —— 第 n 刀增加 n 块', { size: 27, fill: INK2 });
    richExpr(900, 414, ['n 刀最多分成：', 'aₙ ＝ 1 ＋ (1＋2＋…＋n) ＝ ', { fr: ['n(n＋1)', '2'] }, ' ＋ 1'], { size: 40, fill: INK });
    txt(900, 480, '归纳推理：由多次特殊事例推得一般结论。结论未必可靠（举反例 2×3≠2＋3 即可推翻），还需验证或证明。', { size: 24, fill: INK3 });
    $('#p10-foot').innerHTML = '切圆饼的块数：1，2，4，7，11，… 第 n 刀增加 n 块，所以 aₙ＝1＋(1＋2＋…＋n)＝n(n＋1)/2＋1。';
  }
}

/* ---------- 考点测评 ---------- */
var QS = [
  { kp: '5.1 分式的概念', stem: '下列各式中，是分式的是（　）', opts: ['[[x|2]]', '[[2|x]]', '[[x＋y|3]]', '[[3|π]]'], ans: 1, exp: '分式的分母中必须含有字母：2/x 的分母是 x，含字母；x/2、(x+y)/3 的分母是数；π 是常数，3/π 是整式。' },
  { kp: '5.1 分式有意义的条件', stem: '分式 [[x－1|2x＋1]] 有意义的条件是（　）', opts: ['x≠1', 'x≠－[[1|2]]', 'x≠[[1|2]]', 'x≠－1'], ans: 1, exp: '分母 2x＋1≠0，得 x≠－1/2；分母为 0 时（x＝－1/2）分式无意义。' },
  { kp: '5.1 分式的值为零', stem: '若分式 [[3x－9|x－2]] 的值为零，则 x 的值是（　）', opts: ['3', '2', '－3', '±3'], ans: 0, exp: '分子 3x－9＝0，得 x＝3；此时分母 x－2＝1≠0，所以 x＝3 时值为零。分子、分母的条件都要满足。' },
  { kp: '5.2 分式的基本性质', stem: '下列变形从左到右正确的是（　）', opts: ['[[a|b]]＝[[a＋1|b＋1]]', '[[2y|x＋2]]＝[[6y|3(x＋2)]]', '[[x|y]]＝[[x²|y²]]', '[[a|b]]＝[[－a|b]]'], ans: 1, exp: '分式的分子、分母都乘同一个不为零的整式，值不变：2y/(x＋2) 分子分母同乘 3 得 6y/[3(x＋2)]。A、C 是同加、同平方；D 只改变了一个符号。' },
  { kp: '5.2 约分', stem: '约分 [[－8ab²c|－12a²b]] 的结果是（　）', opts: ['[[2bc|3a]]', '－[[2bc|3a]]', '[[2b²c|3a]]', '[[2bc|3a²]]'], ans: 0, exp: '公因式是 －4ab：分子、分母同除以 －4ab，（－8ab²c）÷（－4ab）＝2bc，（－12a²b）÷（－4ab）＝3a，得 2bc/(3a)。' },
  { kp: '5.2 最简分式', stem: '下列分式中，是最简分式的是（　）', opts: ['[[a＋b|a²－b²]]', '[[x²＋1|x＋1]]', '[[2x|4x²]]', '[[x－1|1－x²]]'], ans: 1, exp: '(x²＋1)/(x＋1) 的分子、分母没有公因式，是最简分式；A 约去 (a＋b)，C 约去 2x，D 约去 (x－1)。' },
  { kp: '5.3 分式的乘法', stem: '计算 [[2a|b²]]·[[b|4a²]] 的结果是（　）', opts: ['[[1|2ab]]', '[[2|ab]]', '[[1|2a²b]]', '[[b|2a]]'], ans: 0, exp: '分子乘分子、分母乘分母：2a·b/(b²·4a²)＝2ab/(4a²b²)，约去 2ab 得 1/(2ab)。' },
  { kp: '5.3 分式的除法', stem: '计算 [[4x|y]]÷[[2x²|y]] 的结果是（　）', opts: ['[[2|x]]', '[[8x³|y²]]', '[[x|2]]', '2x'], ans: 0, exp: '除以一个分式，乘它的倒数：4x/y · y/(2x²)＝4x/(2x²)＝2/x。' },
  { kp: '5.4 同分母分式加减', stem: '计算 [[a|a－b]]＋[[b|a－b]] 的结果是（　）', opts: ['1', '[[a＋b|a－b]]', '[[a－b|a＋b]]', '－1'], ans: 1, exp: '同分母分式相加，分母不变，分子相加：(a＋b)/(a－b)，分子与分母没有公因式，已是最简分式。' },
  { kp: '5.4 异分母分式加减', stem: '计算 [[1|x＋1]]＋[[1|x－1]] 的结果是（　）', opts: ['[[2|x²－1]]', '[[2x|x²－1]]', '[[2x|x²＋1]]', '[[2|x＋1]]'], ans: 1, exp: '最简公分母 (x＋1)(x－1)＝x²－1：(x－1)/(x²－1)＋(x＋1)/(x²－1)＝2x/(x²－1)。' },
  { kp: '5.5 解分式方程', stem: '分式方程 [[2|x＋1]]＝[[1|x－1]] 的解是（　）', opts: ['x＝3', 'x＝－3', 'x＝1', 'x＝－1'], ans: 0, exp: '去分母：2(x－1)＝x＋1，2x－2＝x＋1，x＝3。检验：x＝3 时分母 (x＋1)(x－1)＝8≠0，所以 x＝3 是原方程的根。' },
  { kp: '5.5 增根与无解', stem: '解分式方程时，使最简公分母的值为零的根叫作增根。解方程 [[1|x－1]]＝[[2|x－1]] 的结果是（　）', opts: ['x＝1', 'x＝2', '无解', 'x＝－1'], ans: 2, exp: '去分母得 1＝2，不成立，方程无解；若强行求解会出现使分母 x－1＝0 的 x＝1，它是增根，必须舍去。' }
];
var QUIZ_TIP = ['回看 5.1—5.5 的概念与例题', '重点补错题涉及的小节', '可以进入第 6 章的学习'];
/* 测评题里的分式写成纯文本：[[分子|分母]] → 分子/分母（含运算的加括号） */
function _qfix(s){
  return s.replace(/\[\[(.+?)\|(.+?)\]\]/g, function(m, a, b){
    var na = /[＋－· ]/.test(a) ? '(' + a + ')' : a;
    var db = /[＋－· ]/.test(b) ? '(' + b + ')' : b;
    return na + '/' + db;
  });
}
QS.forEach(function(q){ q.stem = _qfix(q.stem); q.opts = q.opts.map(_qfix); q.exp = _qfix(q.exp); });

DRAW[1] = drawP1; DRAW[2] = drawP2; DRAW[3] = drawP3; DRAW[4] = drawP4;
DRAW[5] = drawP5; DRAW[6] = drawP6; DRAW[7] = drawP7; DRAW[8] = drawP8;
DRAW[9] = drawP9; DRAW[10] = drawP10;