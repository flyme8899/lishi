import io
def R(p): return io.open(p,encoding="utf-8").read()
head = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>第二单元 夏商周时期 · 互动课件</title>
"""
parts = ["_css.txt","_extra.css"]
css = '<style>\n' + "\n".join(R(p).replace("<style>","").replace("</style>","") for p in parts) + '\n</style>\n'
body = R("_body.html")
infra = R("_infra2.html")
js = "\n".join(R(p) for p in ["_dem.js","_photos.js","_js1.js","_fgimg.js","_js3.js","_js2.js","_js4.js","_h4img.js","_bjimg.js","_dujimg.js","_js3d.js","_js9.js","_stub.js"] if __import__("os").path.exists(p))
tail = "\n</script>\n</body>\n</html>\n"
out = head + css + "</head>\n<body>\n" + body + "\n" + infra + "\n" + js + tail
io.open("page.html","w",encoding="utf-8").write(out)
print("page.html", len(out))
