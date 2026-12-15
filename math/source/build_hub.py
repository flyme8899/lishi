# -*- coding: utf-8 -*-
import json, html
# 本地课时链接：build.py 把 33 份课时生成到 source/，门户页在 math/，
# 故相对链接为 source/<课时文件>。第 6 章文件名用简称，与 L1..L8 的 short 一致。
SHORT6 = {'6.2':'线段射线直线','6.3':'线段比较','6.4':'线段和差','6.5':'角的度量',
          '6.6':'角比较','6.7':'角平分线','6.8':'余角补角'}
from urllib.parse import quote as _quote
def lesson_href(no, title):
    short = SHORT6.get(no, title)
    return 'source/' + _quote('%s %s·互动课件.html' % (no, short))
CH = [
 dict(no=1, name='有理数', sub='从自然数到有理数，建立数轴与绝对值的直观', app='app_17kuun5reum',
      pts=['正数与负数：用正负数表示相反意义的量', '有理数＝整数＋分数，可写成有限小数或循环小数', '数轴三要素：原点、正方向、单位长度', '绝对值是到原点的距离，永远不为负', '比较大小：数轴上右边的数总比左边大'],
      lessons=[('1.1','从自然数到有理数','app_17kv5tc8wmy'),('1.2','数轴','app_17kvfbgjr0w'),
               ('1.3','绝对值','app_17kv446bmbd'),('1.4','有理数的大小比较','app_17kv9z0p8fx')]),
 dict(no=2, name='有理数的运算', sub='加减乘除与乘方，先定符号再算绝对值', app='app_17kuxxh5k1m',
      pts=['加法：先定符号，再算绝对值', '减法统一成加法：减去一个数等于加它的相反数', '乘除：同号得正、异号得负，绝对值照常乘除', '乘方：底数、指数、幂，注意 −2⁴ 与 (−2)⁴ 不同', '混合运算：先括号，再乘方，然后乘除，最后加减'],
      lessons=[('2.1','有理数的加法','app_17kv9nhkb6t'),('2.2','有理数的减法','app_17kva8c4wwz'),
               ('2.3','有理数的乘法','app_17kv9uqt75u'),('2.4','有理数的除法','app_17kv2z7rfc5'),
               ('2.5','有理数的乘方','app_17kva6kqtqp'),('2.6','有理数的混合运算','app_17kv7jnfpb6'),
               ('2.7','近似数','app_17kvcskbptx')]),
 dict(no=3, name='实数', sub='平方根、立方根与无理数，数轴上的点一一对应', app='app_17kuwcb9suh',
      pts=['平方根：正数有两个，互为相反数；0 只有一个', '算术平方根取正的，√a ≥ 0', '无理数：无限不循环小数，不能写成分数', '实数与数轴上的点一一对应', '立方根：正负都可开，符号与原数一致'],
      lessons=[('3.1','平方根','app_17kva6krhau'),('3.2','从有理数到实数','app_17kvg2bamx7'),
               ('3.3','立方根','app_17kv5d9z971'),('3.4','实数的运算','app_17kv9yaym1x')]),
 dict(no=4, name='代数式', sub='用字母表示数，列式、求值、整式与合并同类项', app='app_17kv3zcvvaj',
      pts=['用字母表示数，书写要规范：1×a 写成 a', '列代数式：先找数量关系，再写式子', '代数式求值：代入加括号，按运算顺序算', '单项式看系数与次数，多项式看项数与次数', '合并同类项：系数相加，字母和指数不变'],
      lessons=[('4.1','列代数式','app_17kvg3mas8a'),('4.2','代数式的值','app_17kv446bynr'),
               ('4.3','整式','app_17kv96bhz6k'),('4.4','合并同类项','app_17kvgptpktw'),
               ('4.5','整式的加减','app_17kvdw5tjqh')]),
 dict(no=5, name='一元一次方程', sub='等式性质、解方程五步与应用题建模', app='app_17kv3urwwjg',
      pts=['一元一次方程：只含一个未知数、次数为 1、两边是整式', '等式性质：两边同加同减、同乘同除（除数不为 0）', '移项要变号，去括号注意符号', '解方程五步：去分母、去括号、移项、合并、系数化 1', '应用题：设未知数，找等量关系，检验作答'],
      lessons=[('5.1','认识方程','app_17kv9uwdw6u'),('5.2','等式的基本性质','app_17kv698kcn1'),
               ('5.3','一元一次方程和它的解','app_17kv9ynkyt9'),('5.4','一元一次方程的解法','app_17kvg3wv02j'),
               ('5.5','一元一次方程的应用','app_17kvfzaep4k')]),
 dict(no=6, name='图形的初步知识', sub='几何图形、线段与角，从实物抽象到图形', app='app_17kv6eu46gm',
      pts=['几何图形从实物抽象而来，分立体与平面', '线段有两个端点，射线一个，直线没有', '两点之间线段最短；两点确定一条直线', '线段的和差与中点：把一条线段分成两条相等线段', '角的度量与比较；余角互补角和为 90°、180°'],
      lessons=[('6.1','几何图形','app_17kv38nqw9m'),('6.2','线段、射线和直线','app_17kv4mt37vm'),
               ('6.3','线段的长短比较','app_17kv30gtu1b'),('6.4','线段的和差','app_17kv30gtwza'),
               ('6.5','角与角的度量','app_17kv64qz9gj'),('6.6','角的大小比较','app_17kv5smtfy9'),
               ('6.7','角的和差与角平分线','app_17kv7m7ry8c'),('6.8','余角和补角','app_17kv79nunhk')]),
]
total = sum(len(c['lessons']) for c in CH)
rail = []
for i,c in enumerate(CH):
    rail.append(f'''<button class="ch{' on' if i==0 else ''}" data-i="{i}">
      <span class="cno">{c['no']:02d}</span>
      <span class="cname">第{c['no']}章 · {c['name']}</span>
      <span class="cnum">{len(c['lessons'])} 课时</span></button>''')
