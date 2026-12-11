/* ============================================================
   H0 首页：夜览青铜鼎
   ============================================================ */
var TEX_TAOTIE = null;
function taotieTex() {
  if (TEX_TAOTIE) return TEX_TAOTIE;
  var c = document.createElement('canvas'); c.width = 1024; c.height = 256;
  var x = c.getContext('2d');
  x.fillStyle = '#2B4A3D'; x.fillRect(0, 0, 1024, 256);
  // 雷纹底
  x.strokeStyle = 'rgba(150,196,168,.34)'; x.lineWidth = 2;
  for (var gx = 0; gx < 1024; gx += 32) {
    for (var gy = 8; gy < 256; gy += 32) {
      x.beginPath();
      x.moveTo(gx + 6, gy + 24); x.lineTo(gx + 6, gy + 6); x.lineTo(gx + 24, gy + 6);
      x.lineTo(gx + 24, gy + 18); x.lineTo(gx + 13, gy + 18); x.lineTo(gx + 13, gy + 12);
      x.stroke();
    }
  }
  // 兽面（居中一组，左右镜像）
  x.strokeStyle = 'rgba(206,232,214,.86)'; x.fillStyle = 'rgba(206,232,214,.86)';
  x.lineWidth = 5; x.lineCap = 'round';
  function half(sx) {
    x.save(); x.translate(512, 128); x.scale(sx, 1);
    // 角
    x.beginPath(); x.moveTo(30, -66); x.quadraticCurveTo(88, -104, 118, -52);
    x.quadraticCurveTo(96, -70, 66, -44); x.stroke();
    // 眉
    x.beginPath(); x.moveTo(22, -34); x.quadraticCurveTo(70, -52, 104, -26); x.stroke();
    // 目
    x.beginPath(); x.ellipse(66, -6, 26, 15, -0.12, 0, PI * 2); x.stroke();
    x.beginPath(); x.ellipse(66, -6, 9, 9, 0, 0, PI * 2); x.fill();
    // 颊纹
    x.beginPath(); x.moveTo(20, 26); x.quadraticCurveTo(66, 44, 104, 16); x.stroke();
    x.beginPath(); x.moveTo(30, 52); x.quadraticCurveTo(70, 66, 100, 44); x.stroke();
    x.restore();
  }
  half(1); half(-1);
  // 鼻梁
  x.beginPath(); x.moveTo(512, -44); x.lineTo(512, 60); x.stroke();
  x.beginPath(); x.moveTo(492, 60); x.quadraticCurveTo(512, 78, 532, 60); x.stroke();
  TEX_TAOTIE = new THREE.CanvasTexture(c);
  TEX_TAOTIE.wrapS = TEX_TAOTIE.wrapT = THREE.RepeatWrapping;
  if (THREE.SRGBColorSpace) TEX_TAOTIE.colorSpace = THREE.SRGBColorSpace;
  return TEX_TAOTIE;
}

function bronzeMat(rep, tint) {
  var m = mat(TEXG.bronze, tint || 0xBFD3C6, .52, rep || [2, 2]);
  m.metalness = .28; setBump(m, .0045);
  return m;
}

/* 圆鼎（三足双耳），高约 1.45 单位 */
function buildRoundDing(opt) {
  opt = opt || {};
  var g = new THREE.Group();
  var prof = [[0.00, 0.00], [0.22, 0.03], [0.38, 0.11], [0.50, 0.23], [0.57, 0.39],
              [0.605, 0.56], [0.605, 0.74], [0.588, 0.855], [0.625, 0.875], [0.625, 0.935],
              [0.585, 0.955], [0.545, 0.94]];
  var pts = prof.map(function (p) { return new THREE.Vector2(p[0], p[1]); });
  var BM = bronzeMat([2.4, 1.2], 0xD5E4D6);
  BM.metalness = .34; BM.roughness = .46;
  var body = new THREE.Mesh(new THREE.LatheGeometry(pts, 80), BM);
  body.castShadow = body.receiveShadow = true;
  body.position.y = 0.40;
  g.add(body);

  // 纹饰带（腹部上段）
  var bandMat = new THREE.MeshStandardMaterial({
    map: taotieTex(), color: 0x7E9683, roughness: .60, metalness: .22, side: THREE.DoubleSide, transparent: true, opacity: .96
  });
  bandMat.map = bandMat.map.clone(); bandMat.map.needsUpdate = true;
  bandMat.map.wrapS = bandMat.map.wrapT = THREE.RepeatWrapping;
  bandMat.map.repeat.set(2, 1);
  var band = new THREE.Mesh(new THREE.CylinderGeometry(0.608, 0.614, 0.30, 80, 1, true), bandMat);
  band.position.y = 1.13; band.rotation.y = PI * 0.75; band.castShadow = true;
  g.add(band);
  // 带上下弦线
  [1.28, 0.98].forEach(function (yy, i) {
    var ring = new THREE.Mesh(new THREE.TorusGeometry(0.612, 0.008, 8, 80), bronzeMat([1, 1], 0xE6F0E6));
    ring.rotation.x = PI / 2; ring.position.y = yy; g.add(ring);
  });

  // 口沿
  var lip = new THREE.Mesh(new THREE.TorusGeometry(0.605, 0.012, 8, 80), bronzeMat([1, 1], 0xE9F2E8));
  lip.rotation.x = PI / 2; lip.position.y = 1.335; g.add(lip);

  // 三足（柱足）
  for (var i = 0; i < 3; i++) {
    var a = PI / 2 + i * PI * 2 / 3;
    var leg = new THREE.Mesh(new THREE.CylinderGeometry(0.062, 0.082, 0.56, 18), bronzeMat([1, 1], 0xCFE0D0));
    leg.position.set(Math.cos(a) * 0.33, 0.28, Math.sin(a) * 0.33);
    leg.castShadow = leg.receiveShadow = true;
    g.add(leg);
    var foot = new THREE.Mesh(new THREE.CylinderGeometry(0.052, 0.052, 0.035, 18), bronzeMat([1, 1], 0xC6D9C8));
    foot.position.set(Math.cos(a) * 0.33, 0.017, Math.sin(a) * 0.33);
    foot.castShadow = true; g.add(foot);
  }

  // 双耳（立在口沿上）
  [-1, 1].forEach(function (sx) {
    var ear = new THREE.Mesh(new THREE.TorusGeometry(0.088, 0.042, 14, 30, PI), bronzeMat([1, 1], 0xDDEBDE));
    ear.position.set(sx * 0.40, 1.335, 0);
    ear.castShadow = true;
    g.add(ear);
  });
  aoDisc(g, 0.78, 0.78, 0.004, .5);
  return g;
}

