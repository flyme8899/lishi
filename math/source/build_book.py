# -*- coding: utf-8 -*-
import base64, html, os
# 本地课时链接：build.py 把 33 份课时生成到 source/，门户页在 math/，
# 故相对链接为 source/<课时文件>。第 6 章文件名用简称，与 L1..L8 的 short 一致。
SHORT6 = {'6.2':'线段射线直线','6.3':'线段比较','6.4':'线段和差','6.5':'角的度量',
          '6.6':'角比较','6.7':'角平分线','6.8':'余角补角'}
from urllib.parse import quote as _quote
def lesson_href(no, title):
    short = SHORT6.get(no, title)
    return 'source/' + _quote('%s %s·互动课件.html' % (no, short))
CH=[
 dict(no=1,name='有理数',sub='从自然数到有理数，建立数轴与绝对值的直观',app='app_17kuun5reum',
   pts='正负数 · 数轴 · 绝对值',
   ls=[('1.1','从自然数到有理数','app_17kv5tc8wmy'),('1.2','数轴','app_17kvfbgjr0w'),('1.3','绝对值','app_17kv446bmbd'),('1.4','有理数的大小比较','app_17kv9z0p8fx')]),
 dict(no=2,name='有理数的运算',sub='加减乘除与乘方，先定符号再算绝对值',app='app_17kuxxh5k1m',
   pts='加法 · 减法 · 乘法 · 除法 · 乘方',
   ls=[('2.1','有理数的加法','app_17kv9nhkb6t'),('2.2','有理数的减法','app_17kva8c4wwz'),('2.3','有理数的乘法','app_17kv9uqt75u'),('2.4','有理数的除法','app_17kv2z7rfc5'),('2.5','有理数的乘方','app_17kva6kqtqp'),('2.6','有理数的混合运算','app_17kv7jnfpb6'),('2.7','近似数','app_17kvcskbptx')]),
 dict(no=3,name='实数',sub='平方根、立方根与无理数，数轴上的点一一对应',app='app_17kuwcb9suh',
   pts='平方根 · 立方根 · 无理数 · 实数运算',
   ls=[('3.1','平方根','app_17kva6krhau'),('3.2','从有理数到实数','app_17kvg2bamx7'),('3.3','立方根','app_17kv5d9z971'),('3.4','实数的运算','app_17kv9yaym1x')]),
 dict(no=4,name='代数式',sub='用字母表示数，列式、求值、整式与合并同类项',app='app_17kv3zcvvaj',
   pts='列代数式 · 求值 · 整式 · 合并同类项',
   ls=[('4.1','列代数式','app_17kvg3mas8a'),('4.2','代数式的值','app_17kv446bynr'),('4.3','整式','app_17kv96bhz6k'),('4.4','合并同类项','app_17kvgptpktw'),('4.5','整式的加减','app_17kvdw5tjqh')]),
 dict(no=5,name='一元一次方程',sub='等式性质、解方程五步与应用题建模',app='app_17kv3urwwjg',
   pts='认识方程 · 等式性质 · 解法 · 应用',
   ls=[('5.1','认识方程','app_17kv9uwdw6u'),('5.2','等式的基本性质','app_17kv698kcn1'),('5.3','一元一次方程和它的解','app_17kv9ynkyt9'),('5.4','一元一次方程的解法','app_17kvg3wv02j'),('5.5','一元一次方程的应用','app_17kvfzaep4k')]),
 dict(no=6,name='图形的初步知识',sub='几何图形、线段与角，从实物抽象到图形',app='app_17kv6eu46gm',
   pts='几何图形 · 线段 · 角 · 余角补角',
   ls=[('6.1','几何图形','app_17kv38nqw9m'),('6.2','线段、射线和直线','app_17kv4mt37vm'),('6.3','线段的长短比较','app_17kv30gtu1b'),('6.4','线段的和差','app_17kv30gtwza'),('6.5','角与角的度量','app_17kv64qz9gj'),('6.6','角的大小比较','app_17kv5smtfy9'),('6.7','角的和差与角平分线','app_17kv7m7ry8c'),('6.8','余角和补角','app_17kv79nunhk')]),
]
TOTAL=sum(len(c['ls']) for c in CH)
_here = os.path.dirname(os.path.abspath(__file__))
_cover_path = os.path.join(_here, 'img', 'hero_s.jpg')
if not os.path.exists(_cover_path):
    _b64 = _cover_path + '.b64'
    if os.path.exists(_b64):
        open(_cover_path, 'wb').write(base64.b64decode(''.join(open(_b64, encoding='utf-8').read().split())))
cover_src = ('data:image/jpeg;base64,%s' % base64.b64encode(open(_cover_path, 'rb').read()).decode()) \
    if os.path.exists(_cover_path) else ''  # 封面由 img/hero_s.jpg.b64 本地解码，不再外链

