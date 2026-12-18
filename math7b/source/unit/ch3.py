# -*- coding: utf-8 -*-
import os
TITLE = '第3章 整式的乘除 · 互动课件'
OUT = '第3章 整式的乘除互动课件.html'
CSS = '''
  /* 第 3 章 */
  .fx{font-family:var(--num);}
'''

HTML = r'''
<div class="nav">
  <div class="brand">
    <div class="logo">幂</div>
    <div><b>第 3 章 整式的乘除</b><small>浙教版 · 七年级下册</small></div>
  </div>
  <div class="tabs many" id="tabs">
    <button data-p="0">章节首页</button>
    <button data-p="1">同底数幂相乘</button>
    <button data-p="2">幂的乘方</button>
    <button data-p="3">积的乘方</button>
    <button data-p="4">单项式相乘</button>
    <button data-p="5">单×多项式</button>
    <button data-p="6">多项式相乘</button>
    <button data-p="7">平方差公式</button>
    <button data-p="8">完全平方公式</button>
    <button data-p="9">整式的化简</button>
    <button data-p="10">同底数幂相除</button>
    <button data-p="11">零指数与负指数</button>
    <button data-p="12">整式除法</button>
    <button data-p="13">考点测评</button>
    <button data-p="14">小结作业</button>
  </div>
  <div class="pager">
    <button id="pg-prev" aria-label="上一页">‹</button>
    <span id="pg-now">1 / 15</span>
    <button id="pg-next" aria-label="下一页">›</button>
    <button id="pg-full" aria-label="全屏" style="font-size:13px;padding:0 10px;">全屏</button>
  </div>
</div>

<!-- ================= 00 章节首页 ================= -->
<section class="page on" id="p0">
  <div class="cover">
    <div class="cover-left">
      <div class="eyebrow">浙教版 · 2025 春版 · 七年级下册</div>
      <div class="cover-ch">第 3 章</div>
      <h1>整式的<em>乘除</em></h1>
      <div class="cover-sub">光的速度大约是 3×10⁵ km/s，一年按 3.15×10⁷ s 计，光一年走过的距离（1 光年）约是 9.45×10¹² km——这要用同底数幂相乘来算。</div>
      <div class="cover-sub" style="margin-top:6px;font-size:18px;color:var(--ink3);">本章从幂的运算出发，学习单项式与多项式的乘除、两个乘法公式，并把指数的范围从正整数推广到整数。</div>
      <div class="stats">
        <div class="stat"><b>7</b><span>节内容<br>3.1 — 3.7</span></div>
        <div class="stat"><b>6</b><span>条幂的运算法则<br>乘 · 方 · 积 · 除 · 零 · 负</span></div>
        <div class="stat"><b>2</b><span>个乘法公式<br>平方差 · 完全平方</span></div>
        <div class="stat"><b>1</b><span>次推广<br>指数：正整数 → 整数</span></div>
      </div>
      <div class="cover-btns">
        <button data-go="1">开始：同底数幂的乘法</button>
        <button data-go="7">直达：平方差公式</button>
        <button data-go="13">测评：考点自测</button>
      </div>
    </div>
    <div class="hero-frame">
      <img src="@image:img/hero3.jpg" alt="魔方与正方形拼图板的水彩插画">
      <div class="hero-tags"><span>魔方</span><span>乘方</span><span>面积拼图</span><span>杨辉三角</span></div>
      <div class="hero-caption"><b>魔方里的乘方，拼图里的公式</b>棱长为 3 的魔方体积是 3³；再拼一个大魔方，体积是 (3³)³＝3⁹。面积拼图还能“拼”出平方差与完全平方公式。<em>AI 生成示意图，非实景照片</em></div>
    </div>
  </div>
</section>

<!-- ================= 01 同底数幂的乘法 ================= -->
<section class="page" id="p1">
  <div class="bar">
    <span class="mark"></span><h2>同底数幂的乘法</h2>
    <span class="desc">底数不变，指数相加</span>
    <div class="acts"><span class="chip">3.1 节 · <b>幂的运算</b></span><span class="chip">点选算式，看指数怎样相加</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>10ᵐ × 10ⁿ：数一数一共有几个 10 相乘</h3><span class="sub">点选一组算式，观察指数 m＋n 的变化</span></div>
      <svg id="p1-svg" aria-label="同底数幂相乘：m 个 10 乘 n 个 10，共 m＋n 个 10"></svg>
      <div class="num-chips" data-state="p1" id="p1-chips">
        <button data-v="0" class="on">10²×10⁵</button>
        <button data-v="1">10³×10⁴</button>
        <button data-v="2">10⁷×10³</button>
        <button data-v="3">10⁴×10</button>
      </div>
      <div class="stage-foot" id="p1-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>同底数幂的乘法法则</h3><span class="sub">由乘方的意义推出</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>aᵐ·aⁿ＝(a·a·…·a)(a·a·…·a)＝a·a·…·a＝aᵐ⁺ⁿ，左边 m 个 a，右边 n 个 a，合起来 (m＋n) 个 a。</span></div>
          <div class="law-item"><b>·</b><span><b>同底数幂相乘，底数不变，指数相加。</b></span></div>
        </div>
        <div class="note-band" style="margin:6px 18px 8px;padding:8px 14px;font-size:19px;text-align:center;">aᵐ · aⁿ ＝ aᵐ⁺ⁿ（m，n 都是正整数）</div>
        <div class="mini-note">三个条件：① 底数相同；② 是乘法；③ 指数相加，不是相乘。底数可以是数，也可以是字母或式子，如 (a−b)²·(a−b)³。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>例 1 · 计算（结果用幂的形式表示）</h3><span class="sub">教材例 1</span></div>
        <div class="law" style="gap:5px;">
          <div class="law-item"><b>(1)</b><span>7⁸×7³＝7⁸⁺³＝7¹¹</span></div>
          <div class="law-item"><b>(2)</b><span>(−2)⁸×(−2)⁷＝(−2)⁸⁺⁷＝(−2)¹⁵＝−2¹⁵</span></div>
          <div class="law-item"><b>(3)</b><span>6⁴×6＝6⁴×6¹＝6⁴⁺¹＝6⁵</span></div>
          <div class="law-item"><b>(4)</b><span>x³·x⁵＝x³⁺⁵＝x⁸</span></div>
          <div class="law-item"><b>(5)</b><span>3²×(−3)⁵＝3²×(−3⁵)＝−3²⁺⁵＝−3⁷</span></div>
          <div class="law-item"><b>(6)</b><span>(a−b)²·(a−b)³＝(a−b)²⁺³＝(a−b)⁵</span></div>
        </div>
        <div class="mini-note">第 (5) 题底数不同（3 与 −3），先化同底：(−3)⁵＝−3⁵。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>例 2 · 神威·太湖之光</h3><span class="sub">科学记数法结合幂的运算</span></div>
        <p>实测运算速度达到每秒 9.3 亿亿次。按这个速度工作一整天，它能运算多少次？</p>
        <div class="ans hide" id="p1-ans">9.3 亿亿＝9.3×10⁸×10⁸，24 小时＝24×3.6×10³ 秒。<br>（9.3×10⁸×10⁸）×（24×3.6×10³）<br>＝（9.3×24×3.6）×（10⁸×10⁸×10³）<br>＝803.52×10¹⁹≈<b>8.0×10²¹</b>（次）。</div>
        <button class="reveal" data-show="#p1-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 02 幂的乘方 ================= -->
<section class="page" id="p2">
  <div class="bar">
    <span class="mark"></span><h2>幂的乘方</h2>
    <span class="desc">底数不变，指数相乘</span>
    <div class="acts"><span class="chip">3.1 节 · <b>幂的运算</b></span><span class="chip">点选算式，看指数怎样相乘</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>(10ᵐ)ⁿ：n 个 10ᵐ 相乘，一共几个 10 相乘？</h3><span class="sub">点选一组算式，观察指数 m 与 n 的运算</span></div>
      <svg id="p2-svg" aria-label="幂的乘方：(10 的 m 次方)的 n 次方等于 10 的 mn 次方"></svg>
      <div class="num-chips" data-state="p2" id="p2-chips">
        <button data-v="0" class="on">(10²)³</button>
        <button data-v="1">(10⁴)²</button>
        <button data-v="2">(10⁵)³</button>
        <button data-v="3">(2³)⁴</button>
      </div>
      <div class="stage-foot" id="p2-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>幂的乘方法则</h3><span class="sub">由乘方的意义推出</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>(aᵐ)ⁿ＝aᵐ·aᵐ·…·aᵐ（n 个）＝aᵐ⁺ᵐ⁺…⁺ᵐ＝aᵐⁿ。</span></div>
          <div class="law-item"><b>·</b><span><b>幂的乘方，底数不变，指数相乘。</b></span></div>
        </div>
        <div class="note-band" style="margin:6px 18px 8px;padding:8px 14px;font-size:19px;text-align:center;">(aᵐ)ⁿ ＝ aᵐⁿ（m，n 都是正整数）</div>
        <div class="mini-note">(aᵐ)ⁿ 与 (aⁿ)ᵐ 相等，都等于 aᵐⁿ——指数相乘满足交换律。别与同底数幂相乘混淆：aᵐ·aⁿ 指数<b>相加</b>， (aᵐ)ⁿ 指数<b>相乘</b>。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>例 3 · 计算（结果用幂的形式表示）</h3><span class="sub">教材例 3</span></div>
        <div class="law">
          <div class="law-item"><b>(1)</b><span>(10⁷)³＝10⁷ˣ³＝10²¹</span></div>
          <div class="law-item"><b>(2)</b><span>(a⁴)⁸＝a⁴ˣ⁸＝a³²</span></div>
          <div class="law-item"><b>(3)</b><span>[(−3)⁶]³＝(−3)⁶ˣ³＝(−3)¹⁸＝3¹⁸</span></div>
          <div class="law-item"><b>(4)</b><span>(x³)⁴×(x²)⁵＝x¹²×x¹⁰＝x¹²⁺¹⁰＝x²²</span></div>
        </div>
        <div class="mini-note">(4) 先算幂的乘方，再按同底数幂的乘法法则把指数相加。负数的偶次幂是正数：(−3)¹⁸＝3¹⁸。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>探究 · 魔方的体积</h3><span class="sub">教材探究活动</span></div>
        <p>小立方块棱长为 1，一个魔方的体积是 3³。以魔方为基本单元做的大魔方（每条棱 3 个魔方），体积为多少？再以这个大魔方为基本单元做更大的魔方呢？</p>
        <div class="ans hide" id="p2-ans">棱长变为 3×3＝9，体积 9³＝(3²)³＝3⁶；<br>再大一号：棱长 27，体积 27³＝(3³)³＝3⁹。<br>每扩大一级，指数乘 3：(3ᵏ)³＝3³ᵏ。</div>
        <button class="reveal" data-show="#p2-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 03 积的乘方 ================= -->
<section class="page" id="p3">
  <div class="bar">
    <span class="mark"></span><h2>积的乘方</h2>
    <span class="desc">把积的每一个因式分别乘方，再把所得的幂相乘</span>
    <div class="acts"><span class="chip">3.1 节 · <b>幂的运算</b></span><span class="chip">点选算式，看每个因式怎样分别乘方</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>(ab)ⁿ：每一个因式都要乘方</h3><span class="sub">点选一个算式，看它怎样拆成“分别乘方再相乘”</span></div>
      <svg id="p3-svg" aria-label="积的乘方：每个因式分别乘方再相乘"></svg>
      <div class="num-chips" data-state="p3" id="p3-chips">
        <button data-v="0" class="on">(4×6)³</button>
        <button data-v="1">(2b)⁵</button>
        <button data-v="2">(3x³)⁶</button>
        <button data-v="3">(−x³y²)³</button>
      </div>
      <div class="stage-foot" id="p3-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>积的乘方法则</h3><span class="sub">乘法的交换律、结合律</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>(ab)ⁿ＝(ab)·(ab)·…·(ab)（n 个）＝(a·a·…·a)(b·b·…·b)＝aⁿbⁿ。</span></div>
          <div class="law-item"><b>·</b><span><b>积的乘方，等于把积的每一个因式分别乘方，再把所得的幂相乘。</b></span></div>
        </div>
        <div class="note-band" style="margin:6px 18px 8px;padding:8px 14px;font-size:19px;text-align:center;">(ab)ⁿ ＝ aⁿbⁿ（n 为正整数）</div>
        <div class="mini-note">三个因式也成立：(abc)ⁿ＝aⁿbⁿcⁿ。系数也是因式：(2b)⁵＝2⁵b⁵＝32b⁵，别漏了 2⁵。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>例 4 · 计算</h3><span class="sub">教材例 4</span></div>
        <div class="law">
          <div class="law-item"><b>(1)</b><span>(2b)⁵＝2⁵b⁵＝32b⁵</span></div>
          <div class="law-item"><b>(2)</b><span>(3x³)⁶＝3⁶(x³)⁶＝729x¹⁸</span></div>
          <div class="law-item"><b>(3)</b><span>(−x³y²)³＝−(x³)³(y²)³＝−x⁹y⁶</span></div>
          <div class="law-item"><b>(4)</b><span>(⅔ab)⁴＝(⅔)⁴a⁴b⁴＝<span class="fr"><span class="n">16</span><span class="d">81</span></span>a⁴b⁴</span></div>
        </div>
        <div class="mini-note">(2) 中 3⁶＝729 要先算出来；(3) 中负因式的奇次幂取负号。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>例 5 · 木星的体积</h3><span class="sub">积的乘方用于科学记数法</span></div>
        <p>木星可近似看作球体，半径约 7×10⁴ km。求木星的体积（结果精确到 10¹⁴ 位）。</p>
        <div class="ans hide" id="p3-ans">V＝<span class="fr"><span class="n">4</span><span class="d">3</span></span>π×(7×10⁴)³＝<span class="fr"><span class="n">4</span><span class="d">3</span></span>π×7³×10¹²<br>≈1.4×10¹⁵（km³）。<br>答：木星的体积大约是 1.4×10¹⁵ km³。</div>
        <button class="reveal" data-show="#p3-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 04 单项式的乘法 ================= -->
<section class="page" id="p4">
  <div class="bar">
    <span class="mark"></span><h2>单项式的乘法</h2>
    <span class="desc">系数乘系数，同底数幂相乘，只在一个单项式里的字母照抄</span>
    <div class="acts"><span class="chip">3.2 节 · <b>单项式的乘法</b></span><span class="chip">点选算式，看各部分分别怎样乘</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>单项式 × 单项式：分三部分来乘</h3><span class="sub">点选一个算式，看系数、同底数幂、其余字母各自的结果</span></div>
      <svg id="p4-svg" aria-label="单项式乘单项式：系数、同底数幂、其余字母分别处理"></svg>
      <div class="num-chips" data-state="p4" id="p4-chips">
        <button data-v="0" class="on">3b³·⁵⁄₆b²</button>
        <button data-v="1">(−6ay³)·(−a²)</button>
        <button data-v="2">(−3x)³·(5x²y)</button>
        <button data-v="3">(2×10⁴)(6×10³)×10⁷</button>
      </div>
      <div class="stage-foot" id="p4-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>单项式与单项式相乘</h3><span class="sub">法则</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>把它们的<b>系数、同底数幂分别相乘</b>；</span></div>
          <div class="law-item"><b>·</b><span>其余字母连同它的指数不变，作为积的因式。</span></div>
        </div>
        <div class="note-band" style="margin:6px 18px 8px;padding:8px 14px;font-size:18px;">依据：乘法交换律、结合律及同底数幂的乘法法则。如 2x²·3x＝(2×3)(x²·x)＝6x³。</div>
        <div class="mini-note">“其余字母”指只在某一个单项式里出现的字母，如 (2×10⁴)(6×10³)×10⁷ 中只按同底数幂与系数处理；而 3a²b·2ac 中 b、c 各自照抄。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>例 1 · 计算</h3><span class="sub">教材例 1</span></div>
        <div class="law">
          <div class="law-item"><b>(1)</b><span>3b³×<span class="fr"><span class="n">5</span><span class="d">6</span></span>b²＝(3×<span class="fr"><span class="n">5</span><span class="d">6</span></span>)(b³·b²)＝<span class="fr"><span class="n">5</span><span class="d">2</span></span>b⁵</span></div>
          <div class="law-item"><b>(2)</b><span>(−6ay³)(−a²)＝[(−6)×(−1)](a·a²)y³＝6a³y³</span></div>
          <div class="law-item"><b>(3)</b><span>(−3x)³·(5x²y)＝(−27x³)(5x²y)＝−135x⁵y</span></div>
          <div class="law-item"><b>(4)</b><span>(2×10⁴)(6×10³)×10⁷＝12×10¹⁴＝1.2×10¹⁵</span></div>
        </div>
        <div class="mini-note">(3) 先算积的乘方，再做单项式乘法；(4) 结果用科学记数法表示。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>天安门广场的面积</h3><span class="sub">节前语 · 用代数式表示</span></div>
        <p>旅行者南北走 1 100 步、东西走 625 步，步长 a m。用含 a 的代数式表示广场面积；当 a＝0.8 时面积大约是多少？</p>
        <div class="ans hide" id="p4-ans">面积 S＝1 100a×625a＝(1 100×625)a²＝687 500a²（m²）。<br>当 a＝0.8 时，S＝687 500×0.64＝440 000（m²）。</div>
        <button class="reveal" data-show="#p4-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 05 单项式与多项式相乘 ================= -->
<section class="page" id="p5">
  <div class="bar">
    <span class="mark"></span><h2>单项式与多项式相乘</h2>
    <span class="desc">用单项式去乘多项式的每一项，再把积相加</span>
    <div class="acts"><span class="chip">3.2 节 · <b>单项式乘多项式</b></span><span class="chip">切换时机与例题</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>一幅画的面积：a(b＋m)＝ab＋am</h3>
        <div class="seg" data-state="p5">
          <button data-v="0" class="on">面积模型</button>
          <button data-v="1">例 2（1）</button>
          <button data-v="2">例 2（2）</button>
        </div>
      </div>
      <svg id="p5-svg" aria-label="单项式乘多项式：面积模型与例题"></svg>
      <div class="stage-foot" id="p5-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>单项式与多项式相乘</h3><span class="sub">法则</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>就是用单项式去乘多项式的<b>每一项</b>，再把所得的积相加。</span></div>
          <div class="law-item"><b>·</b><span>依据：分配律 a(b＋m)＝ab＋am；乘法的交换律、结合律。</span></div>
        </div>
        <div class="note-band" style="margin:6px 18px 8px;padding:8px 14px;font-size:18px;text-align:center;">m(a＋b＋c)＝ma＋mb＋mc</div>
        <div class="mini-note">所得积的<b>项数</b>与原多项式的项数相同；每一项都要带上原来的符号，单独一个字母的项也别忘了乘。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>例 2 · 计算</h3><span class="sub">教材例 2</span></div>
        <div class="law">
          <div class="law-item"><b>(1)</b><span>2a²b(<span class="fr"><span class="n">1</span><span class="d">2</span></span>ab−3ab²)</span></div>
          <div class="law-item"><b>·</b><span>＝2a²b·<span class="fr"><span class="n">1</span><span class="d">2</span></span>ab＋2a²b·(−3ab²)＝a³b²−6a³b³</span></div>
          <div class="law-item"><b>(2)</b><span>(<span class="fr"><span class="n">1</span><span class="d">3</span></span>x−<span class="fr"><span class="n">3</span><span class="d">4</span></span>xy)·(−12y)</span></div>
          <div class="law-item"><b>·</b><span>＝<span class="fr"><span class="n">1</span><span class="d">3</span></span>x·(−12y)＋(−<span class="fr"><span class="n">3</span><span class="d">4</span></span>xy)·(−12y)＝−4xy＋9xy²</span></div>
        </div>
        <div class="mini-note">单项式写在多项式前面或后面都可以，逐项相乘、注意符号。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>练一练 · 化简求值</h3><span class="sub">先化简，再求值</span></div>
        <p>化简 −2a(a−3b＋1)＋a(2a−6b)，并说明结果与 a、b 的取值有关吗？</p>
        <div class="ans hide" id="p5-ans">−2a²＋6ab−2a＋2a²−6ab＝−2a。<br>结果只含 a，所以化简结果与 a 的取值有关、与 b 的取值无关；当 a＝2 时值为 −4。</div>
        <button class="reveal" data-show="#p5-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 06 多项式的乘法 ================= -->
<section class="page" id="p6">
  <div class="bar">
    <span class="mark"></span><h2>多项式的乘法</h2>
    <span class="desc">每一项乘每一项，再把积相加</span>
    <div class="acts"><span class="chip">3.3 节 · <b>多项式的乘法</b></span><span class="chip">点步骤，看四块面积的来历</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>厨房平面图：(a＋n)(b＋m) 展开后是哪些块？</h3>
        <div class="seg" data-state="p6" id="p6-seg">
          <button data-v="0" class="on">① 整块</button>
          <button data-v="1">② 横切一刀</button>
          <button data-v="2">③ 再竖切一刀</button>
          <button data-v="3">④ 四块相加</button>
        </div>
      </div>
      <svg id="p6-svg" aria-label="多项式乘法的面积模型：把大长方形分成四块"></svg>
      <div class="stage-foot" id="p6-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>多项式与多项式相乘</h3><span class="sub">法则</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>先用一个多项式的<b>每一项</b>乘另一个多项式的<b>每一项</b>，再把所得的积相加。</span></div>
          <div class="law-item"><b>·</b><span>(a＋n)(b＋m)＝a(b＋m)＋n(b＋m)＝ab＋am＋nb＋nm。</span></div>
        </div>
        <div class="note-band" style="margin:6px 18px 8px;padding:8px 14px;font-size:18px;text-align:center;">(a＋n)(b＋m)＝ab＋am＋nb＋nm</div>
        <div class="mini-note">展开后项数＝两个多项式项数的积（合并同类项前）；有同类项一定要合并。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>例 1 · 例 3</h3><span class="sub">教材例题</span></div>
        <div class="law">
          <div class="law-item"><b>(1)</b><span>(x＋y)(a＋2b)＝xa＋2bx＋ya＋2by</span></div>
          <div class="law-item"><b>(2)</b><span>(3x−1)(x＋3)＝3x²＋9x−x−3＝3x²＋8x−3</span></div>
          <div class="law-item"><b>(3)</b><span>(x−2)(x²−4)＝x³−4x−2x²＋8＝x³−2x²−4x＋8</span></div>
          <div class="law-item"><b>(4)</b><span>(a−b)(a²＋ab＋b²)＝a³＋a²b＋ab²−a²b−ab²−b³＝a³−b³</span></div>
        </div>
        <div class="mini-note">(2) 中 9x 与 −x 是同类项要合并；(4) 中有三对项互为相反数，抵消后只剩两项。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>例 5 · 解方程</h3><span class="sub">多项式的乘法与方程</span></div>
        <p>解方程：3x(x＋2)－4(x²＋8)＝(x＋1)(1－x)。</p>
        <div class="ans hide" id="p6-ans">去括号：3x²＋6x−4x²−32＝x−x²＋1−x<br>合并：−x²＋6x−32＝−x²＋1<br>化简：6x＝33，解得 x＝<span class="fr"><span class="n">11</span><span class="d">2</span></span>。</div>
        <button class="reveal" data-show="#p6-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 07 平方差公式 ================= -->
<section class="page" id="p7">
  <div class="bar">
    <span class="mark"></span><h2>平方差公式</h2>
    <span class="desc">(a＋b)(a－b)＝a²－b²：两数和与这两数差的积</span>
    <div class="acts"><span class="chip">3.4 节 · <b>乘法公式</b></span><span class="chip">点两步，看图形怎样“拼出”公式</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>剪一剪、拼一拼：从 L 形到长方形</h3>
        <div class="seg" data-state="p7" id="p7-seg">
          <button data-v="0" class="on">① 图甲：a²－b²</button>
          <button data-v="1">② 图乙：拼成长方形</button>
          <button data-v="2">③ 面积相等得公式</button>
        </div>
      </div>
      <svg id="p7-svg" aria-label="平方差公式的面积说明"></svg>
      <div class="stage-foot" id="p7-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>平方差公式</h3><span class="sub">语言叙述与结构</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>(a＋b)(a−b)＝a²−b²：<b>两数和与这两数差的积，等于这两数的平方差。</b></span></div>
          <div class="law-item"><b>·</b><span>结构特征：两个二项式相乘，有一项<b>完全相同</b>（a），另一项<b>互为相反数</b>（＋b 与 −b），结果是“相同项的平方 − 相反项的平方”。</span></div>
        </div>
        <div class="note-band" style="margin:6px 18px 8px;padding:8px 14px;font-size:19px;text-align:center;">(a＋b)(a−b) ＝ a² − b²</div>
        <div class="mini-note">a、b 可以是数、字母或式子：(2x＋3y)(2x−3y) 中“相同项”是 2x，“相反项”是 3y。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>例 1 · 例 2</h3><span class="sub">教材例题</span></div>
        <div class="law">
          <div class="law-item"><b>(1)</b><span>(3x＋5y)(3x−5y)＝(3x)²−(5y)²＝9x²−25y²</span></div>
          <div class="law-item"><b>(2)</b><span>(<span class="fr"><span class="n">1</span><span class="d">2</span></span>b＋a)(−<span class="fr"><span class="n">1</span><span class="d">2</span></span>b＋a)＝(a＋<span class="fr"><span class="n">1</span><span class="d">2</span></span>b)(a−<span class="fr"><span class="n">1</span><span class="d">2</span></span>b)＝a²−<span class="fr"><span class="n">1</span><span class="d">4</span></span>b²</span></div>
          <div class="law-item"><b>(3)</b><span>103×97＝(100＋3)(100−3)＝100²−3²＝10 000−9＝9 991</span></div>
          <div class="law-item"><b>(4)</b><span>59.8×60.2＝(60−0.2)(60＋0.2)＝60²−0.2²＝3 600−0.04＝3 599.96</span></div>
        </div>
        <div class="mini-note">(2) 先把式子变形，找准“相同项 a”与“相反项 ½b”。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>辨一辨 · 能不能用平方差公式</h3><span class="sub">变式训练</span></div>
        <p>计算 (−m＋11)(−m−11) 与 (2b＋a)(a−2b)。</p>
        <div class="ans hide" id="p7-ans">(−m＋11)(−m−11)＝(−m)²−11²＝m²−121；<br>(2b＋a)(a−2b)＝(a＋2b)(a−2b)＝a²−4b²。<br>判断的关键：两项中，一项前后相同，另一项前后互为相反数。</div>
        <button class="reveal" data-show="#p7-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 08 完全平方公式 ================= -->
<section class="page" id="p8">
  <div class="bar">
    <span class="mark"></span><h2>完全平方公式</h2>
    <span class="desc">(a±b)²＝a²±2ab＋b²：首平方，尾平方，2 倍乘积放中央</span>
    <div class="acts"><span class="chip">3.4 节 · <b>乘法公式</b></span><span class="chip">切换：和与差的完全平方</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>大正方形的面积，两种算法结果相同</h3>
        <div class="seg" data-state="p8" id="p8-seg">
          <button data-v="0" class="on">① 两数和的完全平方</button>
          <button data-v="1">② 两数差的完全平方</button>
        </div>
      </div>
      <svg id="p8-svg" aria-label="完全平方公式的面积说明"></svg>
      <div class="stage-foot" id="p8-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>完全平方公式</h3><span class="sub">和与差</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>(a＋b)²＝a²＋2ab＋b²：两数和的平方，等于这两数的平方和，加上这两数积的 2 倍。</span></div>
          <div class="law-item"><b>·</b><span>(a−b)²＝a²−2ab＋b²：把 (a−b)² 写成 [a＋(−b)]² 即得。</span></div>
        </div>
        <div class="note-band" style="margin:6px 18px 8px;padding:6px 14px;font-size:17.5px;text-align:center;">(a＋b)²＝a²＋2ab＋b²　　(a−b)²＝a²−2ab＋b²</div>
        <div class="mini-note">口诀：<b>首平方，尾平方，2 倍乘积放中央</b>。切勿写成 (a±b)²＝a²±b²（漏了 2ab 项）。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>例 3 · 计算</h3><span class="sub">教材例 3</span></div>
        <div class="law">
          <div class="law-item"><b>(1)</b><span>(x＋2y)²＝x²＋2·x·2y＋(2y)²＝x²＋4xy＋4y²</span></div>
          <div class="law-item"><b>(2)</b><span>(2a−5)²＝(2a)²−2·2a·5＋5²＝4a²−20a＋25</span></div>
          <div class="law-item"><b>(3)</b><span>(−2s＋t)²＝(t−2s)²＝t²−4ts＋4s²</span></div>
          <div class="law-item"><b>(4)</b><span>(−3x−4y)²＝(3x＋4y)²＝9x²＋24xy＋16y²</span></div>
        </div>
        <div class="mini-note">(3)(4) 先交换位置或提出负号，化成标准形式后再用公式。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>例 4 · 两块茶花苗圃</h3><span class="sub">完全平方公式的应用</span></div>
        <p>两块正方形苗圃的边长分别为 30.1 m、29.5 m，边长都增加 1.5 m。两块苗圃的面积分别增加了多少平方米？</p>
        <div class="ans hide" id="p8-ans">设原边长 a m，则 (a＋1.5)²−a²＝a²＋3a＋2.25−a²＝3a＋2.25。<br>a＝30.1 时：3×30.1＋2.25＝92.55（m²）；<br>a＝29.5 时：3×29.5＋2.25＝90.75（m²）。</div>
        <button class="reveal" data-show="#p8-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 09 整式的化简 ================= -->
<section class="page" id="p9">
  <div class="bar">
    <span class="mark"></span><h2>整式的化简</h2>
    <span class="desc">先乘方，再乘除，最后加减；能用公式就用公式</span>
    <div class="acts"><span class="chip">3.5 节 · <b>整式的化简</b></span><span class="chip">点步骤，看化简的每一步</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>化简 (2x−1)(2x＋1)－(4x＋3)(x−6)</h3>
        <div class="seg" data-state="p9" id="p9-seg">
          <button data-v="0" class="on">① 原式</button>
          <button data-v="1">② 用公式与法则展开</button>
          <button data-v="2">③ 去括号</button>
          <button data-v="3">④ 合并同类项</button>
        </div>
      </div>
      <svg id="p9-svg" aria-label="整式的化简：用乘法公式与多项式乘法展开再合并"></svg>
      <div class="stage-foot" id="p9-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>整式的化简</h3><span class="sub">运算顺序</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>与数的运算规则相同：<b>先乘方，再乘除，最后算加减</b>；有括号先算括号里的。</span></div>
          <div class="law-item"><b>·</b><span>能运用乘法公式的则运用公式，以简化运算过程。</span></div>
        </div>
        <div class="mini-note">化简后结果要化到最简：去括号时括号前是“−”，括号里每一项都要变号。</div>
        <div class="law">
          <div class="law-item"><b>·</b><span>(2a＋3b)²−4a(a＋3b＋1)</span></div>
          <div class="law-item"><b>·</b><span>＝4a²＋12ab＋9b²−4a²−12ab−4a＝9b²−4a</span></div>
        </div>
      </div>
      <div class="card">
        <div class="card-head"><h3>例 2 · 两家超市的销售额</h3><span class="sub">教材例 2</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>3 月份销售额均为 a 万元；4、5 月甲每月增长 x%，乙每月减少 x%。</span></div>
          <div class="law-item"><b>·</b><span>5 月甲：a(1＋x%)²；乙：a(1−x%)²。</span></div>
          <div class="law-item"><b>·</b><span>差＝a(1＋x%)²−a(1−x%)²＝a×4·x%＝<span class="fr"><span class="n">ax</span><span class="d">25</span></span>（万元）。</span></div>
          <div class="law-item"><b>·</b><span>当 a＝150，x＝2 时：<span class="fr"><span class="n">150×2</span><span class="d">25</span></span>＝12（万元）。</span></div>
        </div>
        <div class="mini-note">先化简代数式，再代入求值，往往比直接代入省事。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>节前语 · 钢管的横截面</h3><span class="sub">化简的实际应用</span></div>
        <p>钢管的横截面是一个圆环，内半径 r，管壁厚 h。用含 r、h 的式子表示横截面的面积。</p>
        <div class="ans hide" id="p9-ans">S＝π(r＋h)²−πr²<br>＝π(r²＋2rh＋h²)−πr²<br>＝π(2rh＋h²)。</div>
        <button class="reveal" data-show="#p9-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 10 同底数幂的除法 ================= -->
<section class="page" id="p10">
  <div class="bar">
    <span class="mark"></span><h2>同底数幂的除法</h2>
    <span class="desc">底数不变，指数相减</span>
    <div class="acts"><span class="chip">3.6 节 · <b>同底数幂的除法</b></span><span class="chip">点选算式，看约分后剩几个</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>aᵐ ÷ aⁿ：分子、分母各约去 n 个，还剩 m－n 个</h3><span class="sub">点选一组算式，看指数怎样相减</span></div>
      <svg id="p10-svg" aria-label="同底数幂相除：约分后剩 m 减 n 个底数相乘"></svg>
      <div class="num-chips" data-state="p10" id="p10-chips">
        <button data-v="0" class="on">2⁵ ÷ 2³</button>
        <button data-v="1">10⁸ ÷ 10⁵</button>
        <button data-v="2">a⁶ ÷ a²</button>
        <button data-v="3">(−x)⁴ ÷ (−x)</button>
      </div>
      <div class="stage-foot" id="p10-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>同底数幂的除法法则</h3><span class="sub">由除法与约分推出</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>aᵐ÷aⁿ＝<span class="fr"><span class="n">aᵐ</span><span class="d">aⁿ</span></span>＝aᵐ⁻ⁿ（分子、分母同约去 aⁿ）。</span></div>
          <div class="law-item"><b>·</b><span><b>同底数幂相除，底数不变，指数相减。</b></span></div>
        </div>
        <div class="note-band" style="margin:6px 18px 8px;padding:8px 14px;font-size:18px;text-align:center;">aᵐ ÷ aⁿ ＝ aᵐ⁻ⁿ（a≠0，m，n 都是正整数，且 m＞n）</div>
        <div class="mini-note">条件：底数 a≠0；指数相减，不是相除。同底数幂相乘与相除对比着记：乘 → 指数加，除 → 指数减。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>例 1 · 例 2</h3><span class="sub">教材例题</span></div>
        <div class="law">
          <div class="law-item"><b>(1)</b><span>a⁹÷a³＝a⁹⁻³＝a⁶</span></div>
          <div class="law-item"><b>(2)</b><span>2¹²÷2⁷＝2¹²⁻⁷＝2⁵＝32</span></div>
          <div class="law-item"><b>(3)</b><span>(−x)⁴÷(−x)＝(−x)⁴⁻¹＝(−x)³＝−x³</span></div>
          <div class="law-item"><b>(4)</b><span>(−3)¹¹÷(−3)⁸＝(−3)³＝−27</span></div>
          <div class="law-item"><b>(5)</b><span>a⁵÷a⁴·a²＝a¹·a²＝a³；(ab)⁵÷(ab)²＝(ab)³＝a³b³</span></div>
        </div>
        <div class="mini-note">(5) 按从左到右算；(6) 把 ab 看作整体作底数。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>节前语 · U 盘能存多少张照片</h3><span class="sub">同底数幂除法的应用</span></div>
        <p>32 GB 的 U 盘（32 GB＝2²⁵ KB）可存储多少张大小为 2¹¹ KB 的数码照片？</p>
        <div class="ans hide" id="p10-ans">2²⁵÷2¹¹＝2²⁵⁻¹¹＝2¹⁴＝16 384（张）。<br>答：大约能存 16 384 张。</div>
        <button class="reveal" data-show="#p10-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 11 零指数幂与负整数指数幂 ================= -->
<section class="page" id="p11">
  <div class="bar">
    <span class="mark"></span><h2>零指数幂与负整数指数幂</h2>
    <span class="desc">a⁰＝1（a≠0），a⁻ᵖ＝1/aᵖ；指数推广到整数</span>
    <div class="acts"><span class="chip">3.6 节 · <b>指数概念的推广</b></span><span class="chip">切换：零指数 / 负指数 / 科学记数法</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>让 aᵐ÷aⁿ＝aᵐ⁻ⁿ 在 m≤n 时也成立</h3>
        <div class="seg" data-state="p11" id="p11-seg">
          <button data-v="0" class="on">① 零指数幂</button>
          <button data-v="1">② 负整数指数幂</button>
          <button data-v="2">③ 科学记数法</button>
        </div>
      </div>
      <svg id="p11-svg" aria-label="零指数幂、负整数指数幂与科学记数法"></svg>
      <div class="stage-foot" id="p11-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>规定</h3><span class="sub">两条规定</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>任何<b>不等于零</b>的数的零次幂都等于 1：a⁰＝1（a≠0）。</span></div>
          <div class="law-item"><b>·</b><span>任何不等于零的数的 −p（p 是正整数）次幂，等于这个数的 p 次幂的倒数：a⁻ᵖ＝<span class="fr"><span class="n">1</span><span class="d">aᵖ</span></span>（a≠0）。</span></div>
        </div>
        <div class="note-band" style="margin:6px 18px 8px;padding:8px 14px;font-size:18px;">指数推广到整数后，原有的幂的运算法则仍然适用。</div>
        <div class="mini-note">a⁻ᵖ 是<b>倒数</b>不是负数：2⁻²＝1/4。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>例 3 · 例 5</h3><span class="sub">教材例题</span></div>
        <div class="law">
          <div class="law-item"><b>(1)</b><span>10⁻³＝<span class="fr"><span class="n">1</span><span class="d">10³</span></span>＝<span class="fr"><span class="n">1</span><span class="d">1 000</span></span></span></div>
          <div class="law-item"><b>(2)</b><span>(−0.5)⁻³＝<span class="fr"><span class="n">1</span><span class="d">(−0.5)³</span></span>＝−8</span></div>
          <div class="law-item"><b>(3)</b><span>(−3)⁻⁴＝<span class="fr"><span class="n">1</span><span class="d">(−3)⁴</span></span>＝<span class="fr"><span class="n">1</span><span class="d">81</span></span></span></div>
          <div class="law-item"><b>(4)</b><span>3.6×10⁻³＝3.6×0.001＝0.003 6</span></div>
          <div class="law-item"><b>(5)</b><span>(−3)⁵÷3⁶＝(−3)⁵÷(−3)⁶＝(−3)⁻¹＝−<span class="fr"><span class="n">1</span><span class="d">3</span></span></span></div>
        </div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>例 4 · 用科学记数法表示较小的数</h3><span class="sub">a×10ⁿ，1≤|a|＜10</span></div>
        <p>把 12 000，0.002 1，0.000 050 1 表示成 a×10ⁿ 的形式。</p>
        <div class="ans hide" id="p11-ans">12 000＝1.2×10⁴；<br>0.002 1＝2.1×10⁻³；<br>0.000 050 1＝5.01×10⁻⁵。<br>小数里第一个非零数字前有几个 0，n 就是几的相反数（0.000 050 1 前有 5 个 0，n＝−5）。</div>
        <button class="reveal" data-show="#p11-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 12 整式的除法 ================= -->
<section class="page" id="p12">
  <div class="bar">
    <span class="mark"></span><h2>整式的除法</h2>
    <span class="desc">单项式相除：系数、同底数幂分别相除；多项式除以单项式：逐项相除再相加</span>
    <div class="acts"><span class="chip">3.7 节 · <b>整式的除法</b></span><span class="chip">切换：单项式相除 / 多项式除以单项式</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>两个单项式相除，可以转化为系数相除与同底数幂相除</h3>
        <div class="seg" data-state="p12" id="p12-seg">
          <button data-v="0" class="on">① 单项式 ÷ 单项式</button>
          <button data-v="1">② 多项式 ÷ 单项式</button>
        </div>
      </div>
      <svg id="p12-svg" aria-label="整式的除法：单项式相除与多项式除以单项式"></svg>
      <div class="stage-foot" id="p12-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>单项式除以单项式</h3><span class="sub">法则</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>把<b>系数、同底数幂分别相除</b>，作为商的因式；</span></div>
          <div class="law-item"><b>·</b><span>对于<b>只在被除式里含有的字母</b>，则连同它的指数作为商的一个因式。</span></div>
        </div>
        <div class="note-band" style="margin:6px 18px 8px;padding:8px 14px;font-size:18px;">例：(14a³b²x)÷(4ab²)＝(14÷4)·a³⁻¹·b²⁻²·x＝<span class="fr"><span class="n">7</span><span class="d">2</span></span>a²x</div>
        <div class="mini-note">注意运算顺序：如 2a²b·(−3b²c)÷(4ab³) 先乘后除，同级从左到右。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>例 1 · 例 2</h3><span class="sub">教材例题</span></div>
        <div class="law">
          <div class="law-item"><b>(1)</b><span>(−a⁷x⁴y³)÷(−<span class="fr"><span class="n">4</span><span class="d">3</span></span>ax⁴y²)＝<span class="fr"><span class="n">3</span><span class="d">4</span></span>a⁶y</span></div>
          <div class="law-item"><b>(2)</b><span>2a²b·(−3b²c)÷(4ab³)＝−<span class="fr"><span class="n">3</span><span class="d">2</span></span>ac</span></div>
          <div class="law-item"><b>(3)</b><span>(14a³−7a²)÷(7a)＝2a²−a</span></div>
          <div class="law-item"><b>(4)</b><span>(15x³y⁵−10x⁴y⁴−20x³y²)÷(−5x³y²)<br>＝−3y³＋2xy²＋4</span></div>
        </div>
        <div class="mini-note">(1) x⁴÷x⁴＝1，商里不出现 x；(4) 最后一项 20x³y²÷5x³y²＝4，符号为“−÷−＝＋”。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>多项式除以单项式</h3><span class="sub">法则与例题</span></div>
        <p>先把这个多项式的<b>每一项</b>除以这个单项式，再把所得的商相加。计算 (4a³−8a²b＋2a)÷(2a)。</p>
        <div class="ans hide" id="p12-ans">(a＋b＋c)÷m＝a÷m＋b÷m＋c÷m（m≠0）。<br>(4a³−8a²b＋2a)÷(2a)＝4a³÷2a−8a²b÷2a＋2a÷2a<br>＝2a²−4ab＋1。</div>
        <button class="reveal" data-show="#p12-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 13 考点测评 ================= -->
<section class="page" id="p13">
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
          <span><b>掌握</b>幂的运算法则</span>
          <span><b>掌握</b>整式乘除与乘法公式</span>
          <span><b>会</b>整式的化简与求值</span>
        </div>
      </div>
      <div class="card">
        <div class="card-head" style="padding-bottom:3px;"><h3>本章考点清单</h3><span class="sub">十二道题逐条对应，错哪条补哪条</span></div>
        <div class="kp-list">
          <div><b>同底数幂的乘法</b><span>3.1</span></div>
          <div><b>幂的乘方</b><span>3.1</span></div>
          <div><b>积的乘方</b><span>3.1</span></div>
          <div><b>幂的混合运算</b><span>3.1</span></div>
          <div><b>单项式的乘法</b><span>3.2</span></div>
          <div><b>单项式与多项式相乘</b><span>3.2</span></div>
          <div><b>多项式的乘法</b><span>3.3</span></div>
          <div><b>平方差公式</b><span>3.4</span></div>
          <div><b>完全平方公式</b><span>3.4</span></div>
          <div><b>同底数幂的除法</b><span>3.6</span></div>
          <div><b>零指数与负整数指数幂</b><span>3.6</span></div>
          <div><b>整式的除法</b><span>3.7</span></div>
        </div>
      </div>
    </div>
    <div class="card q-side">
      <div class="card-head"><h3>本次得分</h3><span class="sub" id="q-count">0 / 12</span></div>
      <div class="score"><b id="q-score">0</b><span>分（按百分制折算）</span></div>
      <div class="dots" id="q-dots"></div>
      <div class="level" id="q-level">开始作答后给出分档评价</div>
      <div class="band" id="q-band">
        <div data-b="low"><b>0—59 分</b>需要巩固：回看 3.1—3.4 的法则与公式</div>
        <div data-b="mid"><b>60—79 分</b>基本掌握：重点补错题涉及的小节</div>
        <div data-b="high"><b>80—100 分</b>熟练：可以进入第 4 章的学习</div>
      </div>
      <div class="card-head" style="padding-top:0;"><h3>自测建议</h3><span class="sub">做完再看解析</span></div>
      <div class="q-guide">
        <div><i>·</i><span>先独立作答，<b>再</b>看解析；错题回到对应小节重看例题。</span></div>
        <div><i>·</i><span>本章三大失分点：<b>指数该加时写成乘</b>、<b>积的乘方漏了系数</b>、<b>去括号不变号</b>。</span></div>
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

<!-- ================= 14 小结与作业 ================= -->
<section class="page" id="p14">
  <div class="bar">
    <span class="mark"></span><h2>小结与作业</h2>
    <span class="desc">一张图收拢全章：幂的运算 → 整式的乘除 → 乘法公式</span>
    <div class="acts"><span class="chip">小结与反思</span><span class="chip">目标与评定 · <b>作业</b></span></div>
  </div>
  <div class="p7-grid">
    <div class="card">
      <div class="card-head"><h3>本章知识结构</h3><span class="sub">转化 · 数形结合 · 归纳类比</span></div>
      <div class="mind">
        <div class="row">
          <div class="lb">幂的运算</div>
          <div class="boxes">
            <div class="bx">同底数幂相乘<b>aᵐ·aⁿ＝aᵐ⁺ⁿ</b></div>
            <span class="ar">·</span>
            <div class="bx">幂的乘方<b>(aᵐ)ⁿ＝aᵐⁿ</b></div>
            <span class="ar">·</span>
            <div class="bx">积的乘方<b>(ab)ⁿ＝aⁿbⁿ</b></div>
          </div>
        </div>
        <div class="row">
          <div class="lb">同底数幂相除</div>
          <div class="boxes">
            <div class="bx">aᵐ÷aⁿ＝aᵐ⁻ⁿ<b>底数不变，指数相减</b></div>
            <span class="ar">→</span>
            <div class="bx">零指数幂<b>a⁰＝1（a≠0）</b></div>
            <span class="ar">·</span>
            <div class="bx">负整数指数幂<b>a⁻ᵖ＝1/aᵖ</b></div>
          </div>
        </div>
        <div class="row">
          <div class="lb">整式的乘法</div>
          <div class="boxes">
            <div class="bx">单项式×单项式<b>系数、同底数幂分别相乘</b></div>
            <span class="ar">→</span>
            <div class="bx">单项式×多项式<b>逐项相乘再相加</b></div>
            <span class="ar">→</span>
            <div class="bx">多项式×多项式<b>每项乘每项，再合并</b></div>
          </div>
        </div>
        <div class="row">
          <div class="lb">乘法公式</div>
          <div class="boxes">
            <div class="bx">平方差公式<b>(a＋b)(a−b)＝a²−b²</b></div>
            <span class="ar">·</span>
            <div class="bx">完全平方公式<b>(a±b)²＝a²±2ab＋b²</b></div>
          </div>
        </div>
        <div class="row">
          <div class="lb">整式的除法</div>
          <div class="boxes">
            <div class="bx">单项式÷单项式<b>系数、同底数幂分别相除</b></div>
            <span class="ar">→</span>
            <div class="bx">多项式÷单项式<b>逐项相除再相加</b></div>
          </div>
        </div>
      </div>
      <div class="card-head" style="padding-top:0;"><h3>三种思想方法</h3><span class="sub">本章反复用</span></div>
      <div class="idea">
        <div><b>转化</b><span>多项式乘法 → 单项式乘法 → 幂的运算，未知转化为已知。</span></div>
        <div><b>数形结合</b><span>用面积拼图解释平方差公式与完全平方公式。</span></div>
        <div><b>归纳类比</b><span>由具体算式归纳法则，再类比推广到整式与整数指数幂。</span></div>
      </div>
      <div class="quote" style="margin:auto 20px 16px;">全章主线：幂的运算 <b>—转化→</b> 单项式与多项式的乘除 <b>—特殊化→</b> 乘法公式 <b>—数形结合→</b> 化简求值 <b>—推广→</b> 整数指数幂。</div>
    </div>
    <div class="side">
      <div class="card">
        <div class="card-head"><h3>五个易错点</h3><span class="sub">对照检查</span></div>
        <div class="warn">
          <div><i>·</i><span><b>同底数幂相乘是指数相加</b>：a²·a³＝a⁵，不是 a⁶；幂的乘方是指数相乘：(a²)³＝a⁶。</span></div>
          <div><i>·</i><span><b>积的乘方别漏系数</b>：(2b)³＝8b³，不是 2b³；(3x³)⁶ 中 3 的 6 次方也要算。</span></div>
          <div><i>·</i><span><b>完全平方别漏 2ab</b>：(a＋b)²＝a²＋2ab＋b²，不是 a²＋b²。</span></div>
          <div><i>·</i><span><b>去括号变号</b>：括号前是“−”，去掉括号后括号里每一项都变号。</span></div>
          <div><i>·</i><span><b>负指数是倒数</b>：a⁻ᵖ＝1/aᵖ（a≠0）；a⁰＝1 要求 a≠0。</span></div>
        </div>
      </div>
      <div class="card">
        <div class="card-head"><h3>作业</h3><span class="sub">教材第 108—111 页 目标与评定</span></div>
        <div class="hw">
          <div class="grp"><b>A 组 · 必做</b><p>3.1—3.7 课内练习与作业题 A 组：幂的运算、整式的乘除、乘法公式、化简求值、整式的除法。</p></div>
          <div class="grp"><b>B 组 · 选做</b><p>作业题 B 组：含字母指数的运算、用乘法公式进行简便运算、整式除法的综合题。</p></div>
          <div class="grp"><b>C 组 · 拓展</b><p>阅读材料《杨辉三角与两数和的乘方》；(a＋b)³、(a＋b)⁴ 的展开式系数有什么规律？</p></div>
        </div>
      </div>
      <div class="card">
        <div class="card-head"><h3>目标达成自评</h3><span class="sub">对照教材目标</span></div>
        <div class="warn" style="gap:7px;">
          <div><i>★</i><span><b>掌握</b>同底数幂的乘法、幂的乘方、积的乘方法则</span></div>
          <div><i>★</i><span><b>会</b>进行单项式、多项式的乘法与除法</span></div>
          <div><i>★</i><span><b>掌握</b>平方差公式与完全平方公式，会简便运算</span></div>
          <div><i>★</i><span><b>了解</b>零指数幂与负整数指数幂，会用科学记数法表示较小的数</span></div>
        </div>
      </div>
    </div>
  </div>
</section>
'''

JS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ch3.js'), encoding='utf-8').read()