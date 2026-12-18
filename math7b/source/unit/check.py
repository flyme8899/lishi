# -*- coding: utf-8 -*-
"""用法：python3 check.py <html> <tag> [pages]
逐页切换并截图到 _shots/<tag>/pNN.png，同时做溢出 / SVG 越界 / 控制台报错检查。"""
import os, shutil, sys, json
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.abspath(__file__))
JS = r"""
(i) => {
  const page = document.querySelectorAll('.page')[i];
  const pr = page.getBoundingClientRect();
  const res = {clip: [], beyond: [], svgOut: [], svgCount: 0, txt: []};
  page.querySelectorAll('*').forEach(el => {
    if (el.closest('svg')) return;
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') return;
    const r = el.getBoundingClientRect();
    if (r.width < 1 || r.height < 1) return;
    const cls = (typeof el.className === 'string') ? el.className : (el.getAttribute('class') || '');
    if ((cs.overflow === 'hidden' || cs.overflowY === 'hidden') && (el.scrollHeight > el.clientHeight + 3 || el.scrollWidth > el.clientWidth + 3)) {
      if (!el.closest('.hide'))
        res.clip.push((el.tagName + '.' + cls).slice(0, 60) + ' sh=' + el.scrollHeight + '/' + el.clientHeight + ' sw=' + el.scrollWidth + '/' + el.clientWidth);
    }
    if (r.bottom > pr.bottom + 2 || r.right > pr.right + 2 || r.left < pr.left - 2 || r.top < pr.top - 2) {
      res.beyond.push((el.tagName + '.' + cls).slice(0, 60) + ' ' + Math.round(r.left) + ',' + Math.round(r.top) + ',' + Math.round(r.right) + ',' + Math.round(r.bottom));
    }
  });
  page.querySelectorAll('svg').forEach(svg => {
    if (getComputedStyle(svg).display === 'none') return;
    const sr = svg.getBoundingClientRect();
    if (sr.width < 10) return;
    res.svgCount++;
    svg.querySelectorAll('text').forEach(t => {
      const r = t.getBoundingClientRect();
      if (r.width < 1) return;
      if (r.left < sr.left - 1 || r.right > sr.right + 1 || r.top < sr.top - 1 || r.bottom > sr.bottom + 1) {
        res.svgOut.push('"' + (t.textContent || '').slice(0, 16) + '" ' + Math.round(r.left - sr.left) + '..' + Math.round(r.right - sr.left) + ' x  ' + Math.round(r.top - sr.top) + '..' + Math.round(r.bottom - sr.top) + ' (svg ' + Math.round(sr.width) + 'x' + Math.round(sr.height) + ')');
      }
    });
  });
  return res;
}
"""

def run(html, tag, pages=None):
    outdir = os.path.join(ROOT, '_shots', tag)
    os.makedirs(outdir, exist_ok=True)
    tmp = '/tmp/_deck_%s.html' % tag
    shutil.copy(html, tmp)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/local/bin/chromium', args=['--no-sandbox'])
        pg = b.new_page(viewport={'width': 1920, 'height': 1080})
        logs = []
        pg.on('console', lambda m: logs.append(m.type + ': ' + m.text) if m.type in ('error', 'warning') else None)
        pg.on('pageerror', lambda e: logs.append('PAGEERROR: ' + str(e)))
        pg.goto('file://' + tmp)
        pg.wait_for_timeout(900)
        n = pg.evaluate("document.querySelectorAll('.page').length")
        bad = 0
        for i in range(n):
            pg.evaluate("go(%d)" % i)
            pg.wait_for_timeout(320)
            if pages is None or i in pages:
                pg.screenshot(path=os.path.join(outdir, 'p%02d.png' % i))
            r = pg.evaluate(JS, i)
            msgs = []
            if r['clip']: msgs.append('CLIP ' + ' | '.join(r['clip']))
            if r['beyond']: msgs.append('BEYOND ' + ' | '.join(r['beyond'][:6]))
            if r['svgOut']: msgs.append('SVGOUT ' + ' | '.join(r['svgOut'][:8]))
            if msgs:
                bad += 1
                print('[%s p%d]' % (tag, i), '\n   '.join(msgs))
        if logs:
            print('[%s console]' % tag, logs[:12])
        print('== %s: %d pages, %d with issues' % (tag, n, bad))
        b.close()
    return bad

if __name__ == '__main__':
    html = sys.argv[1]; tag = sys.argv[2]
    pages = set(int(x) for x in sys.argv[3].split(',')) if len(sys.argv) > 3 else None
    run(html, tag, pages)