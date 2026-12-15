#!/usr/bin/env python3
"""把 page.html 里的 @image:相对路径 占位符替换为压缩后的 data URI，输出单文件 HTML。

用法: python3 inline.py page.html -o 输出.html [--max-dim 640]
另把相对路径的 <img src="...jpg/png"> 一并内嵌（目录页缩略图走这条，
否则只发布 HTML 时图片 404）。
图片处理: 最长边压到 1600px（--max-dim 可调），转 JPEG quality=82；原图已是 JPEG 且不超尺寸、
重压缩后不更小时保留原字节。无 Pillow 时退回原字节内嵌（体积变大但可构建）。
"""
import argparse, base64, io, os, re, sys

# 统一重设计：给课件页（引用 base.css 者）注入站点面包屑 门户→科学→本章。
# 目录页不引用 base.css，不注入。章节由 <title> 推导，链接按页面深度相对计算。
_CH = {'一':1,'二':2,'三':3,'四':4,'五':5}
def breadcrumb(html, page_path):
    if '@inline base.css' not in html or 'uni-crumb' in html:
        return html
    m = re.search(r'<title>([^<]*)</title>', html)
    title = m.group(1) if m else ''
    n = None
    m2 = re.match(r'\s*(\d)\.', title)
    m3 = re.match(r'\s*第([一二三四五])章', title)
    if m2: n = int(m2.group(1))
    elif m3: n = _CH[m3.group(1)]
    sci = os.path.dirname(TOOLS)  # science7a/
    rel = os.path.relpath(os.path.dirname(os.path.abspath(page_path)), sci)
    depth = 0 if rel == '.' else len(rel.split(os.sep))
    portal = '../' * (depth + 1)
    home = '../' * depth + 'lessons/课程总目录.html'
    chap = ('<i>/</i><a class="uni-cur" href="%s#/qishang/unit-%d">第%d章</a>' % (home, n, n)) if n else ''
    nav = ('<nav class="uni-crumb" aria-label="面包屑">'
           '<a class="uni-brand" href="%s">初中三年</a><i>/</i>'
           '<a href="%s">门户</a><i>/</i><a href="%s">科学</a>%s</nav>' % (portal, portal, home, chap))
    return re.sub(r'(<body[^>]*>)', r'\1' + nav, html, count=1)


MAX_DIM = 1600
QUALITY = 82
PAT = re.compile(r'@image:([^\s"\'\)]+)')
SRC_PAT = re.compile(r'(<img[^>]+src=")([^"]+\.(?:jpg|jpeg|png|webp))(")', re.I)
INLINE_PAT = re.compile(r'/\*@inline ([^*]+)\*/')
TOOLS = os.path.dirname(os.path.abspath(__file__))


def compress(raw):
    try:
        from PIL import Image
    except ImportError:
        return raw, None
    try:
        im = Image.open(io.BytesIO(raw))
        fmt = im.format
        if max(im.size) <= MAX_DIM and fmt == 'JPEG':
            buf = io.BytesIO()
            im.convert('RGB').save(buf, 'JPEG', quality=QUALITY, optimize=True)
            out = buf.getvalue()
            return (out, 'jpeg') if len(out) < len(raw) else (raw, 'jpeg')
        im = im.convert('RGB')
        im.thumbnail((MAX_DIM, MAX_DIM), Image.LANCZOS)
        buf = io.BytesIO()
        im.save(buf, 'JPEG', quality=QUALITY, optimize=True)
        return buf.getvalue(), 'jpeg'
    except Exception:
        return raw, None


def mime_for(path, forced):
    if forced:
        return 'image/' + forced
    ext = os.path.splitext(path)[1].lower()
    return {'.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.png': 'image/png',
            '.gif': 'image/gif', '.webp': 'image/webp', '.svg': 'image/svg+xml'}.get(ext, 'application/octet-stream')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('page')
    ap.add_argument('-o', '--out', required=True)
    ap.add_argument('--max-dim', type=int, default=MAX_DIM)
    args = ap.parse_args()
    globals()['MAX_DIM'] = args.max_dim
    base = os.path.dirname(os.path.abspath(args.page))
    html = breadcrumb(open(args.page, encoding='utf-8').read(), args.page)
    cache = {}
    missing = []

    def repl(m):
        rel = m.group(1)
        if rel not in cache:
            path = os.path.join(base, rel)
            if not os.path.isfile(path):
                missing.append(rel)
                cache[rel] = m.group(0)
            else:
                raw = open(path, 'rb').read()
                data, forced = compress(raw)
                cache[rel] = 'data:%s;base64,%s' % (mime_for(rel, forced), base64.b64encode(data).decode())
        return cache[rel]

    html = PAT.sub(repl, html)

    def src_repl(m):
        rel = m.group(2)
        if rel.startswith(('data:', 'http:', 'https:', '//', '#', '@')):
            return m.group(0)
        if rel not in cache:
            path = os.path.join(base, rel)
            if not os.path.isfile(path):
                missing.append(rel)
                return m.group(0)
            raw = open(path, 'rb').read()
            data, forced = compress(raw)
            cache[rel] = 'data:%s;base64,%s' % (mime_for(rel, forced), base64.b64encode(data).decode())
        return m.group(1) + cache[rel] + m.group(3)

    html = SRC_PAT.sub(src_repl, html)
    # /*@inline base.css*/ / /*@inline vendor/three.min.js*/ : 从 tools/ 注入
    def inline_repl(m):
        rel = m.group(1).strip()
        path = os.path.join(TOOLS, rel)
        if not os.path.isfile(path):
            missing.append('@inline ' + rel)
            return m.group(0)
        return open(path, encoding='utf-8').read()
    html = INLINE_PAT.sub(inline_repl, html)
    if missing:
        print('缺失图片:', sorted(set(missing)), file=sys.stderr)
        return 1
    with open(args.out, 'w', encoding='utf-8') as f:
        f.write(html)
    print('%s -> %s (%.1f KB, 内嵌图片 %d 张)' % (args.page, args.out, os.path.getsize(args.out) / 1024, len(cache)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
