# -*- coding: utf-8 -*-
import base64, html, os, json
BASE='https://kcn2wqsricw5.doubao.link/app/'
HERE=os.path.dirname(os.path.abspath(__file__))
REPO=os.path.abspath(os.path.join(HERE,'..','..','..'))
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
CH7=[
 dict(no=1,name='相交线与平行线',sub='对顶角、垂线、三线八角，平行线的判定与性质，图形的平移',app='app_17m4v1jx6uu',pages=10,
   pts='对顶角 · 垂线 · 三线八角 · 平行线 · 平移',
   intro='从两条直线相交所成的角出发，学习对顶角、垂线、三线八角，再研究平行线的判定与性质，最后认识图形的平移。',
   tabs=['章节首页','对顶角','垂线','三线八角','平行线','平行线的判定','平行线的性质','图形的平移','考点测评','小结作业']),
 dict(no=2,name='二元一次方程组',sub='二元一次方程与方程组，代入、加减消元法，列方程组解应用题，三元一次方程组',app='app_17m4u6re92p',pages=10,
   pts='消元 · 代入 · 加减 · 应用 · 三元',
   intro='从水坝面积、邮票张数等实际问题出发，认识二元一次方程（组）及其解，用代入、加减消元法求解，并解决简单实际问题与三元一次方程组。',
   tabs=['章节首页','二元一次方程','方程组与解','代入消元法','加减消元法','应用（一）','应用（二）','三元一次方程组','考点测评','小结作业']),
 dict(no=3,name='整式的乘除',sub='幂的运算，单项式与多项式相乘，乘法公式，整式的化简与除法',app='app_17m4u093jaz',pages=15,
   pts='幂的运算 · 整式乘法 · 乘法公式 · 整式除法',
   intro='从同底数幂的乘法出发，学习幂的乘方、积的乘方、单项式与多项式相乘、整式的化简与除法，掌握平方差公式和完全平方公式。',
   tabs=['章节首页','同底数幂相乘','幂的乘方','积的乘方','单项式相乘','单×多项式','多项式相乘','平方差公式','完全平方公式','整式的化简','同底数幂相除','零指数与负指数','整式除法','考点测评','小结作业']),
 dict(no=4,name='因式分解',sub='因式分解的意义，提取公因式法，平方差与完全平方公式法，一般步骤',app='app_17m4v2rn6tx',pages=9,
   pts='提公因式 · 平方差 · 完全平方 · 一般步骤',
   intro='因式分解是与整式乘法方向相反的变形：提取公因式法、平方差公式与完全平方公式法，按一般步骤分解到底。',
   tabs=['章节首页','因式分解的意义','提取公因式法','添括号与整体','平方差公式分解','完全平方公式分解','一般步骤','考点测评','小结作业']),
 dict(no=5,name='分式',sub='分式的意义与基本性质，约分通分，乘除与加减运算，分式方程及其应用',app='app_17m4tbhtxvd',pages=13,
   pts='分式意义 · 约分通分 · 运算 · 分式方程',
   intro='分母中含有字母的式子——分式：基本性质、约分与通分、乘除与加减运算，再到可化为一元一次方程的分式方程及其应用。',
   tabs=['章节首页','分式的意义','基本性质','约分与最简分式','求值与多项式除法','分式的乘除','同分母加减','通分与异分母','分式方程','分式方程的应用','探究与阅读','考点测评','小结作业']),
 dict(no=6,name='数据与统计图表',sub='数据的收集与整理，全面调查与抽样调查，条形、折线、扇形统计图，频数与频率、频数直方图',app='app_17m4vbm68bn',pages=14,
   pts='收集整理 · 抽样 · 三种统计图 · 频数直方图',
   intro='从收集数据、整理数据到用统计图描述数据：全面调查与抽样调查、条形/折线/扇形统计图、频数与频率、频数直方图，用样本估计总体。',
   tabs=['章节首页','收集与整理','统计表','全面与抽样','样本代表性','条形统计图','折线统计图','扇形统计图','频数与频率','频率应用','频数直方图','探究与阅读','考点测评','小结作业']),
]
_ap=json.load(open(os.path.join(HERE,'links.json'),encoding='utf-8'))
for c in CH7:
    c['ls']=[]
for _e in _ap:
    no,title,_a=_e['no'],_e['title'],_e['app_id']
    for c in CH7:
        if c['no']==int(no.split('.')[0]): c['ls'].append((no,title,_a))
