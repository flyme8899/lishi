# -*- coding: utf-8 -*-
"""七年级下册 科学 学科首页：版面与仓库已统一的科学七上首页对齐
(topbar/hero/章节封面卡/课时行/预留卡/foot，CSS 见 layout.py)。"""
import base64
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout import PAGE_CSS, crumbs

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SHOTS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets', 'covers')
LESSON_DIR = '单课时课件 七年级下册'

# no, 章名, desc, chips, 整章链接, 封面, [(code, 课名)]
CH = [
    ('01', '第一章', '生物的结构与生殖', '细胞→组织→器官→个体；开花、传粉、受精与果实种子的形成',
     '结构 · 生殖', '第一章 生物的结构与生殖课件/第一章 生物的结构与生殖.html', 'ch1.jpg',
     [('1.1', '生物体的结构层次'), ('1.2', '人和动物的生殖与发育'),
      ('1.3', '植物的生殖与发育'), ('1.4', '微生物的结构与生殖')]),
    ('02', '第二章', '物质的微观结构', '分子、原子、元素与化学式，用模型理解微观世界',
     '分子 · 原子', '第二章 物质的微观结构课件/第二章 物质的微观结构.html', 'ch2.jpg',
     [('2.1', '走进微观世界'), ('2.2', '建构分子模型'), ('2.3', '建构原子模型'),
      ('2.4', '探究物质组成的奥秘'), ('2.5', '用化学式表示物质')]),
    ('03', '第三章', '物质的特性', '质量与密度、天平的使用；三态六变化与吸放热',
     '密度 · 物态变化', '第三章 物质的特性课件/第三章 物质的特性.html', 'ch3.jpg',
     [('3.1', '质量和密度'), ('3.2', '物态变化'), ('3.3', '物质的变化与性质')]),
    ('04', '第四章', '我们生活的大地', '五种地形与等高线；土壤的组成、质地与保护',
     '地形 · 土壤', '第四章 我们生活的大地课件/第四章 我们生活的大地.html', 'ch4.jpg',
     [('4.1', '探索地球表面'), ('4.2', '土壤的结构和质地'),
      ('4.3', '土壤与植物生长'), ('4.4', '保护土壤')]),
    ('05', '第五章', '制造技术与工程', '制造的四类工艺与增材制造；工程设计的流程与迭代',
     '制造 · 工程', '第五章 制造技术与工程课件/第五章 制造技术与工程.html', 'ch5.jpg',
     [('5.1', '走进制造'), ('5.2', '我们一起来制造')]),
]


def b64(name):
    with open(os.path.join(SHOTS, name), 'rb') as f:
        return base64.b64encode(f.read()).decode()


cards = []
for no, chno, title, desc, chip, link, img, lessons in CH:
    rows = ''.join(
        f'<li><a href="{LESSON_DIR}/{c} {t}/{c} {t}.html">'
        f'<span class="code">{c}</span><span class="t">{t}</span>'
        f'<span class="arrow">→</span></a></li>' for c, t in lessons)
    wide = ' wide' if no == '05' else ''
    if no in ('03', '05'):  # 宽幅主体安全取景：完整入画不裁顶/底，徽章落在模糊垫底区
        thumb = (f'<a class="thumb safe" href="{link}" aria-label="进入{chno}整章课件">'
                 f'<img class="thumb-bg" src="data:image/jpeg;base64,{b64(img)}" alt="" aria-hidden="true">'
                 f'<img class="thumb-fg" src="data:image/jpeg;base64,{b64(img)}" alt="{chno} {title}封面" loading="lazy">'
                 f'<span class="badge"><b>{no}</b>{chno}</span></a>')
    else:
        thumb = (f'<a class="thumb" href="{link}" aria-label="进入{chno}整章课件">'
                 f'<img src="data:image/jpeg;base64,{b64(img)}" alt="{chno} {title}封面" loading="lazy">'
                 f'<span class="badge"><b>{no}</b>{chno}</span></a>')
    cards.append(f'''<section class="chapter{wide}">
      {thumb}
      <div class="body"><h2>{title}</h2>
        <p class="desc">{desc}</p>
        <div class="chips"><span class="chip">{len(lessons)} 节单课时</span><span class="chip">{chip}</span></div>
      <ul class="lessons">{rows}</ul>
        <div class="enter"><a class="btn-unit" href="{link}">进入整章课件<span class="arr">→</span></a></div></div>
    </section>''')

