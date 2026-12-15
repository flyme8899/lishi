import pathlib, json, subprocess, re, glob

base = pathlib.Path(__file__).parent
read = lambda n: (base / n).read_text(encoding="utf-8")

tpl = read("template.html")
css = read("styles.css")
figs = read("figs.js")
app = read("app.js")

# ===== 统一设计（全学科同令牌）：纸 #F6F1E7 / 卡 #FFFDF8 / 墨 #2B2620 / 圆角 18 /
# 影 0 10px 30px rgba(60,45,20,.10) / 衬线标题；地理 accent #2E7D5B。顶栏/面包屑 44px。 =====
SERIF = '"Noto Serif SC","Songti SC","Noto Serif CJK SC","Source Han Serif SC","STSong",serif'
SANS = '"Noto Sans SC","PingFang SC","Microsoft YaHei","Noto Sans CJK SC","Source Han Sans SC",sans-serif'
ACCENT = "#2E7D5B"
ACCENT_DARK = "#25684C"
ACCENT_SOFT = "#E4F0E9"
PAPER_TEXTURE = (
    'background-color:#F6F1E7;'
    'background-image:radial-gradient(rgba(60,45,20,.055) 1px,transparent 1.15px),'
    'linear-gradient(rgba(60,45,20,.022) 1px,transparent 1px),'
    'linear-gradient(90deg,rgba(60,45,20,.022) 1px,transparent 1px);'
    'background-size:22px 22px,44px 44px,44px 44px'
)
TOPBAR_CSS = (
    '.topbar{position:sticky;top:0;z-index:50;height:44px;background:rgba(246,241,231,.88);'
    'backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);border-bottom:1px solid #E3D9C8}'
    '.topbar-in{max-width:1180px;margin:0 auto;padding:0 26px;height:44px;display:flex;'
    'align-items:center;gap:18px}'
    '.brand{font-family:' + SERIF + ';font-size:15px;font-weight:700;letter-spacing:.06em;'
    'color:#2B2620;text-decoration:none;display:inline-flex;align-items:center;gap:8px;'
    'height:44px;white-space:nowrap;flex:none}'
    '.brand i{width:9px;height:9px;border-radius:50%;background:' + ACCENT + ';flex:none}'
    '.crumb{display:flex;align-items:center;gap:8px;font-size:13px;color:#6F6557;'
    'white-space:nowrap;min-width:0}'
    '.crumb a{color:#6F6557;text-decoration:none;display:inline-flex;align-items:center;height:44px}'
    '.crumb a:hover{color:' + ACCENT + '}'
    '.crumb .sep{color:#E3D9C8}.crumb .cur{color:' + ACCENT + ';font-weight:600;'
    'overflow:hidden;text-overflow:ellipsis}'
    ':focus-visible{outline:2px solid ' + ACCENT + ';outline-offset:2px}'
    '@media (max-width:768px){.topbar-in{padding:0 16px;gap:12px}'
    '.crumb{font-size:12.5px;gap:6px}}'
)

def topbar_html(current):
    return ('<header class="topbar"><div class="topbar-in">'
            '<a class="brand" href="../"><i></i>初中三年</a>'
            '<nav class="crumb" aria-label="面包屑"><a href="../">门户</a>'
            '<span class="sep">/</span><a href="index.html">地理</a>'
            '<span class="sep">/</span><span class="cur">' + current + '</span></nav>'
            '</div></header>')

