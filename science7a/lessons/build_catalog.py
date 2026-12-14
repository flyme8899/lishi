#!/usr/bin/env python3
"""把 课程总目录.src.html 的缩略图内嵌，生成自包含成品 课程总目录.html。

目录页原先用相对路径引用各课 img/ 缩略图，只发布 HTML 时图片全部 404；
成品必须走本脚本生成（缩略图最长边 640px），与其它页面一样单文件自包含。
"""
import os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
INLINE = os.path.join(HERE, '..', 'tools', 'inline.py')

if __name__ == '__main__':
    os.chdir(HERE)
    r = subprocess.run([sys.executable, INLINE, '课程总目录.src.html',
                        '-o', '课程总目录.html', '--max-dim', '640'])
    sys.exit(r.returncode)
