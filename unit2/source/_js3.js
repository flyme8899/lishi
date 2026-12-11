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
var ART = [
  { key: 'hw', name: '司母戊鼎（后母戊鼎）', short: '司母戊鼎',
    meta: '商后期 · 青铜礼器 · 现藏中国国家博物馆',
    year: '商后期（约前 13—前 11 世纪）', site: '河南安阳武官村',
    size: '高 133 cm，口长 110 cm，重 832.84 kg',
    look: '世界上出土最重的青铜器之一。长方形口、四柱足、双立耳，腹部饰饕餮纹，四角有扉棱，用泥范法分铸合铸。',
    quote: '重 832.84 千克——它不是“大”，是把一个王朝的铜料与人力都铸了进去。',
    build: buildHoumuwu, yaw: -0.55 },
  { key: 'sz', name: '四羊方尊', short: '四羊方尊',
    meta: '商后期 · 青铜礼器 · 现藏中国国家博物馆',
    year: '商后期（约前 13—前 11 世纪）', site: '湖南宁乡（1938 年出土）',
    size: '高 58.3 cm，重 34.5 kg',
    look: '方形侈口，肩部四角各铸一羊首，羊角盘曲，肩部四龙缠绕，四角设扉棱，是商代青铜器中的精品。',
    quote: '长江以南也铸出了这样的重器——“青铜文明”从来不止中原一处。',
    build: buildSizun, yaw: -0.72 },
  { key: 'lg', name: '利簋', short: '利簋',
    meta: '西周早期 · 青铜礼器 · 现藏中国国家博物馆',
    year: '西周早期（前 11 世纪）', site: '陕西临潼（1976 年出土）',
    size: '高 28 cm，口径 22 cm',
    look: '圆腹、双耳、方座。铭文 32 字记“武王征商，唯甲子朝”，与文献记载吻合，是牧野之战的第一手证据。',
    quote: '一件青铜器上的 32 个字，把“武王伐纣”从传说钉成了日期。',
    build: buildLigui, yaw: -0.5 },
  { key: 'or', name: '龟甲刻辞（甲骨文）', short: '甲骨文',
    meta: '商朝 · 占卜与记事 · 殷墟出土',
    year: '商朝（约前 14—前 11 世纪）', site: '河南安阳殷墟',
    size: '长约 20 cm（本件为示意比例）',
    look: '商朝人把占卜的事刻在龟甲、兽骨上：卜问、兆象、应验。1899 年王懿荣最早发现，已发现单字约 4500 个，已识读约 1500 个。',
    quote: '甲骨文是我国已发现的古代文字中年代最早、体系较为完整的文字，今天的汉字由它一路走来。',
    build: buildOracleBone, yaw: 0.06, face: true, meterScale: 0.9 },
  { key: 'mk', name: '三星堆青铜面具', short: '三星堆面具',
    meta: '商代 · 古蜀文明 · 四川广汉',
    year: '商代（约前 13—前 11 世纪）', site: '四川广汉三星堆遗址',
    size: '高约 65 cm，宽约 138 cm（大型面具）',
    look: '阔口大耳、双眼凸出呈柱状，是古蜀文明的祭祀用器。三星堆与中原青铜文明风格不同，却同处一个时代。',
    quote: '中原有鼎，蜀地有面具——中华文明从一开始就是“多元一体”。',
    build: buildMask, yaw: -0.12, face: true, meterScale: 0.45 }
];

var st3 = null, artCur = -1, artObjs = [];
function initH3() {
  if (st3) { st3.resize(); updateScaleBar(); return; }
  var cv = $('#art-canvas');
  st3 = Stage(cv, { fov: 34, shadowSize: 2.4 });
  st3.scene.environment = envMap(st3.renderer);
  st3.applyLight(0);          // 暖阳展柜光
  st3.pitch = 0.14; st3.minDist = 1.0; st3.maxDist = 12;
  liveStages[3] = [st3];
  buildArtList();
  pickArt(0);
  var tools = $$('.art-tools button');
  tools.forEach(function (b) {
    b.addEventListener('click', function () {
      var act = b.getAttribute('data-act');
      if (act === 'auto') {
        st3.auto = !st3.auto;
        b.classList.toggle('on', st3.auto);
        b.textContent = st3.auto ? '自动旋转' : '已暂停';
      } else if (act === 'light') {
        st3.applyLight(st3.li + 1);
        b.textContent = '光影 · ' + LIGHTS[st3.li].key;
      } else if (act === 'reset') {
        pickArt(artCur, true);
      }
    });
  });
  cv.addEventListener('wheel', function () { setTimeout(updateScaleBar, 30); }, { passive: true });
  window.addEventListener('resize', updateScaleBar);
}
function buildArtList() {
  var box = $('#art-list');
  box.innerHTML = '';
  ART.forEach(function (a, i) {
    var d = document.createElement('button');
    d.className = 'art-item';
    d.innerHTML = '<i>' + (i + 1) + '</i><span>' + a.short + '</span>';
    d.addEventListener('click', function () { pickArt(i); });
    box.appendChild(d);
  });
}
/* 按包围盒自动取景，保证每件器物完整入画 */
function fitArt(obj) {
  obj.updateMatrixWorld(true);
  var box = new THREE.Box3().setFromObject(obj);
  var size = box.getSize(new THREE.Vector3());
  var ctr = box.getCenter(new THREE.Vector3());
  var fov = st3.camera.fov * Math.PI / 180;
  var h = Math.max(size.y, size.x / 1.45, size.z / 1.2);
  var d = (h * 0.5) / Math.tan(fov / 2) * 1.24 + size.z * 0.55;
  st3.dist = Math.max(1.0, d);
  st3.targetY = ctr.y;
  st3.minDist = d * 0.5; st3.maxDist = d * 2.4;
  st3.pitch = 0.14;
}
function updateScaleBar() {
  if (!st3) return;
  var el = document.querySelector('.art-scale');
  if (!el) return;
  var a = ART[artCur] || {};
  var world = 0.1 * (a.meterScale || 1);
  var fov = st3.camera.fov * Math.PI / 180;
  var hpx = st3.canvas.clientHeight || 1;
  var px = world / (2 * st3.dist * Math.tan(fov / 2)) * hpx;
  el.querySelector('i').style.width = Math.max(10, Math.min(220, px)).toFixed(1) + 'px';
}
function pickArt(i, keep) {
  i = Math.max(0, Math.min(ART.length - 1, i));
  if (artCur === i && keep) {
    var o = artObjs[0];
    if (o) { st3.yaw = ART[i].yaw || 0; fitArt(o); st3.dirty = true; updateScaleBar(); }
    return;
  }
  artCur = i;
  var a = ART[i];
  $$('#art-list .art-item').forEach(function (b, k) { b.classList.toggle('on', k === i); });
  if (!st3) return;
  artObjs.forEach(function (o) { st3.pivot.remove(o); });
  artObjs = [];
  var obj = a.build();
  st3.pivot.add(obj);
  artObjs.push(obj);
  fitArt(obj);
  st3.yaw = a.yaw || 0;
  st3.dirty = true;
  setTimeout(updateScaleBar, 40);
  $('#art-badge').textContent = a.name;
  $('#ad-name').textContent = a.name;
  $('#ad-year').textContent = a.year;
  $('#ad-site').textContent = a.site;
  $('#ad-size').textContent = a.size;
  $('#ad-look').textContent = a.look;
  $('#ad-quote').textContent = a.quote;
  $('#ad-meta').innerHTML = '<span>' + a.meta + '</span>';
}
