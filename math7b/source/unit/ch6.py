# -*- coding: utf-8 -*-
import os
TITLE = '第6章 数据与统计图表 · 互动课件'
OUT = '第6章 数据与统计图表互动课件.html'
CSS = '''
  /* 第 6 章 */
'''

HTML = r'''
<div class="nav">
  <div class="brand">
    <div class="logo">图</div>
    <div><b>第 6 章 数据与统计图表</b><small>浙教版 · 七年级下册</small></div>
  </div>
  <div class="tabs many" id="tabs">
    <button data-p="0">章节首页</button>
    <button data-p="1">收集与整理</button>
    <button data-p="2">统计表</button>
    <button data-p="3">全面与抽样</button>
    <button data-p="4">样本代表性</button>
    <button data-p="5">条形统计图</button>
    <button data-p="6">折线统计图</button>
    <button data-p="7">扇形统计图</button>
    <button data-p="8">频数与频率</button>
    <button data-p="9">频率应用</button>
    <button data-p="10">频数直方图</button>
    <button data-p="11">探究与阅读</button>
    <button data-p="12">考点测评</button>
    <button data-p="13">小结作业</button>
  </div>
  <div class="pager">
    <button id="pg-prev" aria-label="上一页">‹</button>
    <span id="pg-now">1 / 14</span>
    <button id="pg-next" aria-label="下一页">›</button>
    <button id="pg-full" aria-label="全屏" style="font-size:13px;padding:0 10px;">全屏</button>
  </div>
</div>

<!-- ================= 00 章节首页 ================= -->
<section class="page on" id="p0">
  <div class="cover">
    <div class="cover-left">
      <div class="eyebrow">浙教版 · 2025 春版 · 七年级下册</div>
      <div class="cover-ch">第 6 章</div>
      <h1>数据与<em>统计图表</em></h1>
      <div class="cover-sub">要了解一个地区鸟类的生存情况，就要收集不同时期各种鸟类的栖息数据；新生儿的体重大多在哪一个范围？体重在 3 千克以下的占多少？——本章学习<b>数据的收集与整理</b>、<b>抽样</b>、<b>频数和频率</b>以及<b>统计图表</b>。</div>
      <div class="cover-sub" style="margin-top:6px;font-size:18px;color:var(--ink3);">用统计表和条形、折线、扇形统计图、频数直方图描述数据，从数据中发现规律，用样本估计总体。</div>
      <div class="stats">
        <div class="stat"><b>5</b><span>节内容<br>6.1 — 6.5</span></div>
        <div class="stat"><b>4</b><span>种统计图<br>条形 · 折线 · 扇形 · 直方图</span></div>
        <div class="stat"><b>2</b><span>个核心概念<br>频数 · 频率</span></div>
        <div class="stat"><b>2</b><span>类调查方式<br>全面调查 · 抽样调查</span></div>
      </div>
      <div class="cover-btns">
        <button data-go="1">开始：数据的收集与整理</button>
        <button data-go="5">直达：统计图</button>
        <button data-go="12">测评：考点自测</button>
      </div>
    </div>
    <div class="hero-frame">
      <img src="@image:img/hero6.jpg" alt="统计图纸与算盘的水彩插画">
      <div class="hero-tags"><span>收集</span><span>整理</span><span>描述</span><span>分析</span></div>
      <div class="hero-caption"><b>用数据说话</b>条形、折线、扇形与频数直方图，把杂乱的数据变成看得见的规律。收集 → 整理 → 描述 → 分析，这是统计的基本路径。<em>AI 生成示意图，非实景照片</em></div>
    </div>
  </div>
</section>

<!-- ================= 01 数据的收集与整理 ================= -->
<section class="page" id="p1">
  <div class="bar">
    <span class="mark"></span><h2>数据的收集与整理</h2>
    <span class="desc">收集数据 → 整理数据 → 分析数据：从数据中获取信息</span>
    <div class="acts"><span class="chip">6.1 节 · <b>数据的收集与整理</b></span><span class="chip">点选：收集步骤 / 划记法</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>要了解西溪湿地的鸟类，需要收集哪些数据？怎样记录？</h3>
        <div class="seg" data-state="p1" id="p1-seg">
          <button data-v="0" class="on">① 收集数据的步骤</button>
          <button data-v="1">② 划记法 · 观鸟记录</button>
        </div>
      </div>
      <svg id="p1-svg" aria-label="收集数据的步骤与划记法"></svg>
      <div class="stage-foot" id="p1-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>收集数据的步骤</h3><span class="sub">收集阶段</span></div>
        <div class="law">
          <div class="law-item"><b>①</b><span>明确收集数据的<b>目的、对象和范围</b>。</span></div>
          <div class="law-item"><b>②</b><span>选择手段与途径：<b>直接</b>（观察、测量、调查、实验）或<b>间接</b>（查阅资料）。</span></div>
          <div class="law-item"><b>③</b><span>设计或选择记录工具：表格、划记法等。</span></div>
        </div>
        <div class="mini-note">原始数据往往需要整理、分析，从中寻找规律，才能发现有用的信息。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>划记法</h3><span class="sub">记录数据</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>用画“<b>正</b>”字的方法记录：“正”字的每一划代表一个或一次。</span></div>
          <div class="law-item"><b>·</b><span>正＝5 划；“正一”表示共出现 6 次。</span></div>
          <div class="law-item"><b>·</b><span>表 6-1 共记录西溪湿地 9 种鸟、44 次观察。</span></div>
        </div>
        <div class="mini-note">整理数据：将数据<b>分类、排序</b>，再用统计表简洁明了地表达。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>做一做 · 身高与臂展</h3><span class="sub">教材做一做第 2 题</span></div>
        <p>选出男、女生各 5 名，测量臂展并记录整理。比较每名同学的身高与臂展，你发现了什么？</p>
        <div class="ans hide" id="p1-ans">用表格记录：序号、性别、身高/cm、臂展/cm，按性别分组、排序。一般人的臂展与身高比较接近（臂展≈身高），高个子同学的臂展通常也较长。</div>
        <button class="reveal" data-show="#p1-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 02 整理数据与统计表 ================= -->
<section class="page" id="p2">
  <div class="bar">
    <span class="mark"></span><h2>整理数据与统计表</h2>
    <span class="desc">分类、排序让数据有序；统计表让数据一目了然</span>
    <div class="acts"><span class="chip">6.1 节 · <b>例 1 · 例 2</b></span><span class="chip">点选：例 1 / 例 2</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>整理数据：分类、排序；表达数据：统计表</h3>
        <div class="seg" data-state="p2" id="p2-seg">
          <button data-v="0" class="on">① 例 1 · 20 名学生的身高</button>
          <button data-v="1">② 例 2 · 双向统计表</button>
        </div>
      </div>
      <svg id="p2-svg" aria-label="整理数据与统计表"></svg>
      <div class="stage-foot" id="p2-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>整理数据</h3><span class="sub">分类 · 排序</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>原始数据往往需要<b>整理、分析</b>，才能发现有用的信息。</span></div>
          <div class="law-item"><b>·</b><span>将数据<b>分类、排序</b>是整理数据的常用方法。</span></div>
          <div class="law-item"><b>·</b><span>经过整理的数据可用<b>统计表</b>简洁明了地表达。</span></div>
        </div>
        <div class="mini-note">例 1：按男、女生分类，再按从小到大排序，男、女生的身高就容易比较。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>统计表</h3><span class="sub">单向 · 双向</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>统计表由表头、标目和数据组成，要注明<b>名称和单位</b>。</span></div>
          <div class="law-item"><b>·</b><span><b>单向表</b>：只按一个类型分组，如表 6-3（男、女生身高）。</span></div>
          <div class="law-item"><b>·</b><span><b>双向表</b>：两个类型交叉，纵向体重、横向活动（表 6-4）。</span></div>
        </div>
        <div class="mini-note">设计统计表前先想清：要反映哪几个类型？横向、纵向各放什么？</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>做一做 · 比较身高</h3><span class="sub">教材做一做第 1 题</span></div>
        <p>身高在 155 cm 以上的男、女生各占百分之几？160 cm 以上呢？</p>
        <div class="ans hide" id="p2-ans">155 cm 以上：男生 8 人占 80%，女生 6 人占 60%；<br>160 cm 以上：男生 6 人占 60%，女生 3 人占 30%。<br>结论：男生身高整体高于女生。</div>
        <button class="reveal" data-show="#p2-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 03 全面调查与抽样调查 ================= -->
<section class="page" id="p3">
  <div class="bar">
    <span class="mark"></span><h2>全面调查与抽样调查</h2>
    <span class="desc">总体 · 个体 · 样本 · 样本容量</span>
    <div class="acts"><span class="chip">6.1 节 · <b>两种调查方式</b></span><span class="chip">点选：三种方案 / 概念 / 四个名称</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>要了解全国初中生的视力情况，用哪一种调查方法比较合适？</h3>
        <div class="seg" data-state="p3" id="p3-seg">
          <button data-v="0" class="on">① 三种方案</button>
          <button data-v="1">② 全面调查与抽样调查</button>
          <button data-v="2">③ 总体 · 个体 · 样本</button>
        </div>
      </div>
      <svg id="p3-svg" aria-label="全面调查与抽样调查"></svg>
      <div class="stage-foot" id="p3-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>全面调查</h3><span class="sub">population</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>对<b>所有</b>的考察对象作调查，叫作<i>全面调查</i>。</span></div>
          <div class="law-item"><b>·</b><span>例：国家的人口普查是全面调查。</span></div>
          <div class="law-item"><b>·</b><span>适用：对象数量少、要求结果准确、意义重大。</span></div>
        </div>
        <div class="mini-note">全面调查结果较准确，但费时、费力、成本高。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>抽样调查</h3><span class="sub">sampling survey</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>从所有对象中<b>抽取一部分</b>作调查分析，就是<i>抽样调查</i>。</span></div>
          <div class="law-item"><b>·</b><span>适用：不方便、不可能或不必要全面调查时。</span></div>
          <div class="law-item"><b>·</b><span>优点：省时省力；灯管寿命等破坏性检验必须抽样。</span></div>
        </div>
        <div class="mini-note">抽样调查的关键：样本要有代表性，样本容量要合适。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>辨一辨 · 全面还是抽样</h3><span class="sub">作业题 A 组第 1 题</span></div>
        <p>① 检测一批灯管的使用寿命；② 了解居民对废电池的处理情况；③ 了解初中生的主要娱乐方式；④ 对退休职工进行健康检查。</p>
        <div class="ans hide" id="p3-ans">① 抽样调查（破坏性检验，不能全面检测）；② 抽样调查（人数多）；③ 抽样调查（范围广）；④ 全面调查（人数有限，健康检查要求准确）。</div>
        <button class="reveal" data-show="#p3-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 04 抽样的代表性 ================= -->
<section class="page" id="p4">
  <div class="bar">
    <span class="mark"></span><h2>抽样的代表性</h2>
    <span class="desc">样本中的个体要有代表性，样本容量要合适</span>
    <div class="acts"><span class="chip">6.1 节 · <b>例 3 · 简单随机抽样</b></span><span class="chip">点选：例 3 / 简单随机抽样 / 合作学习</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>怎样的样本才能反映总体的情况？</h3>
        <div class="seg" data-state="p4" id="p4-seg">
          <button data-v="0" class="on">① 例 3 · 越剧调查</button>
          <button data-v="1">② 简单随机抽样</button>
          <button data-v="2">③ 合作学习 · 抽答卷</button>
        </div>
      </div>
      <svg id="p4-svg" aria-label="抽样的代表性与简单随机抽样"></svg>
      <div class="stage-foot" id="p4-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>样本要有代表性</h3><span class="sub">抽样注意</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>样本中的个体要有<b>代表性</b>，样本容量要合适。</span></div>
          <div class="law-item"><b>·</b><span>只调查一所中学、只调查七年级：对象单一，缺乏代表性。</span></div>
          <div class="law-item"><b>·</b><span>改进：校门口随机询问，或随机选学号。</span></div>
        </div>
        <div class="mini-note">例 3：不同年级的学生在年龄、兴趣爱好等方面都有差异。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>简单随机抽样</h3><span class="sub">simple random sampling</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>抽样时，如果<b>每一个个体被抽到的机会都相等</b>，这样的抽样方法叫作<i>简单随机抽样</i>。</span></div>
          <div class="law-item"><b>·</b><span>例：10 名学生的名字写在相同纸条上，搅匀后任抽 1 张。</span></div>
          <div class="law-item"><b>·</b><span>每名学生被抽到的机会都是 1/10。</span></div>
        </div>
        <div class="mini-note">简单随机抽样是最基本、最常用的抽样方法。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>谁的抽样比较好</h3><span class="sub">教材课内练习</span></div>
        <p>小慧访问 50 名女生，小聪访问 50 名男生；小明访问 24 名男生和 24 名女生，其中七、八、九年级的男、女生各 8 名。谁的抽样方法比较好？为什么？</p>
        <div class="ans hide" id="p4-ans">小明较好：兼顾了男、女生和三个年级，样本分布均衡、有代表性；小慧只取女生、小聪只取男生，都片面。</div>
        <button class="reveal" data-show="#p4-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 05 条形统计图 ================= -->
<section class="page" id="p5">
  <div class="bar">
    <span class="mark"></span><h2>条形统计图</h2>
    <span class="desc">两条互相垂直的数轴 + 若干长方形：长方形的高表示数据</span>
    <div class="acts"><span class="chip">6.2 节 · <b>条形统计图</b></span><span class="chip">点选：四个直辖市 / 基因数量</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>根据统计表画出条形统计图：高表示数据，别忘写图名</h3><span class="sub">点选一组数据，读出图中的信息</span></div>
      <svg id="p5-svg" aria-label="条形统计图"></svg>
      <div class="num-chips" data-state="p5" id="p5-chips">
        <button data-v="0" class="on">四个直辖市的人口（例 1）</button>
        <button data-v="1">几种生物的基因数量（做一做）</button>
      </div>
      <div class="stage-foot" id="p5-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>条形统计图</h3><span class="sub">bar graph</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>条形统计图一般由两条<b>互相垂直的数轴</b>和若干<b>长方形</b>组成。</span></div>
          <div class="law-item"><b>·</b><span>两条数轴分别表示两个不同类别的标目。</span></div>
          <div class="law-item"><b>·</b><span>长方形的高表示其中一个标目的<b>数据</b>。</span></div>
        </div>
        <div class="mini-note">条形统计图便于比较各组数据的大小。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>画条形统计图的步骤</h3><span class="sub">从表到图</span></div>
        <div class="law">
          <div class="law-item"><b>①</b><span>列出统计表。</span></div>
          <div class="law-item"><b>②</b><span>画两条互相垂直的数轴，标明标目和单位。</span></div>
          <div class="law-item"><b>③</b><span>画出长方形，高表示数据，并标出数据。</span></div>
          <div class="law-item"><b>④</b><span>写上统计图的名称。</span></div>
        </div>
        <div class="mini-note">画统计图时要写上统计图的名称。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>读图 · 基因数量</h3><span class="sub">教材做一做</span></div>
        <p>稻米 50 000、人类 25 000、拟南芥 25 500、蠕虫 17 800、果蝇 13 600、流感病毒 1 750（个）。从图中你能获得哪些信息？</p>
        <div class="ans hide" id="p5-ans">稻米基因数量最多（50 000 个），流感病毒最少（1 750 个）；人类与拟南芥接近；稻米基因数约为流感病毒的 28.6 倍。</div>
        <button class="reveal" data-show="#p5-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 06 折线统计图 ================= -->
<section class="page" id="p6">
  <div class="bar">
    <span class="mark"></span><h2>折线统计图</h2>
    <span class="desc">折线反映数据变化的趋势和若干组数据之间的关系</span>
    <div class="acts"><span class="chip">6.2 节 · <b>折线统计图 · 趋势图</b></span><span class="chip">点选：画折线图 / 读增长率</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>某汽车厂 2022 年 1～6 月新能源车产量：折线越陡，变化越快</h3>
        <div class="seg" data-state="p6" id="p6-seg">
          <button data-v="0" class="on">① 例 2 · 画折线统计图</button>
          <button data-v="1">② 增长率与趋势图</button>
        </div>
      </div>
      <svg id="p6-svg" aria-label="折线统计图与趋势图"></svg>
      <div class="stage-foot" id="p6-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>折线统计图</h3><span class="sub">line graph</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>由两条代表不同标目的数轴和折线组成。</span></div>
          <div class="law-item"><b>·</b><span>折线上被线段连接的各点同时反映不同的标目。</span></div>
          <div class="law-item"><b>·</b><span>能直观反映数据变化的<b>趋势</b>和若干组数据之间的相互关系。</span></div>
        </div>
        <div class="mini-note">折线越陡，相邻两个时期的变化越大。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>例 2 · 新能源车产量</h3><span class="sub">教材例 2</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>2 月至 3 月间线段最陡，增长最快：(10.67－8.91)÷8.91≈19.8%。</span></div>
          <div class="law-item"><b>·</b><span>第一季度 28.75 万辆，第二季度 35.04 万辆。</span></div>
          <div class="law-item"><b>·</b><span>第二季度比第一季度：(35.04－28.75)÷28.75≈21.9%。</span></div>
        </div>
        <div class="mini-note">增长率＝增长量÷基期量；先找准“比谁增长”。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>趋势图</h3><span class="sub">教材图 6-7</span></div>
        <p>什么是趋势图？它有什么作用？</p>
        <div class="ans hide" id="p6-ans">在折线图的基础上（或在描出各点之后），画一条尽可能与比较多的点靠近的直线或曲线，整体描述这组数据随时间变化的趋势，这样的图叫作趋势图。它能更直观地反映数据的变化趋势。</div>
        <button class="reveal" data-show="#p6-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 07 扇形统计图 ================= -->
<section class="page" id="p7">
  <div class="bar">
    <span class="mark"></span><h2>扇形统计图</h2>
    <span class="desc">圆心角＝360°×百分比：直观反映各部分在总体中所占的比例</span>
    <div class="acts"><span class="chip">6.3 节 · <b>扇形统计图</b></span><span class="chip">点选：快餐 / 天气 / 兴趣小组</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>用圆和扇形表示总体与各部分的数据</h3>
        <div class="seg" data-state="p7" id="p7-seg">
          <button data-v="0" class="on">① 合作学习 · 快餐营养成分</button>
          <button data-v="1">② 例 · 天气情况</button>
          <button data-v="2">③ 做一做 · 兴趣小组</button>
        </div>
      </div>
      <svg id="p7-svg" aria-label="扇形统计图"></svg>
      <div class="stage-foot" id="p7-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>扇形统计图</h3><span class="sub">pie chart</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>用圆和扇形分别表示关于<b>总体</b>和各个<b>组成部分</b>的数据。</span></div>
          <div class="law-item"><b>·</b><span>扇形越大，该部分在总体中所占的比例越大。</span></div>
          <div class="law-item"><b>·</b><span>特点：能直观地反映各部分在总体中所占的<b>比例</b>。</span></div>
        </div>
        <div class="mini-note">各扇形的百分比之和为 100%，各圆心角之和为 360°。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>绘制扇形统计图的步骤</h3><span class="sub">画 · 算 · 画 · 注</span></div>
        <div class="law">
          <div class="law-item"><b>①</b><span>画一个圆。</span></div>
          <div class="law-item"><b>②</b><span>按各组成部分所占的比例，算出各扇形<b>圆心角</b>的度数。</span></div>
          <div class="law-item"><b>③</b><span>按圆心角画出扇形，并注明相应的百分比。</span></div>
          <div class="law-item"><b>④</b><span>名称注在图上，或用图例表明。</span></div>
        </div>
        <div class="mini-note">圆心角＝360°×该部分所占的百分比。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>算一算 · 圆心角</h3><span class="sub">扇形统计图的计算</span></div>
        <p>某班 40 名学生中，参加体育兴趣小组的有 24 人。在扇形统计图中，表示体育小组的扇形圆心角是多少度？</p>
        <div class="ans hide" id="p7-ans">24÷40＝60%，360°×60%＝216°。<br>答：表示体育小组的扇形圆心角是 216°。</div>
        <button class="reveal" data-show="#p7-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 08 频数与频率 ================= -->
<section class="page" id="p8">
  <div class="bar">
    <span class="mark"></span><h2>频数与频率</h2>
    <span class="desc">分组、组距、频数表：了解数据的分布情况</span>
    <div class="acts"><span class="chip">6.4 节 · <b>频数 · 频数表</b></span><span class="chip">点选：新生儿体重 / 列频数表的步骤</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>20 名新生儿的体重：数据落在各小组内的个数就是频数</h3>
        <div class="seg" data-state="p8" id="p8-seg">
          <button data-v="0" class="on">① 新生儿体重频数表</button>
          <button data-v="1">② 列频数表的步骤</button>
        </div>
      </div>
      <svg id="p8-svg" aria-label="频数表与列频数表的步骤"></svg>
      <div class="stage-foot" id="p8-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>频数</h3><span class="sub">frequency</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>数据分组后<b>落在各小组内的数据个数</b>，叫作这一小组的<i>频数</i>。</span></div>
          <div class="law-item"><b>·</b><span>反映数据分布情况的统计表叫作<i>频数表</i>（频数统计表）。</span></div>
          <div class="law-item"><b>·</b><span>按类别分组时，频数就是各类事件发生的次数。</span></div>
        </div>
        <div class="mini-note">各组频数之和等于数据总数：2＋7＋6＋2＋2＋1＝20。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>组距与组数</h3><span class="sub">分组的两把尺</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span><b>组距</b>：每一组后一个边界值与前一个边界值之差，各组组距相等。</span></div>
          <div class="law-item"><b>·</b><span><b>组数</b>：取大于 (最大值－最小值)÷组距 的最小整数。</span></div>
          <div class="law-item"><b>·</b><span>数据在 100 个以内时，通常分成 5～12 组。</span></div>
        </div>
        <div class="mini-note">例：(4.8－2.8)÷0.4＝5，取 6 组；最小数据 2.8，起始边界取 2.75。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>血型频数表</h3><span class="sub">教材表 6-9</span></div>
        <p>抽查 20 名学生血型：A 型 9 人，B 型 6 人，AB 型 2 人，O 型 3 人。各组频数的总和与什么相等？</p>
        <div class="ans hide" id="p8-ans">9＋6＋2＋3＝20，等于抽查的学生总数 20。<br>各组频数之和＝数据总数；按类别分组时，频数就是该类别出现的次数。</div>
        <button class="reveal" data-show="#p8-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 09 频率及其应用 ================= -->
<section class="page" id="p9">
  <div class="bar">
    <span class="mark"></span><h2>频率及其应用</h2>
    <span class="desc">频率＝频数÷数据总数；各组频率之和等于 1</span>
    <div class="acts"><span class="chip">6.4 节 · <b>频率 · 例 1 · 例 2</b></span><span class="chip">点选：100 m 跑 / 饼干合格率</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>频率：每一组频数与数据总数的比，反映各组在总数中所占的分量</h3>
        <div class="seg" data-state="p9" id="p9-seg">
          <button data-v="0" class="on">① 例 1 · 100 m 跑成绩</button>
          <button data-v="1">② 例 2 · 饼干质量合格率</button>
        </div>
      </div>
      <svg id="p9-svg" aria-label="频率的计算与应用"></svg>
      <div class="stage-foot" id="p9-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>频率</h3><span class="sub">relative frequency</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>每一组数据<b>频数</b>与<b>数据总数</b>的比，叫作这一组数据的<i>频率</i>。</span></div>
          <div class="law-item"><b>·</b><span>频率＝频数÷数据总数；频率×100% 即为百分比。</span></div>
          <div class="law-item"><b>·</b><span>各组的频率之和等于 1，各组的频数之和等于数据总数。</span></div>
        </div>
        <div class="mini-note">例：6÷20＝0.3，0.3×100%＝30%。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>例 1 · 100 m 跑成绩</h3><span class="sub">教材例 1</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>各组的频率依次为 0.1，0.25，0.35，0.2，0.1（和为 1）。</span></div>
          <div class="law-item"><b>·</b><span>15.5 秒或更少：前三组的累计频数为 2＋5＋7＝14。</span></div>
          <div class="law-item"><b>·</b><span>14÷20＝0.7＝70%。</span></div>
        </div>
        <div class="mini-note">求“多少人”或“占多少比例”时，常先把若干组的频数累加。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>用样本估计总体</h3><span class="sub">教材例 2</span></div>
        <p>某厂 200 袋饼干的合格频率为 97.5%。若销售 2 400 袋，估计有多少袋达不到合格标准？</p>
        <div class="ans hide" id="p9-ans">2 400×(1－97.5%)＝2 400×0.025＝60（袋）。<br>样本容量足够大时，可以用样本的频数分布估计总体的频数分布。</div>
        <button class="reveal" data-show="#p9-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 10 频数直方图 ================= -->
<section class="page" id="p10">
  <div class="bar">
    <span class="mark"></span><h2>频数直方图</h2>
    <span class="desc">宽等于组距、面积表示频数的长方形组成的统计图</span>
    <div class="acts"><span class="chip">6.5 节 · <b>频数直方图 · 组中值</b></span><span class="chip">点选：脉搏直方图 / 画法步骤</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>抽查 20 名同学每分钟脉搏次数：怎样画出频数直方图？</h3>
        <div class="seg" data-state="p10" id="p10-seg">
          <button data-v="0" class="on">① 频数直方图 · 例</button>
          <button data-v="1">② 画频数直方图的步骤</button>
        </div>
      </div>
      <svg id="p10-svg" aria-label="频数直方图及其画法"></svg>
      <div class="stage-foot" id="p10-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>频数直方图</h3><span class="sub">histogram</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>由若干个<b>宽等于组距</b>、<b>面积表示频数</b>的长方形组成的统计图，简称直方图。</span></div>
          <div class="law-item"><b>·</b><span>组距相等时，可把组距看成“1”，长方形的高就表示频数。</span></div>
          <div class="law-item"><b>·</b><span>能直观显示各组频数的分布情况。</span></div>
        </div>
        <div class="mini-note">长方形越高，该组频数越大；各长方形面积之和＝数据总数。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>组中值与画法</h3><span class="sub">边界的平均数</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span><b>组中值</b>：每一组两个边界值的平均数，如 (67.5＋72.5)÷2＝70。</span></div>
          <div class="law-item"><b>·</b><span>① 列频数表 ② 画横、纵两条数轴 ③ 以组界为底、频数为高作长方形 ④ 标组中值、写图名。</span></div>
        </div>
        <div class="mini-note">为使图形清晰美观，横轴上可以只标出组中值，不标出组界。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>读直方图</h3><span class="sub">教材例 6-12</span></div>
        <p>观察 20 名同学每分钟脉搏次数的频数直方图：① 组距是多少？② 人数最多的一组的频数是多少？③ 脉搏在 87.5 次以上的有多少人？</p>
        <div class="ans hide" id="p10-ans">① 组距 5 次；② 77.5～82.5 一组人数最多，频数是 9；③ 87.5～92.5 一组 2 人。</div>
        <button class="reveal" data-show="#p10-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 11 探究与阅读 ================= -->
<section class="page" id="p11">
  <div class="bar">
    <span class="mark"></span><h2>探究与阅读</h2>
    <span class="desc">气温与用电量 · 计算机画统计图 · 综合实践：纸巾用量的估计</span>
    <div class="acts"><span class="chip"><b>探究活动 · 阅读材料 · 综合实践</b></span><span class="chip">点选切换</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>用统计图分析实际问题</h3>
        <div class="seg" data-state="p11" id="p11-seg">
          <button data-v="0" class="on">① 探究 · 气温与用电量</button>
          <button data-v="1">② 阅读 · 计算机画统计图</button>
          <button data-v="2">③ 综合实践 · 纸巾用量</button>
        </div>
      </div>
      <svg id="p11-svg" aria-label="探究活动、阅读材料与综合实践"></svg>
      <div class="stage-foot" id="p11-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>探究 · 气温与用电量</h3><span class="sub">两图对照</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>7、8 月气温最高，用电量也最大（空调降温）。</span></div>
          <div class="law-item"><b>·</b><span>1、2 月气温最低，用电量比 3、4 月高（取暖）。</span></div>
          <div class="law-item"><b>·</b><span>结论：该家庭用电量与气温变化关系密切。</span></div>
        </div>
        <div class="mini-note">读图方法：把两幅图对照，按月份逐一比较。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>阅读 · 计算机画统计图</h3><span class="sub">软件作图</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>输入数据：首行、首列写上名称，便于阅读。</span></div>
          <div class="law-item"><b>·</b><span>选中要画图的数据区域。</span></div>
          <div class="law-item"><b>·</b><span>“插入”—“推荐的图表”—“折线图”，还可添加趋势线。</span></div>
          <div class="law-item"><b>·</b><span>也可画条形、扇形、频数直方图。</span></div>
        </div>
        <div class="mini-note">2012—2021 年我国 R&amp;D 经费支出占 GDP 的比重由 1.91% 升至 2.44%。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>综合实践 · 纸巾用量估计</h3><span class="sub">用样本估计总体</span></div>
        <p>全校 1 200 名学生，抽取 100 名调查得人均每天用原生木浆纸巾 12 张。按一年 250 天估计，全校一年用多少张？</p>
        <div class="ans hide" id="p11-ans">1 200×12×250＝3 600 000（张）＝360 万张。<br>按 1 kg 木材生产 600 g 纸巾的比例，还可进一步估计需砍伐的木材与树木数量。</div>
        <button class="reveal" data-show="#p11-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 12 考点测评 ================= -->
<section class="page" id="p12">
  <div class="bar">
    <span class="mark"></span><h2>考点测评</h2>
    <span class="desc">十二道题，覆盖本章全部考点</span>
    <div class="acts"><span class="chip">目标与评定 · <b>自测</b></span><span class="chip">点选项即时判分</span></div>
  </div>
  <div class="p6-grid">
    <div class="q-col">
      <div class="card q-card">
        <div class="q-meta"><span id="q-kp">考点</span></div>
        <div class="q-stem" id="q-stem">题目</div>
        <div class="q-body">
          <div class="options" id="q-opts"></div>
          <div class="q-explain" id="q-explain">
            <div class="tag">解析</div>
            <p>选一个选项，这里会给出判断依据。</p>
          </div>
        </div>
        <div class="q-target">
          <span><b>了解</b>全面调查、抽样调查与简单随机抽样</span>
          <span><b>会读</b>条形、折线、扇形统计图</span>
          <span><b>会列</b>频数表、画频数直方图</span>
        </div>
      </div>
      <div class="card">
        <div class="card-head" style="padding-bottom:3px;"><h3>本章考点清单</h3><span class="sub">十二道题逐条对应，错哪条补哪条</span></div>
        <div class="kp-list">
          <div><b>收集数据的途径</b><span>6.1</span></div>
          <div><b>划记法</b><span>6.1</span></div>
          <div><b>全面调查与抽样调查</b><span>6.1</span></div>
          <div><b>总体、个体、样本、样本容量</b><span>6.1</span></div>
          <div><b>简单随机抽样</b><span>6.1</span></div>
          <div><b>条形统计图</b><span>6.2</span></div>
          <div><b>折线统计图的选择</b><span>6.2</span></div>
          <div><b>折线统计图 · 增长率</b><span>6.2</span></div>
          <div><b>扇形统计图 · 圆心角</b><span>6.3</span></div>
          <div><b>扇形统计图 · 计算</b><span>6.3</span></div>
          <div><b>频数与频率</b><span>6.4</span></div>
          <div><b>频数直方图</b><span>6.5</span></div>
        </div>
      </div>
    </div>
    <div class="card q-side">
      <div class="card-head"><h3>本次得分</h3><span class="sub" id="q-count">0 / 12</span></div>
      <div class="score"><b id="q-score">0</b><span>分（按百分制折算）</span></div>
      <div class="dots" id="q-dots"></div>
      <div class="level" id="q-level">开始作答后给出分档评价</div>
      <div class="band" id="q-band">
        <div data-b="low"><b>0—59 分</b>需要巩固：回看 6.1—6.5 的概念与例题</div>
        <div data-b="mid"><b>60—79 分</b>基本掌握：重点补错题涉及的小节</div>
        <div data-b="high"><b>80—100 分</b>熟练：可以进入下一阶段的学习</div>
      </div>
      <div class="card-head" style="padding-top:0;"><h3>自测建议</h3><span class="sub">做完再看解析</span></div>
      <div class="q-guide">
        <div><i>·</i><span>先独立作答，<b>再</b>看解析；错题回到对应小节重看例题。</span></div>
        <div><i>·</i><span>本章三大失分点：<b>样本容量带单位</b>、<b>圆心角算错</b>、<b>频率与频数混淆</b>。</span></div>
        <div><i>·</i><span>点“上一题 / 下一题”切换，答题卡会显示对错。</span></div>
      </div>
      <div class="q-nav">
        <button class="btn" id="q-prev">上一题</button>
        <button class="btn primary" id="q-next">下一题</button>
        <button class="btn" id="q-reset" style="margin-left:auto;">重新开始</button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 13 小结与作业 ================= -->
<section class="page" id="p13">
  <div class="bar">
    <span class="mark"></span><h2>小结与作业</h2>
    <span class="desc">一张图收拢全章：收集 → 整理 → 描述 → 分析，用样本估计总体</span>
    <div class="acts"><span class="chip">小结与反思</span><span class="chip">目标与评定 · <b>作业</b></span></div>
  </div>
  <div class="p7-grid">
    <div class="card">
      <div class="card-head"><h3>本章知识结构</h3><span class="sub">收集数据 · 整理数据 · 描述数据</span></div>
      <div class="mind">
        <div class="row">
          <div class="lb">收集数据</div>
          <div class="boxes">
            <div class="bx">全面调查<b>对所有考察对象（如人口普查）</b></div>
            <span class="ar">·</span>
            <div class="bx">抽样调查<b>抽取一部分作调查分析</b></div>
            <span class="ar">→</span>
            <div class="bx">简单随机抽样<b>每个个体被抽到的机会相等</b></div>
          </div>
        </div>
        <div class="row">
          <div class="lb">整理数据</div>
          <div class="boxes">
            <div class="bx">分类、排序<b>原始数据 → 有序</b></div>
            <span class="ar">→</span>
            <div class="bx">统计表<b>单向表 · 双向表</b></div>
            <span class="ar">→</span>
            <div class="bx">频数表<b>组距 · 组数 · 组中值</b></div>
          </div>
        </div>
        <div class="row">
          <div class="lb">描述数据</div>
          <div class="boxes">
            <div class="bx">条形统计图<b>长方形的高表示数据</b></div>
            <span class="ar">·</span>
            <div class="bx">折线统计图<b>趋势图</b></div>
            <span class="ar">·</span>
            <div class="bx">扇形统计图<b>圆心角＝360°×百分比</b></div>
            <span class="ar">·</span>
            <div class="bx">频数直方图<b>宽＝组距，面积＝频数</b></div>
          </div>
        </div>
        <div class="row">
          <div class="lb">核心概念</div>
          <div class="boxes">
            <div class="bx">总体 · 个体 · 样本<b>样本容量不带单位</b></div>
            <span class="ar">→</span>
            <div class="bx">频数 · 频率<b>频率＝频数÷总数</b></div>
          </div>
        </div>
        <div class="row">
          <div class="lb">分析数据</div>
          <div class="boxes">
            <div class="bx">用样本估计总体<b>样本容量足够大时</b></div>
            <span class="ar">→</span>
            <div class="bx">从数据中发现规律<b>解决实际问题</b></div>
          </div>
        </div>
      </div>
      <div class="card-head" style="padding-top:0;"><h3>三种思想方法</h3><span class="sub">本章反复用</span></div>
      <div class="idea">
        <div><b>用样本估计总体</b><span>用一部分个体的数据去估计全体对象的情况。</span></div>
        <div><b>数形结合</b><span>用统计图把数据直观、生动地表示出来。</span></div>
        <div><b>从特殊到一般</b><span>由具体数据归纳规律，再用数据验证结论。</span></div>
      </div>
      <div class="quote" style="margin:auto 20px 16px;">全章主线：收集数据（全面调查 / 抽样调查）<b>→</b> 整理数据（统计表、频数表）<b>→</b> 描述数据（条形图、折线图、扇形图、直方图）<b>→</b> 分析数据（用样本估计总体）。</div>
    </div>
    <div class="side">
      <div class="card">
        <div class="card-head"><h3>五个易错点</h3><span class="sub">对照检查</span></div>
        <div class="warn">
          <div><i>·</i><span><b>样本容量带单位</b>：样本容量是 200，不是“200 名学生”。</span></div>
          <div><i>·</i><span><b>圆心角算错</b>：圆心角＝360°×百分比，不是百分比本身。</span></div>
          <div><i>·</i><span><b>频数、频率混淆</b>：频数是个数，频率是比值（0～1 之间）。</span></div>
          <div><i>·</i><span><b>统计图选错</b>：看比例用扇形图，看变化趋势用折线图。</span></div>
          <div><i>·</i><span><b>直方图边界错</b>：宽＝组距，相邻长方形紧挨、不重叠。</span></div>
        </div>
      </div>
      <div class="card">
        <div class="card-head"><h3>作业</h3><span class="sub">教材第 198—204 页 目标与评定</span></div>
        <div class="hw">
          <div class="grp"><b>A 组 · 必做</b><p>6.1—6.5 课内练习与作业题 A 组：收集与整理数据、统计图读图与画图、频数表与重点直方图。</p></div>
          <div class="grp"><b>B 组 · 选做</b><p>作业题 B 组：补充频数表、估计合格率、画频数直方图等综合题。</p></div>
          <div class="grp"><b>C 组 · 拓展</b><p>综合实践活动《纸巾用量的估计》，阅读材料《应用计算机软件绘制统计图》。</p></div>
        </div>
      </div>
      <div class="card">
        <div class="card-head"><h3>目标达成自评</h3><span class="sub">对照教材目标</span></div>
        <div class="warn" style="gap:7px;">
          <div><i>★</i><span><b>了解</b>全面调查与抽样调查，知道简单随机抽样</span></div>
          <div><i>★</i><span><b>会</b>读、会画条形、折线、扇形统计图</span></div>
          <div><i>★</i><span><b>会</b>列频数表，求频数与频率</span></div>
          <div><i>★</i><span><b>会</b>画频数直方图，并用样本估计总体</span></div>
        </div>
      </div>
    </div>
  </div>
</section>
'''

JS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ch6.js'), encoding='utf-8').read()