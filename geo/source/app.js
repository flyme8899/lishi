/* 单课课件 · 渲染与交互 */
(function () {
  var L = window.LESSON, FIGS = window.FIGS || {};
  var cur = 0;
  var TYPES = { intro: '导入', concept: '新知', figure: '读图', activity: '活动', summary: '小结', quiz: '检测' };

  function fig(key, cap) {
    if (!key || !FIGS[key]) return '';
    return '<div class="figbox">' + FIGS[key]() +
      (cap ? '<div style="font-size:11px;color:#7E959F;margin-top:6px">' + cap + '</div>' : '') + '</div>';
  }

  function renderIntro(p) {
    var h = '<div class="card-h"><span class="tag">导入</span><h2>' + p.title + '</h2></div>';
    h += '<p class="sub">' + (p.lead || '') + '</p>';
    h += '<div class="grid2"><div>' + (p.fig ? fig(p.fig) : '') + '</div><div>';
    (p.qs || []).forEach(function (q, i) {
      h += '<div class="step"><em>' + ['①', '②', '③'][i] + '</em><p>' + q + '</p></div>';
    });
    if (p.key) h += '<div class="key">' + p.key + '</div>';
    h += '</div></div>';
    return h;
  }

  function renderConcept(p) {
    var h = '<div class="card-h"><span class="tag">新知</span><h2>' + p.title + '</h2></div>';
    h += '<p class="sub">' + (p.lead || '') + '</p>';
    h += '<div class="grid2"><div>';
    (p.blocks || []).forEach(function (b, i) {
      h += '<div class="block' + (i === 1 ? ' warm' : (i === 2 ? ' green' : '')) + '" style="margin-bottom:10px">' +
        '<b>' + b.h + '</b><p>' + b.p + '</p></div>';
    });
    h += '</div><div>';
    if (p.fig) h += fig(p.fig, p.cap);
    if (p.pts) {
      h += '<ul class="pts">';
      p.pts.forEach(function (x) { h += '<li>' + x + '</li>'; });
      h += '</ul>';
    }
    h += '</div></div>';
    return h;
  }

  function renderFigure(p) {
    var h = '<div class="card-h"><span class="tag">读图</span><h2>' + p.title + '</h2></div>';
    h += '<p class="sub">' + (p.lead || '') + '</p>';
    h += '<div class="grid2" style="grid-template-columns:1.35fr 1fr">';
    h += '<div>' + fig(p.fig, p.cap) + '</div><div>';
    (p.tips || []).forEach(function (x, i) {
      h += '<div class="step"><em>' + ['①', '②', '③', '④'][i] + '</em><p>' + x + '</p></div>';
    });
    if (p.key) h += '<div class="key">' + p.key + '</div>';
    h += '</div></div>';
    return h;
  }

  function renderActivity(p) {
    var h = '<div class="card-h"><span class="tag">活动</span><h2>' + p.title + '</h2></div>';
    h += '<p class="sub">' + (p.lead || '') + '</p>';
    h += '<div class="grid2"><div>';
    (p.steps || []).forEach(function (s) {
      h += '<div class="step"><em>' + s.n + '</em><p>' + s.p + '</p></div>';
    });
    h += '</div><div>' + (p.fig ? fig(p.fig) : '') + '</div></div>';
    if (p.key) h += '<div class="key" style="margin-top:12px">' + p.key + '</div>';
    return h;
  }

  function renderSummary(p) {
    var h = '<div class="card-h"><span class="tag">小结</span><h2>' + p.title + '</h2></div>';
    h += '<p class="sub">' + (p.lead || '') + '</p>';
    h += '<div class="grid2"><div><ul class="pts">';
    (p.pts || []).forEach(function (x) { h += '<li>' + x + '</li>'; });
    h += '</ul></div><div>';
    if (p.fig) h += fig(p.fig);
    else if (p.key) h += '<div class="key">' + p.key + '</div>';
    h += '</div></div>';
    if (p.key && p.fig) h += '<div class="key" style="margin-top:12px">' + p.key + '</div>';
    return h;
  }

  function renderQuiz(p) {
    var h = '<div class="card-h"><span class="tag">检测</span><h2>' + p.title + '</h2></div>';
    h += '<p class="sub">' + (p.lead || '当堂检测：选一选，看解析。') + '</p>';
    (p.qs || []).forEach(function (q, qi) {
      h += '<div class="q" data-q="' + qi + '"><p>' + (qi + 1) + '. ' + q.q + '</p><div class="opts">';
      q.o.forEach(function (o, oi) {
        h += '<button data-a="' + oi + '">' + 'ABCD'[oi] + '. ' + o + '</button>';
      });
      h += '</div><div class="exp">' + (q.e || '') + '</div></div>';
    });
    return h;
  }

  function render(i) {
    var p = L.pages[i];
    var el = document.getElementById('card');
    var body = '';
    if (p.k === 'intro') body = renderIntro(p);
    else if (p.k === 'concept') body = renderConcept(p);
    else if (p.k === 'figure') body = renderFigure(p);
    else if (p.k === 'activity') body = renderActivity(p);
    else if (p.k === 'summary') body = renderSummary(p);
    else body = renderQuiz(p);
    el.innerHTML = body;
    document.getElementById('pgnum').textContent = (i + 1) + ' / ' + L.pages.length;
    Array.prototype.forEach.call(document.querySelectorAll('#pages button'), function (b, k) {
      b.classList.toggle('on', k === i);
    });
    if (p.k === 'quiz') bindQuiz(el);
  }

  function bindQuiz(el) {
    Array.prototype.forEach.call(el.querySelectorAll('.q'), function (qv) {
      var qi = +qv.dataset.q, q = L.pages[cur].qs[qi];
      Array.prototype.forEach.call(qv.querySelectorAll('.opts button'), function (b) {
        b.addEventListener('click', function () {
          Array.prototype.forEach.call(qv.querySelectorAll('.opts button'), function (x) {
            x.classList.remove('ok', 'no');
          });
          var ai = +b.dataset.a;
          b.classList.add(ai === q.a ? 'ok' : 'no');
          if (ai !== q.a) {
            var right = qv.querySelector('.opts button[data-a="' + q.a + '"]');
            if (right) right.classList.add('ok');
          }
          qv.querySelector('.exp').classList.add('on');
        });
      });
    });
  }

  function buildNav() {
    var nav = document.getElementById('pages');
    nav.innerHTML = '';
    L.pages.forEach(function (p, i) {
      var b = document.createElement('button');
      b.textContent = (i + 1) + '. ' + (p.t || TYPES[p.k]);
      b.addEventListener('click', function () { cur = i; render(i); });
      nav.appendChild(b);
    });
  }

  document.getElementById('chip').textContent = L.ch || '地理';
  var crumbCh = document.getElementById('crumb-ch');
  if (crumbCh) crumbCh.textContent = L.ch || '本章';
  document.getElementById('title').innerHTML = L.title + '<small id="subtitle">' + (L.sub || '') + '</small>';
  document.title = L.title + ' · 教学课件';
  buildNav();
  render(0);
  document.getElementById('prev').addEventListener('click', function () {
    cur = Math.max(0, cur - 1); render(cur);
  });
  document.getElementById('next').addEventListener('click', function () {
    cur = Math.min(L.pages.length - 1, cur + 1); render(cur);
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowRight') { cur = Math.min(L.pages.length - 1, cur + 1); render(cur); }
    if (e.key === 'ArrowLeft') { cur = Math.max(0, cur - 1); render(cur); }
  });
  var h = +((location.hash || '').replace('#p', ''));
  if (h >= 1 && h <= L.pages.length) { cur = h - 1; render(cur); }
})();
