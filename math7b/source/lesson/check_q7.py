# -*- coding: utf-8 -*-
"""用法：python3 check_q7.py <html> <tag> [--states]
逐页截图到 ../_shots/<tag>/pN.png；--states 额外截第 2 页每个 chips 状态 p1_sK.png。"""
import os, sys, shutil
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(ROOT), '_shots')
JS = r"""
(i) => {
  const page = document.querySelectorAll('.page')[i];
  const pr = page.getBoundingClientRect();
  const res = {clip: [], beyond: [], svgOut: []};
  page.querySelectorAll('*').forEach(el => {
    if (el.closest('svg')) return;
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') return;
    const r = el.getBoundingClientRect();
    if (r.width < 1 || r.height < 1) return;
    const cls = (typeof el.className === 'string') ? el.className : (el.getAttribute('class') || '');
    if ((cs.overflow === 'hidden' || cs.overflowY === 'hidden') && (el.scrollHeight > el.clientHeight + 3 || el.scrollWidth > el.clientWidth + 3)) {
      res.clip.push((el.tagName + '.' + cls).slice(0, 50) + ' sh=' + el.scrollHeight + '/' + el.clientHeight + ' sw=' + el.scrollWidth + '/' + el.clientWidth);
    }
    if (r.bottom > pr.bottom + 2 || r.right > pr.right + 2 || r.left < pr.left - 2 || r.top < pr.top - 2) {
      res.beyond.push((el.tagName + '.' + cls).slice(0, 40) + ' ' + Math.round(r.left) + ',' + Math.round(r.top) + ',' + Math.round(r.right) + ',' + Math.round(r.bottom));
    }
  });
  page.querySelectorAll('svg').forEach(svg => {
    if (getComputedStyle(svg).display === 'none') return;
    const sr = svg.getBoundingClientRect();
    if (sr.width < 10) return;
    svg.querySelectorAll('text').forEach(t => {
      const r = t.getBoundingClientRect();
      if (r.width < 1) return;
      if (r.left < sr.left - 1 || r.right > sr.right + 1 || r.top < sr.top - 1 || r.bottom > sr.bottom + 1) {
        res.svgOut.push('"' + (t.textContent || '').slice(0, 14) + '"');
      }
    });
  });
  return res;
}
"""
def run(html, tag, states=False):
    outdir = os.path.join(OUT, tag); os.makedirs(outdir, exist_ok=True)
    tmp = '/tmp/_q7deck.html'; shutil.copy(html, tmp)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/local/bin/chromium', args=['--no-sandbox'])
        pg = b.new_page(viewport={'width': 1920, 'height': 1080})
        logs = []
        pg.on('console', lambda m: logs.append(m.type + ': ' + m.text) if m.type in ('error', 'warning') else None)
        pg.on('pageerror', lambda e: logs.append('PAGEERROR: ' + str(e)))
        pg.goto('file://' + tmp); pg.wait_for_timeout(800)
        bad = 0
        for i in range(6):
            pg.click('.tabs button[data-p="%d"]' % i); pg.wait_for_timeout(330)
            pg.screenshot(path=os.path.join(outdir, 'p%d.png' % i))
            r = pg.evaluate(JS, i); msgs = []
            if r['clip']: msgs.append('CLIP ' + ' | '.join(r['clip'][:5]))
            if r['beyond']: msgs.append('BEYOND ' + ' | '.join(r['beyond'][:5]))
            if r['svgOut']: msgs.append('SVGOUT ' + ' | '.join(r['svgOut'][:6]))
            if msgs:
                bad += 1; print('[%s p%d]' % (tag, i), '\n   '.join(msgs))
        if states:
            pg.click('.tabs button[data-p="1"]'); pg.wait_for_timeout(300)
            n = pg.evaluate("document.querySelectorAll('#fig-chips button').length")
            for k in range(n):
                pg.click('#fig-chips button:nth-child(%d)' % (k + 1)); pg.wait_for_timeout(260)
                pg.screenshot(path=os.path.join(outdir, 'p1_s%d.png' % k))
        if logs: print('[%s console]' % tag, logs[:8])
        print('== %s: %d issues' % (tag, bad))
        b.close()
if __name__ == '__main__':
    run(sys.argv[1], sys.argv[2], '--states' in sys.argv)
