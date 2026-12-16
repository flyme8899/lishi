#!/usr/bin/env python3
"""生成人教版地理七年级下册 13 节单课课件（单文件 HTML，6 页结构）。

页面类型：
  two       左：4 张卡片 + 提示条；右：图片 / 表格 / 数据条 / 步骤
  four      4 张卡片一排 + 3 段因果链
  band      顶部横向图带（3D 剖面）+ 4 张卡片 + 提示条
  activity  左：3 个读图/探究问题；右：表格或图
  summary   4 段知识结构 + 一句话总结
  quiz      5 题当堂检测
"""
import html, pathlib

BASE = pathlib.Path(__file__).parent
CSS = (BASE / "styles.css").read_text(encoding="utf-8")
JS = (BASE / "app.js").read_text(encoding="utf-8")
from layout import CRUMB, EXTRA_CSS, anim_pages, LESSON_ANIMS

from lessons import LESSONS


def esc(s):
    return s


def cards_html(cards):
    out = []
    for h, p in cards:
        out.append('<div class="card"><h3>%s</h3><p>%s</p></div>' % (h, p))
    return '<div class="cards">' + "".join(out) + "</div>"


def cards4_html(cards):
    out = ['<div class="card"><h3>%s</h3><p>%s</p></div>' % (h, p) for h, p in cards]
    return '<div class="cards f4">' + "".join(out) + "</div>"


def flow_html(nodes, cols=None, numbered=False):
    if numbered:
        out = ['<div class="node"><span class="n">%02d</span><b>%s</b>%s</div>' % (i + 1, b, t)
               for i, (b, t) in enumerate(nodes)]
    else:
        out = ['<div class="node"><b>%s</b>%s</div>' % (b, t) for b, t in nodes]
    c = cols or len(nodes)
    return ('<div class="flow%s" style="grid-template-columns:repeat(%d,1fr)">'
            % (" s2" if numbered else "", c)) + "".join(out) + "</div>"


def fig_html(src, cap):
    return ('<figure><div class="frame"><img src="%s" alt="%s"></div>'
            '<figcaption>%s</figcaption></figure>' % (src, cap, cap))


def table_html(head, rows):
    h = "".join("<th>%s</th>" % x for x in head)
    body = "".join("<tr>" + "".join("<td>%s</td>" % c for c in r) + "</tr>" for r in rows)
    return '<table class="cmp"><tr>%s</tr>%s</table>' % (h, body)


def bars_html(rows):
    out = []
    for name, pct, val in rows:
        out.append('<div class="bar-row"><span class="t">%s</span><span class="track">'
                   '<span class="fill" data-w="%s"></span></span><span class="v">%s</span></div>'
                   % (name, pct, val))
    return '<div class="bars">' + "".join(out) + "</div>"


def steps_html(items):
    out = "".join('<div class="node" style="margin-bottom:10px"><b>%s</b>%s</div>' % (b, t) for b, t in items)
    return '<div class="flow" style="grid-template-columns:1fr;gap:0">' + out + "</div>"


def right_html(r):
    kind = r.get("kind")
    if kind == "fig":
        return fig_html(r["src"], r["cap"])
    if kind == "table":
        return '<div class="stack">' + table_html(r["head"], r["rows"]) + \
               ('<div class="mnemonic" style="margin-top:0">%s</div>' % r["note"] if r.get("note") else "") + "</div>"
    if kind == "bars":
        return ('<div class="stack">' + bars_html(r["rows"]) +
                ('<div class="mnemonic" style="margin-top:0">%s</div>' % r["note"] if r.get("note") else "") + "</div>")
    if kind == "steps":
        return '<div class="stack">' + steps_html(r["items"]) + "</div>"
    return ""


