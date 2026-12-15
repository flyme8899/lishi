import pathlib, json, subprocess, re, glob

base = pathlib.Path(__file__).parent
read = lambda n: (base / n).read_text(encoding="utf-8")

tpl = read("template.html")
css = read("styles.css")
figs = read("figs.js")
app = read("app.js")

# ===== 统一风格：纸感底 + 地理 accent；顶栏「初中三年」→../，面包屑 门户/地理/章节 =====
SERIF = '"Noto Serif CJK SC","Source Han Serif SC","Songti SC","STSong","SimSun",serif'
SANS = '"Noto Sans CJK SC","Source Han Sans SC","PingFang SC","Microsoft YaHei",sans-serif'
TOPBAR_CSS = (
    '.topbar{position:sticky;top:0;z-index:50;background:rgba(246,241,231,.86);'
    'backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);border-bottom:1px solid #E3D9C8}'
    '.topbar-in{max-width:1180px;margin:0 auto;padding:0 26px;min-height:52px;display:flex;'
    'align-items:center;gap:18px}'
    '.brand{font-family:' + SERIF + ';font-size:16px;font-weight:700;letter-spacing:.06em;'
    'color:#23201B;text-decoration:none;display:inline-flex;align-items:center;gap:8px;white-space:nowrap}'
    '.brand i{width:9px;height:9px;border-radius:50%;background:#2E7D6B;flex:none}'
    '.crumb{display:flex;align-items:center;gap:8px;font-size:13px;color:#6B6257;white-space:nowrap}'
    '.crumb a{color:#6B6257;text-decoration:none}.crumb a:hover{color:#2E7D6B}'
    '.crumb .sep{color:#E3D9C8}.crumb .cur{color:#2E7D6B;font-weight:600}'
    '@media (max-width:768px){.topbar-in{padding:0 16px;gap:12px}'
    '.brand,.crumb a{display:inline-flex;align-items:center;min-height:44px}'
    '.crumb{font-size:12.5px;gap:6px}}'
)

def topbar_html(current):
    return ('<header class="topbar"><div class="topbar-in">'
            '<a class="brand" href="../"><i></i>初中三年</a>'
            '<nav class="crumb" aria-label="面包屑"><a href="../">门户</a>'
            '<span class="sep">/</span><a href="index.html">地理</a>'
            '<span class="sep">/</span><span class="cur">' + current + '</span></nav>'
            '</div></header>')

