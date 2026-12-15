# -*- coding: utf-8 -*-
BOOKS = [
 dict(tag='七上', name='七年级上册', state='已上线', on=True,
      data='6 个单元 · 33 个课时 · 每课 6 页',
      chips=['有理数','有理数的运算','实数','代数式','一元一次方程','图形的初步知识'], desc='有理数、有理数的运算、实数、代数式、一元一次方程、图形的初步知识',
      url='index.html', act='进入数学小册 →'),
 dict(tag='七下', name='七年级下册', state='位置预留', on=False,
      data='待制作',
      chips=[], desc='位置已留好，教材内容与课时清单确认后按同一套模板制作', url='', act='待制作'),
 dict(tag='八上', name='八年级上册', state='位置预留', on=False,
      data='待制作',
      chips=[], desc='位置已留好，教材内容与课时清单确认后按同一套模板制作', url='', act='待制作'),
 dict(tag='八下', name='八年级下册', state='位置预留', on=False,
      data='待制作',
      chips=[], desc='位置已留好，教材内容与课时清单确认后按同一套模板制作', url='', act='待制作'),
]
cards=[]
for i,b in enumerate(BOOKS):
    inner = f'''<div class="tag">{b['tag']}</div>
      <div class="info">
        <div class="row1"><h2>{b['name']}</h2><span class="state{' on' if b['on'] else ''}">{b['state']}</span></div>
        <div class="data">{b['data']}</div>
        <p class="desc">{b['desc']}</p>
        {('<div class="chips">'+''.join('<span>'+x+'</span>' for x in b['chips'])+'</div>') if b['chips'] else ''}
        {('<a class="enter" href="'+b['url']+'" target="_blank" rel="noopener">'+b['act']+'</a>') if b['on'] else ('<span class="soon">'+b['act']+'</span>')}
      </div>'''
    cards.append(f'<section class="book{" on" if b["on"] else ""}">{inner}</section>')