var HERO = null;
function initHero() {
  if (HERO) { HERO.st.resize(); return; }
  var cv = $('#hero-canvas');
  var st = Stage(cv, { fov: 32, shadowSize: 3.2 });
  // 夜场：深青底 + 一束暖光
  var c = document.createElement('canvas'); c.width = 4; c.height = 256;
  var x = c.getContext('2d'), gr = x.createLinearGradient(0, 0, 0, 256);
  gr.addColorStop(0, '#0E1D17'); gr.addColorStop(.62, '#173026'); gr.addColorStop(1, '#22412F');
  x.fillStyle = gr; x.fillRect(0, 0, 4, 256);
  var bg = new THREE.CanvasTexture(c);
  if (THREE.SRGBColorSpace) bg.colorSpace = THREE.SRGBColorSpace;
  st.scene.background = bg;
  st.scene.fog = new THREE.Fog(new THREE.Color('#12241C'), 8, 26);
  st.hemi.intensity = .55; st.hemi.color.setHex(0xA8C6D6); st.hemi.groundColor.setHex(0x1A2A22);
  st.sun.intensity = 2.1; st.sun.color.setHex(0xFFD9A0); st.sun.position.set(3.2, 4.6, 2.4);
  st.fill.intensity = .18;
  var spot = new THREE.PointLight(0xFFD3A0, 16, 14, 2);
  spot.position.set(-2.4, 2.4, 2.8); st.scene.add(spot);
  var rimL = new THREE.PointLight(0x9FD8C0, 8, 12, 2);
  rimL.position.set(2.6, 1.2, -2.4); st.scene.add(rimL);
  st.groundMat.opacity = .34;

  var ding = buildRoundDing();
  ding.scale.setScalar(0.92);
  st.pivot.add(ding);
  st.targetY = 0.86; st.dist = 4.5; st.yaw = -0.62; st.pitch = 0.30;
  st.minDist = 2.6; st.maxDist = 8;
  HERO = { st: st, ding: ding, t: 0 };
  reg(0, st);
  st.render();
}

/* ============================================================
   H1 时空定位
   ============================================================ */
var MAPB = [101.6, 30.05, 122.9, 40.20];
var ERA = ['#2F5548', '#4E7C6A', '#B58A4C', '#C8752B', '#A9452F'];
var STATIONS = [
  { name: '夏 · 二里头', year: '约前 2070 — 前 1600', era: 0, note: '禹建立夏王朝，启继位后世袭制代替禅让制。二里头遗址有宫殿建筑群、青铜铸造作坊与绿松石作坊，是夏王朝后期的都城遗址。' },
  { name: '商 · 殷', year: '约前 1600 — 前 1046', era: 1, note: '汤灭夏建商；盘庚迁殷（约前 1300 年）。殷墟出土甲骨文、青铜礼器与妇好墓，是商朝后期的都城。' },
  { name: '西周 · 镐京', year: '前 1046 — 前 771', era: 2, note: '周武王牧野之战灭商，建西周，都镐京。实行分封制、宗法制与礼乐制度，形成“封建亲戚，以藩屏周”的格局。' },
  { name: '春秋 · 洛邑', year: '前 770 — 前 476', era: 3, note: '前 771 年犬戎破镐京，西周灭亡；前 770 年周平王东迁洛邑。王室衰微，诸侯争霸，“尊王攘夷”。' },
  { name: '战国 · 七雄', year: '前 475 — 前 221', era: 4, note: '三家分晋、田氏代齐，形成齐楚秦燕赵魏韩七雄。各国变法，商鞅变法使秦国最强；都江堰建成。' },
  { name: '秦 · 统一', year: '前 221', era: 4, note: '秦王嬴政灭六国，建立中国历史上第一个统一多民族封建国家，推行郡县制。' }
];
var SITES = [
  { label: '二里头', at: [112.69, 34.69], era: 0, from: 0, dx: 14, dy: 54, anchor: 'start', nx: 10, ny: 12 },
  { label: '殷墟', at: [114.32, 36.13], era: 1, from: 1, dx: -20, dy: -22, anchor: 'end' },
  { label: '镐京', at: [108.78, 34.22], era: 2, from: 2, dx: -22, dy: -4, anchor: 'end' },
  { label: '洛邑', at: [112.45, 34.62], era: 3, from: 3, dx: -18, dy: -28, anchor: 'end', nx: -10, ny: -10, rep: 3 },
  { label: '临淄', at: [118.30, 36.83], era: 3, from: 3, dx: 14, dy: 26, anchor: 'start' },
  { label: '郢', at: [112.19, 30.35], era: 3, from: 3, dx: -16, dy: 24, anchor: 'end' },
  { label: '邯郸', at: [114.49, 36.62], era: 3, from: 3, dx: 22, dy: -2, anchor: 'start' },
  { label: '大梁', at: [114.31, 34.80], era: 3, from: 3, dx: 18, dy: 46, anchor: 'start' },
  { label: '新郑', at: [113.72, 34.38], era: 3, from: 3, dx: -16, dy: 34, anchor: 'end' },
  { label: '蓟', at: [116.40, 39.90], era: 3, from: 3, dx: 14, dy: 6, anchor: 'start' },
  { label: '咸阳', at: [108.71, 34.33], era: 4, from: 4, dx: -24, dy: 44, anchor: 'end', rep: 4 }
];
var state = { cur: 0 };