# 章课件（decks 原成品）注入：只加 44px 面包屑顶栏 + 统一壳样式（令牌/胶囊按钮/页签/
# 卡片/滑杆），不改课件本体内容与 3D/交互代码。
# 桌面 .app 原为 height:100vh + body overflow:hidden，注入后改为 flex 收缩，避免底部裁切；
# 手机端原 .nav sticky top:0，下移 44px 给面包屑让位。
DECK_CSS = (
    '<style id="unified-crumb">'
    ':root{--bg:#F6F1E7;--surface:#FFFDF8;--ink:#2B2620;--ink2:#6F6557;--ink3:#8A7F6F;'
    '--line:#E3D9C8;--blue:' + ACCENT + ';--blue-soft:' + ACCENT_SOFT + '}'
    'body{display:flex;flex-direction:column;' + PAPER_TEXTURE + '}'
    'h1,h2,h3{font-family:' + SERIF + '}'
    # 44px 面包屑顶栏（高度不变，只换样式）
    '.u-crumb{flex:none;height:44px;display:flex;align-items:center;gap:16px;padding:0 20px;'
    'background:rgba(246,241,231,.9);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);'
    'border-bottom:1px solid #E3D9C8;font-size:13px;color:#6F6557;position:relative;z-index:70;'
    'white-space:nowrap;overflow:hidden}'
    '.u-crumb .u-brand{font-family:' + SERIF + ';font-size:15px;font-weight:700;letter-spacing:.06em;'
    'color:#2B2620;text-decoration:none;display:inline-flex;align-items:center;gap:7px;height:44px;flex:none}'
    '.u-crumb .u-brand i{width:8px;height:8px;border-radius:50%;background:' + ACCENT + ';flex:none}'
    '.u-crumb nav{display:flex;align-items:center;gap:8px;min-width:0}'
    '.u-crumb a{color:#6F6557;text-decoration:none;display:inline-flex;align-items:center;height:44px}'
    '.u-crumb a:hover{color:' + ACCENT + '}'
    '.u-crumb .u-sep{color:#E3D9C8}.u-crumb .u-cur{color:' + ACCENT + ';font-weight:600;'
    'overflow:hidden;text-overflow:ellipsis}'
    # 课时壳：原顶栏/页签/翻页
    '.app{height:auto;flex:1;min-height:0}'
    '.nav{background:rgba(255,253,248,.92);border-bottom:1px solid #E3D9C8}'
    '.brand .logo{border-radius:999px}'
    '.tabs button{border-radius:999px;padding:8px 14px}'
    '.tabs button:hover{background:' + ACCENT_SOFT + ';color:' + ACCENT_DARK + '}'
    '.tabs button[aria-selected="true"]{background:' + ACCENT + ';color:#FFFDF8;'
    'box-shadow:0 6px 16px rgba(46,125,91,.25)}'
    '.pager button{border:1px solid #E3D9C8;background:#FFFDF8;border-radius:999px}'
    '.pager button:hover{border-color:' + ACCENT + ';color:' + ACCENT + '}'
    # 按钮/选项：胶囊；primary（.on/选中）accent 填充，ghost 描边
    'button{border-radius:999px}'
    '.pill{border:1px solid #E3D9C8;background:#FFFDF8;color:#6F6557;border-radius:999px;padding:8px 15px}'
    '.pill:hover{border-color:' + ACCENT + ';color:' + ACCENT_DARK + '}'
    '.pill.on{background:' + ACCENT + ';border-color:' + ACCENT + ';color:#FFFDF8;'
    'box-shadow:0 6px 16px rgba(46,125,91,.25)}'
    '.seg button{border-radius:999px}'
    '.chips button{border-radius:999px}'
    # 卡片与标签
    '.card{background:#FFFDF8;border:1px solid #E3D9C8;border-radius:18px;'
    'box-shadow:0 10px 30px rgba(60,45,20,.10)}'
    '.quiz-wrap{background:#FFFDF8;border:1px solid #E3D9C8;border-radius:18px;'
    'box-shadow:0 10px 30px rgba(60,45,20,.10)}'
    '.tag{border-radius:999px;padding:3px 10px}'
    '.tag.blue{color:' + ACCENT_DARK + ';background:' + ACCENT_SOFT + '}'
    '.unit-chip{border-radius:999px}'
    '.ro{border-radius:14px}'
    # 滑杆与焦点
    'input[type=range]{accent-color:' + ACCENT + ' !important}'
    ':focus-visible{outline:2px solid ' + ACCENT + ';outline-offset:2px}'
    '.chips button:focus-visible{outline-color:#FFFDF8}'
    # 桌面 hover 抬升（触屏不触发）
    '@media (hover:hover) and (min-width:769px){'
    'button{transition:transform .15s,box-shadow .15s,border-color .15s,color .15s,background .15s}'
    'button:hover{transform:translateY(-1px)}'
    '.pill:hover,.pager button:hover{box-shadow:0 8px 18px rgba(60,45,20,.12)}}'
    '@media (prefers-reduced-motion:reduce){*{transition:none !important}}'
    '@media (max-width:768px){.u-crumb{position:sticky;top:0;padding:0 12px;gap:12px;font-size:12.5px}'
    '.app{min-height:0}.nav{top:44px}}'
    '</style>'
)

