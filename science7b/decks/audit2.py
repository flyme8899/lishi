# -*- coding: utf-8 -*-
"""重跑知识点核查：按关键词定位到具体屏，生成核查表 HTML。"""
import re, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout import PAGE_CSS, crumbs

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, '七年级下册 章课件知识点核查.html')
CH = [
 ('1', '第一章 生物的结构与生殖', '第一章 生物的结构与生殖课件/第一章 生物的结构与生殖.html', '#0C6A7A'),
 ('2', '第二章 物质的微观结构', '第二章 物质的微观结构课件/第二章 物质的微观结构.html', '#2A6BA8'),
 ('3', '第三章 物质的特性', '第三章 物质的特性课件/第三章 物质的特性.html', '#B97213'),
 ('4', '第四章 我们生活的大地', '第四章 我们生活的大地课件/第四章 我们生活的大地.html', '#8A5A3B'),
 ('5', '第五章 制造技术与工程', '第五章 制造技术与工程课件/第五章 制造技术与工程.html', '#5B4F9E'),
]
POINTS = [
 ('1.1','生物体的结构层次','一、细胞的分裂、生长和分化',['分裂','生长','分化','遗传物质']),
 ('1.1','生物体的结构层次','二、植物体的结构层次',['保护组织','输导组织','营养组织','机械组织','分生组织']),
 ('1.1','生物体的结构层次','三、动物体的结构层次',['上皮组织','结缔组织','肌肉组织','神经组织']),
 ('1.2','人和动物的生殖与发育','一、人的生殖与发育',['睾丸','卵巢','胎盘','脐带','子宫']),
 ('1.2','人和动物的生殖与发育','二、昆虫的生殖与发育',['完全变态','不完全变态','蛹']),
 ('1.2','人和动物的生殖与发育','三、两栖动物的生殖与发育',['体外受精','鳃','变态发育']),
 ('1.2','人和动物的生殖与发育','四、鸟类的生殖与发育',['卵壳','卵白','卵黄','胚盘','气室']),
 ('1.3','植物的生殖与发育','一、花的结构',['花蕊','子房','胚珠','花药']),
 ('1.3','植物的生殖与发育','二、传粉和受精',['传粉','花粉管','受精']),
 ('1.3','植物的生殖与发育','三、种子的结构',['种皮','胚芽','胚轴','胚根','子叶','胚乳']),
 ('1.3','植物的生殖与发育','四、种子的萌发',['水分','空气','温度','胚根']),
 ('1.3','植物的生殖与发育','五、植物的营养繁殖',['扦插','嫁接','压条','形成层']),
 ('1.3','植物的生殖与发育','六、芽的发育',['顶芽','侧芽','顶端优势','花芽']),
 ('1.4','微生物的结构与生殖','一、细菌',['荚膜','鞭毛','芽孢','分裂生殖']),
 ('1.4','微生物的结构与生殖','二、真菌',['出芽','孢子','菌丝']),
 ('1.4','微生物的结构与生殖','三、病毒',['蛋白质外壳','遗传物质','寄生']),
 ('1.4','微生物的结构与生殖','四、单细胞动植物',['草履虫','衣藻','食物泡','伸缩泡']),
 ('2.1','走进微观世界','一、感受分子的存在',['分子','扩散','体积']),
 ('2.1','走进微观世界','二、分子之间存在空隙',['酒精','空隙','压缩']),
 ('2.1','走进微观世界','三、分子处在不停的运动中',['扩散','温度','无规则']),
 ('2.1','走进微观世界','四、分子之间的引力和斥力',['引力','斥力','距离']),
 ('2.2','建构分子模型','一、模型与符号',['模型','符号']),
 ('2.2','建构分子模型','二、分子模型',['球棍','颜色','大小']),
 ('2.2','建构分子模型','三、水分子的构成',['氢','氧','夹角']),
 ('2.3','建构原子模型','一、原子结构模型的建立过程',['道尔顿','汤姆生','卢瑟福','α']),
 ('2.3','建构原子模型','二、原子的构成',['质子','中子','核外电子']),
 ('2.3','建构原子模型','三、相对原子质量',['相对原子质量','质子数','中子数']),
 ('2.3','建构原子模型','四、离子',['阳离子','阴离子','得失电子']),
 ('2.4','探究物质组成的奥秘','一、认识元素概念',['元素','质子数']),
 ('2.4','探究物质组成的奥秘','二、同位素',['同位素','中子数']),
 ('2.4','探究物质组成的奥秘','三、元素分布',['地壳','48.6','人体']),
 ('2.4','探究物质组成的奥秘','四、元素符号',['元素符号','原子序数']),
 ('2.4','探究物质组成的奥秘','五、探索元素周期表',['周期','族','原子序数']),
 ('2.5','用化学式表示物质','一、化学式',['化学式','元素符号','原子个数']),
 ('2.5','用化学式表示物质','二、化合价',['化合价','代数和']),
 ('2.5','用化学式表示物质','三、相对分子质量',['相对分子质量']),
 ('3.1','质量和密度','一、质量',['质量','千克']),
 ('3.1','质量和密度','二、质量的测量',['天平','砝码','游码']),
 ('3.1','质量和密度','三、密度',['密度','ρ','g/cm³']),
 ('3.2','物态变化','一、物质的三态',['固体','液体','气体','三态']),
 ('3.2','物态变化','二、热与热量',['热量','焦耳','热平衡']),
 ('3.2','物态变化','三、熔化与凝固',['熔化','凝固','熔点']),
 ('3.2','物态变化','四、汽化和液化',['汽化','液化','沸腾','蒸发']),
 ('3.2','物态变化','五、升华和凝华',['升华','凝华']),
 ('3.3','物质的变化与性质','一、物质的变化',['物理变化','化学变化']),
 ('3.3','物质的变化与性质','二、物质的性质',['物理性质','化学性质']),
 ('3.3','物质的变化与性质','三、温度对物质性质的影响',['温度','溶解','反应']),
 ('3.3','物质的变化与性质','四、探索物质变化和性质的方法',['控制变量','观察','实验']),
 ('4.1','探索地球表面','一、地球的结构',['地壳','地幔','地核','岩石圈']),
 ('4.1','探索地球表面','二、地形和地形图',['等高线','海拔','地形']),
 ('4.1','探索地球表面','三、地形的变化',['内力','外力','褶皱','断层']),
 ('4.2','土壤的结构和质地','一、土壤的形成',['风化','腐殖质','成土']),
 ('4.2','土壤的结构和质地','二、土壤的成分',['矿物质','有机质','水分','空气']),
 ('4.2','土壤的结构和质地','三、土壤的结构',['团粒结构','颗粒','空隙']),
 ('4.2','土壤的结构和质地','四、土壤的质地',['砂土','壤土','黏土']),
 ('4.3','土壤与植物生长','一、植物的根系',['直根系','须根系','根毛']),
 ('4.3','土壤与植物生长','二、根的吸水和失水',['吸水','失水','细胞液']),
 ('4.3','土壤与植物生长','三、植物生长需要无机盐',['无机盐','氮','磷','钾']),
 ('4.3','土壤与植物生长','四、植物的茎',['木质茎','形成层','树皮','木质部']),
 ('4.3','土壤与植物生长','五、物质的运输',['导管','筛管']),
 ('4.4','保护土壤','一、土壤的价值',['土壤','食物','价值']),
 ('4.4','保护土壤','二、土壤的污染与流失',['污染','流失','水土']),
 ('4.4','保护土壤','三、土壤的保护与治理',['保护','治理','轮作']),
 ('5.1','走进制造','一、物品的制造',['制造','原材料','加工']),
 ('5.1','走进制造','二、现代制造技术与工程',['3D 打印','数控','智能']),
 ('5.1','走进制造','三、从制造大国迈向制造强国',['制造大国','制造强国','自主可控']),
 ('5.2','我们一起来制造','一、金属制品的制造',['轧制','挤压','锻造','冲压','铸造']),
 ('5.2','我们一起来制造','二、塑料品的制造',['热塑性','热固性','注射','挤出']),
 ('5.2','我们一起来制造','三、陶瓷器的制造',['揉泥','素烧','施釉','1200']),
]

