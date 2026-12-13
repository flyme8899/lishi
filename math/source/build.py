# -*- coding: utf-8 -*-
"""一键构建：33 个课时课件 + 站点三个页面。

用法：
    cd math/source && python3 build.py
产物：本目录生成 33 个 `·互动课件.html`；上一级 math/ 生成 index.html、hub.html、shelf.html。

依赖：本目录的 common.py / head_base.html / prefix.txt / core.py / gen.py、
各课时模块 s1..s5、L1..L8，以及 tools/inline.py（把草稿打包成单文件）。
封面图 img/hero.jpg 缺失时从 img/hero.jpg.b64 解码。
"""
import base64, importlib, os, subprocess, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(ROOT)
sys.path.insert(0, ROOT)


def ensure_cover():
    for name in ('hero.jpg', 'hero_s.jpg'):
        jpg = os.path.join(ROOT, 'img', name)
        if os.path.exists(jpg) and os.path.getsize(jpg) > 10000:
            continue
        b64 = jpg + '.b64'
        if os.path.exists(b64):
            data = base64.b64decode(''.join(open(b64, encoding='utf-8').read().split()))
            open(jpg, 'wb').write(data)
            print('cover: img/%s 已从 .b64 解码，%d 字节' % (name, len(data)))


def build_decks():
    import core, common
    import s1, s2, s2b, s3, s4, s5

    outs = []
    for M in (s2b, s3, s4, s5):
        for L in M.LESSONS:
            outs.append(core.build(L))
    for f in (s1.L11, s1.L12, s1.L13, s1.L14, s2.L21, s2.L22):
        outs.append(core.build(f()))
    for i in range(1, 9):
        M = importlib.import_module('L%d' % i)
        outs.append(common.build(M.LESSON))
    return outs


def build_site():
    outs = []
    for name in ('build_book.py', 'build_hub.py', 'build_shelf.py'):
        subprocess.run([sys.executable, os.path.join(ROOT, name)], cwd=SITE, check=True)
        outs.append(name)
    return outs


if __name__ == '__main__':
    ensure_cover()
    decks = build_decks()
    print('课时课件 %d 份：' % len(decks))
    for p in decks:
        print('  %s (%d KB)' % (os.path.basename(p), os.path.getsize(p) // 1024))
    site = build_site()
    print('站点页：%s' % '、'.join(site))