def deck_crumb_html(chapter):
    return ('<header class="u-crumb"><a class="u-brand" href="../"><i></i>初中三年</a>'
            '<nav aria-label="面包屑"><a href="../">门户</a><span class="u-sep">/</span>'
            '<a href="index.html">地理</a><span class="u-sep">/</span>'
            '<span class="u-cur">' + chapter + '</span></nav></header>')

CH_TITLES = {1: "第一章 地球", 2: "第二章 地图", 3: "第三章 陆地和海洋",
             4: "第四章 天气与气候", 5: "第五章 居民与聚落"}

# 取出 15 节数据
code = "global.window={};eval(require('fs').readFileSync('lessons.js','utf8'));process.stdout.write(JSON.stringify(window.LESSONS))"
res = subprocess.run(["node", "-e", code], cwd=str(base), capture_output=True, text=True)
if res.returncode != 0:
    raise SystemExit("lessons parse error: " + res.stderr)
lessons = json.loads(res.stdout)
print("lessons:", len(lessons))

outdir = base / "site"
outdir.mkdir(exist_ok=True)

files = []
for L in lessons:
    js = figs + "\n;\nwindow.LESSON=" + json.dumps(L, ensure_ascii=False) + ";\n" + app
    html = (tpl.replace("/*__TITLE__*/", L["title"] + " · 教学课件")
               .replace("/*__CSS__*/", css)
               .replace("/*__JS__*/", js))
    seq = len(files) + 1
    path = outdir / ("%02d.html" % seq)
    path.write_text(html, encoding="utf-8")
    files.append((L["id"], L["ch"], L["title"], path.name, round(len(html) / 1024)))

# 目录页：与学科首页同一版式（hero 带 + 章节卡 + 课时行），内容与原表格目录一致
GLOBE_SVG = ('<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#FFFDF8" '
             'stroke-width="1.6" aria-hidden="true"><circle cx="12" cy="12" r="9"/>'
             '<ellipse cx="12" cy="12" rx="9" ry="3.6"/><ellipse cx="12" cy="12" rx="3.6" ry="9"/></svg>')
