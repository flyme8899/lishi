"""活字印刷真 3D 查看器 (history7b lesson14).

stage_html() returns a self-contained HTML fragment: a raw-WebGL1 canvas
viewer (no CDN, no THREE) that fetches the GLB, parses glTF binary itself,
and renders it with drag-rotate / wheel+pinch zoom.  Six step buttons
(泥活字/排版/刷墨/覆纸/揭印/市井) highlight the named GLB nodes and tween
node transforms: loose type lifts and moves to the tray, the ink brush
sweeps across the type bed, the sheet covers the tray, then lifts to
reveal the printed page.

Model: assets/models/huozi.glb (regenerate with tools/make_huozi.py).
Named nodes used here: tray_frame, type_blocks, loose_type, ink,
ink_brush, paper, printed_page, market_props.

Integrator note: the lesson page must be able to fetch the model URL
(default "assets/models/huozi.glb", relative to the page), so the build
needs to copy assets/models/ into the site output alongside assets/img/.
"""
import json

_FRAGMENT = r"""
<div class="hz3d" data-hz3d>
  <style>
    .hz3d{position:relative;font-family:inherit;background:linear-gradient(180deg,#f7efdc,#eadfc6);
      border:1px solid #c9b183;border-radius:14px;overflow:hidden;color:#3a2c1c}
    .hz3d canvas{display:block;width:100%;aspect-ratio:16/10;max-height:560px;touch-action:none;cursor:grab}
    .hz3d canvas:active{cursor:grabbing}
    .hz3d .hz-badge{position:absolute;top:10px;left:12px;background:rgba(255,250,238,.88);
      border:1px solid #c9b183;border-radius:999px;padding:4px 12px;font-size:13px;font-weight:700;pointer-events:none}
    .hz3d .hz-hint{position:absolute;top:10px;right:12px;background:rgba(58,44,28,.72);color:#f7efdc;
      border-radius:999px;padding:4px 10px;font-size:12px;pointer-events:none}
    .hz3d .hz-msg{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;
      font-size:15px;color:#6b543a;pointer-events:none;text-align:center;padding:20px}
    .hz3d .hz-bar{display:flex;flex-wrap:wrap;gap:6px;align-items:center;padding:10px 12px 4px}
    .hz3d .hz-bar button{border:1px solid #b08d57;background:#fffaf0;color:#5a4020;border-radius:999px;
      padding:6px 14px;font-size:14px;cursor:pointer;font-family:inherit}
    .hz3d .hz-bar button:hover{background:#f3e5c8}
    .hz3d .hz-bar button.on{background:#b03a2e;border-color:#b03a2e;color:#fff;font-weight:700}
    .hz3d .hz-bar .hz-nav{margin-left:auto;display:flex;gap:6px}
    .hz3d .hz-cap{padding:6px 14px 12px;font-size:14.5px;line-height:1.55;min-height:44px}
    .hz3d .hz-cap b{color:#b03a2e}
    @media (max-width:640px){.hz3d canvas{aspect-ratio:4/3.4}.hz3d .hz-hint{display:none}
      .hz3d .hz-bar button{padding:6px 10px;font-size:13px}}
  </style>
  <canvas aria-label="毕昇泥活字印刷操作台 3D 模型，可拖动旋转"></canvas>
  <div class="hz-badge">毕昇泥活字 · 真 3D（示意复原）</div>
  <div class="hz-hint">拖动旋转 · 滚轮 / 双指缩放</div>
  <div class="hz-msg">正在加载活字印刷模型…</div>
  <div class="hz-bar" role="group" aria-label="活字印刷步骤"></div>
  <div class="hz-cap" aria-live="polite"></div>
</div>
<script>
(function () {
  'use strict';
  var MODEL_URL = __MODEL_URL__;
  var root = document.currentScript && document.currentScript.previousElementSibling;
  if (!root || !root.classList || !root.classList.contains('hz3d'))
    root = document.querySelector('.hz3d:not([data-hz-init])');
  if (!root || root.getAttribute('data-hz-init')) return;
  root.setAttribute('data-hz-init', '1');
  var canvas = root.querySelector('canvas'), msg = root.querySelector('.hz-msg'),
      bar = root.querySelector('.hz-bar'), cap = root.querySelector('.hz-cap');

  /* steps: cam=[theta,phi,dist,target], off={node:[x,y,z,rx,ry,rz]} */
  var STEPS = [
    { label: '泥活字', hi: ['type_blocks'],
      cap: '<b>泥活字</b>：北宋毕昇用胶泥刻成单字，火烧变硬。注意字面是<b>反字</b>——印到纸上才是正字。桌前散放的即是可移动的单字。',
      cam: [0.38, 0.92, 6.4, [-1.35, 0.15, 0.55]],
      off: { loose_type: [0, 0.38, 0, 0, 0.35, 0] } },
    { label: '排版', hi: ['tray_frame', 'type_blocks'],
      cap: '<b>排版</b>：按文稿把活字逐个排入铁框，竹片分行，压平版面。一版排成，即可开印。',
      cam: [0.16, 0.68, 6.9, [-1.25, 0.10, -0.30]],
      off: { loose_type: [0.45, 0.62, -0.85, 0, -0.15, 0] } },
    { label: '刷墨', hi: ['ink', 'type_blocks'],
      cap: '<b>刷墨</b>：蘸松烟墨，用宽刷在版面上来回刷匀，墨色浓淡决定印迹是否清晰。',
      cam: [0.48, 0.95, 6.6, [-1.05, 0.20, -0.30]],
      off: { ink_brush: [-3.20, 0.20, 0.83, 0, -0.55, 0] } },
    { label: '覆纸', hi: ['paper', 'tray_frame'],
      cap: '<b>覆纸</b>：把纸覆在刷好墨的版面上，轻轻压刷，使字迹转印到纸面。',
      cam: [0.34, 0.82, 6.9, [-1.15, 0.20, -0.25]],
      off: { paper: [-2.97, 0.42, -0.97, 0, 0.20, 0] } },
    { label: '揭印', hi: ['paper', 'printed_page'],
      cap: '<b>揭印</b>：揭下印好的纸，字迹清晰；一版可以多印，印完拆版，活字还能重新排版、反复使用。',
      cam: [0.45, 0.98, 7.4, [-0.45, 0.45, 0.10]],
      off: { paper: [-2.45, 1.15, -0.85, -0.50, 0.25, 0],
             printed_page: [0, 0.30, 0, -0.16, 0, 0] } },
    { label: '市井', hi: ['market_props', 'printed_page'],
      cap: '<b>市井</b>：印刷术让书籍便宜普及，书肆林立；张择端《清明上河图》画的正是汴京市井的繁华。',
      cam: [0.62, 1.05, 9.6, [0.15, 0.15, -0.10]],
      off: { printed_page: [0, 0.16, 0, 0, -0.12, 0] } }
  ];
  var ANIM_NODES = ['loose_type', 'ink_brush', 'paper', 'printed_page'];
  var OVERVIEW = { cam: [0.52, 1.02, 9.4, [0, 0.05, 0]], hi: [],
    cap: '一台泥活字印刷操作台：铁框字盘、散放的活字、墨砚与墨刷、揭起的印纸和印好的书页。点下方步骤，看它怎样印出一页书。' };

  /* ---------- small matrix / quaternion helpers (column-major) ---------- */
  function ident() { return new Float32Array([1,0,0,0, 0,1,0,0, 0,0,1,0, 0,0,0,1]); }
  function mul(a, b) {
    var o = new Float32Array(16);
    for (var c = 0; c < 4; c++) for (var r = 0; r < 4; r++) {
      var s = 0; for (var k = 0; k < 4; k++) s += a[k * 4 + r] * b[c * 4 + k];
      o[c * 4 + r] = s;
    }
    return o;
  }
  function perspective(fov, asp, near, far) {
    var f = 1 / Math.tan(fov / 2), o = new Float32Array(16);
    o[0] = f / asp; o[5] = f; o[10] = (far + near) / (near - far);
    o[11] = -1; o[14] = 2 * far * near / (near - far);
    return o;
  }
  function lookAt(eye, tgt) {
    var zx = eye[0] - tgt[0], zy = eye[1] - tgt[1], zz = eye[2] - tgt[2];
    var zl = Math.hypot(zx, zy, zz) || 1; zx /= zl; zy /= zl; zz /= zl;
    var xx = zz, xy = 0, xz = -zx;                    /* cross(up, z), up=(0,1,0) */
    var xl = Math.hypot(xx, xy, xz) || 1; xx /= xl; xy /= xl; xz /= xl;
    var yx = zy * xz - zz * xy, yy = zz * xx - zx * xz, yz = zx * xy - zy * xx;
    var o = ident();
    o[0] = xx; o[4] = xy; o[8] = xz;
    o[1] = yx; o[5] = yy; o[9] = yz;
    o[2] = zx; o[6] = zy; o[10] = zz;
    o[12] = -(xx * eye[0] + xy * eye[1] + xz * eye[2]);
    o[13] = -(yx * eye[0] + yy * eye[1] + yz * eye[2]);
    o[14] = -(zx * eye[0] + zy * eye[1] + zz * eye[2]);
    return o;
  }
  function qMul(a, b) {
    return [a[3] * b[0] + a[0] * b[3] + a[1] * b[2] - a[2] * b[1],
            a[3] * b[1] - a[0] * b[2] + a[1] * b[3] + a[2] * b[0],
            a[3] * b[2] + a[0] * b[1] - a[1] * b[0] + a[2] * b[3],
            a[3] * b[3] - a[0] * b[0] - a[1] * b[1] - a[2] * b[2]];
  }
  function qEuler(rx, ry, rz) {
    var qx = [Math.sin(rx / 2), 0, 0, Math.cos(rx / 2)],
        qy = [0, Math.sin(ry / 2), 0, Math.cos(ry / 2)],
        qz = [0, 0, Math.sin(rz / 2), Math.cos(rz / 2)];
    return qMul(qy, qMul(qx, qz));
  }
  function compose(pos, q) {
    var x = q[0], y = q[1], z = q[2], w = q[3], o = ident();
    o[0] = 1 - 2 * (y * y + z * z); o[1] = 2 * (x * y + z * w); o[2] = 2 * (x * z - y * w);
    o[4] = 2 * (x * y - z * w); o[5] = 1 - 2 * (x * x + z * z); o[6] = 2 * (y * z + x * w);
    o[8] = 2 * (x * z + y * w); o[9] = 2 * (y * z - x * w); o[10] = 1 - 2 * (x * x + y * y);
    o[12] = pos[0]; o[13] = pos[1]; o[14] = pos[2];
    return o;
  }

  /* ---------- GLB parsing (adapted from science b3d.js parseGLB) ---------- */
  function parseGLB(buf) {
    var dv = new DataView(buf);
    if (dv.getUint32(0, true) !== 0x46546C67) throw new Error('not a GLB file');
    var len = dv.getUint32(8, true), off = 12, json = null, bin = null;
    while (off < len) {
      var cl = dv.getUint32(off, true), ct = dv.getUint32(off + 4, true);
      var data = buf.slice(off + 8, off + 8 + cl);
      if (ct === 0x4E4F534A) json = JSON.parse(new TextDecoder().decode(data));
      else if (ct === 0x004E4942) bin = data;
      off += 8 + cl + ((cl % 4) ? 4 - cl % 4 : 0);
    }
    return { json: json, bin: bin };
  }
  function accessor(g, idx) {
    var acc = g.json.accessors[idx], bv = g.json.bufferViews[acc.bufferView];
    var comp = { 5121: Uint8Array, 5123: Uint16Array, 5125: Uint32Array,
                 5126: Float32Array }[acc.componentType];
    var n = { SCALAR: 1, VEC2: 2, VEC3: 3, VEC4: 4 }[acc.type];
    var start = (bv.byteOffset || 0) + (acc.byteOffset || 0);
    if (!bv.byteStride || bv.byteStride === comp.BYTES_PER_ELEMENT * n)
      return { data: new comp(g.bin, start, acc.count * n), n: n };
    var out = new comp(acc.count * n);
    for (var i = 0; i < acc.count; i++)
      out.set(new comp(g.bin, start + i * bv.byteStride, n), i * n);
    return { data: out, n: n };
  }

  /* ---------- WebGL setup ---------- */
  var gl = canvas.getContext('webgl', { antialias: true }) ||
           canvas.getContext('experimental-webgl');
  if (!gl) { msg.textContent = '此浏览器不支持 WebGL，无法显示 3D 模型。'; return; }
  var VS = 'attribute vec3 aPos;attribute vec3 aNrm;attribute vec2 aUv;' +
    'uniform mat4 uMVP;uniform mat4 uModel;varying vec3 vN;varying vec2 vUv;' +
    'void main(){vUv=aUv;vN=mat3(uModel)*aNrm;gl_Position=uMVP*vec4(aPos,1.0);}';
  var FS = 'precision mediump float;varying vec3 vN;varying vec2 vUv;' +
    'uniform sampler2D uTex;uniform vec4 uColor;uniform vec3 uEmissive;' +
    'uniform float uHasTex;uniform float uHi;uniform float uDim;' +
    'void main(){vec3 N=normalize(vN);if(!gl_FrontFacing)N=-N;' +
    'vec3 L=normalize(vec3(0.45,0.85,0.40));vec3 L2=normalize(vec3(-0.55,0.30,-0.45));' +
    'float diff=max(dot(N,L),0.0)*0.62+max(dot(N,L2),0.0)*0.20;' +
    'float hemi=0.30+0.18*(N.y*0.5+0.5);' +
    'vec4 base=uColor;if(uHasTex>0.5)base*=texture2D(uTex,vUv);' +
    'vec3 col=base.rgb*(hemi+diff)+uEmissive;' +
    'col=mix(col,col*vec3(1.10,1.02,0.86)+vec3(0.10,0.055,0.01),uHi);' +
    'gl_FragColor=vec4(col*uDim,base.a);}';
  function shader(type, src) {
    var s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s);
    if (!gl.getShaderParameter(s, gl.COMPILE_STATUS))
      throw new Error(gl.getShaderInfoLog(s));
    return s;
  }
  var prog = gl.createProgram();
  gl.attachShader(prog, shader(gl.VERTEX_SHADER, VS));
  gl.attachShader(prog, shader(gl.FRAGMENT_SHADER, FS));
  gl.linkProgram(prog); gl.useProgram(prog);
  var A = { pos: gl.getAttribLocation(prog, 'aPos'),
            nrm: gl.getAttribLocation(prog, 'aNrm'),
            uv: gl.getAttribLocation(prog, 'aUv') };
  var U = {};
  ['uMVP', 'uModel', 'uTex', 'uColor', 'uEmissive', 'uHasTex', 'uHi', 'uDim']
    .forEach(function (k) { U[k] = gl.getUniformLocation(prog, k); });
  gl.enable(gl.DEPTH_TEST); gl.enable(gl.CULL_FACE); gl.frontFace(gl.CCW);
  var extUint = gl.getExtension('OES_element_index_uint');
  var aniso = gl.getExtension('EXT_texture_filter_anisotropic');

  function makeTexture(g, texIdx) {
    var tex = gl.createTexture();
    gl.bindTexture(gl.TEXTURE_2D, tex);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 1, 1, 0, gl.RGBA,
                  gl.UNSIGNED_BYTE, new Uint8Array([200, 180, 150, 255]));
    var t = g.json.textures[texIdx], src = g.json.images[t.source];
    var bv = g.json.bufferViews[src.bufferView];
    var bytes = new Uint8Array(g.bin, bv.byteOffset || 0, bv.byteLength);
    var url = URL.createObjectURL(new Blob([bytes],
      { type: src.mimeType || 'image/jpeg' }));
    var img = new Image();
    img.onload = function () {
      gl.bindTexture(gl.TEXTURE_2D, tex);
      gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, false);   /* glTF UV origin */
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, img);
      var pot = (img.width & (img.width - 1)) === 0 &&
                (img.height & (img.height - 1)) === 0;
      if (pot) {
        gl.generateMipmap(gl.TEXTURE_2D);
        gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER,
                         gl.LINEAR_MIPMAP_LINEAR);
        gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.REPEAT);
        gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.REPEAT);
        if (aniso) gl.texParameterf(gl.TEXTURE_2D,
          aniso.TEXTURE_MAX_ANISOTROPY_EXT,
          Math.min(8, gl.getParameter(aniso.MAX_TEXTURE_MAX_ANISOTROPY_EXT)));
      } else {
        gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR);
        gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE);
        gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
      }
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
      URL.revokeObjectURL(url);
    };
    img.src = url;
    return tex;
  }

  var sceneRoots = [], texCache = {};
  function buildScene(g) {
    function buffer(data, target) {
      var b = gl.createBuffer();
      gl.bindBuffer(target, b); gl.bufferData(target, data, gl.STATIC_DRAW);
      return b;
    }
    function buildNode(ni) {
      var nd = g.json.nodes[ni];
      var node = { name: nd.name || '', children: [],
                   pos: nd.translation || [0, 0, 0],
                   quat: nd.rotation || [0, 0, 0, 1], prims: [] };
      if (nd.mesh !== undefined) {
        g.json.meshes[nd.mesh].primitives.forEach(function (p) {
          var pos = accessor(g, p.attributes.POSITION),
              nrm = accessor(g, p.attributes.NORMAL),
              uv = accessor(g, p.attributes.TEXCOORD_0),
              idx = accessor(g, p.indices);
          var md = g.json.materials[p.material] || {};
          var pbr = md.pbrMetallicRoughness || {};
          var tex = null;
          if (pbr.baseColorTexture) {
            var ti = pbr.baseColorTexture.index;
            if (!texCache[ti]) texCache[ti] = makeTexture(g, ti);
            tex = texCache[ti];
          }
          node.prims.push({
            pos: buffer(pos.data, gl.ARRAY_BUFFER),
            nrm: buffer(nrm.data, gl.ARRAY_BUFFER),
            uv: buffer(uv.data, gl.ARRAY_BUFFER),
            idx: buffer(idx.data, gl.ELEMENT_ARRAY_BUFFER),
            count: idx.data.length,
            idxType: idx.data instanceof Uint32Array
              ? (extUint ? gl.UNSIGNED_INT : gl.UNSIGNED_SHORT)
              : gl.UNSIGNED_SHORT,
            color: pbr.baseColorFactor || [1, 1, 1, 1],
            emissive: md.emissiveFactor || [0, 0, 0],
            tex: tex, doubleSided: !!md.doubleSided
          });
        });
      }
      (nd.children || []).forEach(function (ci) {
        node.children.push(buildNode(ci));
      });
      return node;
    }
    return (g.json.scenes[g.json.scene || 0].nodes || []).map(buildNode);
  }

  /* ---------- state: camera + node offsets, tweened per step ---------- */
  var cam = { theta: OVERVIEW.cam[0], phi: OVERVIEW.cam[1],
              dist: OVERVIEW.cam[2], target: OVERVIEW.cam[3].slice() };
  var offsets = {};
  ANIM_NODES.forEach(function (n) { offsets[n] = [0, 0, 0, 0, 0, 0]; });
  var highlight = [], stepIdx = -1, autoRotate = true, tween = null;

  function effectiveOffsets(now) {
    var out = {};
    ANIM_NODES.forEach(function (n) { out[n] = offsets[n].slice(); });
    var amp = tween ? tween.progress : 1;
    if (stepIdx === 2) {                       /* 刷墨: brush sweeps the bed */
      var s = Math.sin(now / 430);
      out.ink_brush[2] += s * 0.66 * amp;
      out.ink_brush[3] += s * 0.05 * amp;
    }
    if (stepIdx === 4) {                       /* 揭印: sheet breathes */
      out.paper[1] += Math.sin(now / 650) * 0.045 * amp;
      out.paper[5] += Math.sin(now / 820) * 0.02 * amp;
    }
    return out;
  }
  function snapshot(now) {
    return { cam: { theta: cam.theta, phi: cam.phi, dist: cam.dist,
                    target: cam.target.slice() },
             off: effectiveOffsets(now) };
  }
  function goTo(view, idx) {
    var now = performance.now(), from = snapshot(now);
    var to = { cam: { theta: view.cam[0], phi: view.cam[1], dist: view.cam[2],
                      target: view.cam[3].slice() }, off: {} };
    ANIM_NODES.forEach(function (n) {
      to.off[n] = (view.off && view.off[n]) ? view.off[n].slice()
                                            : [0, 0, 0, 0, 0, 0];
    });
    /* keep azimuth continuous (no long way round) */
    while (to.cam.theta - from.cam.theta > Math.PI) to.cam.theta -= 2 * Math.PI;
    while (to.cam.theta - from.cam.theta < -Math.PI) to.cam.theta += 2 * Math.PI;
    tween = { from: from, to: to, t0: now, dur: 1050, progress: 0 };
    highlight = view.hi || [];
    stepIdx = idx;
    cap.innerHTML = view.cap;
    Array.prototype.forEach.call(bar.querySelectorAll('button[data-step]'),
      function (b) {
        var on = +b.getAttribute('data-step') === idx;
        b.classList.toggle('on', on);
        b.setAttribute('aria-pressed', on ? 'true' : 'false');
      });
  }
  function tickTween(now) {
    if (!tween) return;
    var t = Math.min(1, (now - tween.t0) / tween.dur);
    var e = t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
    tween.progress = e;
    var f = tween.from, o = tween.to;
    cam.theta = f.cam.theta + (o.cam.theta - f.cam.theta) * e;
    cam.phi = f.cam.phi + (o.cam.phi - f.cam.phi) * e;
    cam.dist = f.cam.dist + (o.cam.dist - f.cam.dist) * e;
    for (var i = 0; i < 3; i++)
      cam.target[i] = f.cam.target[i] + (o.cam.target[i] - f.cam.target[i]) * e;
    ANIM_NODES.forEach(function (n) {
      for (var j = 0; j < 6; j++)
        offsets[n][j] = f.off[n][j] + (o.off[n][j] - f.off[n][j]) * e;
    });
    if (t >= 1) tween = null;
  }

  /* ---------- step buttons ---------- */
  STEPS.forEach(function (st, i) {
    var b = document.createElement('button');
    b.type = 'button'; b.textContent = (i + 1) + ' ' + st.label;
    b.setAttribute('data-step', i); b.setAttribute('aria-pressed', 'false');
    b.addEventListener('click', function () { autoRotate = false; goTo(st, i); });
    bar.appendChild(b);
  });
  var nav = document.createElement('span'); nav.className = 'hz-nav';
  [['‹ 上一步', -1], ['下一步 ›', 1], ['全景', 0]].forEach(function (spec) {
    var b = document.createElement('button');
    b.type = 'button'; b.textContent = spec[0];
    b.addEventListener('click', function () {
      autoRotate = false;
      if (spec[1] === 0) { goTo(OVERVIEW, -1); return; }
      var n = Math.max(0, Math.min(STEPS.length - 1, stepIdx + spec[1]));
      goTo(STEPS[n], n);
    });
    nav.appendChild(b);
  });
  bar.appendChild(nav);
  cap.innerHTML = OVERVIEW.cap;

  /* ---------- pointer: drag rotate, wheel / pinch zoom ---------- */
  var pointers = {}, pinchDist = 0;
  function finishTween() {          /* snap to step pose before manual orbit */
    if (!tween) return;
    cam.theta = tween.to.cam.theta; cam.phi = tween.to.cam.phi;
    cam.dist = tween.to.cam.dist; cam.target = tween.to.cam.target.slice();
    ANIM_NODES.forEach(function (n) { offsets[n] = tween.to.off[n].slice(); });
    tween = null;
  }
  canvas.addEventListener('pointerdown', function (e) {
    autoRotate = false; finishTween();
    pointers[e.pointerId] = [e.clientX, e.clientY];
    canvas.setPointerCapture(e.pointerId);
    if (Object.keys(pointers).length === 2) {
      var p = Object.values(pointers);
      pinchDist = Math.hypot(p[0][0] - p[1][0], p[0][1] - p[1][1]);
    }
  });
  canvas.addEventListener('pointermove', function (e) {
    if (!pointers[e.pointerId]) return;
    var prev = pointers[e.pointerId];
    pointers[e.pointerId] = [e.clientX, e.clientY];
    var ids = Object.keys(pointers);
    if (ids.length === 2) {
      var p = Object.values(pointers);
      var d = Math.hypot(p[0][0] - p[1][0], p[0][1] - p[1][1]);
      if (pinchDist > 0)
        cam.dist = Math.max(3.2, Math.min(15, cam.dist * pinchDist / d));
      pinchDist = d;
    } else {
      cam.theta -= (e.clientX - prev[0]) * 0.006;
      cam.phi = Math.max(0.22, Math.min(1.45,
                                         cam.phi - (e.clientY - prev[1]) * 0.005));
    }
  });
  function endPointer(e) { delete pointers[e.pointerId]; pinchDist = 0; }
  canvas.addEventListener('pointerup', endPointer);
  canvas.addEventListener('pointercancel', endPointer);
  canvas.addEventListener('wheel', function (e) {
    e.preventDefault(); autoRotate = false; finishTween();
    cam.dist = Math.max(3.2, Math.min(15,
      cam.dist * (1 + Math.sign(e.deltaY) * 0.09)));
  }, { passive: false });

  /* ---------- render loop ---------- */
  var visible = true;
  if (window.IntersectionObserver)
    new IntersectionObserver(function (en) { visible = en[0].isIntersecting; })
      .observe(root);
  function resize() {
    var dpr = Math.min(window.devicePixelRatio || 1, 3);
    var w = Math.round(canvas.clientWidth * dpr),
        h = Math.round(canvas.clientHeight * dpr);
    if (w && h && (canvas.width !== w || canvas.height !== h)) {
      canvas.width = w; canvas.height = h;
    }
  }
  function drawNode(node, parentM, vp, eff, parentHi) {
    var off = eff[node.name] || [0, 0, 0, 0, 0, 0];
    var pos = [node.pos[0] + off[0], node.pos[1] + off[1], node.pos[2] + off[2]];
    var quat = qMul(qEuler(off[3], off[4], off[5]), node.quat);
    var model = mul(parentM, compose(pos, quat));
    var hi = parentHi || highlight.indexOf(node.name) >= 0;
    var dim = (!highlight.length || hi ||
               node.name === 'ground' || node.name === 'table') ? 1 : 0.76;
    var mvp = mul(vp, model);
    node.prims.forEach(function (p) {
      gl.uniformMatrix4fv(U.uMVP, false, mvp);
      gl.uniformMatrix4fv(U.uModel, false, model);
      gl.uniform4fv(U.uColor, p.color);
      gl.uniform3fv(U.uEmissive, p.emissive);
      gl.uniform1f(U.uHi, hi ? 1 : 0);
      gl.uniform1f(U.uDim, dim);
      gl.uniform1f(U.uHasTex, p.tex ? 1 : 0);
      if (p.tex) {
        gl.activeTexture(gl.TEXTURE0);
        gl.bindTexture(gl.TEXTURE_2D, p.tex);
        gl.uniform1i(U.uTex, 0);
      }
      [[A.pos, p.pos, 3], [A.nrm, p.nrm, 3], [A.uv, p.uv, 2]]
        .forEach(function (spec) {
          gl.bindBuffer(gl.ARRAY_BUFFER, spec[1]);
          gl.enableVertexAttribArray(spec[0]);
          gl.vertexAttribPointer(spec[0], spec[2], gl.FLOAT, false, 0, 0);
        });
      gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, p.idx);
      if (p.doubleSided) gl.disable(gl.CULL_FACE);
      gl.drawElements(gl.TRIANGLES, p.count, p.idxType, 0);
      if (p.doubleSided) gl.enable(gl.CULL_FACE);
    });
    node.children.forEach(function (c) { drawNode(c, model, vp, eff, hi); });
  }
  function frame(now) {
    requestAnimationFrame(frame);
    if (!visible || !sceneRoots.length) return;
    resize();
    tickTween(now);
    if (autoRotate && !tween) cam.theta += 0.0016;
    var w = canvas.width, h = canvas.height;
    gl.viewport(0, 0, w, h);
    gl.clearColor(0.965, 0.93, 0.845, 1);
    gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    var aspect = w / h;
    var dist = cam.dist * (aspect < 1.25
      ? Math.min(1.85, 1.25 / Math.max(aspect, 0.55)) : 1);
    var eye = [cam.target[0] + dist * Math.sin(cam.phi) * Math.sin(cam.theta),
               cam.target[1] + dist * Math.cos(cam.phi),
               cam.target[2] + dist * Math.sin(cam.phi) * Math.cos(cam.theta)];
    var vp = mul(perspective(0.66, aspect, 0.1, 80), lookAt(eye, cam.target));
    var eff = effectiveOffsets(now);
    sceneRoots.forEach(function (n) { drawNode(n, ident(), vp, eff, false); });
  }
  requestAnimationFrame(frame);

  fetch(MODEL_URL)
    .then(function (r) {
      if (!r.ok) throw new Error('HTTP ' + r.status);
      return r.arrayBuffer();
    })
    .then(function (buf) {
      sceneRoots = buildScene(parseGLB(buf));
      msg.style.display = 'none';
    })
    .catch(function (err) {
      msg.textContent = '3D 模型加载失败（' + err.message + '）。' +
        '请通过网站页面打开本课，不要直接打开本地文件。';
    });
})();
</script>
"""


def stage_html(model_url="assets/models/huozi.glb"):
    """Self-contained 活字印刷 3D stage fragment for lesson14.

    model_url is fetched relative to the lesson page; the default matches
    the repo layout (assets/models/huozi.glb next to assets/img/).
    """
    return _FRAGMENT.replace("__MODEL_URL__", json.dumps(model_url))