cards = []
for i,c in enumerate(CH):
    L = ''.join(f'''<a class="ls" href="{lesson_href(no,title)}" target="_blank" rel="noopener">
        <span class="lno">{no}</span><span class="lt">{html.escape(title)}</span>
        <span class="lgo" aria-hidden="true">›</span></a>''' for no,title,app in c['lessons'])
    cn = '一二三四五六'[c['no']-1]
    cards.append(f'''<section class="panel{' on' if i==0 else ''}" data-i="{i}">
      <div class="cover"><img src="ch{c['no']}.jpg" alt="第{cn}章 {c['name']}封面"><span class="cbadge"><b>{c['no']:02d}</b>第{cn}章</span></div>
      <div class="phead">
        <div class="ptitle"><b>第{c['no']}章</b><h2>{c['name']}</h2></div>
        <div class="pact"><span class="unit">本章课时见下方 ↓</span>
        <span class="pnote">{len(c['lessons'])} 个课时 · 每课 6 页</span></div>
      </div>
      <p class="psub">{c['sub']}</p>
      <div class="grid">{L}</div>
      <div class="keybox"><b>本章要点</b><ul class="keypts">{''.join('<li>'+k+'</li>' for k in c['pts'])}</ul></div>
      <div class="tips">
        <div class="tip"><b>投影</b><span>按 F11 全屏，画面按 1920×1080 等比缩放，投到白板不会错位。</span></div>
        <div class="tip"><b>操作</b><span>点页签或按 ← → 换页；“点按钮换一换”可换情境、换数值。</span></div>
        <div class="tip"><b>小测</b><span>第 6 页点选项即时判分并给解析，适合当堂检测。</span></div>
      </div>
    </section>''')
