/* ============================================================
   H5 互动测评
   ============================================================ */
var QUIZ = [
  { q: '约公元前 2070 年，建立夏王朝的是', o: ['尧', '舜', '禹', '启'], k: 2, w: '约公元前 2070 年，禹建立夏王朝，这是中国历史上第一个奴隶制王朝。' },
  { q: '世袭制代替禅让制，开始于', o: ['禹', '启', '汤', '周武王'], k: 1, w: '禹死后，他的儿子启继承王位，世袭制代替了禅让制，“公天下”变成了“家天下”。' },
  { q: '我国已发现的古代文字中，年代最早、体系较为完整的是', o: ['金文', '小篆', '甲骨文', '隶书'], k: 2, w: '甲骨文是商朝刻在龟甲和兽骨上的文字，是我国已发现的古代文字中年代最早、体系较为完整的文字。' },
  { q: '西周实行分封制的根本目的是', o: ['发展农业生产', '稳定周初政治、巩固统治', '奖励军功', '统一度量衡'], k: 1, w: '周王把土地和人民分给宗亲、功臣，让他们建立诸侯国拱卫王室，目的是稳定周初政治、巩固统治。' },
  { q: '商鞅变法中，对后世地方行政制度影响最大的是', o: ['奖励耕织', '确立县制', '统一度量衡', '奖励军功'], k: 1, w: '确立县制，由国君直接派官吏治理，加强了中央对地方的控制，是后来郡县制的先声。' },
  { q: '公元前 256 年，主持修建都江堰的是', o: ['商鞅', '管仲', '李冰', '郑国'], k: 2, w: '公元前 256 年，秦国蜀郡郡守李冰主持修建都江堰，使成都平原成为“天府之国”。' },
  { q: '孔子思想的核心是', o: ['“道”', '“仁”', '“兼爱”', '“法治”'], k: 1, w: '孔子是儒家学派创始人，他的思想核心是“仁”，主张“仁者爱人”“为政以德”。' },
  { q: '提出“兼爱”“非攻”主张的是', o: ['孟子', '庄子', '墨子', '韩非'], k: 2, w: '墨子是墨家创始人，主张“兼爱”“非攻”，反对各国相互攻伐兼并。' }
];
var REVIEW = [
  { p: 1, a: 'st:0', t: '第1页 · 夏的建立' },
  { p: 1, a: 'st:0', t: '第1页 · 世袭制' },
  { p: 3, a: 'art:3', t: '第3页 · 甲骨文' },
  { p: 4, a: 'act:0', t: '第4页 · 分封制' },
  { p: 4, a: 'act:2', t: '第4页 · 商鞅变法' },
  { p: 4, a: 'act:2', t: '第4页 · 都江堰' }
];
var qs = { i: 0, right: 0, done: false };

