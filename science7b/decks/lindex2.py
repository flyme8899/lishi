# -*- coding: utf-8 -*-
"""七年级下册单课时首页：按七上「科学小册」首页模式生成。

产物：
1. 独立页 单课时课件 七年级下册/课程总目录.html（自带站头，七上页签外链）
2. 页面片段 page_body()，供 lindex3.py 合并进七上站点
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SITE7A = os.path.join(ROOT, '单课时课件 七年级上册', '课程总目录.html')

CH = [
    ('01', '生物的结构与生殖', '#0C6A7A', '从细胞到个体，从生殖到发育',
     '第一章 生物的结构与生殖课件/第一章 生物的结构与生殖.html', 'count-4', [
         ('1.1', '生物体的结构层次', '从细胞到个体，认识生命体的结构层次', ['细胞', '组织', '器官']),
         ('1.2', '人和动物的生殖与发育', '受精、胚胎发育与青春期变化', ['有性生殖', '胚胎发育', '青春期']),
         ('1.3', '植物的生殖与发育', '花的结构、传粉受精与果实形成', ['桃花模型', '传粉', '受精']),
         ('1.4', '微生物的结构与生殖', '细菌、真菌、病毒的形态与繁殖', ['分裂生殖', '孢子', '病毒']),
     ]),
    ('02', '物质的微观结构', '#2A6BA8', '微粒、模型与符号，三层递进看物质',
     '第二章 物质的微观结构课件/第二章 物质的微观结构.html', 'count-5', [
         ('2.1', '走进微观世界', '物质由微粒构成，微粒在不停运动', ['扩散', '空隙', '温度']),
         ('2.2', '建构分子模型', '用球棍模型表示分子与原子的连接', ['分子模型', '球棍', '晶体']),
         ('2.3', '建构原子模型', '质子、中子、电子与数量关系', ['原子核', '电子', '相对原子质量']),
         ('2.4', '探究物质组成的奥秘', '元素、单质与化合物的分类', ['元素', '单质', '化合物']),
         ('2.5', '用化学式表示物质', '化学式的含义、相对分子质量与化合价', ['化学式', '化合价', '计算']),
     ]),
    ('03', '物质的特性', '#B97213', '用测量把“多少”“多密”“什么状态”说清楚',
     '第三章 物质的特性课件/第三章 物质的特性.html', 'count-3', [
         ('3.1', '质量和密度', '天平的使用与 ρ = m/V 的测量', ['天平模型', '质量', '密度']),
         ('3.2', '物态变化', '三态六变：吸热与放热的对照', ['熔化', '液化', '升华']),
         ('3.3', '物质的变化与性质', '有无新物质生成是唯一判断标准', ['物理变化', '化学变化', '性质']),
     ]),
    ('04', '我们生活的大地', '#8A5A3B', '从地形到土壤，读懂脚下的土地',
     '第四章 我们生活的大地课件/第四章 我们生活的大地.html', 'count-4', [
         ('4.1', '探索地球表面', '等高线地形图的绘制与判读', ['地形模型', '等高线', '山谷']),
         ('4.2', '土壤的结构和质地', '土壤的组成与砂土、壤土、黏土', ['腐殖质', '质地', '团粒']),
         ('4.3', '土壤与植物生长', '固定、供水、供肥、供氧', ['根毛', '松土', '施肥']),
         ('4.4', '保护土壤', '水土流失、污染与保护措施', ['流失', '污染', '防治']),
     ]),
    ('05', '制造技术与工程', '#5B4F9E', '从一张图纸到一件可用的作品',
     '第五章 制造技术与工程课件/第五章 制造技术与工程.html', 'count-4', [
         ('5.1', '走进制造', '减材、等材、增材与 3D 打印流程', ['增材', '切片', '3D 打印']),
         ('5.2', '我们一起来制造', '明确问题—设计—制作—测试—迭代', ['工程流程', '量表', '迭代']),
     ]),
]

EXTRA = """
/* 七下补充：章节跳转 5 列、列数变体 */
.unit-jump{grid-template-columns:repeat(5,minmax(0,1fr));overflow:visible;}
.uj-item span{font-size:12.5px;}
.lesson-grid.count-5{grid-template-columns:repeat(5,1fr);}
.lesson-grid.count-5 .thumb{height:124px;}
.grade-tabs a.off{opacity:.45;pointer-events:none;}
.qixia-page .thumb .no,.qixia-page .thumb .unit-tag{display:none;}
.qixia-page .thumb::after{background:linear-gradient(0deg,rgba(24,17,11,.22),transparent 34%);}
.unit-title{min-width:0;flex:1;}
.unit-title-row{display:flex;align-items:center;gap:12px;}
.unit-summary{display:inline-flex;align-items:center;gap:5px;font-size:10.5px;color:var(--bronze);
  border:1px solid rgba(169,121,63,.32);border-radius:20px;padding:4px 9px;white-space:nowrap;}
