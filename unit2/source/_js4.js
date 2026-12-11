/* ============================================================
   H4 制度与变革 · 三幕
   ============================================================ */
function S(tag, attrs, parent) {
  var e = document.createElementNS('http://www.w3.org/2000/svg', tag);
  for (var k in attrs) if (attrs.hasOwnProperty(k)) e.setAttribute(k, attrs[k]);
  if (parent) parent.appendChild(e);
  return e;
}

/* ---------------- 第一幕：分封金字塔 ---------------- */
var PYR = [
  { n: '天子', sub: '周王 · 天下共主', w: 108, c: '#2F5548', t: '镐京的周王，把土地和人民分给宗亲、功臣和先代贵族。' },
  { n: '诸侯', sub: '鲁 · 晋 · 齐 · 宋 · 燕', w: 196, c: '#4E7C6A', t: '在封国内再分封卿大夫；对周王纳贡、调兵、朝觐述职。' },
  { n: '卿大夫', sub: '诸侯的宗亲与重臣', w: 284, c: '#6E9A82', t: '从诸侯那里受封采邑，再往下分给士。' },
  { n: '士', sub: '低等贵族', w: 372, c: '#93B39F', t: '有食田、可做官，是贵族的最下层，也是军队的骨干。' },
  { n: '平民 · 奴隶', sub: '耕田、服役、納贡', w: 460, c: '#C2D6C7', t: '承担赋税、徭役和兵役，是这套秩序真正的底座。' }
];
var pyrSel = 0;
function drawPyramidImg(host) {
  host.innerHTML = '';
  var W = host.clientWidth, H = host.clientHeight;
  host.setAttribute('viewBox', '0 0 ' + W + ' ' + H);
  host.setAttribute('class', 'pyr');
  var capH = 64, chipH = 30, pad = 4;
  var area = { x: pad, y: 2, w: W - pad * 2, h: H - capH - chipH - 6 };
  var ar = (typeof PYR_IMG_AR === 'number' && PYR_IMG_AR > 0) ? PYR_IMG_AR : 1.333;
  var iw = area.w, ih = iw / ar;
  if (ih > area.h) { ih = area.h; iw = ih * ar; }
  var ix = area.x + (area.w - iw) / 2, iy = area.y + (area.h - ih) / 2;
  S('rect', { x: ix, y: iy, width: iw, height: ih, rx: 10, fill: '#F7F2E4', stroke: '#D9C9A6', 'stroke-width': 1 }, host);
  var im = S('image', { x: ix, y: iy, width: iw, height: ih, preserveAspectRatio: 'xMidYMid slice', style: 'cursor:zoom-in' }, host);
  im.setAttribute('href', PYR_IMG);
  im.setAttributeNS('http://www.w3.org/1999/xlink', 'xlink:href', PYR_IMG);
  im.addEventListener('click', function () { showPyrZoom(); });

  var names = ['天子', '诸侯', '卿大夫', '士', '平民·奴隶'];
  var chipY = H - capH - chipH + 2, gap = 6;
  var cwid = (W - pad * 2 - gap * 4) / 5;
  names.forEach(function (n, i) {
    var x = pad + i * (cwid + gap);
    var on = pyrSel === i;
    S('rect', { x: x, y: chipY, width: cwid, height: 22, rx: 11, fill: on ? '#2F5548' : 'rgba(255,255,255,.92)', stroke: on ? '#2F5548' : '#D5E3D8', style: 'cursor:pointer' }, host)
      .addEventListener('click', function () { pyrSel = i; drawPyramid(); });
    S('text', { x: x + cwid / 2, y: chipY + 15, 'text-anchor': 'middle', style: 'font-size:10.5px;font-weight:' + (on ? 700 : 500) + ';fill:' + (on ? '#F7FBF8' : '#4C6A58') + ';pointer-events:none' }, host).textContent = n;
  });
  var p1 = PYR[pyrSel];
  var cy = H - capH + 4;
  S('rect', { x: pad, y: cy, width: W - pad * 2, height: capH - 8, rx: 10, fill: '#F5FAF6', stroke: '#E1EBE4' }, host);
  S('text', { x: pad + 12, y: cy + 20, style: 'font-size:11.5px;fill:#2A6A44;font-weight:700' }, host).textContent = p1.n + '：';
  var tx2 = S('text', { x: pad + 12 + p1.n.length * 12 + 4, y: cy + 20, style: 'font-size:11px;fill:#3F5148' }, host);
  tx2.textContent = p1.t;
  S('text', { x: pad + 12, y: cy + 40, style: 'font-size:10px;fill:#8CA391' }, host).textContent = '点下方层级切换释义 · 点挂图放大';
}

