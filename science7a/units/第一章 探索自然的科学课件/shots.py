#!/usr/bin/env python3
"""按页截取课件（1920×1080），并可执行一组交互后再截。"""
import json, os, sys
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
FILE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '第一章 探索自然的科学.html')
OUT = os.path.join(HERE, '预览')
os.makedirs(OUT, exist_ok=True)

PAGES = ['首页', '科学并不神秘', '长度测量', '体积测量', '温度测量', '科学实验室', '科学探究', '学习评价']

with sync_playwright() as p:
    b = p.chromium.launch(args=['--no-sandbox'], executable_path='/usr/local/bin/chromium')
    pg = b.new_page(viewport={'width': 1920, 'height': 1080}, device_scale_factor=1)
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('console', lambda m: errs.append('console:' + m.text) if m.type == 'error' else None)
    pg.goto('file://' + FILE)
    pg.wait_for_timeout(900)
    for i, name in enumerate(PAGES):
        pg.evaluate(f"document.querySelector('#tabs button[data-i=\"{i}\"]').click()")
        pg.wait_for_timeout(450)
        pg.screenshot(path=os.path.join(OUT, f'{i}_{name}.png'))
    print('errors:', json.dumps(errs, ensure_ascii=False))
    b.close()
print('done ->', OUT)
