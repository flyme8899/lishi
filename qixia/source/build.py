# -*- coding: utf-8 -*-
"""历史七下构建：index 学科首页式 + unit1/2/3 章课件 + lesson01-23 单课。
互动模块单一来源 modules_a/b/c，章与单课套用同一模块页。输出 site/。"""
import html, os, shutil
from lessons_data import L, L2, L3
from layout import page
from covers import COVERS
try:
    from photos import PHOTOS  # {key: (caption, credit)} key=lessonNN/unitN
except ImportError:
    PHOTOS = {}
import modules_a, modules_b, modules_c

def photo_fig(key, cls="lesson-photo"):
    cap, credit = PHOTOS.get(key, ("", ""))
    return (f'<figure class="{cls}"><img src="assets/img/{key}.jpg" alt="{esc(cap)}" loading="lazy">'
            f'<figcaption><b>{esc(cap)}</b><span>{esc(credit)}</span></figcaption></figure>')

def cover_img(num):
    cap, credit = PHOTOS.get(f"unit{num}", ("", ""))
    return (f'<img src="assets/img/unit{num}.jpg" alt="{esc(cap)}" loading="lazy">')

MODS = {}
for m in (modules_a, modules_b, modules_c):
    MODS.update(m.MODULES)
ALL = L + L2 + L3
UNITS = [
    (1, "第一单元", "隋唐时期：繁荣与开放的时代", "统一与运河、贞观开元、民族交往与中外交流，赵州桥敞肩拱互动。", L,
     ["大运河", "长安坊市", "赵州桥"]),
    (2, "第二单元", "辽宋夏金元时期：民族关系发展和社会变化", "多政权并立、经济重心南移、海上丝路与活字印刷操作台。", L2,
     ["三方并立", "元行省", "活字印刷"]),
    (3, "第三单元", "明清时期：统一多民族国家的巩固与发展", "废相与军机处、郑和航线、边疆治理与北京城中轴线剖切。", L3,
     ["郑和航线", "边疆治理", "北京城"]),
]
esc = html.escape
TAB_SHORT = {1:"大运河",2:"三省六部",3:"长安坊市",4:"安史之乱",5:"文成公主",6:"中外交流",
7:"赵州桥",8:"北宋政治",9:"辽夏宋并立",10:"金宋对峙",11:"元行省",12:"宋代经济",
13:"海上丝路",14:"活字印刷",15:"废丞相",16:"郑和航线",17:"明灭清兴",18:"边疆治理",
19:"军机处",20:"商帮作物",21:"北京城",22:"乡村年节",23:"史料互证"}

def module_screen(d):
    m = MODS[d['n']]
    steps = "".join(
        f'<button class="step" type="button"><span class="no">{i+1}</span>'
        f'<span><b>{esc(t)}</b><p>{esc(x)}</p></span></button>'
        for i, (t, x) in enumerate(m['steps']))
    return f'''<div class="split" data-module>
<div class="stagebox"><div class="stage">{m['stage']}</div>
<div class="controls"><button type="button" class="pri" data-play>⏸ 暂停</button>
<input type="range" data-scrub min="0" max="1000" value="0" aria-label="动画进度">
<button type="button" data-reset>↺ 重置</button></div>
<p class="note">{esc(m.get('note',''))} 点右侧分步卡或图中热点联动高亮；地图与形制为教学示意，非测绘复原。</p></div>
<aside class="guide"><h3>{esc(m['title'])}</h3>
<p class="gsub">第 {d['n']} 课 · {esc(d['t'])}——分步看，先点一步再看舞台变化。</p>
{steps}
<div class="think"><b>想一想</b><br>{esc(d['q'])}</div>
<div class="think"><b>记一记</b><br>{esc(d['p'][0][1])}</div>
</aside></div>'''

def intro_screen(d):
    axis = "".join(
        f'<div class="ev"><span class="yr">{esc(str(y))}</span><b>{esc(t)}</b><p>{esc(x)}</p></div>'
        for y, t, x in d['y'])
    kw = "".join(f'<span class="chip">{esc(k)}</span>' for k in d['k'])
    return f'''<div class="panel"><div class="eyebrow2">{esc(d['u'])} · 第 {d['n']} 课</div>
<h2>{esc(d['t'])}</h2><div class="kw">{kw}</div>
<div class="qbox">{esc(d['q'])}</div>{photo_fig(f"lesson{d['n']:02d}")}<div class="axis">{axis}</div>
<div class="route"><b>本课路线</b><span class="rstep">导入</span><span class="rarr">→</span>
<span class="rstep">{esc(TAB_SHORT[d['n']])}互动</span><span class="rarr">→</span>
<span class="rstep">核心考点</span><span class="rarr">→</span>
<span class="rstep">教材要点</span><span class="rarr">→</span>
<span class="rstep">当堂检测</span></div></div>'''

