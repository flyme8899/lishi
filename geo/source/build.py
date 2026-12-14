import pathlib, json, subprocess, re, glob

base = pathlib.Path(__file__).parent
read = lambda n: (base / n).read_text(encoding="utf-8")

tpl = read("template.html")
css = read("styles.css")
figs = read("figs.js")
app = read("app.js")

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
       '<title>七年级上册 · 单课教学课件目录</title><style>',
       'body{margin:0;font-family:"PingFang SC","Microsoft YaHei",sans-serif;background:linear-gradient(180deg,#F2F8FB,#FBFDFE);color:#22343E}',
       '.wrap{max-width:1120px;margin:0 auto;padding:26px 26px 40px}',
       'h1{font-size:24px;margin:0 0 6px}p.sub{color:#6A808C;font-size:13px;margin:0 0 18px}',
       'table{width:100%;border-collapse:collapse;background:#fff;border:1px solid #E3EDF3;border-radius:12px;overflow:hidden}',
       'th,td{padding:10px 12px;font-size:13px;border-bottom:1px solid #EEF4F7;text-align:left}',
       'th{background:#F3F9FC;color:#1F6E96;font-weight:700;font-size:12.5px}',
       'td a{color:#1F6E96;text-decoration:none;font-weight:600}',
       'td a:hover{text-decoration:underline}',
       '.chip{display:inline-block;font-size:11px;padding:2px 8px;border-radius:6px;background:#EAF4FA;color:#1F6E96;margin-right:6px}',
       # mobile-768: 手机适配（桌面不变）
       '@media (max-width:768px){html,body{overflow-x:clip;-webkit-text-size-adjust:100%}'
       '.wrap{padding:18px 14px 28px}h1{font-size:20px;line-height:1.4}p.sub{font-size:13.5px;line-height:1.7}'
       'table{display:block;overflow-x:auto;max-width:100%}th,td{padding:10px;font-size:13.5px;white-space:nowrap}'
       'td a{display:inline-flex;align-items:center;min-height:44px;font-size:14px}}',
       '</style></head><body><div class="wrap">',
       '<h1>七年级上册 · 单课教学课件</h1>',
       '<p class="sub">每节一个独立课件，六页结构：导入 · 新知 · 读图 · 活动 · 小结 · 检测。共 ' + str(len(lessons)) + ' 节。</p>',
       '<table><thead><tr><th style="width:16%">章节</th><th style="width:40%">课题</th><th style="width:22%">课件</th><th>规格</th></tr></thead><tbody>']

for lid, ch, title, fname, kb in files:
    link = '<a href="%s">打开课件 →</a>' % fname
    idx.append("<tr><td><span class='chip'>%s</span></td><td><b>%s</b></td><td>%s</td><td>六页 · %d KB</td></tr>" % (lid, title, link, kb))
idx.append('</tbody></table>')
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
    shutil.copyfile(f, outdir / ("ch%d.html" % i))
    print("  ch%d <- %s (%d KB)" % (i, f.split("/")[-1], __import__("os").path.getsize(f)//1024))

# 章课件本地资源（原 media.doubao.com 热链已入库压缩，离线可用）
deck_assets = base / "decks" / "assets"
if deck_assets.is_dir():
    shutil.copytree(deck_assets, outdir / "assets", dirs_exist_ok=True)
    print("  assets <-", len(list(deck_assets.iterdir())), "files")

(outdir / "index.html").write_text((base / "portal.html").read_text(encoding="utf-8"), encoding="utf-8")
print("built:", len(files), "lessons +", len(chsrc), "chapter decks + portal")
for f in files:
    print(" -", f[3], f[4], "KB")
