(function () {
  'use strict';
  var KEY = 'lishi-7a-viewed-v1';
  var cards = Array.prototype.slice.call(document.querySelectorAll('.lesson-card'));
  var sections = Array.prototype.slice.call(document.querySelectorAll('.unit-section'));
  var filters = Array.prototype.slice.call(document.querySelectorAll('#filters button'));
  var search = document.getElementById('search');
  var count = document.getElementById('search-count');
  var empty = document.getElementById('empty');
  var currentUnit = 'all';

  function readViewed() {
    try { return JSON.parse(localStorage.getItem(KEY) || '[]'); } catch (e) { return []; }
  }
  function saveViewed(list) {
    try { localStorage.setItem(KEY, JSON.stringify(list.slice(-80))); } catch (e) {}
  }
  function markViewed() {
    var viewed = readViewed();
    cards.forEach(function (c) {
      if (viewed.indexOf(c.dataset.id) >= 0) {
        c.classList.add('viewed');
        if (!c.querySelector('.viewed-mark')) {
          var b = document.createElement('span');
          b.className = 'viewed-mark';
          b.textContent = '已浏览';
          var thumb = c.querySelector('.thumb');
          if (thumb) thumb.appendChild(b);
        }
      }
      c.addEventListener('click', function () {
        var v = readViewed();
        v.push(c.dataset.id);
        saveViewed(v);
      });
    });
  }
  function apply() {
    var q = (search && search.value || '').trim().toLowerCase();
    var visible = 0;
    cards.forEach(function (c) {
      var okUnit = currentUnit === 'all' || c.dataset.unit === currentUnit;
      var okText = !q || (c.dataset.search || '').indexOf(q) >= 0;
      c.style.display = (okUnit && okText) ? '' : 'none';
      if (okUnit && okText) visible++;
    });
    sections.forEach(function (s) {
      var any = s.querySelectorAll('.lesson-card:not([style*="display: none"])').length > 0;
      s.classList.toggle('hide', !any);
    });
    if (count) count.textContent = visible + ' / 21 课';
    if (empty) empty.classList.toggle('show', visible === 0);
  }
  filters.forEach(function (b) {
    b.addEventListener('click', function () {
      filters.forEach(function (x) { x.classList.remove('on'); });
      b.classList.add('on');
      currentUnit = b.dataset.filter;
      apply();
    });
  });
  if (search) search.addEventListener('input', apply);
  markViewed();
  apply();
})();