TOTAL=sum(len(c['ls']) for c in CH)
TOTAL7=sum(len(c['ls']) for c in CH7)
PAGES7=sum(c['pages'] for c in CH7)
ALL=TOTAL+len(CH)+TOTAL7+len(CH7)
cover=base64.b64encode(base64.b64decode(open(os.path.join(REPO,'math/source/img/hero_s.jpg.b64')).read())).decode()
cover7=base64.b64encode(base64.b64decode(open(os.path.join(HERE,'..','unit','img','hero1_cover.jpg.b64')).read())).decode()

def board_rows(chs,view,prefix):
    return ''.join(f'''<a class="pb-row" href="#{prefix}{c['no']}" data-view="{view}" data-target="{prefix}{c['no']}">
  <span class="pb-no">{c['no']:02d}</span>
  <span class="pb-main"><b>{c['name']}</b><i>{c['pts']}</i></span>
  <span class="pb-arrow">→</span></a>''' for c in chs)

boards=f'''<aside class="boards">
  <div class="board"><h3>七年级上册<i>已上线</i></h3>{board_rows(CH,'qishang','unit-')}
    <div class="board-foot"><span>6 个单元</span><span>{TOTAL} 课时 + 6 单元课件</span></div></div>
  <div class="board"><h3>七年级下册<i>已上线</i></h3>{board_rows(CH7,'qixia','q7-unit-')}
    <div class="board-foot"><span>6 个单元</span><span>{TOTAL7} 课时 + 6 单元课件</span></div></div>
</aside>'''

grade_cards=f'''<button class="gcard on" data-view="qishang">
  <span class="gc-cover"><img src="data:image/jpeg;base64,{cover}" alt=""><b>七上</b><i>6 单元 · {TOTAL} 课时</i></span>
  <span class="gc-body"><span class="gc-k">七年级上册 · 已上线</span><b>数学</b><i>有理数到图形的初步知识，6 个单元 {TOTAL} 个课时。</i></span></button>
<button class="gcard on" data-view="qixia">
  <span class="gc-cover"><img src="data:image/jpeg;base64,{cover7}" alt=""><b>七下</b><i>6 单元 · {TOTAL7} 课时</i></span>
  <span class="gc-body"><span class="gc-k">七年级下册 · 已上线</span><b>数学</b><i>相交线与平行线、二元一次方程组、整式的乘除、因式分解、分式、数据与统计图表，{TOTAL7} 个单课时 + 6 份整章互动课件。</i></span></button>
<button class="gcard empty" data-view="bashang"><span class="gc-cover"><em>八上</em></span><span class="gc-body"><span class="gc-k">八年级上册 · 待建设</span><b>位置已留</b><i>单元与课时的位置已经留出，内容暂空置。</i></span></button>
<button class="gcard empty" data-view="baxia"><span class="gc-cover"><em>八下</em></span><span class="gc-body"><span class="gc-k">八年级下册 · 待建设</span><b>位置已留</b><i>单元与课时的位置已经留出，内容暂空置。</i></span></button>'''

jump=''.join(f'<button class="uj" data-target="unit-{c["no"]}">{c["no"]:02d} {c["name"]}</button>' for c in CH)
units=''
for c in CH:
    cards=''
    for no,title,app in c['ls']:
        cards+=f'''<a class="lesson-card" href="{BASE}{app}" data-app="{app}" data-title="{no} {html.escape(title)}">
          <span class="thumb"><span class="no">{no}</span></span>
          <span class="lc-body"><span class="lc-kicker">第{c['no']}章 · 课时</span><b>{html.escape(title)}</b>
            <span class="lc-tags"><i>探究</i><i>例题</i><i>练习</i><i>小测</i></span></span>
          <span class="lc-foot"><span>6 页 · 点在页内翻</span><span class="go">打开 →</span></span></a>'''
    units+=f'''<section class="unit-section" id="unit-{c['no']}">
      <div class="unit-head"><span class="unit-no">{c['no']:02d}</span>
        <div class="unit-title"><div class="ut-row"><b>第{c['no']}章 · {c['name']}</b>
          <a class="unit-btn" href="{BASE}{c['app']}" data-app="{c['app']}" data-title="第{c['no']}章 {c['name']} · 整章课件">整章单元课件 →</a></div>
          <span class="unit-sub">{c['sub']}</span></div>
        <div class="unit-act"><span class="unit-count">{len(c['ls'])} 个课时</span></div></div>
      <div class="lesson-grid">{cards}</div></section>'''

