# -*- coding: utf-8 -*-
"""交子 3D 复原查看器 (history7b lesson12).

北宋交子原件未见存世。本模型按中国印刷博物馆藏宋代纸币印版
(「千斯仓」版, 学界多断为南宋会子印版) 的版式复原:
上十枚铜钱纹 / 中行用文字 / 下屋木人物, 票面为原创绘制,
是复原示意, 不是交子原件, 也不冒充原件照片。

实现: 28 条竖条分段曲面 (CSS 3D preserve-3d), 每条正/背面
贴图 (assets/img/m12-jiaozi-front.jpg / -back.jpg, 由
tools/make_jiaozi_tex.py 生成), 拖动旋转, 按钮切正/背面。
"""

_FRAGMENT = r"""
<div class="jz3d" data-jz3d>
  <style>
    .jz3d{position:relative;font-family:inherit;color:#3a2c1c}
    .jz-stage{position:relative;height:470px;perspective:1100px;cursor:grab;touch-action:none;user-select:none;-webkit-user-select:none;-webkit-tap-highlight-color:transparent;
      background:radial-gradient(ellipse at 50% 42%,#fffaf0 0%,#f3e6c8 62%,#e9d8b4 100%);
      border:1px solid #c9b183;border-radius:14px;overflow:hidden}
    .jz-stage:active{cursor:grabbing}
    .jz-note{pointer-events:none;position:absolute;left:50%;top:50%;width:280px;height:376px;margin:-188px 0 0 -140px;
      transform-style:preserve-3d;will-change:transform}
    .jz-strip{position:absolute;top:0;height:100%;transform-style:preserve-3d}
    .jz-face{position:absolute;inset:0;background-size:280px 376px;background-repeat:no-repeat;
      backface-visibility:hidden;-webkit-backface-visibility:hidden}
    .jz-back{transform:rotateY(180deg)}
    .jz-fallback{pointer-events:none;position:absolute;left:50%;top:50%;width:280px;height:376px;margin:-188px 0 0 -140px;border-radius:4px;box-shadow:0 18px 34px rgba(74,52,28,.35)}
    .jz-shadow{pointer-events:none;position:absolute;left:50%;bottom:26px;width:230px;height:26px;margin-left:-115px;
      background:radial-gradient(ellipse,rgba(74,52,28,.42),rgba(74,52,28,0) 70%);border-radius:50%}
    .jz-badge{position:absolute;top:10px;left:12px;background:rgba(158,44,32,.92);color:#fff8e6;
      border-radius:999px;padding:4px 12px;font-size:13px;font-weight:700;pointer-events:none;z-index:3}
    .jz-hint{position:absolute;top:10px;right:12px;background:rgba(58,44,28,.72);color:#f7efdc;
      border-radius:999px;padding:4px 10px;font-size:12px;pointer-events:none;z-index:3}
    .jz-bar{display:flex;flex-wrap:wrap;gap:6px;align-items:center;padding:10px 2px 4px}
    .jz-bar button{border:1px solid #b08d57;background:#fffaf0;color:#5a4020;border-radius:999px;
      padding:9px 18px;font-size:15px;font-weight:700;cursor:pointer;font-family:inherit}
    .jz-bar button.on{background:#b03a2e;border-color:#b03a2e;color:#fff;font-weight:700}
    .jz-cap{padding:4px 2px 2px;font-size:14px;line-height:1.55}
    .jz-cap b{color:#b03a2e}
    .jz-plate{display:flex;gap:10px;align-items:center;margin-top:8px;background:#fdf6e0;
      border:1px solid #c9b183;border-radius:12px;padding:8px 10px}
    .jz-plate img{width:54px;height:68px;object-fit:cover;border-radius:6px;border:1px solid #a98a56}
    .jz-plate p{margin:0;font-size:13px;line-height:1.5;color:#5a4326}
    @media (max-width:640px){.jz-stage{height:380px}.jz-hint{display:none}}
  </style>
  <div class="jz-stage" aria-label="交子复原模型，可拖动旋转">
    <div class="jz-badge">交子 3D 复原 · 拖动旋转（非原件）</div>
    <div class="jz-hint">拖动旋转 · 看正背面</div>
    <img class="jz-fallback" src="assets/img/m12-jiaozi-front.jpg" alt="交子复原票面（正面）"><div class="jz-shadow"></div>
    <div class="jz-note"></div>
  </div>
  <div class="jz-bar" role="group" aria-label="交子正背面">
    <button type="button" data-jz="front" class="on">正面 · 版式</button>
    <button type="button" data-jz="back">背面 · 交子务</button>
    <button type="button" data-jz="spin">转一圈</button>
  </div>
  <div class="jz-cap"><b>复原说明：</b>北宋交子原件未见存世。此模型按宋代纸币印版版式复原——上十枚铜钱纹、中行用文字、下屋木人物；票面文字与图样为原创示意，不是原件。</div>
  <div class="jz-plate">
    <img src="assets/img/m12-jiaozi-plate.jpg" alt="宋代纸币印版实拍">
    <p>版式依据：中国印刷博物馆藏宋代纸币印版实拍（Popolon 摄，CC BY-SA 4.0）；「千斯仓」版，学界多断为南宋会子印版。</p>
  </div>
</div>
<script>
(function () {
  'use strict';
  var root = document.currentScript && document.currentScript.previousElementSibling;
  if (!root || !root.classList || !root.classList.contains('jz3d'))
    root = document.querySelector('.jz3d:not([data-jz-init])');
  if (!root || root.getAttribute('data-jz-init')) return;
  root.setAttribute('data-jz-init', '1');
  var stage = root.querySelector('.jz-stage'), note = root.querySelector('.jz-note');
  var W = 280, N = 28, sw = W / N, R = 620;  // gentle paper curve
  for (var i = 0; i < N; i++) {
    var strip = document.createElement('div'); strip.className = 'jz-strip';
    strip.style.left = (i * sw) + 'px'; strip.style.width = (sw + 1) + 'px';
    var cx = (i + 0.5) * sw - W / 2, ang = Math.asin(cx / R) * 180 / Math.PI;
    var z = R - Math.sqrt(R * R - cx * cx);
    strip.style.transform = 'translateZ(' + (-z).toFixed(1) + 'px) rotateY(' + ang.toFixed(2) + 'deg)';
    ['jz-front', 'jz-back'].forEach(function (cls, k) {
      var f = document.createElement('div');
      f.className = 'jz-face ' + cls;
      f.style.backgroundImage = 'url(assets/img/m12-jiaozi-' + (k ? 'back' : 'front') + '.jpg)';
      /* 背面切片必须取镜像条带: 整张 rotateY(180) 后条带 i 出现在
         屏幕右侧 (左右互换), 若背面仍取第 i 段, 段序整体镜像、
         字形被 10px 切片打乱 (背面乱码)。取第 N-1-i 段后,
         屏幕左→右正好读背面图左→右; 段内方向经两次翻转已正。 */
      f.style.backgroundPosition = (-(k ? (N - 1 - i) : i) * sw) + 'px 0';
      strip.appendChild(f);
    });
    note.appendChild(strip);
  }
  var fb = root.querySelector('.jz-fallback'); if (fb) fb.style.display = 'none';
  var ry = -34, rx = 8, target = null, dragging = false, lx = 0, ly = 0, interacted = false, t0 = performance.now();
  var reduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function render() {
    note.style.transform = 'rotateX(' + rx.toFixed(1) + 'deg) rotateY(' + ry.toFixed(1) + 'deg)';
  }
  function tick() {
    if (target !== null) {
      var d = ((target - ry) % 360 + 540) % 360 - 180;
      ry += d * 0.08; rx += (6 - rx) * 0.08;
      if (Math.abs(d) < 0.4) { ry = target; target = null; }
    } else if (!dragging && !interacted && !reduced) {
      ry = Math.sin((performance.now() - t0) / 1250) * 44;
      rx = 8 + Math.cos((performance.now() - t0) / 1250) * 3;
    }
    render(); requestAnimationFrame(tick);
  }
  /* 章课件里本屏初始 display:none: 切到该屏可见时重启摆动,
     从 -44° 起摆, 一进来就看得出是 3D, 不停在正对平直相位。
     注意: 观察器只能建一次——旧版写在 tick() 里每帧新建,
     回调不断把 interacted/target 重置, 拖动和按钮全被冲掉。 */
  if (window.IntersectionObserver) {
    var wasVisible = false;
    new IntersectionObserver(function (es) {
      var vis = es[0].isIntersecting;
      if (vis && !wasVisible && !reduced && !dragging) {
        interacted = false; target = null;
        t0 = performance.now() + 1250 * Math.PI / 2;  // sin 相位 -1 起
      }
      wasVisible = vis;
    }, {threshold: 0.15}).observe(stage);
  }
  render(); requestAnimationFrame(tick);
  stage.addEventListener('pointerdown', function (e) {
    dragging = true; interacted = true; target = null; lx = e.clientX; ly = e.clientY;
    if (e.cancelable) e.preventDefault();
    try { stage.setPointerCapture(e.pointerId); } catch (err) {}
  });
  function onMove(e) {
    if (!dragging) return;
    if (e.cancelable) e.preventDefault();
    ry += (e.clientX - lx) * 0.55; rx -= (e.clientY - ly) * 0.35;
    rx = Math.max(-42, Math.min(42, rx)); lx = e.clientX; ly = e.clientY;
    render();
  }
  stage.addEventListener('pointermove', onMove);
  window.addEventListener('pointermove', onMove, {passive: false});
  ['pointerup', 'pointercancel'].forEach(function (t) {
    stage.addEventListener(t, function () { dragging = false; });
    window.addEventListener(t, function () { dragging = false; });
  });
  stage.addEventListener('dragstart', function (e) { e.preventDefault(); });
  var btns = root.querySelectorAll('[data-jz]');
  btns.forEach(function (b) {
    b.addEventListener('click', function () {
      interacted = true;
      var v = b.getAttribute('data-jz');
      if (v === 'spin') { target = Math.round(ry / 360) * 360 + 360; return; }
      btns.forEach(function (x) { x.classList.toggle('on', x === b); });
      target = (v === 'back') ? 180 : 0;
    });
  });
})();
</script>
"""


def note_html():
    return _FRAGMENT
