# -*- coding: utf-8 -*-
"""生成《单课时课件 七年级下册》课程总目录。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout import PAGE_CSS, crumbs

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), '单课时课件 七年级下册/课程总目录.html')

CH = [
    ('第一章', '生物的结构与生殖', '#2C8355', '#EAF5EE', [
        ('1.1', '生物体的结构层次', '从细胞到个体，认识生命体的结构层次', '细胞 → 组织 → 器官 → 系统 → 个体'),
        ('1.2', '人和动物的生殖与发育', '受精、胚胎发育与青春期变化', '有性生殖 · 胚胎发育 · 青春期'),
        ('1.3', '植物的生殖与发育', '花的结构、传粉受精与果实形成', '含桃花三维模型'),
        ('1.4', '微生物的结构与生殖', '细菌、真菌、病毒的形态与繁殖', '分裂生殖 · 孢子生殖'),
    ]),
    ('第二章', '物质的微观结构', '#2A6BA8', '#EDF3FA', [
        ('2.1', '走进微观世界', '物质由微粒构成，微粒在不停运动', '扩散 · 空隙 · 温度'),
        ('2.2', '建构分子模型', '用球棍模型表示分子与原子的连接', '含分子与晶体三维模型'),
        ('2.3', '建构原子模型', '质子、中子、电子与数量关系', '核电荷数 = 质子数 = 电子数'),
        ('2.4', '探究物质组成的奥秘', '元素、单质与化合物的分类', '质子数决定元素种类'),
        ('2.5', '用化学式表示物质', '化学式的含义、相对分子质量与化合价', '化学式 · 相对分子质量 · 化合价'),
    ]),
    ('第三章', '物质的特性', '#B97213', '#FBF2E6', [
        ('3.1', '质量和密度', '天平的使用与 ρ = m/V 的测量', '含托盘天平三维模型'),
        ('3.2', '物态变化', '三态六变：吸热与放热的对照', '熔点 · 沸点 · 液化'),
        ('3.3', '物质的变化与性质', '有无新物质生成是唯一判断标准', '物理/化学变化与性质'),
    ]),
    ('第四章', '我们生活的大地', '#8A5A3B', '#F7F0E9', [
        ('4.1', '探索地球表面', '等高线地形图的绘制与判读', '含三维地形模型'),
        ('4.2', '土壤的结构和质地', '土壤的组成与砂土、壤土、黏土', '团粒结构 · 渗水性'),
        ('4.3', '土壤与植物生长', '固定、供水、供肥、供氧', '松土 · 施肥 · 浇水'),
        ('4.4', '保护土壤', '水土流失、污染与保护措施', '预防为主、防治结合'),
    ]),
    ('第五章', '制造技术与工程', '#5B4F9E', '#F2F0FA', [
        ('5.1', '走进制造', '减材、等材、增材与 3D 打印流程', '含 FDM 打印机三维模型'),
        ('5.2', '我们一起来制造', '明确问题—设计—制作—测试—迭代', '工程实践闭环'),
    ]),
]

cards = []
for ch, name, color, tint, items in CH:
    rows = []
    for code, title, desc, note in items:
        rows.append(f'''<a class="ls" href="{code} {title}/{code} {title}.html">
      <span class="no" style="background:{tint};color:{color}">{code}</span>
      <span class="tt"><b>{title}</b><i>{desc}</i></span>
      <span class="go">打开 →</span>
      <span class="note">{note}</span>
    </a>''')
    cards.append(f'''<section class="grp">
    <div class="gh"><span class="gno" style="color:{color}">{ch}</span>
      <h2>{name}</h2><span class="cnt">{len(items)} 课时</span></div>
    <div class="grid">{''.join(rows)}</div>
  </section>''')

html = f'''<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>科学 七年级下册 · 单课时课件</title>
<style>{PAGE_CSS}
header{{display:flex;align-items:flex-end;justify-content:space-between;gap:24px;border-bottom:1px solid var(--line);padding-bottom:22px;margin-bottom:34px;}}
h1{{margin:10px 0 6px;font-size:44px;}}
header p{{margin:0;color:var(--mut);font-size:16px;line-height:1.8;max-width:700px;}}
.ver{{font-size:13px;color:var(--faint);letter-spacing:1px;text-align:right;line-height:1.9;flex:none;}}
.grp{{margin-bottom:34px;background:var(--card);border:1px solid var(--line-soft);border-radius:18px;padding:20px;box-shadow:var(--shadow);}}
.gh{{display:flex;align-items:baseline;gap:12px;margin-bottom:14px;flex-wrap:wrap;}}
.gno{{font-size:13px;letter-spacing:3px;font-weight:700;}}
.gh h2{{margin:0;font-size:22px;letter-spacing:.5px;}}
.cnt{{font-size:12.5px;color:var(--faint);background:#FBF7EE;border:1px solid var(--line-soft);border-radius:20px;padding:3px 10px;}}
.grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;}}
.ls{{position:relative;display:flex;gap:12px;align-items:flex-start;text-decoration:none;color:inherit;background:#FFFDF8;border:1px solid var(--line-soft);border-radius:18px;padding:16px 16px 34px;min-height:44px;box-shadow:var(--shadow);transition:transform .18s,box-shadow .18s,border-color .18s;}}
.ls:hover{{transform:translateY(-2px);box-shadow:var(--shadow-hover);border-color:#B9CFE8;}}
.no{{flex:none;font-size:13px;font-weight:700;border-radius:9px;padding:5px 8px;letter-spacing:.5px;}}
.tt{{display:flex;flex-direction:column;gap:5px;}}
.tt b{{font-family:var(--serif);font-size:16.5px;line-height:1.35;}}
.tt i{{font-style:normal;font-size:13px;color:var(--mut);line-height:1.55;}}
.go{{position:absolute;right:16px;top:18px;font-size:12px;color:var(--sci);opacity:0;transition:.18s;}}
.ls:hover .go,.ls:focus-visible .go{{opacity:1;}}
.note{{position:absolute;left:16px;bottom:10px;font-size:11.5px;color:var(--faint);}}
@media(max-width:900px){{.grid{{grid-template-columns:1fr;}}}}
@media(max-width:820px){{header{{flex-direction:column;align-items:flex-start;}}h1{{font-size:34px;}}.ver{{text-align:left;}}.grp{{padding:16px;}}.go{{opacity:1;}}}}
</style></head>
<body><div class="wrap">
{crumbs('单课时课件')}
<header>
  <div>
    <div class="kick">浙 教 版 · 科 学 · 七 年 级 下 册</div>
    <h1>单课时课件</h1>
    <p>共 5 章 18 个课时，每课一份独立课件：课时封面 → 情境导入 → 核心新知 → 探究活动 → 小结与检测。章内素材（实物配图、Blender 三维模型、图解）按需复用。</p>
  </div>
  <div class="ver">2025 春 · 浙教版<br>18 课时 · 独立文件</div>
</header>
{''.join(cards)}
<footer>使用说明：点击任一课时卡片打开对应课件；课件内按 ← → 或空格翻页，F 键全屏，“考点”按钮可隐藏考点条。三维模型页可拖动旋转、滚轮缩放。</footer>
</div></body></html>'''

open(OUT, 'w').write(html)
print('OK', OUT, round(os.path.getsize(OUT) / 1024, 1), 'KB')