function buildAxis() {
  var ol = $('#axis');
  ol.innerHTML = '';
  STATIONS.forEach(function (s, i) {
    var li = document.createElement('li');
    li.className = (i <= state.cur ? 'on' : '') + (i === state.cur ? ' cur' : '');
    var dot = document.createElement('span');
    dot.className = 'dot'; dot.style.background = ERA[s.era];
    var y = document.createElement('span'); y.className = 'y'; y.textContent = s.year;
    var n = document.createElement('span'); n.className = 'n'; n.textContent = s.name;
    li.appendChild(y); li.appendChild(dot); li.appendChild(n);
    li.addEventListener('click', function () { setStation(i); });
    ol.appendChild(li);
  });
}
function setStation(i) {
  state.cur = Math.max(0, Math.min(STATIONS.length - 1, i));
  buildAxis();
  drawMap();
  var s = STATIONS[state.cur];
  $('#sc-name').textContent = s.name;
  $('#sc-year').textContent = s.year;
  $('#sc-note').textContent = s.note;
}
function drawMap() {
  var card = $('#map-svg').parentElement, w = card.clientWidth, h = card.clientHeight;
  if (!w || !h) return;
  var S = $('#map-svg');
  S.setAttribute('viewBox', '0 0 ' + w + ' ' + h);
  S.innerHTML = '';

  var padL = 34, padR = 26, padT = 52, padB = 96;
  var mw = w - padL - padR, mh = h - padT - padB;
  var b = MAPB, kx = Math.cos((b[1] + b[3]) / 2 * PI / 180);
  var sc = Math.min(mw / ((b[2] - b[0]) * kx), mh / (b[3] - b[1]));
  var ox = padL + (mw - (b[2] - b[0]) * kx * sc) / 2;
  var oy = padT + (mh - (b[3] - b[1]) * sc) / 2;
  function X(lon) { return ox + (lon - b[0]) * kx * sc; }
  function Y(lat) { return oy + (b[3] - lat) * sc; }

  var B = (window.GEO_BASEMAPS || {})['china'];
  var gLand = svg('g', {}, S);
  if (B) {
    var fb = B.bounds;
    var img = svg('image', {
      x: X(fb[0]), y: Y(fb[3]),
      width: (fb[2] - fb[0]) * kx * sc, height: (fb[3] - fb[1]) * sc,
      preserveAspectRatio: 'none'
    }, gLand);
    img.setAttribute('href', B.image);
    img.setAttributeNS('http://www.w3.org/1999/xlink', 'xlink:href', B.image);
    svg('rect', { x: 0, y: 0, width: w, height: h, fill: '#F8FAF5', opacity: .48 }, gLand);
    var dp = B.coast.map(function (ring) {
      var d = '';
      for (var i = 0; i < ring.length; i++) d += (i ? 'L' : 'M') + X(ring[i][0]).toFixed(1) + ',' + Y(ring[i][1]).toFixed(1);
      return d;
    }).join(' ');
    svg('path', { d: dp, fill: 'none', stroke: '#7FA6AC', 'stroke-width': 1.15, opacity: .85, 'stroke-linejoin': 'round' }, gLand);
    var dl = B.lakes.map(function (ring) {
      var d = '';
      for (var i = 0; i < ring.length; i++) d += (i ? 'L' : 'M') + X(ring[i][0]).toFixed(1) + ',' + Y(ring[i][1]).toFixed(1);
      return d + 'Z';
    }).join(' ');
    svg('path', { d: dl, fill: '#CFE2EA', opacity: .55, stroke: '#9FC3D0', 'stroke-width': .8 }, gLand);
    if (B.rivers) {
      var rv = '';
      B.rivers.forEach(function (r) {
        if (!r.pts || r.pts.length < 2) return;
        for (var i = 0; i < r.pts.length; i++) rv += (i ? 'L' : 'M') + X(r.pts[i][0]).toFixed(1) + ',' + Y(r.pts[i][1]).toFixed(1);
      });
      svg('path', { d: rv, fill: 'none', stroke: '#8FB6C6', 'stroke-width': 1.5, opacity: .9, 'stroke-linejoin': 'round' }, gLand);
    }
    [['黄河', 107.4, 37.6], ['长江', 111.8, 29.4]].forEach(function (p) {
      var t = svg('text', { x: X(p[1]), y: Y(p[2]), fill: '#5E8CA0', 'font-size': 12.5, 'font-style': 'italic', 'text-anchor': 'middle' }, gLand);
      t.textContent = p[0];
    });
  }

  var gSites = svg('g', {}, S);
  var REPMAP = {
    0: ['二里头'], 1: ['殷墟'], 2: ['镐京'], 3: ['洛邑'],
    4: ['咸阳', '临淄', '郢', '邯郸', '大梁', '蓟', '新郑'], 5: ['咸阳']
  };
  var repList = REPMAP[state.cur] || [];
  var repMain = (state.cur === 4) ? '咸阳' : repList[0];
  SITES.forEach(function (s) {
    var px = X(s.at[0]) + (s.nx || 0), py = Y(s.at[1]) + (s.ny || 0);
    var here = repList.indexOf(s.label) >= 0;
    var isMain = (s.label === repMain);
    var seen = state.cur >= s.from;
    var g = svg('g', { opacity: here ? 1 : (seen ? 0.3 : 0.09) }, gSites);
    if (isMain && (s.dx || s.dy)) {
      var ex = px + s.dx - (s.anchor === 'start' ? 6 : -6), ey = py + s.dy;
      svg('line', { x1: px, y1: py, x2: ex, y2: ey, stroke: '#8AA396', 'stroke-width': 1.4 }, g);
    }
    if (isMain) {
      var halo = svg('circle', { cx: px, cy: py, r: 16, fill: ERA[s.era], opacity: .10 }, g);
      svg('animate', { attributeName: 'r', values: '13;19;13', dur: '2.4s', repeatCount: 'indefinite' }, halo);
    }
    svg('circle', { cx: px, cy: py, r: isMain ? 6.5 : (here ? 5.4 : 4.2), fill: ERA[s.era], stroke: '#fff', 'stroke-width': isMain ? 2.6 : (here ? 2.0 : 1.5) }, g);
    if (!seen && !here) return;
    if (s.label === '镐京' && state.cur >= 3) return;
    var label = svg('text', {
      x: px + s.dx, y: py + s.dy + 4.5,
      'text-anchor': s.anchor, fill: here ? '#16301F' : '#8A968D',
      'font-size': isMain ? 14.5 : (here ? 12.6 : 11), 'font-weight': here ? 700 : 500,
      stroke: '#F7FAF4', 'stroke-width': 2.8, 'paint-order': 'stroke', 'stroke-linejoin': 'round'
    }, g);
    label.textContent = s.label;
  });
  
}