def render_page(p, idx):
    t = p["type"]
    if t == "two":
        return ('<section class="page%s"><div class="bar"><span class="mark"></span><h2>%s</h2>'
                '<span class="tag">%s</span></div>'
                '<div class="grid2"><div class="stack">%s%s%s</div>%s</div></section>'
                % (" on" if idx == 1 else "", p["h"], p.get("tag", ""),
                   cards_html(p["cards"]),
                   '<div class="note">%s</div>' % p["note"] if p.get("note") else "",
                   ('<div class="qlist">' + "".join(
                       '<div class="q"><button>%s</button><div class="a">%s</div></div>' % (q, a)
                       for q, a in p["qs"]) + "</div>") if p.get("qs") else "",
                   right_html(p["right"])))
    if t == "four":
        return ('<section class="page"><div class="bar"><span class="mark"></span><h2>%s</h2>'
                '<span class="tag">%s</span></div>%s%s%s</section>'
                % (p["h"], p.get("tag", ""), cards4_html(p["cards"]),
                   '<div class="note" style="margin-top:12px">%s</div>' % p["note"] if p.get("note") else "",
                   '<div style="margin-top:12px">%s</div>' % flow_html(p["flow"]) if p.get("flow") else ""))
    if t == "band":
        legend = "".join('<span><i style="background:%s"></i>%s</span>' % (c, n) for c, n in p.get("legend", []))
        return ('<section class="page"><div class="bar"><span class="mark"></span><h2>%s</h2>'
                '<span class="tag">%s</span></div>'
                '<figure class="band" style="min-height:%dpx"><div class="frame"><img src="%s" alt="%s"></div>'
                '<figcaption>%s%s</figcaption></figure>'
                '%s%s</section>'
                % (p["h"], p.get("tag", ""), p.get("height", 330), p["src"], p["h"], p["cap"],
                   ('<span class="legend" style="margin-top:5px">%s</span>' % legend) if legend else "",
                   '<div style="margin-top:12px;flex:0 0 auto">%s</div>' % cards4_html(p["cards"]),
                   '<div class="note" style="margin-top:12px">%s</div>' % p["note"] if p.get("note") else ""))
    if t == "activity":
        qs = "".join('<div class="q"><button>%s</button><div class="lines"><i></i><i></i><i></i></div>'
                     '<div class="a">%s</div></div>' % (q, a) for q, a in p["qs"])
        return ('<section class="page"><div class="bar"><span class="mark"></span><h2>%s</h2>'
                '<span class="tag">%s</span></div><div class="grid2">'
                '<div class="stack"><div class="qlist">%s</div>%s</div>%s</div></section>'
                % (p["h"], p.get("tag", ""), qs,
                   '<div class="note">%s</div>' % p["note"] if p.get("note") else "",
                   right_html(p["right"])))
    if t == "summary":
        nodes = "".join('<div class="node"><span class="n">%02d</span><b>%s</b>%s</div>'
                        % (i + 1, b, t) for i, (b, t) in enumerate(p["flow"]))
        return ('<section class="page"><div class="bar"><span class="mark"></span><h2>%s</h2>'
                '<span class="tag">%s</span></div><div class="sumgrid">'
                '<div class="vflow">%s</div><div class="sumnote">'
                '<div class="mnemonic">%s</div>%s</div></div></section>'
                % (p["h"], p.get("tag", "知识结构"), nodes, p["mnemonic"],
                   ('<div class="note">%s</div>' % p["extra"]) if p.get("extra") else ""))
    if t == "quiz":
        items = []
        for i, q in enumerate(p["items"], 1):
            opts = "".join('<button data-k="%d">%s</button>' % (1 if j == q["k"] else 0, o)
                           for j, o in enumerate(q["opts"]))
            items.append('<div class="qz"><p>%d. %s</p><div class="opts">%s</div>'
                         '<div class="exp">%s</div></div>' % (i, q["q"], opts, q["exp"]))
        return ('<section class="page"><div class="bar"><span class="mark"></span><h2>当堂检测：5 题，点选项即判</h2>'
                '<span class="tag">做完看解析</span></div><div class="fillwrap"><div class="quiz">%s</div>%s</div>'
                '<div class="score" id="score" data-got="0" data-all="0">本题得分 <b>0</b> / 0</div>'
                '<div class="hint">键盘 ← → 可翻页</div></section>'
                % ("".join(items), ('<div class="mnemonic" style="margin-top:16px">%s</div>' % p["after"]) if p.get("after") else ""))
    raise ValueError(t)