# ---- 统一改版：学科主页（纸面底 / 白卡 / 数学紫 #7A4FA3 / hero 渐变带）----
board = ''.join(
    '<a class="pb-row" href="#unit-%d"><span class="pb-no">%02d</span>'
    '<span class="pb-main"><b>第%d章 · %s</b><i>%s</i></span>'
    '<span class="pb-count">%d 课时</span><span class="pb-arrow" aria-hidden="true">›</span></a>'
    % (c['no'], c['no'], c['no'], c['name'], c['pts'], len(c['ls'])) for c in CH)

chapters = ''
for c in CH:
    lessons = ''.join(
        '<a class="lesson" href="%s"><span class="lno">%s</span>'
        '<span class="lt">%s</span><span class="lgo" aria-hidden="true">›</span></a>'
        % (lesson_href(no, title), no, html.escape(title))
        for no, title, app in c['ls'])
    chapters += (
        '<section class="chapter" id="unit-%d">'
        '<div class="ch-head"><span class="ch-no">%02d</span><div>'
        '<h2>第%d章 · %s</h2><p>%s</p></div>'
        '<span class="ch-count">%d 个课时</span></div>'
        '<div class="lessons">%s</div></section>'
        % (c['no'], c['no'], c['no'], c['name'], c['sub'], len(c['ls']), lessons))

page = f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>数学 · 七年级上册（浙教版）| 初中三年</title>
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
:root{{--bg:#F6F1E7;--surface:#FFFDF8;--ink:#2B2620;--muted:#6B6257;--line:#E3D9C8;
 --accent:#7A4FA3;--accent-deep:#5E3B82;--accent-soft:rgba(122,79,163,.10);--radius:18px;
 --shadow:0 10px 28px rgba(90,70,40,.08);
 --serif:"Noto Serif SC","Songti SC",serif;
 --sans:"Noto Sans CJK SC","PingFang SC","Microsoft YaHei",sans-serif}}
html{{scroll-behavior:smooth}}
body{{font-family:var(--sans);color:var(--ink);-webkit-font-smoothing:antialiased;background-color:var(--bg);
 background-image:radial-gradient(rgba(122,79,163,.055) 1px,transparent 1.4px);background-size:22px 22px}}
a:focus-visible,button:focus-visible{{outline:3px solid rgba(122,79,163,.45);outline-offset:2px}}
input[type=range]{{accent-color:var(--accent);min-height:44px}}
a{{color:inherit;text-decoration:none}}
.topbar{{position:sticky;top:0;z-index:30;display:flex;align-items:center;gap:8px;min-height:56px;
 padding:0 28px;background:rgba(246,241,231,.9);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}}
.home{{font-family:var(--serif);font-weight:700;font-size:19px;letter-spacing:2px;margin-right:14px;
 display:inline-flex;align-items:center;gap:11px;min-height:44px}}