function initH1() {
  if (!buildAxis.done) { buildAxis.done = 1; }
  setStation(state.cur);
  setTimeout(drawMap, 30);
}

/* ============================================================
   H3 器物馆：五件器物（按实物比例，单位约等于米）
   ============================================================ */

/* ---------- 环境贴图：给青铜一点“展柜反光” ---------- */
var ENVTEX = null;
function envMap(renderer) {
  if (ENVTEX) return ENVTEX;
  var c = document.createElement('canvas'); c.width = 1024; c.height = 512;
  var x = c.getContext('2d');
  var g = x.createLinearGradient(0, 0, 0, 512);
  g.addColorStop(0, '#FFFBF0'); g.addColorStop(.44, '#F4EEDF'); g.addColorStop(.62, '#E4DBC8'); g.addColorStop(1, '#B2A894');
  x.fillStyle = g; x.fillRect(0, 0, 1024, 512);
  var rg = x.createRadialGradient(300, 110, 12, 300, 110, 260);
  rg.addColorStop(0, 'rgba(255,252,240,1)'); rg.addColorStop(1, 'rgba(255,252,240,0)');
  x.fillStyle = rg; x.fillRect(0, 0, 1024, 512);
  var rg2 = x.createRadialGradient(760, 200, 10, 760, 200, 200);
  rg2.addColorStop(0, 'rgba(255,246,226,.8)'); rg2.addColorStop(1, 'rgba(255,246,226,0)');
  x.fillStyle = rg2; x.fillRect(0, 0, 1024, 512);
  var t = new THREE.CanvasTexture(c);
  t.mapping = THREE.EquirectangularReflectionMapping;
  if (THREE.SRGBColorSpace) t.colorSpace = THREE.SRGBColorSpace;
  try {
    var pm = new THREE.PMREMGenerator(renderer); pm.compileEquirectangularShader();
    ENVTEX = pm.fromEquirectangular(t).texture; pm.dispose(); t.dispose();
  } catch (e) { ENVTEX = t; }
  return ENVTEX;
}

/* ---------- 青铜材质（走真实铜锈照片，金属度压低避免发黑） ---------- */
function artBronze(tint, rep, rough) {
  var m = new THREE.MeshStandardMaterial({
    color: tint == null ? 0xE7DFC8 : tint,
    roughness: rough == null ? .46 : rough, metalness: .24, envMapIntensity: .9
  });
  if (TEXG.bronze) {
    var t = TEXG.bronze.clone(); t.needsUpdate = true;
    t.wrapS = t.wrapT = THREE.RepeatWrapping;
    t.repeat.set(rep || 1.6, rep || 1.6);
    m.map = t; m.bumpMap = t; m.bumpScale = .0035;
  }
  return m;
}

/* ---------- 饕餮纹笔画（可缩放复用） ---------- */
function taotieGlyph(x, cx, cy, sc, col, lw) {
  x.save(); x.translate(cx, cy); x.scale(sc, sc);
  x.strokeStyle = col; x.fillStyle = col; x.lineWidth = lw; x.lineCap = 'round';
  function half(sx) {
    x.save(); x.scale(sx, 1);
    x.beginPath(); x.moveTo(30, -66); x.quadraticCurveTo(88, -104, 118, -52);
    x.quadraticCurveTo(96, -70, 66, -44); x.stroke();
    x.beginPath(); x.moveTo(22, -34); x.quadraticCurveTo(70, -52, 104, -26); x.stroke();
    x.beginPath(); x.ellipse(66, -6, 26, 15, -0.12, 0, PI * 2); x.stroke();
    x.beginPath(); x.ellipse(66, -6, 9, 9, 0, 0, PI * 2); x.fill();
    x.beginPath(); x.moveTo(20, 26); x.quadraticCurveTo(66, 44, 104, 16); x.stroke();
    x.beginPath(); x.moveTo(30, 52); x.quadraticCurveTo(70, 66, 100, 44); x.stroke();
    x.restore();
  }
  half(1); half(-1);
  x.beginPath(); x.moveTo(0, -44); x.lineTo(0, 60); x.stroke();
  x.beginPath(); x.moveTo(-20, 60); x.quadraticCurveTo(0, 78, 20, 60); x.stroke();
  x.restore();
}