function showPyrZoom() {
  var m = document.getElementById('pyr-zoom');
  if (!m) {
    m = document.createElement('div');
    m.id = 'pyr-zoom';
    m.innerHTML = '<div class="pz-box"><button class="pz-x">✕</button><img alt="西周分封制"></div>';
    document.body.appendChild(m);
    m.addEventListener('click', function (e) {
      if (e.target === m || e.target.classList.contains('pz-x')) m.classList.remove('on');
    });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') m.classList.remove('on'); });
  }
  m.querySelector('img').src = PYR_IMG;
  m.classList.add('on');
}

function drawPyramid() {
  var host = document.getElementById('pyramid-svg');
  if (!host || !host.clientWidth) return;
  if (typeof PYR_IMG !== 'undefined') { drawPyramidImg(host); return; }

  if (!host || !host.clientWidth) return;
  host.innerHTML = '';
  var W = host.clientWidth, H = host.clientHeight;
  host.setAttribute('viewBox', '0 0 ' + W + ' ' + H);
  host.setAttribute('class', 'pyr');
  var g = S('g', {}, host);
  var M = 26, RW = 104;                      // 右侧注释栏
  var cw = W - M * 2 - RW;                  // 图形可用宽度
  var cx = M + cw / 2;
  var names = [
    ['天子', '周王 · 天下共主'],
    ['诸侯', '鲁 · 晋 · 齐 · 宋 · 燕'],
    ['卿大夫', '诸侯的宗亲与重臣'],
    ['士', '低等贵族 · 军队骨干'],
    ['平民 · 奴隶', '耕田 · 服役 · 纳贡']
  ];
  var cols = [1, 5, 3, 3, 1];
  var hs = [88, 74, 66, 64, 76];
  var gap = 18, top = 34, bot = 86;
  var avail = H - top - bot;
  var sum0 = gap * 4;
  hs.forEach(function (h) { sum0 += h; });
  var sc = Math.min(1.25, avail / sum0);
  var gapS = gap * sc, yCursor = top + Math.max(0, (avail - sum0 * sc) / 2);
  var boxes = [];
  hs.forEach(function (h, i) {
    var bh = h * sc;
    boxes.push({ i: i, x: 0, y: yCursor, w: 0, h: bh });
    yCursor += bh + gapS;
  });
  var midY = function (b) { return b.y + b.h / 2; };
  var midY = function (b) { return b.y + b.h / 2; };
  boxes.forEach(function (b) {
    var n = cols[b.i] || 1;
    var bw;
    if (b.i === 0) bw = Math.min(230, cw * 0.46);
    else if (b.i === 4) bw = cw - 10;
    else bw = (cw - (n - 1) * 14) / n;
    b.w = bw;
    b.items = [];
    for (var k = 0; k < n; k++) {
      var x = b.i === 4 ? M + 5 : (cx - (n * bw + (n - 1) * 14) / 2 + k * (bw + 14));
      b.items.push({ x: x, y: b.y, w: bw, h: b.h });
    }
  });
  /* 连线 */
  var path = '';
  function line(a, bb) {
    path += 'M' + (a.x + a.w / 2) + ' ' + (a.y + a.h) + 'L' + (bb.x + bb.w / 2) + ' ' + bb.y + ' ';
  }
  boxes[0].items.forEach(function (t) { boxes[1].items.forEach(function (c) { line(t, c); }); });
  boxes[1].items.forEach(function (c) { boxes[2].items.forEach(function (b2) { line(c, b2); }); });
  boxes[2].items.forEach(function (b2) { boxes[3].items.forEach(function (c) { line(b2, c); }); });
  S('path', { d: path, stroke: '#CBDACF', 'stroke-width': 1.15, fill: 'none', opacity: .9 }, g);

  /* 盒子 */
  var tone = ['#2F5548', '#4E7C6A', '#6E9A82', '#93B39F', '#C9DCCB'];
  boxes.forEach(function (b) {
    b.items.forEach(function (it, k) {
      var fill = b.i === 4 ? '#DDE9DE' : tone[b.i];
      var tc = b.i >= 4 ? '#2F463A' : '#F7FBF8';
      var r = S('rect', {
        x: it.x, y: it.y, width: it.w, height: it.h, rx: 8,
        fill: fill, stroke: b.i === 4 ? '#C6D8C8' : '#FFFFFF', 'stroke-width': 1.2, class: 'lv',
        opacity: pyrSel === b.i ? 1 : .93
      }, g);
      r.addEventListener('click', function () { pyrSel = b.i; drawPyramid(); });
      var title = b.i === 1 ? ['鲁', '晋', '齐', '宋', '燕'][k] : names[b.i][0];
      var tSize = Math.max(10.5, Math.min(b.i === 0 ? 19 : 16.5, it.h * 0.34));
      var sSize = Math.min(11, Math.max(7.5, it.h * 0.18));
      var hasSub = b.i !== 1 && it.h >= 34;
      S('text', {
        x: it.x + it.w / 2, y: it.y + it.h / 2 + (hasSub ? -it.h * 0.10 : tSize * 0.34),
        'text-anchor': 'middle', style: 'font-size:' + tSize.toFixed(1) + 'px;font-weight:700;fill:' + tc + ';letter-spacing:1px'
      }, g).textContent = title;
      if (hasSub) {
        S('text', {
          x: it.x + it.w / 2, y: it.y + it.h / 2 + it.h * 0.22, 'text-anchor': 'middle',
          style: 'font-size:' + sSize.toFixed(1) + 'px;fill:' + (b.i >= 4 ? 'rgba(47,70,58,.7)' : 'rgba(246,250,247,.85)')
        }, g).textContent = names[b.i][1];
      }
    });
  });

  /* 右侧：权力向下 / 义务向上 */
  var ax = W - M - RW + 10;
  S('path', { d: 'M' + (ax + 12) + ' ' + (top + 8) + 'L' + (ax + 12) + ' ' + (boxes[3].y + 24), stroke: '#AE4E38', 'stroke-width': 1.6, fill: 'none', 'marker-end': 'none' }, g);
  S('path', { d: 'M' + (ax + 6) + ' ' + (boxes[3].y + 18) + 'l6 8 l6 -8', stroke: '#AE4E38', 'stroke-width': 1.6, fill: 'none' }, g);
  var t1 = S('text', { x: ax + 24, y: (top + boxes[3].y) / 2 + 40, 'font-size': 11.5, style: 'fill:#8A3E2A', transform: 'rotate(-90 ' + (ax + 24) + ' ' + ((top + boxes[3].y) / 2 + 40) + ')' }, g);
  t1.textContent = '授民授疆土 · 层层分封';
  S('path', { d: 'M' + (ax + 54) + ' ' + (boxes[2].y + 40) + 'L' + (ax + 54) + ' ' + (top + 22), stroke: '#2F5548', 'stroke-width': 1.6, fill: 'none' }, g);
  S('path', { d: 'M' + (ax + 48) + ' ' + (top + 30) + 'l6 -9 l6 9', stroke: '#2F5548', 'stroke-width': 1.6, fill: 'none' }, g);
  var t2 = S('text', { x: ax + 62, y: (top + boxes[2].y) / 2 + 60, 'font-size': 11.5, style: 'fill:#2F5548', transform: 'rotate(-90 ' + (ax + 62) + ' ' + ((top + boxes[2].y) / 2 + 60) + ')' }, g);
  t2.textContent = '纳贡 · 调兵 · 朝觐';

  /* 底部说明 */
  var p0 = PYR[pyrSel];
  S('rect', { x: M, y: H - 74, width: W - M * 2, height: 60, rx: 10, fill: '#F5FAF6', stroke: '#E1EBE4' }, g);
  S('text', { x: M + 14, y: H - 52, 'font-size': 12.5, fill: '#2A6A44', 'font-weight': 700 }, g).textContent = p0.n + '：';
  var tx = S('text', { x: M + 14 + p0.n.length * 13 + 8, y: H - 52, 'font-size': 12, fill: '#3F5148' }, g);
  tx.textContent = p0.t;
  S('text', { x: M + 14, y: H - 30, 'font-size': 11, fill: '#8CA391' }, g).textContent = '点任意一层：看它在分封制里的位置、土地来源与义务';
}
var HEG = [
  { n: '齐桓公', y: '前 685—前 643 在位', t: '任用管仲改革，打出“尊王攘夷”，葵丘会盟，成为春秋第一个霸主。', k: '葵丘会盟',
    f: ['任用管仲为相：改革内政、发展生产、改革军制', '打出“尊王攘夷”旗号，北击山戎、南征楚', '葵丘会盟，周天子派人参加，正式承认其霸主地位'] },
  { n: '晋文公', y: '前 636—前 628 在位', t: '城濮之战（前 632）“退避三舍”大败楚军，践土会盟称霸。', k: '城濮之战 · 退避三舍',
    f: ['整顿内政，发展生产，训练军队', '城濮之战“退避三舍”，大败楚军', '践土会盟，成为中原霸主'] },
  { n: '楚庄王', y: '前 613—前 591 在位', t: '问鼎中原，邲之战败晋，楚国势力北上。', k: '问鼎中原',
    f: ['任用孙叔敖改革，国力强盛', '“问鼎中原”，直逼周王室', '邲之战大败晋军，楚国称霸'] },
  { n: '吴王阖闾', y: '前 514—前 496 在位', t: '用伍子胥、孙武，破楚入郢，吴国崛起于东南。', k: '破楚入郢',
    f: ['任用伍子胥、孙武改革军政', '五战入郢，攻破楚国都城', '吴国崛起于长江下游'] },
  { n: '越王勾践', y: '前 496—前 465 在位', t: '卧薪尝胆，灭吴称霸，春秋争霸走向尾声。', k: '卧薪尝胆 · 灭吴',
    f: ['战败后卧薪尝胆，励志图强', '灭掉吴国，北上会盟诸侯', '成为春秋最后一个霸主'] }
];
var hegSel = 0;
function drawHegemon() {
  var box = document.getElementById('hegemon-line');
  if (!box) return;
  box.innerHTML = '';
  var keys = ['qi', 'jin', 'chu', 'wu', 'yue'];
  var tl = document.createElement('div');
  tl.className = 'hg-tl';
  tl.style.cssText = 'flex:none;background:#F7FBF8;border:1px solid #E3ECE6;border-radius:10px;padding:8px 10px 2px';
  var svg = '<svg viewBox="0 0 560 58" width="100%" height="58">' +
    '<line x1="18" y1="28" x2="542" y2="28" stroke="#D7E5DB" stroke-width="2"/>';
  HEG.forEach(function (h, i) {
    var x = 40 + i * 122;
    svg += '<g class="tl-hit" data-i="' + i + '" style="cursor:pointer">';
    svg += '<circle cx="' + x + '" cy="28" r="' + (i === hegSel ? 9 : 5.5) + '" fill="' + (i === hegSel ? '#16A06A' : '#9FC3AC') + '" stroke="#fff" stroke-width="2"/>';
    svg += '<text x="' + x + '" y="13" text-anchor="middle" font-size="12" fill="' + (i === hegSel ? '#0F6B4C' : '#7E8F85') + '" font-weight="' + (i === hegSel ? 700 : 500) + '">' + h.n + '</text>';
    svg += '<text x="' + x + '" y="50" text-anchor="middle" font-size="9.5" fill="' + (i === hegSel ? '#5E8C72' : '#9AAAA0') + '">' + h.y.replace(' 在位', '') + '</text>';
    svg += '</g>';
  });
  svg += '</svg>';
  tl.innerHTML = svg;
  box.appendChild(tl);
  $$('.tl-hit', tl).forEach(function (g) {
    g.addEventListener('click', function () { hegSel = +g.getAttribute('data-i'); drawHegemon(); });
  });
  var fig = document.createElement('div');
  fig.className = 'hg-fig';
  var h0 = HEG[hegSel];
  fig.innerHTML = '<div class="hg-img"><img alt="' + h0.n + '" src="' + (H4IMG[keys[hegSel]] || '') + '"></div>' +
    '<div class="hg-info"><h4>' + h0.n + '<span>' + h0.y + '</span></h4><p>' + h0.t + '</p>' +
    '<ul class="hg-f"><li>' + (h0.f || []).join('</li><li>') + '</li></ul>' +
    '<div class="hg-kw">关键词：<b>' + h0.k + '</b></div>' +
    '<div class="hg-tip">点时间轴上的名字切换霸主</div></div>';
  box.appendChild(fig);
  var f = document.querySelector('#act-b .hg-foot');
  if (f) f.innerHTML = '前 770 平王东迁 → 前 476 春秋结束 · 王室衰微，诸侯以“尊王攘夷”争当霸主　|　当前：<b style="color:#2A6A44">' + h0.k + '</b>';
}