def strip(s):
    s = re.sub(r'<script.*?</script>', '', s, flags=re.S)
    s = re.sub(r'<style.*?</style>', '', s, flags=re.S)
    s = re.sub(r'<[^>]+>', ' ', s)
    return re.sub(r'\s+', ' ', s)

DOCS = {}
for cid, name, rel, color in CH:
    html = open(os.path.join(ROOT, rel), encoding='utf-8').read()
    parts = html.split('<section class="page"')[1:]
    pages = []
    for i, p in enumerate(parts):
        m = re.search(r'<h2>(.*?)</h2>', p, re.S)
        title = re.sub(r'<[^>]+>', '', m.group(1)).strip() if m else '单元首页'
        pages.append((i, title, strip(p)))
    DOCS[cid] = (name, color, pages)

rows, ok, part = [], 0, 0
for sec, sname, point, kws in POINTS:
    cid = sec[0]
    name, color, pages = DOCS[cid]
    alltxt = ' '.join(txt for _, _, txt in pages)
    miss = [k for k in kws if k not in alltxt]
    df = {k: max(1, sum(1 for _, _, txt in pages if k in txt)) for k in kws}
    scored = sorted(((sum(1.0 / df[k] for k in kws if k in txt), -i, i, t) for i, t, txt in pages), reverse=True)
    hits = [(i, t) for sc, _, i, t in scored[:1]]
    if not miss:
        ok += 1; st, stxt = 'ok', '已覆盖'
    elif len(miss) == 1:
        part += 1; st, stxt = 'part', '部分覆盖'
    else:
        st, stxt = 'gap', '未覆盖'
    where = (f'第 {hits[0][0] + 1} 屏' if hits else '—')
    rows.append((sec, sname, point, st, stxt, where, hits[0][1] if hits else '', kws))

