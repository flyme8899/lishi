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
    names = L.get("nav", [])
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
    for i, p in enumerate(pages, 1):
        body.append(render_page(p, i))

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
        h = render_lesson(L).replace("/*__CSS__*/", CSS).replace("/*__JS__*/", JS)
        (out / (L["file"] + ".html")).write_text(h, encoding="utf-8")
        print("built", L["file"], round(len(h) / 1024), "KB")
    # 门户页
    (out / "index.html").write_text(portal(), encoding="utf-8")
    print("built index.html")


def portal():
    import shutil
    if (BASE / "assets").exists():
        dst = BASE / "site" / "assets"
        if dst.exists():
            shutil.rmtree(dst)
        shutil.copytree(BASE / "assets", dst)
    # 章节总结页（复用已发布章节课件，图片为托管 URL，可直接并入本站）
    src = BASE.parent / "地理七下课件" / "site"
    for n in ["07.html", "08.html", "09.html", "10.html", "11.html"]:
        f = src / n
        if f.exists():
            shutil.copyfile(f, BASE / "site" / n)
    # 按章分组
    order, groups = [], {}
    for L in LESSONS:
        if L["chapter"] not in groups:
            groups[L["chapter"]] = {"desc": L["chapdesc"], "items": []}
            order.append(L["chapter"])
        groups[L["chapter"]]["items"].append(L)
    rows = []
    for ch in order:
        g = groups[ch]
        cards = "".join(
            '<a class="ch" href="%s.html"><span class="no">%s</span><h3>%s</h3>'
            '<p>%s</p><span class="go">进入课件<span>→</span></span></a>'
            % (L["file"], L["section"], L["portal_title"], L["portal_desc"]) for L in g["items"])
        num = {"第七章": "07", "第八章": "08", "第九章": "09", "第十章": "10", "第十一章": "11"}[ch]
        short = {"第七章": "我们生活的大洲", "第八章": "邻近的地区和国家", "第九章": "其他地区和国家",
                 "第十章": "西半球的国家", "第十一章": "极地地区"}
        rows.append('<div class="row"><div class="lab"><b>%s</b><i>%s</i>'
                    '<a class="sum" href="%s.html">%s总结 →</a></div>%s</div>'
                    % (ch, short.get(ch, g["desc"]), num, ch, cards))
    return """<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>地理 七年级下册 · 单课课件（人教版 2025春）</title>
<style>%s</style>
<style>
.portal{padding:26px 42px 22px;display:flex;flex-direction:column;height:100%%}
.portal .hd{display:flex;align-items:flex-end;justify-content:space-between;border-bottom:1px solid var(--line);padding-bottom:13px;flex:0 0 auto}
.portal h1{font-family:"Noto Serif SC",serif;font-size:33px;margin:0;letter-spacing:1px}
.portal h1 em{font-style:normal;color:var(--accent)}
.portal .meta{font-size:13px;color:var(--dim);letter-spacing:.6px;line-height:1.7;text-align:right}
.rows{flex:1 1 auto;min-height:0;display:flex;flex-direction:column;gap:10px;margin-top:14px}
.row{flex:1 1 0;min-height:0;display:grid;grid-template-columns:142px repeat(5,1fr);gap:12px}
.lab{display:flex;flex-direction:column;justify-content:center;padding-left:14px;border-left:3px solid var(--accent)}
.lab b{font-family:"Noto Serif SC",serif;font-size:18px;color:var(--accent);letter-spacing:1px}
.lab i{font-style:normal;font-size:11.5px;color:var(--dim);line-height:1.55;margin-top:4px}
.lab a.sum{margin-top:9px;align-self:flex-start;font-size:11.5px;color:var(--accent);text-decoration:none;
  border:1px solid rgba(47,93,124,.4);border-radius:999px;padding:3px 9px;transition:.16s}
.lab a.sum:hover{background:var(--accent);color:#fff}
.ch{background:#fff;border:1px solid var(--line);border-radius:14px;padding:12px 15px;display:flex;flex-direction:column;
    box-shadow:0 5px 16px rgba(45,38,25,.06);text-decoration:none;color:inherit;transition:.18s;min-height:0;overflow:hidden}
.ch:hover{transform:translateY(-3px);border-color:var(--accent);box-shadow:0 12px 26px rgba(47,93,124,.16)}
.ch .no{font-size:11.5px;color:var(--accent);letter-spacing:1.8px}
.ch h3{font-family:"Noto Serif SC",serif;font-size:17px;margin:4px 0 6px;line-height:1.25}
.ch p{font-size:12.2px;line-height:1.62;color:#4B4438;margin:0 0 7px;flex:1;overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
.ch .go{font-size:11.5px;color:var(--accent);border-top:1px dashed var(--line);padding-top:6px;display:flex;justify-content:space-between}
</style></head>
<body><div id="app"><div class="stage"><div class="portal">
  <div class="hd"><div><h1>地理 · 七年级下册 <em>单课课件</em></h1>
    <div class="meta" style="text-align:left;margin-top:7px">人教版（2025 春） · 5 章 15 个课件（13 节 + 2 个跨学科主题） · 每节 7—8 页</div></div>
    <div class="meta">左侧「章总结」为整章梳理 · 页内用 ← → 或顶部标签翻页</div></div>
  <div class="rows">%s</div>
</div></div></div>
<script>
(function(){var st=document.querySelector('.stage');
function fit(){var s=Math.min(innerWidth/1600,innerHeight/900);
st.style.transform='translate('+(innerWidth-1600*s)/2+'px,'+(innerHeight-900*s)/2+'px) scale('+s+')';}
addEventListener('resize',fit);fit();})();
</script>
</body></html>""" % (CSS, "".join(rows))


if __name__ == "__main__":
    main()