def core_screen(d):
    cards = "".join(
        f'<div class="kcard"><span class="wm">0{i+1}</span><h3>{esc(t)}</h3><p>{esc(x)}</p></div>'
        for i, (t, x) in enumerate(d['p']))
    return f'''<div class="panel"><div class="eyebrow2">核心考点</div>
<h2>{esc(d['t'])}</h2><div class="cards4">{cards}</div>
<div class="src"><div class="quote">{esc(d['s'][0])}</div>
<div class="from">史料研读 · {esc(d['s'][1])}</div></div></div>'''

def points_screen(d):
    rows = "".join(f'<div class="row"><b>{esc(t)}</b><p>{esc(x)}</p></div>' for t, x in d['e'])
    return f'''<div class="panel"><div class="eyebrow2">教材要点</div>
<h2>按子目逐条过</h2><div class="rows">{rows}</div></div>'''

def quiz_screen(d):
    qs = ""
    for qi, (stem, opts, ans, why) in enumerate(d['z']):
        buttons = "".join(
            f'<button type="button" class="opt" data-ok="{1 if i==ans else 0}">'
            f'{"ABCD"[i]}. {esc(o)}</button>' for i, o in enumerate(opts))
        qs += (f'<div class="quiz"><h3>{qi+1}. {esc(stem)}</h3>{buttons}'
               f'<div class="explain">解析：{esc(why)}</div></div>')
    return f'''<div class="panel"><div class="eyebrow2">当堂检测</div>
<h2>点选项判断对错</h2>{qs}
<div class="think"><b>小结</b><br>{esc(d['p'][-1][1])}</div></div>
<script>document.querySelectorAll('.quiz').forEach(function(q){{
q.querySelectorAll('.opt').forEach(function(b){{b.addEventListener('click',function(){{
q.querySelectorAll('.opt').forEach(function(x){{x.classList.remove('right','wrong')}});
b.classList.add(b.dataset.ok==='1'?'right':'wrong');
if(b.dataset.ok!=='1')q.querySelector('[data-ok="1"]').classList.add('right');
q.querySelector('.explain').classList.add('show');}});}});}});</script>'''

def deck(title, subtitle, screens, unit=False):
    """screens: [(tab_label, html)]；unit 章课件页签多，导航双行整行排页签防截字。"""
    tabs = "".join(f'<button type="button" class="tab">{esc(t)}</button>' for t, _ in screens)
    body = "".join(f'<section class="screen">{h}</section>' for _, h in screens)
    return f'''<main class="deck">
<div class="nav{' nav-unit' if unit else ''}"><span class="logo">史</span>
<div class="ttl"><b>{esc(title)}</b><small>{esc(subtitle)}</small></div>
<div class="tabs-shell"><button type="button" class="tab-arrow" id="tabLeft" aria-label="页签向左滚动">‹</button>
<nav class="tabs" aria-label="课件页签">{tabs}</nav>
<button type="button" class="tab-arrow" id="tabRight" aria-label="页签向右滚动">›</button></div>
<div class="pager"><button type="button" id="prev" aria-label="上一屏">‹</button>
<span id="pos"></span><button type="button" id="next" aria-label="下一屏">›</button></div></div>
{body}</main>'''

def lesson_page(d):
    screens = [("导入", intro_screen(d)),
               (TAB_SHORT[d['n']], module_screen(d)),
               ("核心考点", core_screen(d)),
               ("教材要点", points_screen(d)),
               ("当堂检测", quiz_screen(d))]
    return page(f"第{d['n']}课 {d['t']}",
                deck(f"第 {d['n']} 课 · {d['t']}", f"{d['u']} · 七年级下册", screens),
                cur=f"七下 · 第{d['n']}课", deck=True)

def unit_page(u):
    num, name, title, desc, lessons, chips = u
    cover = f'''<div class="panel"><div class="eyebrow2">{name} · 七年级下册</div>
<h2>{esc(title)}</h2><p class="sub">{esc(desc)}</p>
<div class="thumb coverbox">{cover_img(num)}</div>
<div class="cover-credit">{esc(PHOTOS.get(f'unit{num}',('',''))[0])} · {esc(PHOTOS.get(f'unit{num}',('',''))[1])}</div>
<div class="kw">{''.join(f'<span class="chip">{esc(c)}</span>' for c in chips)}
<span class="chip">{len(lessons)} 课</span></div></div>'''
    screens = [("首页", cover)]
    for d in lessons:
        screens.append((f"{d['n']} {TAB_SHORT[d['n']]}", module_screen(d)))
    rows = "".join(f'<div class="row"><b>第{d["n"]}课</b><p><a href="lesson{d["n"]:02d}.html">{esc(d["t"])}</a>'
                   f'——{esc(d["p"][0][1])}</p></div>' for d in lessons)
    screens.append(("小结", f'''<div class="panel"><div class="eyebrow2">单元小结</div>
<h2>{esc(title)}</h2><div class="rows">{rows}</div></div>'''))
    return page(title, deck(title, f"{name} · 章课件 · 七年级下册", screens, unit=True),
                cur=f"七下 · {name}", deck=True)