/* ---------------- 第三幕：变法 + 都江堰 ---------------- */
var REFORM = [
  { t: '政治', en: 'CENTRAL', li: ['确立县制，由国君直接派官吏治理', '废除贵族的世袭特权', '改革户籍制度，严明法度'], eff: '权力从贵族收归国君，中央集权起步' },
  { t: '经济', en: 'LAND', li: ['废除井田制，允许土地自由买卖', '鼓励耕织，多产粮布者免除徭役', '统一度量衡'], eff: '封建土地私有制确立，秦国富起来' },
  { t: '军事', en: 'ARMY', li: ['奖励军功，按军功授爵赐田', '废除没有军功的旧贵族特权'], eff: '“有功者显荣”，军队战斗力大增' }
];
var dujMode = 'wet';
function drawReform() {
  var box = document.getElementById('reform-box');
  if (!box) return;
  box.innerHTML = '';
  REFORM.forEach(function (r) {
    var d = document.createElement('div');
    d.className = 'rf';
    d.innerHTML = '<h4>' + r.t + '<i>' + r.en + '</i></h4><ul>' +
      r.li.map(function (x) { return '<li>' + x + '</li>'; }).join('') +
      '</ul><div class="eff">' + r.eff + '</div>';
    box.appendChild(d);
  });
  if (!document.getElementById('duj-wrap')) {
    var wrap = document.createElement('div');
    wrap.id = 'duj-wrap';
    wrap.style.cssText = 'margin-top:10px;padding-top:8px;border-top:1px dashed #E2EAE4';
    box.parentNode.appendChild(wrap);
  }
  drawDujiangyan();
  if (!document.getElementById('reform-chain')) {
    var ch = document.createElement('div');
    ch.id = 'reform-chain';
    ch.className = 'chain';
    ch.style.cssText = 'margin-top:10px;padding-top:10px;border-top:1px dashed #E2EAE4';
    ch.innerHTML = '<div class="row">' +
      ['铁器牛耕', '私田增多', '井田制瓦解', '新兴地主', '各国变法'].map(function (t, i) {
        return (i ? '<u>›</u>' : '') + '<span>' + t + '</span>';
      }).join('') + '</div><p>生产力一变，旧制度就站不住了：谁先把土地和权力重新分配，谁就强。</p>';
    box.parentNode.appendChild(ch);
  }
}
function drawDujiangyan() {
  var wrap = document.getElementById('duj-wrap');
  if (!wrap) return;
  wrap.innerHTML = '';
  var wet = dujMode === 'wet';
  var host = document.createElement('div');
  host.className = 'duj';
  wrap.appendChild(host);
  host.addEventListener('click', function () { if (typeof openDuj3D === 'function') openDuj3D(); });
  host.title = '点击查看都江堰三维沙盘';
  var svgEl = S('svg', { viewBox: '0 0 760 300', width: '100%', height: '100%', preserveAspectRatio: 'xMidYMid meet', style: 'pointer-events:none' }, host);
  var defs = S('defs', {}, svgEl);
  var lg = S('linearGradient', { id: 'dujw', x1: '0', y1: '0', x2: '1', y2: '1' }, defs);
  S('stop', { offset: '0%', 'stop-color': '#A9CBD8' }, lg);
  S('stop', { offset: '100%', 'stop-color': '#7FA9BC' }, lg);
  var st = S('style', {}, defs);
  st.textContent = '@keyframes dujFlow{to{stroke-dashoffset:-120}}'
    + '.dujw{animation:dujFlow 3.6s linear infinite}'
    + '.dujw2{animation:dujFlow 2.4s linear infinite}'
    + '.duj text{font-family:inherit}'
    + '.duj .lab{font-size:12px;fill:#3E4F47}'
    + '.duj .sm{font-size:10.5px;fill:#6E8C9B}'
    + '.duj .mt{font-size:11px;fill:#7C6A4E}';

  var g0 = S('g', {}, svgEl);
  /* 山地与平原 */
  S('rect', { x: 0, y: 0, width: 760, height: 300, fill: '#F6F4EA' }, g0);
  S('path', { d: 'M0 300 L0 176 C60 170 96 150 128 132 C96 196 66 240 40 300 Z', fill: '#E5DCC2', opacity: .9 }, g0);
  S('path', { d: 'M760 0 L760 300 L610 300 C650 236 690 176 706 118 C724 74 742 34 760 0 Z', fill: '#E3DAC0' }, g0);
  S('path', { d: 'M566 196 C596 168 626 150 662 138 C690 128 716 124 742 126 L760 128 L760 300 L560 300 Z', fill: '#DCD2B4' }, g0);
  S('text', { x: 700, y: 248, class: 'mt', 'text-anchor': 'middle' }, g0).textContent = '玉垒山';
  S('path', { d: 'M556 196 C576 186 596 184 612 190 C614 206 606 220 590 226 C572 220 560 210 556 196 Z', fill: '#D6CBAA', stroke: '#B7A985' }, g0);
  S('text', { x: 586, y: 238, class: 'mt', 'text-anchor': 'middle' }, g0).textContent = '离堆';

  /* 河道（底） */
  var wIn = wet ? 22 : 26, wOut = wet ? 30 : 16;
  S('path', { d: 'M0 96 C90 96 170 104 246 128', stroke: '#8FB6C6', 'stroke-width': 34, fill: 'none', 'stroke-linecap': 'round', opacity: .55 }, g0);
  S('text', { x: 46, y: 74, class: 'sm' }, g0).textContent = '岷江来水';

  var outD = 'M254 132 C330 168 400 196 476 208 C540 218 620 218 700 214';
  var inD = 'M254 128 C330 118 396 106 466 104 C500 102 528 102 548 104';
  S('path', { d: outD, stroke: '#8FB6C6', 'stroke-width': wOut, fill: 'none', 'stroke-linecap': 'round' }, g0);
  S('path', { d: inD, stroke: '#8FB6C6', 'stroke-width': wIn, fill: 'none', 'stroke-linecap': 'round' }, g0);
  /* 流动层 */
  S('path', { d: outD, stroke: '#DCEEF5', 'stroke-width': Math.max(3, wOut - 10), fill: 'none', 'stroke-linecap': 'round', 'stroke-dasharray': '16 14', class: 'dujw2', opacity: .9 }, g0);
  S('path', { d: inD, stroke: '#DCEEF5', 'stroke-width': Math.max(3, wIn - 10), fill: 'none', 'stroke-linecap': 'round', 'stroke-dasharray': '16 14', class: 'dujw', opacity: .95 }, g0);

  /* 鱼嘴：分水堤（竹笼卵石） */
  S('path', { d: 'M240 100 C262 112 262 146 240 158 C226 146 226 112 240 100 Z', fill: '#C9B891', stroke: '#9E8B62', 'stroke-width': 1.2 }, g0);
  for (var i = 0; i < 5; i++) {
    S('circle', { cx: 240, cy: 108 + i * 10, r: 2.1, fill: '#8E7B50', opacity: .55 }, g0);
  }
  /* 飞沙堰：低堰 */
  var wy = wet ? 0 : 1;
  S('rect', { x: 452, y: wet ? 118 : 120, width: 86, height: wet ? 7 : 10, rx: 3, fill: wet ? '#D9C48C' : '#D8D0B8', stroke: '#B7A67C' }, g0);
  if (wet) {
    S('path', { d: 'M500 126 C502 148 502 168 504 190', stroke: '#A9CBD8', 'stroke-width': 7, fill: 'none', 'stroke-linecap': 'round' }, g0);
    S('path', { d: 'M496 186 l6 10 l6 -10', stroke: '#6E97A8', 'stroke-width': 1.8, fill: 'none' }, g0);
  }
  /* 宝瓶口 */
  S('path', { d: 'M548 86 L566 104 L548 122 Z', fill: '#C9BFA6', stroke: '#9C9078' }, g0);
  /* 灌区渠网 */
  var fan = ['M566 104 C620 104 660 96 700 84', 'M566 104 C620 108 662 112 706 116', 'M566 104 C616 116 650 128 686 148'];
  fan.forEach(function (d, k) {
    S('path', { d: d, stroke: '#9FC9D8', 'stroke-width': k === 0 ? 7 : 5, fill: 'none', 'stroke-linecap': 'round', opacity: .85 }, g0);
    S('path', { d: d, stroke: '#E4F2F7', 'stroke-width': 2.4, fill: 'none', 'stroke-dasharray': '10 12', class: 'dujw2', opacity: .9 }, g0);
  });
  S('text', { x: 690, y: 72, class: 'sm', 'text-anchor': 'end' }, g0).textContent = '成都平原';

  /* 标注 */
  function tag(x, y, tx, ty, txt, anchor) {
    S('path', { d: 'M' + x + ' ' + y + 'L' + tx + ' ' + ty, stroke: '#B9C6BE', 'stroke-width': 1, 'stroke-dasharray': '3 3' }, g0);
    var t = S('text', { x: tx + (anchor === 'end' ? -4 : 4), y: ty + 4, class: 'lab', 'text-anchor': anchor || 'start' }, g0);
    t.textContent = txt;
  }
  tag(240, 100, 214, 62, '鱼嘴 · 分水', 'end');
  tag(510, 154, 470, 236, wet ? '飞沙堰 · 溢流排沙' : '飞沙堰 · 不过水');
  tag(556, 92, 560, 52, '宝瓶口 · 引水入灌区');
  tag(320, 176, 330, 246, '外江 · 排洪', 'start');
  tag(360, 108, 356, 78, '内江 · 引水', 'start');

  /* 数据条 */
  var ttl = S('text', { x: 12, y: 26, style: 'font-size:13px;font-weight:700;fill:#2F5548;letter-spacing:1px' }, g0);
  ttl.textContent = '都江堰 · 渠首工程（岷江出山口）';
  var bx = 14, by = 268, bw = 330;
  S('rect', { x: bx, y: by, width: bw, height: 30, rx: 8, fill: '#FFFFFF', opacity: .82, stroke: '#E3E8DD' }, g0);
  var t1 = S('text', { x: bx + 12, y: by + 20, style: 'font-size:11.5px;fill:#2F5548;font-weight:700' }, g0);
  t1.textContent = wet ? '丰水期：外江多排洪，飞沙堰溢流' : '枯水期：内江多引水，保证灌溉';
  var t2 = S('text', { x: bx + 12, y: by - 6, style: 'font-size:10.5px;fill:#7C8B80' }, g0);
  t2.textContent = '“深淘滩，低作堰” · 鱼嘴分水、飞沙堰排沙、宝瓶口控量';
}
var SCHOOLS = [
  { g:'儒', t: '儒家', w: '孔子 · 孟子 · 荀子', k: '仁 · 礼 · 德治', d: '核心“仁”“礼”。孔子主张“为政以德”，孟子主张“仁政”“民贵君轻”，荀子主张“礼治”。' },
  { g:'道', t: '道家', w: '老子 · 庄子', k: '道 · 无为 · 自然', d: '核心“道”。主张顺应自然、“无为而治”；认为事物都有对立面，可以互相转化。' },
  { g:'墨', t: '墨家', w: '墨子', k: '兼爱 · 非攻 · 尚贤', d: '主张“兼爱”“非攻”，选贤任能，提倡节俭，反对贵族奢侈。' },
  { g:'法', t: '法家', w: '韩非', k: '法治 · 集权', d: '主张以法治国、树立君主权威，建立中央集权专制统治。' },
  { g:'兵', t: '兵家', w: '孙武 · 吴起 · 孙膑', k: '《孙子兵法》', d: '孙武著《孙子兵法》，奠定了我国古代军事理论的基础。' },
  { g:'争', t: '为什么“争鸣”', w: '稷下学宫 · 私学勃兴', k: '学在官府被打破', d: '“学在官府”被打破，各派聚众讲学、著书立说，相互辩论又取长补短。' }
];
function drawThought() {
  var host = document.getElementById('schools-box');
  if (!host) return;
  host.className = 'schools bj';
  var list = [
    ['kong', '儒家', '孔子'], ['meng', '儒家', '孟子'], ['xunzi', '儒家', '荀子'],
    ['lao', '道家', '老子'], ['zhuangzi', '道家', '庄子'], ['mo', '墨家', '墨子'],
    ['hanfei', '法家', '韩非'], ['sunwu', '兵家', '孙武'], ['sunbin', '兵家', '孙膑']
  ];
  var h = '<div class="bj-grid">';
  list.forEach(function (x) {
    h += '<div class="bj-cell" data-k="' + x[0] + '" title="' + x[1] + ' · ' + x[2] + '"><img alt="' + x[2] + '" src="' + (BJM[x[0]] || '') + '">' +
      '<span class="bj-tag">' + x[1] + ' · ' + x[2] + '</span></div>';
  });
  h += '</div>';
  host.innerHTML = h;
  host.dataset.built = '1';
  $$('.bj-cell', host).forEach(function (c) {
    c.addEventListener('click', function () { showBjZoom(c.getAttribute('data-k')); });
  });
}