.seal{{width:38px;height:38px;display:grid;place-items:center;border-radius:10px;flex:none;
 background:linear-gradient(150deg,#9773B8,var(--accent-deep));color:#FFFDF8;
 font-family:var(--serif);font-size:22px;line-height:1;letter-spacing:0;box-shadow:0 3px 10px rgba(122,79,163,.3)}}
.crumb{{display:flex;align-items:center;gap:8px;font-size:14.5px;color:var(--muted);white-space:nowrap}}
.crumb a{{display:inline-flex;align-items:center;min-height:44px;padding:0 2px}}
.crumb a:hover{{color:var(--accent)}}
.crumb .cur{{color:var(--accent);font-weight:600}}
.topbar .meta{{margin-left:auto;font-size:13.5px;color:var(--muted)}}
.wrap{{max-width:1180px;margin:0 auto;padding:0 28px 64px}}
.hero{{position:relative;overflow:hidden;display:grid;grid-template-columns:1.05fr .95fr;gap:40px;align-items:start;
 margin-top:28px;padding:42px 42px 38px;border-radius:var(--radius);color:#FFFDF8;
 background:linear-gradient(135deg,var(--accent-deep) 0%,var(--accent) 58%,#9773B8 100%);
 box-shadow:0 18px 40px rgba(94,59,130,.28)}}
.hero::before,.hero::after{{content:"";position:absolute;border:1.5px solid rgba(255,253,248,.20);border-radius:50%;pointer-events:none}}
.hero::before{{width:340px;height:340px;right:-130px;top:-170px}}
.hero::after{{width:210px;height:210px;left:-90px;bottom:-130px}}
.hero>*{{position:relative;z-index:1}}
.hero-top{{display:flex;align-items:center;gap:16px}}
.hero-icon{{flex:none;width:64px;height:64px;padding:10px;border-radius:18px;color:#FFFDF8;
 background:rgba(255,253,248,.14);border:1px solid rgba(255,253,248,.35)}}
.kicker{{font-size:13px;letter-spacing:2.5px;color:rgba(255,253,248,.86);font-weight:600;line-height:1.7}}
h1{{font-family:var(--serif);font-size:64px;line-height:1.12;letter-spacing:2px;margin-top:16px}}
h1 em{{font-style:normal;color:#F3D9A4}}
.lead{{margin-top:20px;font-size:16.5px;line-height:1.9;color:rgba(255,253,248,.90);max-width:540px}}
.stats{{display:flex;flex-wrap:wrap;gap:10px;margin-top:28px}}
.stats div{{display:inline-flex;align-items:baseline;gap:7px;min-height:44px;padding:9px 16px;border-radius:999px;
 background:rgba(255,253,248,.15);border:1px solid rgba(255,253,248,.38)}}
.stats b{{font-family:Georgia,serif;font-size:24px;line-height:1;color:#FFFDF8}}
.stats span{{font-size:13.5px;color:rgba(255,253,248,.88)}}
.board{{background:var(--surface);border:1px solid var(--line);border-radius:var(--radius);
 padding:22px 24px 12px;box-shadow:0 16px 36px rgba(43,38,32,.20);color:var(--ink)}}
.board h3{{font-family:var(--serif);font-size:22px;display:flex;align-items:center;gap:12px}}
.board h3 i{{margin-left:auto;font-style:normal;font-family:var(--sans);font-size:11.5px;color:var(--accent);
 background:var(--accent-soft);border:1px solid rgba(122,79,163,.32);border-radius:999px;padding:5px 11px}}
.pb-row{{display:grid;grid-template-columns:48px 1fr auto 20px;gap:12px;align-items:center;
 min-height:56px;padding:10px 4px;border-bottom:1px dashed var(--line);border-radius:8px}}
.pb-row:last-of-type{{border-bottom:0}}
.pb-row:hover{{background:var(--accent-soft)}}
.pb-no{{font-family:Georgia,serif;font-size:15px;font-weight:700;color:var(--accent);text-align:center;
 background:var(--accent-soft);border:1px solid rgba(122,79,163,.25);border-radius:999px;padding:6px 0}}
.pb-main b{{display:block;font-size:16.5px}}
.pb-main i{{font-style:normal;font-size:12.5px;color:var(--muted);display:block;margin-top:2px}}
.pb-count{{font-size:12.5px;color:var(--muted);white-space:nowrap}}
.pb-arrow{{color:var(--accent);font-size:24px;line-height:1;text-align:center}}
.sec-head{{margin:30px 0 18px}}
.sec-head h2{{font-family:var(--serif);font-size:30px}}
.sec-head p{{margin-top:8px;font-size:14.5px;color:var(--muted);line-height:1.7}}
.chapter{{background:var(--surface);border:1px solid var(--line);border-radius:var(--radius);
 padding:26px 28px;margin-bottom:20px;box-shadow:var(--shadow);scroll-margin-top:76px}}
.ch-head{{display:flex;align-items:center;gap:18px}}
.ch-no{{flex:none;width:58px;height:58px;display:grid;place-items:center;font-family:Georgia,serif;
 font-size:24px;font-weight:700;line-height:1;color:var(--accent);background:var(--accent-soft);
 border:1px solid rgba(122,79,163,.30);border-radius:var(--radius)}}
.ch-head h2{{font-family:var(--serif);font-size:26px;letter-spacing:1px}}
.ch-head p{{margin-top:6px;font-size:14px;color:var(--muted);line-height:1.6}}
.ch-count{{margin-left:auto;flex:none;font-size:13px;color:var(--accent);font-weight:600;
 background:var(--accent-soft);border:1px solid rgba(122,79,163,.28);border-radius:999px;padding:7px 13px}}
.lessons{{display:grid;grid-template-columns:repeat(2,1fr);gap:12px;margin-top:20px}}
.lesson{{display:flex;align-items:center;gap:14px;min-height:56px;padding:12px 16px;
 border:1px solid var(--line);border-radius:var(--radius);background:var(--surface);transition:.16s}}
@media(hover:hover) and (min-width:769px){{.lesson:hover,.pb-row:hover{{transform:translateY(-2px);
 border-color:rgba(122,79,163,.45);box-shadow:0 12px 24px rgba(90,70,40,.12)}}}}
.lno{{font-family:Georgia,serif;font-size:15px;font-weight:700;color:var(--accent);flex:none;min-width:50px;
 text-align:center;background:var(--accent-soft);border:1px solid rgba(122,79,163,.25);
 border-radius:999px;padding:6px 8px}}
.lt{{font-size:16px;font-weight:600;line-height:1.4}}
.lgo{{margin-left:auto;flex:none;font-size:26px;line-height:1;color:var(--accent)}}
.reserved{{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:8px}}
.reserved div{{border:1px dashed var(--line);border-radius:var(--radius);padding:20px;color:var(--muted)}}
.reserved b{{font-family:var(--serif);font-size:20px;color:var(--ink);display:block;margin-bottom:6px}}
.reserved span{{font-size:13.5px;line-height:1.7}}
.site-foot{{border-top:1px solid var(--line);padding:20px 28px;display:flex;flex-wrap:wrap;gap:8px 16px;
 font-size:13px;color:var(--muted)}}
.site-foot a{{color:var(--accent);display:inline-flex;align-items:center;min-height:44px;padding:8px 16px;
 border:1px solid rgba(122,79,163,.38);border-radius:999px;background:rgba(255,253,248,.7);transition:.16s}}
@media(hover:hover) and (min-width:769px){{.site-foot a:hover{{transform:translateY(-2px);background:var(--accent-soft)}}}}
@media(max-width:900px){{.hero{{grid-template-columns:1fr;gap:28px}}h1{{font-size:52px}}}}
@media(max-width:768px){{
html,body{{overflow-x:hidden}}body{{-webkit-text-size-adjust:100%}}
a,button{{touch-action:manipulation}}
.topbar{{padding:0 14px;flex-wrap:wrap;gap:2px 8px}}
.home{{font-size:17px;margin-right:6px;gap:8px}}
.seal{{width:34px;height:34px;font-size:20px;border-radius:9px}}
.topbar .meta{{display:none}}
.wrap{{padding:0 16px 48px}}
.hero{{margin-top:16px;padding:26px 18px 22px;gap:24px}}
.hero-icon{{width:52px;height:52px;padding:8px;border-radius:14px}}
h1{{font-size:42px;letter-spacing:1px}}
.lead{{font-size:16px}}
.stats{{gap:8px}}
.board{{padding:18px 16px 8px}}
.pb-row{{min-height:60px}}
.sec-head h2{{font-size:25px}}
.chapter{{padding:20px 16px;scroll-margin-top:64px}}
.ch-head{{gap:12px;flex-wrap:wrap}}
.ch-no{{width:50px;height:50px;font-size:21px}}
.ch-head h2{{font-size:22px}}
.ch-count{{margin-left:0}}
.lessons,.reserved{{grid-template-columns:1fr}}
.lesson{{min-height:60px;padding:14px 16px}}
.lt{{font-size:16.5px}}
.site-foot{{padding:14px 16px}}
}}
</style></head><body>
<header class="topbar">
  <a class="home" href="../"><span class="seal" aria-hidden="true">数</span>初中三年</a>
  <nav class="crumb" aria-label="面包屑"><a href="../">门户</a><span>/</span><span class="cur">数学</span></nav>
  <span class="meta">七年级上册 · 浙教版</span>
</header>
<main class="wrap">
  <section class="hero">
    <div>
      <div class="hero-top"><svg class="hero-icon" viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="32" cy="32" r="25"/><path d="M32 14 L50 46 L14 46 Z"/><path d="M25 46 A10 10 0 0 1 29 37"/><circle cx="32" cy="32" r="2.4" fill="currentColor" stroke="none"/></svg><div class="kicker">数学 · 七年级上册<br>浙教版</div></div>
      <h1>数学<br><em>七年级上册</em></h1>
      <p class="lead">六章三十三课时，每课六页：情境导入、探究、例题、归纳、练习、小测。点课时直接打开课件，页内用页签或 ← → 翻页。</p>
      <div class="stats"><div><b>6</b><span>章</span></div><div><b>{TOTAL}</b><span>课时</span></div><div><b>6</b><span>页 / 课</span></div></div>
    </div>
    <aside class="board"><h3>本册目录<i>已上线</i></h3>{board}</aside>
  </section>
  <div class="sec-head"><h2>六章课时</h2><p>按章进入课时；课时页顶部面包屑可返回门户、数学主页或本章。</p></div>
  {chapters}
  <div class="sec-head"><h2>后续册次</h2><p>位置已留，内容暂空置。</p></div>
  <section class="reserved">
    <div><b>七年级下册</b><span>待建设</span></div>
    <div><b>八年级上册</b><span>待建设</span></div>
    <div><b>八年级下册</b><span>待建设</span></div>
  </section>
</main>
<footer class="site-foot"><span>浙教版 · 七年级上册数学</span><span>投屏建议 F11 全屏</span>
<a href="hub.html">课件库（旧版入口）</a><a href="shelf.html">四册总目录（旧版入口）</a></footer>
</body></html>"""
open('index.html', 'w', encoding='utf-8').write(page)
print('bytes', len(page.encode()), 'total', TOTAL)