total = len(POINTS)
NEW = [
 ('1.1', '细胞分化出五类植物组织、四类动物组织', '五类植物组织、四类动物组织的名称与功能，可点选高亮'),
 ('1.2', '人的生殖系统与胚胎发育', '睾丸/卵巢、受精与植入、胎盘脐带、40 周时间轴'),
 ('1.2', '卵生、变态发育与鸟卵的结构', '完全/不完全变态、体外受精、鸟卵七部分'),
 ('1.3', '种子的结构：种皮、胚与胚乳', '菜豆与玉米种子纵切、碘液检验'),
 ('1.3', '种子萌发需要什么条件', '外界三条件、自身条件、萌发四步 + 对照实验'),
 ('1.3', '芽的发育与植物的营养繁殖', '顶芽/侧芽/花芽、顶端优势、扦插嫁接压条'),
 ('1.4', '一个细胞也是一个个体', '草履虫与衣藻结构、单细胞生物与人类'),
 ('2.1', '分子之间为什么不会散开', '引力与斥力、距离决定表现、铅柱实验'),
 ('2.3', '原子模型是怎样一步步改出来的', '道尔顿—汤姆生—卢瑟福—后续修正'),
 ('2.3', '原子得失电子就变成离子', 'Na→Na⁺、Cl→Cl⁻、离子化合物'),
 ('2.4', '质子数相同，中子数不同', '氕氘氚、相对原子质量为何常带小数'),
 ('2.4', '元素在哪里，周期表怎么读', '地壳与人体元素含量、短式周期表 1—20 号'),
 ('3.1', '怎样测出一块石头的密度', '天平测质量、量筒测体积、ρ=m/V 计算'),
 ('3.2', '热量：吸热放热有多少', '热量与单位、热平衡、温度—时间曲线'),
 ('3.3', '温度变了，性质也会变', '溶解、反应快慢、状态与体积三方面'),
 ('4.1', '地球里面是什么样', '地壳/地幔/地核、岩石圈与软流层、四圈层'),
 ('4.1', '谁在塑造地表：内力与外力', '褶皱、断层、火山地震；风化、流水、风力'),
 ('4.2', '土壤从哪里来', '岩石→碎屑→腐殖质→成熟土壤四阶段'),
 ('4.3', '根怎样吸水，茎怎样运输', '直根系/须根系、茎横切、导管与筛管'),
 ('5.1', '制造的门类与从大国到强国', '八个制造门类、设计—选材—加工—检验、三条升级路径'),
 ('5.2', '金属制品：成型与铸造', '轧/挤/拉/锻/冲 + 铸造四步'),
 ('5.2', '塑料：热塑与热固，四种成型', '两类塑料对比、模压/挤出/注射/浇铸'),
 ('5.2', '陶瓷器：六步成器，陶与瓷不同', '六步工艺与关键温度、陶与瓷三点差别'),
]
NEW_BY = {}
for sec, title, note in NEW:
    NEW_BY.setdefault(sec, []).append((title, note))

sec_colors = {c[0]: c[3] for c in CH}
trs = []
last = None
for sec, sname, point, st, stxt, where, title, kws in rows:
    span = ''
    if sec != last:
        span = f'<tr class="grp"><td colspan="5" style="border-left:4px solid {sec_colors[sec[0]]}">{sec} {sname}</td></tr>'
        last = sec
    dot = {'ok': '#2C8355', 'part': '#B97213', 'gap': '#B23A2C'}[st]
    trs.append(span + f'<tr><td class="pt">{point}</td><td>{where}</td>'
                      f'<td class="wh">{title or "—"}</td>'
                      f'<td><span class="tag" style="color:{dot};border-color:{dot}">{stxt}</span></td>'
                      f'<td class="kw">{"、".join(kws)}</td></tr>')

cards = ''.join(f'''<div class="nc"><b>{t}</b><span>{n}</span></div>''' for _, t, n in NEW)
chs = ''.join(f'<div class="cn" style="border-left:4px solid {c[3]}"><b>{c[1]}</b><span>{len(DOCS[c[0]][2])} 屏</span></div>' for c in CH)