def index_page():
    cards = ""
    for u in UNITS:
        num, name, title, desc, lessons, chips = u
        rows = "".join(
            f'<a href="lesson{d["n"]:02d}.html"><span class="code">{d["n"]:02d}</span>'
            f'<span>{esc(d["t"])}</span><span class="arr">→</span></a>' for d in lessons)
        wide = " wide" if num == 3 else ""
        cap, credit = PHOTOS.get(f"unit{num}", ("", ""))
        cards += f'''<article class="card{wide}"><figure class="thumb-fig"><div class="thumb">{cover_img(num)}</div>
<figcaption class="cover-cap"><b>{esc(cap)}</b><span>{esc(credit)}</span></figcaption></figure>
<div class="body"><span class="badge"><b>0{num}</b>{name}</span>
<h2>{esc(title)}</h2><p class="desc">{esc(desc)}</p>
<div class="chips">{''.join(f'<span class="chip">{esc(c)}</span>' for c in chips)}</div>
<nav class="lessons" aria-label="{name}课时">{rows}</nav>
<div class="enter"><a class="btn" href="unit{num}.html">进入整章课件 →</a></div>
</div></article>'''
    body = f'''<main class="wrap">
<section class="hero"><span class="glyph" aria-hidden="true">唐</span>
<div class="eyebrow">中国历史 · 七年级下册 · 验收中</div>
<h1>隋唐至明清</h1>
<p>三个单元、23 课：大运河与长安坊市、辽宋夏金元并立、郑和航线与北京城中轴线。
每课一个<span class="nowrap">互动模块</span>，章课件与单课套用<span class="nowrap">同一模块</span>，<span class="nowrap">分步联动</span>、动画可暂停拖动。</p>
<div class="stats"><span class="stat"><b>3</b>个单元</span>
<span class="stat"><b>23</b>课</span><span class="stat"><b>23</b>个互动模块</span>
<span class="stat"><b>46</b>道检测题</span></div></section>
<div class="sec-head"><h2>七年级下册</h2><span class="tag">验收中</span>
<p>中国古代史 · 隋唐时期至明清时期</p></div>
<div class="grid">{cards}</div>
<div class="sec-head"><h2>后续学期</h2><span class="tag soon">预留 · 建设中</span>
<p>位置已预留，课件制作中</p></div>
<div class="grid reserve">
<div class="card soon" aria-disabled="true"><div class="thumb-soon"><span class="glyph2">近</span></div>
<div class="body"><span class="badge">八年级上册</span><h2>八上 · 中国近代史</h2>
<p class="desc">鸦片战争至解放战争</p>
<div class="enter"><span class="btn soon">敬请期待</span></div></div></div>
<div class="card soon" aria-disabled="true"><div class="thumb-soon"><span class="glyph2">今</span></div>
<div class="body"><span class="badge">八年级下册</span><h2>八下 · 中国现代史</h2>
<p class="desc">新中国成立至新时代</p>
<div class="enter"><span class="btn soon">敬请期待</span></div></div></div>
</div></main>
<footer><span class="fline">初中三年 · <span class="nowrap">历史七下（验收版）</span></span>
<span class="fline">封面与单课配图为<span class="nowrap">授权实拍/公版古画</span>（图下署名，来源见源码 <span class="nowrap">assets/SOURCES.md</span>）；互动地图为<span class="nowrap">真实地形底图</span>（<span class="nowrap">Natural Earth+DEM</span>），<span class="nowrap">政权范围/路线为示意</span>；<span class="nowrap">赵州桥/活字为 3D 示意复原</span></span></footer>'''
    return page("历史七下", body)

def main():
    assert sorted(MODS) == list(range(1, 24)), sorted(MODS)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")
    if os.path.isdir(out):
        shutil.rmtree(out)
    os.makedirs(out)
    files = {"index.html": index_page()}
    for u in UNITS:
        files[f"unit{u[0]}.html"] = unit_page(u)
    for d in ALL:
        files[f"lesson{d['n']:02d}.html"] = lesson_page(d)
    for name, content in files.items():
        assert "doubao" not in content, name
        with open(os.path.join(out, name), "w", encoding="utf-8") as f:
            f.write(content)
    base_dir = os.path.dirname(os.path.abspath(__file__))
    for sub, expect in (("img", 36), ("maps", 13), ("models", 2)):
        src_d = os.path.join(base_dir, "assets", sub)
        dst_d = os.path.join(out, "assets", sub)
        os.makedirs(dst_d)
        files_d = sorted(os.listdir(src_d))
        assert len(files_d) == expect, (sub, files_d)
        for fn in files_d:
            shutil.copy2(os.path.join(src_d, fn), os.path.join(dst_d, fn))
        print(f"copied {len(files_d)} {sub}")
    print(f"built {len(files)} pages -> {out}")
    for n in sorted(files):
        print(n, len(files[n]))

if __name__ == "__main__":
    main()
