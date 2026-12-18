/* ================= 第 6 章 数据与统计图表 · 绘制 ================= */
var PIE_COL = ['#9CC3B3', '#EAC67F', '#E59B87', '#A9C4D2', '#D7C39A'];

function tbl(x, y, colW, rowH, rows){
  rows.forEach(function(r, i){
    var yy = y + i*rowH, c = 0;
    var fs = r.fs || 24;
    r.cells.forEach(function(cell, j){
      var w = colW[j];
      rect(x + c, yy, w, rowH, { fill: r.fill || (i === 0 ? SOFT_GOLD : '#FFFCF4'), stroke: 'rgba(122,96,60,.28)', w: 1.2 });
      txt(x + c + w/2, yy + rowH/2 + fs*0.36, String(cell), { size: fs, fill: r.color || (i === 0 ? INK : INK2), weight: r.weight || (i === 0 ? 700 : 500) });
      c += w;
    });
  });
}
function bandBox(x, y, w, h, lines, o){
  o = o || {};
  rect(x, y, w, h, { rx: 16, fill: o.fill || '#FFFCF4', stroke: o.stroke || 'rgba(122,96,60,.22)', w: 1.5 });
  var fs = o.fs || 26, lh = o.lh || 40;
  var y0 = y + h/2 - (lines.length - 1)*lh/2 + fs*0.34;
  lines.forEach(function(t, i){ txt(x + w/2, y0 + i*lh, t, { size: fs + (i > 0 ? (o.dfs || 0) : 0), fill: o.color || INK2, weight: i === 0 ? (o.weight || 0) : 0 }); });
}
function yaxis(x, base, right, top, vmax, ticks, unit){
  line(x, top, x, base, { stroke: INK2, w: 2.2 });
  line(x, base, right, base, { stroke: INK2, w: 2.2 });
  ticks.forEach(function(t){
    var y = base - t / vmax * (base - top);
    line(x, y, x + 9, y, { stroke: INK2, w: 1.8 });
    txt(x - 12, y + 8, numStr(t), { anchor: 'end', size: 21, fill: INK3 });
  });
  if (unit) txt(x + 10, top - 16, unit, { anchor: 'start', size: 21, fill: INK2 });
}
function numStr(v){ return String(v).replace(/\B(?=(\d{3})+(?!\d))/g, ' '); }

/* ---------- p1 数据的收集与整理 ---------- */
function drawP1(){
  var svg = $('#p1-svg'); if (!svg) return; view(svg, 1800);
  var s = ST.p1 || 0;
  if (s === 0){
    var BX = [70, 650, 1230], BW = 500, BY = 80, BH = 252;
    var cols = [JADE, BLUE, RED];
    var titles = ['① 明确目的、对象和范围', '② 选择手段与途径', '③ 设计记录工具'];
    var bodies = [
      ['要了解鸟的种类和数量', '对象：湿地里的鸟类', '范围：杭州西溪湿地'],
      ['直接途径：观察、测量、', '调查、实验', '间接途径：查阅资料'],
      ['事先设计记录数据的表格', '用划记法把每次观察记下来']
    ];
    for (var i = 0; i < 3; i++){
      rect(BX[i], BY, BW, BH, { rx: 18, fill: i === 1 ? '#F0F6FA' : '#FFFCF4', stroke: cols[i], w: 1.8 });
      txt(BX[i] + BW/2, BY + 54, titles[i], { size: 28, fill: cols[i], weight: 700 });
      bodies[i].forEach(function(t, k){ txt(BX[i] + BW/2, BY + 120 + k*44, t, { size: 24, fill: INK2 }); });
    }
    arrow(578, 206, 642, 206, { stroke: BRZ, w: 3.2, size: 12 });
    arrow(1158, 206, 1222, 206, { stroke: BRZ, w: 3.2, size: 12 });
    bandBox(120, 368, 1560, 92, ['原始数据往往杂乱无章 —— 需要整理、分析，才能从中发现有用的信息'], { fs: 29, weight: 600, color: INK });
    $('#p1-foot').innerHTML = '收集数据三步：明确目的、对象和范围 → 选择手段与途径 → 设计记录工具（表格、划记法）。';
  } else {
    txt(900, 46, '表 6-1　鸟的种类和数量记录表（杭州西溪湿地）', { size: 25, fill: INK, weight: 600 });
    var names = ['八哥', '雉鸡', '黑水鸡', '白鹭', '白鹡鸰', '珠颈斑鸠', '红嘴蓝鹊', '黑尾蜡嘴雀', '红脚苦恶鸟'];
    var nums = ['6', '1', '11', '4', '6', '8', '4', '1', '3'];
    var colW = [160]; for (var k = 0; k < 9; k++) colW.push(163);
    var tx = 86, ty = 70, rh = 64;
    tbl(tx, ty, colW, rh, [
      { cells: ['鸟的种类'].concat(names), fs: 23 },
      { cells: ['数量/次'].concat(nums), fs: 28 }
    ]);
    /* 高亮最多的黑水鸡 */
    var hx = tx + 160 + 163*2;
    rect(hx, ty + rh, 163, rh, { fill: 'rgba(244,231,202,.9)', stroke: RED, w: 2.2 });
    txt(hx + 81.5, ty + rh + rh/2 + 11, '11', { size: 34, fill: RED, weight: 700 });
    /* 两个说明卡 */
    rect(86, 224, 795, 118, { rx: 16, fill: '#F2F8F4', stroke: JADE, w: 1.6 });
    txt(120, 264, '划记法', { anchor: 'start', size: 27, fill: JADE, weight: 700 });
    txt(120, 304, '“正”字的每一划代表一个或一次：正＝5 次，“正一”＝6 次。', { anchor: 'start', size: 24, fill: INK2 });
    rect(915, 224, 795, 118, { rx: 16, fill: '#FFF6E6', stroke: RED, w: 1.6 });
    txt(950, 264, '读表', { anchor: 'start', size: 27, fill: RED, weight: 700 });
    txt(950, 304, '黑水鸡 11 次最多；雉鸡、黑尾蜡嘴雀、红脚苦恶鸟各 1 次最少；共 44 次。', { anchor: 'start', size: 24, fill: INK2 });
    bandBox(120, 372, 1560, 80, ['这些数据是用观察的方法收集的：确定对象与范围 → 设计记录表 → 用划记法记录。'], { fs: 26 });
    $('#p1-foot').innerHTML = '划记法：用画“正”字记录数据，每一划代表一个或一次；把各小组的记录汇总成表格，就是统计数据。';
  }
}

