#!/usr/bin/env python3
"""把 parts/ 拼成 page.html，再交给 interactive-teaching 的 inline.py 打包成单文件。"""
import glob, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = '/home/user/.doubao/agent_mode/workspace/.skills/interactive-teaching'
OUT = '3.2 太阳系的组成与结构.html'


def main():
    parts = sorted(glob.glob(os.path.join(HERE, 'parts', '*.html')))
    html = '\n'.join(open(p, encoding='utf-8').read() for p in parts)
    page = os.path.join(HERE, 'page.html')
    open(page, 'w', encoding='utf-8').write(html)
    os.chdir(HERE)
    r = subprocess.run([sys.executable, os.path.join(SKILL, 'scripts', 'inline.py'), 'page.html', '-o', OUT])
    return r.returncode


if __name__ == '__main__':
    sys.exit(main())
