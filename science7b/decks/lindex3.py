# -*- coding: utf-8 -*-
"""把七年级下册单课时首页合并进七上站点，产出项目根目录的《科学小册 课程总目录》。"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from lindex2 import EXTRA, ROOT, SCRIPT, SITE7A, page_body

OUT = os.path.join(ROOT, '科学小册 课程总目录.html')
PREFIX = '单课时课件 七年级下册/'

base = open(SITE7A).read()

# 1) 追加七下样式
base = base.replace('</style>', EXTRA + '\n</style>', 1)

# 2) 总目录数字与文案
base = base.replace('<div><b>1</b><span>册已上线</span></div>', '<div><b>2</b><span>册已上线</span></div>')
base = base.replace('<div><b>17</b><span>课时</span></div>', '<div><b>35</b><span>课时</span></div>')
base = base.replace('七上已上线；七下、八上、八下的位置已经留好，暂不放入内容。',
                    '七上、七下均已上线；八上、八下保留入口。')
base = base.replace('<div class="portal-eyebrow">浙教版 · 2024 秋 · 初中科学 · 七年级上册</div>',
                    '<div class="portal-eyebrow">浙教版 · 初中科学 · 七年级上 / 下册</div>')
base = base.replace('把一节课收进五到七页：封面、知识线、实验或原理、应用、小结与随堂练。按“章 → 课时”组织，上课投屏，课后也能自己翻。',
                    '把一节课收进五页：封面、情境导入、核心新知、探究活动、小结与检测。按“册 → 章 → 课时”组织，七上、七下均已上线，上课投屏，课后也能自己翻。')
base = base.replace('<a class="ghost" href="#/portal/grades">查看四个册次</a>',
                    '<a class="ghost" href="#/qixia">进入七年级下册 →</a>')

# 3) 七下册次卡片由占位改为已上线
old_card = re.search(r'<a class="grade-card placeholder" href="#/qixia">.*?</a>', base, re.S).group(0)
new_card = f'''<a class="grade-card live" href="#/qixia">
        <div class="gc-cover">
          <img src="{PREFIX}_thumbs/hero.jpg" alt="七年级下册 科学">
          <span class="gc-badge">5 章 · 18 课时</span>
          <span class="gc-grade">七下</span>
        </div>
        <div class="gc-body">
          <div class="gc-kicker">七年级下册 · 已上线</div>
          <h3>科学</h3>
          <p>从微观结构到物质特性，再到脚下的大地与制造技术。</p>
          <ul class="gc-units">
            <li><b>01</b>生物的结构与生殖 · 4 课时</li>
            <li><b>02</b>物质的微观结构 · 5 课时</li>
            <li><b>03</b>物质的特性 · 3 课时</li>
            <li><b>04</b>我们生活的大地 · 4 课时</li>
            <li><b>05</b>制造技术与工程 · 2 课时</li>
          </ul>
          <div class="gc-foot"><span>5 份整章课件 · 18 课时</span><b>进入目录 →</b></div>
        </div>
      </a>'''
base = base.replace(old_card, new_card, 1)

# 4) 用真正的七下页面替换占位视图
old_view = re.search(r'<section class="site-view" id="view-qixia">.*?</section>\n', base, re.S).group(0)
body = page_body(PREFIX, unit_prefix='', crumbs='<a href="#/">总目录</a><i>/</i><span>七年级下册 · 单课时</span>')
base = base.replace(old_view, f'<section class="site-view" id="view-qixia">{body}\n{SCRIPT}</section>\n', 1)

# 5) 页签高亮：给七下加 data-view，圆点移到七下
base = base.replace('<a href="#/qishang" data-view="qishang" class="on">七年级上册<span class="live-dot"></span></a>\n      <a href="#/qixia">七年级下册</a>',
                    '<a href="#/qishang" data-view="qishang" class="on">七年级上册</a>\n      <a href="#/qixia" data-view="qixia">七年级下册<span class="live-dot"></span></a>')

# 6) 标题映射与页脚
base = base.replace("qixia:'七年级下册 · 位置已预留 · 科学小册'", "qixia:'七年级下册 · 科学小册'")
base = base.replace('当前只上线七年级上册，其余册次保留入口。', '七上、七下均已上线；八上、八下保留入口。')

open(OUT, 'w').write(base)
print('OK', OUT, round(os.path.getsize(OUT) / 1024, 1), 'KB')