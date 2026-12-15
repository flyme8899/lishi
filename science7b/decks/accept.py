# -*- coding: utf-8 -*-
"""生成《七年级下册科学 · 验收入口》单页（链接为已上传的独立课件地址）。"""
import os

OUT = '/home/user/Doubao/chats/38460160101615874/七年级下册科学 验收入口.html'

CH = [
    ('01', '生物的结构与生殖', '#0C6A7A', 'isgTd4udsJ', 13, '13 屏 · 4 课时 · 桃花三维模型', [
        ('1.1', '生物体的结构层次', 'KcrtnCQj1E', '', ['6 屏', '组织与器官图解', '3 题']),
        ('1.2', '人和动物的生殖与发育', 'JXMr2XfUFA', '', ['7 屏', '胎生与卵生对照', '3 题']),
        ('1.3', '植物的生殖与发育', '6e7ZoJOUFW', '3D', ['8 屏', '种子·萌发·芽', '3 题']),
        ('1.4', '微生物的结构与生殖', 'tfrVTV2rYV', '', ['6 屏', '三类微生物对照', '3 题']),
    ]),
    ('02', '物质的微观结构', '#2A6BA8', '8GWqZHrr4h', 12, '12 屏 · 5 课时 · 分子与晶体模型', [
        ('2.1', '走进微观世界', 'NUnotfpzA3', '', ['6 屏', '微粒与扩散', '3 题']),
        ('2.2', '建构分子模型', 'Pm7hBRVVXx', '3D', ['5 屏', '三维分子模型', '3 题']),
        ('2.3', '建构原子模型', 'DuXxHRf2Mr', '', ['7 屏', '原子模型史·离子', '3 题']),
        ('2.4', '探究物质组成的奥秘', '7HJTS9Jb3o', '', ['7 屏', '同位素·元素分布', '3 题']),
        ('2.5', '用化学式表示物质', 'PHJIZOBfXv', '', ['5 屏', '化学式与化合价', '3 题']),
    ]),
    ('03', '物质的特性', '#B97213', '1teBIWND0P', 8, '8 屏 · 3 课时 · 托盘天平模型', [
        ('3.1', '质量和密度', 'cMXUwWvrNM', '3D', ['6 屏', '三维天平·测密度', '3 题']),
        ('3.2', '物态变化', 'uqYU5tczoo', '', ['6 屏', '六变矩阵', '3 题']),
        ('3.3', '物质的变化与性质', 'v2IUhcdE4C', '', ['6 屏', '变化与性质辨析', '3 题']),
    ]),
    ('04', '我们生活的大地', '#8A5A3B', 'IXUN8gdU0a', 10, '10 屏 · 4 课时 · 等高线地形模型', [
        ('4.1', '探索地球表面', 'lpDE5pVsk5', '3D', ['7 屏', '三维地形·圈层', '3 题']),
        ('4.2', '土壤的结构和质地', 'sTMQUzmTb4', '', ['6 屏', '团粒结构', '3 题']),
        ('4.3', '土壤与植物生长', 'Ep599thwkC', '', ['6 屏', '根茎运输·氮磷钾', '3 题']),
        ('4.4', '保护土壤', 'Y9TTzvfw9z', '', ['5 屏', '保护与治理', '3 题']),
    ]),
    ('05', '制造技术与工程', '#5B4F9E', 'jWjwC1rk0C', 8, '8 屏 · 2 课时 · FDM 打印机模型', [
        ('5.1', '走进制造', 'Yn9aRTE2dK', '3D', ['6 屏', '三维打印机·数控', '3 题']),
        ('5.2', '我们一起来制造', 'a4ydTSBvom', '', ['8 屏', '金属·塑料·陶瓷', '3 题']),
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
    rows = ''.join(f'''        <a class="ls" href="https://aka.doubaocdn.com/s/{u}" target="_blank" rel="noopener">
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
      <a class="ubtn" href="https://aka.doubaocdn.com/s/{url}" target="_blank" rel="noopener">打开整章课件 ↗</a>
    </div>
    <div class="list">
{rows}
    </div>
  </section>''')

html = f'''<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>验收入口 · 七年级下册 科学</title>
<style>
:root{{--paper:#F6EFE2;--ink:#211C16;--ink2:#635847;--ink3:#91836D;--line:#D8C8AE;--red:#A8402D;--bronze:#A9793F;
 --serif:"Noto Serif CJK SC","Songti SC","SimSun",serif;--sans:"PingFang SC","Microsoft YaHei","Noto Sans CJK SC",sans-serif;
 --num:"Georgia",serif;}}
*{{box-sizing:border-box;}}
body{{margin:0;background:radial-gradient(circle at 12% 0%,rgba(255,255,255,.7),transparent 30%),
 linear-gradient(180deg,#F7F0E3,#EDE2CE 70%,#E7D9C1);color:var(--ink);font-family:var(--sans);}}
a{{color:inherit;text-decoration:none;}}
.wrap{{max-width:1120px;margin:0 auto;padding:44px 32px 64px;}}
.eyebrow{{font-size:12px;letter-spacing:3px;color:var(--red);display:flex;align-items:center;gap:12px;}}
.eyebrow::before{{content:"";width:34px;height:1px;background:var(--red);}}
h1{{font-family:var(--serif);font-size:52px;letter-spacing:2px;margin:16px 0 14px;line-height:1.1;}}
h1 em{{font-style:normal;color:var(--red);}}
.lead{{font-size:15px;line-height:1.9;color:var(--ink2);max-width:760px;margin:0;}}
.stats{{display:flex;gap:34px;margin:26px 0 0;padding:18px 0;border-top:1px solid rgba(122,96,60,.22);border-bottom:1px solid rgba(122,96,60,.22);}}
.stats b{{display:block;font-family:var(--num);font-size:30px;color:var(--red);line-height:1;}}
.stats span{{display:block;font-size:11px;color:var(--ink3);margin-top:7px;letter-spacing:1px;}}
.rule{{margin:30px 0 6px;}}
.rule h3{{font-family:var(--serif);font-size:20px;margin:0 0 10px;letter-spacing:.5px;}}
.rule ul{{margin:0;padding-left:18px;color:var(--ink2);font-size:13.5px;line-height:2;}}
.unit{{margin-top:30px;background:rgba(255,251,242,.72);border:1px solid rgba(122,96,60,.22);border-radius:14px;padding:16px 18px 8px;box-shadow:0 10px 26px rgba(63,44,20,.07);}}
.uhead{{display:flex;align-items:center;gap:14px;padding-bottom:12px;border-bottom:1px solid rgba(122,96,60,.2);flex-wrap:wrap;}}
.uno{{width:34px;height:34px;border-radius:50%;color:#F8ECD4;display:grid;place-items:center;font-family:var(--num);font-size:14px;flex:none;}}
.ut{{flex:1;min-width:200px;}}
.ut h2{{font-family:var(--serif);font-size:21px;margin:0;letter-spacing:.3px;}}
.ut p{{margin:3px 0 0;font-size:11.5px;color:var(--ink3);}}
.ucount{{font-size:11px;color:var(--ink3);font-family:var(--num);}}
.ubtn{{font-size:11.5px;color:var(--bronze);border:1px solid rgba(169,121,63,.35);border-radius:20px;padding:6px 12px;white-space:nowrap;}}
.ubtn:hover{{background:rgba(169,121,63,.1);color:var(--ink);}}
.list{{display:flex;flex-direction:column;}}
.ls{{display:grid;grid-template-columns:54px 1fr auto 74px;gap:12px;align-items:center;padding:11px 4px;border-bottom:1px dashed rgba(122,96,60,.2);}}
.ls:last-child{{border-bottom:none;}}
.ls:hover{{background:rgba(169,121,63,.07);}}
.code{{font-family:var(--num);font-size:15px;font-weight:700;}}
.tt{{font-size:15px;}}
.chips{{display:flex;gap:6px;flex-wrap:wrap;justify-content:flex-end;}}
.chip{{font-size:10px;color:var(--bronze);border:1px solid rgba(169,121,63,.28);border-radius:9px;padding:3px 7px;}}
.chip.on{{color:#F8ECD4;background:var(--red);border-color:var(--red);}}
.go{{font-size:11.5px;color:var(--ink3);text-align:right;}}
.ls:hover .go{{color:var(--red);}}
.note{{margin-top:30px;font-size:12px;color:var(--ink3);line-height:1.9;border-top:1px solid rgba(122,96,60,.22);padding-top:16px;}}
.note b{{color:var(--ink);font-family:var(--serif);}}
@media(max-width:720px){{
 h1{{font-size:36px;}} .wrap{{padding:28px 18px 44px;}} .stats{{gap:20px;flex-wrap:wrap;}}
 .ls{{grid-template-columns:44px 1fr 60px;}} .chips{{display:none;}}
}}
</style></head>
<body><div class="wrap">
  <div class="eyebrow">浙 教 版 · 2025 春 · 七 年 级 下 册</div>
  <h1>验收入口<br><em>23 份课件</em></h1>
  <p class="lead">五章章级课件 + 18 个单课时课件，全部为独立单文件 HTML，点开即用。下面按“章 → 课时”列出全部入口，直接点击验收。</p>
  <div class="stats">
    <div><b>5</b><span>章级课件</span></div>
    <div><b>51</b><span>章级总屏数</span></div>
    <div><b>18</b><span>单课时课件</span></div>
    <div><b>69</b><span>知识点全覆盖</span></div>
    <div><b>5</b><span>三维模块</span></div>
    <div><b>0</b><span>脚本报错</span></div>
  </div>

  <div class="rule">
    <h3>验收口径</h3>
    <ul>
      <li>章级课件 51 屏（13 / 12 / 8 / 10 / 8）：封面 → 各节课文页与图解页 → 学习评价，每章内嵌一个三维模型。</li>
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