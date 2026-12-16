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
from layout import CRUMB, EXTRA_CSS, anim_pages, CHAPTER_ANIMS

from chapters import CHAPTERS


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


def hot_html(p):
    spots, panels = [], []
    for i, (x, y, t, d) in enumerate(p["spots"]):
        spots.append('<button class="spot%s" style="left:%.1f%%;top:%.1f%%" data-i="%d" '
                     'aria-label="%s">%d</button>' % (' on' if i == 0 else '', x, y, i, t, i + 1))
        panels.append('<div class="spt%s" data-i="%d"><h4>%s</h4><p>%s</p></div>'
                      % (' show' if i == 0 else '', i, t, d))
    lst = "".join('<li><i>%d</i>%s</li>' % (i + 1, t) for i, (x, y, t, d) in enumerate(p["spots"]))
    return ('<div class="hotwrap"><div class="diagram"><div class="dwrap">%s%s</div></div>'
            '<aside class="spotpanel"><div class="sptip">点击图中编号，或从下面挑一条看</div>'
            '<ul class="splist">%s</ul>%s</aside></div>'
            % (p["svg"], "".join(spots), lst, "".join(panels)))


def match_html(p):
    n = len(p["pairs"])
    left = "".join('<button class="mitem" data-k="%d">%s</button>' % (i, a)
                   for i, (a, b) in enumerate(p["pairs"]))
    order = p.get("order") or list(range(n))
    right = "".join('<button class="mitem" data-k="%d">%s</button>' % (k, p["pairs"][k][1])
                    for k in order)
    return ('<div class="matchbox"><div class="matchwrap" data-n="%d">'
            '<div class="mcol"><div class="mhead">%s</div>%s</div>'
            '<div class="mcol"><div class="mhead">%s</div>%s</div></div>'
            '<div class="mstat"><span>已配对 <b>0</b> / %d</span><i>点左边一项，再点右边对应项</i></div></div>'
            % (n, p.get("hl", "左侧"), left, p.get("hr", "右侧"), right, n))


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
                   '<div style="margin-top:12px;flex:1 1 auto;display:flex;min-height:0">%s</div>' % flow_html(p["flow"]) if p.get("flow") else ""))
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
    if t == "hot":
        return ('<section class="page"><div class="bar"><span class="mark"></span><h2>%s</h2>'
                '<span class="tag">%s</span></div>%s%s</section>'
                % (p["h"], p.get("tag", ""), hot_html(p),
                   '<div class="note" style="margin-top:14px">%s</div>' % p["note"] if p.get("note") else ""))
    if t == "match":
        return ('<section class="page"><div class="bar"><span class="mark"></span><h2>%s</h2>'
                '<span class="tag">%s</span></div>%s%s</section>'
                % (p["h"], p.get("tag", ""), match_html(p),
                   '<div class="note" style="margin-top:14px">%s</div>' % p["note"] if p.get("note") else ""))
    raise ValueError(t)


def render_lesson(L):
    pages = L["pages"]
    nav = ['<button data-i="0" aria-selected="true">导入</button>']
    names = list(L.get("nav", []))
    _ap,_an = anim_pages(CHAPTER_ANIMS.get(L["file"], []))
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
    apages, anames = anim_pages(CHAPTER_ANIMS.get(L["file"], []))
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


def render_lesson(L):
    pages = L["pages"]
    nav = ['<button data-i="0" aria-selected="true">章首页</button>']
    _names=list(L.get("nav", [])); _ap,_an=anim_pages(CHAPTER_ANIMS.get(L["file"],[]))
    _c=max(0,len(_names)-1); _names=_names[:_c]+_an+_names[_c:]
    for n in _names:
        nav.append("<button>%s</button>" % n)
    nav.append("<button>检测</button>")
    body = []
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
          <div class="goal"><b>本章要点</b><ul>%s</ul></div>
        </div>
        <div class="right"><img src="%s" alt="%s"><div class="cap">%s</div></div>
      </div>
    </section>''' % (L["chapter"], L["tagline"], L["title1"], L["title2"], L["lead"], nums, obj,
                     hero["src"], hero["cap"], hero["cap"]))
    rendered=[render_page(p,i) for i,p in enumerate(pages,1)]
    apages, anames = anim_pages(CHAPTER_ANIMS.get(L["file"], []))
    cut=max(0,len(rendered)-2)
    body.extend(rendered[:cut]+apages+rendered[cut:])
    L["_anames"]=anames; L["_acut"]=cut
    return '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s · 章课件（人教版七年级下册）</title>
<style>__CSS__</style>
</head>
<body>
<div id="app"><div class="stage">
  {CRUMB}
  <header class="nav">
    <div class="brand"><span class="seal">%s</span>
      <div><h1>%s %s</h1><span class="sub">人教版 · 七年级下册 · 章课件</span></div>
    </div>
    <nav class="tabs" id="tabs">%s</nav>
    <div class="pager"><span class="pn" id="pn">1 / %d</span>
      <button id="prev">‹</button><button id="next">›</button></div>
  </header>
  <main class="pages">%s</main>
</div></div>
<script>__JS__</script>
</body>
</html>''' % (L["chapter"], L["seal"], L["chapter"], L["full"], "".join(nav), len(body), "".join(body))


def main():
    out = BASE / "site"
    out.mkdir(exist_ok=True)
    import shutil
    if (BASE / "assets").exists():
        dst = out / "assets"
        if dst.exists():
            shutil.rmtree(dst)
        shutil.copytree(BASE / "assets", dst)
    for L in CHAPTERS:
        h = render_lesson(L).replace("__CSS__", CSS+EXTRA_CSS).replace("__JS__", JS).replace("{CRUMB}", CRUMB.format(cur=L["chapter"]))
        (out / (L["file"] + ".html")).write_text(h, encoding="utf-8")
        print("built", L["file"], len(L["pages"]) + 2, "页", round(len(h) / 1024), "KB")


if __name__ == "__main__":
    main()