jump7=''.join(f'<button class="uj" data-target="q7-unit-{c["no"]}">{c["no"]:02d} {c["name"]}</button>' for c in CH7)
units7=''
for c in CH7:
    chips=''.join(f'<i>{t}</i>' for t in c['tabs'])
    cards7=''
    for no,title,app in c['ls']:
        cards7+=f'''<a class="lesson-card" href="{BASE}{app}" data-app="{app}" data-title="{no} {html.escape(title)}">
          <span class="thumb"><span class="no">{no}</span></span>
          <span class="lc-body"><span class="lc-kicker">第{c['no']}章 · 课时</span><b>{html.escape(title)}</b>
            <span class="lc-tags"><i>探究</i><i>例题</i><i>练习</i><i>小测</i></span></span>
          <span class="lc-foot"><span>6 页 · 点在页内翻</span><span class="go">打开 →</span></span></a>'''
    units7+=f'''<section class="unit-section" id="q7-unit-{c['no']}">
      <div class="unit-head"><span class="unit-no">{c['no']:02d}</span>
        <div class="unit-title"><div class="ut-row"><b>第{c['no']}章 · {c['name']}</b>
          <a class="unit-btn" href="{BASE}{c['app']}" data-app="{c['app']}" data-title="第{c['no']}章 {c['name']} · 整章互动课件">整章单元课件 →</a></div>
          <span class="unit-sub">{c['sub']}</span></div>
        <div class="unit-act"><span class="unit-count">{len(c['ls'])} 个课时 · 整章 {c['pages']} 页</span></div></div>
      <a class="chwide" href="{BASE}{c['app']}" data-app="{c['app']}" data-title="第{c['no']}章 {c['name']} · 整章互动课件">
        <span class="cw-pages"><b>{c['pages']}</b><i>页</i></span>
        <span class="cw-main">
          <span class="lc-kicker">整章互动课件 · 第{c['no']}章</span>
          <b class="cw-title">{c['name']}</b>
          <span class="cw-desc">{c['intro']}</span>
          <span class="cw-chips"><em>页内页签</em>{chips}</span>
        </span>
        <span class="cw-go">打开整章课件 →</span>
      </a>
      <div class="lesson-grid">{cards7}</div></section>'''

