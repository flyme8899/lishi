# -*- coding: utf-8 -*-
"""七年级下册 科学 课程总目录。"""
import base64
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SHOTS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets', 'covers')

CH = [
    ('01', '第一章 生物的结构与生殖', '细胞→组织→器官→个体；开花、传粉、受精与果实种子的形成；细菌、真菌、病毒。',
     '第一章 生物的结构与生殖课件/第一章 生物的结构与生殖.html', 'ch1.jpg', '4 节 · 桃花三维模型'),
    ('02', '第二章 物质的微观结构', '分子、原子、元素与化学式；从扩散现象到原子核与核外电子，用模型理解微观世界。',
     '第二章 物质的微观结构课件/第二章 物质的微观结构.html', 'ch2.jpg', '5 节 · 水分子与晶体模型'),
    ('03', '第三章 物质的特性', '质量与密度、天平的使用；三态六变化与吸放热；物理变化与化学变化。',
     '第三章 物质的特性课件/第三章 物质的特性.html', 'ch3.jpg', '3 节 · 托盘天平模型'),
    ('04', '第四章 我们生活的大地', '五种地形与等高线；土壤的组成、质地与植物生长；保护土壤。',
     '第四章 我们生活的大地课件/第四章 我们生活的大地.html', 'ch4.jpg', '4 节 · 分层设色地形'),
    ('05', '第五章 制造技术与工程', '制造的四类工艺与增材制造；工程设计的流程与迭代改进。',
     '第五章 制造技术与工程课件/第五章 制造技术与工程.html', 'ch5.jpg', '2 节 · 3D 打印机模型'),
]


def b64(name):
    with open(os.path.join(SHOTS, name), 'rb') as f:
        return base64.b64encode(f.read()).decode()


cards = []
for no, title, desc, link, img, tag in CH:
    cards.append(f'''<a class="ch" href="{link}">
  <div class="thumb"><img src="data:image/jpeg;base64,{b64(img)}" alt="{title}"></div>
  <div class="meta"><span class="no">{no}</span><h2>{title}</h2><p>{desc}</p><span class="tag">{tag}</span></div>
</a>''')

html = f'''<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>科学 七年级下册 · 课程总目录</title>
<style>
*{{box-sizing:border-box;}}
body{{margin:0;font-family:"PingFang SC","Microsoft YaHei","Noto Sans CJK SC",sans-serif;color:#122A36;
 background:linear-gradient(160deg,#FBFDFE,#EDF6F9 60%,#E3F0F4);min-height:100vh;}}
.wrap{{max-width:1320px;margin:0 auto;padding:56px 40px 70px;}}
header{{display:flex;align-items:flex-end;justify-content:space-between;border-bottom:1px solid #DCE8EE;padding-bottom:22px;margin-bottom:30px;}}
.kick{{font-size:13px;letter-spacing:5px;color:#16909F;font-weight:600;}}
h1{{margin:10px 0 6px;font-size:46px;letter-spacing:1px;}}
header p{{margin:0;color:#4B6472;font-size:16px;line-height:1.8;max-width:760px;}}
.ver{{font-size:13px;color:#8397A1;letter-spacing:1px;text-align:right;line-height:1.9;}}
.list{{display:flex;flex-direction:column;gap:16px;}}
.ch{{display:grid;grid-template-columns:210px 1fr;gap:26px;align-items:center;text-decoration:none;color:inherit;
 background:#fff;border:1px solid #E1EDF1;border-radius:20px;padding:16px 22px 16px 16px;
 box-shadow:0 8px 26px rgba(18,42,54,.05);transition:.2s;}}
.ch:hover{{transform:translateY(-3px);box-shadow:0 16px 40px rgba(14,110,126,.14);border-color:#BFDCE6;}}
.thumb{{height:132px;border-radius:14px;background:radial-gradient(circle at 50% 40%,#FDFEFF,#E7F2F6);display:flex;align-items:center;justify-content:center;overflow:hidden;}}
.thumb img{{width:100%;height:100%;object-fit:cover;}}
.meta{{position:relative;padding-right:130px;}}
.no{{font-size:12px;letter-spacing:3px;color:#16909F;font-weight:700;}}
h2{{margin:6px 0 8px;font-size:26px;letter-spacing:.5px;}}
.meta p{{margin:0;color:#4B6472;font-size:15px;line-height:1.75;}}
.tag{{position:absolute;right:0;top:8px;font-size:12.5px;color:#0E6E7E;background:#E4F3F6;border-radius:20px;padding:6px 12px;}}
footer{{margin-top:34px;font-size:13px;color:#8397A1;line-height:1.9;border-top:1px dashed #CFE2E8;padding-top:18px;}}
</style></head>
<body><div class="wrap">
<header>
  <div><div class="kick">浙教版 · 七年级下册</div><h1>科学 · 课程总目录</h1>
  <p>五章章级课件，每章一个单文件 HTML：可整屏投屏、方向键翻页、按 F 全屏；标注“三维模型”的页面可拖动旋转、滚轮缩放。</p></div>
  <div class="ver">2025 春 · 第 1 版<br>共 5 章 · 18 节</div>
</header>
<div class="list">{''.join(cards)}</div>
<footer>三维模型均以 Blender 依据教材实物照片建模（雕刻笔刷修形），导出 GLB 后内嵌页面，断网可用。<br>
课件内容与教材章节顺序一致；页面中的“考点”条可点右上角按钮隐藏，便于先讲后练。</footer>
</div></body></html>'''

out = os.path.join(ROOT, '七年级下册 科学 课程总目录.html')
with open(out, 'w', encoding='utf-8') as f:
    f.write(html)
print('BUILD', out, round(len(html) / 1024, 1), 'KB')