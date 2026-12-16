# -*- coding: utf-8 -*-
"""生成《七下章级课件 知识点覆盖核查表》。"""
import os

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), '七年级下册 章课件知识点核查.html')

# 节, 教材页, [(小节, 状态, 说明)], 缺口汇总, 处置
DATA = [
    ('1.1 生物体的结构层次', 'P2', [
        ('一、细胞的分裂、生长和分化', 'part', '有分裂/生长/分化三概念，缺“遗传物质复制后平均分配、子细胞遗传物质相同”这一关键句'),
        ('二、植物体的结构层次', 'gap', '只有“细胞→组织→器官→植物体”，缺保护、输导、营养、机械、分生五类组织的名称与功能'),
        ('三、动物体的结构层次', 'part', '有“系统”层次，缺上皮、结缔、肌肉、神经四类组织'),
    ], '五类植物组织、四类动物组织均为教材重点，课件只保留“组织”一词', '新增 1 页“植物组织与动物组织”图解页'),

    ('1.2 人和动物的生殖与发育', 'P13', [
        ('一、人的生殖与发育', 'part', '有受精、胎生；缺睾丸/卵巢等生殖器官、胚胎在子宫内的发育过程、胎盘与脐带、青春期变化'),
        ('二、昆虫的生殖与发育', 'ok', '完全变态与不完全变态对比到位'),
        ('三、两栖动物的生殖与发育', 'part', '仅有“青蛙变态发育”一句，缺体外受精、幼体水生用鳃、成体两栖'),
        ('四、鸟类的生殖与发育', 'gap', '缺鸟卵结构（卵壳、卵白、卵黄、胚盘）与孵化'),
    ], '人的生殖系统与胚胎发育、鸟卵结构两处整块缺失', '新增 1 页“人的生殖系统与胚胎发育”；鸟卵并入 1 页“卵生与卵的结构”'),

    ('1.3 植物的生殖与发育', 'P22', [
        ('一、花的结构', 'ok', '花蕊、子房、胚珠齐全，并有三维模型'),
        ('二、传粉和受精', 'ok', '花粉管、双亲结合、受精过程完整'),
        ('三、种子的结构', 'gap', '缺种皮、胚（胚芽/胚轴/胚根/子叶）、胚乳，以及单子叶与双子叶的差别'),
        ('四、种子的萌发', 'gap', '缺萌发的外界条件（水、空气、适宜温度）与萌发过程'),
        ('五、植物的营养繁殖', 'ok', '扦插、嫁接、压条与形成层要点已在'),
        ('六、芽的发育', 'gap', '缺芽的结构（生长点、叶原基、芽轴）与顶端优势'),
    ], '种子与芽两块整块缺失，而“种子结构”是中考高频', '新增 2 页：“种子的结构与萌发”“芽的发育与营养繁殖”'),

    ('1.4 微生物的结构与生殖', 'P37', [
        ('一、细菌', 'part', '有原核、分裂生殖；缺荚膜、鞭毛与芽孢'),
        ('二、真菌', 'ok', '单细胞/多细胞、出芽与孢子齐全'),
        ('三、病毒', 'ok', '蛋白质外壳+遗传物质、寄主三类齐全'),
        ('四、单细胞动植物', 'gap', '缺草履虫、衣藻等单细胞生物的结构与生活'),
    ], '单细胞动植物整块缺失（教材末节）', '并入 1.4 现页加一张对比小图，或新增半页'),

    ('2.1 走进微观世界', 'P53', [
        ('一、感受分子的存在', 'ok', '一滴水的分子数、扩散引入到位'),
        ('二、分子之间存在空隙', 'ok', '水+酒精、气体压缩两个证据齐全'),
        ('三、分子处在不停的运动中', 'ok', '扩散与温度关系齐全'),
        ('四、分子之间的引力和斥力', 'gap', '整节未出现“引力/斥力”，缺“既有引力又有斥力、距离决定表现”'),
    ], '分子间作用力整块缺失，是解释“为什么分子不散开”的关键', '新增 1 页“分子间的引力与斥力”（配铁丝、水滴、破镜难圆三例）'),

    ('2.2 建构分子模型', 'P60', [
        ('一、模型与符号', 'part', '讲了模型的建构与局限，缺“符号”为什么必要（H₂O 的抽象表示）'),
        ('二、分子模型', 'ok', '球棍模型、颜色与大小约定齐全'),
        ('三、水分子的构成', 'ok', '氢氧原子个数与键角齐全'),
    ], '仅“符号”一层偏薄，不影响主线', '在现有卡片补一句“符号是模型的极简写法”即可'),

    ('2.3 建构原子模型', 'P65', [
        ('一、原子结构模型的建立过程', 'gap', '缺汤姆孙“西瓜模型”→卢瑟福“核式模型”的科学史线索'),
        ('二、原子的构成', 'ok', '质子、中子、电子与数量关系完整'),
        ('三、相对原子质量', 'ok', '质子数+中子数、相对原子质量概念齐全'),
        ('四、离子', 'gap', '整节未出现“离子”，缺得失电子带电荷、Na⁺/Cl⁻ 的形成'),
    ], '科学史与离子两块缺失，离子直接关系到第二章后段与化学式', '新增 1 页“模型是怎样改出来的 + 离子的形成”'),

    ('2.4 探究物质组成的奥秘', 'P73', [
        ('一、认识元素概念', 'ok', '质子数决定元素种类，讲清“只讲种类不讲个数”'),
        ('二、同位素', 'gap', '缺质子数相同、中子数不同的原子（如氢的三种）'),
        ('三、元素分布', 'gap', '缺地壳中含量前几位元素（氧、硅、铝、铁）与人体元素'),
        ('四、元素符号', 'ok', '书写规则与两层含义齐全'),
        ('五、探索元素周期表', 'gap', '缺周期表的行列意义与“同一周期/同一族”'),
    ], '五节中三节未覆盖，本章最严重的一处', '新增 1 页“同位素·元素分布·元素周期表”，并把这节扩为 2 屏'),

    ('2.5 用化学式表示物质', 'P82', [
        ('一、化学式', 'ok', '四层含义、数字位置区分齐全'),
        ('二、化合价', 'ok', '代数和为零、由化合价写化学式齐全'),
        ('三、相对分子质量', 'ok', '计算与元素质量比齐全'),
    ], '无整块缺失；单质化学式的写法（Fe、O₂、He）可再点一句', '基本完整，可不动'),

    ('3.1 质量和密度', 'P93', [
        ('一、质量', 'ok', '概念、单位、不随形状状态位置改变齐全'),
        ('二、质量的测量', 'ok', '天平使用步骤、左物右码、读数齐全'),
        ('三、密度', 'ok', 'ρ=m/V、单位换算齐全；密度鉴别物质的应用可再举一例'),
    ], '无整块缺失', '可不动，最多补一句“密度是鉴别物质的依据”'),

    ('3.2 物态变化', 'P105', [
        ('一、物质的三态', 'ok', '三态特征已在矩阵页呈现'),
        ('二、热与热量', 'gap', '整节未出现“热量、焦耳、热传递”，缺“吸热放热如何量度、热从高温传向低温”'),
        ('三、熔化与凝固', 'ok', '熔点、晶体熔化温度不变齐全'),
        ('四、汽化和液化', 'ok', '蒸发、沸腾、液化两法齐全'),
        ('五、升华和凝华', 'ok', '干冰、霜、雾凇例子齐全'),
    ], '“热与热量”整节缺失，导致“吸热/放热”只有方向没有量', '新增 1 页“热量与热传递”（焦耳、温度变化、生活例子）'),

    ('3.3 物质的变化与性质', 'P127', [
        ('一、物质的变化', 'ok', '物理/化学变化与判断依据齐全'),
        ('二、物质的性质', 'ok', '两类性质区分齐全'),
        ('三、温度对物质性质的影响', 'gap', '缺温度改变溶解性、反应速率、状态等性质'),
        ('四、探索物质变化和性质的方法', 'part', '有探究活动，但未点明“观察—对比—控制变量—归纳”的方法体系'),
    ], '温度对性质的影响整块缺失', '新增半页并入现页：温度影响三例 + 方法小结条'),

    ('4.1 探索地球表面', 'P137', [
        ('一、地球的结构', 'gap', '缺地壳、地幔、地核三层结构与岩石圈'),
        ('二、地形和地形图', 'part', '等高线讲透，但缺五种基本地形（平原、高原、山地、丘陵、盆地）与图例'),
        ('三、地形的变化', 'gap', '缺内力作用（地壳运动、火山地震）与外力作用（风化、流水、风力）'),
    ], '整节只做了“等高线”，地球内部与地形变化两块缺失', '新增 2 页：“地球的内部结构”“地形的变化：内力与外力”'),

    ('4.2 土壤的结构和质地', 'P145', [
        ('一、土壤的形成', 'gap', '缺岩石风化→成土过程与成土时间'),
        ('二、土壤的成分', 'ok', '矿物质、腐殖质、水、空气齐全'),
        ('三、土壤的结构', 'ok', '团粒结构与保水通气齐全'),
        ('四、土壤的质地', 'ok', '砂土、壤土、黏土与渗水性齐全'),
    ], '“土壤的形成”整块缺失', '新增半页并入现页顶部：风化与成土过程一条时间线'),

    ('4.3 土壤与植物生长', 'P155', [
        ('一、植物的根系', 'gap', '缺直根系与须根系的区别、根尖分区'),
        ('二、根的吸水和失水', 'ok', '根毛区吸水、烧苗原理齐全'),
        ('三、植物生长需要无机盐', 'ok', '氮磷钾与施肥要点齐全'),
        ('四、植物的茎', 'gap', '缺茎的结构（树皮、木质部、髓）'),
        ('五、物质的运输', 'gap', '缺导管运水与无机盐、筛管运有机物'),
    ], '五节里三节缺失，且“导管/筛管”是必考', '新增 1 页“根、茎与物质的运输”'),

    ('4.4 保护土壤', 'P167', [
        ('一、土壤的价值', 'ok', '农业、生态价值已有'),
        ('二、土壤的污染与流失', 'ok', '水土流失、污染来源齐全'),
        ('三、土壤的保护与治理', 'ok', '工程、生物、管理三类措施齐全'),
    ], '无整块缺失', '可不动'),

    ('5.1 走进制造', 'P181', [
        ('一、物品的制造', 'part', '有制造定义与流程，缺制造门类（电子、汽车、纺织等）'),
        ('二、现代制造技术与工程', 'ok', '减材/等材/增材、3D 打印齐全'),
        ('三、从制造大国迈向制造强国', 'gap', '整节缺失，缺我国制造业现状与“智造”升级'),
    ], '制造门类与制造强国两块偏薄', '并入现页一条“门类清单”，新增半页“从制造大国到制造强国”'),

    ('5.2 我们一起来制造', 'P187', [
        ('一、金属制品的制造', 'gap', '缺铸造、锻造、切削等金属加工工艺'),
        ('二、塑料品的制造', 'gap', '缺注塑、挤出、吹塑等成型工艺'),
        ('三、陶瓷器的制造', 'gap', '缺成型、干燥、烧结工艺'),
    ], '教材按“材料—工艺”组织，课件改成了“工程设计流程”，属于结构性偏离', '重做本节：新增 2 页分别讲金属/塑料/陶瓷制造，工程流程降为方法页'),
]

