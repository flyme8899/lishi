# -*- coding: utf-8 -*-
"""生成 21 个课时 HTML 与七上目录页。"""
import html
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "assets"))
import data_part1  # noqa: E402
import data_part2  # noqa: E402

UNITS = data_part1.UNITS
LESSONS = data_part1.LESSONS + data_part2.LESSONS
OUT = HERE / "lessons"
OUT.mkdir(exist_ok=True)


def e(value):
    return html.escape(str(value), quote=False)


def attr(value):
    return html.escape(str(value), quote=True)


def unit_of(lesson):
    return UNITS[lesson["unit"]]


def lesson_label(lesson):
    return f"第{lesson['id']}课 {lesson['short']}"


def page_tabs():
    names = ["封面", "时空定位", "核心知识", "史料研读", "本课图鉴", "板书作业"]
    out = []
    for i, name in enumerate(names):
        cls = ' class="on"' if i == 0 else ""
        out.append(f'<button data-p="{i}"{cls}>{name}</button>')
    return "".join(out)


def cover(lesson):
    u = unit_of(lesson)
    tags = "".join(f"<span>{e(t)}</span>" for t in lesson["tags"])
    stats = "".join(
        f'<div class="stat"><b>{e(v)}</b><span>{e(l)}</span></div>'
        for v, l in lesson["stats"]
    )
    return f"""
    <section class="page on" id="p1">
      <div class="cover">
        <div class="cover-main">
          <div class="eyebrow">2024 统编版 · 中国历史 · 七年级上册</div>
          <div class="unit-line">{e(u['name'])} · {e(u['title'])}</div>
          <h1>{lesson['title_html']}</h1>
          <p class="keyq">{lesson['keyq']}</p>
          <div class="cover-tags">{tags}</div>
          <div class="cover-stats">{stats}</div>
          <div class="cover-actions">
            <button onclick="document.querySelector('.tabs button[data-p=\\'1\\']').click()"><b>02</b> 进入时空定位</button>
            <button onclick="document.querySelector('.tabs button[data-p=\\'2\\']').click()"><b>03</b> 查看核心知识</button>
            <button onclick="document.querySelector('.tabs button[data-p=\\'4\\']').click()"><b>05</b> 本课图鉴</button>
          </div>
        </div>
        <div class="cover-visual">
          <img src="../assets/img/{e(lesson['hero'])}" alt="{attr(lesson['hero_cap'])}" style="object-position:{e(lesson.get('hero_pos','center'))}">
          <div class="cover-badge"><span>第 {e(lesson['num'])} 课</span><span>教材核心 · 单屏课件</span></div>
          <div class="cover-watermark">{e(lesson['num'])}</div>
          <div class="cover-caption">
            <b>{e(lesson['hero_cap'])}</b>
            <em>{e(lesson['hero_sub'])} · 图源：AI 生成，仅作教学情境示意</em>
          </div>
        </div>
      </div>
    </section>"""


def time_page(lesson):
    m = lesson["map"]
    routes = m.get("routes") or ({"route": m["route"]} if m.get("route") else None)
    route_tools = '<div class="map-tools" id="route-tools"></div>' if routes else ""
    conquest = '<div class="conquest" id="conquest"></div>' if m.get("conquest") else ""
    route_foot = """
        <div class="route-foot" id="route-foot" style="display:none">
          <button id="route-prev">‹ 上一站</button>
          <button id="route-next">下一站 ›</button>
          <button id="route-all">全线</button>
          <button id="route-start">回到起点</button>
          <span class="pos" id="route-pos">第 1 / 1 站</span>
        </div>""" if routes else ""
    return f"""
    <section class="page" id="p2">
      <div class="page-head"><span class="mark"></span><h2>时空定位</h2>
        <span class="desc">真实地形沙盘 · 历史路线为示意</span>
        <div class="head-right"><span class="chip"><b>读图</b> 点年代尺或地图站点，切换事件</span></div>
      </div>
      <div class="page-body">
        <div class="time-grid">
          <div class="card map-card">
            <div class="card-head"><h3>真实地形沙盘</h3>{route_tools}<span class="sub">现代地形 · 不画国界</span></div>
            <div class="map-stage">
              <svg id="map" viewBox="0 0 1000 620" aria-label="历史地图示意"></svg>
              <div class="map-legend">
                <span><i style="background:#A8402D"></i>事件站点</span>
                <span><i style="background:#8B6848"></i>战役 / 关隘</span>
                <span><i style="background:#7D6B52"></i>都城 / 遗址</span>
              </div>
              <div class="map-note">真实地形沙盘：现代地形，不画国界；历史路线为示意。</div>
              <div class="map-scale"><div class="bar"></div>历史路线示意 · 非现代国界</div>
            </div>
            {conquest}
            {route_foot}
          </div>
          <div class="card tl-card">
            <div class="card-head"><h3>时间轴</h3><span class="sub">点击事件，地图同步定位</span></div>
            <div class="tl-list" id="tl-list"></div>
            <div class="tl-detail" id="tl-detail"></div>
          </div>
        </div>
      </div>
    </section>"""


