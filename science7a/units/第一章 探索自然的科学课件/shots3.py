from playwright.sync_api import sync_playwright
import os
HERE=os.path.dirname(os.path.abspath(__file__))
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'],executable_path='/usr/local/bin/chromium')
    pg=b.new_page(viewport={'width':1366,'height':768})
    errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.path.join(HERE,'第一章 探索自然的科学.html'));pg.wait_for_timeout(800)
    for i in range(8):
        pg.evaluate(f"document.querySelector('#tabs button[data-i=\"{i}\"]').click()");pg.wait_for_timeout(350)
        pg.screenshot(path=os.path.join(HERE,'预览',f'M_1366_p{i}.png'))
    b.close()
    print('errors',errs)
