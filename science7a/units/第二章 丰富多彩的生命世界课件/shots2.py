from playwright.sync_api import sync_playwright
URL='file:///home/user/Doubao/chats/38460160101615874/第二章 丰富多彩的生命世界课件/第二章 丰富多彩的生命世界.html'
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'],executable_path='/usr/local/bin/chromium')
    for w,h in [(1920,1080),(1366,768)]:
        pg=b.new_page(viewport={'width':w,'height':h}); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.on('console',lambda m: errs.append('console:'+m.text) if m.type=='error' else None)
        pg.goto(URL); pg.wait_for_timeout(900)
        for i in range(8):
            pg.click('[data-i="%d"]'%i); pg.wait_for_timeout(800)
            pg.screenshot(path='/tmp/w%d_%d.png'%(w,i))
        print(w,h,'errors:',errs); pg.close()
    b.close()