def core_page(lesson):
    asks = ["它为什么会在此时出现？", "它怎样改变当时的社会？", "它对后世留下什么影响？"]
    cards = []
    for i, c in enumerate(lesson["core"]):
        pts = "".join(f"<li>{p}</li>" for p in c["points"])
        kw = lesson["exam"][i] if i < len(lesson["exam"]) else ""
        cards.append(f"""
            <article class="card core-card" data-idx="{e(c['label'])}">
              <div class="core-left">
                <div class="idx">{e(c['label'])}<span class="tag">{e(c['tag'])}</span></div>
                <h3>{e(c['title'])}</h3>
              </div>
              <div class="core-mid">
                <p class="lead">{c['lead']}</p>
                <ul>{pts}</ul>
              </div>
              <div class="core-right">
                <div class="core-kw"><b>考点</b><span>{e(kw)}</span></div>
                <div class="core-ask"><b>想一想</b><span>{e(asks[i % 3])}</span></div>
                <div class="core-tags"><span>{e(lesson['tags'][i] if i < len(lesson['tags']) else lesson['tags'][0])}</span></div>
              </div>
            </article>""")
    return f"""
    <section class="page" id="p3">
      <div class="page-head"><span class="mark"></span><h2>核心知识</h2>
        <span class="desc">三条主线：先定位，再理解，最后形成联系</span>
        <div class="head-right"><span class="chip"><b>本课</b> {e(lesson['stats'][0][0])} — {e(lesson['stats'][2][0])}</span></div>
      </div>
      <div class="page-body">
        <div class="core-wrap">
          <div class="core-grid">{''.join(cards)}</div>
          <div class="core-thread"><span class="lab">主线</span><p>{lesson['thread']}</p></div>
        </div>
      </div>
    </section>"""