function initQuiz() {
  if (qs.done) { renderQ(); return; }
  qs.done = true;
  renderQ();
}
function renderQ() {
  var q = QUIZ[qs.i];
  $('#q-idx').textContent = '第 ' + (qs.i + 1) + ' / ' + QUIZ.length + ' 题';
  $('#q-bar').style.width = (qs.i / QUIZ.length * 100) + '%';
  $('#q-text').textContent = q.q;
  $('#q-fb').innerHTML = '';
  $('#q-fb').classList.remove('on');
  $('#q-next').disabled = true;
  $('#q-land').style.display = 'none';
  $('#q-body').style.display = '';
  $('.q-foot').style.display = '';
  var box = $('#q-opts');
  box.innerHTML = '';
  q.o.forEach(function (o, k) {
    var b = document.createElement('button');
    b.className = 'q-opt';
    b.innerHTML = '<i>' + 'ABCD'[k] + '</i><span>' + o + '</span>';
    b.addEventListener('click', function () { answerQ(k, b); });
    box.appendChild(b);
  });
}
function answerQ(k, el) {
  var q = QUIZ[qs.i];
  $$('#q-opts .q-opt').forEach(function (b, j) {
    b.disabled = true;
    if (j === q.k) b.classList.add('right');
  });
  if (k === q.k) {
    qs.right++;
    $('#q-fb').innerHTML = '<b style="color:#16A06A">✓ 答对了</b>　' + q.w;
  } else {
    el.classList.add('wrong');
    var rv = REVIEW[qs.i];
    $('#q-fb').innerHTML = '<b style="color:#C0442F">✗ 再想一想</b>　' + q.w +
      '<a class="q-rev" data-i="' + qs.i + '">回看 ' + (rv ? rv.t : '') + ' →</a>';
  }
  $('#q-fb').classList.add('on');
  $('#q-right').textContent = qs.right;
  $('#q-next').disabled = false;
}
document.addEventListener('click', function (e) {
  var a = e.target.closest && e.target.closest('.q-rev');
  if (!a) return;
  var i = +a.getAttribute('data-i'), r = REVIEW[i];
  if (!r) return;
  go(r.p);
  if (r.a) setTimeout(function () { kpAct(r.a); }, 260);
});
function nextQ() {
  if (qs.i < QUIZ.length - 1) { qs.i++; renderQ(); return; }
  $('#q-body').style.display = 'none';
  $('.q-foot').style.display = 'none';
  $('#q-bar').style.width = '100%';
  $('#q-land').style.display = '';
  $('#q-score').textContent = qs.right + ' / ' + QUIZ.length;
  $('#q-say').textContent = qs.right >= 5 ? '整单元的主干都通了：王朝顺序、制度变化、器物证据都对得上。'
    : qs.right >= 3 ? '主干抓住了，错的题点“回看”回去看一眼对应页面，再做一遍。'
      : '先把王朝顺序（夏—商—西周—春秋—战国）排顺，再回来做一遍。';
}

/* ============================================================
   路由
   ============================================================ */
var cur = 0;
var PAGE_NAMES = ['首页', '时空定位', '王朝更替', '器物馆', '制度变革', '互动测评'];
var liveStages = {};
function reg(i, st) { if (!st) return; (liveStages[i] = liveStages[i] || []).push(st); }
function buildTabs() {
  var nav = $('#tabs');
  nav.innerHTML = '';
  PAGE_NAMES.forEach(function (n, i) {
    var b = document.createElement('button');
    b.textContent = ('0' + i).slice(-2) + n;
    b.setAttribute('data-i', i);
    b.setAttribute('aria-selected', i === cur ? 'true' : 'false');
    b.addEventListener('click', function () { go(i); });
    nav.appendChild(b);
  });
  $$('.chips button').forEach(function (b) {
    b.addEventListener('click', function () { go(+b.getAttribute('data-go')); });
  });
  $('#prev').addEventListener('click', function () { go(cur - 1); });
  $('#next').addEventListener('click', function () { go(cur + 1); });
  $('#q-next').addEventListener('click', nextQ);
  $('#q-again').addEventListener('click', function () {
    qs.i = 0; qs.right = 0; $('#q-right').textContent = 0; renderQ();
  });
  $('#tab-house') && $('#tab-house').addEventListener('click', function () { });
}

function go(i) {
  cur = Math.max(0, Math.min(PAGE_NAMES.length - 1, i));
  if (window.__kpClose) window.__kpClose();
  $$('.page').forEach(function (p, k) { p.classList.toggle('on', k === cur); });
  $$('#tabs button').forEach(function (b, k) { b.setAttribute('aria-selected', k === cur ? 'true' : 'false'); });
  $('#prev').disabled = cur === 0;
  $('#next').disabled = cur === PAGE_NAMES.length - 1;
  if (cur === 0) initHero();
  if (cur === 1) initH1();
  if (cur === 2) initH2();
  if (cur === 3) initH3();
  if (cur === 4) initAct();
  if (cur === 5) initQuiz();
  var arr = liveStages[cur] || [];
  arr.forEach(function (st) { if (st && st.resize) setTimeout(function () { st.resize(); }, 60); });
  document.title = '第二单元 夏商周时期 · ' + PAGE_NAMES[cur];
}

