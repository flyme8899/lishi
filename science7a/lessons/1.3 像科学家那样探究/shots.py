import sys
from playwright.sync_api import sync_playwright
URL='file:///home/user/Doubao/chats/38460160101615874/单课时课件 七年级上册/单课时课件 七年级上册/1.3 像科学家那样探究.html'
def run(w,h):
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'],executable_path='/usr/local/bin/chromium')
        pg=b.new_page(viewport={'width':w,'height':h})
        errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto(URL); pg.wait_for_timeout(600)
        n=pg.evaluate("document.querySelectorAll('.page').length")
        for i in range(n):
            pg.screenshot(path=f'/tmp/s_{w}_{i}.png')
            if i<n-1: pg.evaluate("document.querySelector('#next').click()"); pg.wait_for_timeout(260)
        print(w,h,'pages',n,'errors',errs[:5])
        b.close()
run(1920,1080)
run(1366,768)
