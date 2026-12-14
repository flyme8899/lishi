#!/usr/bin/env python3
"""把 parts/ 下的片段拼成 page.html，再用 science7a/tools/inline.py 打包成单文件。"""
import glob, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = '第五章 走进技术与工程的世界.html'

def find_inline():
    d = HERE
    while True:
        cand = os.path.join(d, 'tools', 'inline.py')
        if os.path.isfile(cand):
            return cand
        parent = os.path.dirname(d)
        if parent == d:
            raise SystemExit('找不到 tools/inline.py')
        d = parent

def main():
    parts = sorted(glob.glob(os.path.join(HERE, 'parts', '*.html')))
    html = '\n'.join(open(p, encoding='utf-8').read() for p in parts)
    page = os.path.join(HERE, 'page.html')
    open(page, 'w', encoding='utf-8').write(html)
    os.chdir(HERE)
    r = subprocess.run([sys.executable, find_inline(), 'page.html', '-o', OUT])
    return r.returncode

if __name__ == '__main__':
    sys.exit(main())
