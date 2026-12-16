window.B3D = (function () {
  'use strict';
  var D2R = Math.PI / 180;

  /* ---------- GLB 解析 ---------- */
  function parseGLB(buf) {
    var dv = new DataView(buf);
    if (dv.getUint32(0, true) !== 0x46546C67) throw new Error('not glb');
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

  function accessorData(g, idx) {
    var acc = g.json.accessors[idx], bv = g.json.bufferViews[acc.bufferView];
    var comp = { 5120: Int8Array, 5121: Uint8Array, 5122: Int16Array, 5123: Uint16Array, 5125: Uint32Array, 5126: Float32Array }[acc.componentType];
    var n = { SCALAR: 1, VEC2: 2, VEC3: 3, VEC4: 4, MAT4: 16 }[acc.type];
    var start = (bv.byteOffset || 0) + (acc.byteOffset || 0);
    var stride = bv.byteStride || 0;
    if (!stride || stride === comp.BYTES_PER_ELEMENT * n) {
      return { data: new comp(g.bin, start, acc.count * n), n: n, count: acc.count };
    }
    var out = new comp(acc.count * n);
    for (var i = 0; i < acc.count; i++) {
      var src = new comp(g.bin, start + i * stride, n);
      out.set(src, i * n);
    }
    return { data: out, n: n, count: acc.count };
  }

  function texture(g, ti) {
    if (ti === undefined || ti === null) return null;
    var t = g.json.textures[ti], src = g.json.images[t.source];
    var bv = g.json.bufferViews[src.bufferView];
    var bytes = new Uint8Array(g.bin, bv.byteOffset || 0, bv.byteLength);
    var blob = new Blob([bytes], { type: src.mimeType || 'image/jpeg' });
    var tex = new THREE.TextureLoader().load(URL.createObjectURL(blob));
    tex.colorSpace = THREE.SRGBColorSpace;
    var s = t.sampler !== undefined ? g.json.samplers[t.sampler] : null;
    if (s) {
      tex.wrapS = s.wrapS === 33071 ? THREE.ClampToEdgeWrapping : THREE.RepeatWrapping;
      tex.wrapT = s.wrapT === 33071 ? THREE.ClampToEdgeWrapping : THREE.RepeatWrapping;
    }
    tex.flipY = false;
    tex.needsUpdate = true;
    return tex;
  }

  function material(g, mi) {
    var md = g.json.materials[mi] || {};
    var pbr = md.pbrMetallicRoughness || {};
    var m = new THREE.MeshStandardMaterial({
      color: pbr.baseColorFactor ? new THREE.Color(pbr.baseColorFactor[0], pbr.baseColorFactor[1], pbr.baseColorFactor[2]) : 0xffffff,
      metalness: pbr.metallicFactor !== undefined ? pbr.metallicFactor : 0,
      roughness: pbr.roughnessFactor !== undefined ? pbr.roughnessFactor : 0.8,
      transparent: md.alphaMode === 'BLEND',
      opacity: pbr.baseColorFactor ? pbr.baseColorFactor[3] : 1,
      side: md.doubleSided ? THREE.DoubleSide : THREE.FrontSide
    });
    if (pbr.baseColorTexture) m.map = texture(g, pbr.baseColorTexture.index);
    if (pbr.metallicRoughnessTexture) {
      var t = texture(g, pbr.metallicRoughnessTexture.index);
      t.colorSpace = THREE.NoColorSpace;
      m.roughnessMap = t; m.metalnessMap = t;
    }
    if (md.emissiveFactor) {
      m.emissive = new THREE.Color(md.emissiveFactor[0], md.emissiveFactor[1], md.emissiveFactor[2]);
      var es = md.extensions && md.extensions.KHR_materials_emissive_strength;
      if (es) m.emissiveIntensity = es.emissiveStrength;
    }
    if (md.alphaMode === 'BLEND') m.depthWrite = false;
    if (md.name) m.name = md.name;
    return m;
  }

  function mesh(g, mi) {
    var mdef = g.json.meshes[mi], group = new THREE.Group();
    mdef.primitives.forEach(function (p) {
      var geo = new THREE.BufferGeometry();
      ['POSITION', 'NORMAL', 'TEXCOORD_0', 'COLOR_0'].forEach(function (k) {
        if (p.attributes[k] === undefined) return;
        var a = accessorData(g, p.attributes[k]);
        var name = k === 'POSITION' ? 'position' : (k === 'NORMAL' ? 'normal' : (k === 'COLOR_0' ? 'color' : 'uv'));
        geo.setAttribute(name, new THREE.BufferAttribute(a.data, a.n));
      });
      if (p.indices !== undefined) {
        var ia = accessorData(g, p.indices);
        geo.setIndex(new THREE.BufferAttribute(ia.data, 1));
      }
      if (!geo.attributes.normal) geo.computeVertexNormals();
      var mtl = p.material !== undefined ? material(g, p.material) : new THREE.MeshStandardMaterial({ color: 0xcccccc });
      if (geo.attributes.color) mtl.vertexColors = true;   /* 分层设色等顶点色烘焙 */
      var node = new THREE.Mesh(geo, mtl);
      node.name = mdef.name || ('mesh' + mi);
      node.userData.prim = p;
      group.add(node);
    });
    return group;
  }

  var nodeObjs = {};
  function build(g) {
    nodeObjs = {};
    var root = new THREE.Group();
    var scene = g.json.scenes[g.json.scene || 0];
    (scene.nodes || []).forEach(function (ni) { root.add(node(g, ni)); });
    root.userData.nodeObjs = nodeObjs;
    return root;
  }

  /* glTF 动画采样（线性插值；旋转用四元数 slerp） */
  function animation(g, root, name) {
    var anims = g.json.animations || [];
    var anim = null;
    for (var i = 0; i < anims.length; i++)
      if (!name || anims[i].name === name) { anim = anims[i]; break; }
    if (!anim) return null;
    var objs = root.userData.nodeObjs || {};
    var tracks = [], duration = 0;
    anim.channels.forEach(function (ch) {
      var obj = objs[ch.target.node];
      if (!obj) return;
      var smp = anim.samplers[ch.sampler];
      var times = accessorData(g, smp.input).data;
      var vals = accessorData(g, smp.output);
      duration = Math.max(duration, times[times.length - 1]);
      tracks.push({ obj: obj, path: ch.target.path, times: times,
                    data: vals.data, n: vals.n });
    });
    function sample(tr, t) {
      var times = tr.times, last = times.length - 1;
      if (t <= times[0]) return 0;
      if (t >= times[last]) return last;
      var lo = 0, hi = last;
      while (hi - lo > 1) { var mid = (lo + hi) >> 1;
        if (times[mid] <= t) lo = mid; else hi = mid; }
      return lo;
    }
    var qa = new THREE.Quaternion(), qb = new THREE.Quaternion();
    function setTime(t) {
      t = Math.max(0, Math.min(duration, t));
      tracks.forEach(function (tr) {
        var k = sample(tr, t), k2 = Math.min(k + 1, tr.times.length - 1);
        var span = tr.times[k2] - tr.times[k];
        var f = span > 0 ? (t - tr.times[k]) / span : 0;
        var a = k * tr.n, b = k2 * tr.n, d = tr.data;
        if (tr.path === 'rotation') {
          qa.set(d[a], d[a + 1], d[a + 2], d[a + 3]);
          qb.set(d[b], d[b + 1], d[b + 2], d[b + 3]);
          qa.slerp(qb, f);
          tr.obj.quaternion.copy(qa);
        } else {
          var v = tr.path === 'translation' ? tr.obj.position : tr.obj.scale;
          v.set(d[a] + (d[b] - d[a]) * f,
                d[a + 1] + (d[b + 1] - d[a + 1]) * f,
                d[a + 2] + (d[b + 2] - d[a + 2]) * f);
        }
      });
    }
    return { duration: duration, setTime: setTime, name: anim.name };
  }

  function node(g, ni) {
    var nd = g.json.nodes[ni], obj;
    if (nd.mesh !== undefined) obj = mesh(g, nd.mesh);
    else obj = new THREE.Group();
    if (nd.name) obj.name = nd.name;
    nodeObjs[ni] = obj;
    if (nd.translation) obj.position.fromArray(nd.translation);
    if (nd.rotation) obj.quaternion.fromArray(nd.rotation);
    if (nd.scale) obj.scale.fromArray(nd.scale);
    (nd.children || []).forEach(function (ci) { obj.add(node(g, ci)); });
    return obj;
  }

  function load(dataUrl, cb) {
    var b64 = dataUrl.indexOf('base64,') >= 0 ? dataUrl.split('base64,')[1] : dataUrl;
    var bin = atob(b64), arr = new Uint8Array(bin.length);
    for (var i = 0; i < bin.length; i++) arr[i] = bin.charCodeAt(i);
    var g = parseGLB(arr.buffer);
    cb(build(g), g);
  }

  /* ---------- 场景 ---------- */
  function make(container, opts) {
    opts = opts || {};
    var isCv = container.tagName === 'CANVAS';
    var W = (isCv ? (container.clientWidth || container.parentNode.clientWidth) : container.clientWidth) || 800;
    var H = (isCv ? (container.clientHeight || container.parentNode.clientHeight) : container.clientHeight) || 460;
    var renderer = new THREE.WebGLRenderer({ canvas: isCv ? container : undefined, antialias: true, alpha: true, preserveDrawingBuffer: true });
    renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 2));
    renderer.setSize(W, H);
    renderer.outputColorSpace = THREE.SRGBColorSpace;
    renderer.toneMapping = THREE.ACESFilmicToneMapping;
    renderer.toneMappingExposure = opts.exposure || 1.05;
    if (!isCv) container.appendChild(renderer.domElement);

    var scene = new THREE.Scene();
    var camera = new THREE.PerspectiveCamera(opts.fov || 38, W / H, 0.1, 200);
    camera.position.set(0, 0.4, 3.2);

    var hemi = new THREE.HemisphereLight(0xe4f2ff, 0x3b2f1e, 1.35);
    scene.add(hemi);
    var key = new THREE.DirectionalLight(0xfff2dc, 1.35); key.position.set(3, 2.4, 4); scene.add(key);
    var fill = new THREE.DirectionalLight(0x9fd0ff, 0.85); fill.position.set(-4, -1, -3); scene.add(fill);
    scene.add(new THREE.AmbientLight(0xffffff, 0.85));

    var target = new THREE.Vector3(0, 0, 0), radius = 2.4;
    var spherical = { theta: 0.7, phi: 1.2, dist: 4.2 };
    var auto = opts.autoRotate !== false, autoSpeed = 0.0035;
    var damping = 0.12, cur = { theta: spherical.theta, phi: spherical.phi, dist: spherical.dist };

    function apply() {
      camera.position.set(
        Math.sin(cur.phi) * Math.sin(cur.theta),
        Math.cos(cur.phi),
        Math.sin(cur.phi) * Math.cos(cur.theta)
      ).multiplyScalar(cur.dist);
      camera.lookAt(target);
    }

    var drag = false, lx = 0, ly = 0;
    function down(e) { drag = true; var p = e.touches ? e.touches[0] : e; lx = p.clientX; ly = p.clientY; }
    function move(e) {
      if (!drag) return;
      var p = e.touches ? e.touches[0] : e;
      var dx = p.clientX - lx, dy = p.clientY - ly; lx = p.clientX; ly = p.clientY;
      spherical.theta -= dx * 0.006;
      spherical.phi = Math.max(0.18, Math.min(Math.PI - 0.18, spherical.phi - dy * 0.005));
      if (e.cancelable) e.preventDefault();
    }
    function up() { drag = false; }
    renderer.domElement.addEventListener('pointerdown', down);
    window.addEventListener('pointermove', move);
    window.addEventListener('pointerup', up);
    renderer.domElement.addEventListener('wheel', function (e) {
      spherical.dist = Math.max(1.4, Math.min(10, spherical.dist * (1 + Math.sign(e.deltaY) * 0.08)));
      e.preventDefault();
    }, { passive: false });

    /* 选中/热点 */
    var ray = new THREE.Raycaster(), pointer = new THREE.Vector2();
    var hoverables = [];
    function pick(e) {
      var r = renderer.domElement.getBoundingClientRect();
      pointer.x = ((e.clientX - r.left) / r.width) * 2 - 1;
      pointer.y = -((e.clientY - r.top) / r.height) * 2 + 1;
      ray.setFromCamera(pointer, camera);
      var hits = ray.intersectObjects(hoverables.length ? hoverables : scene.children, true);
      return hits.length ? hits[0].object : null;
    }
    if (opts.onPick) {
      renderer.domElement.addEventListener('click', function (ev) {
        var o = pick(ev);
        if (o) opts.onPick(o);
      });
    }

    var api = {
      scene: scene, camera: camera, renderer: renderer,
      add: function (obj) { scene.add(obj); return obj; },
      target: function (v) { target.set(v[0], v[1], v[2]); apply(); },
      view: function (v) { if (v.radius) radius = v.radius; if (v.theta !== undefined) spherical.theta = v.theta;
        if (v.phi !== undefined) spherical.phi = v.phi; if (v.dist) spherical.dist = v.dist; },
      rotateTo: function (t, p) { spherical.theta = t; if (p !== undefined) spherical.phi = p; },
      setAuto: function (b) { auto = b; },
      pause: function (b) { api._paused = b; },
      renderer: renderer,
      resize: function () {
        var w = isCv ? (container.clientWidth || container.parentNode.clientWidth) : container.clientWidth;
        var h = isCv ? (container.clientHeight || container.parentNode.clientHeight) : container.clientHeight;
        if (!w || !h) return;
        renderer.setSize(w, h); camera.aspect = w / h; camera.updateProjectionMatrix();
      },
      dispose: function () { scene.traverse(function (o) { if (o.geometry) o.geometry.dispose(); }); renderer.dispose(); },
      _paused: false
    };

    var clock = new THREE.Clock();
    function loop() {
      requestAnimationFrame(loop);
      if (api._paused) return;
      if (auto && !drag) spherical.theta += autoSpeed;
      cur.theta += (spherical.theta - cur.theta) * damping;
      cur.phi += (spherical.phi - cur.phi) * damping;
      cur.dist += (spherical.dist - cur.dist) * damping;
      apply();
      if (opts.onFrame) opts.onFrame(clock.getElapsedTime(), api);
      renderer.render(scene, camera);
    }
    loop();
    return api;
  }

  function clouds(texUrl, radius, seg) {
    var t = new THREE.TextureLoader().load(texUrl);
    t.colorSpace = THREE.SRGBColorSpace;
    var m = new THREE.ShaderMaterial({
      transparent: true, depthWrite: false, side: THREE.FrontSide,
      uniforms: { uTex: { value: t }, uLight: { value: new THREE.Vector3(0.6, 0.35, 0.72) } },
      vertexShader: 'varying vec2 vUv; varying vec3 vN; void main(){ vUv=uv; vN=normalize(normalMatrix*normal); gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0);}',
      fragmentShader: 'uniform sampler2D uTex; uniform vec3 uLight; varying vec2 vUv; varying vec3 vN; void main(){ vec4 c=texture2D(uTex,vUv); float a=c.a*0.62; if(a<0.04) discard; gl_FragColor=vec4(vec3(0.985,0.992,1.0), a);}'
    });
    var mesh = new THREE.Mesh(new THREE.SphereGeometry(radius || 1.015, seg || 96, 48), m);
    mesh.name = 'CloudShell';
    return mesh;
  }

  function grid(radius, color) {
    var pts = [], seg = 96, R = radius || 1.005;
    for (var m = 0; m < 12; m++) {
      var a = m * Math.PI / 6;
      for (var i = 0; i < seg; i++) {
        var t0 = i / seg * Math.PI * 2, t1 = (i + 1) / seg * Math.PI * 2;
        pts.push(R * Math.sin(t0) * Math.cos(a), R * Math.cos(t0), R * Math.sin(t0) * Math.sin(a));
        pts.push(R * Math.sin(t1) * Math.cos(a), R * Math.cos(t1), R * Math.sin(t1) * Math.sin(a));
      }
    }
    for (var k = 1; k < 6; k++) {
      var lat = Math.PI * k / 6, y = R * Math.cos(lat), rr = R * Math.sin(lat);
      for (var j = 0; j < seg; j++) {
        var b0 = j / seg * Math.PI * 2, b1 = (j + 1) / seg * Math.PI * 2;
        pts.push(rr * Math.cos(b0), y, rr * Math.sin(b0));
        pts.push(rr * Math.cos(b1), y, rr * Math.sin(b1));
      }
    }
    var g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute(pts, 3));
    var m = new THREE.LineBasicMaterial({ color: color || 0x9fd0ff, transparent: true, opacity: 0.38, depthWrite: false });
    var l = new THREE.LineSegments(g, m); l.name = 'Grid';
    return l;
  }

  /* 星场：圆盘 + 光晕 */
  function stars(count, rMin, rMax, thickness) {
    var g = new THREE.BufferGeometry(), pos = [], col = [], rnd = Math.random;
    for (var i = 0; i < count; i++) {
      var r = rMin + Math.pow(rnd(), 0.6) * (rMax - rMin);
      var a = rnd() * Math.PI * 2;
      pos.push(r * Math.cos(a), (rnd() - 0.5) * thickness * (1 - r / rMax), r * Math.sin(a));
      var c = 0.65 + rnd() * 0.35, warm = rnd() > 0.5;
      col.push(c, warm ? c * 0.92 : c * 0.96, warm ? c * 0.78 : 1.0);
    }
    g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
    g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3));
    var m = new THREE.PointsMaterial({ size: 0.035, vertexColors: true, transparent: true, opacity: 0.9,
      blending: THREE.AdditiveBlending, depthWrite: false, sizeAttenuation: true });
    var p = new THREE.Points(g, m); p.name = 'Stars';
    return p;
  }

  /* 粒子锥（彗尾） */
  function tail(count, len) {
    var g = new THREE.BufferGeometry(), pos = [], col = [];
    for (var i = 0; i < count; i++) {
      var t = Math.pow(Math.random(), 1.6);
      var spread = 0.10 + t * 0.9;
      var x = t * len, y = (Math.random() - 0.5) * spread, z = (Math.random() - 0.5) * spread;
      pos.push(x, y, z);
      var c = 0.55 + (1 - t) * 0.45;
      col.push(0.75 * c, 0.86 * c, 1.0 * c);
    }
    g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
    g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3));
    var m = new THREE.PointsMaterial({ size: 0.05, vertexColors: true, transparent: true, opacity: 0.75,
      blending: THREE.AdditiveBlending, depthWrite: false });
    var p = new THREE.Points(g, m); p.name = 'CometTail';
    return p;
  }

  /* 大气辉光（Fresnel 壳层） */
  function atmosphere(radius, color) {
    var m = new THREE.ShaderMaterial({
      transparent: true, blending: THREE.AdditiveBlending, side: THREE.BackSide, depthWrite: false,
      uniforms: { uColor: { value: new THREE.Color(color || 0x69b7ff) } },
      vertexShader: 'varying vec3 vN; void main(){ vN=normalize(normalMatrix*normal); gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0);}',
      fragmentShader: 'varying vec3 vN; uniform vec3 uColor; void main(){ float f=pow(0.72-dot(vN,vec3(0,0,1)),3.0); gl_FragColor=vec4(uColor,f*0.45);}'
    });
    var g = new THREE.SphereGeometry(radius, 64, 32);
    return new THREE.Mesh(g, m);
  }

  return { load: load, make: make, animation: animation, atmosphere: atmosphere, clouds: clouds, stars: stars, tail: tail, grid: grid, parseGLB: parseGLB, D2R: D2R, util: {} };
})();

