# -*- coding: utf-8 -*-
import os, re
TITLE = '第5章 分式 · 互动课件'
OUT = '第5章 分式互动课件.html'
CSS = '''
  /* 第 5 章 */
  .fr{font-size:.92em;}
  .tbl td .fr{font-size:.9em;}
'''

HTML = r'''
<div class="nav">
  <div class="brand">
    <div class="logo">分</div>
    <div><b>第 5 章 分式</b><small>浙教版 · 七年级下册</small></div>
  </div>
  <div class="tabs many" id="tabs">
    <button data-p="0">章节首页</button>
    <button data-p="1">分式的意义</button>
    <button data-p="2">基本性质</button>
    <button data-p="3">约分与最简分式</button>
    <button data-p="4">求值与多项式除法</button>
    <button data-p="5">分式的乘除</button>
    <button data-p="6">同分母加减</button>
    <button data-p="7">通分与异分母</button>
    <button data-p="8">分式方程</button>
    <button data-p="9">分式方程的应用</button>
    <button data-p="10">探究与阅读</button>
    <button data-p="11">考点测评</button>
    <button data-p="12">小结作业</button>
  </div>
  <div class="pager">
    <button id="pg-prev" aria-label="上一页">‹</button>
    <span id="pg-now">1 / 13</span>
    <button id="pg-next" aria-label="下一页">›</button>
    <button id="pg-full" aria-label="全屏" style="font-size:13px;padding:0 10px;">全屏</button>
  </div>
</div>

<!-- ================= 00 章节首页 ================= -->
<section class="page on" id="p0">
  <div class="cover">
    <div class="cover-left">
      <div class="eyebrow">浙教版 · 2025 春版 · 七年级下册</div>
      <div class="cover-ch">第 5 章</div>
      <h1>分<em>式</em></h1>
      <div class="cover-sub">照相机成像满足 [[1|f]]＝[[1|u]]＋[[1|v]]（v≠f）：焦距 f 固定，调整物距 u 和像距 v 就能使成像清晰。像这样分母中含有字母的式子，就是本章要研究的分式。</div>
      <div class="cover-sub" style="margin-top:6px;font-size:18px;color:var(--ink3);">分式的基本性质与运算法则和分数类似；解分式方程的关键是去分母，把它转化为整式方程，并必须验根。</div>
      <div class="stats">
        <div class="stat"><b>5</b><span>节内容<br>5.1 — 5.5</span></div>
        <div class="stat"><b>1</b><span>条基本性质<br>同乘除不为零的整式</span></div>
        <div class="stat"><b>4</b><span>类运算<br>约分 · 乘除 · 加减 · 通分</span></div>
        <div class="stat"><b>1</b><span>条主线<br>类比分数 → 转化求解</span></div>
      </div>
      <div class="cover-btns">
        <button data-go="1">开始：分式的意义</button>
        <button data-go="5">直达：分式的运算</button>
        <button data-go="11">测评：考点自测</button>
      </div>
    </div>
    <div class="hero-frame">
      <img src="@image:img/hero5.jpg" alt="切开的圆饼、复古照相机与玻璃水杯的水彩插画">
      <div class="hero-tags"><span>照相机</span><span>圆饼</span><span>类比</span><span>转化</span></div>
      <div class="hero-caption"><b>分一分，算一算</b>圆饼切成若干份，每份是 [[1|n]]；相机焦距、物距、像距满足 [[1|f]]＝[[1|u]]＋[[1|v]]。分母里有了字母，就有了分式；类比分数，就能算出分式。<em>AI 生成示意图，非实景照片</em></div>
    </div>
  </div>
</section>

<!-- ================= 01 分式的意义 ================= -->
<section class="page" id="p1">
  <div class="bar">
    <span class="mark"></span><h2>分式的意义</h2>
    <span class="desc">两个整式相除，且除式中含有字母</span>
    <div class="acts"><span class="chip">5.1 节 · <b>分式</b></span><span class="chip">点步骤：定义 → 条件 → 例 1</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>什么样的代数式是分式？</h3>
        <div class="seg" data-state="p1" id="p1-seg">
          <button data-v="0" class="on">① 分式的定义</button>
          <button data-v="1">② 有意义 · 值为零</button>
          <button data-v="2">③ 例 1 求值</button>
        </div>
      </div>
      <svg id="p1-svg" aria-label="分式的定义、有意义的条件与求值"></svg>
      <div class="stage-foot" id="p1-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>分式的概念</h3><span class="sub">形如 [[A|B]]</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>两个整式相除，且除式中含有字母，像 [[b|a]]、[[b|a＋2]]、[[7|p]]、[[2x－3|x＋2]] 这样的代数式叫作<i>分式</i>。</span></div>
          <div class="law-item"><b>·</b><span>分式 [[A|B]] 中，A、B 都是整式，且 <b>B 中含有字母</b>。</span></div>
          <div class="law-item"><b>·</b><span>分式有意义 ⇔ 分母 B≠0；没有意义 ⇔ B＝0；分式的值为零 ⇔ A＝0 且 B≠0。</span></div>
        </div>
        <div class="mini-note">辨一辨：[[3|2]]、[[x|5]]、[[a＋b|ab]] 中，只有 [[a＋b|ab]] 的分母含字母，是分式；π 是数，[[x|π]] 是整式。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>例 1 · 已知分式 [[2x＋1|3x－5]]</h3><span class="sub">教材例 1</span></div>
        <div class="law">
          <div class="law-item"><b>(1)</b><span>由 3x－5＝0，得 x＝[[5|3]]。所以当 x≠[[5|3]] 时，分式有意义。</span></div>
          <div class="law-item"><b>(2)</b><span>由 2x＋1＝0，得 x＝－[[1|2]]，此时 3x－5≠0。所以当 x＝－[[1|2]] 时，分式的值是零。</span></div>
          <div class="law-item"><b>(3)</b><span>当 x＝1 时，原式＝[[2×1＋1|3×1－5]]＝[[3|－2]]＝－[[3|2]]。</span></div>
        </div>
        <div class="mini-note">值为零的两个条件缺一不可：分子为 0，同时分母不为 0。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>例 2 · 追及问题</h3><span class="sub">分式表示实际问题</span></div>
        <p>甲每小时行 a 千米，乙每小时行 b 千米（a＞b）。乙提前 1 小时出发，甲追上乙需要多少时间？</p>
        <div class="ans hide" id="p1-ans">乙先行的路程为 b 千米，甲每小时比乙多行 (a－b) 千米，追及时间＝b÷(a－b)＝[[b|a－b]]（时）。<br>当 a＝6，b＝5 时，[[b|a－b]]＝[[5|6－5]]＝5（时）。</div>
        <button class="reveal" data-show="#p1-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 02 基本性质 ================= -->
<section class="page" id="p2">
  <div class="bar">
    <span class="mark"></span><h2>分式的基本性质</h2>
    <span class="desc">分子与分母同乘（或除以）同一个不等于零的整式，分式的值不变</span>
    <div class="acts"><span class="chip">5.2 节 · <b>基本性质</b></span><span class="chip">切换：性质 / 系数化整 / 最高次项化正</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>类比分数：分式的基本性质</h3>
        <div class="seg" data-state="p2" id="p2-seg">
          <button data-v="0" class="on">① 基本性质</button>
          <button data-v="1">② 系数化为整数</button>
          <button data-v="2">③ 最高次项系数化正</button>
        </div>
      </div>
      <svg id="p2-svg" aria-label="分式的基本性质及其应用"></svg>
      <div class="stage-foot" id="p2-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>基本性质与符号法则</h3><span class="sub">分式变形、化简的依据</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>分式的分子与分母都乘（或除以）同一个<b>不等于零的整式</b>，分式的值不变：</span></div>
        </div>
        <div class="note-band" style="margin:2px 18px 6px;padding:6px 12px;font-size:19px;text-align:center;">[[A|B]]＝[[A×M|B×M]]，　[[A|B]]＝[[A÷M|B÷M]]　（M≠0）</div>
        <div class="law-item" style="padding:0 18px;"><b>·</b><span>符号法则：分子、分母、分式本身的符号，同时改变其中任意两个，分式的值不变。如 [[－a|－b]]＝[[a|b]]，[[－a|b]]＝[[a|－b]]＝－[[a|b]]。</span></div>
        <div class="mini-note">分数是数，分式是式：分数的分子分母同乘一个不为零的数，分式的分子分母同乘一个不为零的<b>整式</b>。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>做一做 · 不改变分式的值</h3><span class="sub">教材“做一做”</span></div>
        <div class="law">
          <div class="law-item"><b>(1)</b><span>[[x＋1/3 y|1/2 x－y]]＝[[6x＋2y|3x－6y]]　（分子、分母同乘 6）</span></div>
          <div class="law-item"><b>(2)</b><span>[[0.2a＋0.5b|0.7a－b]]＝[[2a＋5b|7a－10b]]　（同乘 10）</span></div>
          <div class="law-item"><b>(3)</b><span>[[－2x－1|x－1]]＝[[2x＋1|1－x]]　（分子、分母同乘 －1）</span></div>
          <div class="law-item"><b>(4)</b><span>[[3－x|－x²＋2]]＝[[x－3|x²－2]]　（同乘 －1）</span></div>
        </div>
        <div class="mini-note">系数化整：分子、分母同乘各分数的分母的最小公倍数；最高次项系数化正：分子、分母同乘 －1。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>填空 · 分子分母同乘了什么</h3><span class="sub">作业题 A 组</span></div>
        <p>（1）[[2y|x＋2]]＝[[(　　)|3(x＋2)]]；（2）[[ab＋b²|ab²＋b]]＝[[a＋b|(　　)]]。</p>
        <div class="ans hide" id="p2-ans">（1）分母 x＋2 乘 3 得 3(x＋2)，分子 2y 也乘 3，填 <b>6y</b>；<br>（2）ab＋b²＝b(a＋b)，约去 b 得 a＋b，分母 ab²＋b＝b(ab＋1) 约去 b 得 <b>ab＋1</b>。</div>
        <button class="reveal" data-show="#p2-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 03 约分与最简分式 ================= -->
<section class="page" id="p3">
  <div class="bar">
    <span class="mark"></span><h2>约分与最简分式</h2>
    <span class="desc">约去分子与分母的所有公因式，化为最简分式</span>
    <div class="acts"><span class="chip">5.2 节 · <b>例 1</b></span><span class="chip">点选分式，看先分解再约分</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>分子、分母先因式分解，再约去公因式</h3><span class="sub">点选一个分式，看约分的过程</span></div>
      <svg id="p3-svg" aria-label="分式的约分过程"></svg>
      <div class="num-chips" data-state="p3" id="p3-chips">
        <button data-v="0" class="on">[[−8ab²c|−12a²b]]</button>
        <button data-v="1">[[a²＋4a＋4|−a²＋4]]</button>
        <button data-v="2">[[2x²−16x＋32|8−2x]]</button>
      </div>
      <div class="stage-foot" id="p3-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>约分与最简分式</h3><span class="sub">概念</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>把一个分式的分子和分母的<b>公因式约去</b>，叫作分式的<i>约分</i>。约分要约去分子、分母所有的公因式。</span></div>
          <div class="law-item"><b>·</b><span>分子、分母没有公因式的分式叫作<i>最简分式</i>。如 [[2bc|3a]]、－[[a＋2|a－2]]。</span></div>
          <div class="law-item"><b>·</b><span>约分的关键是找公因式：系数取最大公因数，相同字母取最低次幂；分子、分母是多项式时，<b>先因式分解</b>。</span></div>
        </div>
        <div class="mini-note">约分不改变分式的值；约分的结果必须是最简分式，否则不算约分彻底。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>例 1 · 化简下列分式</h3><span class="sub">教材例 1</span></div>
        <div class="law">
          <div class="law-item"><b>(1)</b><span>[[－8ab²c|－12a²b]]＝[[－4ab·(2bc)|－4ab·(3a)]]＝[[2bc|3a]]</span></div>
          <div class="law-item"><b>(2)</b><span>[[a²＋4a＋4|－a²＋4]]＝[[(a＋2)²|－(a＋2)(a－2)]]＝－[[a＋2|a－2]]</span></div>
          <div class="law-item"><b>(3)</b><span>[[2x²－16x＋32|8－2x]]＝[[2(x－4)²|2(4－x)]]＝[[(4－x)²|4－x]]＝4－x</span></div>
        </div>
        <div class="mini-note">(2) 分母先提出负号；(3) 分子先提公因式 2，且 (x－4)²＝(4－x)²，结果是整式 4－x。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>约分 · 用分式表示商</h3><span class="sub">教材课内练习</span></div>
        <p>约分：（1）[[－2x³y|4x²y²]]；（2）[[x²－y²|y－x]]。<br>用分式表示商并约分：（3）4a²b÷(6ab²)。</p>
        <div class="ans hide" id="p3-ans">（1）[[－2x³y|4x²y²]]＝－[[x|2y]]；（2）[[x²－y²|y－x]]＝[[(x＋y)(x－y)|y－x]]＝－(x＋y)；（3）[[4a²b|6ab²]]＝[[2a|3b]]。</div>
        <button class="reveal" data-show="#p3-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 04 求值与多项式除法 ================= -->
<section class="page" id="p4">
  <div class="bar">
    <span class="mark"></span><h2>分式的求值与多项式除法</h2>
    <span class="desc">由条件变形代入，或整体代入约分；两个多项式相除可先写成分式</span>
    <div class="acts"><span class="chip">5.2 节 · <b>例 2 · 例 3</b></span><span class="chip">切换：例 2 求值 / 例 3 多项式除法</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>用分式的意义和约分化简求值</h3>
        <div class="seg" data-state="p4" id="p4-seg">
          <button data-v="0" class="on">① 例 2 条件求值</button>
          <button data-v="1">② 例 3 多项式相除</button>
        </div>
      </div>
      <svg id="p4-svg" aria-label="分式的求值与多项式除法"></svg>
      <div class="stage-foot" id="p4-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>求值与除法</h3><span class="sub">思路</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>条件求值：由已知等式把其中一个字母用另一个表示（如 x－3y＝0 得 x＝3y），再代入分式，约去公因式。</span></div>
          <div class="law-item"><b>·</b><span>也可以把已知式整体变形后整体代入。</span></div>
          <div class="law-item"><b>·</b><span>多项式相除：先把被除式÷除式写成分式，通过因式分解、约分，用<b>整式或最简分式</b>表示商。</span></div>
        </div>
        <div class="mini-note">例 3(1) 中 3－2x＝－(2x－3)，约分后注意负号；例 3(2) 中 b(3a－b)＝3ab－b²。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>例 2 · 例 3 解答</h3><span class="sub">教材例题</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span><b>例 2</b>　由 x－3y＝0 得 x＝3y，原式＝[[9y²－9y²＋y²|9y²＋y²]]＝[[y²|10y²]]＝[[1|10]]。</span></div>
          <div class="law-item"><b>·</b><span><b>例 3</b>　(1) (4x²－9)÷(3－2x)＝[[(2x＋3)(2x－3)|3－2x]]＝－(2x＋3)＝－2x－3。</span></div>
          <div class="law-item"><b>·</b><span>(2) (9a²＋6ab＋b²)÷(9a²b－b³)＝[[(3a＋b)²|b(3a＋b)(3a－b)]]＝[[3a＋b|b(3a－b)]]＝[[3a＋b|3ab－b²]]。</span></div>
        </div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>练一练</h3><span class="sub">课内练习 · 作业题</span></div>
        <p>计算：（1）(x³＋2x²)÷(x＋2)；（2）(3a²b－6ab²)÷(2b－a)。<br>已知 x＝2y，求 [[x－y|2x＋y]] 的值。</p>
        <div class="ans hide" id="p4-ans">（1）[[x²(x＋2)|x＋2]]＝x²；<br>（2）[[3ab(a－2b)|2b－a]]＝[[3ab(a－2b)|－(a－2b)]]＝－3ab；<br>（3）当 x＝2y 时，[[2y－y|4y＋y]]＝[[y|5y]]＝[[1|5]]。</div>
        <button class="reveal" data-show="#p4-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 05 分式的乘除 ================= -->
<section class="page" id="p5">
  <div class="bar">
    <span class="mark"></span><h2>分式的乘除</h2>
    <span class="desc">分式乘分式：分子乘分子、分母乘分母；除以一个分式，乘它的倒数</span>
    <div class="acts"><span class="chip">5.3 节 · <b>乘除法法则</b></span><span class="chip">点选题目，看变形与约分</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>先定符号、再因式分解、后约分</h3><span class="sub">点选一题，看从“原式”到“结果”的每一步</span></div>
      <svg id="p5-svg" aria-label="分式的乘除运算"></svg>
      <div class="num-chips" data-state="p5" id="p5-chips">
        <button data-v="0" class="on">[[7b|6a²]]·[[8a³|7b²]]</button>
        <button data-v="1">2ab÷[[−3b²|a]]</button>
        <button data-v="2">[[a²＋2a|a²−6a＋9]]÷[[a²−4|a²−3a]]</button>
        <button data-v="3">[[m²−16|12−3m]]÷(m²＋4m)</button>
      </div>
      <div class="stage-foot" id="p5-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>分式的乘除法法则</h3><span class="sub">与分数乘除类比</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>分式乘分式，分子的积作积的分子，分母的积作积的分母：[[a|b]]·[[c|d]]＝[[ac|bd]]。</span></div>
          <div class="law-item"><b>·</b><span>分式除以分式，把除式的分子、分母颠倒后与被除式相乘：[[a|b]]÷[[c|d]]＝[[a|b]]·[[d|c]]＝[[ad|bc]]。</span></div>
          <div class="law-item"><b>·</b><span>整式与分式运算，把整式看成分母是 1 的式子。</span></div>
        </div>
        <div class="mini-note">火车提速到原来的 x 倍：[[s|xv]]÷[[s|v]]＝[[1|x]]，所用时间缩短到原来的 [[1|x]]。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>例 1 · 计算</h3><span class="sub">教材例 1</span></div>
        <div class="law">
          <div class="law-item"><b>(1)</b><span>[[7b|6a²]]·[[8a³|7b²]]＝[[7b·8a³|6a²·7b²]]＝[[4a|3b]]</span></div>
          <div class="law-item"><b>(2)</b><span>2ab÷(－[[3b²|a]])＝2ab·(－[[a|3b²]])＝－[[2a²|3b]]</span></div>
          <div class="law-item"><b>(3)</b><span>[[a²＋2a|a²－6a＋9]]÷[[a²－4|a²－3a]]＝[[a(a＋2)|(a－3)²]]·[[a(a－3)|(a＋2)(a－2)]]＝[[a²|(a－3)(a－2)]]＝[[a²|a²－5a＋6]]</span></div>
          <div class="law-item"><b>(4)</b><span>[[m²－16|12－3m]]÷(m²＋4m)＝[[(m＋4)(m－4)|3(4－m)]]·[[1|m(m＋4)]]＝－[[1|3m]]</span></div>
        </div>
        <div class="mini-note">(4) 中 4－m＝－(m－4)，约分后剩一个负号，结果要写成最简分式。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>例 2 · 纸箱空间的利用率</h3><span class="sub">分式乘除的实际应用</span></div>
        <p>长、宽、高分别为 l、b、h 的长方体纸箱恰好装满一层高为 h、底面半径为 r 的圆柱形易拉罐。求纸箱空间的利用率（结果精确到 1%）。</p>
        <div class="ans hide" id="p5-ans">易拉罐总数 [[l|2r]]×[[b|2r]]＝[[lb|4r²]]（个）。<br>利用率＝([[lb|4r²]]·πr²h)÷(lbh)＝[[lb·πr²h|4r²·lb·h]]＝[[π|4]]≈79%。</div>
        <button class="reveal" data-show="#p5-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 06 同分母加减 ================= -->
<section class="page" id="p6">
  <div class="bar">
    <span class="mark"></span><h2>同分母分式的加减</h2>
    <span class="desc">分母不变，把分子相加减；结果要约分到最简分式</span>
    <div class="acts"><span class="chip">5.4 节 · <b>同分母</b></span><span class="chip">点选题目，看分子怎样相加减</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>分母不变，分子相加减</h3><span class="sub">点选一题，看通分以外的关键一步：把分子当作整体</span></div>
      <svg id="p6-svg" aria-label="同分母分式的加减"></svg>
      <div class="num-chips" data-state="p6" id="p6-chips">
        <button data-v="0" class="on">[[a＋3b|a＋b]]＋[[a−b|a＋b]]</button>
        <button data-v="1">[[2xy²＋1|(x−y)²]]−[[1＋2x²y|(y−x)²]]</button>
        <button data-v="2">例2：化简求值</button>
      </div>
      <div class="stage-foot" id="p6-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>同分母分式加减法则</h3><span class="sub">与分数加减类比</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>同分母的分式相加减，分母不变，把分子相加减：[[a|c]]±[[b|c]]＝[[a±b|c]]。</span></div>
          <div class="law-item"><b>·</b><span>分子相减时，要把减式的分子<b>添括号看作整体</b>，再去括号。</span></div>
          <div class="law-item"><b>·</b><span>分母互为相反数时，先统一符号：y－x＝－(x－y)，(y－x)²＝(x－y)²。</span></div>
          <div class="law-item"><b>·</b><span>结果不是最简分式时，要<b>约分</b>；是整式的直接写成整式。</span></div>
        </div>
      </div>
      <div class="card">
        <div class="card-head"><h3>例 1 · 例 2</h3><span class="sub">教材例题</span></div>
        <div class="law">
          <div class="law-item"><b>(1)</b><span>[[a＋3b|a＋b]]＋[[a－b|a＋b]]＝[[a＋3b＋a－b|a＋b]]＝[[2(a＋b)|a＋b]]＝2</span></div>
          <div class="law-item"><b>(2)</b><span>[[2xy²＋1|(x－y)²]]－[[1＋2x²y|(y－x)²]]＝[[2xy²＋1－1－2x²y|(y－x)²]]＝[[2xy(y－x)|(y－x)²]]＝[[2xy|y－x]]</span></div>
          <div class="law-item"><b>·</b><span><b>例 2</b>　[[x²－1|x²－2x]]＋[[x－1|2x－x²]]＝[[x²－1|x²－2x]]－[[x－1|x²－2x]]＝[[x²－x|x²－2x]]＝[[x－1|x－2]]，当 x＝3 时值为 2。</span></div>
        </div>
        <div class="mini-note">例 2 的易错点：2x－x²＝－(x²－2x)，把“＋”改成“－”后分子要整体添括号。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>口算 · 同分母加减</h3><span class="sub">教材课内练习 1</span></div>
        <p>看谁算得对又快：<br>[[3|a]]＋[[12|a]]－[[15|a]]；　[[1|m]]－[[－3|m]]；<br>[[a|x－y]]－[[a|y－x]]；　[[y|x－y]]－[[x|x－y]]。</p>
        <div class="ans hide" id="p6-ans">＝0；　＝[[4|m]]；<br>＝[[a|x－y]]＋[[a|x－y]]＝[[2a|x－y]]；<br>＝[[y－x|x－y]]＝－1。</div>
        <button class="reveal" data-show="#p6-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 07 通分与异分母 ================= -->
<section class="page" id="p7">
  <div class="bar">
    <span class="mark"></span><h2>通分与异分母分式加减</h2>
    <span class="desc">先通分化成同分母，再按同分母法则计算</span>
    <div class="acts"><span class="chip">5.4 节 · <b>异分母 · 例 3 · 例 4</b></span><span class="chip">点选题目，看公分母怎样取</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>找最简公分母：系数最小公倍数 × 各字母最高次幂</h3><span class="sub">点选一题，看通分与计算过程</span></div>
      <svg id="p7-svg" aria-label="通分与异分母分式的加减"></svg>
      <div class="num-chips" data-state="p7" id="p7-chips">
        <button data-v="0" class="on">[[7|6x²y]]−[[1|3xy²]]</button>
        <button data-v="1">[[x|x−3]]−[[x|x−2]]</button>
        <button data-v="2">x−2−[[x²|x＋2]]</button>
        <button data-v="3">[[4|a²−4]]＋[[1|2−a]]</button>
      </div>
      <div class="stage-foot" id="p7-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>通分与最简公分母</h3><span class="sub">异分母 → 同分母</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>把分母不相同的几个分式化成分母相同的分式，叫作<i>通分</i>。</span></div>
          <div class="law-item"><b>·</b><span>公分母一般取各分母的<b>系数的最小公倍数</b>与各分母<b>所有字母的最高次幂</b>的积。</span></div>
          <div class="law-item"><b>·</b><span>分母是多项式时，先因式分解再定最简公分母；不含分母的整式项看成“分母为 1”。</span></div>
        </div>
        <div class="mini-note">异分母加减：找最简公分母 → 通分 → 同分母相加减 → 约分。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>例 3 · 例 4</h3><span class="sub">教材例题</span></div>
        <div class="law">
          <div class="law-item"><b>(1)</b><span>[[7|6x²y]]－[[1|3xy²]]＝[[7y|6x²y²]]－[[2x|6x²y²]]＝[[7y－2x|6x²y²]]</span></div>
          <div class="law-item"><b>(2)</b><span>[[x|x－3]]－[[x|x－2]]＝[[x(x－2)－x(x－3)|(x－3)(x－2)]]＝[[x|x²－5x＋6]]</span></div>
          <div class="law-item"><b>(3)</b><span>x－2－[[x²|x＋2]]＝[[(x－2)(x＋2)－x²|x＋2]]＝－[[4|x＋2]]</span></div>
          <div class="law-item"><b>·</b><span><b>例 4</b>　[[4|a²－4]]＋[[1|2－a]]＝[[4|(a－2)(a＋2)]]－[[a＋2|(a－2)(a＋2)]]＝－[[1|a＋2]]</span></div>
        </div>
        <div class="mini-note">例 4 中 2－a＝－(a－2)；当 a＝－3 时，原式的值为 1。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>探究活动 · 两种混合糖</h3><span class="sub">平均价：[[ma＋nb|m＋n]]</span></div>
        <p>甲：10 千克 A 种糖（单价 a 元/千克）与 10 千克 B 种糖（单价 b 元/千克）混合。乙：100 元 A 种糖与 100 元 B 种糖混合。哪一种混合方法销售的单价较高？</p>
        <div class="ans hide" id="p7-ans">甲：平均价 [[10a＋10b|20]]＝[[a＋b|2]]；<br>乙：总质量 [[100|a]]＋[[100|b]]，平均价 200÷<em>(</em>[[100|a]]＋[[100|b]]<em>)</em>＝[[2ab|a＋b]]。<br>作差：[[a＋b|2]]－[[2ab|a＋b]]＝[[(a＋b)²－4ab|2(a＋b)]]＝[[(a－b)²|2(a＋b)]]≥0。当 a≠b 时甲种混合方法单价较高；a＝b 时相同。</div>
        <button class="reveal" data-show="#p7-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 08 分式方程 ================= -->
<section class="page" id="p8">
  <div class="bar">
    <span class="mark"></span><h2>分式方程</h2>
    <span class="desc">分母里含有未知数的方程；去分母转化为整式方程，必须验根</span>
    <div class="acts"><span class="chip">5.5 节 · <b>分式方程</b></span><span class="chip">切换：概念 / 例 1 / 例 2 增根</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>解分式方程：去分母 → 解整式方程 → 验根</h3>
        <div class="seg" data-state="p8" id="p8-seg">
          <button data-v="0" class="on">① 分式方程的概念</button>
          <button data-v="1">② 例 1 解方程</button>
          <button data-v="2">③ 例 2 增根与无解</button>
        </div>
      </div>
      <svg id="p8-svg" aria-label="分式方程的概念、解法与增根"></svg>
      <div class="stage-foot" id="p8-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>分式方程及其解法</h3><span class="sub">概念与步骤</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>只含分式，或分式和整式，并且<b>分母里含有未知数</b>的方程叫作<i>分式方程</i>。</span></div>
          <div class="law-item"><b>·</b><span>基本思路：<b>去分母</b>——方程两边同乘最简公分母，化为整式方程；解这个整式方程；<b>检验</b>。</span></div>
          <div class="law-item"><b>·</b><span>检验：把求得的根代入最简公分母（或原方程），若分母为 0，这个根叫<i>增根</i>，必须舍去。</span></div>
        </div>
        <div class="mini-note">去分母时，不含分母的项也要乘最简公分母，不能漏乘。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>例 1 · 例 2</h3><span class="sub">教材例题</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span><b>例 1</b>　[[x＋3|2x－3]]＝[[2|7]]：两边同乘 7(2x－3)，得 7(x＋3)＝2(2x－3)，解得 x＝－9。检验：左边＝[[－6|－21]]＝[[2|7]]＝右边，所以 x＝－9 是原方程的根。</span></div>
          <div class="law-item"><b>·</b><span><b>例 2</b>　[[2－x|x－3]]＝[[1|3－x]]－2：两边同乘 (x－3)，得 2－x＝－1－2(x－3)，解得 x＝3。检验：x＝3 时分母 x－3＝0，分式无意义，所以 x＝3 是增根，原方程无解。</span></div>
        </div>
        <div class="mini-note">例 2 中 3－x＝－(x－3)，右边一项 [[1|3－x]] 去分母后应为 －1。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>课内练习 · 解方程</h3><span class="sub">教材课内练习 · 作业题</span></div>
        <p>（1）[[2x－3|x＋6]]＝[[1|3]]；（2）[[x|x－1]]＝[[1|x－1]]。</p>
        <div class="ans hide" id="p8-ans">（1）去分母得 3(2x－3)＝x＋6，6x－9＝x＋6，5x＝15，x＝3。检验：x＋6＝9≠0，x＝3 是原方程的根。<br>（2）去分母得 x＝1。检验：x＝1 时 x－1＝0，x＝1 是增根，原方程无解。</div>
        <button class="reveal" data-show="#p8-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 09 分式方程的应用 ================= -->
<section class="page" id="p9">
  <div class="bar">
    <span class="mark"></span><h2>分式方程的应用</h2>
    <span class="desc">审题 → 设未知数 → 列方程 → 解方程 → 检验 → 作答</span>
    <div class="acts"><span class="chip">5.5 节 · <b>例 3 · 例 4</b></span><span class="chip">点选情境，看等量关系</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>找到等量关系，列出分式方程</h3><span class="sub">点选一个实际问题，看方程怎样列、怎样解</span></div>
      <svg id="p9-svg" aria-label="分式方程的应用题"></svg>
      <div class="num-chips" data-state="p9" id="p9-chips">
        <button data-v="0" class="on">例 3 巨型稻</button>
        <button data-v="1">例 4 照相机</button>
        <button data-v="2">节前语 话费</button>
      </div>
      <div class="stage-foot" id="p9-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>列分式方程解应用题</h3><span class="sub">步骤</span></div>
        <div class="law">
          <div class="law-item"><b>①</b><span>审题：找出已知量、未知量及相等关系。</span></div>
          <div class="law-item"><b>②</b><span>设未知数，用含未知数的式子表示相关量。</span></div>
          <div class="law-item"><b>③</b><span>根据等量关系列分式方程。</span></div>
          <div class="law-item"><b>④</b><span>解方程，并<b>双重检验</b>：既要检验是否为原方程的根（不能是增根），又要符合实际意义；最后作答。</span></div>
        </div>
        <div class="mini-note">与列一元一次方程解应用题的步骤基本相同，区别是：解分式方程时必须验根。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>例 3 · 例 4</h3><span class="sub">教材例题</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span><b>例 3</b>　设巨型稻每公顷 x 吨，则普通水稻每公顷 (x－3) 吨。面积相同：[[16.8|x]]＝[[13.2|x－3]]，解得 x＝14。检验：x(x－3)≠0，是原方程的根，普通水稻 11 吨。答：巨型稻 14 吨，普通水稻 11 吨。</span></div>
          <div class="law-item"><b>·</b><span><b>例 4</b>　[[1|f]]＝[[1|u]]＋[[1|v]]，f＝35 mm，u＝2 000 mm：[[1|35]]＝[[1|2000]]＋[[1|v]]，[[1|v]]＝[[1|35]]－[[1|2000]]＝[[393|14000]]，v≈35.6 mm。</span></div>
        </div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>节前语 · 小华打工</h3><span class="sub">教材 A 组第 1 题</span></div>
        <p>小华第一天得到工资 120 元，第二天比第一天多做了 10 件，得到工资 150 元。设第一天做了 x 件，每件工资相同，列方程求 x。</p>
        <div class="ans hide" id="p9-ans">等量关系：每件工资相同。[[120|x]]＝[[150|x＋10]]，解：120(x＋10)＝150x，1200＝30x，x＝40。<br>检验：x(x＋10)＝40×50≠0，是原方程的根。答：第一天做了 40 件，每件 3 元。</div>
        <button class="reveal" data-show="#p9-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 10 探究与阅读 ================= -->
<section class="page" id="p10">
  <div class="bar">
    <span class="mark"></span><h2>探究与阅读</h2>
    <span class="desc">作差比较与归纳推理：分式在探究中的应用</span>
    <div class="acts"><span class="chip">探究活动 · 阅读材料</span><span class="chip">切换：糖混合 / 切圆饼</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>用分式作差，比较大小；由特殊归纳一般</h3>
        <div class="seg" data-state="p10" id="p10-seg">
          <button data-v="0" class="on">① 探究：两种混合糖</button>
          <button data-v="1">② 阅读：切圆饼与归纳推理</button>
        </div>
      </div>
      <svg id="p10-svg" aria-label="探究活动与阅读材料"></svg>
      <div class="stage-foot" id="p10-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>探究 · 两种混合糖的单价</h3><span class="sub">作差比较</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>混合糖的平均单价＝总价 ÷ 总质量。</span></div>
          <div class="law-item"><b>·</b><span>甲：各取 10 千克，平均价 [[a＋b|2]]（按质量各取一半）。</span></div>
          <div class="law-item"><b>·</b><span>乙：各花 100 元，平均价 [[2ab|a＋b]]（按金额各花一半）。</span></div>
          <div class="law-item"><b>·</b><span>作差：[[a＋b|2]]－[[2ab|a＋b]]＝[[(a－b)²|2(a＋b)]]≥0，所以 a≠b 时甲的单价较高。</span></div>
        </div>
      </div>
      <div class="card">
        <div class="card-head"><h3>阅读 · 实验与归纳推理</h3><span class="sub">由特殊到一般</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>切 n 刀（两两相交、无三线共点）把圆饼最多分成 aₙ 块：1，2，4，7，11，…，每刀比前一刀多增加 1，2，3，4，…，n 块。</span></div>
          <div class="law-item"><b>·</b><span>aₙ＝1＋(1＋2＋…＋n)＝[[n(n＋1)|2]]＋1。</span></div>
          <div class="law-item"><b>·</b><span>由多次特殊事例推得一般结论的推理叫<i>归纳推理</i>；但实验次数有限，结论不一定可靠：2×3＝6，而 2＋3＝5，一个反例即可推翻“两数之积等于两数之和”。</span></div>
        </div>
        <div class="mini-note">归纳得到的结论，一般还需要用其他推理方法给予证明。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>探究延伸 · 验证等式</h3><span class="sub">阅读材料末题</span></div>
        <p>运用分式的有关知识，推理说明：当 a≠0 时，[[a＋1|a]]×(a＋1)＝[[a＋1|a]]＋(a＋1)。</p>
        <div class="ans hide" id="p10-ans">左边＝[[(a＋1)²|a]]；<br>右边＝[[a＋1|a]]＋[[a(a＋1)|a]]＝[[(a＋1)(1＋a)|a]]＝[[(a＋1)²|a]]。<br>左边＝右边，所以等式成立。</div>
        <button class="reveal" data-show="#p10-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 11 考点测评 ================= -->
<section class="page" id="p11">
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
          <span><b>了解</b>分式的概念</span>
          <span><b>会</b>基本性质、约分、通分</span>
          <span><b>会</b>分式运算与分式方程</span>
        </div>
      </div>
      <div class="card">
        <div class="card-head" style="padding-bottom:3px;"><h3>本章考点清单</h3><span class="sub">十二道题逐条对应，错哪条补哪条</span></div>
        <div class="kp-list">
          <div><b>分式的概念</b><span>5.1</span></div>
          <div><b>分式有意义的条件</b><span>5.1</span></div>
          <div><b>分式的值为零</b><span>5.1</span></div>
          <div><b>分式的基本性质</b><span>5.2</span></div>
          <div><b>约分</b><span>5.2</span></div>
          <div><b>最简分式</b><span>5.2</span></div>
          <div><b>分式的乘法</b><span>5.3</span></div>
          <div><b>分式的除法</b><span>5.3</span></div>
          <div><b>同分母分式加减</b><span>5.4</span></div>
          <div><b>异分母分式加减</b><span>5.4</span></div>
          <div><b>解分式方程</b><span>5.5</span></div>
          <div><b>增根与无解</b><span>5.5</span></div>
        </div>
      </div>
    </div>
    <div class="card q-side">
      <div class="card-head"><h3>本次得分</h3><span class="sub" id="q-count">0 / 12</span></div>
      <div class="score"><b id="q-score">0</b><span>分（按百分制折算）</span></div>
      <div class="dots" id="q-dots"></div>
      <div class="level" id="q-level">开始作答后给出分档评价</div>
      <div class="band" id="q-band">
        <div data-b="low"><b>0—59 分</b>需要巩固：回看 5.1—5.5 的概念与例题</div>
        <div data-b="mid"><b>60—79 分</b>基本掌握：重点补错题涉及的小节</div>
        <div data-b="high"><b>80—100 分</b>熟练：可以进入第 6 章的学习</div>
      </div>
      <div class="card-head" style="padding-top:0;"><h3>自测建议</h3><span class="sub">做完再看解析</span></div>
      <div class="q-guide">
        <div><i>·</i><span>先独立作答，<b>再</b>看解析；错题回到对应小节重看例题。</span></div>
        <div><i>·</i><span>本章三大失分点：<b>去分母漏乘</b>、<b>符号不统一</b>、<b>不验根</b>。</span></div>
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

<!-- ================= 12 小结与作业 ================= -->
<section class="page" id="p12">
  <div class="bar">
    <span class="mark"></span><h2>小结与作业</h2>
    <span class="desc">一张图收拢全章：概念 → 性质 → 运算 → 分式方程</span>
    <div class="acts"><span class="chip">小结与反思</span><span class="chip">目标与评定 · <b>作业</b></span></div>
  </div>
  <div class="p7-grid">
    <div class="card">
      <div class="card-head"><h3>本章知识结构</h3><span class="sub">类比 · 转化 · 数式通性</span></div>
      <div class="mind">
        <div class="row">
          <div class="lb">分式的概念</div>
          <div class="boxes">
            <div class="bx">两个整式相除<b>[[b|a]]、[[7|p]]、[[2x－3|x＋2]]</b></div>
            <span class="ar">→</span>
            <div class="bx">分母含字母<b>有意义：B≠0；值为零：A＝0 且 B≠0</b></div>
          </div>
        </div>
        <div class="row">
          <div class="lb">基本性质</div>
          <div class="boxes">
            <div class="bx">同乘除同一个不为零的整式<b>[[A|B]]＝[[A·M|B·M]]</b></div>
            <span class="ar">→</span>
            <div class="bx">约分<b>去公因式 → 最简分式</b></div>
            <span class="ar">·</span>
            <div class="bx">通分<b>取最简公分母</b></div>
          </div>
        </div>
        <div class="row">
          <div class="lb">分式的运算</div>
          <div class="boxes">
            <div class="bx">乘除<b>分子乘分子，分母乘分母；除法变倒数</b></div>
            <span class="ar">→</span>
            <div class="bx">加减<b>同分母直接算；异分母先通分</b></div>
          </div>
        </div>
        <div class="row">
          <div class="lb">分式方程</div>
          <div class="boxes">
            <div class="bx">去分母<b>同乘最简公分母 → 整式方程</b></div>
            <span class="ar">→</span>
            <div class="bx">验根<b>使分母为 0 的是增根，舍去</b></div>
            <span class="ar">→</span>
            <div class="bx">实际应用<b>巨型稻 · 照相机 · 话费</b></div>
          </div>
        </div>
        <div class="row">
          <div class="lb">思想方法</div>
          <div class="boxes">
            <div class="bx">类比<b>分数 → 分式</b></div>
            <span class="ar">·</span>
            <div class="bx">转化<b>异分母 → 同分母；分式方程 → 整式方程</b></div>
          </div>
        </div>
      </div>
      <div class="card-head" style="padding-top:0;"><h3>三种思想方法</h3><span class="sub">本章反复用</span></div>
      <div class="idea">
        <div><b>类比</b><span>分式的基本性质、乘除、加减法则，都是与分数的相应法则类比得到的。</span></div>
        <div><b>转化</b><span>异分母转化为同分母；分式方程去分母转化为整式方程。</span></div>
        <div><b>归纳推理</b><span>由特殊事例发现一般规律（切圆饼的块数），再用反例或证明检验结论。</span></div>
      </div>
      <div class="quote" style="margin:auto 20px 16px;">全章主线：实际问题 → 分式的概念 → 基本性质（约分、通分）→ 分式的运算（乘除、加减）→ 分式方程（去分母、验根）→ 实际应用。</div>
    </div>
    <div class="side">
      <div class="card">
        <div class="card-head"><h3>五个易错点</h3><span class="sub">对照检查</span></div>
        <div class="warn">
          <div><i>·</i><span><b>判断分式看分母</b>：分母中含有字母才是分式；π 是数，[[x|π]] 是整式。</span></div>
          <div><i>·</i><span><b>去分母别漏乘</b>：不含分母的项（如－2）也要乘最简公分母。</span></div>
          <div><i>·</i><span><b>符号先统一</b>：y－x＝－(x－y)，(y－x)²＝(x－y)²，再通分或相加减。</span></div>
          <div><i>·</i><span><b>约分要彻底</b>：分子、分母是多项式时，先因式分解再约去所有公因式。</span></div>
          <div><i>·</i><span><b>解分式方程必须验根</b>：使分母为零的增根要舍去，可能因此无解。</span></div>
        </div>
      </div>
      <div class="card">
        <div class="card-head"><h3>作业</h3><span class="sub">教材第 155—158 页 目标与评定</span></div>
        <div class="hw">
          <div class="grp"><b>A 组 · 必做</b><p>5.1—5.5 课内练习与作业题 A 组：分式有意义与值为零、约分与通分、分式四则运算、解分式方程及应用。</p></div>
          <div class="grp"><b>B 组 · 选做</b><p>作业题 B 组：含整体代入的求值、较复杂的分式化简与分式方程应用。</p></div>
          <div class="grp"><b>C 组 · 拓展</b><p>阅读材料《实验与归纳推理》：验证切 5 刀把圆饼分成几块；说明 a≠0 时 [[a＋1|a]]×(a＋1)＝[[a＋1|a]]＋(a＋1)。</p></div>
        </div>
      </div>
      <div class="card">
        <div class="card-head"><h3>目标达成自评</h3><span class="sub">对照教材目标</span></div>
        <div class="warn" style="gap:7px;">
          <div><i>★</i><span><b>了解</b>分式的概念，会求分式有意义、值为零的条件</span></div>
          <div><i>★</i><span><b>理解</b>分式的基本性质，会约分、通分</span></div>
          <div><i>★</i><span><b>会</b>进行分式的乘除、加减运算</span></div>
          <div><i>★</i><span><b>会</b>解分式方程，并能用它解决实际问题</span></div>
        </div>
      </div>
    </div>
  </div>
</section>
'''

def _frac(m):
    return '<span class="fr"><span class="n">%s</span><span class="d">%s</span></span>' % (m.group(1), m.group(2))
HTML = re.sub(r'\[\[(.+?)\|(.+?)\]\]', _frac, HTML)

JS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ch5.js'), encoding='utf-8').read()