def source_page(lesson):
    s = lesson["source"]
    image = ""
    if s.get("image"):
        image = f"""
            <div class="source-img">
              <img src="../assets/img/{e(s['image'])}" alt="{attr(s.get('image_cap','教学配图'))}">
              <div class="cap"><b>{e(s.get('image_cap','教学配图'))}</b>艺术复原 · 非史料原图</div>
            </div>"""
    else:
        image = """
            <div class="source-emblem">
              <b>史</b>
              <span>史料是历史的证据</span>
              <i>读材料 · 辨真伪 · 作解释</i>
            </div>"""
    steps = "".join(
        f'<div class="step"><span class="n">{i+1:02d}</span><div><h4>{e(x["h"])}</h4><p>{x["p"]}</p></div></div>'
        for i, x in enumerate(s["steps"])
    )
    return f"""
    <section class="page" id="p4">
      <div class="page-head"><span class="mark"></span><h2>史料研读</h2>
        <span class="desc">读懂材料 · 联系课文 · 形成结论</span>
        <div class="head-right"><span class="chip"><b>方法</b> 论从史出</span></div>
      </div>
      <div class="page-body">
        <div class="source-grid">
          <div class="card source-card">
            <div class="source-label">{e(s['label'])}</div>
            <div class="quote">{s['quote']}</div>
            <div class="cite">—— {e(s['cite'])}</div>
            {image}
          </div>
          <div class="card source-work">
            <div class="card-head"><h3>三步读史料</h3><span class="sub">先看材料，再看结论</span></div>
            <div class="steps">{steps}</div>
            <div class="source-questions">
              <div class="lab">读史三问</div>
              <div class="q"><b>01</b><span>这段材料是谁写的？写给他的读者什么信息？<em>先看作者、出处与写作对象</em></span></div>
              <div class="q"><b>02</b><span>材料中的关键信息，能和课文哪些史实对应？<em>圈出时间、人物、制度、事件</em></span></div>
              <div class="q"><b>03</b><span>据此可以得出什么结论？还需要补充什么证据？<em>结论要有材料支撑，并说明证据边界</em></span></div>
            </div>
            <div class="answer-wrap">
              <div class="lab">结论提示</div>
              <div class="answer" id="answer">{s['answer']}</div>
              <button class="reveal" id="reveal">点此揭示</button>
              <p class="answer-note">先写出自己的判断，再对照提示补充证据。</p>
            </div>
            <div class="method-note">提示：先让学生用自己的话说材料，再对照结论；不要用结论替代阅读过程。</div>
          </div>
        </div>
      </div>
    </section>"""


def gallery_page(lesson):
    cards = []
    for i, g in enumerate(lesson["gallery"]):
        if g.get("diagram") == "tuien":
            visual = f"""<div class="g-dia">
              <span class="num">{i+1:02d}</span>
              <div class="dia-kicker">制度示意 · 一张图看懂</div>
              <div class="dia-box dia-top">诸侯王</div>
              <div class="dia-branch"><i></i><i></i></div>
              <div class="dia-row">
                <div class="dia-box dia-eldest">嫡长子<span>继承王位</span></div>
                <div class="dia-box dia-other">其他子弟<span>分封为侯</span></div>
              </div>
              <div class="dia-underrow">
                <div></div>
                <div class="dia-hou"><div class="dia-drop"></div><div class="dia-merge">侯国归郡管辖</div></div>
              </div>
              <div class="dia-flow"><span>诸侯国越分越小</span><b>→</b><span>中央集权加强</span></div>
            </div>"""
        elif g.get("display_sheet"):
            pos = ["0% 50%","50% 50%","100% 50%"][int(g.get("panel", 0))]
            visual = f'<div class="g-img g-display-img g-sheet" role="img" aria-label="{attr(g["title"])}" style="background-image:url(\'../assets/img/{e(g["display_sheet"])}\');background-position:{pos}"><span class="num">{i+1:02d}</span><span class="g-art">艺术复原 · 非史料原图</span></div>'
        elif g.get("display_image"):
            visual = f'<div class="g-img g-display-img"><img src="../assets/img/{e(g["display_image"])}" alt="{attr(g["title"])}"><span class="num">{i+1:02d}</span><span class="g-art">艺术复原 · 非史料原图</span></div>'
        elif g.get("image"):
            visual = f'<div class="g-img"><img src="../assets/img/{e(g["image"])}" alt="{attr(g["title"])}"><span class="num">{i+1:02d}</span></div>'
        else:
            visual = f'<div class="g-icon"><b>{e(g.get("icon", "史"))}</b><span>0{i+1}</span></div>'
        points = "".join(f"<li>{x}</li>" for x in g["points"])
        exam = lesson["exam"][i] if i < len(lesson["exam"]) else ""
        card_cls = "card g-card g-display" if (g.get("display_image") or g.get("display_sheet")) else ("card g-card g-diagram" if g.get("diagram") else "card g-card")
        cards.append(f"""
            <article class="{card_cls}" data-focus="{attr(g['focus'])}">
              {visual}
              <div class="g-body">
                <div class="g-main">
                  <div class="g-title">
                    <h3>{e(g['title'])}</h3>
                    <div class="sub">{e(g['sub'])}</div>
                  </div>
                  <div class="g-text">
                    <p>{e(g['text'])}</p>
                    <ul>{points}</ul>
                  </div>
                </div>
                <div class="g-side">
                  <div class="lab">图鉴解读</div>
                  <p>{g['focus']}</p>
                  <div class="side-exam"><b>考点</b><span>{e(exam)}</span></div>
                </div>
              </div>
            </article>""")
    exam = "".join(f"<span>{e(x)}</span>" for x in lesson["exam"])
    return f"""
    <section class="page" id="p5">
      <div class="page-head"><span class="mark"></span><h2>本课图鉴</h2>
        <span class="desc">三件“教材物证”，图文一体看考点</span>
        <div class="head-right"><span class="chip"><b>图鉴</b> 文物 / 场景 / 制度</span></div>
      </div>
      <div class="page-body">
        <div class="gallery-wrap">
          <div class="gallery-grid">{''.join(cards)}</div>
          <div class="exam-strip"><span class="lab">考点一句话</span><div class="items">{exam}</div></div>
        </div>
      </div>
    </section>"""


