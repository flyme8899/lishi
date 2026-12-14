#!/usr/bin/env python3
"""交互状态与不同分辨率自查：点击关键控件后截图。"""
import json, os
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(HERE, '第一章 探索自然的科学.html')
OUT = os.path.join(HERE, '预览')
os.makedirs(OUT, exist_ok=True)

def go(pg, i):
    pg.evaluate(f"document.querySelector('#tabs button[data-i=\"{i}\"]').click()")
    pg.wait_for_timeout(300)

with sync_playwright() as p:
    b = p.chromium.launch(args=['--no-sandbox'], executable_path='/usr/local/bin/chromium')
    errs = []

    # 1) 1920：交互态
    pg = b.new_page(viewport={'width': 1920, 'height': 1080}, device_scale_factor=1)
    pg.on('pageerror', lambda e: errs.append('1920:' + str(e)))
    pg.on('console', lambda m: errs.append('1920 console:' + m.text) if m.type == 'error' else None)
    pg.goto('file://' + FILE); pg.wait_for_timeout(800)

    go(pg, 3)
    pg.click('#vol-stone button[data-v="1"]'); pg.wait_for_timeout(350)
    pg.screenshot(path=os.path.join(OUT, 'S1_体积_放入石块.png'))
    pg.eval_on_selector('#vol-eye', "e=>{e.value=22;e.dispatchEvent(new Event('input',{bubbles:true}))}"); pg.wait_for_timeout(350)
    pg.screenshot(path=os.path.join(OUT, 'S2_体积_俯视.png'))

    go(pg, 4)
    pg.click('#tmp-mode button[data-v="1"]'); pg.wait_for_timeout(300)
    pg.screenshot(path=os.path.join(OUT, 'S3_温度_碰底.png'))
    pg.click('#tmp-mode button[data-v="2"]'); pg.wait_for_timeout(300)
    pg.screenshot(path=os.path.join(OUT, 'S4_温度_取出.png'))
    pg.click('#cli-shake'); pg.wait_for_timeout(250)
    pg.screenshot(path=os.path.join(OUT, 'S5_体温计_甩后.png'))

    go(pg, 6)
    pg.click('#inv-seg button[data-v="1"]'); pg.wait_for_timeout(250)
    pg.click('#inv-next'); pg.click('#inv-next'); pg.wait_for_timeout(300)
    pg.screenshot(path=os.path.join(OUT, 'S6_探究_小电扇.png'))
    pg.click('#inv-seg button[data-v="2"]'); pg.wait_for_timeout(300)
    pg.screenshot(path=os.path.join(OUT, 'S7_探究_身高脚印.png'))

    go(pg, 7)
    pg.click('#qz-opts .opt:nth-child(1)'); pg.wait_for_timeout(250)
    pg.screenshot(path=os.path.join(OUT, 'S8_评价_答对.png'))
    pg.click('#qz-next'); pg.wait_for_timeout(200)
    pg.click('#qz-opts .opt:nth-child(4)'); pg.wait_for_timeout(250)
    pg.screenshot(path=os.path.join(OUT, 'S9_评价_答错.png'))

    # 考点面板
    go(pg, 3)
    pg.click('#kp-toggle'); pg.wait_for_timeout(400)
    pg.screenshot(path=os.path.join(OUT, 'S10_考点面板.png'))
    pg.close()

    # 2) 1366×768
    pg2 = b.new_page(viewport={'width': 1366, 'height': 768}, device_scale_factor=1)
    pg2.on('pageerror', lambda e: errs.append('1366:' + str(e)))
    pg2.on('console', lambda m: errs.append('1366 console:' + m.text) if m.type == 'error' else None)
    pg2.goto('file://' + FILE); pg2.wait_for_timeout(800)
    for i, n in [(1, 'p1'), (3, 'p3'), (6, 'p6'), (7, 'p7')]:
        go(pg2, i)
        pg2.screenshot(path=os.path.join(OUT, f'S_1366_{n}.png'))
    pg2.close()

    print('errors:', json.dumps(errs, ensure_ascii=False))
    b.close()
print('done')
