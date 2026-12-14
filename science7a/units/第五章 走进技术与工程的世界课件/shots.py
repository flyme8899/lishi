from playwright.sync_api import sync_playwright
URL='file:///home/user/Doubao/chats/38460160101615874/第五章 走进技术与工程的世界课件/第五章 走进技术与工程的世界.html'
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'],executable_path='/usr/local/bin/chromium')
    for w,h in [(1920,1080),(1366,768)]:
        pg=b.new_page(viewport={'width':w,'height':h}); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.on('console',lambda m: errs.append('console:'+m.text) if m.type=='error' else None)
        pg.goto(URL); pg.wait_for_timeout(700)
        for i in range(9):
            pg.evaluate("i=>document.querySelector('[data-i=\"'+i+'\"]').click()", i); pg.wait_for_timeout(900)
            pg.screenshot(path='/tmp/c5_%d_%d.png'%(w,i))
        print(w,h,'errors:',errs); pg.close()
    b.close()