def board_page(lesson):
    b = lesson["board"]
    branches = []
    for x in b["branches"]:
        items = "".join(f"<li>{e(i)}</li>" for i in x["items"])
        branches.append(f'<div class="branch" data-word="{e(x["h"][:1])}"><h4>{e(x["h"])}</h4><ul>{items}</ul></div>')
    must = "".join(
        f'<div class="must-item"><span class="n">{i+1:02d}</span><p>{x}</p></div>'
        for i, x in enumerate(lesson["must"])
    )
    tasks = "".join(f"<li>{x}</li>" for x in lesson["tasks"])
    if lesson.get("next"):
        nxt = next((x for x in LESSONS if x["id"] == lesson["next"]), None)
        if nxt:
            next_html = f'<a class="next-card" href="lesson-{nxt["num"]}.html"><span class="k">下一课</span><b>第{nxt["id"]}课 {e(nxt["short"])}</b><span class="arrow">→</span></a>'
        else:
            next_html = '<a class="next-card" href="../qishang.html"><span class="k">课程结束</span><b>返回七上目录</b><span class="arrow">→</span></a>'
    else:
        next_html = '<a class="next-card" href="../qishang.html"><span class="k">课程结束</span><b>返回七上目录</b><span class="arrow">→</span></a>'
    return f"""
    <section class="page" id="p6">
      <div class="page-head"><span class="mark"></span><h2>板书与作业</h2>
        <span class="desc">一页带走：结构、必背、任务</span>
        <div class="head-right"><span class="chip"><b>作业</b> 可当堂完成</span></div>
      </div>
      <div class="page-body">
        <div class="board-grid">
          <div class="card board-card">
            <div class="board-center">{e(b['center'])}</div>
            <div class="board-line"></div>
            <div class="branches">{''.join(branches)}</div>
            <div class="board-timeline">
              <div class="lab">年代尺</div>
              <div class="bt-items">{''.join(f'<div class="bt"><b>{e(t["year"])}</b><span>{e(t["name"])}</span></div>' for t in lesson["timeline"])}</div>
            </div>
            <div class="board-tip">留白处可随堂板书补充</div>
          </div>
          <div class="board-right">
            <div class="card must-card">
              <div class="card-head"><h3>必须记住</h3><span class="sub">考前一眼</span></div>
              {must}
              <div class="key-card"><h4>考点速记</h4><ul>{''.join(f'<li>{e(x)}</li>' for x in lesson['exam'])}</ul></div>
              <div class="task-card"><h4>课堂任务</h4><ol>{tasks}</ol></div>
              <div class="mini-thread"><b>一句话主线</b><p>{lesson['thread']}</p></div>
              <div class="board-visual"><img src="../assets/img/{e(lesson['hero'])}" alt="{attr(lesson['hero_cap'])}"><span>{e(lesson['hero_cap'])} · 艺术复原</span></div>
              {next_html}
              <a class="back-home" href="../qishang.html">← 返回七上目录</a>
            </div>
          </div>
        </div>
      </div>
    </section>"""


