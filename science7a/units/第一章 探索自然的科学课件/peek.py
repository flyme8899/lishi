from playwright.sync_api import sync_playwright
import os
HERE=os.path.dirname(os.path.abspath(__file__))
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'],executable_path='/usr/local/bin/chromium')
    pg=b.new_page(viewport={'width':1920,'height':1080})
    pg.goto('file://'+os.path.join(HERE,'第一章 探索自然的科学.html'));pg.wait_for_timeout(800)
    pg.evaluate("document.querySelector('#tabs button[data-i=\"1\"]').click()");pg.wait_for_timeout(300)
    for i,n in [(2,'物质构成'),(3,'生命来源'),(1,'宇宙中心')]:
        pg.evaluate(f"document.querySelectorAll('#recog-tabs button')[{i}].click()");pg.wait_for_timeout(300)
        pg.locator('#recog-svg').screenshot(path=os.path.join(HERE,'预览',f'R{i}_{n}.png'))
    b.close()
print('ok')