def render_lesson(L):
    pages = L["pages"]
    nav = ['<button data-i="0" aria-selected="true">导入</button>']
    names = list(L.get("nav", []))
    _ap,_an = anim_pages(LESSON_ANIMS.get(L["file"], []))
    _cut=max(0,len(names)-1)
    names = names[:_cut]+_an+names[_cut:]
    for i, n in enumerate(names, 1):
        nav.append("<button>%s</button>" % n)
    nav.append("<button>检测</button>")

    body = []
    # 0 导入页
    hero = L["hero"]
    nums = "".join('<div class="num"><b>%s</b><span>%s</span></div>' % (a, b) for a, b in L["nums"])
    obj = "".join("<li>%s</li>" % o for o in L["obj"])
    body.append('''<section class="page on">
      <div class="hero">
        <div class="left">
          <span class="chip"><i></i>%s · %s</span>
          <h2>%s<em>%s</em></h2>
          <p class="sub">%s</p>
          <div class="nums">%s</div>
          <div class="goal"><b>学习目标</b><ul>%s</ul></div>
        </div>
        <div class="right"><img src="%s" alt="%s"><div class="cap">%s</div></div>
      </div>
    </section>''' % (L["chapter"], L["section"], L["title1"], L["title2"], L["lead"], nums, obj,
                     hero["src"], hero["cap"], hero["cap"]))
    rendered=[render_page(p,i) for i,p in enumerate(pages,1)]
    apages, anames = anim_pages(LESSON_ANIMS.get(L["file"], []))
    cut=max(0,len(rendered)-2)
    body.extend(rendered[:cut]+apages+rendered[cut:])
    L["_anames"]=anames; L["_acut"]=cut

    return '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s · %s · 单课课件（人教版七年级下册）</title>
<style>/*__CSS__*/</style>
</head>
<body>
<div id="app"><div class="stage">
  {CRUMB}
  <header class="nav">
    <div class="brand"><span class="seal">%s</span>
      <div><h1>%s · %s</h1><span class="sub">人教版 · 七年级下册 · 单课课件</span></div>
    </div>
    <nav class="tabs" id="tabs">%s</nav>
    <div class="pager"><span class="pn" id="pn">1 / %d</span>
      <button id="prev">‹</button><button id="next">›</button></div>
  </header>
  <main class="pages">%s</main>
