# -*- coding: utf-8 -*-
"""把 chN.py 的 HTML / CSS / JS 与 base.css、core.js 拼成单文件离线互动课件。
用法：python3 build.py 1 2 3 ...（不带参数则构建全部）
"""
import base64, importlib, io, os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)


def img_uri(path, max_w=1400, limit=280 * 1024):
    # 仓库内图片以 .b64 文本存放（已按 1400px / q82 预压缩），直接解码嵌入，不再二次压缩
    b64 = path + '.b64'
    if not os.path.isfile(path) and os.path.isfile(b64):
        raw = base64.b64decode(open(b64).read())
        return 'data:image/jpeg;base64,' + base64.b64encode(raw).decode()
    raw = open(path, 'rb').read()
    if len(raw) > limit:
        try:
            from PIL import Image
            im = Image.open(io.BytesIO(raw)).convert('RGB')
            if im.width > max_w:
                im = im.resize((max_w, int(im.height * max_w / im.width)), Image.LANCZOS)
            buf = io.BytesIO()
            im.save(buf, 'JPEG', quality=82, optimize=True)
            raw = buf.getvalue()
        except Exception as e:  # noqa
            print('  ! compress failed', e)
    return 'data:image/jpeg;base64,' + base64.b64encode(raw).decode()


def build(n):
    mod = importlib.import_module('ch%d' % n)
    importlib.reload(mod)
    css = open(os.path.join(ROOT, 'base.css'), encoding='utf-8').read() + '\n' + getattr(mod, 'CSS', '')
    core = open(os.path.join(ROOT, 'core.js'), encoding='utf-8').read()
    body = mod.HTML
    js = core + '\n' + mod.JS + '\nstartApp();\n'
    html = ('<!DOCTYPE html>\n<html lang="zh-CN">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=1920">\n'
            '<title>%s</title>\n<style>\n%s\n</style>\n</head>\n<body>\n'
            '<div id="viewport">\n<div id="canvas">\n%s\n</div>\n</div>\n'
            '<script>\n%s\n</script>\n</body>\n</html>\n') % (mod.TITLE, css, body, js)
    for m in sorted(set(re.findall(r'@image:([^"\'\s)>]+)', html))):
        p = os.path.join(ROOT, m)
        if not os.path.isfile(p) and not os.path.isfile(p + '.b64'):
            print('  ! missing image', m); continue
        html = html.replace('@image:' + m, img_uri(p))
    out = os.path.join(ROOT, mod.OUT)
    open(out, 'w', encoding='utf-8').write(html)
    left = re.findall(r'@image:[^"\'\s)>]+', html)
    print('built', mod.OUT, round(len(html.encode('utf-8')) / 1024), 'KB', ('LEFT:%s' % left) if left else '')


if __name__ == '__main__':
    nums = [int(x) for x in sys.argv[1:]] or [1, 2, 3, 4, 5, 6]
    for n in nums:
        build(n)