/* ---------- 鼎腹面：铜锈底 + 饕餮纹带 ---------- */
var TEX_DINGFACE = null;
function dingFaceTex() {
  if (TEX_DINGFACE) return TEX_DINGFACE;
  var c = document.createElement('canvas'); c.width = 1024; c.height = 560;
  var x = c.getContext('2d');
  var img = TEXG.bronze && TEXG.bronze.image;
  if (img && img.width) x.drawImage(img, 0, 0, 1024, 560);
  else { x.fillStyle = '#55664E'; x.fillRect(0, 0, 1024, 560); }
  x.fillStyle = 'rgba(96,110,74,.26)'; x.fillRect(0, 0, 1024, 560);
  // 云雷纹上下边框
  x.strokeStyle = 'rgba(228,214,178,.5)'; x.lineWidth = 2;
  [26, 534].forEach(function (yy) {
    for (var gx = 18; gx < 1024; gx += 26) {
      x.beginPath();
      x.moveTo(gx, yy + 9); x.lineTo(gx, yy - 8); x.lineTo(gx + 16, yy - 8);
      x.lineTo(gx + 16, yy + 2); x.lineTo(gx + 8, yy + 2); x.lineTo(gx + 8, yy - 3);
      x.stroke();
    }
  });
  taotieGlyph(x, 300, 300, .92, 'rgba(232,220,186,.62)', 5);
  taotieGlyph(x, 724, 300, .92, 'rgba(232,220,186,.62)', 5);
  TEX_DINGFACE = new THREE.CanvasTexture(c);
  if (THREE.SRGBColorSpace) TEX_DINGFACE.colorSpace = THREE.SRGBColorSpace;
  TEX_DINGFACE.anisotropy = 4;
  return TEX_DINGFACE;
}

/* ---------- 甲骨刻辞贴图 ---------- */
var TEX_ORACLE = null;
function oracleTex() {
  if (TEX_ORACLE) return TEX_ORACLE;
  var c = document.createElement('canvas'); c.width = 1024; c.height = 768;
  var x = c.getContext('2d');
  var g = x.createLinearGradient(0, 0, 0, 768);
  g.addColorStop(0, '#EEE9DA'); g.addColorStop(.55, '#E3DCC9'); g.addColorStop(1, '#D2CAB4');
  x.fillStyle = g; x.fillRect(0, 0, 1024, 768);
  for (var i = 0; i < 220; i++) {
    x.strokeStyle = 'rgba(150,126,88,' + (0.03 + Math.random() * 0.06) + ')';
    x.lineWidth = 1 + Math.random() * 1.4;
    var y0 = Math.random() * 768;
    x.beginPath(); x.moveTo(0, y0);
    x.bezierCurveTo(340, y0 + 14, 700, y0 - 12, 1024, y0 + 5); x.stroke();
  }
  for (var k = 0; k < 460; k++) {
    x.fillStyle = 'rgba(118,92,56,' + (0.04 + Math.random() * 0.09) + ')';
    x.beginPath();
    x.ellipse(Math.random() * 1024, Math.random() * 768, 1 + Math.random() * 5, 1 + Math.random() * 3, 0, 0, PI * 2);
    x.fill();
  }
  // 兆枝
  x.strokeStyle = 'rgba(96,74,48,.38)'; x.lineWidth = 1.5;
  for (var c1 = 0; c1 < 22; c1++) {
    var sx = 60 + Math.random() * 880, sy = 60 + Math.random() * 620;
    x.beginPath(); x.moveTo(sx, sy); x.lineTo(sx + 24, sy + 30); x.lineTo(sx + 48, sy + 26);
    x.moveTo(sx + 24, sy + 30); x.lineTo(sx + 22, sy + 56);
    x.stroke();
    x.beginPath(); x.arc(sx + 22, sy + 27, 5, 0, PI * 2); x.stroke();
  }
  // 刻辞：竖列，自右向左
  x.strokeStyle = 'rgba(48,36,24,.92)'; x.fillStyle = 'rgba(48,36,24,.92)';
  x.lineCap = 'round'; x.lineJoin = 'round';
  function glyph(cx, cy, s) {
    x.lineWidth = 2.8;
    function ln(a, b, c, d) { x.beginPath(); x.moveTo(a, b); x.lineTo(c, d); x.stroke(); }
    // 主干
    var top = cy - s * .48, bot = cy + s * .46;
    ln(cx + (Math.random() * 6 - 3), top, cx + (Math.random() * 6 - 3), bot);
    // 横画
    var n = 1 + Math.floor(Math.random() * 3);
    for (var i = 0; i < n; i++) {
      var yy = top + s * (0.22 + i * 0.26);
      var w = (0.22 + Math.random() * 0.3) * s;
      ln(cx - w, yy, cx + w, yy + (Math.random() * 3 - 1.5));
    }
    // 有时加一撇或一点
    if (Math.random() < .5) ln(cx, bot, cx - s * .3, bot - s * .18);
    if (Math.random() < .35) ln(cx, top, cx + s * .28, top + s * .16);
  }
  for (var cc = 0; cc < 7; cc++) {
    var cxBase = 150 + cc * 122;
    for (var rr = 0; rr < 6; rr++) {
      glyph(cxBase + (Math.random() * 8 - 4), 100 + rr * 108 + (Math.random() * 10 - 5), 27);
    }
  }
  TEX_ORACLE = new THREE.CanvasTexture(c);
  if (THREE.SRGBColorSpace) TEX_ORACLE.colorSpace = THREE.SRGBColorSpace;
  TEX_ORACLE.anisotropy = 4;
  return TEX_ORACLE;
}

