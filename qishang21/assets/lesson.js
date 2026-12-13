(function () {
  'use strict';
  var L = window.LESSON || {};
  var canvas = document.getElementById('canvas');
  var viewport = document.getElementById('viewport');
  var current = 0;
  var PAGE_COUNT = 6;
  var MAP_META = {
    china: { src: '../assets/img/map-china.jpg', bounds: [70, 3, 140, 55], size: [2400, 1783] },
    eurasia: { src: '../assets/img/map-eurasia.jpg', bounds: [-15, -15, 150, 75], size: [2400, 1309] }
  };
  var mapState = { active: 0, routeKey: null, routePos: null, activePoint: 0 };
  var UNIT_COLOR = getComputedStyle(canvas).getPropertyValue('--unit').trim() || '#A8402D';
  var PHYS_LABELS = {
    china: [
      { t: '黄河', at: [106.0, 36.5], s: 20 },
      { t: '长江', at: [112.0, 30.6], s: 20 },
      { t: '关中', at: [107.6, 33.4], s: 15 },
      { t: '江东', at: [119.2, 31.2], s: 15 }
    ],
    eurasia: [
      { t: '欧洲', at: [22, 50], s: 20 },
      { t: '地中海', at: [19, 35], s: 16 },
      { t: '西亚', at: [46, 33], s: 18 },
      { t: '中亚', at: [66, 43], s: 18 },
      { t: '西域', at: [84, 41.5], s: 15 },
      { t: '南海', at: [113, 14], s: 18 },
      { t: '印度洋', at: [80, 2.5], s: 18 }
    ]
  };

  function $(s, root) { return (root || document).querySelector(s); }
  function $$(s, root) { return Array.prototype.slice.call((root || document).querySelectorAll(s)); }
  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c];
    });
  }
  function svgEl(tag, attrs, parent) {
    var n = document.createElementNS('http://www.w3.org/2000/svg', tag);
    for (var k in attrs) if (attrs[k] !== undefined && attrs[k] !== null) n.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(n);
    return n;
  }

  function fitCanvas() {
    var s = Math.min(window.innerWidth / 1920, window.innerHeight / 1080);
    canvas.style.transform = 'scale(' + s + ')';
    canvas.style.left = Math.max(0, (window.innerWidth - 1920 * s) / 2) + 'px';
    canvas.style.top = Math.max(0, (window.innerHeight - 1080 * s) / 2) + 'px';
  }

  function go(n) {
    n = Math.max(0, Math.min(PAGE_COUNT - 1, n));
    current = n;
    $$('.page').forEach(function (p, i) { p.classList.toggle('on', i === n); });
    $$('.tabs button').forEach(function (b, i) { b.classList.toggle('on', i === n); });
    var c = $('#counter'); if (c) c.textContent = String(n + 1).padStart(2, '0') + ' / 06';
    try { history.replaceState(null, '', '#p' + (n + 1)); } catch (e) {}
  }

  function initNav() {
    $$('.tabs button').forEach(function (b) {
      b.addEventListener('click', function () { go(+b.dataset.p); });
    });
    var prev = $('#prev-page'), next = $('#next-page');
    if (prev) prev.addEventListener('click', function () { go(current - 1); });
    if (next) next.addEventListener('click', function () { go(current + 1); });
    var home = $('#home-btn');
    if (home) home.addEventListener('click', function () { location.href = '../index.html'; });
    var fs = $('#fs');
    if (fs) fs.addEventListener('click', function () {
      if (!document.fullscreenElement) {
        (document.documentElement.requestFullscreen || function () {}).call(document.documentElement);
      } else {
        (document.exitFullscreen || function () {}).call(document);
      }
    });
    document.addEventListener('fullscreenchange', function () {
      if (fs) fs.textContent = document.fullscreenElement ? '退出全屏' : '全屏';
    });
    document.addEventListener('keydown', function (e) {
      if (e.target && /INPUT|TEXTAREA|SELECT/.test(e.target.tagName)) return;
      if (e.key === 'ArrowRight' || e.key === 'PageDown' || e.key === ' ') { e.preventDefault(); go(current + 1); }
      else if (e.key === 'ArrowLeft' || e.key === 'PageUp') { e.preventDefault(); go(current - 1); }
      else if (e.key === 'Home') { e.preventDefault(); go(0); }
      else if (e.key === 'End') { e.preventDefault(); go(5); }
      else if (e.key === 'Escape') { /* 退出全屏交给浏览器 */ }
      else if (e.key === 'f' || e.key === 'F') { if (fs) fs.click(); }
    });
    var m = /#p([1-6])/.exec(location.hash);
    go(m ? (+m[1] - 1) : 0);
  }

  /* ================= 地图 ================= */
  function project(view, W, H, pad) {
    pad = pad || 12;
    var sx = (W - pad * 2) / (view[2] - view[0]);
    var sy = (H - pad * 2) / (view[3] - view[1]);
    var s = Math.min(sx, sy);
    var ox = pad + ((W - pad * 2) - (view[2] - view[0]) * s) / 2;
    var oy = pad + ((H - pad * 2) - (view[3] - view[1]) * s) / 2;
    return {
      s: s,
      X: function (lon) { return ox + (lon - view[0]) * s; },
      Y: function (lat) { return oy + (view[3] - lat) * s; }
    };
  }

  function pathD(pts, P) {
    if (!pts.length) return '';
    var d = 'M' + P.X(pts[0][0]).toFixed(1) + ',' + P.Y(pts[0][1]).toFixed(1);
    for (var i = 1; i < pts.length; i++) {
      var a = pts[i - 1], b = pts[i];
      var mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2;
      var dx = b[0] - a[0], dy = b[1] - a[1];
      var cx = mx - dy * 0.08, cy = my + dx * 0.08;
      d += ' Q' + P.X(cx).toFixed(1) + ',' + P.Y(cy).toFixed(1) + ' ' + P.X(b[0]).toFixed(1) + ',' + P.Y(b[1]).toFixed(1);
    }
    return d;
  }

  function marker(g, x, y, tier, active) {
    var fill = active ? UNIT_COLOR : '#5B4028';
    var stroke = active ? '#FFF6E2' : 'rgba(255,246,226,.95)';
    var sw = active ? 2.4 : 1.2;
    if (tier === 'battle') {
      var pts = [];
      for (var k = 0; k < 10; k++) {
        var r = k % 2 ? 5 : 11, a = -Math.PI / 2 + k * Math.PI / 5;
        pts.push((x + r * Math.cos(a)).toFixed(1) + ',' + (y + r * Math.sin(a)).toFixed(1));
      }
      svgEl('polygon', { points: pts.join(' '), fill: active ? UNIT_COLOR : '#7A4E2E', stroke: stroke, 'stroke-width': sw }, g);
      return;
    }
    if (tier === 'pass') {
      svgEl('rect', { x: x - 6, y: y - 6, width: 12, height: 12, rx: 2, fill: fill, stroke: stroke, 'stroke-width': sw }, g);
      return;
    }
    if (tier === 'find') {
      svgEl('polygon', { points: x + ',' + (y - 8) + ' ' + (x + 8) + ',' + y + ' ' + x + ',' + (y + 8) + ' ' + (x - 8) + ',' + y, fill: fill, stroke: stroke, 'stroke-width': sw }, g);
      return;
    }
    svgEl('circle', { cx: x, cy: y, r: active ? 8.2 : (tier === 'capital' ? 6.6 : 5.4), fill: fill, stroke: stroke, 'stroke-width': sw }, g);
  }

  function labelPos(side) {
    if (side === 'left') return { anchor: 'end', dx: -11, dy: 4 };
    if (side === 'right') return { anchor: 'start', dx: 11, dy: 4 };
    if (side === 'top') return { anchor: 'middle', dx: 0, dy: -13 };
    if (side === 'bottom') return { anchor: 'middle', dx: 0, dy: 18 };
    return { anchor: 'middle', dx: 0, dy: -13 };
  }

  function drawMap() {
    var S = $('#map');
    if (!S || !L.map) return;
    var m = L.map;
    var region = m.region || 'china';
    var meta = MAP_META[region] || MAP_META.china;
    var W = 1000, H = 620;
    var view = m.view;
    S.setAttribute('viewBox', '0 0 ' + W + ' ' + H);
    S.innerHTML = '';
    var defs = svgEl('defs', {}, S);
    var clip = svgEl('clipPath', { id: 'mapclip' }, defs);
    svgEl('rect', { x: 0, y: 0, width: W, height: H }, clip);
    var arr = svgEl('marker', { id: 'maparr', viewBox: '0 0 10 10', refX: 9, refY: 5, markerWidth: 6, markerHeight: 6, orient: 'auto-start-reverse' }, defs);
    svgEl('path', { d: 'M0,0 L10,5 L0,10 z', fill: '#A8402D' }, arr);
    var arrSea = svgEl('marker', { id: 'maparrsea', viewBox: '0 0 10 10', refX: 9, refY: 5, markerWidth: 6, markerHeight: 6, orient: 'auto-start-reverse' }, defs);
    svgEl('path', { d: 'M0,0 L10,5 L0,10 z', fill: '#3E6378' }, arrSea);

    var P = project(view, W, H, 18);
    var g0 = svgEl('g', { 'clip-path': 'url(#mapclip)' }, S);
    svgEl('rect', { x: 0, y: 0, width: W, height: H, fill: '#D9C8A7' }, g0);
    var b = meta.bounds;
    var img = svgEl('image', {
      x: P.X(b[0]), y: P.Y(b[3]),
      width: (b[2] - b[0]) * P.s, height: (b[3] - b[1]) * P.s,
      preserveAspectRatio: 'none', opacity: .93
    }, g0);
    img.setAttribute('href', meta.src);
    img.setAttributeNS('http://www.w3.org/1999/xlink', 'xlink:href', meta.src);
    // 沙盘暗角与色调
    var grad = svgEl('radialGradient', { id: 'mapvig', cx: '50%', cy: '45%', r: '72%' }, defs);
    svgEl('stop', { offset: '0%', 'stop-color': '#24180C', 'stop-opacity': '0' }, grad);
    svgEl('stop', { offset: '74%', 'stop-color': '#24180C', 'stop-opacity': '0.04' }, grad);
    svgEl('stop', { offset: '100%', 'stop-color': '#24180C', 'stop-opacity': '0.2' }, grad);
    svgEl('rect', { x: 0, y: 0, width: W, height: H, fill: 'url(#mapvig)' }, g0);
    // 淡淡经纬网
    var grid = svgEl('g', { opacity: .08, stroke: '#5A4029', 'stroke-width': 1 }, g0);
    for (var lon = Math.ceil(view[0] / 10) * 10; lon < view[2]; lon += 10) {
      svgEl('line', { x1: P.X(lon), y1: 0, x2: P.X(lon), y2: H }, grid);
    }
    for (var lat = Math.ceil(view[1] / 10) * 10; lat < view[3]; lat += 10) {
      svgEl('line', { x1: 0, y1: P.Y(lat), x2: W, y2: P.Y(lat) }, grid);
    }

    // 自然地理注记（只标地形单元，不标现代国界）
    (m.labels || PHYS_LABELS[region] || []).forEach(function (lb) {
      var lx = P.X(lb.at[0]), ly = P.Y(lb.at[1]);
      if (lx < 34 || lx > W - 34 || ly < 24 || ly > H - 24) return;
      var tag = svgEl('text', {
        x: lx, y: ly, 'text-anchor': 'middle', 'font-size': lb.s || 16,
        'font-family': 'var(--serif)', 'font-style': 'italic', 'font-weight': 600,
        fill: '#5A4029', opacity: .30, 'letter-spacing': 2
      }, g0);
      tag.textContent = lb.t;
    });

    // 路线
    var routes = m.routes || (m.route ? { route: m.route } : null);
    var routeKey = mapState.routeKey;
    if (routes && !routes[routeKey]) routeKey = Object.keys(routes)[0];
    mapState.routeKey = routeKey;
    if (routes) {
      Object.keys(routes).forEach(function (key) {
        var r = routes[key];
        var order = r.order || r;
        var pts = order.map(function (idx) { return m.points[idx].at; });
        var active = key === routeKey;
        var color = r.color || (key === 'sea' ? '#3E6378' : '#A8402D');
        var d = pathD(pts, P);
        var pos = mapState.routePos == null ? order.length - 1 : mapState.routePos;
        var partial = active && pos < order.length - 1;
        svgEl('path', {
          d: d, fill: 'none', stroke: color, 'stroke-width': active ? 4.4 : 2.2,
          'stroke-linecap': 'round', 'stroke-linejoin': 'round',
          'stroke-dasharray': (active && !partial) ? '0' : '7 6',
          opacity: partial ? .24 : (active ? .9 : .26),
          'marker-end': 'url(#' + (key === 'sea' ? 'maparrsea' : 'maparr') + ')'
        }, S);
        if (partial) {
          var walked = pts.slice(0, pos + 1);
          if (walked.length > 1) {
            svgEl('path', {
              d: pathD(walked, P), fill: 'none', stroke: color, 'stroke-width': 5,
              'stroke-linecap': 'round', 'stroke-linejoin': 'round', opacity: .96,
              'marker-end': 'url(#' + (key === 'sea' ? 'maparrsea' : 'maparr') + ')'
            }, S);
          }
        }
      });
    }

    // 点与标签
    var orderRoute = routes && routes[routeKey] ? (routes[routeKey].order || routes[routeKey]) : null;
    var pos = mapState.routePos == null ? (orderRoute ? orderRoute.length - 1 : null) : mapState.routePos;
    var reached = {};
    if (orderRoute) orderRoute.slice(0, (pos == null ? orderRoute.length : pos + 1)).forEach(function (i) { reached[i] = true; });
    m.points.forEach(function (p, i) {
      var x = P.X(p.at[0]), y = P.Y(p.at[1]);
      var on = i === mapState.activePoint;
      var dim = orderRoute && !reached[i] && !on;
      var g = svgEl('g', { opacity: dim ? .35 : 1, style: 'cursor:pointer' }, S);
      if (on) {
        svgEl('circle', { cx: x, cy: y, r: 20, fill: 'none', stroke: UNIT_COLOR, 'stroke-width': 1.2, opacity: .48 }, g);
        svgEl('circle', { cx: x, cy: y, r: 13, fill: UNIT_COLOR, opacity: .12 }, g);
      }
      marker(g, x, y, p.tier || 'site', on);
      var lp = labelPos(p.side || 'top');
      var tx = svgEl('text', {
        x: x + lp.dx, y: y + lp.dy, 'text-anchor': lp.anchor,
        'font-size': on ? 17 : 14, 'font-weight': on ? 700 : 650,
        fill: on ? '#7E291C' : '#3E3020', stroke: 'rgba(251,246,234,.94)', 'stroke-width': 4,
        'paint-order': 'stroke', 'stroke-linejoin': 'round'
      }, g);
      tx.textContent = p.label || p.name;
      var hit = svgEl('circle', { cx: x, cy: y, r: 17, fill: 'transparent' }, g);
      hit.addEventListener('click', function () {
        var idx = L.timeline.findIndex(function (e) { return e.p === i; });
        if (idx >= 0) selectEvent(idx);
        else { mapState.activePoint = i; drawMap(); }
      });
    });

    // 秦灭六国进度条
    var cq = document.getElementById('conquest');
    if (cq) {
      if (!cq.dataset.ready) {
        cq.innerHTML = '';
        (m.states || []).forEach(function (st) {
          var sp = document.createElement('span');
          sp.className = 'chip';
          sp.textContent = st.name;
          cq.appendChild(sp);
        });
        cq.dataset.ready = '1';
      }
      var cp = mapState.routePos == null ? 0 : mapState.routePos;
      var rOrder = orderRoute || [];
      Array.prototype.forEach.call(cq.children, function (el, k) {
        var st = (m.states || [])[k];
        var at = st ? rOrder.indexOf(st.p) : -1;
        el.classList.toggle('lost', at >= 0 && cp >= at);
        el.classList.toggle('now', at >= 0 && cp === at);
      });
    }

    // 指北针
    var cg = svgEl('g', { opacity: .8 }, S);
    svgEl('circle', { cx: W - 45, cy: 45, r: 20, fill: 'rgba(251,246,234,.72)', stroke: '#8C7656', 'stroke-width': 1 }, cg);
    svgEl('path', { d: 'M' + (W - 45) + ',55 L' + (W - 45) + ',33 M' + (W - 51) + ',40 L' + (W - 45) + ',31 L' + (W - 39) + ',40', fill: 'none', stroke: '#5A4029', 'stroke-width': 1.5, 'stroke-linecap': 'round' }, cg);
    var nt = svgEl('text', { x: W - 45, y: 73, 'text-anchor': 'middle', 'font-size': 9, fill: '#5A4029' }, cg);
    nt.textContent = 'N';

    // 比例尺与注记（DOM 层也有，但地图内保留一条，便于截图）
    var sg = svgEl('g', { opacity: .72 }, S);
    var sx = W - 155, sy = H - 28;
    svgEl('path', { d: 'M' + sx + ',' + sy + ' L' + (sx + 92) + ',' + sy + ' M' + sx + ',' + (sy - 4) + ' L' + sx + ',' + (sy + 4) + ' M' + (sx + 46) + ',' + (sy - 4) + ' L' + (sx + 46) + ',' + (sy + 4) + ' M' + (sx + 92) + ',' + (sy - 4) + ' L' + (sx + 92) + ',' + (sy + 4), stroke: '#4E3B25', 'stroke-width': 1.1, fill: 'none' }, sg);
    var sl = svgEl('text', { x: sx + 46, y: sy - 8, 'text-anchor': 'middle', 'font-size': 9, fill: '#4E3B25' }, sg);
    sl.textContent = '历史路线示意';
  }

  function selectEvent(i, keepRoute) {
    if (!L.timeline || !L.timeline[i]) return;
    mapState.active = i;
    mapState.activePoint = L.timeline[i].p;
    var routes = L.map && (L.map.routes || (L.map.route ? { route: L.map.route } : null));
    if (routes && !keepRoute) {
      var key = mapState.routeKey || Object.keys(routes)[0];
      var order = routes[key].order || routes[key];
      var at = order.indexOf(L.timeline[i].p);
      if (at < 0) {
        Object.keys(routes).some(function (k) {
          var o = routes[k].order || routes[k];
          var j = o.indexOf(L.timeline[i].p);
          if (j >= 0) { key = k; order = o; at = j; mapState.routeKey = k; return true; }
          return false;
        });
        $$('#route-tools button').forEach(function (x) { x.classList.toggle('on', x.dataset.key === key); });
      }
      if (at >= 0) mapState.routePos = at;
    }
    $$('.tl-item').forEach(function (n, k) {
      n.classList.toggle('cur', k === i);
      n.classList.toggle('past', k < i);
    });
    var e = L.timeline[i];
    var d = $('#tl-detail');
    if (d) {
      d.innerHTML = '<div class="top"><span class="yr">' + esc(e.year) + '</span><h3>' + esc(e.name) + '</h3></div>' +
        '<p>' + esc(e.detail) + '</p>' +
        (e.bullets && e.bullets.length ? '<ul>' + e.bullets.map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('') + '</ul>' : '') +
        '<div class="foot">' + esc(e.foot || '点年代尺或地图上的站点，切换本课事件。') + '</div>';
    }
    var posEl = $('#route-pos');
    if (posEl && routes) {
      var rr = routes[mapState.routeKey] || routes[Object.keys(routes)[0]];
      var oo = rr.order || rr;
      var pp = mapState.routePos == null ? oo.length - 1 : mapState.routePos;
      posEl.textContent = '第 ' + (pp + 1) + ' / ' + oo.length + ' 站';
    }
    drawMap();
  }

  function initMap() {
    if (!L.map) return;
    var list = $('#tl-list');
    if (!list) return;
    L.timeline.forEach(function (e, i) {
      var item = document.createElement('div');
      item.className = 'tl-item';
      item.innerHTML = '<span class="y">' + esc(e.year) + '</span><span class="dot"></span><span class="nm">' + esc(e.name) + '</span>';
      item.addEventListener('click', function () { selectEvent(i); });
      list.appendChild(item);
    });
    var routes = L.map.routes || (L.map.route ? { route: L.map.route } : null);
    if (routes) {
      mapState.routeKey = Object.keys(routes)[0];
      var tools = $('#route-tools');
      if (tools) {
        tools.innerHTML = '';
        Object.keys(routes).forEach(function (key) {
          var b = document.createElement('button');
          b.textContent = routes[key].label || (key === 'sea' ? '海上路线' : key === 'land' ? '陆上路线' : '路线');
          b.dataset.key = key;
          b.className = key === mapState.routeKey ? 'on' : '';
          b.addEventListener('click', function () {
            mapState.routeKey = key;
            var o = routes[key].order || routes[key];
            mapState.routePos = o.length - 1;
            $$('#route-tools button').forEach(function (x) { x.classList.toggle('on', x === b); });
            drawMap();
            var pe = $('#route-pos'); if (pe) pe.textContent = '第 ' + o.length + ' / ' + o.length + ' 站';
          });
          tools.appendChild(b);
        });
      }
      var foot = $('#route-foot');
      if (foot) {
        foot.style.display = 'flex';
        var prev = $('#route-prev'), next = $('#route-next'), all = $('#route-all'), start = $('#route-start');
        if (prev) prev.addEventListener('click', function () {
          var o = routes[mapState.routeKey].order || routes[mapState.routeKey];
          mapState.routePos = Math.max(0, (mapState.routePos == null ? o.length - 1 : mapState.routePos) - 1);
          selectEvent(mapState.active, true);
        });
        if (next) next.addEventListener('click', function () {
          var o = routes[mapState.routeKey].order || routes[mapState.routeKey];
          mapState.routePos = Math.min(o.length - 1, (mapState.routePos == null ? -1 : mapState.routePos) + 1);
          selectEvent(mapState.active, true);
        });
        if (all) all.addEventListener('click', function () {
          var o = routes[mapState.routeKey].order || routes[mapState.routeKey];
          mapState.routePos = o.length - 1;
          selectEvent(mapState.active, true);
        });
        if (start) start.addEventListener('click', function () {
          mapState.routePos = 0;
          selectEvent(mapState.active, true);
        });
      }
      var o = routes[mapState.routeKey].order || routes[mapState.routeKey];
      mapState.routePos = L.map.conquest ? 0 : o.length - 1;
    }
    if (L.map && L.map.conquest) mapState.routePos = 0;
    selectEvent(0);
  }

  function initSource() {
    var btn = $('#reveal');
    if (btn) {
      btn.addEventListener('click', function () {
        var a = $('#answer');
        if (!a) return;
        var show = !a.classList.contains('show');
        a.classList.toggle('show', show);
        btn.textContent = show ? '收起答案' : '点此揭示';
        btn.classList.toggle('on', show);
      });
    }
  }

  function initGallery() {
    var cards = $$('.g-card');
    cards.forEach(function (c, i) {
      c.addEventListener('click', function () {
        cards.forEach(function (x) { x.classList.remove('on'); });
        c.classList.add('on');
        var focus = $('#g-focus');
        if (focus) focus.innerHTML = c.dataset.focus || '';
      });
    });
    if (cards[0]) cards[0].click();
  }

  function init() {
    fitCanvas();
    window.addEventListener('resize', fitCanvas);
    initNav();
    initMap();
    initSource();
    initGallery();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();

  // 手机端横屏提示
  var mh = document.getElementById('mobile-hint');
  var mfs = document.getElementById('mobile-fs');
  var mclose = document.getElementById('mobile-close');
  if (mfs) {
    mfs.addEventListener('click', function () {
      var root = document.documentElement;
      if (root.requestFullscreen) {
        root.requestFullscreen().then(function () {
          if (screen.orientation && screen.orientation.lock) {
            try { screen.orientation.lock('landscape'); } catch (e) {}
          }
        }).catch(function () {});
      }
      if (mh) mh.classList.add('hide');
    });
  }
  if (mclose) mclose.addEventListener('click', function () { if (mh) mh.classList.add('hide'); });

})();
