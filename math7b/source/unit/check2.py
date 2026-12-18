# -*- coding: utf-8 -*-
"""逐页、逐状态检查：对每个 data-state 容器的每个选项依次点击，检查文字越界 / 裁切 / 控制台报错。
用法：python3 check2.py <html> <tag> [--shot p1,p2]
"""
import os, shutil, sys
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.abspath(__file__))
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
      res.clip.push((el.tagName + '.' + cls).slice(0, 50) + ' ' + el.scrollHeight + '/' + el.clientHeight);
    }
    if (r.bottom > pr.bottom + 2 || r.right > pr.right + 2 || r.left < pr.left - 2 || r.top < pr.top - 2) {
      res.beyond.push((el.tagName + '.' + cls).slice(0, 50) + ' ' + Math.round(r.left) + ',' + Math.round(r.top) + ',' + Math.round(r.right) + ',' + Math.round(r.bottom));
    }
  });
  page.querySelectorAll('svg').forEach(svg => {
    const sr = svg.getBoundingClientRect();
    if (sr.width < 10) return;
    svg.querySelectorAll('text').forEach(t => {
      const r = t.getBoundingClientRect();
      if (r.width < 1) return;
      if (r.left < sr.left - 1 || r.right > sr.right + 1 || r.top < sr.top - 1 || r.bottom > sr.bottom + 1) {
        res.svgOut.push('"' + (t.textContent || '').slice(0, 14) + '" ' + Math.round(r.left - sr.left) + '..' + Math.round(r.right - sr.left) + ' x ' + Math.round(r.top - sr.top) + '..' + Math.round(r.bottom - sr.top) + ' (svg ' + Math.round(sr.width) + 'x' + Math.round(sr.height) + ')');
      }
    });
  });
  return res;
}
"""

def run(html, tag, shot_pages=None):
    shotdir = os.path.join(ROOT, '_shots', tag + '_states')
    os.makedirs(shotdir, exist_ok=True)
    tmp = '/tmp/_deck_%s.html' % tag
    shutil.copy(html, tmp)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/local/bin/chromium', args=['--no-sandbox'])
        pg = b.new_page(viewport={'width': 1920, 'height': 1080})
        logs = []
        pg.on('console', lambda m: logs.append(m.type + ': ' + m.text) if m.type in ('error', 'warning') else None)
        pg.on('pageerror', lambda e: logs.append('PAGEERROR: ' + str(e)))
        pg.goto('file://' + tmp)
        pg.wait_for_timeout(800)
        n = pg.evaluate("document.querySelectorAll('.page').length")
        bad = 0
        for i in range(n):
            pg.evaluate("go(%d)" % i)
            pg.wait_for_timeout(200)
            states = pg.evaluate("Array.from(document.querySelectorAll('.page')[%d].querySelectorAll('[data-state]')).map(e => ({k: e.getAttribute('data-state'), n: e.querySelectorAll('[data-v]').length}))" % i)
            if not states:
                r = pg.evaluate(JS, i)
                msgs = []
                if r['clip']: msgs.append('CLIP ' + ' | '.join(r['clip']))
                if r['beyond']: msgs.append('BEYOND ' + ' | '.join(r['beyond'][:5]))
                if r['svgOut']: msgs.append('SVGOUT ' + ' | '.join(r['svgOut'][:6]))
                if msgs:
                    bad += 1; print('[%s p%d]' % (tag, i), '\n   '.join(msgs))
                continue
            # 逐个容器逐个值点击（只处理每页第一个/所有容器：逐个点、检查、最后恢复）
            for st in states:
                for v in range(st['n']):
                    pg.evaluate("(a) => { const box = document.querySelectorAll('.page')[%d].querySelector('[data-state=\"' + a.k + '\"]'); if (!box) return; const bs = box.querySelectorAll('[data-v]'); if (bs[%d]) bs[%d].click(); }" % (i, v, v), st)
                    pg.wait_for_timeout(120)
                    r = pg.evaluate(JS, i)
                    msgs = []
                    if r['clip']: msgs.append('CLIP ' + ' | '.join(r['clip']))
                    if r['beyond']: msgs.append('BEYOND ' + ' | '.join(r['beyond'][:5]))
                    if r['svgOut']: msgs.append('SVGOUT ' + ' | '.join(r['svgOut'][:6]))
                    if msgs:
                        bad += 1; print('[%s p%d %s=%d]' % (tag, i, st['k'], v), '\n   '.join(msgs))
                    if shot_pages and i in shot_pages:
                        pg.screenshot(path=os.path.join(shotdir, 'p%02d_%s%d.png' % (i, st['k'], v)))
        if logs:
            print('[%s console]' % tag, logs[:15])
        print('== %s states: %d pages, %d issues' % (tag, n, bad))
        b.close()
    return bad

if __name__ == '__main__':
    html = sys.argv[1]; tag = sys.argv[2]
    sp = None
    if len(sys.argv) > 4 and sys.argv[3] == '--shot':
        sp = set(int(x) for x in sys.argv[4].split(','))
    run(html, tag, sp)