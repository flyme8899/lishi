from playwright.sync_api import sync_playwright
import os
HERE=os.path.dirname(os.path.abspath(__file__))
NAME='第二章 丰富多彩的生命世界.html'
PAGES=['0_首页','1_显微镜','2_装片与细胞','3_植物','4_动物','5_分类','6_多样性','7_评价']
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'],executable_path='/usr/local/bin/chromium')
    pg=b.new_page(viewport={'width':1920,'height':1080})
    errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.path.join(HERE,NAME));pg.wait_for_timeout(900)
    for i,n in enumerate(PAGES):
        pg.evaluate(f"document.querySelector('#tabs button[data-i=\"{i}\"]').click()");pg.wait_for_timeout(400)
        pg.screenshot(path=os.path.join(HERE,'预览',f'{n}.png'))
    print('errors:',errs)
    b.close()