STATE = {'ok': ('已覆盖', '#2C8355', '#EAF6F0'),
         'part': ('部分覆盖', '#B97213', '#FCF3E4'),
         'gap': ('未覆盖', '#A8402D', '#FBEDEA')}

rows = []
stat = {'ok': 0, 'part': 0, 'gap': 0}
for sec, page, subs, gap, fix in DATA:
    for _, st, _ in subs:
        stat[st] += 1
    items = ''.join(
        f'<li><span class="dot" style="background:{STATE[st][1]}"></span><b>{name}</b>'
        f'<em style="color:{STATE[st][1]}">{STATE[st][0]}</em><span class="d">{desc}</span></li>'
        for name, st, desc in subs)
    rows.append(f'''<tr>
      <th scope="row"><b>{sec}</b><span class="pg">教材 {page}</span></th>
      <td><ul class="subs">{items}</ul></td>
      <td class="gap">{gap}</td>
      <td class="fix">{fix}</td>
    </tr>''')

total = sum(stat.values())

html = f'''<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>章级课件知识点核查 · 七年级下册科学</title>
<style>
:root{{--ink:#211C16;--ink2:#5A4E3E;--ink3:#8C7E68;--line:#D8C8AE;--red:#A8402D;--bronze:#A9793F;
--serif:"Noto Serif CJK SC","Songti SC","SimSun",serif;--sans:"PingFang SC","Microsoft YaHei","Noto Sans CJK SC",sans-serif;--num:"Georgia",serif;}}
*{{box-sizing:border-box;}}
body{{margin:0;background:linear-gradient(180deg,#F7F0E3,#EDE2CE 72%,#E7D9C1);color:var(--ink);font-family:var(--sans);}}
.wrap{{max-width:1180px;margin:0 auto;padding:42px 30px 64px;}}
.eyebrow{{font-size:12px;letter-spacing:3px;color:var(--red);display:flex;align-items:center;gap:12px;}}
.eyebrow::before{{content:"";width:34px;height:1px;background:var(--red);}}
h1{{font-family:var(--serif);font-size:46px;margin:16px 0 12px;letter-spacing:1.5px;line-height:1.15;}}
h1 em{{font-style:normal;color:var(--red);}}
.lead{{font-size:14.5px;line-height:1.9;color:var(--ink2);max-width:820px;margin:0;}}
.stats{{display:flex;gap:40px;margin:24px 0 6px;padding:16px 0;border-top:1px solid rgba(122,96,60,.22);border-bottom:1px solid rgba(122,96,60,.22);flex-wrap:wrap;}}
.stats b{{display:block;font-family:var(--num);font-size:28px;line-height:1;}}
.stats span{{display:block;font-size:11px;color:var(--ink3);margin-top:6px;letter-spacing:.5px;}}
table{{width:100%;border-collapse:collapse;margin-top:22px;background:rgba(255,251,242,.6);border:1px solid rgba(122,96,60,.22);border-radius:10px;overflow:hidden;}}
thead th{{background:#241D15;color:#F1E3C9;font-size:12px;letter-spacing:1px;text-align:left;padding:11px 12px;font-weight:600;}}
tbody th,tbody td{{border-top:1px solid rgba(122,96,60,.18);padding:12px;vertical-align:top;font-size:12.5px;line-height:1.7;}}
tbody th{{width:172px;text-align:left;background:rgba(255,251,242,.75);}}
tbody th b{{font-family:var(--serif);font-size:14px;display:block;}}
tbody th .pg{{display:block;font-size:10.5px;color:var(--ink3);margin-top:4px;font-family:var(--num);}}
ul.subs{{margin:0;padding:0;list-style:none;}}
ul.subs li{{display:grid;grid-template-columns:10px 1fr auto;gap:8px;align-items:baseline;padding:3px 0;}}
ul.subs .dot{{width:7px;height:7px;border-radius:50%;transform:translateY(-1px);}}
ul.subs b{{font-weight:600;font-size:12.5px;}}
ul.subs em{{font-style:normal;font-size:10.5px;white-space:nowrap;}}
ul.subs .d{{grid-column:2 / -1;font-size:11px;color:var(--ink3);line-height:1.55;}}
td.gap{{width:196px;color:#7A2A1E;font-size:11.5px;}}
td.fix{{width:232px;font-size:11.5px;color:var(--ink2);}}
.legend{{display:flex;gap:18px;margin-top:14px;font-size:11.5px;color:var(--ink3);flex-wrap:wrap;}}
.legend i{{display:inline-block;width:8px;height:8px;border-radius:50%;margin-right:6px;}}
.plan{{margin-top:34px;background:rgba(255,251,242,.72);border:1px solid rgba(122,96,60,.24);border-radius:12px;padding:20px 22px;}}
.plan h2{{font-family:var(--serif);font-size:24px;margin:0 0 10px;letter-spacing:.5px;}}
.plan p{{font-size:13px;color:var(--ink2);line-height:1.9;margin:0 0 10px;}}
.plan ol{{margin:0;padding-left:20px;font-size:13px;line-height:2;color:var(--ink2);}}
.plan b{{color:var(--ink);}}
.foot{{margin-top:26px;font-size:11.5px;color:var(--ink3);line-height:1.9;border-top:1px solid rgba(122,96,60,.2);padding-top:14px;}}
@media(max-width:820px){{
 table,thead,tbody,tbody th,tbody td{{display:block;width:auto;}}
 thead{{display:none;}}
 tbody th{{background:#EFE4D0;border-radius:8px 8px 0 0;}}
 tbody td{{border-top:none;}}
}}
</style></head>
<body><div class="wrap">
  <div class="eyebrow">浙 教 版 · 七 年 级 下 册 · 章 级 课 件</div>
  <h1>知识点覆盖核查<br><em>{stat['gap']} 处未覆盖 · {stat['part']} 处压缩</em></h1>
  <p class="lead">以教材目录的二级标题为清单，逐条比对五章课件（共 28 屏）的实际内容。判定标准：小节有独立卡片且要点齐全记为“已覆盖”；有卡片但缺关键要点记为“部分覆盖”；整节无对应内容记为“未覆盖”。</p>
  <div class="stats">
    <div><b>{total}</b><span>教材二级知识点</span></div>
    <div><b style="color:#2C8355">{stat['ok']}</b><span>已覆盖</span></div>
    <div><b style="color:#B97213">{stat['part']}</b><span>部分覆盖</span></div>
    <div><b style="color:#A8402D">{stat['gap']}</b><span>未覆盖</span></div>
    <div><b>{round(stat['ok']/total*100)}%</b><span>完整覆盖率</span></div>
  </div>
  <div class="legend">
    <span><i style="background:#2C8355"></i>已覆盖</span>
    <span><i style="background:#B97213"></i>部分覆盖：有卡片，缺关键要点</span>
    <span><i style="background:#A8402D"></i>未覆盖：整节没有对应内容</span>
  </div>
  <table>
    <thead><tr><th>课时</th><th>教材二级知识点与覆盖判定</th><th>缺口</th><th>建议处置</th></tr></thead>
    <tbody>
{''.join(rows)}
    </tbody>
  </table>

  <div class="plan">
    <h2>补齐方案（按优先级）</h2>
    <p>结论：五章课件是“每节一屏、三张知识卡”的骨架版，主线与考点密集处扎实，但教材中偏描述性、偏过程性的小节被压缩或省去。建议分两批补，章课件由 28 屏扩到约 40 屏。</p>
    <ol>
      <li><b>第一批（必补，9 页）</b>：2.4 同位素·元素分布·周期表；2.1 分子间引力与斥力；2.3 原子模型演进与离子；3.2 热量与热传递；4.1 地球内部结构、地形的变化；4.3 根·茎·物质运输；5.2 金属/塑料/陶瓷制造（2 页）。这些是整节缺失且属高频考点。</li>
      <li><b>第二批（建议补，4 页）</b>：1.1 植物与动物组织；1.2 人的生殖系统与鸟卵；1.3 种子结构与萌发、芽的发育；1.4 单细胞动植物。</li>
      <li><b>第三批（并入现有页，不增页）</b>：4.2 土壤形成、5.1 制造门类与制造强国、3.3 温度对性质的影响、2.2 “符号”一句，均在现有卡片下补一条要点或提示条即可。</li>
    </ol>
    <p style="margin-top:12px">同步说明：18 个单课时课件按同一套内容压缩，缺口与章课件一致；补页时两套一起改，避免章、课两级内容不一致。</p>
  </div>

  <div class="foot">
    核查依据：《科学 七年级下册（浙教版 2025 春）》正文 207 页，按各节“一、二、三……”二级标题逐条比对；判定以课件实际文字为准，不含仅出现在考点条中的关键词。
  </div>
</div></body></html>'''

open(OUT, 'w').write(html)
print('OK', OUT, round(os.path.getsize(OUT) / 1024, 1), 'KB', stat, 'total', total)