html = f'''<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>七年级下册 章课件知识点核查</title>
<style>{PAGE_CSS}
body{{font-size:15px;line-height:1.75;}}
.kick{{color:var(--sci);font-size:13px;letter-spacing:.18em;font-weight:700;}}
h1{{font-size:34px;margin:8px 0 10px;}}
.lead{{color:var(--mut);margin:0 0 22px;}}
.stats{{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin:22px 0 8px;}}
.st{{background:var(--card);border:1px solid var(--line-soft);border-radius:18px;padding:16px 18px;box-shadow:var(--shadow);}}
.st b{{display:block;font-size:26px;color:var(--sci);}}
.st span{{color:var(--mut);font-size:13px;}}
h2{{font-size:21px;margin:34px 0 12px;padding-bottom:8px;border-bottom:1px solid var(--line);}}
.tablewrap{{overflow-x:auto;border-radius:18px;}}
table{{width:100%;border-collapse:collapse;background:var(--card);border:1px solid var(--line-soft);font-size:13.5px;}}
th,td{{padding:10px 12px;text-align:left;border-bottom:1px solid var(--line-soft);vertical-align:top;}}
th{{background:#FBF7EE;color:var(--mut);font-weight:600;white-space:nowrap;}}
tr.grp td{{background:#F8F5EC;font-weight:700;font-size:14px;}}
td.pt{{white-space:nowrap}} td.wh{{color:#4A4238}} td.kw{{color:var(--faint);font-size:12.5px}}
.tag{{display:inline-block;padding:1px 9px;border:1px solid;border-radius:20px;font-size:12px;white-space:nowrap;}}
.cns{{display:grid;grid-template-columns:repeat(5,1fr);gap:12px;margin-bottom:18px;}}
.cn{{background:var(--card);border:1px solid var(--line-soft);border-radius:18px;padding:12px 14px;box-shadow:var(--shadow);}}
.cn b{{display:block;font-size:14px;font-family:var(--serif);}} .cn span{{color:var(--mut);font-size:12.5px;}}
.ncs{{display:grid;grid-template-columns:repeat(2,1fr);gap:12px;}}
.nc{{background:var(--card);border:1px solid var(--line-soft);border-radius:18px;padding:12px 16px;box-shadow:var(--shadow);}}
.nc b{{display:block;font-size:14px;font-family:var(--serif);}} .nc span{{color:var(--mut);font-size:13px;}}
.note{{background:#FFFDF6;border:1px solid #EBD9AE;border-radius:18px;padding:14px 18px;color:#7A5E2E;font-size:13.5px;margin-top:16px;}}
@media(max-width:820px){{.stats{{grid-template-columns:repeat(2,1fr);}}.cns,.ncs{{grid-template-columns:1fr;}}h1{{font-size:27px;}}}}
</style></head><body><div class="wrap">
{crumbs('知识点核查')}
<div class="kick">浙教版 · 七年级下册 · 章级课件验收</div>
<h1>章课件知识点覆盖核查表（补齐后复核）</h1>
<p class="lead">以教材二级标题为清单，逐条在上线课件全文里检索关键术语并定位到具体屏。本轮补齐在原有 28 屏基础上新增 23 屏，五章合计 {sum(len(v[2]) for v in DOCS.values())} 屏。</p>
<div class="stats">
  <div class="st"><b>{total}</b><span>教材二级知识点</span></div>
  <div class="st"><b>{ok}</b><span>已覆盖（关键词全中）</span></div>
  <div class="st"><b>{total-ok}</b><span>待复核</span></div>
  <div class="st"><b>{sum(len(v[2]) for v in DOCS.values())}</b><span>五章课件总屏数</span></div>
</div>
<div class="cns">{chs}</div>
<h2>逐条核查（按教材顺序）</h2>
<div class="tablewrap"><table><thead><tr><th>知识点</th><th>所在屏</th><th>屏标题</th><th>状态</th><th>检索关键词</th></tr></thead>
<tbody>{''.join(trs)}</tbody></table></div>
<div class="note">核查方法：把每章课件正文（去掉脚本与样式）按屏切分，逐条检索该知识点的必备术语；术语全部出现记为“已覆盖”，并给出所在屏，便于课堂直接跳转核对。关键词只是入口，表述是否准确仍以逐屏人工复核为准。</div>
<h2>本轮新增的 23 屏</h2>
<div class="ncs">{cards}</div>
</div></body></html>'''
open(OUT, 'w', encoding='utf-8').write(html)
print('OK', OUT, os.path.getsize(OUT), 'ok=', ok, 'total=', total)