page=f'''<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>浙教版初中数学 · 互动课件库</title>
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{height:100%;background:#1c1913;overflow:hidden}}
body{{font-family:"Noto Serif CJK SC","Source Han Serif SC",Georgia,serif;color:#2A241B}}
#stage{{position:absolute;left:0;top:0;width:1920px;height:1080px;transform-origin:0 0;
  background:#F6F1E7;display:flex;flex-direction:column}}
header{{height:84px;flex:none;display:flex;align-items:center;gap:18px;padding:0 40px;background:#2A241D;color:#F6EEDF}}
.seal{{width:44px;height:44px;border:1.5px solid #8F63B3;color:#C9AEE0;display:grid;place-items:center;font-size:24px;font-weight:700;border-radius:6px}}
h1{{font-size:27px;font-weight:600;letter-spacing:.5px}}
header .meta{{margin-left:auto;font-size:15px;color:#C9B79B}}
header .meta b{{color:#F0D9A8}}
main{{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:auto auto;align-content:center;gap:22px;padding:30px 40px;min-height:0}}
.book{{display:grid;grid-template-columns:150px 1fr;align-items:center;gap:26px;padding:26px 30px;border-radius:14px;
  background:rgba(255,253,246,.92);border:1px solid rgba(120,100,70,.20);box-shadow:0 4px 14px rgba(90,70,40,.06)}}
.book.on{{border-color:rgba(124,77,158,.42);box-shadow:0 12px 28px rgba(90,70,40,.14)}}
.book:not(.on){{background:rgba(250,246,236,.55);border-style:dashed}}
.tag{{width:150px;height:150px;align-self:center;display:grid;place-items:center;border-radius:10px;font-size:44px;letter-spacing:2px;
  background:rgba(201,162,39,.12);color:#7C4D9E;font-weight:700}}
.book:not(.on) .tag{{background:rgba(120,100,70,.08);color:#B3A894}}
.info{{display:flex;flex-direction:column;min-width:0}}
.row1{{display:flex;align-items:center;gap:12px}}
h2{{font-size:31px;letter-spacing:1px}}
.state{{font-size:12px;padding:3px 8px;border-radius:4px;border:1px solid rgba(120,100,70,.35);color:#8B8170}}
.state.on{{border-color:rgba(124,77,158,.45);color:#7C4D9E;background:rgba(124,77,158,.06)}}
.data{{margin-top:6px;font-size:14.5px;color:#7C4D9E;letter-spacing:.5px}}
.desc{{margin-top:10px;font-size:14.5px;line-height:1.75;color:#6E6453}}
.chips{{margin-top:12px;display:flex;flex-wrap:wrap;gap:7px}}
.chips span{{font-size:12.5px;color:#6E6453;border:1px solid rgba(120,100,70,.25);border-radius:999px;padding:3px 10px;background:rgba(255,255,255,.5)}}
.enter,.soon{{margin-top:18px;align-self:flex-start;display:inline-block;padding:10px 20px;border-radius:8px;font-size:15.5px;text-decoration:none}}
.enter{{background:#7C4D9E;color:#FFF8EC;box-shadow:0 6px 16px rgba(124,77,158,.22)}}
.enter:hover{{background:#68408A}}
.soon{{border:1px dashed rgba(120,100,70,.35);color:#9A8F7C;background:transparent}}
footer{{flex:none;height:52px;display:flex;align-items:center;gap:18px;padding:0 40px;border-top:1px solid rgba(120,100,70,.16);font-size:13px;color:#8B8170}}
footer .dot{{width:5px;height:5px;border-radius:50%;background:#C9A227}}
@media(max-width:768px){{
html,body{{height:auto;overflow-x:hidden;overflow-y:auto}}
body{{-webkit-text-size-adjust:100%}}
a{{touch-action:manipulation}}
#stage{{position:static;width:100%;height:auto;min-height:100dvh;transform:none!important}}
header{{height:auto;flex-wrap:wrap;gap:10px;padding:12px 16px}}
.seal{{width:38px;height:38px;font-size:20px}}
h1{{font-size:20px;line-height:1.4;flex:1 1 200px}}
header .meta{{margin-left:0;width:100%;font-size:14px}}
main{{grid-template-columns:1fr;grid-template-rows:none;align-content:start;gap:14px;padding:16px}}
.book{{grid-template-columns:1fr;gap:14px;padding:18px}}
.tag{{width:76px;height:76px;font-size:30px}}
h2{{font-size:24px}}
.state{{font-size:13px;padding:4px 9px}}
.data{{font-size:15px}}
.desc{{font-size:15px}}
.chips span{{font-size:13.5px;padding:5px 11px}}
.enter,.soon{{display:inline-flex;align-items:center;min-height:50px;padding:13px 20px;font-size:16px}}
footer{{height:auto;flex-wrap:wrap;gap:8px 14px;padding:14px 16px;font-size:13.5px}}
}}
</style></head><body>
<div id="stage">
 <header><a href="../" style="color:#F6EEDF;text-decoration:none;font-weight:700;letter-spacing:1px">初中三年</a><a href="../" style="color:#D8C6A8;text-decoration:none;font-size:13.5px">门户</a><span style="color:#C9B79B">/</span><a href="index.html" style="color:#D8C6A8;text-decoration:none;font-size:13.5px">数学</a><div class="seal">数</div><h1>浙教版 · 初中数学 · 互动课件库</h1>
   <div class="meta"><b>1</b> 册已上线 · <b>3</b> 册预留位置</div></header>
 <main>{''.join(cards)}</main>
 <footer><span>浙教版 2024 秋版</span><span class="dot"></span><span>七上：6 单元 33 课时已上线</span><span class="dot"></span><span>其余三册位置已留好，可直接续做</span></footer>
</div>
<script>
var W=1920,H=1080,stage=document.getElementById('stage');
function fit(){{if(innerWidth<=768){{stage.style.transform='none';return;}}var s=Math.min(innerWidth/W,innerHeight/H);stage.style.transform='translate('+((innerWidth-W*s)/2)+'px,'+((innerHeight-H*s)/2)+'px) scale('+s+')';}}
addEventListener('resize',fit);fit();
</script></body></html>'''
open('shelf.html','w',encoding='utf-8').write(page)
print('bytes',len(page.encode()))