def build_lesson(lesson):
    u = unit_of(lesson)
    routes = lesson["map"].get("routes") or ({"route": lesson["map"]["route"]} if lesson["map"].get("route") else None)
    L = {
        "id": lesson["id"],
        "title": lesson["short"],
        "map": lesson["map"],
        "timeline": lesson["timeline"],
    }
    data_json = json.dumps(L, ensure_ascii=False, separators=(",", ":"))
    prev_id = lesson["id"] - 1 if lesson["id"] > 1 else None
    prev_html = ""
    if prev_id:
        prev = next(x for x in LESSONS if x["id"] == prev_id)
        prev_html = f'<a class="home-link" href="lesson-{prev["num"]}.html">‹ 第{prev_id}课</a>'
    html_doc = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>第{lesson['id']}课 {e(lesson['short'])} · 七年级上册历史</title>
<link rel="stylesheet" href="../assets/lesson.css">
</head>
<body>
<div class="mobile-hint" id="mobile-hint">
  <span>16:9 投屏课件，建议横屏全屏观看</span>
  <button id="mobile-fs">横屏全屏</button>
  <button id="mobile-close" aria-label="关闭提示">×</button>
</div>
<div id="viewport">
  <div id="canvas" style="--unit:{u['color']};--unit-soft:{u['soft']}">
    <header class="nav">
      <div class="brand"><div class="logo">史</div><div><b>七年级上册 · 21课时</b><small>2024 统编版 · 中国历史</small></div></div>
      <a class="home-link" href="../qishang.html">← 七上目录</a>
      {prev_html}
      <div class="lesson-chip"><b>第{lesson['num']}课</b><span>{e(lesson['short'])}</span></div>
      <nav class="tabs">{page_tabs()}</nav>
      <div class="pager"><button id="prev-page" title="上一页">‹</button><span id="counter">01 / 06</span><button id="next-page" title="下一页">›</button><button id="fs">全屏</button></div>
    </header>
    {cover(lesson)}
    {time_page(lesson)}
    {core_page(lesson)}
    {source_page(lesson)}
    {gallery_page(lesson)}
    {board_page(lesson)}
  </div>
