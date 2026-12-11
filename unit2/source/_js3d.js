/* ============================================================
   都江堰 3D 沙盘弹窗（点击示意图打开）
   ============================================================ */
var DUJ3D = null;

function dujWaterTex(colA, colB) {
  var c = document.createElement('canvas'); c.width = 256; c.height = 256;
  var x = c.getContext('2d');
  x.fillStyle = colA; x.fillRect(0, 0, 256, 256);
  for (var i = 0; i < 70; i++) {
    x.strokeStyle = 'rgba(255,255,255,' + (0.05 + Math.random() * 0.12) + ')';
    x.lineWidth = 1 + Math.random() * 2;
    var y = Math.random() * 256;
    x.beginPath();
    for (var k = 0; k <= 256; k += 8) x.lineTo(k, y + Math.sin((k + i * 20) / 26) * 3);
    x.stroke();
  }
  var t = new THREE.CanvasTexture(c);
  t.wrapS = t.wrapT = THREE.RepeatWrapping;
  if (THREE.SRGBColorSpace) t.colorSpace = THREE.SRGBColorSpace;
  return t;
}

function dujLabel(text, color, scale) {
  var fs = 54, pad = 26, hgt = 104;
  var mc = document.createElement('canvas'), mg = mc.getContext('2d');
  mg.font = '600 ' + fs + 'px "Noto Sans CJK SC","PingFang SC",sans-serif';
  var tw = mg.measureText(text).width;
  var cv = document.createElement('canvas');
  cv.width = Math.ceil(tw + pad * 2); cv.height = hgt;
  var g = cv.getContext('2d');
  var r = hgt / 2;
  g.beginPath();
  g.moveTo(r, 2); g.lineTo(cv.width - r, 2); g.arc(cv.width - r, hgt / 2, r - 2, -Math.PI / 2, Math.PI / 2);
  g.lineTo(r, hgt - 2); g.arc(r, hgt / 2, r - 2, Math.PI / 2, -Math.PI / 2);
  g.closePath();
  g.fillStyle = 'rgba(252,249,238,0.93)'; g.fill();
  g.lineWidth = 2; g.strokeStyle = 'rgba(140,120,84,0.45)'; g.stroke();
  g.font = '600 ' + fs + 'px "Noto Sans CJK SC","PingFang SC",sans-serif';
  g.textAlign = 'center'; g.textBaseline = 'middle';
  g.fillStyle = color || '#2F4A3C';
  g.fillText(text, cv.width / 2, hgt / 2 + 2);
  var tex = new THREE.CanvasTexture(cv);
  if (THREE.SRGBColorSpace) tex.colorSpace = THREE.SRGBColorSpace;
  var sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, transparent: true, depthTest: false }));
  var w = scale || 5.0;
  sp.scale.set(w, w * hgt / cv.width, 1);
  sp.renderOrder = 9;
  return sp;
}