# 章课件（decks 原成品）注入：只加顶栏 + 统一令牌覆盖，不改课件本体/3D 代码。
# 桌面 .app 原为 height:100vh + body overflow:hidden，注入后改为 flex 收缩，避免底部裁切；
# 手机端原 .nav sticky top:0，下移 44px 给面包屑让位。
DECK_CSS = (
    '<style id="unified-crumb">'
    ':root{--bg:#F6F1E7;--surface:#FFFDF8;--ink:#23201B;--ink2:#6B6257;--line:#E3D9C8;'
    '--blue:#2E7D6B;--blue-soft:#E6F0EB}'
    'body{display:flex;flex-direction:column}'
    'h1,h2,h3{font-family:' + SERIF + '}'
    '.u-crumb{flex:none;height:38px;display:flex;align-items:center;gap:16px;padding:0 20px;'
    'background:rgba(246,241,231,.9);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);'
    'border-bottom:1px solid #E3D9C8;font-size:13px;color:#6B6257;position:relative;z-index:70;'
    'white-space:nowrap;overflow:hidden}'
    '.u-crumb .u-brand{font-family:' + SERIF + ';font-size:15px;font-weight:700;letter-spacing:.06em;'
    'color:#23201B;text-decoration:none;display:inline-flex;align-items:center;gap:7px}'
    '.u-crumb .u-brand i{width:8px;height:8px;border-radius:50%;background:#2E7D6B;flex:none}'
    '.u-crumb nav{display:flex;align-items:center;gap:8px}'
    '.u-crumb a{color:#6B6257;text-decoration:none}.u-crumb a:hover{color:#2E7D6B}'
    '.u-crumb .u-sep{color:#E3D9C8}.u-crumb .u-cur{color:#2E7D6B;font-weight:600}'
    '.app{height:auto;flex:1;min-height:0}'
    '@media (max-width:768px){.u-crumb{position:sticky;top:0;height:auto;min-height:44px;'
    'padding:0 12px;gap:12px;font-size:12.5px}'
    '.u-crumb a{display:inline-flex;align-items:center;min-height:44px}'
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

# 目录页
idx = ['<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">',
       '<meta name="viewport" content="width=device-width,initial-scale=1">',
       '<title>地理 · 七年级上册 · 单课教学课件目录</title><style>',
       'body{margin:0;font-family:' + SANS + ';background:#F6F1E7;color:#23201B}',
       TOPBAR_CSS,
       '.wrap{max-width:1120px;margin:0 auto;padding:28px 26px 40px}',
       '.kicker{font-size:12px;letter-spacing:.18em;color:#2E7D6B;font-weight:600;margin-bottom:8px}',
       'h1{font-family:' + SERIF + ';font-size:28px;margin:0 0 6px}'
       'p.sub{color:#6B6257;font-size:13px;margin:0 0 18px;line-height:1.7}',
       '.table-card{background:#FFFDF8;border:1px solid #E3D9C8;border-radius:16px;overflow:hidden;'
       'box-shadow:0 6px 22px rgba(60,50,30,.06)}',
       'table{width:100%;border-collapse:collapse}',
       'th,td{padding:11px 14px;font-size:13px;border-bottom:1px solid #EFE7D6;text-align:left}',
       'tbody tr:last-child td{border-bottom:0}',
       'tbody tr:hover{background:#F6F1E7}',
       'th{background:#E6F0EB;color:#2E7D6B;font-weight:700;font-size:12.5px}',
       'td a{color:#2E7D6B;text-decoration:none;font-weight:600}',
       'td a:hover{text-decoration:underline}',
       '.chip{display:inline-block;font-size:11px;padding:2px 8px;border-radius:6px;'
       'background:#E6F0EB;color:#2E7D6B;margin-right:6px}',
       # mobile-768: 手机适配——单列可横滚表格、触控 ≥44px
       '@media (max-width:768px){html,body{overflow-x:clip;-webkit-text-size-adjust:100%}'
       '.wrap{padding:20px 14px 28px}h1{font-size:22px;line-height:1.4}p.sub{font-size:13.5px}'
       'table{display:block;overflow-x:auto;max-width:100%}th,td{padding:10px;font-size:13.5px;white-space:nowrap}'
       'td a{display:inline-flex;align-items:center;min-height:44px;font-size:14px}}',
       '</style></head><body>',
       topbar_html("表格目录"),
       '<div class="wrap">',
       '<div class="kicker">地理 · 七年级上册</div>',
       '<h1>单课教学课件目录</h1>',
       '<p class="sub">每节一个独立课件，六页结构：导入 · 新知 · 读图 · 活动 · 小结 · 检测。共 ' + str(len(lessons)) + ' 节。</p>',
       '<div class="table-card"><table><thead><tr><th style="width:16%">章节</th><th style="width:40%">课题</th><th style="width:22%">课件</th><th>规格</th></tr></thead><tbody>']

for lid, ch, title, fname, kb in files:
    link = '<a href="%s">打开课件 →</a>' % fname
    idx.append("<tr><td><span class='chip'>%s</span></td><td><b>%s</b></td><td>%s</td><td>六页 · %d KB</td></tr>" % (lid, title, link, kb))
idx.append('</tbody></table></div>')
idx.append('<p class="sub" style="margin-top:16px">说明：每节为独立单文件网页，可直接投屏；顶部标签可跳转任意页，检测页点击选项即判分并给出解析。</p>')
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