/* ---------- 主循环 ---------- */
var lastT = 0;
function frame(t) {
  var dt = lastT ? Math.min(0.06, (t - lastT) / 1000) : 0.016;
  lastT = t;
  syncTexWait();
  var arr = liveStages[cur] || [];
  for (var i = 0; i < arr.length; i++) {
    var st = arr[i]; if (!st) continue;
    if (st.auto) { st.yaw += dt * 0.16; st.dirty = true; }
    if (st.dirty) { st.render(); st.dirty = false; }
  }
  requestAnimationFrame(frame);
}

/* ---------- 启动 ---------- */
function boot() {
  buildTabs();
  var b = $('#kp-toggle');
  b.addEventListener('click', function () {
    if (window.__kpClose) window.__kpClose();
    var off = document.body.classList.toggle('nokp');
    this.classList.toggle('on', !off);
    this.textContent = off ? '考点·隐' : '考点';
  });
  window.addEventListener('resize', function () {
    if (cur === 1) drawMap();
    if (cur === 2) layoutH2();
    if (cur === 4) drawAct();
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowRight' || e.key === 'PageDown') { go(cur + 1); }
    if (e.key === 'ArrowLeft' || e.key === 'PageUp') { go(cur - 1); }
    if (e.key === 'Escape' && window.__kpClose) window.__kpClose();
  });
  go(0);
  requestAnimationFrame(frame);
}

/* ---------- 考点：点开答案 · 跳到证据 ---------- */
function kpAct(a) {
  if (!a) return;
  var m = a.split(':');
  if (m[0] === 'st') { go(1); setStation(+m[1]); }
  else if (m[0] === 'ev') { go(2); play(+m[1]); }
  else if (m[0] === 'art') { go(3); pickArt(+m[1]); }
  else if (m[0] === 'act') { go(4); setAct(+m[1]); }
  else if (m[0] === 'page') { go(+m[1]); }
}
function kpCount() {
  var n = $$('.kp li.done').length;
  $$('.kp-n').forEach(function (el) { el.textContent = n + '/' + $$('.kp li').length; });
}
(function () {
  var pop = document.createElement('div');
  pop.className = 'kp-pop'; pop.id = 'kp-pop';
  pop.innerHTML = '<div class="tt" id="kp-tt"></div><div id="kp-tx"></div>' +
    '<a class="go" id="kp-go">查看证据 →</a>';
  document.body.appendChild(pop);
  var curLi = null;
  function place(li) {
    var r = li.getBoundingClientRect();
    var pw = pop.offsetWidth, ph = pop.offsetHeight;
    var left = Math.min(Math.max(12, r.left + r.width / 2 - pw / 2), innerWidth - pw - 12);
    var above = r.top - ph - 10;
    var top = above > 8 ? above : r.bottom + 10;
    pop.classList.toggle('up', above <= 8);
    pop.style.left = left + 'px'; pop.style.top = top + 'px';
    pop.style.setProperty('--ax', (r.left + r.width / 2 - left) + 'px');
  }
  function close() {
    pop.classList.remove('on');
    if (curLi) curLi.classList.remove('open');
    curLi = null;
  }
  window.__kpClose = close;
  document.addEventListener('click', function (e) {
    var li = e.target && e.target.closest ? e.target.closest('.kp li') : null;
    if (li) {
      e.stopPropagation();
      if (curLi === li) { close(); return; }
      if (curLi) curLi.classList.remove('open');
      curLi = li; li.classList.add('open');
      $('#kp-tt').textContent = li.querySelector('em').textContent + ' · ' + li.getAttribute('data-tt');
      $('#kp-tx').innerHTML = li.getAttribute('data-k');
      var g = li.getAttribute('data-go');
      var ge = $('#kp-go');
      ge.style.display = g ? 'inline-block' : 'none';
      ge.onclick = function (ev) { ev.stopPropagation(); kpAct(g); close(); };
      pop.classList.add('on');
      place(li);
      if (!li.classList.contains('done')) { li.classList.add('done'); kpCount(); }
      return;
    }
    if (pop.classList.contains('on') && !(e.target.closest && e.target.closest('#kp-pop'))) close();
  }, true);
  window.addEventListener('resize', function () { if (curLi) place(curLi); });
})();

/* 启动 */
boot();
