from playwright.sync_api import sync_playwright
URL='file:///home/user/Doubao/chats/38460160101615874/单课时课件 七年级上册/第一章 单课时课件.html'
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'],executable_path='/usr/local/bin/chromium')
    pg=b.new_page(viewport={'width':1920,'height':1080})
    pg.goto(URL); pg.wait_for_timeout(400)
    pg.evaluate("document.querySelectorAll('#next')[0].click()")
    pg.evaluate("document.querySelectorAll('#next')[0].click()")
    pg.wait_for_timeout(300)
    r=pg.evaluate("""()=>{
      const pg=document.querySelectorAll('.page')[2];
      const card=pg.querySelector('.card');
      const body=card.querySelector('.card-body');
      const d=body.firstElementChild;
      const out=[['card',card],['body',body],['grid',d]];
      return out.map(([n,e])=>{const r=e.getBoundingClientRect();const cs=getComputedStyle(e);
        return n+': h='+r.height.toFixed(0)+' flex='+cs.flex+' display='+cs.display+' rows='+cs.gridTemplateRows;}).join('\\n');
    }""")
    print(r)
    b.close()