</div>
<script>window.LESSON = {data_json};</script>
<script src="../assets/lesson.js"></script>
</body>
</html>
"""
    (OUT / f"lesson-{lesson['num']}.html").write_text(html_doc, encoding="utf-8")
    return len(html_doc.encode("utf-8"))


def build_index():
    """生成七上目录页（册次 → 单元 → 课时）。"""
    cards_by_unit = {k: [] for k in UNITS}
    for lesson in LESSONS:
        u = UNITS[lesson["unit"]]
        tags = "".join(f"<span>{e(t)}</span>" for t in lesson["tags"])
        cards_by_unit[lesson["unit"]].append(f"""
        <a class="lesson-card" href="lessons/lesson-{lesson['num']}.html" data-search="{attr((lesson['short']+' '+' '.join(lesson['tags'])+' '+lesson['keyq']).lower())}" data-unit="{lesson['unit']}" data-id="{lesson['id']}">
          <div class="thumb"><img src="assets/img/{e(lesson['hero'])}" alt="{attr(lesson['short'])}" loading="eager" decoding="async"><span class="no">{lesson['num']}</span><span class="unit-tag">{e(u['short'])}</span></div>
          <div class="lc-body">
            <div class="lc-kicker">第{lesson['id']}课 · {e(u['name'])}</div>
            <h3>{e(lesson['short'])}</h3>
            <p>{e(lesson['keyq'])}</p>
            <div class="lc-tags">{tags}</div>
            <div class="lc-foot"><span>6 页 · 教材风</span><b>进入课件 →</b></div>
          </div>
        </a>""")
    sections = []
    for k, u in UNITS.items():
        count = len(cards_by_unit[k])
        sections.append(f"""
      <section class="unit-section" id="unit-{k}" data-unit="{k}">
        <div class="unit-head">
          <div class="unit-no">0{k}</div>
          <div><h2>{e(u['name'])} <small>{e(u['short'])}</small></h2><p>{e(u['title'])}</p></div>
          <div class="unit-count">{count} 课时</div>
        </div>
        <div class="lesson-grid{' count-3' if count in (3, 6) else ''}">{''.join(cards_by_unit[k])}</div>
      </section>""")
    unit_jump = "".join(
        f'<a class="uj-item" href="#unit-{k}" style="--uc:{u["color"]}"><b>0{k}</b><span>{e(u["short"])}</span><small>{len(cards_by_unit[k])} 课时</small></a>'
        for k, u in UNITS.items()
    )
    index = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>七年级上册 · 历史小册</title>
<link rel="stylesheet" href="assets/home.css">
<link rel="stylesheet" href="assets/site.css">
</head>
<body>
<header class="site-head">
  <div class="site-head-inner">
    <a class="site-brand" href="index.html">
      <span class="brand-seal">史</span>
      <span><b>历史小册</b><small>2024 统编版 · 初中历史</small></span>
    </a>
    <nav class="grade-tabs" aria-label="册次导航">
      <a class="on" href="qishang.html">七年级上册</a>
      <a href="qixia.html">七年级下册</a>
      <a href="bashang.html">八年级上册</a>
      <a href="baxia.html">八年级下册</a>
    </nav>
    <a class="site-head-link" href="index.html">总目录</a>
  </div>
</header>

<div class="home-wrap qishang-page">
  <div class="breadcrumb"><a href="index.html">总目录</a><i>/</i><span>七年级上册</span></div>
  <header class="home-hero">
    <div class="hero-left">
      <div class="hero-eyebrow">2024 统编版 · 中国历史 · 七年级上册</div>
      <h1>七年级上册<br><em>中国古代史</em></h1>
      <p class="hero-desc">四个单元，21 课时。每课 6 页：封面、时空定位、核心知识、史料研读、本课图鉴、板书作业；真实地形沙盘与单屏投屏版式。</p>
      <div class="hero-actions"><a class="primary" href="lessons/lesson-01.html">从第 1 课开始 →</a><a href="index.html">← 返回总目录</a></div>
      <div class="hero-stats"><div><b>21</b><span>课时</span></div><div><b>4</b><span>单元</span></div><div><b>6</b><span>页 / 课</span></div><div><b>1</b><span>册已上线</span></div></div>
    </div>
    <div class="hero-right">
      <img src="assets/img/hero-unit3.jpg" alt="秦汉长城与丝路商队">
      <div class="hero-caption"><b>一条主线</b><span>从史前到南北朝，看见中华文明的连续与交融</span></div>
    </div>
  </header>

  <nav class="unit-jump" aria-label="单元快速导航">{unit_jump}</nav>

  <section class="home-toolbar">
    <div class="toolbar-label"><b>课时目录</b><span>按单元排列 · 共 21 课</span></div>
    <div class="search"><input id="search" type="search" placeholder="搜索课时、关键词，如：商鞅、丝绸之路、孝文帝"><span id="search-count"></span></div>
  </section>

  <main id="sections">{''.join(sections)}</main>
  <div class="empty" id="empty">没有匹配的课时，换个关键词试试。</div>

  <footer class="home-foot">
    <div><b>使用提示</b> 点击任意课时进入 6 页课件；← → 翻页，F 全屏。地图为真实地形沙盘，不画国界；历史路线与教学配图为示意。</div>
    <div class="foot-right">21课时 · 七年级上册 · 历史</div>
  </footer>
</div>
<script src="assets/home.js"></script>
</body>
</html>
"""
    (HERE / "qishang.html").write_text(index, encoding="utf-8")
    return len(index.encode("utf-8"))


if __name__ == "__main__":
    sizes = []
    for lesson in LESSONS:
        sizes.append((lesson["id"], build_lesson(lesson)))
    index_size = build_index()
    print("lessons:", len(sizes), "total bytes:", sum(x[1] for x in sizes))
    print("min/max:", min(sizes, key=lambda x: x[1]), max(sizes, key=lambda x: x[1]))
    print("qishang bytes:", index_size)