/* 鱼嘴工作原理：分水尖劈流 · 金刚堤截流（近景三维） */
function buildDuj3D(host, wet) {
  var W = host.clientWidth, H = host.clientHeight;
  var renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(2, window.devicePixelRatio || 1));
  renderer.setSize(W, H, false);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  host.appendChild(renderer.domElement);

  var scene = new THREE.Scene();
  scene.background = null;
  renderer.setClearColor(0x000000, 0);

  var cam = new THREE.PerspectiveCamera(40, W / H, 0.1, 160);
  var state = { theta: -0.12, phi: 0.88, r: 16.4, ty: 0.15 };

  scene.add(new THREE.HemisphereLight(0xFFFFFF, 0x76805C, 1.06));
  scene.add(new THREE.AmbientLight(0xFFFFFF, 0.38));
  var sun = new THREE.DirectionalLight(0xFFF4DC, 1.30);
  sun.position.set(-9, 17, 10);
  sun.castShadow = true;
  sun.shadow.mapSize.set(1024, 1024);
  sun.shadow.camera.left = -14; sun.shadow.camera.right = 14;
  sun.shadow.camera.top = 12; sun.shadow.camera.bottom = -12;
  sun.shadow.bias = -0.0012;
  scene.add(sun);
  var fill = new THREE.DirectionalLight(0xDCEAF2, 0.35);
  fill.position.set(11, 8, -9);
  scene.add(fill);

  /* 天空环境反射，让水面和铜件有真实高光 */
  (function () {
    var es = new THREE.Scene();
    var sky = new THREE.Mesh(new THREE.SphereGeometry(60, 24, 16),
      new THREE.ShaderMaterial({
        side: THREE.BackSide,
        uniforms: { top: { value: new THREE.Color(0xBBD6E6) }, bot: { value: new THREE.Color(0xF6EEDC) } },
        vertexShader: 'varying vec3 vP; void main(){ vP = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }',
        fragmentShader: 'varying vec3 vP; uniform vec3 top; uniform vec3 bot; void main(){ float h = clamp(normalize(vP).y*0.5+0.5,0.0,1.0); gl_FragColor = vec4(mix(bot, top, h), 1.0); }'
      }));
    es.add(sky);
    var pm = new THREE.PMREMGenerator(renderer);
    scene.environment = pm.fromScene(es, 0.03).texture;
    if ('environmentIntensity' in scene) scene.environmentIntensity = 0.55;
  })();
  var root = new THREE.Group();
  scene.add(root);

  /* 底座与木框 */
  var base = new THREE.Mesh(new THREE.BoxGeometry(23.0, 1.0, 13.8),
    new THREE.MeshStandardMaterial({ color: 0x9C8461, roughness: .98 }));
  base.position.y = -1.55; root.add(base);
  var frame = new THREE.Mesh(new THREE.BoxGeometry(23.6, 0.42, 14.4),
    new THREE.MeshStandardMaterial({ color: 0x8A5E36, roughness: .72 }));
  frame.position.y = -2.18; root.add(frame);
  var brass = new THREE.Mesh(new THREE.BoxGeometry(23.66, 0.10, 14.46),
    new THREE.MeshStandardMaterial({ color: 0xB79A5E, roughness: .38, metalness: .45 }));
  brass.position.y = -1.94; root.add(brass);

  /* 地形：河床下切，两岸缓坡 */
  function sstep(a, b, t) { var u = (t - a) / (b - a); u = u < 0 ? 0 : u > 1 ? 1 : u; return u * u * (3 - 2 * u); }
  function band(v, a, b, w) { return sstep(a - w, a, v) * (1 - sstep(b, b + w, v)); }
  function terrainY(x, z) {
    var land = 0.42 + 0.05 * Math.sin(x * 0.55 + z * 0.4) + 0.03 * Math.sin(x * 1.6 - z * 0.9);
    var inner = band(z, -3.30, -0.72, 0.20) * band(x, -2.6, 11.6, 0.5);
    var outer = band(z, 0.72, 4.35, 0.20) * band(x, -2.6, 11.6, 0.5);
    var up = band(x, -12.4, -2.4, 0.7) * band(z, -4.45, 4.45, 0.75);
    var d = Math.max(inner * 1.58, outer * 0.98, up * 1.18);
    return land - d;
  }
  var TW = 23.0, TD = 13.6, segX = 190, segZ = 116;
  var geo = new THREE.PlaneGeometry(TW, TD, segX, segZ);
  geo.rotateX(-Math.PI / 2);
  var pos = geo.attributes.position;
  var col = new Float32Array(pos.count * 3);
  var cTmp = new THREE.Color(), cGrass = new THREE.Color('#B7C394'), cGrass2 = new THREE.Color('#A6B77E'),
    cSand = new THREE.Color('#CBB891'), cBed = new THREE.Color('#8D7A5A');
  for (var i = 0; i < pos.count; i++) {
    var x = pos.getX(i), z = pos.getZ(i);
    var y = terrainY(x, z);
    pos.setY(i, y);
    if (y > 0.10) {
      cTmp.copy(cGrass).lerp(cGrass2, 0.5 + 0.5 * Math.sin(x * 0.8 + z * 1.1));
    } else if (y > -0.45) {
      cTmp.copy(cSand).lerp(cGrass, sstep(-0.45, 0.10, y) * 0.35);
    } else {
      cTmp.copy(cBed);
    }
    var v = 0.93 + 0.09 * Math.sin(x * 2.3 + z * 1.7);
    cTmp.multiplyScalar(v);
    col[i * 3] = cTmp.r; col[i * 3 + 1] = cTmp.g; col[i * 3 + 2] = cTmp.b;
  }
  geo.setAttribute('color', new THREE.BufferAttribute(col, 3));
  geo.computeVertexNormals();
  function groundTex() {
    var c = document.createElement('canvas'); c.width = 256; c.height = 256;
    var g = c.getContext('2d');
    g.fillStyle = '#EDEAD6'; g.fillRect(0, 0, 256, 256);
    for (var i = 0; i < 1400; i++) {
      var a = 0.03 + Math.random() * 0.07;
      g.fillStyle = 'rgba(96,92,62,' + a.toFixed(3) + ')';
      var r = 0.6 + Math.random() * 2.4;
      g.beginPath(); g.arc(Math.random() * 256, Math.random() * 256, r, 0, 6.284); g.fill();
    }
    for (var k = 0; k < 60; k++) {
      g.fillStyle = 'rgba(150,158,104,0.05)';
      g.beginPath(); g.arc(Math.random() * 256, Math.random() * 256, 8 + Math.random() * 18, 0, 6.284); g.fill();
    }
    var t = new THREE.CanvasTexture(c);
    t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(8, 5);
    if (THREE.SRGBColorSpace) t.colorSpace = THREE.SRGBColorSpace;
    return t;
  }
  var terr = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ vertexColors: true, map: groundTex(), roughness: .97 }));
  terr.receiveShadow = true; root.add(terr);

  /* 土层断面：沿地表四周向下封边，做成实心土块 */
  function soilTex() {
    var c = document.createElement('canvas'); c.width = 128; c.height = 256;
    var g = c.getContext('2d');
    g.fillStyle = '#A58A66'; g.fillRect(0, 0, 128, 256);
    var bands = ['#8E7452', '#B39A74', '#967C59', '#A88E68', '#7F6847'];
    for (var y = 0; y < 256; y += 18) {
      g.fillStyle = bands[(y / 18) % bands.length];
      g.fillRect(0, y, 128, 14);
      g.fillStyle = 'rgba(70,52,32,0.18)';
      for (var k = 0; k < 12; k++) g.fillRect(Math.random() * 128, y + Math.random() * 14, 2 + Math.random() * 5, 1.5);
    }
    var t = new THREE.CanvasTexture(c);
    t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(10, 3);
    if (THREE.SRGBColorSpace) t.colorSpace = THREE.SRGBColorSpace;
    return t;
  }
  var skirtMat = new THREE.MeshStandardMaterial({ map: soilTex(), color: 0xCDB795, roughness: 1, side: THREE.DoubleSide });
  function skirt(pts) {
    var pos = [], uv = [], idx = [];
    for (var i = 0; i < pts.length; i++) {
      var pnt = pts[i], ty = terrainY(pnt[0], pnt[1]);
      pos.push(pnt[0], ty, pnt[1], pnt[0], -1.04, pnt[1]);
      uv.push(i / (pts.length - 1) * 3, 1, i / (pts.length - 1) * 3, 0);
      if (i < pts.length - 1) { var a = 2 * i, b = a + 1, c = a + 2, d = a + 3; idx.push(a, b, d, a, d, c); }
    }
    var gg = new THREE.BufferGeometry();
    gg.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
    gg.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
    gg.setIndex(idx); gg.computeVertexNormals();
    var mm = new THREE.Mesh(gg, skirtMat); mm.receiveShadow = true; root.add(mm);
  }
  (function () {
    var e = 11.5, f = 6.8, N = 90, i, pts;
    pts = []; for (i = 0; i <= N; i++) pts.push([-e + 2 * e * i / N, f]); skirt(pts);
    pts = []; for (i = 0; i <= N; i++) pts.push([-e + 2 * e * i / N, -f]); skirt(pts);
    pts = []; for (i = 0; i <= N; i++) pts.push([e, -f + 2 * f * i / N]); skirt(pts);
    pts = []; for (i = 0; i <= N; i++) pts.push([-e, -f + 2 * f * i / N]); skirt(pts);
  })();

  /* 竹笼纹 */
  function weaveTex() {
    var c = document.createElement('canvas'); c.width = 256; c.height = 256;
    var g = c.getContext('2d');
    g.fillStyle = '#C7B489'; g.fillRect(0, 0, 256, 256);
    for (var i = -256; i < 512; i += 22) {
      g.strokeStyle = 'rgba(140,116,74,0.55)'; g.lineWidth = 5;
      g.beginPath(); g.moveTo(i, 0); g.lineTo(i + 256, 256); g.stroke();
      g.strokeStyle = 'rgba(168,143,98,0.55)';
      g.beginPath(); g.moveTo(i, 256); g.lineTo(i + 256, 0); g.stroke();
    }
    for (var k = 0; k < 256; k += 64) {
      g.strokeStyle = 'rgba(120,96,60,0.65)'; g.lineWidth = 7;
      g.beginPath(); g.moveTo(0, k); g.lineTo(256, k); g.stroke();
    }
    var t = new THREE.CanvasTexture(c);
    t.wrapS = t.wrapT = THREE.RepeatWrapping;
    t.repeat.set(0.42, 0.42);
    if (THREE.SRGBColorSpace) t.colorSpace = THREE.SRGBColorSpace;
    return t;
  }

  /* 鱼嘴 + 金刚堤：梯形断面沿脊线扫掠，前端收成劈水尖 */
  var DX0 = -3.95, DX1 = 9.55, DNS = 150;
  function dsec(x) {
    var k = x <= -2.10 ? Math.pow(Math.max(0, (x - DX0) / 1.85), 1.02) : 1;
    return { top: -0.05 + 0.77 * k, bot: -0.05 - 1.30 * k, wt: 0.01 + 0.59 * k, wb: 0.02 + 1.05 * k, k: k };
  }
  function ribbon(fn, mat, uScale) {
    var pos = [], uv = [], idx = [];
    for (var i = 0; i <= DNS; i++) {
      var x = DX0 + (DX1 - DX0) * i / DNS, s = dsec(x), q = fn(s);
      pos.push(x, q[0], q[1], x, q[2], q[3]);
      uv.push(x * uScale, 0, x * uScale, 1);
      if (i < DNS) { var a = 2 * i, b = a + 1, c = a + 2, d = a + 3; idx.push(a, b, d, a, d, c); }
    }
    var gg = new THREE.BufferGeometry();
    gg.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
    gg.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
    gg.setIndex(idx); gg.computeVertexNormals();
    var mm = new THREE.Mesh(gg, mat);
    mm.castShadow = true; mm.receiveShadow = true; root.add(mm); return mm;
  }
  var dikeTopMat = new THREE.MeshStandardMaterial({ map: weaveTex(), color: 0xE4D6B6, roughness: .95 });
  function stoneTex() {
    var c = document.createElement('canvas'); c.width = 256; c.height = 256;
    var g = c.getContext('2d');
    g.fillStyle = '#B4A079'; g.fillRect(0, 0, 256, 256);
    for (var y = 0; y < 256; y += 26) {
      g.strokeStyle = 'rgba(120,98,68,0.38)'; g.lineWidth = 2;
      g.beginPath(); g.moveTo(0, y); g.lineTo(256, y); g.stroke();
      var off = (y / 26) % 2 ? 22 : 0;
      for (var x = off; x < 256; x += 44) {
        g.strokeStyle = 'rgba(120,98,68,0.28)'; g.lineWidth = 1.6;
        g.beginPath(); g.moveTo(x, y); g.lineTo(x, y + 26); g.stroke();
      }
    }
    var t = new THREE.CanvasTexture(c);
    t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(4.2, 1.6);
    if (THREE.SRGBColorSpace) t.colorSpace = THREE.SRGBColorSpace;
    return t;
  }
  var dikeSideMat = new THREE.MeshStandardMaterial({ map: stoneTex(), color: 0xC2AC85, roughness: 1 });
  ribbon(function (s) { return [s.top, -s.wt, s.top, s.wt]; }, dikeTopMat, 0.55);
  ribbon(function (s) { return [s.bot, -s.wb, s.top, -s.wt]; }, dikeSideMat, 0.34);
  ribbon(function (s) { return [s.top, s.wt, s.bot, s.wb]; }, dikeSideMat, 0.34);
  /* 金刚堤尾端封口 */
  (function () {
    var st = dsec(DX1), pos = [
      DX1, st.bot, -st.wb, DX1, st.top, -st.wt, DX1, st.top, st.wt,
      DX1, st.bot, -st.wb, DX1, st.top, st.wt, DX1, st.bot, st.wb
    ];
    var gg = new THREE.BufferGeometry();
    gg.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
    gg.computeVertexNormals();
    root.add(new THREE.Mesh(gg, new THREE.MeshStandardMaterial({ color: 0xA48F6B, roughness: 1, side: THREE.DoubleSide })));
  })();

  /* 堤顶边线 */
  var dikeEdgeMat = new THREE.LineBasicMaterial({ color: 0x6F4E2E, transparent: true, opacity: 0.42 });
  [-1, 1].forEach(function (sd) {
    var pts = [];
    for (var i = 0; i <= 60; i++) {
      var x = DX0 + (DX1 - DX0) * i / 60, st = dsec(x);
      pts.push(new THREE.Vector3(x, st.top + 0.012, sd * (st.wt + 0.008)));
    }
    root.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts),
      dikeEdgeMat));
  });

  /* 卵石 */
  for (var q = 0; q < 150; q++) {
    var st = new THREE.Mesh(new THREE.SphereGeometry(0.06 + Math.random() * 0.055, 6, 5),
      new THREE.MeshStandardMaterial({ color: [0x9C8C6A, 0x8B7B5B, 0xB3A382, 0xA29374][q % 4], roughness: 1 }));
    var xx = -3.15 + Math.random() * 12.55;
    var ds = dsec(xx);
    var hw = ds.wt * 0.82;
    st.position.set(xx, ds.top + 0.025 + Math.random() * 0.02, (Math.random() * 2 - 1) * hw);
    st.scale.set(1, 0.55, 1);
    root.add(st);
  }

  /* 水面 */
  function waterNrm() {
    var c = document.createElement('canvas'); c.width = 256; c.height = 256;
    var g = c.getContext('2d'), img = g.createImageData(256, 256);
    function hh(x, y) { return Math.sin(x * 0.18 + y * 0.07) + 0.6 * Math.sin(y * 0.31 - x * 0.05) + 0.4 * Math.sin((x + y) * 0.11); }
    for (var y = 0; y < 256; y++) {
      for (var x = 0; x < 256; x++) {
        var dx = hh(x + 1, y) - hh(x - 1, y), dy = hh(x, y + 1) - hh(x, y - 1);
        var nx = -dx * 0.55, ny = -dy * 0.55, nz = 1, ln = Math.sqrt(nx * nx + ny * ny + nz * nz);
        var k = (y * 256 + x) * 4;
        img.data[k] = (nx / ln * 0.5 + 0.5) * 255;
        img.data[k + 1] = (ny / ln * 0.5 + 0.5) * 255;
        img.data[k + 2] = (nz / ln * 0.5 + 0.5) * 255;
        img.data[k + 3] = 255;
      }
    }
    g.putImageData(img, 0, 0);
    var t = new THREE.CanvasTexture(c);
    t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(7, 4);
    return t;
  }
  var wtex = dujWaterTex('#7FB0C2', '#5E93A9');
  wtex.wrapS = wtex.wrapT = THREE.RepeatWrapping; wtex.repeat.set(5, 3);
  /* 整片水面：按河床等高线生成网格，岸线自然、分水处无缝 */
  (function () {
    var X0 = -11.46, X1 = 11.56, Z0 = -6.76, Z1 = 6.76, ST = 0.09;
    var nx = Math.round((X1 - X0) / ST), nz = Math.round((Z1 - Z0) / ST);
    var pos = [], uv = [], idx = [], id = new Int32Array((nx + 1) * (nz + 1)).fill(-1);
    function val(x, z) { return terrainY(x, z) - 0.03; }
    for (var i = 0; i <= nx; i++) {
      for (var j = 0; j <= nz; j++) {
        var x = X0 + i * ST, z = Z0 + j * ST;
        if (val(x, z) > 0) continue;
        id[i * (nz + 1) + j] = pos.length / 3;
        pos.push(x, 0.04, z); uv.push(x * 0.42, z * 0.42);
      }
    }
    function addPoly(pts) {
      if (pts.length < 3) return;
      var cx = 0, cz = 0, k;
      for (k = 0; k < pts.length; k++) { cx += pts[k][0]; cz += pts[k][1]; }
      cx /= pts.length; cz /= pts.length;
      var base = pos.length / 3;
      pos.push(cx, 0.04, cz); uv.push(cx * 0.42, cz * 0.42);
      for (k = 0; k < pts.length; k++) {
        pos.push(pts[k][0], 0.04, pts[k][1]); uv.push(pts[k][0] * 0.42, pts[k][1] * 0.42);
      }
      for (k = 0; k < pts.length; k++) idx.push(base, base + 1 + k, base + 1 + (k + 1) % pts.length);
    }
    for (var i2 = 0; i2 < nx; i2++) {
      for (var j2 = 0; j2 < nz; j2++) {
        var xa = X0 + i2 * ST, xb = xa + ST, za = Z0 + j2 * ST, zb = za + ST;
        var va = val(xa, za), vb = val(xb, za), vc = val(xb, zb), vd = val(xa, zb);
        var a2 = id[i2 * (nz + 1) + j2], b2 = id[(i2 + 1) * (nz + 1) + j2],
          c2 = id[(i2 + 1) * (nz + 1) + j2 + 1], d2 = id[i2 * (nz + 1) + j2 + 1];
        if (a2 >= 0 && b2 >= 0 && c2 >= 0 && d2 >= 0) {
          idx.push(a2, d2, c2, a2, c2, b2);
        } else if (a2 >= 0 || b2 >= 0 || c2 >= 0 || d2 >= 0) {
          var cs = [[xa, za, va], [xb, za, vb], [xb, zb, vc], [xa, zb, vd]], pts = [];
          for (var k2 = 0; k2 < 4; k2++) {
            var p = cs[k2], q = cs[(k2 + 1) % 4];
            if (p[2] <= 0) pts.push([p[0], p[1]]);
            if ((p[2] <= 0) !== (q[2] <= 0)) {
              var t = p[2] / (p[2] - q[2]);
              pts.push([p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t]);
            }
          }
          addPoly(pts);
        }
      }
    }
    var cShallow = new THREE.Color(0x9ED0D0), cDeep = new THREE.Color(0x2F737D), cTmp = new THREE.Color();
    var col = new Float32Array(pos.length);
    for (var vi = 0; vi < pos.length; vi += 3) {
      var dep = Math.max(0, Math.min(1, (-terrainY(pos[vi], pos[vi + 2])) / 1.25));
      cTmp.copy(cShallow).lerp(cDeep, dep * 0.88);
      col[vi] = cTmp.r; col[vi + 1] = cTmp.g; col[vi + 2] = cTmp.b;
    }
    var gg = new THREE.BufferGeometry();
    gg.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
    gg.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
    gg.setAttribute('color', new THREE.Float32BufferAttribute(col, 3));
    gg.setIndex(idx); gg.computeVertexNormals();
    var mm = new THREE.Mesh(gg, new THREE.MeshStandardMaterial({
      map: wtex, normalMap: waterNrm(), normalScale: new THREE.Vector2(0.32, 0.32), vertexColors: true, transparent: true, opacity: 0.91,
      roughness: .16, metalness: .08, envMapIntensity: .85, depthWrite: false, side: THREE.DoubleSide
    }));
    mm.renderOrder = 2; root.add(mm);
  })();

  /* 堤身在水面的接触阴影 */
  (function () {
    var c = document.createElement('canvas'); c.width = 64; c.height = 64;
    var g = c.getContext('2d');
    var gr = g.createLinearGradient(0, 0, 0, 64);
    gr.addColorStop(0, 'rgba(30,58,54,0)'); gr.addColorStop(0.30, 'rgba(30,58,54,0.55)');
    gr.addColorStop(0.5, 'rgba(30,58,54,0.75)'); gr.addColorStop(0.70, 'rgba(30,58,54,0.55)');
    gr.addColorStop(1, 'rgba(30,58,54,0)');
    g.fillStyle = gr; g.fillRect(0, 0, 64, 64);
    var t = new THREE.CanvasTexture(c);
    var m = new THREE.Mesh(new THREE.PlaneGeometry(12.9, 3.0),
      new THREE.MeshBasicMaterial({ map: t, transparent: true, opacity: .38, depthWrite: false, color: 0x2C4A44 }));
    m.rotation.x = -Math.PI / 2; m.position.set(3.3, 0.048, 0); m.renderOrder = 3;
    root.add(m);
  })();

  /* 堤脚白沫线 */
  [-1, 1].forEach(function (sd) {
    var pts = [];
    for (var i = 0; i <= 90; i++) {
      var x = -2.95 + (9.45 + 2.95) * i / 90;
      pts.push(new THREE.Vector3(x, 0.055, sd * 0.755));
    }
    root.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts),
      new THREE.LineBasicMaterial({ color: 0xF2FBFF, transparent: true, opacity: 0.34, depthWrite: false })));
  });

  /* 岸边石块 */
  for (var rb = 0; rb < 12; rb++) {
    var rock = new THREE.Mesh(new THREE.DodecahedronGeometry(0.18 + Math.random() * 0.16, 0),
      new THREE.MeshStandardMaterial({ color: [0x8C8266, 0x9C9174, 0x7C7358][rb % 3], roughness: 1 }));
    var rx = -8 + Math.random() * 17, rz = (Math.random() > 0.5 ? 1 : -1) * (4.0 + Math.random() * 0.7);
    rock.position.set(rx, terrainY(rx, rz) + 0.12, rz);
    rock.rotation.set(Math.random(), Math.random(), Math.random());
    rock.scale.y = 0.7; rock.castShadow = true; root.add(rock);
  }

  /* 水线 */
  [[-0.74], [0.74]].forEach(function (zz) {
    var pts = [new THREE.Vector3(-2.2, 0.10, zz[0]), new THREE.Vector3(9.5, 0.10, zz[0])];
    var g2 = new THREE.BufferGeometry().setFromPoints(pts);
    var l2 = new THREE.Line(g2, new THREE.LineDashedMaterial({ color: 0xF4FCFF, dashSize: 0.32, gapSize: 0.28, transparent: true, opacity: 0.6 }));
    l2.computeLineDistances(); root.add(l2);
  });

  /* 水流箭头 */
  function flowArrow(x, z, ang, len, op) {
    var sh = new THREE.Shape();
    sh.moveTo(0, 0.24); sh.lineTo(len, 0); sh.lineTo(0, -0.24); sh.lineTo(len * 0.26, 0);
    var gg = new THREE.ShapeGeometry(sh); gg.rotateX(-Math.PI / 2);
    var mm = new THREE.Mesh(gg, new THREE.MeshBasicMaterial({ color: 0xF2FBFF, transparent: true, opacity: op || 0.85, side: THREE.DoubleSide, depthWrite: false }));
    mm.position.set(x, 0.12, z); mm.rotation.y = ang; mm.renderOrder = 6; root.add(mm);
  }
  flowArrow(-9.2, 0.8, 0, 1.2);
  flowArrow(-7.8, -0.7, 0, 1.2);
  flowArrow(-6.4, 0.2, 0, 1.2);
  flowArrow(0.0, -2.20, 0.16, 1.5);
  flowArrow(2.3, -2.20, 0.16, 1.5);
  flowArrow(4.6, -2.20, 0.16, 1.4);
  flowArrow(0.0, 2.72, -0.16, 1.5);
  flowArrow(2.3, 2.72, -0.16, 1.5);
  flowArrow(4.6, 2.72, -0.16, 1.4);

  /* 流线（细长水花） */
  var streaks = [];
  function streakLine(n, x0, x1, z0, z1, y, sp) {
    for (var k = 0; k < n; k++) {
      var m = new THREE.Mesh(new THREE.SphereGeometry(0.06, 6, 5),
        new THREE.MeshBasicMaterial({ color: 0xF6FDFF, transparent: true, opacity: 0.75 }));
      m.scale.set(2.6, 0.45, 0.8);
      m.userData = { x0: x0, x1: x1, z0: z0, z1: z1, y: y, t: Math.random(), sp: sp };
      root.add(m); streaks.push(m);
    }
  }
  streakLine(10, -10.6, -3.4, -3.1, 3.1, 0.08, 0.14);
  streakLine(8, -2.1, 9.6, -3.05, -1.35, 0.07, 0.20);
  streakLine(8, -2.1, 9.6, 1.35, 4.10, 0.09, 0.16);

  /* 鱼嘴前的白色浪花：到嘴后分成两股 */
  var foam = [];
  for (var f = 0; f < 22; f++) {
    var fm = new THREE.Mesh(new THREE.SphereGeometry(0.075, 6, 5),
      new THREE.MeshBasicMaterial({ color: 0xFFFFFF, transparent: true, opacity: 0.9 }));
    fm.userData = { t: Math.random(), side: (f % 2 ? 1 : -1), sp: 0.32 + Math.random() * 0.18 };
    fm.scale.set(1.6, 0.5, 1.0);
    root.add(fm); foam.push(fm);
  }

  /* 岸边植被与石块 */
  for (var t2 = 0; t2 < 10; t2++) {
    var bx = -10.4 + Math.random() * 20.6, bz = (Math.random() < 0.5 ? -1 : 1) * (4.75 + Math.random() * 0.55);
    var by = terrainY(bx, bz);
    var bush = new THREE.Group();
    var hh = 0.34 + Math.random() * 0.26;
    var cone = new THREE.Mesh(new THREE.ConeGeometry(0.20, hh, 7),
      new THREE.MeshStandardMaterial({ color: [0x6E8C5A, 0x5F7E4E, 0x7C9663][t2 % 3], roughness: 1 }));
    cone.position.y = hh / 2; bush.add(cone);
    bush.position.set(bx, by, bz); root.add(bush);
  }
  for (var r2 = 0; r2 < 16; r2++) {
    var rx = -10.2 + Math.random() * 20.4;
    var rz = (Math.random() < 0.5 ? -1 : 1) * (3.9 + Math.random() * 0.30);
    var ry = terrainY(rx, rz);
    if (ry < -0.6) continue;
    var rock = new THREE.Mesh(new THREE.DodecahedronGeometry(0.10 + Math.random() * 0.09),
      new THREE.MeshStandardMaterial({ color: [0x9A8E78, 0x8B7F69, 0xA79B83][r2 % 3], roughness: 1 }));
    rock.position.set(rx, ry + 0.04, rz);
    rock.rotation.set(Math.random(), Math.random() * 3, Math.random());
    root.add(rock);
  }

  /* 标注 */
  var labels = [
    ['鱼嘴 · 分水尖', -3.55, 1.05, -1.55, '#8A3E2A', 2.6],
    ['金刚堤 · 截流', 3.9, 1.00, 0.0, '#2F4A3C', 3.2],
    ['内江 · 窄深', 2.0, 0.90, -2.20, '#2A6A8C', 2.7],
    ['外江 · 宽浅', 2.0, 0.90, 2.72, '#2A6A8C', 2.7],
    ['岷江来水', -7.9, 1.00, 2.10, '#3D6B80', 2.9]
  ];
  labels.forEach(function (l) {
    var sp = dujLabel(l[0], l[4], l[5]);
    sp.position.set(l[1], l[2], l[3]);
    root.add(sp);
  });

  /* 标注引线 */
  [[-3.55, 1.02, -1.50, -3.10, 0.12, 0.0],
   [3.90, 0.97, 0.0, 3.90, 0.80, 0.0],
   [2.00, 0.86, -2.20, 2.00, 0.10, -2.20],
   [2.00, 0.86, 2.72, 2.00, 0.10, 2.72],
   [-7.90, 0.96, 2.10, -7.90, 0.10, 2.10]].forEach(function (L) {
    var g2 = new THREE.BufferGeometry().setFromPoints([
      new THREE.Vector3(L[0], L[1], L[2]), new THREE.Vector3(L[3], L[4], L[5])
    ]);
    root.add(new THREE.Line(g2, new THREE.LineBasicMaterial({ color: 0x6B5A44, transparent: true, opacity: .45, depthWrite: false })));
  });

  var raf = 0, last = performance.now(), dragged = 0;
  function tick() {
    var now = performance.now(), dt = Math.min(0.05, (now - last) / 1000);
    last = now;
    wtex.offset.x -= dt * 0.19;
    wtex.offset.y = 0.015 * Math.sin(now * 0.00035);
    dikeEdgeMat.opacity = 0.30 + 0.14 * (0.5 + 0.5 * Math.sin(now * 0.0016));

    streaks.forEach(function (m) {
      var u = m.userData;
      u.t += dt * u.sp;
      if (u.t > 1) u.t -= 1;
      m.position.set(u.x0 + (u.x1 - u.x0) * u.t, u.y, u.z0 + (u.z1 - u.z0) * u.t);
    });
    foam.forEach(function (m) {
      var u = m.userData;
      u.t += dt * u.sp;
      if (u.t > 1) u.t -= 1;
      var d = u.t;
      m.position.set(-3.5 + d * 7.6, 0.09 + 0.02 * Math.sin(d * 18), u.side * (0.2 + d * 2.05));
      m.material.opacity = 0.85 * (1 - d) * (0.35 + 0.65 * Math.abs(Math.sin(d * 12)));
      m.scale.set(1.6 + d * 2.2, 0.5, 1.0 + d * 0.8);
    });

    if (!dragged) state.theta += dt * 0.010;
    var cp = Math.cos(state.phi), sp2 = Math.sin(state.phi);
    cam.position.set(state.r * cp * Math.sin(state.theta), state.ty + state.r * sp2, state.r * cp * Math.cos(state.theta));
    cam.lookAt(0.6, 0.0, 0);
    renderer.render(scene, cam);
  }

  var drag = null, cv = renderer.domElement;
  cv.style.display = 'block'; cv.style.cursor = 'grab';
  cv.addEventListener('pointerdown', function (e) { drag = [e.clientX, e.clientY]; dragged = 1; cv.setPointerCapture(e.pointerId); cv.style.cursor = 'grabbing'; });
  cv.addEventListener('pointermove', function (e) {
    if (!drag) return;
    state.theta -= (e.clientX - drag[0]) * 0.006;
    state.phi = Math.max(0.30, Math.min(1.24, state.phi + (e.clientY - drag[1]) * 0.005));
    drag = [e.clientX, e.clientY];
  });
  cv.addEventListener('pointerup', function () { drag = null; cv.style.cursor = 'grab'; });
  cv.addEventListener('wheel', function (e) {
    e.preventDefault();
    state.r = Math.max(8, Math.min(34, state.r * (1 + e.deltaY * 0.0011)));
  }, { passive: false });

  function loop() { tick(); raf = requestAnimationFrame(loop); }
  loop();

  return {
    st: state, tick: tick,
    dispose: function () {
      cancelAnimationFrame(raf);
      renderer.dispose();
      if (cv.parentNode) cv.parentNode.removeChild(cv);
    },
    resize: function () {
      var w = host.clientWidth, h = host.clientHeight;
      if (!w || !h) return;
      renderer.setSize(w, h, false);
      cam.aspect = w / h; cam.updateProjectionMatrix();
    }
  };
}