/* ---------- 平面 UV 修正（ExtrudeGeometry 默认按世界坐标取 UV） ---------- */
function planarUV(geo) {
  geo.computeBoundingBox();
  var bb = geo.boundingBox, w = bb.max.x - bb.min.x, h = bb.max.y - bb.min.y;
  var pos = geo.attributes.position, uv = geo.attributes.uv;
  for (var i = 0; i < pos.count; i++) {
    uv.setXY(i, (pos.getX(i) - bb.min.x) / w, (pos.getY(i) - bb.min.y) / h);
  }
  uv.needsUpdate = true;
  return geo;
}

/* ---- 司母戊鼎（方鼎，四柱足，立耳，四角扉棱） ---- */
function buildHoumuwu() {
  var g = new THREE.Group();
  var W = 1.08, D = 0.78, H = 0.56, LEG = 0.46;       // 口长 110、口宽 79、腹深约 49、足高约 46（cm）
  var BM = artBronze(0xDED6BE, 2.2, .44);
  var plainMat = artBronze(0xE4DCC4, 1.8, .44);
  var faceMat = new THREE.MeshStandardMaterial({
    map: dingFaceTex(), color: 0xE9E2CC, roughness: .44, metalness: .24, envMapIntensity: .9
  });
  var mats = [faceMat, faceMat, plainMat, plainMat, faceMat, faceMat];
  var body = new THREE.Mesh(new THREE.BoxGeometry(W, H, D), mats);
  body.position.y = LEG + H / 2;
  body.castShadow = body.receiveShadow = true;
  g.add(body);
  // 折沿
  [[W + 0.09, 0.045, 0.055, 0, D / 2 - 0.005], [W + 0.09, 0.045, 0.055, 0, -D / 2 + 0.005],
   [0.055, 0.045, D + 0.09, W / 2 - 0.005, 0], [0.055, 0.045, D + 0.09, -W / 2 + 0.005, 0]]
    .forEach(function (r) {
      var m = new THREE.Mesh(new THREE.BoxGeometry(r[0], r[1], r[2]), plainMat);
      m.position.set(r[3], LEG + H + 0.005, r[4]); m.castShadow = true; g.add(m);
    });
  // 立耳（两个短边各一，厚矩形环）
  [-1, 1].forEach(function (sx) {
    var bx = sx * (W / 2 - 0.02);
    [-0.25, 0.25].forEach(function (z) {
      var post = new THREE.Mesh(new THREE.BoxGeometry(0.13, 0.24, 0.16), plainMat);
      post.position.set(bx, LEG + H + 0.14, z); post.castShadow = true; g.add(post);
    });
    var bar = new THREE.Mesh(new THREE.BoxGeometry(0.13, 0.11, 0.70), plainMat);
    bar.position.set(bx, LEG + H + 0.25, 0); bar.castShadow = true; g.add(bar);
  });
  // 四角扉棱
  [[-1, -1], [-1, 1], [1, -1], [1, 1]].forEach(function (p) {
    var fin = new THREE.Mesh(new THREE.BoxGeometry(0.06, H * 0.92, 0.06), plainMat);
    fin.position.set(p[0] * (W / 2 - 0.02), LEG + H / 2, p[1] * (D / 2 - 0.02));
    fin.castShadow = true; g.add(fin);
  });
  // 四柱足
  [[-1, -1], [-1, 1], [1, -1], [1, 1]].forEach(function (p) {
    var leg = new THREE.Mesh(new THREE.CylinderGeometry(0.088, 0.104, LEG, 20), BM);
    leg.position.set(p[0] * (W / 2 - 0.14), LEG / 2, p[1] * (D / 2 - 0.13));
    leg.castShadow = leg.receiveShadow = true; g.add(leg);
  });
  aoDisc(g, 0.85, 0.68, 0.004, .5);
  return g;
}