</div></div>
<script>/*__JS__*/</script>
</body>
</html>''' % (L["chapter"], L["section"], L["seal"], L["chapter"], L["section"],
               "".join(nav), len(body), "".join(body))


def main():
    out = BASE / "site"
    out.mkdir(exist_ok=True)
    for L in LESSONS:
        h = render_lesson(L).replace("/*__CSS__*/", CSS+EXTRA_CSS).replace("/*__JS__*/", JS).replace("{CRUMB}", CRUMB.format(cur=L["chapter"]+" "+L["section"]))
        (out / (L["file"] + ".html")).write_text(h, encoding="utf-8")
        print("built", L["file"], round(len(h) / 1024), "KB")
    # 门户页
    (out / "index.html").write_text(portal(), encoding="utf-8")
    print("built index.html")



def portal():
    import shutil
    if (BASE / "assets").exists():
        dst = BASE / "site" / "assets"
        if dst.exists(): shutil.rmtree(dst)
        shutil.copytree(BASE / "assets", dst)
    order, groups = [], {}
    for L in LESSONS:
        if L["chapter"] not in groups:
            groups[L["chapter"]] = {"desc": L["chapdesc"], "items": []}; order.append(L["chapter"])
        groups[L["chapter"]]["items"].append(L)
    meta = {"第七章": ("07","我们生活的大洲——亚洲","assets/hero7.jpg"),
            "第八章": ("08","我们邻近的地区和国家","assets/hero8.jpg"),
            "第九章": ("09","东半球其他的地区和国家","assets/hero9.jpg"),
            "第十章": ("10","西半球的国家","assets/hero10.jpg"),
            "第十一章": ("11","极地地区","assets/hero11.jpg")}
    cards=[]
    for ch in order:
        num,full,cover = meta[ch]; items=groups[ch]["items"]
        rows="".join('<a class="lesson-row" href="%s.html"><span class="code">%s</span><span class="lname">%s</span><span class="arr">›</span></a>'
                     % (L["file"], L["section"], L["portal_title"]) for L in items)
        cards.append('<article class="ch-card"><div class="thumb"><img src="%s" alt="%s">'
          '</div><div class="ch-body"><span class="ch-badge">%s %s</span><h3>%s</h3>'
          '<p>%s</p><div class="ch-chips"><span class="ch-chip">%d 节单课</span><span class="ch-chip">动画演示</span></div>'
          '<div class="lessons">%s</div><a class="btn-enter" href="%s.html">进入整章课件</a></div></article>'
          % (cover, full, num, ch, full, groups[ch]["desc"], len(items), rows, num))
    soon="".join('<article class="card-soon"><div class="thumb-soon"><span class="glyph2">%s</span>'
      '<span class="ch-badge soon">预留</span></div><div class="ch-body"><h3>%s</h3><p>%s</p>'
      '<div class="ch-chips"><span class="ch-chip">预留位置</span><span class="ch-chip">建设中</span></div>'
      '<span class="btn-soon">敬请期待</span></div></article>' % x for x in
      [("疆","八上 · 中国地理","位置、自然环境与自然资源。"),("域","八下 · 中国区域","区域发展与区域联系。"),("球","九年级 · 世界与中国","位置待建设。")])
    return """<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>地理 · 七年级下册 · 初中三年</title><style>
:root{--paper:#F6F1E7;--card:#FFFDF8;--ink:#2B2620;--muted:#6F6557;--line:#E3D9C8;--accent:#2E7D5B;--accent-dark:#25684C;--radius:18px;--shadow:0 10px 30px rgba(60,45,20,.10);--serif:"Noto Serif SC","Songti SC",serif;--sans:"Noto Sans SC","PingFang SC","Microsoft YaHei",sans-serif}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--sans);
background-image:radial-gradient(rgba(60,45,20,.055) 1px,transparent 1.15px);background-size:22px 22px}
a{text-decoration:none;color:inherit}.wrap{max-width:1180px;margin:0 auto;padding:0 24px 40px}
.topbar{position:sticky;top:0;z-index:50;height:44px;background:rgba(246,241,231,.9);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.topbar-in{max-width:1180px;margin:0 auto;padding:0 24px;height:44px;display:flex;align-items:center;gap:18px}
.brand{font-family:var(--serif);font-size:15px;font-weight:700;letter-spacing:.06em;display:inline-flex;align-items:center;gap:8px;height:44px}
.brand i{width:9px;height:9px;border-radius:50%;background:var(--accent)}
.crumb{display:flex;gap:8px;font-size:13px;color:var(--muted);align-items:center}.crumb a{display:inline-flex;align-items:center;height:44px}
.crumb a:hover{color:var(--accent)}.crumb b{color:var(--accent)}
.hero{margin-top:22px;border-radius:var(--radius);box-shadow:var(--shadow);color:#FFFDF8;padding:36px 38px;
background:radial-gradient(rgba(255,253,248,.14) 1px,transparent 1.15px),linear-gradient(135deg,#35936B,var(--accent) 48%,#1E5B41);background-size:22px 22px,100% 100%}
.kicker{display:inline-flex;border:1px solid rgba(255,253,248,.45);background:rgba(255,253,248,.12);border-radius:999px;padding:6px 14px;font-size:12px;letter-spacing:.14em;margin-bottom:16px}
h1{font-family:var(--serif);font-size:56px;line-height:1.08;margin:0 0 12px}h1 small{display:block;font-family:var(--sans);font-size:16px;color:rgba(255,253,248,.88);margin-top:12px;letter-spacing:.08em}
.hero p{font-size:15px;line-height:1.9;color:rgba(255,253,248,.9);max-width:36em}
.stats{display:flex;flex-wrap:wrap;gap:8px;margin-top:18px}.stat{border:1px solid rgba(255,253,248,.4);background:rgba(255,253,248,.13);border-radius:999px;padding:6px 14px;font-size:12.5px}
.stat b{font-family:var(--serif);font-size:17px}
.section-head{display:flex;align-items:baseline;gap:14px;margin:30px 0 14px;flex-wrap:wrap}
.section-head h2{font-family:var(--serif);font-size:22px;margin:0}.section-head p{font-size:12.5px;color:var(--muted);margin:0}
.ch-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:20px}
.ch-card,.card-soon{display:flex;flex-direction:column;background:var(--card);border:1px solid var(--line);border-radius:var(--radius);overflow:hidden;box-shadow:var(--shadow)}
.ch-card:last-child{grid-column:1/-1}
.thumb{aspect-ratio:3/2;max-height:340px;background:#E4F0E9;display:grid;place-items:center;position:relative;overflow:hidden;flex:none}
.thumb img{width:100%;height:100%;object-fit:contain;display:block;padding:10px}
.ch-badge{align-self:flex-start;margin-bottom:10px;background:var(--accent);color:#fff;border-radius:999px;padding:6px 13px;font-size:12.5px;font-weight:600;box-shadow:0 4px 12px rgba(0,0,0,.18)}
.ch-badge.soon{background:#8A7E6B}.ch-body{padding:20px 22px;display:flex;flex-direction:column;flex:1}
.ch-body h3{font-family:var(--serif);font-size:21px;margin:0 0 8px}.ch-body p{font-size:13.5px;line-height:1.75;color:var(--muted);margin:0 0 12px}
.ch-chips{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:12px}.ch-chip{font-size:12px;color:var(--accent-dark);background:#E4F0E9;border:1px solid rgba(46,125,91,.25);border-radius:999px;padding:4px 11px}
.lessons{display:flex;flex-direction:column}.lesson-row{display:flex;align-items:center;gap:12px;min-height:44px;border-top:1px dashed var(--line);font-size:14px}
.lesson-row:hover{color:var(--accent)}.lesson-row .code{color:var(--accent);font-size:12.5px;min-width:64px}.lesson-row .lname{flex:1}
.btn-enter{margin-top:16px;display:inline-flex;align-items:center;justify-content:center;min-height:48px;background:var(--accent);color:#fff;border-radius:999px;font-weight:600;font-size:14.5px}
.card-soon{border-style:dashed}.thumb-soon{height:120px;display:grid;place-items:center;position:relative;background:rgba(107,98,87,.06)}
.glyph2{font-family:var(--serif);font-size:64px;font-weight:700;color:rgba(107,98,87,.28)}
.btn-soon{margin-top:auto;display:inline-flex;align-items:center;justify-content:center;min-height:44px;border-radius:999px;border:1px dashed #CBBFA5;color:var(--muted)}
.grid-reserve{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.foot{margin-top:28px;font-size:12.5px;color:var(--muted);line-height:1.8}
@media(max-width:768px){.wrap{padding:0 16px 32px}h1{font-size:38px}.hero{padding:26px 22px}
.ch-grid,.grid-reserve{grid-template-columns:1fr}.thumb{max-height:260px}.topbar-in{padding:0 16px}}
</style></head><body>
<header class="topbar"><div class="topbar-in"><a class="brand" href="../"><i></i>初中三年</a>
<nav class="crumb"><a href="../">门户</a><span>/</span><a href="../geo/">地理</a><span>/</span><b>七年级下册</b></nav></div></header>
<main class="wrap"><section class="hero"><span class="kicker">地理 · 人教版七年级下册</span>
<h1>我们生活的世界<small>亚洲 · 邻近地区 · 其他地区 · 西半球 · 极地</small></h1>
<p>五章整章课件与十五节单课同源套用：真实地图与 DEM 地形配图、过程动画演示、热点读图与点选配对，左舞台右讲解。</p>
<div class="stats"><span class="stat"><b>5</b> 章</span><span class="stat"><b>15</b> 节单课</span><span class="stat"><b>14</b> 个动画模块</span><span class="stat">验收中</span></div></section>
<div class="section-head"><h2>七年级下册 · 验收中</h2><p>进入整章课件，或从课时行直达单课。</p></div>
<div class="ch-grid">""" + "".join(cards) + """</div>
<div class="section-head"><h2>后续学期</h2><p>位置已经留好，暂不放入内容。</p></div>
<div class="grid-reserve">""" + soon + """</div>
<p class="foot">配图来源与授权见源码 assets/SOURCES.md；专题界线为教材示意，图内已注明。真实浏览器与真机手势待目检。</p>
</main></body></html>"""


if __name__ == "__main__":
    main()