page=f'''<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><title>数学小册 · 浙教版初中数学</title>
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
:root{{--paper:#F3EBDC;--paper2:#EDE2CD;--surface:#FBF6EA;--ink:#211C16;--ink2:#635847;--ink3:#91836D;
 --line:#D8C8AE;--red:#A8402D;--gold:#C6A15B;--serif:"Noto Serif CJK SC","Source Han Serif SC","Songti SC",serif;--num:Georgia,serif}}
html{{scroll-behavior:smooth}}
body{{font-family:var(--serif);color:var(--ink);background:radial-gradient(120% 80% at 20% 0%,#FBF6EA,#F3EAD8 55%,#E9DDC7)}}
a{{color:inherit;text-decoration:none}}
.topbar{{position:sticky;top:0;z-index:30;display:flex;align-items:center;gap:14px;padding:12px 34px;background:rgba(251,246,234,.92);backdrop-filter:blur(6px);border-bottom:1px solid var(--line)}}
.brand-seal{{width:40px;height:40px;border:1.5px solid var(--red);color:var(--red);display:grid;place-items:center;font-size:22px;font-weight:700;border-radius:5px}}
.brand b{{font-size:19px;display:block}}
.brand span{{font-size:11.5px;color:var(--ink3);letter-spacing:.6px}}
.tabs{{margin-left:auto;display:flex;gap:4px;align-items:center}}
.tabs button{{font-family:inherit;font-size:14px;color:var(--ink2);background:transparent;border:0;padding:7px 12px;border-radius:6px;cursor:pointer}}
.tabs button:hover{{background:rgba(168,64,45,.07)}}
.tabs button.on{{color:var(--red);background:rgba(168,64,45,.09);font-weight:600}}
.tabs .divider{{width:1px;height:18px;background:var(--line);margin:0 6px}}
.wrap{{max-width:1280px;margin:0 auto;padding:0 34px}}
.view{{display:none}} .view.on{{display:block}}
.hero{{display:grid;grid-template-columns:1.05fr .95fr;gap:56px;align-items:start;padding:56px 0 40px}}
.kicker{{display:flex;align-items:center;gap:10px;font-size:12.5px;letter-spacing:2px;color:var(--ink2)}}
.kicker:before{{content:"";width:44px;height:1px;background:var(--gold)}}
.gtitle{{margin-top:22px;font-size:104px;line-height:.98;letter-spacing:4px;font-weight:700}}
.gtitle em{{font-style:normal;color:var(--red)}}
.lead{{margin-top:24px;max-width:540px;font-size:16px;line-height:1.9;color:var(--ink2)}}
.cta{{margin-top:26px;display:flex;gap:12px;flex-wrap:wrap}}
.btn{{font-family:inherit;font-size:15px;padding:11px 20px;border-radius:7px;cursor:pointer;border:1px solid transparent}}
.btn.primary{{background:var(--red);color:#FFF8EC;box-shadow:0 8px 20px rgba(168,64,45,.22)}}
.btn.ghost{{background:rgba(255,255,255,.55);border-color:var(--line);color:var(--ink2)}}
.stats{{margin-top:34px;padding-top:20px;border-top:1px solid var(--line);display:flex;gap:40px}}
.stats b{{font-family:var(--num);font-size:32px;color:var(--red)}}
.stats span{{display:block;font-size:12px;color:var(--ink3);margin-top:4px;letter-spacing:.5px}}
.boards{{display:flex;flex-direction:column;gap:20px}}
.board{{position:relative;background:var(--surface);border:1px solid var(--line);border-radius:10px;padding:24px 26px 10px;box-shadow:0 18px 40px rgba(90,70,40,.10)}}
.board:before{{content:"";position:absolute;left:26px;right:26px;top:0;height:4px;background:var(--ink)}}
.board h3{{font-size:25px;display:flex;align-items:center;gap:12px}}
.board h3 i{{margin-left:auto;font-style:normal;font-size:11px;color:var(--red);border:1px solid rgba(168,64,45,.4);border-radius:999px;padding:3px 10px;letter-spacing:1px}}
.pb-row{{display:grid;grid-template-columns:40px 1fr 24px;gap:12px;align-items:center;padding:13px 0;border-bottom:1px dashed var(--line)}}
.boards .pb-row{{padding:9px 0}}
.pb-no{{font-family:var(--num);font-size:13px;color:var(--gold);letter-spacing:1px}}
.pb-main b{{display:block;font-size:17px}}
.pb-main i{{font-style:normal;font-size:12px;color:var(--ink3);margin-top:3px;display:block}}
.pb-arrow{{color:var(--gold);opacity:.7}}
.pb-row:hover .pb-arrow{{color:var(--red);opacity:1}}
.board-foot{{display:flex;justify-content:space-between;font-size:12px;color:var(--ink3);padding:10px 0 8px}}
.sec-head{{margin:56px 0 18px}}
.sec-head h2{{font-size:32px;display:flex;align-items:baseline;gap:14px}}
.sec-head span{{font-size:13px;color:var(--ink3)}}
.grade-grid{{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;padding-bottom:50px}}
.gcard{{text-align:left;background:var(--surface);border:1px solid var(--line);border-radius:8px;padding:0;overflow:hidden;cursor:pointer;font-family:inherit;display:flex;flex-direction:column}}
.gcard.on{{border-color:rgba(168,64,45,.45);box-shadow:0 12px 26px rgba(90,70,40,.12)}}
.gc-cover{{position:relative;display:block;height:150px;background:#E6DAC2;overflow:hidden}}
.gc-cover img{{width:100%;height:100%;object-fit:cover;display:block}}
.gc-cover b{{position:absolute;left:14px;bottom:10px;font-size:30px;color:#FFF8EC;text-shadow:0 2px 10px rgba(0,0,0,.5)}}
.gc-cover i{{position:absolute;right:12px;top:12px;font-style:normal;font-size:11px;color:#FFF8EC;background:rgba(33,28,22,.62);padding:3px 9px;border-radius:999px}}
.gcard.empty .gc-cover{{display:grid;place-items:center;background:repeating-linear-gradient(45deg,#EFE4CE,#EFE4CE 8px,#E9DCC4 8px,#E9DCC4 16px)}}
.gcard.empty em{{font-style:normal;font-size:42px;color:#BCAE96;letter-spacing:4px}}
.gc-body{{padding:14px 16px 16px;display:flex;flex-direction:column;gap:6px;flex:1}}
.gc-k{{font-size:11.5px;color:var(--ink3);letter-spacing:.5px}}
.gc-body b{{font-size:19px}} .gc-body i{{font-style:normal;font-size:12.5px;line-height:1.7;color:var(--ink2)}}
.grade-tabs{{display:flex;gap:10px;padding:14px 0 4px;flex-wrap:wrap}}
.grade-tabs button{{font-family:inherit;font-size:13.5px;padding:7px 14px;border:1px solid var(--line);background:rgba(255,255,255,.5);border-radius:999px;cursor:pointer;color:var(--ink2)}}
.grade-tabs button.on{{border-color:rgba(168,64,45,.5);color:var(--red);background:rgba(168,64,45,.06);font-weight:600}}
.unit-jump{{display:flex;gap:8px;flex-wrap:wrap;width:100%;padding:12px 0 10px;position:sticky;top:65px;background:rgba(246,239,226,.97);border-bottom:1px solid var(--line);z-index:20}}
.unit-jump button{{font-family:inherit;font-size:13px;padding:7px 12px;border-radius:999px;border:1px solid var(--line);background:rgba(255,255,255,.6);cursor:pointer;color:var(--ink2)}}
.unit-jump button:hover{{border-color:rgba(168,64,45,.45);color:var(--red)}}
.unit-section{{padding:30px 0 6px;border-top:1px solid var(--line);margin-top:26px;scroll-margin-top:128px}}
.unit-head{{display:flex;align-items:center;gap:16px}}
.unit-no{{font-family:var(--num);font-size:40px;color:var(--gold);line-height:1}}
.ut-row{{display:flex;align-items:center;gap:12px}}
.unit-title b{{font-size:26px;display:block}}
.unit-sub{{font-size:13px;color:var(--ink3);margin-top:6px;display:block}}
.unit-act{{margin-left:auto;display:flex;align-items:center;gap:14px}}
.unit-count{{font-size:12.5px;color:var(--ink3)}}
.unit-btn{{font-size:12.5px;color:#FFF8EC;background:var(--red);padding:6px 12px;border-radius:6px;box-shadow:0 4px 10px rgba(168,64,45,.18);white-space:nowrap}}
.unit-btn:hover{{background:#963725}}
.lesson-grid{{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:18px}}
.lesson-card{{display:grid;grid-template-columns:56px 1fr;grid-template-rows:1fr auto;gap:8px 12px;padding:14px;background:var(--surface);border:1px solid var(--line);border-radius:9px;transition:.16s}}
.lesson-card:hover{{transform:translateY(-2px);border-color:rgba(168,64,45,.42);box-shadow:0 10px 22px rgba(90,70,40,.12)}}
.thumb{{grid-row:1/3;border-radius:6px;background:rgba(198,161,91,.14);display:grid;place-items:center}}
.thumb .no{{font-family:var(--num);font-size:20px;color:var(--red)}}
.lc-kicker{{font-size:11px;color:var(--ink3);letter-spacing:.4px}}
.lc-body b{{display:block;font-size:16px;line-height:1.35;margin-top:2px}}
.lc-tags{{display:flex;gap:5px;margin-top:7px;flex-wrap:wrap}}
.lc-tags i{{font-style:normal;font-size:10.5px;color:var(--ink2);border:1px solid var(--line);border-radius:3px;padding:1px 5px}}
.lc-foot{{grid-column:1/3;display:flex;justify-content:space-between;align-items:center;font-size:11px;color:var(--ink3);border-top:1px dashed var(--line);padding-top:8px}}
.lc-foot .go{{color:var(--red)}}
.chwide{{display:grid;grid-template-columns:88px 1fr auto;gap:22px;align-items:center;margin-top:18px;padding:18px 24px;background:var(--surface);border:1px solid var(--line);border-radius:10px;transition:.16s}}
.chwide:hover{{transform:translateY(-2px);border-color:rgba(168,64,45,.42);box-shadow:0 10px 22px rgba(90,70,40,.12)}}
.cw-pages{{display:flex;flex-direction:column;align-items:center;justify-content:center;height:88px;border-radius:8px;background:rgba(198,161,91,.14)}}
.cw-pages b{{font-family:var(--num);font-size:36px;color:var(--red);line-height:1}}
.cw-pages i{{font-style:normal;font-size:12px;color:var(--ink3);margin-top:4px}}
.cw-main{{min-width:0;display:block}}
.cw-main .lc-kicker{{display:block}}
.cw-title{{display:block;font-size:21px;font-weight:700;margin-top:3px}}
.cw-desc{{display:block;font-size:13.5px;color:var(--ink2);line-height:1.7;margin-top:5px}}
.cw-chips{{display:flex;gap:6px;flex-wrap:wrap;margin-top:9px;align-items:center}}
.cw-chips em{{font-style:normal;font-size:11px;color:var(--red);letter-spacing:.5px;margin-right:2px}}
.cw-chips i{{font-style:normal;font-size:11.5px;color:var(--ink2);border:1px solid var(--line);border-radius:4px;padding:2px 7px;background:rgba(255,255,255,.45)}}
.cw-go{{font-size:14px;color:#FFF8EC;background:var(--red);padding:10px 18px;border-radius:8px;white-space:nowrap;box-shadow:0 6px 14px rgba(168,64,45,.2)}}
.chwide:hover .cw-go{{background:#963725}}
.placeholder{{padding:70px 0 90px;text-align:center}}
.placeholder .mark{{font-size:88px;color:#D8C8AE;letter-spacing:8px}}
.placeholder p{{margin-top:18px;font-size:15px;color:var(--ink2);line-height:1.9}}
.placeholder a{{color:var(--red);border-bottom:1px solid rgba(168,64,45,.35)}}
.site-foot{{border-top:1px solid var(--line);padding:18px 34px;display:flex;gap:16px;font-size:11.5px;color:var(--ink3)}}
#lesson-view{{position:fixed;inset:0;background:#1c1913;z-index:60;display:none;grid-template-rows:52px 1fr}}
#lesson-view.on{{display:grid}}
.lv-bar{{display:flex;align-items:center;gap:14px;padding:0 18px;background:#2A241D;color:#F6EEDF;font-size:13.5px}}
.lv-bar .back,.lv-bar .ext{{font-family:inherit;font-size:13px;border:1px solid rgba(246,238,223,.35);background:transparent;color:#F6EEDF;padding:5px 12px;border-radius:6px;cursor:pointer}}
.lv-bar .ext{{margin-left:auto;text-decoration:none}}
.lv-bar b{{font-weight:600;letter-spacing:.5px}}
#lesson-frame{{width:100%;height:100%;border:0;background:#000}}
@media(max-width:1200px){{.lesson-grid{{grid-template-columns:repeat(3,1fr)}}.gtitle{{font-size:84px}}.hero{{gap:30px}}}}
</style></head><body>
<header class="topbar">
  <div class="brand-seal">数</div>
  <div class="brand"><b>数学小册</b><span>2024 浙教版 · 初中数学</span></div>
  <nav class="tabs">
    <button data-view="portal" class="on">总目录</button>
    <button data-view="qishang">七年级上册</button>
    <button data-view="qixia">七年级下册</button>
    <button data-view="bashang">八年级上册</button>
    <button data-view="baxia">八年级下册</button>
  </nav>
</header>

<section class="view on" id="view-portal"><div class="wrap">
  <div class="hero">
    <div>
      <div class="kicker">2024 浙教版 · 初中数学 · 七至八年级</div>
      <h1 class="gtitle">数学<br><em>小册</em></h1>
      <p class="lead">七年级上下册都把一节课收进六页：情境导入、探究、例题、归纳、练习、小测；每章另配一份整章互动课件，把一章的概念、例题、探究、考点测评、小结一屏切换。按“册次 → 单元 → 课件”组织，上课投屏，课后学生也能自己翻。</p>
      <div class="cta"><button class="btn primary" data-view="qishang">进入七年级上册 →</button>
        <button class="btn primary" data-view="qixia">进入七年级下册 →</button></div>
      <div class="stats"><div><b>4</b><span>册次位置</span></div><div><b>2</b><span>册已上线</span></div>
        <div><b>12</b><span>个单元</span></div><div><b>{ALL}</b><span>个互动课件</span></div></div>
    </div>
    {boards}
  </div>
  <div class="sec-head" id="grades"><h2>选择册次<span>七上、七下已上线；八上、八下的位置已经留好，暂不放入内容。</span></h2></div>
  <div class="grade-grid">{grade_cards}</div>
</div></section>

<section class="view" id="view-qishang"><div class="wrap">
  <div class="sec-head" style="margin-top:34px"><h2>七年级上册<span>6 个单元 · {TOTAL} 个课时 · 每课 6 页，点卡片在本页打开</span></h2></div>
  <div class="unit-jump">{jump}</div>
  {units}
</div><footer class="site-foot"><span>浙教版 2024 秋版 · 七年级上册</span><span>·</span><span>投屏建议 F11 全屏</span><span>·</span><span>课时页内用页签或 ← → 翻页</span></footer></section>

<section class="view" id="view-qixia"><div class="wrap">
  <div class="sec-head" style="margin-top:34px"><h2>七年级下册<span>6 个单元 · {TOTAL7} 个课时 · 6 份整章互动课件 · 每课 6 页，点卡片在本页打开</span></h2></div>
  <div class="unit-jump">{jump7}</div>
  {units7}
</div><footer class="site-foot"><span>浙教版 2025 春版 · 七年级下册</span><span>·</span><span>投屏建议 F11 全屏</span><span>·</span><span>课件内用页签或 ← → 翻页</span></footer></section>

<section class="view" id="view-bashang"><div class="wrap"><div class="placeholder"><div class="mark">八上</div>
  <p>八年级上册的位置已经留好，暂不放入内容。<br>返回<a href="#" data-view="qishang">七年级上册</a>或<a href="#" data-view="qixia">七年级下册</a>查看已上线内容。</p></div></div></section>
<section class="view" id="view-baxia"><div class="wrap"><div class="placeholder"><div class="mark">八下</div>
  <p>八年级下册的位置已经留好，暂不放入内容。<br>返回<a href="#" data-view="qishang">七年级上册</a>或<a href="#" data-view="qixia">七年级下册</a>查看已上线内容。</p></div></div></section>

<div id="lesson-view"><div class="lv-bar"><button class="back" id="lv-back">← 返回</button><b id="lv-title">课时课件</b>
  <a class="ext" id="lv-ext" target="_blank" rel="noopener">在新标签打开 ↗</a></div>
  <iframe id="lesson-frame" title="课时课件" allow="fullscreen" allowfullscreen></iframe></div>

<script>
var views=[].slice.call(document.querySelectorAll('.view'));
function show(id,keep){{views.forEach(function(v){{v.classList.toggle('on',v.id==='view-'+id)}});
  [].slice.call(document.querySelectorAll('.tabs button')).forEach(function(b){{b.classList.toggle('on',b.dataset.view===id)}});
  try{{history.replaceState(null,'','#'+id)}}catch(e){{}}
  if(!keep)window.scrollTo({{top:0,behavior:'smooth'}});}}
document.addEventListener('click',function(e){{
  var t=e.target.closest('[data-view]'); if(t){{e.preventDefault();var tg=t.dataset.target;show(t.dataset.view,!!tg);
    if(tg){{setTimeout(function(){{var el=document.getElementById(tg);if(el)el.scrollIntoView({{behavior:'smooth',block:'start'}});}},80);}}return;}}
  var s=e.target.closest('[data-scroll]'); if(s){{document.getElementById(s.dataset.scroll).scrollIntoView({{behavior:'smooth'}});return;}}
  var j=e.target.closest('.uj'); if(j){{document.getElementById(j.dataset.target).scrollIntoView({{behavior:'smooth'}});return;}}
  var card=e.target.closest('.lesson-card,.unit-btn,.chwide'); if(card){{e.preventDefault();openLesson(card.dataset.app,card.dataset.title);return;}}
}});
var lv=document.getElementById('lesson-view'),fr=document.getElementById('lesson-frame'),ext=document.getElementById('lv-ext');
function openLesson(app,title){{ext.href='https://kcn2wqsricw5.doubao.link/app/'+app;fr.src=ext.href;
  document.getElementById('lv-title').textContent=title;lv.classList.add('on');}}
document.getElementById('lv-back').addEventListener('click',function(){{lv.classList.remove('on');fr.src='about:blank';}});
document.addEventListener('keydown',function(e){{if(e.key==='Escape'&&lv.classList.contains('on')){{lv.classList.remove('on');fr.src='about:blank';}}}});
var h0=(location.hash||'').slice(1); if(h0&&document.getElementById('view-'+h0))show(h0,true);
</script></body></html>'''
open(os.path.join(HERE,'..','..','index.html'),'w',encoding='utf-8').write(page)
print('bytes',len(page.encode()),'total',TOTAL,'total7',TOTAL7,'pages7',PAGES7,'all',ALL)