idx = ['<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">',
       '<meta name="viewport" content="width=device-width,initial-scale=1">',
       '<title>地理 · 七年级上册 · 单课教学课件目录</title><style>',
       '*{box-sizing:border-box}',
       'body{margin:0;font-family:' + SANS + ';color:#2B2620;' + PAPER_TEXTURE + '}',
       'a{color:inherit;text-decoration:none}',
       'h1,h2,h3{font-family:' + SERIF + '}',
       TOPBAR_CSS,
       '.wrap{max-width:1180px;margin:0 auto;padding:0 24px 40px}',
       # hero 带
       '.hero{margin-top:22px;border-radius:18px;box-shadow:0 10px 30px rgba(60,45,20,.10);'
       'color:#FFFDF8;padding:34px 38px;overflow:hidden;'
       'background:radial-gradient(rgba(255,253,248,.14) 1px,transparent 1.15px),'
       'linear-gradient(135deg,#35936B 0%,' + ACCENT + ' 48%,#1E5B41 100%);'
       'background-size:22px 22px,100% 100%}',
       '.kicker{display:inline-flex;align-items:center;gap:8px;font-size:12px;letter-spacing:.14em;'
       'font-weight:600;color:#FFFDF8;border:1px solid rgba(255,253,248,.45);'
       'background:rgba(255,253,248,.12);border-radius:999px;padding:6px 14px 6px 10px;margin-bottom:16px}',
       'h1{font-size:46px;line-height:1.1;margin:0 0 10px;letter-spacing:.02em}',
       'h1 small{display:block;font-family:' + SANS + ';font-size:15px;font-weight:600;'
       'color:rgba(255,253,248,.85);letter-spacing:.08em;margin-top:10px}',
       '.lead{font-size:14.5px;line-height:1.9;color:rgba(255,253,248,.88);margin:0 0 20px;max-width:36em}',
       '.hero-actions{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:22px}',
       '.btn-primary{display:inline-flex;align-items:center;background:#FFFDF8;color:' + ACCENT_DARK + ';'
       'border:1px solid #FFFDF8;padding:11px 22px;border-radius:999px;font-size:14px;font-weight:600;'
       'transition:transform .15s,box-shadow .15s}',
       '.btn-ghost{display:inline-flex;align-items:center;background:transparent;color:#FFFDF8;'
       'border:1px solid rgba(255,253,248,.55);padding:11px 20px;border-radius:999px;font-size:14px;'
       'transition:transform .15s,box-shadow .15s,background .15s}',
       '.btn-ghost:hover{border-color:#FFFDF8;background:rgba(255,253,248,.12)}',
       '.hero-stats{display:flex;flex-wrap:wrap;gap:8px}',
       '.stat-chip{display:inline-flex;align-items:baseline;gap:6px;border-radius:999px;'
       'border:1px solid rgba(255,253,248,.4);background:rgba(255,253,248,.13);'
       'padding:6px 14px;font-size:12.5px;color:rgba(255,253,248,.92);white-space:nowrap}',
       '.stat-chip b{font-family:' + SERIF + ';font-size:17px;line-height:1;color:#FFFDF8}',
       # 章节卡 + 课时行
       '.ch-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:18px;margin-top:22px}',
       '.ch-card{background:#FFFDF8;border:1px solid #E3D9C8;border-radius:18px;'
       'padding:20px 22px 12px;box-shadow:0 10px 30px rgba(60,45,20,.10);'
       'transition:transform .18s,box-shadow .18s,border-color .18s}',
       '.ch-head{display:flex;align-items:center;gap:14px}',
       '.ch-no{font-family:' + SERIF + ';font-size:19px;font-weight:700;line-height:1;'
       'color:' + ACCENT_DARK + ';background:' + ACCENT_SOFT + ';border:1px solid #C4DCCF;'
       'width:46px;height:46px;border-radius:14px;display:grid;place-items:center;flex:none}',
       '.ch-head h2{font-size:19px;margin:0}',
       '.ch-count{margin-left:auto;flex:none;font-size:11.5px;font-weight:600;color:' + ACCENT_DARK + ';'
       'background:' + ACCENT_SOFT + ';border:1px solid #C4DCCF;border-radius:999px;padding:5px 12px}',
       '.lessons{list-style:none;margin:14px 0 0;padding:0;border-top:1px dashed #E3D9C8}',
       '.lessons a{display:flex;align-items:center;gap:10px;padding:10px 8px;margin:0 -8px;'
       'border-bottom:1px dashed #E3D9C8;border-radius:12px;font-size:14px;'
       'transition:background .15s,color .15s}',
       '.lessons li:last-child a{border-bottom:0}',
       '.lessons a:hover{background:' + ACCENT_SOFT + ';color:' + ACCENT_DARK + '}',
       '.lid{font-family:Georgia,serif;font-size:11.5px;font-weight:700;flex:none;'
       'color:' + ACCENT_DARK + ';background:' + ACCENT_SOFT + ';border:1px solid #C4DCCF;'
       'border-radius:999px;padding:3px 9px}',
       '.spec{margin-left:auto;flex:none;font-size:11px;color:#6F6557;border:1px solid #E3D9C8;'
       'border-radius:999px;padding:3px 10px;white-space:nowrap}',
       '.ar{flex:none;color:#6F6557;font-size:17px;line-height:1;transition:transform .15s,color .15s}',
       '.lessons a:hover .ar{color:' + ACCENT + ';transform:translateX(2px)}',
       '.note{color:#6F6557;font-size:12.5px;line-height:1.8;margin:20px 0 0}',
       '@media (hover:hover) and (min-width:769px){'
       '.btn-primary:hover,.btn-ghost:hover{transform:translateY(-2px);'
       'box-shadow:0 10px 22px rgba(60,45,20,.16)}'
       '.ch-card:hover{transform:translateY(-3px);border-color:' + ACCENT + ';'
       'box-shadow:0 16px 36px rgba(60,45,20,.14)}}',
       '@media (prefers-reduced-motion:reduce){*{transition:none !important}}',
       # mobile-768: 单列、触控 ≥44px、无横向溢出
       '@media (max-width:768px){html,body{overflow-x:clip;-webkit-text-size-adjust:100%}'
       '.wrap{padding:0 16px 28px}'
       '.hero{margin-top:14px;padding:26px 20px}h1{font-size:34px}'
       '.lead{font-size:14.5px}'
       '.btn-primary,.btn-ghost{min-height:48px;padding:12px 20px;font-size:15px}'
       '.stat-chip{min-height:36px;padding:7px 14px;font-size:13px}'
       '.ch-grid{grid-template-columns:1fr}'
       '.ch-card{padding:18px 18px 10px}'
       '.lessons a{min-height:48px;padding:12px 8px;font-size:15px}}',
       '</style></head><body>',
       topbar_html("表格目录"),
       '<div class="wrap">',
       '<section class="hero">',
       '<div class="kicker">' + GLOBE_SVG + '人教版 · 课时课件</div>',
       '<h1>地理<small>七年级上册 · 单课教学课件目录</small></h1>',
       '<p class="lead">每节一个独立课件，六页结构：导入 · 新知 · 读图 · 活动 · 小结 · 检测。</p>',
       '<div class="hero-actions"><a class="btn-primary" href="index.html#/qishang">进入五章目录 →</a>'
       '<a class="btn-ghost" href="index.html">学科首页</a></div>',
       '<div class="hero-stats"><span class="stat-chip"><b>5</b>章</span>'
       '<span class="stat-chip"><b>' + str(len(lessons)) + '</b>节课时</span>'
       '<span class="stat-chip"><b>6</b>页 / 课</span></div>',
       '</section>',
       '<div class="ch-grid">']