/* ---- 四羊方尊 ---- */
function buildSizun() {
  var g = new THREE.Group();
  var BM = artBronze(0xD9D2B8, 2.4, .42);
  BM.metalness = .3;
  // 圈足
  var foot = new THREE.Mesh(new THREE.CylinderGeometry(0.335, 0.375, 0.17, 4), BM);
  foot.rotation.y = PI / 4; foot.position.y = 0.085; foot.castShadow = true; g.add(foot);
  // 腹部
  var belly = new THREE.Mesh(new THREE.CylinderGeometry(0.44, 0.34, 0.33, 4), BM);
  belly.rotation.y = PI / 4; belly.position.y = 0.34; belly.castShadow = belly.receiveShadow = true; g.add(belly);
  // 肩
  var shoulder = new THREE.Mesh(new THREE.CylinderGeometry(0.505, 0.44, 0.16, 4), BM);
  shoulder.rotation.y = PI / 4; shoulder.position.y = 0.58; shoulder.castShadow = true; g.add(shoulder);
  // 侈口
  var mouth = new THREE.Mesh(new THREE.CylinderGeometry(0.565, 0.515, 0.34, 4), BM);
  mouth.rotation.y = PI / 4; mouth.position.y = 0.83; mouth.castShadow = true; g.add(mouth);
  // 口沿
  var lip = new THREE.Mesh(new THREE.TorusGeometry(0.535, 0.018, 8, 4), BM);
  lip.rotation.x = PI / 2; lip.rotation.z = PI / 4; lip.position.y = 1.015; g.add(lip);
  // 四角扉棱（只做口沿一段，避免悬空）
  for (var i = 0; i < 4; i++) {
    var a = PI / 4 + i * PI / 2;
    var fl = new THREE.Mesh(new THREE.BoxGeometry(0.028, 0.34, 0.10), BM);
    fl.position.set(Math.cos(a) * 0.525, 0.84, Math.sin(a) * 0.525);
    fl.rotation.y = -a; fl.castShadow = true; g.add(fl);
  }
  // 肩部云雷纹带
  var bandTex = taotieTex().clone(); bandTex.needsUpdate = true;
  bandTex.wrapS = bandTex.wrapT = THREE.RepeatWrapping; bandTex.repeat.set(4, 1);
  var bandMat = new THREE.MeshStandardMaterial({ map: bandTex, color: 0xD8D2B8, roughness: .5, metalness: .28, side: THREE.DoubleSide });
  var band = new THREE.Mesh(new THREE.CylinderGeometry(0.512, 0.492, 0.15, 4, 1, true), bandMat);
  band.rotation.y = PI / 4; band.position.y = 0.585; g.add(band);
  // 四羊首（肩部四角）
  for (var j = 0; j < 4; j++) {
    var ang = PI / 4 + j * PI / 2;
    var ram = new THREE.Group();
    ram.position.set(Math.cos(ang) * 0.485, 0.615, Math.sin(ang) * 0.485);
    ram.rotation.y = -ang + PI / 2;
    var head = new THREE.Mesh(new THREE.SphereGeometry(0.115, 20, 16), BM);
    head.scale.set(0.95, 1.0, 1.25); head.position.z = 0.05; head.castShadow = true; ram.add(head);
    var snout = new THREE.Mesh(new THREE.BoxGeometry(0.075, 0.07, 0.09), BM);
    snout.position.set(0, -0.035, 0.15); snout.castShadow = true; ram.add(snout);
    [-1, 1].forEach(function (sx) {
      var eye = new THREE.Mesh(new THREE.SphereGeometry(0.022, 10, 8),
        new THREE.MeshStandardMaterial({ color: 0x2A3A32, roughness: .55 }));
      eye.position.set(sx * 0.05, 0.03, 0.13); ram.add(eye);
      var horn = new THREE.Mesh(new THREE.TorusGeometry(0.072, 0.026, 8, 20, PI * 1.35), BM);
      horn.position.set(sx * 0.105, 0.045, 0.02);
      horn.rotation.set(0, PI / 2, sx > 0 ? -0.5 : PI + 0.5);
      horn.scale.set(1, 1, 0.9);
      horn.castShadow = true; ram.add(horn);
      var ear = new THREE.Mesh(new THREE.BoxGeometry(0.06, 0.018, 0.045), BM);
      ear.position.set(sx * 0.115, -0.005, 0.01); ear.rotation.z = sx * 0.55; ram.add(ear);
    });
    g.add(ram);
  }
  // 肩部四龙首
  for (var k = 0; k < 4; k++) {
    var b = PI / 2 + k * PI / 2;
    var dr = new THREE.Mesh(new THREE.SphereGeometry(0.05, 12, 10), BM);
    dr.scale.set(1, 0.8, 1.2);
    dr.position.set(Math.cos(b) * 0.505, 0.60, Math.sin(b) * 0.505);
    dr.castShadow = true; g.add(dr);
  }
  aoDisc(g, 0.52, 0.52, 0.004, .48);
  return g;
}

/* ---- 利簋（圆腹 · 双耳 · 方座） ---- */
function buildLigui() {
  var g = new THREE.Group();
  var BM = artBronze(0xDCD5BD, 2.2, .44);
  // 方座
  var base = new THREE.Mesh(new THREE.BoxGeometry(0.62, 0.26, 0.62), BM);
  base.position.y = 0.13; base.castShadow = base.receiveShadow = true; g.add(base);
  // 圈足
  var ring = new THREE.Mesh(new THREE.CylinderGeometry(0.25, 0.29, 0.09, 40), BM);
  ring.position.y = 0.305; ring.castShadow = true; g.add(ring);
  // 圆腹
  var pts = [[0.00, 0.00], [0.21, 0.01], [0.31, 0.06], [0.37, 0.16], [0.39, 0.27],
             [0.365, 0.38], [0.39, 0.42], [0.385, 0.45], [0.35, 0.45]];
  var prof = pts.map(function (p) { return new THREE.Vector2(p[0], p[1]); });
  var belly = new THREE.Mesh(new THREE.LatheGeometry(prof, 64), BM);
  belly.position.y = 0.35; belly.castShadow = belly.receiveShadow = true; g.add(belly);
  // 双耳
  [-1, 1].forEach(function (sx) {
    var ear = new THREE.Mesh(new THREE.TorusGeometry(0.098, 0.026, 10, 28), BM);
    ear.position.set(sx * 0.375, 0.65, 0);
    ear.rotation.set(0, 0, 0);
    ear.castShadow = true; g.add(ear);
  });
  // 口沿
  var lip = new THREE.Mesh(new THREE.TorusGeometry(0.373, 0.012, 8, 64), BM);
  lip.rotation.x = PI / 2; lip.position.y = 0.80; g.add(lip);
  // 方座纹饰（前后两面）
  var ftex = taotieTex().clone(); ftex.needsUpdate = true;
  ftex.wrapS = ftex.wrapT = THREE.RepeatWrapping; ftex.repeat.set(1, 1);
  var fm = new THREE.MeshStandardMaterial({ map: ftex, color: 0xD8D2B8, roughness: .5, metalness: .28 });
  [[0.315], [-0.315]].forEach(function (p) {
    var pl = new THREE.Mesh(new THREE.PlaneGeometry(0.54, 0.21), fm);
    pl.position.set(0, 0.13, p[0]); pl.rotation.y = p[0] > 0 ? 0 : PI; g.add(pl);
  });
  aoDisc(g, 0.52, 0.52, 0.004, .48);
  return g;
}