page = f'''<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>浙教版七年级上册数学 · 全册互动课件</title>
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{height:100%;background:#1c1913;overflow:hidden}}
body{{font-family:"Noto Sans CJK SC","PingFang SC","Microsoft YaHei",sans-serif;color:#2B2620}}
h1,h2,.seal,.cname,.ptitle{{font-family:"Noto Serif SC","Songti SC",serif}}
a:focus-visible,button:focus-visible{{outline:3px solid rgba(122,79,163,.45);outline-offset:2px}}
input[type=range]{{accent-color:#7A4FA3;min-height:44px}}
#stage{{position:absolute;left:0;top:0;width:1920px;height:1080px;transform-origin:0 0;
  background-color:#F6F1E7;background-image:radial-gradient(rgba(122,79,163,.055) 1px,transparent 1.4px);
  background-size:22px 22px;display:flex;flex-direction:column}}
header{{height:84px;flex:none;display:flex;align-items:center;gap:14px;padding:0 40px;color:#FFFDF8;
  background:linear-gradient(135deg,#5E3B82 0%,#7A4FA3 58%,#9773B8 100%)}}
.seal{{width:46px;height:46px;flex:none;border:1px solid rgba(255,253,248,.45);background:rgba(255,253,248,.14);color:#FFFDF8;display:grid;place-items:center;font-size:24px;font-weight:700;border-radius:14px}}
h1{{font-size:27px;font-weight:600;letter-spacing:.5px}}
header .back{{display:inline-flex;align-items:center;min-height:44px;font-size:13.5px;color:#FFFDF8;text-decoration:none;
  border:1px solid rgba(255,253,248,.45);background:rgba(255,253,248,.10);padding:8px 15px;border-radius:999px;letter-spacing:.5px;transition:.16s}}
header .back:hover{{background:rgba(255,253,248,.22)}}
header .meta{{margin-left:auto;font-size:15px;color:rgba(255,253,248,.88);letter-spacing:.4px}}
header .meta b{{color:#F3D9A4;font-weight:700}}
main{{flex:1;display:grid;grid-template-columns:330px 1fr;min-height:0}}
nav{{border-right:1px solid rgba(120,100,70,.18);padding:22px 18px;display:flex;flex-direction:column;gap:10px;background:rgba(255,252,244,.45)}}
.ch{{display:grid;grid-template-columns:56px 1fr;grid-template-rows:auto auto;column-gap:10px;text-align:left;
  padding:12px 14px;border:1px solid transparent;border-radius:18px;background:transparent;cursor:pointer;font-family:inherit;min-height:64px;transition:.16s}}
.ch:hover{{background:rgba(255,255,255,.6)}}
.ch.on{{background:#FFFDF8;border-color:rgba(122,79,163,.42);box-shadow:0 10px 28px rgba(90,70,40,.08)}}
.cno{{grid-row:1/3;width:46px;height:46px;display:grid;place-items:center;font-size:19px;font-weight:700;line-height:1;
  color:#7A4FA3;background:rgba(122,79,163,.10);border:1px solid rgba(122,79,163,.28);border-radius:14px;font-family:Georgia,serif;align-self:center}}
.cname{{font-size:17px;font-weight:600;color:#2B2620}}
.cnum{{font-size:12.5px;color:#8B8170;margin-top:3px}}
section.panel{{display:none;padding:26px 34px 22px;min-height:0;overflow:auto}}
section.panel.on{{display:flex;flex-direction:column}}
.cover{{position:relative;flex:none;border-radius:18px;overflow:hidden;margin-bottom:20px;border:1px solid #E3D9C8}}
.cover img{{width:100%;height:168px;object-fit:cover;object-position:center 42%;display:block}}
.cover::after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,transparent 55%,rgba(43,26,60,.32))}}
.cbadge{{position:absolute;z-index:1;left:16px;top:16px;display:inline-flex;align-items:center;gap:7px;
 border-radius:999px;padding:6px 14px;background:#7A4FA3;color:#fff;font-size:12.5px;font-weight:700;
 letter-spacing:1px;box-shadow:0 6px 16px rgba(94,59,130,.35);font-family:"Noto Sans CJK SC",sans-serif}}
.cbadge b{{font-family:Georgia,serif;font-size:15px}}
.phead{{display:flex;align-items:flex-end;justify-content:space-between;gap:20px}}
.ptitle{{display:flex;align-items:baseline;gap:12px}}
.ptitle b{{font-size:15px;color:#7A4FA3;letter-spacing:2px}}
.ptitle h2{{font-size:36px;font-weight:700;letter-spacing:1px}}
.pact{{display:flex;align-items:center;gap:16px}}
.unit{{display:inline-flex;align-items:center;min-height:44px;padding:10px 18px;border-radius:999px;background:rgba(122,79,163,.10);border:1px solid rgba(122,79,163,.32);color:#7A4FA3;font-weight:600;
  text-decoration:none;font-size:15.5px;letter-spacing:.5px}}
.unit:hover{{background:rgba(122,79,163,.16)}}
.pnote{{font-size:13px;color:#8B8170}}
.psub{{margin:10px 0 20px;font-size:15.5px;color:#6E6453;border-left:3px solid #C9A227;padding-left:12px}}
.grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;align-content:start}}
.ls{{position:relative;display:grid;grid-template-columns:56px 1fr;grid-template-rows:auto auto;align-items:center;
  padding:16px 18px;background:#FFFDF8;border:1px solid #E3D9C8;border-radius:18px;
  text-decoration:none;color:inherit;transition:.18s;box-shadow:0 10px 28px rgba(90,70,40,.08)}}
@media(hover:hover) and (min-width:769px){{.ls:hover,.ch:hover{{transform:translateY(-2px);border-color:rgba(122,79,163,.45);box-shadow:0 12px 24px rgba(90,70,40,.12)}}}}
.lno{{grid-row:1/3;justify-self:start;font-family:Georgia,serif;font-size:15px;font-weight:700;color:#7A4FA3;
  background:rgba(122,79,163,.10);border:1px solid rgba(122,79,163,.25);border-radius:999px;padding:6px 10px;align-self:center}}
.lt{{font-size:19px;font-weight:600;line-height:1.25}}
.lgo{{font-size:24px;line-height:1;color:#7A4FA3;margin-top:2px}}
.keybox{{margin-top:20px;background:#FFFDF8;border:1px solid #E3D9C8;border-left:3px solid #7A4FA3;border-radius:18px;box-shadow:0 10px 28px rgba(90,70,40,.08);padding:14px 18px 12px}}
.keybox>b{{font-size:13px;letter-spacing:2px;color:#7A4FA3}}
.keypts{{list-style:none;margin-top:8px;display:grid;grid-template-columns:1fr 1fr;gap:6px 26px}}
.keypts li{{position:relative;padding-left:14px;font-size:14px;line-height:1.7;color:#5A5242}}
.keypts li::before{{content:"";position:absolute;left:0;top:.72em;width:5px;height:5px;border-radius:50%;background:#C9A227}}
.tips{{margin-top:auto;display:grid;grid-template-columns:repeat(3,1fr);gap:14px;padding-top:22px}}
.tip{{background:#FFFDF8;border:1px dashed rgba(122,79,163,.35);border-radius:18px;padding:14px 16px;display:flex;gap:10px;align-items:flex-start}}
.tip b{{flex:none;font-size:13px;color:#7A4FA3;letter-spacing:1px;background:rgba(122,79,163,.10);border:1px solid rgba(122,79,163,.30);border-radius:999px;padding:4px 10px}}
.tip span{{font-size:13.5px;line-height:1.6;color:#6E6453}}
footer{{flex:none;height:52px;display:flex;align-items:center;gap:18px;padding:0 40px;border-top:1px solid rgba(120,100,70,.16);font-size:13px;color:#8B8170}}
footer .dot{{width:5px;height:5px;border-radius:50%;background:#C9A227}}
@media(max-width:768px){{
html,body{{height:auto;overflow-x:hidden;overflow-y:auto}}
body{{-webkit-text-size-adjust:100%}}
button,a{{touch-action:manipulation}}
#stage{{position:static;width:100%;height:auto;min-height:100dvh;transform:none!important}}
header{{height:auto;flex-wrap:wrap;gap:10px;padding:12px 16px}}
header .back{{display:inline-flex;align-items:center;min-height:44px;padding:10px 14px;font-size:14px}}
.seal{{width:38px;height:38px;font-size:20px}}
h1{{font-size:20px;line-height:1.4;flex:1 1 200px}}
header .meta{{margin-left:0;width:100%;font-size:14px}}
main{{display:flex;flex-direction:column}}
nav{{flex-direction:row;overflow-x:auto;-webkit-overflow-scrolling:touch;padding:12px;gap:8px;border-right:0;border-bottom:1px solid rgba(120,100,70,.18)}}
.ch{{flex:none;min-width:176px;min-height:60px;padding:12px}}
.cno{{font-size:26px}}.cname{{font-size:16px}}.cnum{{font-size:13px}}
section.panel{{padding:18px 16px 22px;overflow:visible}}
.cover img{{height:132px}}
.phead{{flex-wrap:wrap;gap:10px}}
.ptitle h2{{font-size:28px}}
.pact{{flex-wrap:wrap}}
.unit{{display:inline-flex;align-items:center;min-height:48px;padding:12px 18px;font-size:15px}}
.pnote{{font-size:13.5px}}
.psub{{font-size:15.5px;line-height:1.7}}
.grid,.keypts,.tips{{grid-template-columns:1fr}}
.ls{{min-height:68px;padding:16px}}
.lt{{font-size:18px}}.lgo{{font-size:13px}}
.keypts li{{font-size:15px}}
.tip span{{font-size:14.5px}}
footer{{height:auto;flex-wrap:wrap;gap:8px 14px;padding:14px 16px;font-size:13.5px}}
}}
</style></head><body>
<div id="stage">
  <header><a class="back" href="../">初中三年</a><a class="back" href="../">门户</a><span style="color:rgba(255,253,248,.65)">/</span><a class="back" href="index.html">数学</a><a class="back" href="shelf.html">课件库总目录</a><div class="seal">形</div><h1>浙教版 · 七年级上册 数学 · 全册互动课件</h1>
    <div class="meta"><b>6</b> 个单元 · <b>{total}</b> 个课时 · 每课 6 页 · 点卡片新标签打开</div></header>
  <main><nav>{''.join(rail)}</nav>{''.join(cards)}</main>
  <footer><span>浙教版 2024 秋版 · 七年级上册</span><span class="dot"></span>
    <span>← → 切换单元</span><span class="dot"></span><span>白板使用请按 F11 全屏，页面按 1920×1080 等比缩放</span></footer>
</div>
<script>
var W=1920,H=1080,stage=document.getElementById('stage');
function fit(){{if(innerWidth<=768){{stage.style.transform='none';return;}}var s=Math.min(innerWidth/W,innerHeight/H);stage.style.transform='translate('+((innerWidth-W*s)/2)+'px,'+((innerHeight-H*s)/2)+'px) scale('+s+')';}}
addEventListener('resize',fit);fit();
var chs=[].slice.call(document.querySelectorAll('.ch')),ps=[].slice.call(document.querySelectorAll('.panel'));
function go(i){{i=Math.max(0,Math.min(chs.length-1,i));chs.forEach(function(b,k){{b.classList.toggle('on',k===i)}});ps.forEach(function(p,k){{p.classList.toggle('on',k===i)}});}}
chs.forEach(function(b){{b.addEventListener('click',function(){{go(+b.dataset.i)}})}});
addEventListener('keydown',function(e){{var cur=ps.findIndex(function(p){{return p.classList.contains('on')}});
  if(e.key==='ArrowRight'||e.key==='ArrowDown')go(cur+1);if(e.key==='ArrowLeft'||e.key==='ArrowUp')go(cur-1);}});
</script></body></html>'''
open('hub.html','w',encoding='utf-8').write(page)
print('bytes', len(page.encode()), 'lessons', total)