.unit-summary:hover{background:rgba(169,121,63,.09);color:var(--ink);}
.qixia-page .home-toolbar{position:static;top:auto;}
.qixia-page .unit-section{scroll-margin-top:104px;}
@media (max-width:900px){
  .hero-right{height:230px;min-height:0;}
  .hero-right img{height:230px;}
  .uj-item span{font-size:12px;}
  .lesson-grid,.lesson-grid.count-5,.lesson-grid.count-3{grid-template-columns:repeat(2,1fr);}
  .lesson-grid .thumb,.lesson-grid.count-5 .thumb,.lesson-grid.count-3 .thumb{height:150px;}
}
"""


def page_body(prefix='', crumbs=None, unit_prefix=None):
    """返回 .home-wrap 区块；prefix 为课件/图片前缀，unit_prefix 为章级课件前缀。"""
    up = prefix if unit_prefix is None else unit_prefix
    units_html, jump_html = [], []
    for no, name, color, lead, unit_file, grid_cls, items in CH:
        cards = []
        for code, title, desc, tags in items:
            folder = f'{code} {title}'
            search = ' '.join([code, title, desc] + tags)
            tag_html = ''.join(f'<span>{t}</span>' for t in tags)
            cards.append(f'''          <a class="lesson-card" href="{prefix}{folder}/{folder}.html" target="_blank" rel="noopener"
             data-search="{search}" data-unit="{no}">
            <div class="thumb"><img src="{prefix}_thumbs/{code}.jpg" alt="{title}" loading="eager" decoding="async"></div>
            <div class="lc-body">
              <div class="lc-kicker">{code} · 第{int(no)}章</div>
              <h3>{title}</h3>
              <p>{desc}</p>
              <div class="lc-tags">{tag_html}</div>
              <div class="lc-foot"><span>5 页 · 单课时</span><b>进入课件 →</b></div>
            </div>
          </a>''')
        units_html.append(f'''    <section class="unit-section" id="unit-{int(no)}" data-unit="{int(no)}">
      <div class="unit-head">
        <div class="unit-no">{no}</div>
        <div class="unit-title"><div class="unit-title-row"><h2>第{int(no)}章 <small>{name}</small></h2>
          <a class="unit-summary" href="{up}{unit_file}" target="_blank" rel="noopener"><span>整章课件</span><b>→</b></a></div>
          <p>{lead}</p></div>
        <div class="unit-count">{len(items)} 课时</div>
      </div>
      <div class="lesson-grid {grid_cls}">
{chr(10).join(cards)}
      </div>
    </section>''')
        jump_html.append(f'''      <a class="uj-item" href="#unit-{int(no)}" style="--uc:{color}">
        <b>{no}</b><span>{name}</span><small>{len(items)} 课时</small></a>''')

    if crumbs is None:
        crumbs = (f'<a href="{up}七年级下册 科学 课程总目录.html">章级总目录</a><i>/</i>'
                  '<span>七年级下册 · 单课时</span>')
    return f'''<div class="home-wrap qixia-page">
  <div class="breadcrumb">{crumbs}</div>
  <header class="home-hero">
    <div class="hero-left">
      <div class="hero-eyebrow">浙教版 · 2025 春 · 七年级下册</div>
      <h1>七年级下册<br><em>科学</em></h1>
      <p class="hero-desc">五章 18 课时，每课一份独立课件：课时封面、情境导入、核心新知、探究活动、小结与检测。三维模型与实物配图按章复用，可投屏，也可课后自查。</p>
      <div class="hero-actions"><a class="primary" href="#unit-1" data-scroll="unit-1">从第 1 课开始 →</a><a href="{up}七年级下册 科学 课程总目录.html">← 章级课件</a></div>
      <div class="hero-stats"><div><b>18</b><span>课时</span></div><div><b>5</b><span>章节</span></div><div><b>5</b><span>页 / 课</span></div><div><b>5</b><span>三维模块</span></div></div>
    </div>
    <div class="hero-right">
      <img src="{prefix}_thumbs/hero.jpg" alt="山地与梯田">
      <div class="hero-caption"><b>一条主线</b><span>从微观结构到物质特性，再到脚下的大地与制造技术</span></div>
    </div>
  </header>

  <nav class="unit-jump" aria-label="章节快速导航">
{chr(10).join(jump_html)}
  </nav>

  <section class="home-toolbar">
    <div class="toolbar-label"><b>课时目录</b><span>按章节排列 · 共 18 课</span></div>
    <div class="search"><input id="search-qx" type="search" placeholder="搜索课时、关键词，如：密度、等高线、化学式"><span id="search-count-qx"></span></div>
  </section>

  <main id="sections">
{chr(10).join(units_html)}
  </main>
  <div class="empty" id="empty-qx">没有匹配的课时，换个关键词试试。</div>

  <footer class="home-foot">
    <div><b>使用</b>点击课时卡片在新标签打开课件；课件内按 ← → 或空格翻页，F 键全屏，“考点”按钮收起考点条；三维页可拖动旋转、滚轮缩放。</div>
    <div class="foot-right">浙教版 · 七年级下册 · 18 课时</div>
  </footer>
</div>'''


SCRIPT = '''<script>
(function(){
  var input=document.getElementById('search-qx'), count=document.getElementById('search-count-qx');
  var empty=document.getElementById('empty-qx');
  var cards=[].slice.call(document.querySelectorAll('.qixia-page .lesson-card'));
  var units=[].slice.call(document.querySelectorAll('.qixia-page .unit-section'));
  function apply(q){
    q=(q||'').trim().toLowerCase();
    var n=0;
    cards.forEach(function(c){
      var hit=!q||c.getAttribute('data-search').toLowerCase().indexOf(q)>-1;
      c.style.display=hit?'':'none'; if(hit)n++;
    });
    units.forEach(function(u){
      var any=[].slice.call(u.querySelectorAll('.lesson-card')).some(function(c){return c.style.display!=='none';});
      u.classList.toggle('hide',!any);
    });
    if(count) count.textContent=q?(n?n+' / 18':'0 / 18'):'';
    if(empty) empty.classList.toggle('show',!!q&&n===0);
  }
  if(input){ input.addEventListener('input',function(){apply(input.value);}); }
  document.querySelectorAll('.qixia-page [data-scroll], .qixia-page .uj-item').forEach(function(a){
    a.addEventListener('click',function(e){
      var id=a.getAttribute('data-scroll')||a.getAttribute('href').slice(1), t=document.getElementById(id);
      if(t){e.preventDefault();t.scrollIntoView({behavior:'smooth',block:'start'});}
    });
  });
})();
</script>'''


def build_standalone(out):
    src = open(SITE7A).read()
    style = re.search(r'<style>.*?</style>', src, re.S).group(0)
    html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>科学小册 · 七年级下册课时课件</title>
{style}
<style>{EXTRA}</style>
</head>
<body>
<header class="site-head">
  <div class="site-head-inner">
    <a class="site-brand" href="../七年级下册 科学 课程总目录.html"><span class="brand-seal">科</span><span><b>科学小册</b><small>浙教版 2025 春 · 初中科学</small></span></a>
    <nav class="grade-tabs" aria-label="册次导航">
      <a href="../科学小册 课程总目录.html#/qishang">七年级上册</a>
      <a href="#" class="on" aria-current="page">七年级下册<span class="live-dot"></span></a>
      <a href="#" class="off">八年级上册</a>
      <a href="#" class="off">八年级下册</a>
    </nav>
    <a class="site-head-link" href="../七年级下册 科学 课程总目录.html">章级课件</a>
  </div>
</header>
{page_body('', unit_prefix='../')}
{SCRIPT}
</body></html>'''
    open(out, 'w').write(html)
    return out


if __name__ == '__main__':
    p = build_standalone(os.path.join(ROOT, '单课时课件 七年级下册', '课程总目录.html'))
    print('OK', p, round(os.path.getsize(p) / 1024, 1), 'KB')