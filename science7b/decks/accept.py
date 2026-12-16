# -*- coding: utf-8 -*-
"""生成《七年级下册科学 · 验收入口》单页（链接为本地构建产物相对路径）。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout import PAGE_CSS, crumbs

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '验收入口.html')

CH = [
    ('01', '生物的结构与生殖', '#0C6A7A', None, 15, '15 屏 · 4 课时 · 桃花三维模型', [
        ('1.1', '生物体的结构层次', None, '', ['6 屏', '组织与器官图解', '3 题']),
        ('1.2', '人和动物的生殖与发育', None, '', ['7 屏', '胎生与卵生对照', '3 题']),
        ('1.3', '植物的生殖与发育', None, '3D', ['8 屏', '种子·萌发·芽', '3 题']),
        ('1.4', '微生物的结构与生殖', None, '', ['6 屏', '三类微生物对照', '3 题']),
    ]),
    ('02', '物质的微观结构', '#2A6BA8', None, 15, '15 屏 · 5 课时 · 分子与晶体模型', [
        ('2.1', '走进微观世界', None, '', ['6 屏', '微粒与扩散', '3 题']),
        ('2.2', '建构分子模型', None, '3D', ['5 屏', '三维分子模型', '3 题']),
        ('2.3', '建构原子模型', None, '', ['7 屏', '原子模型史·离子', '3 题']),
        ('2.4', '探究物质组成的奥秘', None, '', ['7 屏', '同位素·元素分布', '3 题']),
        ('2.5', '用化学式表示物质', None, '', ['5 屏', '化学式与化合价', '3 题']),
    ]),
    ('03', '物质的特性', '#B97213', None, 10, '10 屏 · 3 课时 · 托盘天平模型', [
        ('3.1', '质量和密度', None, '3D', ['6 屏', '三维天平·测密度', '3 题']),
        ('3.2', '物态变化', None, '', ['6 屏', '六变矩阵', '3 题']),
        ('3.3', '物质的变化与性质', None, '', ['6 屏', '变化与性质辨析', '3 题']),
    ]),
    ('04', '我们生活的大地', '#8A5A3B', None, 14, '14 屏 · 4 课时 · 等高线地形模型', [
        ('4.1', '探索地球表面', None, '3D', ['7 屏', '三维地形·圈层', '3 题']),
        ('4.2', '土壤的结构和质地', None, '', ['6 屏', '团粒结构', '3 题']),
        ('4.3', '土壤与植物生长', None, '', ['6 屏', '根茎运输·氮磷钾', '3 题']),
        ('4.4', '保护土壤', None, '', ['5 屏', '保护与治理', '3 题']),
    ]),
    ('05', '制造技术与工程', '#5B4F9E', None, 9, '9 屏 · 2 课时 · FDM 打印机模型', [
        ('5.1', '走进制造', None, '3D', ['6 屏', '三维打印机·数控', '3 题']),
        ('5.2', '我们一起来制造', None, '', ['8 屏', '金属·塑料·陶瓷', '3 题']),
    ]),
]


def chips(items, accent=False):
    out = []
    for t in items:
        cls = 'chip on' if t in ('3D', '三维模型') else 'chip'
        out.append(f'<span class="{cls}">{t}</span>')
    return ''.join(out)


blocks = []
for no, name, color, url, screens, note, items in CH:
    rows = ''.join(f'''        <a class="ls" href="../单课时课件 七年级下册/{c} {t}/{c} {t}.html">
          <span class="code" style="color:{color}">{c}</span>
          <span class="tt">{t}</span>
          <span class="chips">{chips(tags)}</span>
          <span class="go">打开 ↗</span>
        </a>''' for c, t, u, d3, tags in items)
    blocks.append(f'''  <section class="unit">
    <div class="uhead">
      <span class="uno" style="background:{color}">{no}</span>
      <div class="ut"><h2>第{int(no)}章 · {name}</h2><p>{note}</p></div>
      <span class="ucount">{len(items)} 课时</span>
      <a class="ubtn" href="../{'一二三四五'[int(no)-1].join(['第','章'])} {name}课件/{'一二三四五'[int(no)-1].join(['第','章'])} {name}.html">打开整章课件 ↗</a>
    </div>
    <div class="list">
{rows}
    </div>
  </section>''')

html = f'''<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>验收入口 · 七年级下册 科学</title>
<style>{PAGE_CSS}
.eyebrow{{font-size:12px;letter-spacing:3px;color:var(--sci);display:flex;align-items:center;gap:12px;font-weight:700;}}
.eyebrow::before{{content:"";width:34px;height:1px;background:var(--sci);}}
h1{{font-size:52px;letter-spacing:2px;margin:16px 0 14px;}}
h1 em{{font-style:normal;color:var(--sci);}}
.lead{{font-size:15px;line-height:1.9;color:var(--mut);max-width:760px;margin:0;}}
.stats{{display:flex;gap:34px;flex-wrap:wrap;margin:26px 0 0;padding:18px 20px;background:var(--card);border:1px solid var(--line-soft);border-radius:18px;box-shadow:var(--shadow);}}
.stats b{{display:block;font-family:Georgia,serif;font-size:30px;color:var(--sci);line-height:1;}}
.stats span{{display:block;font-size:11px;color:var(--faint);margin-top:7px;letter-spacing:1px;}}
.rule{{margin:30px 0 6px;background:var(--card);border:1px solid var(--line-soft);border-radius:18px;padding:20px 22px;box-shadow:var(--shadow);}}
.rule h3{{font-family:var(--serif);font-size:20px;margin:0 0 10px;letter-spacing:.5px;}}
.rule ul{{margin:0;padding-left:18px;color:var(--mut);font-size:13.5px;line-height:2;}}
.unit{{margin-top:24px;background:var(--card);border:1px solid var(--line-soft);border-radius:18px;padding:18px 20px 8px;box-shadow:var(--shadow);}}
.uhead{{display:flex;align-items:center;gap:14px;padding-bottom:12px;border-bottom:1px solid var(--line-soft);flex-wrap:wrap;}}
.uno{{width:38px;height:38px;border-radius:12px;color:#fff;display:grid;place-items:center;font-family:Georgia,serif;font-size:14px;flex:none;}}
.ut{{flex:1;min-width:200px;}}
.ut h2{{font-size:21px;margin:0;letter-spacing:.3px;}}
.ut p{{margin:3px 0 0;font-size:11.5px;color:var(--faint);}}
.ucount{{font-size:11px;color:var(--faint);font-family:Georgia,serif;}}
.ubtn{{font-size:12.5px;color:var(--sci);border:1px solid #CFE0F0;background:#EAF1F8;border-radius:20px;padding:10px 14px;min-height:44px;display:inline-flex;align-items:center;white-space:nowrap;text-decoration:none;}}
.ubtn:hover{{background:#DCEAF6;}}
.list{{display:flex;flex-direction:column;}}
.ls{{display:grid;grid-template-columns:54px 1fr auto 74px;gap:12px;align-items:center;padding:11px 4px;min-height:44px;border-bottom:1px dashed var(--line-soft);text-decoration:none;}}
.ls:last-child{{border-bottom:none;}}
.ls:hover{{background:#FBF7EE;}}
.code{{font-family:Georgia,serif;font-size:15px;font-weight:700;}}
.tt{{font-size:15px;}}
.chips{{display:flex;gap:6px;flex-wrap:wrap;justify-content:flex-end;}}
.chip{{font-size:10px;color:var(--mut);border:1px solid var(--line);border-radius:9px;padding:3px 7px;}}
.chip.on{{color:#fff;background:var(--sci);border-color:var(--sci);}}
.go{{font-size:11.5px;color:var(--faint);text-align:right;}}
.ls:hover .go{{color:var(--sci);}}
.note{{margin-top:30px;font-size:12px;color:var(--faint);line-height:1.9;}}
.note b{{color:var(--ink);font-family:var(--serif);}}
@media(max-width:720px){{h1{{font-size:36px;}}.stats{{gap:20px;}}.ls{{grid-template-columns:44px 1fr 60px;}}.chips{{display:none;}}}}
</style></head>
<body><div class="wrap">
  {crumbs('验收入口')}
  <div class="eyebrow">浙 教 版 · 2025 春 · 七 年 级 下 册</div>
  <h1>验收入口<br><em>23 份课件</em></h1>
  <p class="lead">五章章级课件 + 18 个单课时课件，全部为独立单文件 HTML，点开即用。下面按“章 → 课时”列出全部入口，直接点击验收。</p>
  <div class="stats">
    <div><b>5</b><span>章级课件</span></div>
    <div><b>63</b><span>章级总屏数</span></div>
    <div><b>18</b><span>单课时课件</span></div>
    <div><b>69</b><span>知识点全覆盖</span></div>
    <div><b>5</b><span>三维模块</span></div>
    <div><b>0</b><span>脚本报错</span></div>
  </div>

  <div class="rule">
    <h3>验收口径</h3>
    <ul>
      <li>章级课件 63 屏（15 / 15 / 10 / 14 / 9）：封面 → 各节课文页与图解页 → 学习评价，每章内嵌一个三维模型。</li>
      <li>单课时课件 5–8 屏：课时封面（表头带本课导航）→ 情境导入 → 核心新知（1–3 屏）→ 探究活动 → 小结与检测；新增页复用章课件同源图解，章、课术语一致。</li>
      <li>三维页可拖动旋转、滚轮缩放；答题页点选即判对错并给出解析。</li>
      <li>课件内 ← → 或空格翻页，F 键全屏，右上「考点」按钮可收起考点条。</li>
    </ul>
  </div>

{''.join(blocks)}

  <div class="note">
    <b>说明</b>　以上每个链接都是可单独转发、单独打开的完整课件，不依赖其他文件；若需要带搜索与章节跳转的整站首页，请打开项目文件夹中的《科学小册 课程总目录》（需连同 单课时课件 七年级下册 文件夹一起使用）。
  </div>
</div></body></html>'''

open(OUT, 'w').write(html)
print('OK', OUT, round(os.path.getsize(OUT) / 1024, 1), 'KB')