# 按章分组（保持 lessons 原序）
chapters = []
for f in files:
    if not chapters or chapters[-1][0] != f[1]:
        chapters.append((f[1], []))
    chapters[-1][1].append(f)
for ci, (ch_title, rows) in enumerate(chapters, 1):
    idx.append('<article class="ch-card"><div class="ch-head">'
               '<div class="ch-no">%02d</div><h2>%s</h2>'
               '<span class="ch-count">%d 节</span></div>'
               '<ul class="lessons">' % (ci, ch_title, len(rows)))
    for lid, ch, title, fname, kb in rows:
        idx.append('<li><a href="%s"><span class="lid">%s</span><span>%s</span>'
                   '<span class="spec">六页 · %d KB</span>'
                   '<span class="ar" aria-hidden="true">›</span></a></li>'
                   % (fname, lid, title, kb))
    idx.append('</ul></article>')
idx.append('</div>')
idx.append('<p class="note">说明：每节为独立单文件网页，可直接投屏；顶部标签可跳转任意页，检测页点击选项即判分并给出解析。</p>')
idx.append('</div></body></html>')
idxpath = outdir / "catalog.html"
idxpath.write_text("\n".join(idx), encoding="utf-8")

# ===== 五章六页课件（原成品）挂入站点 =====
import shutil
chsrc = glob.glob(str(base.parent / "地理第*课件" / "*六页课件.html"))
if not chsrc:  # 在仓库里：五章源课件放在 source/decks/
    chsrc = glob.glob(str(base / "decks" / "*.html"))
CN = {"一": 1, "二": 2, "三": 3, "四": 4, "五": 5}
CHMAP = {}
for f in chsrc:
    m = re.search(r"第(.)章", f)
    if m and m.group(1) in CN:
        CHMAP[CN[m.group(1)]] = f
chsrc = [CHMAP[i] for i in range(1, 6)]

for i, f in enumerate(chsrc, 1):
    html = pathlib.Path(f).read_text(encoding="utf-8")
    if "</head>" not in html or "<body>" not in html or 'id="unified-crumb"' in html:
        raise SystemExit("deck inject point missing/already injected: " + f)
    html = html.replace("</head>", DECK_CSS + "\n</head>", 1)
    html = html.replace("<body>", "<body>\n" + deck_crumb_html(CH_TITLES[i]), 1)
    (outdir / ("ch%d.html" % i)).write_text(html, encoding="utf-8")
    print("  ch%d <- %s (%d KB, +统一顶栏)" % (i, f.split("/")[-1], len(html.encode("utf-8"))//1024))

# 章课件本地资源（原 media.doubao.com 热链已入库压缩，离线可用）
deck_assets = base / "decks" / "assets"
if deck_assets.is_dir():
    shutil.copytree(deck_assets, outdir / "assets", dirs_exist_ok=True)
    print("  assets <-", len(list(deck_assets.iterdir())), "files")

(outdir / "index.html").write_text((base / "portal.html").read_text(encoding="utf-8"), encoding="utf-8")
print("built:", len(files), "lessons +", len(chsrc), "chapter decks + portal")
for f in files:
    print(" -", f[3], f[4], "KB")