function showBjZoom(k) {
  var m = document.getElementById('bj-zoom');
  if (!m) {
    m = document.createElement('div');
    m.id = 'bj-zoom';
    m.innerHTML = '<div class="pz-box"><button class="pz-x">✕</button><img alt="百家人物"></div>';
    document.body.appendChild(m);
    m.addEventListener('click', function (e) {
      if (e.target === m || e.target.classList.contains('pz-x')) m.classList.remove('on');
    });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') m.classList.remove('on'); });
  }
  m.querySelector('img').src = BJM[k] || '';
  m.classList.add('on');
}

function setAct(i) {
  i = Math.max(0, Math.min(3, i));
  $$('#p4 .act').forEach(function (a, k) { a.classList.toggle('on', k === i); });
  $$('#p4 .pill').forEach(function (b, k) { b.classList.toggle('on', k === i); });
  if (i === 0) drawPyramid();
  if (i === 1) drawHegemon();
  if (i === 2) { drawReform(); }
  if (i === 3) { drawThought(); }
}
function drawAct() {
  var idx = 0, as = $$('#p4 .act');
  for (var i = 0; i < as.length; i++) if (as[i].classList.contains('on')) idx = i;
  setAct(idx);
}
function initAct() {
  var ps = $$('#p4 .pill');
  ps.forEach(function (b, i) { b.addEventListener('click', function () { setAct(i); }); });
  function first() { drawPyramid(); drawHegemon(); drawReform(); drawThought(); }
  requestAnimationFrame(function () { requestAnimationFrame(first); });
  setTimeout(first, 90);
  window.addEventListener('resize', function () {
    if (document.getElementById('p4').classList.contains('on')) drawAct();
  });
}