/* ---- 龟甲刻辞 ---- */
function buildOracleBone() {
  var g = new THREE.Group();
  var sh = new THREE.Shape();
  // 龟腹甲：横宽、下端有缺刻
  sh.moveTo(0, 0.36);
  sh.bezierCurveTo(0.26, 0.365, 0.44, 0.30, 0.46, 0.12);
  sh.bezierCurveTo(0.475, -0.06, 0.40, -0.24, 0.20, -0.33);
  sh.lineTo(0.10, -0.285); sh.lineTo(0.055, -0.36); sh.lineTo(0, -0.33);
  sh.lineTo(-0.055, -0.36); sh.lineTo(-0.10, -0.285);
  sh.lineTo(-0.20, -0.33);
  sh.bezierCurveTo(-0.40, -0.24, -0.475, -0.06, -0.46, 0.12);
  sh.bezierCurveTo(-0.44, 0.30, -0.26, 0.365, 0, 0.36);
  var geo = new THREE.ExtrudeGeometry(sh, { depth: 0.055, bevelEnabled: true, bevelThickness: 0.018, bevelSize: 0.018, bevelSegments: 2, curveSegments: 40 });
  planarUV(geo);
  var m = new THREE.MeshStandardMaterial({ map: oracleTex(), color: 0xFFFFFF, roughness: .88, metalness: .02 });
  m.bumpMap = m.map; m.bumpScale = .003;
  var bone = new THREE.Mesh(geo, m);
  bone.position.z = -0.03;
  bone.castShadow = bone.receiveShadow = true;
  g.add(bone);
  return g;
}

/* ---- 三星堆青铜面具 ---- */
function buildMask() {
  var g = new THREE.Group();
  var BM = artBronze(0xD6D0BA, 2.0, .48);
  var sh = new THREE.Shape();
  // 宽脸、尖下颌
  sh.moveTo(-0.42, 0.30);
  sh.quadraticCurveTo(-0.30, 0.45, 0, 0.46);
  sh.quadraticCurveTo(0.30, 0.45, 0.42, 0.30);
  sh.quadraticCurveTo(0.46, 0.06, 0.30, -0.18);
  sh.quadraticCurveTo(0.16, -0.40, 0, -0.46);
  sh.quadraticCurveTo(-0.16, -0.40, -0.30, -0.18);
  sh.quadraticCurveTo(-0.46, 0.06, -0.42, 0.30);
  var geo = new THREE.ExtrudeGeometry(sh, { depth: 0.12, bevelEnabled: true, bevelThickness: 0.03, bevelSize: 0.025, bevelSegments: 2, curveSegments: 28 });
  var face = new THREE.Mesh(geo, BM);
  face.castShadow = face.receiveShadow = true;
  g.add(face);
  // 凸目（柱状，外圈一道弦纹）
  [-1, 1].forEach(function (sx) {
    var eye = new THREE.Mesh(new THREE.CylinderGeometry(0.10, 0.125, 0.30, 24), BM);
    eye.rotation.x = PI / 2;
    eye.position.set(sx * 0.175, 0.09, 0.22);
    eye.castShadow = true; g.add(eye);
    var ring = new THREE.Mesh(new THREE.TorusGeometry(0.10, 0.014, 8, 24), BM);
    ring.position.set(sx * 0.175, 0.09, 0.362); g.add(ring);
    var pupil = new THREE.Mesh(new THREE.CylinderGeometry(0.058, 0.058, 0.015, 20),
      new THREE.MeshStandardMaterial({ color: 0x27352C, roughness: .7 }));
    pupil.rotation.x = PI / 2; pupil.position.set(sx * 0.175, 0.09, 0.372); g.add(pupil);
  });
  // 鼻
  var nose = new THREE.Mesh(new THREE.BoxGeometry(0.12, 0.26, 0.13), BM);
  nose.position.set(0, -0.04, 0.17); nose.castShadow = true; g.add(nose);
  var noseTip = new THREE.Mesh(new THREE.BoxGeometry(0.17, 0.07, 0.09), BM);
  noseTip.position.set(0, -0.16, 0.18); g.add(noseTip);
  // 口（阔口）
  var mouth = new THREE.Mesh(new THREE.BoxGeometry(0.30, 0.05, 0.07), BM);
  mouth.position.set(0, -0.255, 0.16); mouth.castShadow = true; g.add(mouth);
  // 大耳（外撇、后掠）
  [-1, 1].forEach(function (sx) {
    var esh = new THREE.Shape();
    esh.absellipse(0, 0, 0.085, 0.21, 0, PI * 2, false, 0);
    var eg = new THREE.ExtrudeGeometry(esh, { depth: 0.05, bevelEnabled: true, bevelThickness: 0.012, bevelSize: 0.01, bevelSegments: 1, curveSegments: 16 });
    var ear = new THREE.Mesh(eg, BM);
    ear.position.set(sx * 0.485, 0.05, 0.01);
    ear.rotation.z = sx * 0.16; ear.rotation.y = sx * 0.62;
    ear.castShadow = true; g.add(ear);
  });
  // 额带
  var band = new THREE.Mesh(new THREE.BoxGeometry(0.62, 0.055, 0.035), BM);
  band.position.set(0, 0.375, 0.12); g.add(band);
  aoDisc(g, 0.58, 0.5, -0.02, .42);
  return g;
}

/* ---- 器物数据 ---- */