function openDuj3D() {
  var m = document.getElementById('duj3d');
  if (!m) {
    m = document.createElement('div');
    m.id = 'duj3d';
    m.innerHTML = '<div class="d3-box"><div class="d3-hd"><b>都江堰 · 渠首</b>' +
      '<div class="d3-tabs"><button class="on" data-t="photo">实景照片</button><button data-t="model">鱼嘴工作原理</button><button data-t="section">鱼嘴剖面</button></div>' +
      '<span class="d3-hint">拖动旋转 · 滚轮缩放</span><button class="d3-x">✕</button></div>' +
      '<div class="d3-stage"><div class="d3-load">正在构建三维模型…</div></div>' +
      '<div class="d3-ft">分水尖劈流 · 金刚堤截流 · 四六分水 · 飞沙堰溢流　<span>三维为示意复原，非考古测绘</span></div></div>';
    document.body.appendChild(m);
    m.addEventListener('click', function (e) { if (e.target === m || e.target.classList.contains('d3-x')) closeDuj3D(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeDuj3D(); });
  }
  m.classList.add('on');
  var stage = m.querySelector('.d3-stage');
  var photo = stage.querySelector('.d3-photo');
  if (!photo) {
    photo = document.createElement('div');
    photo.className = 'd3-photo';
    photo.innerHTML = '<img alt="都江堰鱼嘴实景" src="' + (typeof DUJ_IMG !== 'undefined' ? DUJ_IMG : '') + '">' +
      '<div class="cap">都江堰鱼嘴分水堤实景 · 岷江在此分为内江、外江</div>';
    stage.appendChild(photo);
  }
  var cap = stage.querySelector('.d3-cap');
  if (!cap) {
    cap = document.createElement('div');
    cap.className = 'd3-cap';
    cap.innerHTML = '<b>分流</b> 分水尖迎着岷江，把水劈成两支：内江窄而深、外江宽而浅。' +
      '<b>截流</b> 鱼嘴与金刚堤是从河底砌出水面的实体堤，横插江心，把两股水彻底隔开——水只能绕着走，不能串流。深浅对比看“鱼嘴剖面”。';
    stage.appendChild(cap);
  }
  cap.style.display = 'none';
  var hint = m.querySelector('.d3-hint');
  if (hint) hint.style.display = 'none';
  m.querySelectorAll('.d3-tabs button').forEach(function (b) {
    b.onclick = function () {
      m.querySelectorAll('.d3-tabs button').forEach(function (x) { x.classList.remove('on'); });
      b.classList.add('on');
      var mode = b.getAttribute('data-t');
      var sec = stage.querySelector('.d3-sec');
      if (mode === 'photo') {
        if (DUJ3D) { DUJ3D.dispose(); DUJ3D = null; }
        var cv = stage.querySelector('canvas'); if (cv) cv.remove();
        stage.querySelector('.d3-load').style.display = 'none';
        photo.style.display = 'flex';
        if (sec) sec.style.display = 'none';
        if (cap) cap.style.display = 'none';
        if (hint) hint.style.display = 'none';
      } else if (mode === 'section') {
        if (DUJ3D) { DUJ3D.dispose(); DUJ3D = null; }
        var cv2 = stage.querySelector('canvas'); if (cv2) cv2.remove();
        stage.querySelector('.d3-load').style.display = 'none';
        photo.style.display = 'none';
        if (cap) cap.style.display = 'none';
        if (hint) hint.style.display = 'none';
        if (!sec) sec = buildDujSection(stage);
        sec.style.display = 'flex';
      } else {
        photo.style.display = 'none';
        if (sec) sec.style.display = 'none';
        if (cap) cap.style.display = 'block';
        if (hint) hint.style.display = '';
        if (!DUJ3D) {
          stage.querySelector('.d3-load').style.display = 'none';
          DUJ3D = buildDuj3D(stage, false);
        }
      }
    };
  });
}

/* ---------- 鱼嘴横剖面：用一条水位线讲清四六分水 ---------- */
function buildDujSection(stage) {
  var wrap = document.createElement('div');
  wrap.className = 'd3-sec';
  wrap.innerHTML =
    '<div class="d3-sec-bar"><b>鱼嘴横剖面 · 四六分水</b>' +
    '<div class="seg"><button class="on" data-m="dry">枯水期</button><button data-m="wet">丰水期</button></div>' +
    '<span class="hintline">拖水位滑块，看两侧过水断面怎么变</span>' +
    '<input type="range" class="lvl" min="250" max="320" value="306" step="1"></div>' +
    '<svg viewBox="0 40 920 400" preserveAspectRatio="xMidYMid meet">' +
    '<rect x="0" y="0" width="920" height="440" fill="#F7F3E4"/>' +
    '<polygon points="0,300 80,300 80,430 0,430" fill="#D9CAA6"/>' +
    '<rect x="80" y="328" width="440" height="112" fill="#CBBA94"/>' +
    '<rect x="600" y="380" width="200" height="60" fill="#CBBA94"/>' +
    '<polygon points="800,300 920,300 920,430 800,430" fill="#D9CAA6"/>' +
    '<path d="M520,328 C520,268 538,246 560,246 C582,246 600,268 600,328 L600,440 L520,440 Z" fill="#B7A57F" stroke="#8B7954" stroke-width="2"/>' +
    '<text x="560" y="238" text-anchor="middle" font-size="15" font-weight="700" fill="#3A3020">鱼嘴</text>' +
    '<line id="dw-g1" x1="220" y1="102" x2="220" y2="300" stroke="#9FB9C6" stroke-width="1.2" stroke-dasharray="4 4"/><line id="dw-g2" x1="700" y1="102" x2="700" y2="300" stroke="#9FB9C6" stroke-width="1.2" stroke-dasharray="4 4"/><polygon id="dw-out" points="" fill="#7FB0C2" opacity="0.92"/>' +
    '<polygon id="dw-in" points="" fill="#5F97AE" opacity="0.95"/>' +
    '<line id="dw-lv1" x1="60" y1="306" x2="520" y2="306" stroke="#1F6B8C" stroke-width="2" stroke-dasharray="9 5"/><line id="dw-lv2" x1="600" y1="306" x2="788" y2="306" stroke="#1F6B8C" stroke-width="2" stroke-dasharray="9 5"/>' +
    '<text id="dw-lab" x="788" y="298" text-anchor="end" font-size="13" font-weight="700" fill="#1F6B8C">枯水期水位</text>' +
    '<line x1="80" y1="328" x2="520" y2="328" stroke="#8B7954" stroke-width="2"/>' +
    '<line x1="600" y1="380" x2="800" y2="380" stroke="#8B7954" stroke-width="2"/>' +
    '<line x1="826" y1="330" x2="826" y2="378" stroke="#6B5A3C" stroke-width="1.2"/><path d="M826,330 l-4,8 8,0 z" fill="#6B5A3C"/><path d="M826,378 l-4,-8 8,0 z" fill="#6B5A3C"/><text x="837" y="358" font-size="11" fill="#6B5A3C">内江河底更低</text><text x="300" y="414" text-anchor="middle" font-size="14" font-weight="700" fill="#4A3A22">外江（宽而浅）</text>' +
    '<text x="700" y="414" text-anchor="middle" font-size="14" font-weight="700" fill="#4A3A22">内江（窄而深）</text>' +
    '<rect x="120" y="60" width="200" height="38" rx="19" fill="#FFFFFF" stroke="#9FB9C6"/>' +
    '<text id="dw-po" x="220" y="85" text-anchor="middle" font-size="15" font-weight="700" fill="#2A6A8C">外江 —</text>' +
    '<rect x="600" y="60" width="200" height="38" rx="19" fill="#FFFFFF" stroke="#9FB9C6"/>' +
    '<text id="dw-pi" x="700" y="85" text-anchor="middle" font-size="15" font-weight="700" fill="#2A6A8C">内江 —</text>' +
    '</svg>' +
    '<div class="d3-sec-note">横轴是河宽，纵轴是河底高程。外江宽而浅、河底高；内江窄而深、河底低。' +
    '枯水期水位低，外江过水断面被浅滩压得很小，水自然更多走内江深槽（约六成）；' +
    '丰水期水位抬高，外江宽断面的过水能力迅速超过内江（内江约四成），多余洪水再漫过飞沙堰排入外江。</div>';
  stage.appendChild(wrap);

  var outW = 440, inW = 200, outBed = 328, inBed = 380;
  var po = wrap.querySelector('#dw-po'), pi = wrap.querySelector('#dw-pi');
  var wo = wrap.querySelector('#dw-out'), wi = wrap.querySelector('#dw-in');
  var lv1 = wrap.querySelector('#dw-lv1'), lv2 = wrap.querySelector('#dw-lv2'), lab = wrap.querySelector('#dw-lab');
  var slider = wrap.querySelector('.lvl');
  var target = 306, cur = 306, raf = 0;

  function paint(L) {
    var od = Math.max(0, outBed - L), id = Math.max(0, inBed - L);
    wo.setAttribute('points', od > 0 ? ('80,' + L + ' 520,' + L + ' 520,328 80,328') : '0,0 0,0 0,0 0,0');
    wi.setAttribute('points', id > 0 ? ('600,' + L + ' 800,' + L + ' 800,380 600,380') : '0,0 0,0 0,0 0,0');
    lv1.setAttribute('y1', L); lv1.setAttribute('y2', L);
    lv2.setAttribute('y1', L); lv2.setAttribute('y2', L);
    lab.setAttribute('y', L - 8);
    lab.textContent = (L <= 280 ? '丰水期水位' : (L >= 300 ? '枯水期水位' : '水位'));
    var ow = outW * od, iw = inW * id, pct = (ow + iw) > 0 ? Math.round(iw / (ow + iw) * 100) : 0;
    po.textContent = '外江 ' + (100 - pct) + '%';
    pi.textContent = '内江 ' + pct + '%';
  }
  var t0 = 0, from = 306;
  function animate() {
    var now = performance.now();
    if (!t0) { t0 = now; from = cur; }
    var k = Math.min(1, (now - t0) / 650);
    var e = k < 0.5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2;
    cur = from + (target - from) * e;
    paint(cur);
    if (k < 1) raf = requestAnimationFrame(animate);
    else { t0 = 0; cur = target; }
  }
  wrap.querySelectorAll('.seg button').forEach(function (b) {
    b.onclick = function () {
      wrap.querySelectorAll('.seg button').forEach(function (x) { x.classList.remove('on'); });
      b.classList.add('on');
      target = b.getAttribute('data-m') === 'dry' ? 306 : 258;
      slider.value = target;
      cancelAnimationFrame(raf); t0 = 0; animate();
    };
  });
  slider.oninput = function () {
    target = +slider.value; cur = +slider.value; paint(cur);
    wrap.querySelectorAll('.seg button').forEach(function (x) { x.classList.remove('on'); });
  };
  paint(cur);
  return wrap;
}

function closeDuj3D() {
  var m = document.getElementById('duj3d');
  if (!m) return;
  m.classList.remove('on');
  if (DUJ3D) { DUJ3D.dispose(); DUJ3D = null; }
  var stage = m.querySelector('.d3-stage');
  var ld = stage.querySelector('.d3-load');
  if (ld) ld.style.display = '';
  var old = stage.querySelector('canvas');
  if (old) old.remove();
}

window.addEventListener('resize', function () { if (DUJ3D) DUJ3D.resize(); });