soon = ''.join(f'''<div class="soon-card" aria-disabled="true">
      <div class="soon-thumb"><span class="glyph2" aria-hidden="true">{g}</span>
        <span class="soon-badge">{full}</span></div>
      <div class="soon-body"><h3>{g} · 科学</h3>
        <p class="desc">浙教版科学后续学期，建设中</p>
        <div class="soon-chips"><span class="chip">预留位置</span><span class="chip">建设中</span></div>
        <span class="btn-soon">敬请期待</span></div></div>'''
               for g, full in [('八上', '八年级上册'), ('八下', '八年级下册'), ('九年级', '九年级')])

html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>科学 · 七年级下册（浙教版）· 初中三年</title>
<style>{PAGE_CSS}</style>
</head>
<body>
{crumbs('七年级下册')}
<main>
  <section class="hero">
    <svg class="hero-icon" viewBox="0 0 200 200" fill="none" aria-hidden="true">
      <circle cx="100" cy="100" r="13" fill="#FFE1A8"/>
      <g stroke="rgba(255,255,255,.75)" stroke-width="3">
        <ellipse cx="100" cy="100" rx="86" ry="34"/>
        <ellipse cx="100" cy="100" rx="86" ry="34" transform="rotate(60 100 100)"/>
        <ellipse cx="100" cy="100" rx="86" ry="34" transform="rotate(120 100 100)"/>
      </g>
      <circle cx="186" cy="100" r="7" fill="#FFFDF8"/>
      <circle cx="57" cy="26" r="6" fill="#BCD6EE"/>
      <circle cx="57" cy="174" r="6" fill="#BCD6EE"/>
    </svg>
    <div class="hero-in">
      <div class="eyebrow">浙教版 · 七年级下册 · 验收中</div>
      <h1>科学 · <em>生命与物质</em></h1>
      <p class="lead">五章十八节：生物的结构与生殖、物质的微观结构、物质的特性、我们生活的大地、制造技术与工程。每章有整章课件，每节有单课时课件。</p>
      <div class="hero-acts">
        <a class="btn primary" href="{LESSON_DIR}/1.1 生物体的结构层次/1.1 生物体的结构层次.html">从 1.1 开始 →</a>
        <a class="btn ghost" href="{LESSON_DIR}/课程总目录.html">单课时目录</a>
      </div>
      <div class="stats">
        <span><b>5</b>章</span>
        <span><b>18</b>节</span>
        <span><b>5</b>份整章课件</span>
      </div>
    </div>
  </section>

  <div class="sec-head"><h2>七年级下册</h2><span class="tag">验收中</span><p>浙教版科学 · 五章十八节</p></div>
  <div class="chapters">{''.join(cards)}</div>

  <div class="sec-head"><h2>后续学期</h2><span class="tag soon">预留 · 建设中</span><p>位置已预留，课件制作中，敬请期待</p></div>
  <div class="reserve-grid" aria-label="预留学期">{soon}</div>

  <footer class="foot">
    <span>浙教版《科学》七年级下册 · 每章整章课件 + 每节单课时课件</span>
    <a href="验收入口.html">验收入口 →</a>
  </footer>
</main>
</body>
</html>'''

out = os.path.join(ROOT, '七年级下册 科学 课程总目录.html')
with open(out, 'w', encoding='utf-8') as f:
    f.write(html)
print('BUILD', out, round(len(html) / 1024, 1), 'KB')