/* ---------- p2 整理数据与统计表 ---------- */
function drawP2(){
  var svg = $('#p2-svg'); if (!svg) return; view(svg, 1800);
  var s = ST.p2 || 0;
  if (s === 0){
    rect(120, 46, 1560, 92, { rx: 14, fill: '#FFFCF4', stroke: 'rgba(122,96,60,.25)', w: 1.5 });
    txt(150, 80, '原始数据（20 名学生的身高，单位：cm，“女”表示女生）', { anchor: 'start', size: 21, fill: BRZ, weight: 600 });
    txt(150, 118, '154.0　157.5(女)　149.0(女)　171.2　165.2　151.0(女)　168.5　152.5(女)　155.3(女)　154.0(女)　…', { anchor: 'start', size: 24, fill: INK2 });
    arrow(900, 146, 900, 176, { stroke: BRZ, w: 3, size: 12 });
    txt(930, 170, '① 分类：按性别分男、女　② 排序：从小到大', { anchor: 'start', size: 24, fill: BRZ, weight: 600 });
    var colW = [150]; for (var k = 0; k < 10; k++) colW.push(150);
    tbl(75, 186, colW, 56, [
      { cells: ['编号', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10'], fs: 24 },
      { cells: ['男生'].concat(['150.2', '154.0', '155.5', '156.5', '162.0', '164.0', '165.2', '166.4', '168.5', '171.2']), fs: 25 },
      { cells: ['女生'].concat(['149.0', '151.0', '152.5', '154.0', '155.3', '157.5', '158.6', '160.6', '162.3', '163.5']), fs: 25 }
    ]);
    bandBox(120, 372, 1560, 86, ['分类、排序后：男生 150.2～171.2 cm，女生 149.0～163.5 cm，男、女生身高容易比较。'], { fs: 27 });
    $('#p2-foot').innerHTML = '将数据分类、排序是整理数据的常用方法；经过整理的数据可用统计表简洁明了地表达。';
  } else {
    txt(900, 44, '表 6-4　不同体重的人活动 30 分钟消耗热量的统计表', { size: 25, fill: INK, weight: 600 });
    var x0 = 240, y0 = 66;
    rect(x0, y0, 260, 104, { fill: SOFT_GOLD, stroke: 'rgba(122,96,60,.28)', w: 1.2 });
    txt(x0 + 130, y0 + 62, '体重/千克', { size: 25, fill: INK, weight: 700 });
    rect(x0 + 260, y0, 1020, 52, { fill: SOFT_GOLD, stroke: 'rgba(122,96,60,.28)', w: 1.2 });
    txt(x0 + 770, y0 + 35, '活动 30 分钟消耗的热量/焦', { size: 25, fill: INK, weight: 700 });
    ['骑自行车', '打篮球', '看电视'].forEach(function(t, i){
      rect(x0 + 260 + i*340, y0 + 52, 340, 52, { fill: SOFT_GOLD, stroke: 'rgba(122,96,60,.28)', w: 1.2 });
      txt(x0 + 260 + i*340 + 170, y0 + 86, t, { size: 25, fill: INK, weight: 700 });
    });
    var rows = [['30', '252', '504', '88'], ['40', '323', '689', '113'], ['50', '399', '865', '139'], ['60', '479', '1 024', '160']];
    rows.forEach(function(r, i){
      var yy = y0 + 104 + i*52;
      var cs = [260, 340, 340, 340];
      r.forEach(function(v, j){
        var xx = x0; for (var q = 0; q < j; q++) xx += cs[q];
        rect(xx, yy, cs[j], 52, { fill: '#FFFCF4', stroke: 'rgba(122,96,60,.28)', w: 1.2 });
        txt(xx + cs[j]/2, yy + 35, v, { size: 26, fill: INK2, weight: 500 });
      });
    });
    bandBox(160, 384, 1480, 86, ['打篮球消耗热量最多，看电视最少；同一种活动，体重越大，消耗的热量越大。'], { fs: 27 });
    $('#p2-foot').innerHTML = '例 2 涉及“体重”和“活动”两个类型，统计表设计成双向细目的形式：纵向为体重，横向为活动消耗的热量。';
  }
}

/* ---------- p3 全面调查与抽样调查 ---------- */
function drawP3(){
  var svg = $('#p3-svg'); if (!svg) return; view(svg, 1800);
  var s = ST.p3 || 0;
  if (s === 0){
    var BX = [60, 650, 1240], BW = 500, BY = 66, BH = 290;
    var heads = ['（1）全国所有初中生', '（2）某一所中学的初中生', '（3）分片抽取 15 所中学'];
    var lines = [
      ['对全国所有的初中生', '进行视力测试'],
      ['对一所中学的初中生', '进行视力测试'],
      ['按东、西、南、北、中分片', '每片各抽 3 所中学，对这', '15 所中学的全体初中生测试']
    ];
    var tags = ['× 不可能：对象太多', '× 缺乏代表性', '✓ 比较合适'];
    var cols = [RED, RED, JADE];
    for (var i = 0; i < 3; i++){
      rect(BX[i], BY, BW, BH, { rx: 18, fill: i === 2 ? '#F2F8F4' : '#FFFCF4', stroke: cols[i], w: 1.8 });
      txt(BX[i] + BW/2, BY + 46, heads[i], { size: 27, fill: cols[i], weight: 700 });
      lines[i].forEach(function(t, k){ txt(BX[i] + BW/2, BY + 106 + k*42, t, { size: 24, fill: INK2 }); });
      rect(BX[i] + 70, BY + BH - 68, 360, 46, { rx: 23, fill: i === 2 ? SOFT_JADE : SOFT_RED, stroke: cols[i], w: 1.4 });
      txt(BX[i] + 250, BY + BH - 37, tags[i], { size: 24, fill: cols[i], weight: 700 });
    }
    bandBox(90, 376, 1620, 96, ['全面调查：对所有的考察对象作调查（如人口普查）。', '抽样调查（sampling survey）：从所有对象中抽取一部分作调查分析。'], { fs: 26, lh: 40, dfs: -2 });
    $('#p3-foot').innerHTML = '第（3）种方法按地域分片、每片抽取学校，样本分布广、有代表性，是比较合适的调查方法。';
  } else if (s === 1){
    rect(80, 62, 780, 302, { rx: 18, fill: '#F2F8F4', stroke: JADE, w: 1.8 });
    txt(470, 108, '全面调查', { size: 34, fill: JADE, weight: 700 });
    txt(470, 158, '对所有的考察对象作调查', { size: 27, fill: INK, weight: 600 });
    ['例：国家的人口普查', '适用：对象数量少、要求结果准确', '优点：结果准确；缺点：费时费力'].forEach(function(t, i){
      txt(470, 208 + i*44, t, { size: 24, fill: INK2 });
    });
    rect(940, 62, 780, 302, { rx: 18, fill: '#F0F6FA', stroke: BLUE, w: 1.8 });
    txt(1330, 108, '抽样调查 sampling survey', { size: 32, fill: BLUE, weight: 700 });
    txt(1330, 158, '从所有对象中抽取一部分作调查分析', { size: 27, fill: INK, weight: 600 });
    ['例：检测一批灯管的使用寿命', '适用：不方便、不可能或不必要全面调查', '优点：省时省力；破坏性检验必须抽样'].forEach(function(t, i){
      txt(1330, 208 + i*44, t, { size: 24, fill: INK2 });
    });
    bandBox(100, 384, 1600, 86, ['能全面调查且有必要时用全面调查；否则用抽样调查，关键是样本要有代表性。'], { fs: 28, weight: 600, color: INK });
    $('#p3-foot').innerHTML = '全面调查结果准确但费时费力；抽样调查省时省力，但样本必须要有代表性。';
  } else {
    rect(70, 62, 860, 312, { rx: 18, fill: '#FFFCF4', stroke: 'rgba(122,96,60,.28)', w: 1.6 });
    txt(500, 106, '总体 population', { size: 30, fill: JADE, weight: 700 });
    txt(500, 142, '所要考察对象的全体（如：该县全体农户）', { size: 23, fill: INK2 });
    var sel = { 1: 1, 5: 1, 8: 1, 13: 1, 18: 1 };
    for (var r = 0; r < 4; r++) for (var c = 0; c < 5; c++){
      var k = r*5 + c, cx = 160 + c*150, cy = 196 + r*46;
      circle(cx, cy, 14, { fill: sel[k] ? '#F0C9BC' : SOFT_GOLD, stroke: sel[k] ? RED : BRZ, w: sel[k] ? 2.4 : 1.6 });
    }
    txt(500, 408, '每个圆点表示一户农户（个体）', { size: 22, fill: INK3 });
    rect(1010, 88, 720, 260, { rx: 18, fill: '#FFF6E6', stroke: RED, w: 1.8, dash: '8 6' });
    txt(1370, 136, '样本 sample', { size: 30, fill: RED, weight: 700 });
    txt(1370, 174, '从总体中取出的一部分个体', { size: 24, fill: INK2 });
    for (var j = 0; j < 5; j++) circle(1110 + j*130, 226, 14, { fill: '#F0C9BC', stroke: RED, w: 2.4 });
    txt(1370, 288, '样本容量：样本中个体的数目', { size: 24, fill: INK, weight: 600 });
    txt(1370, 326, '这里样本容量是 5（只是一个数，不带单位）', { size: 22, fill: INK3 });
    arrow(936, 240, 1002, 240, { stroke: RED, w: 3, size: 12 });
    txt(968, 222, '抽取', { size: 21, fill: RED, weight: 600 });
    bandBox(80, 388, 1640, 90, ['总体：考察对象的全体　个体：每一个考察对象　样本：取出的一部分个体　样本容量：样本中个体的数目'], { fs: 25 });
    $('#p3-foot').innerHTML = '例：调查某县农民家庭情况时，该县全体农户是总体，每一农户是个体，抽出的农户组成一个样本。';
  }
}

/* ---------- p4 抽样的代表性 ---------- */
function drawP4(){
  var svg = $('#p4-svg'); if (!svg) return; view(svg, 1800);
  var s = ST.p4 || 0;
  if (s === 0){
    rect(60, 62, 810, 300, { rx: 18, fill: '#FFFCF4', stroke: 'rgba(122,96,60,.28)', w: 1.6 });
    txt(90, 106, '（1）群众中的受欢迎程度', { anchor: 'start', size: 28, fill: JADE, weight: 700 });
    ['需要对全体居民进行调查吗？', '对一所中学学生的调查结果，', '能否反映越剧的受欢迎程度？'].forEach(function(t, i){
      txt(90, 154 + i*36, t, { anchor: 'start', size: 24, fill: INK2 });
    });
    rect(88, 256, 754, 96, { rx: 12, fill: '#F2F8F4', stroke: JADE, w: 1.4 });
    txt(112, 292, '答：不需要全面调查，可以抽样调查；', { anchor: 'start', size: 22, fill: INK });
    txt(112, 328, '只调查一所中学，对象单一，缺乏代表性。', { anchor: 'start', size: 22, fill: INK });
    rect(930, 62, 810, 300, { rx: 18, fill: '#FFFCF4', stroke: 'rgba(122,96,60,.28)', w: 1.6 });
    txt(960, 106, '（2）能否代表全校学生的意见', { anchor: 'start', size: 28, fill: RED, weight: 700 });
    ['对某校七年级学生的调查结果，能', '代表这所学校全体学生的意见吗？', '如果不能，应如何改进调查方法？'].forEach(function(t, i){
      txt(960, 154 + i*36, t, { anchor: 'start', size: 24, fill: INK2 });
    });
    rect(958, 244, 754, 108, { rx: 12, fill: '#FFF6E6', stroke: RED, w: 1.4 });
    txt(982, 272, '答：不能，不同年级学生在年龄、兴趣上有差异。', { anchor: 'start', size: 21, fill: INK });
    txt(982, 302, '改进：上下学时段在校门口随机询问经过的学生，', { anchor: 'start', size: 21, fill: INK });
    txt(982, 332, '或先随机选定一些学号，再询问这些学号的学生。', { anchor: 'start', size: 21, fill: INK });
    bandBox(100, 384, 1600, 84, ['结论：样本中的个体要有代表性，样本容量要合适——这是抽样调查能否反映总体情况的关键。'], { fs: 27, weight: 600, color: INK });
    $('#p4-foot').innerHTML = '例 3：调查对象要有代表性（不能只有一所学校、只有一个年级），样本容量也要合适。';
  } else if (s === 1){
    rect(90, 62, 1620, 132, { rx: 18, fill: '#F2F8F4', stroke: JADE, w: 1.8 });
    txt(900, 106, '简单随机抽样  simple random sampling', { size: 30, fill: JADE, weight: 700 });
    txt(900, 158, '在抽样时，如果每一个个体被抽到的机会都相等，这样的抽样方法叫作简单随机抽样。', { size: 27, fill: INK, weight: 600 });
    for (var i = 0; i < 10; i++){
      var cxx = 180 + i*130, on = (i === 6);
      rect(cxx, 238, 104, 112, { rx: 10, fill: on ? '#F0C9BC' : '#FFFCF4', stroke: on ? RED : LN2, w: on ? 2.4 : 1.6 });
      txt(cxx + 52, 306, String(i + 1), { size: 30, fill: on ? RED : INK2, weight: 700 });
    }
    txt(900, 402, '把每名学生的名字写在相同的纸条上，放进盒子里搅匀，任意抽出 1 张。', { size: 26, fill: INK2 });
    bandBox(240, 424, 1320, 68, ['10 名学生中每人被抽到的机会都相等，都是 1/10。'], { fs: 26, weight: 600, fill: '#FFF6E6', stroke: 'rgba(168,64,45,.3)', color: RED });
    $('#p4-foot').innerHTML = '简单随机抽样：每一个个体被抽到的机会都相等，抽签、抓阄、随机数表等都是常用的方法。';
  } else {
    rect(90, 56, 1620, 90, { rx: 16, fill: '#FFFCF4', stroke: 'rgba(122,96,60,.25)', w: 1.5 });
    txt(118, 94, '背景：某地中学生经典诗词大赛约 12 000 名学生参加，要抽取 600 份答卷进行统计分析。', { anchor: 'start', size: 24, fill: INK2 });
    txt(118, 130, '已知：每 30 名学生的答卷装订成一叠（一袋）；同一所学校的答卷袋连续编号。', { anchor: 'start', size: 24, fill: BRZ, weight: 600 });
    var BX = [70, 640, 1210], BW = 520, BY = 168, BH = 196;
    var cols = [JADE, BLUE, RED];
    var hs = ['① 算一算有多少袋', '② 怎样抽袋', '③ 统计抽出的答卷'];
    var ls = [
      ['12 000÷30＝400（袋）', '每袋 30 份答卷', '把 400 袋分别编号 1～400'],
      ['简单随机抽样抽出 20 袋', '或：随机起点，每隔 20 袋', '抽 1 袋，共抽 20 袋'],
      ['20×30＝600（份）', '对抽出的 600 份答卷', '统计分析每部分作答情况']
    ];
    for (var b = 0; b < 3; b++){
      rect(BX[b], BY, BW, BH, { rx: 18, fill: '#FFFCF4', stroke: cols[b], w: 1.8 });
      txt(BX[b] + BW/2, BY + 46, hs[b], { size: 27, fill: cols[b], weight: 700 });
      ls[b].forEach(function(t, k){ txt(BX[b] + BW/2, BY + 98 + k*38, t, { size: 23, fill: k === 0 ? INK : INK2, weight: k === 0 ? 700 : 0 }); });
    }
    arrow(594, 266, 634, 266, { stroke: BRZ, w: 3, size: 12 });
    arrow(1164, 266, 1204, 266, { stroke: BRZ, w: 3, size: 12 });
    bandBox(90, 384, 1620, 92, ['同一所学校的答卷袋连续编号：按编号等距抽取能让不同学校都有机会入选，样本分布更均衡。'], { fs: 26 });
    $('#p4-foot').innerHTML = '合作学习：先算袋数 400 袋 → 随机抽 20 袋（等距抽取）→ 20×30＝600 份，使获取的数据具有代表性。';
  }
}

/* ---------- p5 条形统计图 ---------- */
function drawP5(){
  var svg = $('#p5-svg'); if (!svg) return; view(svg, 1800);
  var s = ST.p5 || 0;
  var top = 102, base = 366;
  if (s === 0){
    txt(900, 44, '第七次全国人口普查中四个直辖市的人口统计图', { size: 26, fill: INK, weight: 600 });
    var vmax = 3500;
    yaxis(210, base, 1700, top, vmax, [0, 500, 1000, 1500, 2000, 2500, 3000, 3500], '人口/万人');
    var data = [['北京', 2189], ['上海', 2487], ['天津', 1387], ['重庆', 3205]];
    var bw = 150;
    data.forEach(function(d, i){
      var cx = 390 + i*360, h = d[1] / vmax * (base - top), mx = (d[1] === 3205);
      rect(cx - bw/2, base - h, bw, h, { fill: mx ? '#F0C9BC' : '#EAD7A8', stroke: mx ? RED : BRZ, w: 2 });
      txt(cx, base - h - 14, numStr(d[1]), { size: 29, fill: mx ? RED : INK, weight: 700, num: true });
      txt(cx, base + 38, d[0], { size: 27, fill: INK, weight: 600 });
    });
    txt(1690, base + 38, '直辖市', { anchor: 'end', size: 22, fill: INK3 });
    $('#p5-foot').innerHTML = '条形统计图：两条互相垂直的数轴分别表示两个标目；长方形的高表示人口数，最高的是重庆（3 205 万人）。';
  } else {
    txt(900, 44, '几种生物的基因数量统计图', { size: 26, fill: INK, weight: 600 });
    var vmax2 = 50000;
    yaxis(210, base, 1700, top, vmax2, [0, 10000, 20000, 30000, 40000, 50000], '基因数量/个');
    var g = [['稻米', 50000], ['人类', 25000], ['拟南芥', 25500], ['蠕虫', 17800], ['果蝇', 13600], ['流感病毒', 1750]];
    var bw2 = 130;
    g.forEach(function(d, i){
      var cx = 360 + i*248, h = d[1] / vmax2 * (base - top), mx = (i === 0);
      rect(cx - bw2/2, base - h, bw2, h, { fill: mx ? '#F0C9BC' : '#EAD7A8', stroke: mx ? RED : BRZ, w: 2 });
      txt(cx, base - h - 14, numStr(d[1]), { size: 27, fill: mx ? RED : INK, weight: 700, num: true });
      txt(cx, base + 38, d[0], { size: 25, fill: INK, weight: 600 });
    });
    $('#p5-foot').innerHTML = '长方形越高，数据越大：稻米的基因数量最多（50 000 个），流感病毒最少（1 750 个）。';
  }
}

/* ---------- p6 折线统计图 ---------- */
function drawP6(){
  var svg = $('#p6-svg'); if (!svg) return; view(svg, 1800);
  var s = ST.p6 || 0;
  var vals = [9.17, 8.91, 10.67, 10.75, 11.81, 12.48];
  var labs = ['9.17', '8.91', '10.67', '10.75', '11.81', '12.48'];
  if (s === 0){
    txt(900, 44, '某汽车厂 2022 年 1～6 月新能源车产量的折线统计图', { size: 26, fill: INK, weight: 600 });
    var top = 100, base = 364, vmin = 8.5, vmax = 13, x0 = 330, x1 = 1520;
    var yf = function(v){ return base - (v - vmin) / (vmax - vmin) * (base - top); };
    var xf = function(i){ return x0 + (x1 - x0) * i / 5; };
    line(230, top - 10, 230, base, { stroke: INK2, w: 2.2 });
    line(230, base, 1700, base, { stroke: INK2, w: 2.2 });
    for (var t = 9; t <= 13; t++){
      var ty = yf(t);
      line(230, ty, 239, ty, { stroke: INK2, w: 1.8 });
      txt(218, ty + 8, String(t), { anchor: 'end', size: 21, fill: INK3 });
    }
    txt(240, top - 24, '月产量/万辆', { anchor: 'start', size: 21, fill: INK2 });
    var d = 'M ' + vals.map(function(v, i){ return xf(i) + ' ' + yf(v); }).join(' L ');
    path(d, { stroke: BLUE, w: 3.4, cap: 'round', join: 'round' });
    vals.forEach(function(v, i){
      dotp(xf(i), yf(v), { r: 7, fill: RED });
      txt(xf(i), yf(v) - 16, labs[i], { size: 24, fill: INK, weight: 700, num: true });
      txt(xf(i), base + 38, (i + 1) + ' 月', { size: 25, fill: INK, weight: 600 });
    });
    txt(1690, base + 38, '月份', { anchor: 'end', size: 22, fill: INK3 });
    $('#p6-foot').innerHTML = '先列表，再描点、连线：折线统计图能直观反映数据变化的趋势和若干组数据之间的相互关系。';
  } else {
    txt(560, 44, '某汽车厂 2022 年 1～6 月新能源车产量折线统计图（趋势图）', { size: 21, fill: INK, weight: 600 });
    var top2 = 96, base2 = 350, vmin2 = 8.5, vmax2 = 13, xa = 190, xb = 1010;
    var yf2 = function(v){ return base2 - (v - vmin2) / (vmax2 - vmin2) * (base2 - top2); };
    var xf2 = function(i){ return xa + (xb - xa) * i / 5; };
    line(130, top2, 130, base2, { stroke: INK2, w: 2.2 });
    line(130, base2, 1080, base2, { stroke: INK2, w: 2.2 });
    for (var t2 = 9; t2 <= 13; t2++){
      var ty2 = yf2(t2);
      line(130, ty2, 138, ty2, { stroke: INK2, w: 1.8 });
      txt(120, ty2 + 8, String(t2), { anchor: 'end', size: 20, fill: INK3 });
    }
    txt(138, top2 - 16, '月产量/万辆', { anchor: 'start', size: 20, fill: INK2 });
    path('M ' + vals.map(function(v, i){ return xf2(i) + ' ' + yf2(v); }).join(' L '), { stroke: BLUE, w: 3, cap: 'round', join: 'round' });
    vals.forEach(function(v, i){
      dotp(xf2(i), yf2(v), { r: 6, fill: RED });
      txt(xf2(i), yf2(v) - 14, labs[i], { size: 20, fill: INK, weight: 700, num: true });
      txt(xf2(i), base2 + 34, (i + 1) + '月', { size: 21, fill: INK, weight: 600 });
    });
    /* 趋势线：尽量靠近较多点的直线 */
    line(190, 322, 1010, 132, { stroke: RED, w: 3, dash: '10 7', cap: 'round' });
    txt(600, 276, '趋势线', { anchor: 'middle', size: 21, fill: RED, weight: 700 });
    line(612, 254, 626, 232, { stroke: RED, w: 1.8, dash: '4 3' });
    /* 右侧计算面板 */
    rect(1110, 60, 630, 372, { rx: 16, fill: '#FFFCF4', stroke: 'rgba(122,96,60,.25)', w: 1.5 });
    txt(1150, 108, '① 2→3 月线段最陡，增长最快', { anchor: 'start', size: 25, fill: RED, weight: 700 });
    txt(1150, 150, '(10.67－8.91)÷8.91≈19.8%', { anchor: 'start', size: 26, fill: INK, weight: 600 });
    txt(1150, 212, '② 第二季度比第一季度：', { anchor: 'start', size: 25, fill: RED, weight: 700 });
    txt(1150, 252, '第一季度：9.17＋8.91＋10.67＝28.75', { anchor: 'start', size: 22, fill: INK2 });
    txt(1150, 288, '第二季度：10.75＋11.81＋12.48＝35.04', { anchor: 'start', size: 22, fill: INK2 });
    txt(1150, 330, '(35.04－28.75)÷28.75≈21.9%', { anchor: 'start', size: 26, fill: JADE, weight: 700 });
    txt(1150, 390, '③ 折线向右上方倾斜：产量逐月上升', { anchor: 'start', size: 23, fill: INK3 });
    $('#p6-foot').innerHTML = '折线越陡，变化越快：2 月至 3 月的线段最陡，月产量增长最快；趋势图能更直观地反映整体变化趋势。';
  }
}

/* ---------- p7 扇形统计图 ---------- */
function drawP7(){
  var svg = $('#p7-svg'); if (!svg) return; view(svg, 1800);
  var s = ST.p7 || 0;
  var D = [
    { title: '某种学生快餐（300 g）营养成分统计图', cx: 470,
      parts: [{ name: '蛋白质', v: 45, pct: '45%', deg: 162 }, { name: '糖类', v: 40, pct: '40%', deg: 144 }, { name: '脂肪', v: 10, pct: '10%', deg: 36 }, { name: '矿物质和维生素', v: 5, pct: '5%', deg: 18 }],
      lines: ['脂肪：300×10%＝30（g）　蛋白质最多：300×45%＝135（g）　最少：300×5%＝15（g）', '最多的蛋白质是最少的 45%÷5%＝9 倍；蛋白质的圆心角：360°×45%＝162°'] },
    { title: '某市 2023 年 6 月晴天、阴天、雨天天数的扇形统计图', cx: 470,
      parts: [{ name: '晴天', v: 8, pct: '26.7%', deg: 96 }, { name: '阴天', v: 5, pct: '16.7%', deg: 60 }, { name: '雨天', v: 17, pct: '56.7%', deg: 204 }],
      lines: ['共 30 天：晴天 8 天占 26.7%，阴天 5 天占 16.7%，雨天 17 天占 56.7%（精确到 0.1%）', '圆心角：360°×8/30＝96°，360°×5/30＝60°，360°×17/30＝204°'] },
    { title: '某班同学参加课外兴趣小组情况统计图', cx: 470,
      parts: [{ name: '体育', v: 60, pct: '60%', deg: 216 }, { name: '文艺', v: 30, pct: '30%', deg: 108 }, { name: '美术', v: 10, pct: '10%', deg: 36 }],
      lines: ['人数比：文艺∶体育∶美术＝30%∶60%∶10%＝3∶6∶1；体育最多，美术最少', '最多的比最少的多 20 人：20÷(60%－10%)＝20÷50%＝40（人）'] }
  ];
  var d = D[s];
  txt(900, 44, d.title, { size: 26, fill: INK, weight: 600 });
  var cx = d.cx, cy = 232, R = 150, a = -90;
  var tot = d.parts.reduce(function(sum, p){ return sum + p.v; }, 0);
  d.parts.forEach(function(p, i){
    var sw = p.v / tot * 360;
    sector(cx, cy, R, a, a + sw, { fill: PIE_COL[i % PIE_COL.length], stroke: '#FFFCF4', w: 3 });
    p.mid = a + sw / 2; p.sw = sw;
    a += sw;
  });
  circle(cx, cy, R, { stroke: BRZ, w: 2.4 });
  d.parts.forEach(function(p, i){
    if (p.sw < 30) return;
    var pr = pt(cx, cy, R * 0.64, p.mid);
    txt(pr.x, pr.y + 10, p.pct, { size: 28, fill: '#2B2418', weight: 700, num: true });
  });
  /* 图例 */
  var lx = 900, ly = 108, rh = 64;
  txt(lx + 520, 82, '百分比', { anchor: 'end', size: 20, fill: INK3 });
  txt(lx + 740, 82, '圆心角', { anchor: 'end', size: 20, fill: INK3 });
  d.parts.forEach(function(p, i){
    var yy = ly + i*rh;
    rect(lx, yy - 26, 28, 28, { rx: 5, fill: PIE_COL[i % PIE_COL.length], stroke: 'rgba(90,70,40,.3)', w: 1.2 });
    txt(lx + 44, yy + 2, p.name, { anchor: 'start', size: 28, fill: INK, weight: 600 });
    txt(lx + 520, yy + 2, p.pct, { anchor: 'end', size: 29, fill: INK, weight: 700 });
    txt(lx + 740, yy + 2, p.deg + '°', { anchor: 'end', size: 27, fill: BRZ, weight: 700, num: true });
  });
  bandBox(70, 408, 1660, 92, d.lines, { fs: 24, lh: 36 });
  $('#p7-foot').innerHTML = s === 0 ? '扇形统计图的特点：直观地反映各部分在总体中所占的比例；圆心角＝360°×百分比。' : (s === 1 ? '绘制扇形统计图：先算百分比，再算圆心角＝360°×百分比，最后画扇形并标注。' : '各部分百分比之和为 100%，各扇形圆心角之和为 360°（这里 216°＋108°＋36°＝360°）。');
}

/* ---------- p8 频数与频率 ---------- */
function drawP8(){
  var svg = $('#p8-svg'); if (!svg) return; view(svg, 1800);
  var s = ST.p8 || 0;
  if (s === 0){
    txt(70, 42, '某医院去年 10 月出生的 20 名新生儿体重（kg）：4.7，3.6，3.8，2.8，3.6，2.9，4.8，3.4，3.3，3.5，3.2，4.3，3.4，4.0，3.7，3.5，3.6，3.5，4.5，3.7', { anchor: 'start', size: 21, fill: INK3 });
    var rows = [
      { cells: ['组别/kg', '人数（频数）'], fs: 24 },
      { cells: ['2.75～3.15', '2'], fs: 25 },
      { cells: ['3.15～3.55', '7'], fs: 25, fill: '#FFF6E6', color: RED, weight: 700 },
      { cells: ['3.55～3.95', '6'], fs: 25 },
      { cells: ['3.95～4.35', '2'], fs: 25 },
      { cells: ['4.35～4.75', '2'], fs: 25 },
      { cells: ['4.75～5.15', '1'], fs: 25 },
      { cells: ['合计', '20'], fs: 25, fill: '#F4EBD5', color: INK, weight: 600 }
    ];
    tbl(100, 64, [340, 220], 42, rows);
    rect(700, 64, 1040, 336, { rx: 16, fill: '#FFFCF4', stroke: 'rgba(122,96,60,.25)', w: 1.5 });
    txt(740, 110, '组距：每一组后一个边界值与前一个边界值之差', { anchor: 'start', size: 23, fill: INK2 });
    txt(740, 154, '0.4 kg：3.15－2.75＝0.4，各组组距都相等', { anchor: 'start', size: 25, fill: JADE, weight: 700 });
    txt(740, 204, '从频数表看数据的分布：', { anchor: 'start', size: 25, fill: INK, weight: 700 });
    ['· 3.15～3.55 kg 人数最多：7 人', '· 4.75～5.15 kg 人数最少：1 人', '· 体重在 4.35 kg 以上：2＋1＝3（人）', '· 各组人数之和：2＋7＋6＋2＋2＋1＝20（人）'].forEach(function(t, i){
      txt(740, 244 + i*38, t, { anchor: 'start', size: 24, fill: INK2 });
    });
    $('#p8-foot').innerHTML = '数据分组后落在各小组内的数据个数称为频数；组距 0.4 kg、分成 6 组，各组频数之和等于 20。';
  } else {
    var step = [
      ['① 选组距，定组数', '组数取大于 (最大值－最小值)÷组距 的最小整数：(4.8－2.8)÷0.4＝5，大于 5 的最小整数是 6 → 分成 6 组。'],
      ['② 确定各组的边界值', '第一组起始边界值比最小数据小一些（最小 2.8 → 起取 2.75）；边界值可比数据多取一位小数；再按组距 0.4 依次写出各组边界值。'],
      ['③ 列表、划记，统计各组频数', '填写组别、划记、频数，得到频数表；核对：各组频数之和＝数据总数 20。数据在 100 个以内时，通常分成 5～12 组。']
    ];
    var ys = [60, 192, 324];
    var cols = [JADE, BLUE, RED];
    step.forEach(function(st, i){
      rect(120, ys[i], 1560, 118, { rx: 18, fill: '#FFFCF4', stroke: cols[i], w: 1.8 });
      circle(180, ys[i] + 59, 30, { fill: cols[i] });
      txt(180, ys[i] + 70, String(i + 1), { size: 30, fill: '#FFFCF4', weight: 700, num: true });
      txt(232, ys[i] + 46, st[0], { anchor: 'start', size: 28, fill: cols[i], weight: 700 });
      txt(232, ys[i] + 90, st[1], { anchor: 'start', size: 23, fill: INK2 });
    });
    $('#p8-foot').innerHTML = '列频数表的一般步骤：定组距求组数 → 定各组边界值 → 列表划记、统计频数。';
  }
}

/* ---------- p9 频率 ---------- */
function drawP9(){
  var svg = $('#p9-svg'); if (!svg) return; view(svg, 1800);
  var s = ST.p9 || 0;
  if (s === 0){
    txt(520, 44, '七年级某班 20 名男生 100 m 跑成绩的频数表（表 6-10）', { size: 24, fill: INK, weight: 600 });
    var rows = [
      { cells: ['组别/秒', '频数', '频率'], fs: 24 },
      { cells: ['12.55～13.55', '2', '0.10'], fs: 25 },
      { cells: ['13.55～14.55', '5', '0.25'], fs: 25, fill: '#FFF6E6', color: RED, weight: 600 },
      { cells: ['14.55～15.55', '7', '0.35'], fs: 25, fill: '#FFF6E6', color: RED, weight: 600 },
      { cells: ['15.55～16.55', '4', '0.20'], fs: 25 },
      { cells: ['16.55～17.55', '2', '0.10'], fs: 25 },
      { cells: ['合计', '20', '1.00'], fs: 25, fill: '#F4EBD5', color: INK, weight: 600 }
    ];
    tbl(110, 66, [360, 200, 220], 46, rows);
    rect(980, 66, 760, 322, { rx: 16, fill: '#FFFCF4', stroke: 'rgba(122,96,60,.25)', w: 1.5 });
    txt(1016, 112, '频率＝频数÷数据总数', { anchor: 'start', size: 26, fill: INK, weight: 700 });
    txt(1016, 154, '2÷20＝0.1；5÷20＝0.25；7÷20＝0.35；', { anchor: 'start', size: 23, fill: INK2 });
    txt(1016, 190, '4÷20＝0.2；2÷20＝0.1。', { anchor: 'start', size: 23, fill: INK2 });
    txt(1016, 242, '15.5 秒或小于 15.5 秒：前三组', { anchor: 'start', size: 24, fill: RED, weight: 700 });
    txt(1016, 280, '累计频数：2＋5＋7＝14（人）', { anchor: 'start', size: 23, fill: INK2 });
    txt(1016, 316, '14÷20＝0.7＝70%', { anchor: 'start', size: 26, fill: INK, weight: 700 });
    txt(1016, 364, '各组频率之和：0.1＋0.25＋0.35＋0.2＋0.1＝1', { anchor: 'start', size: 22, fill: JADE, weight: 600 });
    $('#p9-foot').innerHTML = '频率＝频数÷数据总数；频率×100% 就是百分比；各组频率之和等于 1。';
  } else {
    txt(420, 40, '某食品厂生产的 200 袋饼干的质量的频数表（表 6-11）', { size: 23, fill: INK, weight: 600 });
    var f = function(c){ return { cells: c, fs: 22 }; };
    var rows2 = [
      { cells: ['组别/g', '频数', '频率'], fs: 22 },
      f(['49.775～49.825', '1', '0.005']), f(['49.825～49.875', '2', '0.01']),
      { cells: ['49.875～49.925', '1', '0.005'], fs: 22, fill: '#EAF4EE' },
      { cells: ['49.925～49.975', '50', '0.25'], fs: 22, fill: '#EAF4EE' },
      { cells: ['49.975～50.025', '100', '0.5'], fs: 22, fill: '#EAF4EE' },
      { cells: ['50.025～50.075', '40', '0.2'], fs: 22, fill: '#EAF4EE' },
      { cells: ['50.075～50.125', '4', '0.02'], fs: 22, fill: '#EAF4EE' },
      f(['50.125～50.175', '2', '0.01']),
      { cells: ['合计', '200', '1.00'], fs: 22, fill: '#F4EBD5', color: INK, weight: 600 }
    ];
    tbl(60, 58, [310, 150, 190], 33, rows2);
    rect(760, 58, 990, 372, { rx: 16, fill: '#FFFCF4', stroke: 'rgba(122,96,60,.25)', w: 1.5 });
    txt(800, 102, '（1）频率＝频数÷200：', { anchor: 'start', size: 26, fill: INK, weight: 700 });
    txt(800, 142, '1÷200＝0.005，2÷200＝0.01，…', { anchor: 'start', size: 23, fill: INK2 });
    txt(800, 180, '依次为 0.005，0.01，0.005，0.25，0.5，0.2，0.02，0.01', { anchor: 'start', size: 22, fill: INK2 });
    txt(800, 228, '（2）合格范围：50±0.12 → 49.88～50.12 g', { anchor: 'start', size: 25, fill: RED, weight: 700 });
    txt(800, 270, '合格频率＝0.005＋0.25＋0.5＋0.2＋0.02', { anchor: 'start', size: 23, fill: INK2 });
    txt(800, 308, '＝0.975＝97.5%', { anchor: 'start', size: 26, fill: JADE, weight: 700 });
    txt(800, 352, '2 400×(1－97.5%)＝2 400×0.025＝60（袋）', { anchor: 'start', size: 24, fill: INK, weight: 600 });
    txt(800, 398, '答：合格率约 97.5%，估计 60 袋达不到合格标准。', { anchor: 'start', size: 23, fill: INK2 });
    $('#p9-foot').innerHTML = '绿色各行是合格范围（49.88～50.12 g）内的组；在样本容量足够大时，可用样本的频数分布估计总体的频数分布。';
  }
}

/* ---------- p10 频数直方图 ---------- */
function drawP10(){
  var svg = $('#p10-svg'); if (!svg) return; view(svg, 1800);
  var s = ST.p10 || 0;
  if (s === 0){
    txt(70, 34, '抽查 20 名同学每分钟脉搏次数（次）：81，73，77，79，80，78，85，80，68，90，80，89，82，81，84，72，83，77，79，75', { anchor: 'start', size: 21, fill: INK3 });
    txt(900, 74, '20 名同学每分钟脉搏次数的频数直方图', { size: 25, fill: INK, weight: 600 });
    var ax = 210, top = 104, base = 372, vmax = 10;
    var ypx = (base - top) / vmax;
    line(ax, top - 8, ax, base, { stroke: INK2, w: 2.2 });
    line(ax, base, 1700, base, { stroke: INK2, w: 2.2 });
    [0, 2, 4, 6, 8, 10].forEach(function(t){
      var y = base - t * ypx;
      line(ax, y, ax + 9, y, { stroke: INK2, w: 1.8 });
      txt(ax - 12, y + 8, String(t), { anchor: 'end', size: 21, fill: INK3 });
    });
    txt(ax + 10, top - 22, '频数', { anchor: 'start', size: 21, fill: INK2 });
    var xv = function(v){ return ax + (v - 65) * (1640 - ax) / 30; };
    var bnd = [67.5, 72.5, 77.5, 82.5, 87.5, 92.5];
    var fr = [2, 4, 9, 3, 2];
    var mids = [70, 75, 80, 85, 90];
    bnd.forEach(function(b){ var x = xv(b); line(x, base, x, base + 8, { stroke: INK2, w: 1.8 }); });
    for (var i = 0; i < 5; i++){
      var x1 = xv(bnd[i]), x2 = xv(bnd[i + 1]), h = fr[i] * ypx, mx = (i === 2);
      rect(x1, base - h, x2 - x1, h, { fill: mx ? '#F0C9BC' : '#EAD7A8', stroke: mx ? RED : BRZ, w: 2 });
      txt((x1 + x2)/2, base - h - 12, String(fr[i]), { size: 26, fill: mx ? RED : INK, weight: 700, num: true });
    }
    mids.forEach(function(m){
      var x = xv(m);
      line(x, base, x, base + 8, { stroke: INK2, w: 1.8 });
      txt(x, base + 36, String(m), { size: 24, fill: INK, weight: 600 });
    });
    txt(1690, base + 36, '脉搏/次', { anchor: 'end', size: 22, fill: INK3 });
    $('#p10-foot').innerHTML = '横轴只标组中值（70，75，80，85，90），相邻长方形紧挨着：宽＝组距 5，高＝频数。';
  } else {
    var BX = [50, 490, 930, 1370], BW = 380, BY = 70, BH = 288;
    var cols = [JADE, BLUE, RED, BRZ];
    var heads = ['① 列频数表', '② 画两条数轴', '③ 作长方形', '④ 标组中值、写图名'];
    var ls = [
      ['把数据适当分组', '列出组别、组中值、频数', '如 67.5～72.5：2'],
      ['横、纵两条数轴', '互相垂直、原点相同', '横轴：组别（脉搏次数）', '纵轴：频数'],
      ['以每组两个边界点', '的线段为底边', '以相应频数为高', '作长方形（宽＝组距）'],
      ['横轴上标出组中值', '（也可标组界）', '写上统计图的名称']
    ];
    for (var k = 0; k < 4; k++){
      rect(BX[k], BY, BW, BH, { rx: 18, fill: '#FFFCF4', stroke: cols[k], w: 1.8 });
      txt(BX[k] + BW/2, BY + 48, heads[k], { size: 25, fill: cols[k], weight: 700 });
      ls[k].forEach(function(t, j){ txt(BX[k] + BW/2, BY + 108 + j*40, t, { size: 22, fill: j === 0 ? INK : INK2, weight: j === 0 ? 600 : 0 }); });
    }
    arrow(434, 214, 484, 214, { stroke: BRZ, w: 3, size: 12 });
    arrow(874, 214, 924, 214, { stroke: BRZ, w: 3, size: 12 });
    arrow(1314, 214, 1364, 214, { stroke: BRZ, w: 3, size: 12 });
    bandBox(100, 384, 1600, 82, ['由若干个宽等于组距、面积表示每一组频数的长方形组成的统计图，叫作频数直方图。'], { fs: 27, weight: 600, color: INK });
    $('#p10-foot').innerHTML = '组距相等时，可把组距看成“1”，长方形的高就表示频数；各长方形面积之和等于数据总数。';
  }
}

/* ---------- p11 探究与阅读 ---------- */
function drawP11(){
  var svg = $('#p11-svg'); if (!svg) return; view(svg, 1800);
  var s = ST.p11 || 0;
  if (s === 0){
    var cfg = [
      { xl: 160, xr: 820, title: '某地 2022 年月平均气温统计图', unit: '气温/℃',
        vals: [4, 6, 11, 17, 22, 26, 30, 29, 24, 18, 12, 6], vmax: 32, color: BLUE },
      { xl: 1000, xr: 1660, title: '某家庭 2022 年月用电量统计图', unit: '用电量/千瓦时',
        vals: [45, 42, 40, 48, 62, 85, 118, 122, 96, 70, 54, 46], vmax: 130, color: RED }
    ];
    var top = 100, base = 326;
    cfg.forEach(function(c){
      txt((c.xl + c.xr)/2, 52, c.title, { size: 25, fill: INK, weight: 600 });
      line(c.xl - 30, top - 8, c.xl - 30, base, { stroke: INK2, w: 2.2 });
      line(c.xl - 30, base, c.xr + 20, base, { stroke: INK2, w: 2.2 });
      txt(c.xl - 22, top - 22, c.unit, { anchor: 'start', size: 21, fill: INK2 });
      var pts = c.vals.map(function(v, i){
        var x = c.xl + (c.xr - c.xl) * i / 11;
        var y = base - v / c.vmax * (base - top);
        return { x: x, y: y };
      });
      path('M ' + pts.map(function(p){ return p.x + ' ' + p.y; }).join(' L '), { stroke: c.color, w: 3.2, cap: 'round', join: 'round' });
      pts.forEach(function(p, i){
        dotp(p.x, p.y, { r: 5, fill: c.color });
        txt(p.x, base + 30, String(i + 1), { size: 19, fill: INK3 });
      });
      txt(c.xr + 26, base + 30, '月份', { anchor: 'start', size: 19, fill: INK3 });
      txt(c.xr + 16, base - 8, '示意图', { anchor: 'end', size: 18, fill: INK3 });
    });
    bandBox(70, 376, 1660, 96, ['① 7、8 月气温最高，用电量也最大；1、2 月气温最低，用电量比 3、4 月高（取暖）。', '② 该家庭用电量随气温变化而变化：气温高时，降温用电明显增多。'], { fs: 25, lh: 38, dfs: -2 });
    $('#p11-foot').innerHTML = '探究活动：把“月平均气温”和“月用电量”两幅折线统计图对照，可以描述用电量与气温之间的关系（图为示意图）。';
  } else if (s === 1){
    var steps = ['① 输入数据：首行、首列写上名称', '② 选中“年份”“GDP”两行数据', '③ 点“插入”—“推荐的图表”—“折线图”', '④ 选择图表样式；还可添加趋势线'];
    steps.forEach(function(t, i){
      var yy = 66 + i*84;
      rect(50, yy, 700, 70, { rx: 14, fill: '#FFFCF4', stroke: LN2, w: 1.5 });
      circle(96, yy + 35, 22, { fill: GOLD });
      txt(96, yy + 43, String(i + 1), { size: 24, fill: '#FFFCF4', weight: 700, num: true });
      txt(134, yy + 45, t, { anchor: 'start', size: 24, fill: INK, weight: 600 });
    });
    var xl = 880, xr = 1700, top = 104, base = 340;
    txt((xl + xr)/2, 50, '2012—2021 年我国 GDP 折线统计图', { size: 23, fill: INK, weight: 600 });
    line(xl - 24, top - 8, xl - 24, base, { stroke: INK2, w: 2.2 });
    line(xl - 24, base, xr + 16, base, { stroke: INK2, w: 2.2 });
    txt(xl - 16, top - 22, 'GDP/亿元', { anchor: 'start', size: 20, fill: INK2 });
    var gdp = [540367, 595244, 643974, 689052, 744127, 832036, 919281, 986515, 1013567, 1143670];
    var gx = function(i){ return 902 + i * 85; };
    var gy = function(v){ return base - (v - 500000) / 700000 * (base - top); };
    ['60 万', '80 万', '100 万', '120 万'].forEach(function(lb, i){
      var v = 600000 + i*200000, y = gy(v);
      line(xl - 24, y, xl - 16, y, { stroke: INK2, w: 1.8 });
      txt(xl - 32, y + 7, lb, { anchor: 'end', size: 19, fill: INK3 });
    });
    path('M ' + gdp.map(function(v, i){ return gx(i) + ' ' + gy(v); }).join(' L '), { stroke: BLUE, w: 3.2, cap: 'round', join: 'round' });
    gdp.forEach(function(v, i){ dotp(gx(i), gy(v), { r: 5, fill: RED }); });
    [[0, '2012'], [3, '2015'], [6, '2018'], [9, '2021']].forEach(function(t){
      txt(gx(t[0]), base + 30, t[1], { size: 19, fill: INK3 });
    });
    bandBox(50, 408, 1700, 74, ['应用：2012—2021 年我国 GDP、R&D 经费支出逐年上升，R&D 经费支出占 GDP 的比重由 1.91% 升至 2.44%。'], { fs: 23 });
    $('#p11-foot').innerHTML = '阅读材料：用计算机软件画统计图——输入数据 → 选中数据 → 插入折线图 → 选样式，还可以添加趋势线。';
  } else {
    var cards = [
      ['① 了解原料', ['查阅资料或访问厂家：', '纸巾的种类与原料；', '1 kg 木材可加工', '多少纸浆、纸巾'], JADE],
      ['② 调查用量', ['设计问卷，收集', '本校学生使用各类', '纸巾的数量，了解', '原生木浆纸巾占比'], BLUE],
      ['③ 分析数据', ['按 1 kg 木材生产', '600 g 纸巾估算：', '需砍伐木材量', '＝纸巾总量÷600'], RED],
      ['④ 对照体验', ['选校园一棵树，', '测量估算其木材量；', '算出一年纸巾需', '砍伐多少棵这样的树'], BRZ],
      ['⑤ 成果展示', ['撰写估计纸巾用量', '的研究报告；分享', '研究过程与成果，', '交流体会并反思'], JADE]
    ];
    cards.forEach(function(c, i){
      var x = 54 + i*348, y = 70, w = 328, h = 274;
      rect(x, y, w, h, { rx: 16, fill: '#FFFCF4', stroke: c[2], w: 1.8 });
      circle(x + 44, y + 46, 24, { fill: c[2] });
      txt(x + 44, y + 55, String(i + 1), { size: 26, fill: '#FFFCF4', weight: 700, num: true });
      txt(x + 78, y + 55, c[0].slice(2), { anchor: 'start', size: 25, fill: c[2], weight: 700 });
      c[1].forEach(function(t, k){ txt(x + 24, y + 122 + k*39, t, { anchor: 'start', size: 21, fill: INK2 }); });
    });
    bandBox(90, 372, 1620, 88, ['核心：用样本估计总体 —— 用部分学生的纸巾用量，估计全校学生一年的用量；再折算需砍伐的木材与树木。'], { fs: 26, weight: 600, color: INK });
    $('#p11-foot').innerHTML = '综合实践活动《纸巾用量的估计》：收集数据 → 整理数据 → 选择统计图描述数据 → 用样本估计总体。';
  }
}

/* ---------- 考点测评 ---------- */
var QS = [
  { kp: '6.1 收集数据的途径', stem: '下列收集数据的方法中，属于间接途径的是（　）', opts: ['观察', '测量', '实验', '查阅资料'], ans: 3, exp: '直接途径包括观察、测量、调查、实验等；查阅资料、上网查询等属于间接途径。' },
  { kp: '6.1 划记法', stem: '用“正”字划记数据，“正”字的每一划代表一个或一次。若某小组的记录为“正正一”，则表示出现的次数是（　）', opts: ['10', '11', '12', '6'], ans: 1, exp: '一个“正”字是 5 划，“正正一”＝5＋5＋1＝11（次）。' },
  { kp: '6.1 全面调查与抽样调查', stem: '下列调查中，适合采用抽样调查的是（　）', opts: ['检测一批灯管的使用寿命', '了解某班学生的身高情况', '全国人口普查', '某公司对退休职工进行健康检查'], ans: 0, exp: '检测灯管使用寿命带有破坏性，不可能对所有灯管逐一检测，必须抽样调查；其余三项对象数量有限或要求准确，适合全面调查。' },
  { kp: '6.1 总体、个体、样本、样本容量', stem: '为了解某县 2 000 名学生的视力情况，从中抽取 200 名学生进行调查。下列说法正确的是（　）', opts: ['2 000 名学生是总体', '每名学生是个体', '200 名学生是样本容量', '样本容量是 200'], ans: 3, exp: '样本容量是样本中个体的数目，只是一个数，不带单位，所以样本容量是 200。总体、个体、样本指考察的指标（视力情况），不是学生本身。' },
  { kp: '6.1 简单随机抽样', stem: '下列抽样方法中，属于简单随机抽样的是（　）', opts: ['抽取某班成绩最好的 10 名学生', '把全校学生的学号搅匀后任意抽取 50 个', '放学时段只询问经过的女生', '只调查七年级一个班的学生'], ans: 1, exp: '简单随机抽样要求每一个个体被抽到的机会都相等。把学号搅匀后任意抽取，每个学号被抽到的机会相等；其余三种都有偏向，缺乏代表性。' },
  { kp: '6.2 条形统计图', stem: '在条形统计图中，长方形的高表示（　）', opts: ['其中一个标目的数据', '两个标目数据的和', '各部分所占的百分比', '数据变化的趋势'], ans: 0, exp: '条形统计图由两条互相垂直的数轴和若干长方形组成，长方形的高表示其中一个标目的数据。' },
  { kp: '6.2 折线统计图的选择', stem: '要反映某地一周内每天最高气温的变化趋势，最合适的统计图是（　）', opts: ['条形统计图', '折线统计图', '扇形统计图', '频数直方图'], ans: 1, exp: '折线统计图能直观反映数据变化的趋势；条形统计图便于比较数量多少，扇形统计图反映部分与总体的比例。' },
  { kp: '6.2 折线统计图 · 增长率', stem: '某汽车厂 2022 年 2 月新能源车产量为 8.91 万辆，3 月为 10.67 万辆，则 2 月至 3 月产量的增长率约为（　）', opts: ['12.4%', '16.5%', '19.8%', '21.9%'], ans: 2, exp: '增长率＝增长量÷基期量＝(10.67－8.91)÷8.91＝1.76÷8.91≈19.8%。' },
  { kp: '6.3 扇形统计图 · 圆心角', stem: '在扇形统计图中，某扇形占整个圆的 25%，则这个扇形的圆心角是（　）', opts: ['25°', '90°', '180°', '360°'], ans: 1, exp: '圆心角＝360°×百分比＝360°×25%＝90°。' },
  { kp: '6.3 扇形统计图 · 计算', stem: '某班 40 名学生中，喜欢篮球的有 12 名。在扇形统计图中，表示“喜欢篮球”的扇形圆心角是（　）', opts: ['30°', '72°', '108°', '120°'], ans: 2, exp: '12÷40＝30%，圆心角＝360°×30%＝108°。' },
  { kp: '6.4 频数与频率', stem: '某班 50 名学生中，身高在 155～160 cm 一组的有 15 人，则这一组的频率是（　）', opts: ['0.3', '0.15', '3', '0.25'], ans: 0, exp: '频率＝频数÷数据总数＝15÷50＝0.3（频率是比值，不是人数）。' },
  { kp: '6.5 频数直方图', stem: '在频数直方图中，每个小长方形的面积表示（　）', opts: ['组距', '相应组的频数', '相应组的频率', '数据总数'], ans: 1, exp: '频数直方图的每个长方形宽等于组距、面积表示相应组的频数；组距相等时，长方形的高就表示频数。' }
];
var QUIZ_TIP = ['回看 6.1—6.5 的核心概念与例题', '重点补错题涉及的小节', '可以进入下一阶段的学习'];

DRAW[1] = drawP1; DRAW[2] = drawP2; DRAW[3] = drawP3; DRAW[4] = drawP4;
DRAW[5] = drawP5; DRAW[6] = drawP6; DRAW[7] = drawP7; DRAW[8] = drawP8;
DRAW[9] = drawP9; DRAW[10] = drawP10; DRAW[11] = drawP11;