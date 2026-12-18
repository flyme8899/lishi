# -*- coding: utf-8 -*-
TITLE = '第2章 二元一次方程组 · 互动课件'
OUT = '第2章 二元一次方程组互动课件.html'
CSS = '''
  /* 第 2 章 */
  .eqsys{display:inline-flex;align-items:center;gap:4px;font-family:var(--num);}
  .eqsys .br{font-size:1.9em;line-height:1;font-weight:300;transform:translateY(1px);}
  .eqsys .rows{display:inline-flex;flex-direction:column;gap:2px;}
'''

HTML = r'''
<div class="nav">
  <div class="brand">
    <div class="logo">元</div>
    <div><b>第 2 章 二元一次方程组</b><small>浙教版 · 七年级下册</small></div>
  </div>
  <div class="tabs" id="tabs">
    <button data-p="0">章节首页</button>
    <button data-p="1">二元一次方程</button>
    <button data-p="2">方程组与解</button>
    <button data-p="3">代入消元法</button>
    <button data-p="4">加减消元法</button>
    <button data-p="5">应用（一）</button>
    <button data-p="6">应用（二）</button>
    <button data-p="7">三元一次方程组</button>
    <button data-p="8">考点测评</button>
    <button data-p="9">小结作业</button>
  </div>
  <div class="pager">
    <button id="pg-prev" aria-label="上一页">‹</button>
    <span id="pg-now">1 / 10</span>
    <button id="pg-next" aria-label="下一页">›</button>
    <button id="pg-full" aria-label="全屏" style="font-size:13px;padding:0 10px;">全屏</button>
  </div>
</div>

<!-- ================= 00 章节首页 ================= -->
<section class="page on" id="p0">
  <div class="cover">
    <div class="cover-left">
      <div class="eyebrow">浙教版 · 2025 春版 · 七年级下册</div>
      <div class="cover-ch">第 2 章</div>
      <h1>二元一次<em>方程组</em></h1>
      <div class="cover-sub">水坝的横截面是梯形，面积 42 m²，高 6 m，下底比上底的 2 倍少 1 m；0.8 元和 1.5 元的邮票共 7 张，恰好花了 7 元……</div>
      <div class="cover-sub" style="margin-top:6px;font-size:18px;color:var(--ink3);">当问题里有两个未知量时，一个方程不够用了。本章学习二元一次方程（组）的概念、解法与应用，并认识三元一次方程组。</div>
      <div class="stats">
        <div class="stat"><b>5</b><span>节内容<br>2.1 — 2.5</span></div>
        <div class="stat"><b>2</b><span>个未知数<br>含未知数的项都是 1 次</span></div>
        <div class="stat"><b>2</b><span>种消元法<br>代入 · 加减</span></div>
        <div class="stat"><b>3</b><span>元 → 二元 → 一元<br>消元把未知化为已知</span></div>
      </div>
      <div class="cover-btns">
        <button data-go="1">开始：二元一次方程</button>
        <button data-go="3">直达：代入消元法</button>
        <button data-go="8">测评：考点自测</button>
      </div>
    </div>
    <div class="hero-frame">
      <img src="@image:img/hero2.jpg" alt="黄铜天平、苹果与梨、线装古书的水墨插画">
      <div class="hero-tags"><span>天平</span><span>消元</span><span>《九章算术》</span></div>
      <div class="hero-caption"><b>一架天平，两个未知数</b>苹果和梨的质量各是多少？两个相等关系列成两个方程，合起来就是二元一次方程组。<em>AI 生成示意图，非实景照片</em></div>
    </div>
  </div>
</section>

<!-- ================= 01 二元一次方程 ================= -->
<section class="page" id="p1">
  <div class="bar">
    <span class="mark"></span><h2>二元一次方程</h2>
    <span class="desc">两个未知数，含未知数的项都是一次</span>
    <div class="acts"><span class="chip">2.1 节 · <b>二元一次方程</b></span><span class="chip">点 x 的值，求 y</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>把 3x＋2y＝10 变形，再列表求它的解</h3><span class="sub">点选一个 x 的值，看对应的 y</span></div>
      <svg id="p1-svg" aria-label="用含 x 的代数式表示 y 并求方程的解"></svg>
      <div class="num-chips" data-state="p1" id="p1-chips">
        <button data-v="0" class="on">x＝−2</button>
        <button data-v="1">x＝0</button>
        <button data-v="2">x＝3</button>
        <button data-v="3">x＝4</button>
      </div>
      <div class="stage-foot" id="p1-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>二元一次方程</h3><span class="sub">概念</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>含有<b>两个未知数</b>，且含有未知数的项的次数都是<b>一次</b>的方程，叫作<i>二元一次方程</i>。</span></div>
          <div class="law-item"><b>·</b><span>一般形式：<em>ax＋by＝c</em>（a≠0，b≠0）。</span></div>
          <div class="law-item"><b>·</b><span>如 33x＋85y＝576，3a＝2b＋7，2x＋3y＝20 都是二元一次方程。</span></div>
        </div>
        <div class="mini-note">三个条件：① 两个未知数；② 含未知数的项的次数都是 1；③ 整式方程（分母不含未知数）。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>二元一次方程的解</h3><span class="sub">无数个解</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>使二元一次方程左右两边的值相等的一对未知数的值，叫作二元一次方程的一个<i>解</i>，记作 { x＝a，y＝b }。</span></div>
          <div class="law-item"><b>·</b><span>把 x＝1，y＝4 代入 3x＋4y＝19：左边＝19＝右边，所以 { x＝1，y＝4 } 是它的一个解。</span></div>
          <div class="law-item"><b>·</b><span>一个二元一次方程有<b>无数个解</b>。</span></div>
        </div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>例 · 用含 x 的式子表示 y</h3><span class="sub">教材例题</span></div>
        <p>已知方程 3x＋2y＝10。（1）用关于 x 的代数式表示 y；（2）求当 x＝−2，0，3 时对应的 y 的值，并写出方程的 3 个解。</p>
        <div class="ans hide" id="p1-ans">（1）2y＝10−3x，得 y＝5−<span class="fr"><span class="n">3</span><span class="d">2</span></span>x。<br>（2）x＝−2 时 y＝8；x＝0 时 y＝5；x＝3 时 y＝<span class="fr"><span class="n">1</span><span class="d">2</span></span>。</div>
        <button class="reveal" data-show="#p1-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 02 二元一次方程组和它的解 ================= -->
<section class="page" id="p2">
  <div class="bar">
    <span class="mark"></span><h2>二元一次方程组和它的解</h2>
    <span class="desc">两个方程合在一起，找同时满足的解</span>
    <div class="acts"><span class="chip">2.2 节 · <b>方程组与解</b></span><span class="chip">点 x 的值，比较两个 y</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>苹果和梨各多少克？两个方程必须同时满足</h3><span class="sub">点选 x 的值，看两个方程算出的 y 是否相同</span></div>
      <svg id="p2-svg" aria-label="苹果与梨的天平问题、列表尝试求公共解"></svg>
      <div class="num-chips" data-state="p2" id="p2-chips">
        <button data-v="0" class="on">x＝85</button>
        <button data-v="1">x＝90</button>
        <button data-v="2">x＝95</button>
        <button data-v="3">x＝100</button>
        <button data-v="4">x＝105</button>
      </div>
      <div class="stage-foot" id="p2-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>二元一次方程组</h3><span class="sub">概念</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>由<b>两个一次方程</b>组成，并且含有<b>两个未知数</b>的方程组，叫作<i>二元一次方程组</i>。</span></div>
          <div class="law-item"><b>·</b><span>如 { x＋y＝200，y＝x＋10 }：两个方程中相同的字母表示同一个未知数，x、y 的值必须<b>同时满足</b>两个方程。</span></div>
        </div>
        <div class="mini-note">判断是不是二元一次方程组：一共两个未知数、两个一次方程，且是整式方程。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>方程组的解</h3><span class="sub">公共解</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>同时满足方程组中各个方程的解，叫作这个二元一次方程组的<i>解</i>。</span></div>
          <div class="law-item"><b>·</b><span>{ x＝95，y＝105 } 是 { x＋y＝200，y＝x＋10 } 的解。</span></div>
          <div class="law-item"><b>·</b><span><i>列表尝试法</i>：分别列出两个方程的解，找出它们的公共解。</span></div>
        </div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>例 · 门票问题</h3><span class="sub">列表尝试法</span></div>
        <p>排球票 120 元/张、网球票 80 元/张，共买 6 张，恰好等于 2 张羽毛球票（280 元/张）的价钱。设排球票 x 张、网球票 y 张，列方程组并求解。</p>
        <div class="ans hide" id="p2-ans">{ x＋y＝6，120x＋80y＝560 }。x 从 0 到 6 逐一列表：只有 x＝2，y＝4 时 120×2＋80×4＝560。<br>答：排球票 2 张，网球票 4 张。</div>
        <button class="reveal" data-show="#p2-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 03 代入消元法 ================= -->
<section class="page" id="p3">
  <div class="bar">
    <span class="mark"></span><h2>代入消元法</h2>
    <span class="desc">用一个未知数的式子代替另一个未知数</span>
    <div class="acts"><span class="chip">2.3 节 · <b>解二元一次方程组</b></span><span class="chip">点步骤，看消元过程</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>解 { x＋y＝200，y＝x＋10 }：把“二元”化为“一元”</h3>
        <div class="seg" data-state="p3">
          <button data-v="0" class="on">① 代入</button>
          <button data-v="1">② 解一元一次方程</button>
          <button data-v="2">③ 回代</button>
          <button data-v="3">④ 写解并检验</button>
        </div>
      </div>
      <svg id="p3-svg" aria-label="代入消元法解方程组"></svg>
      <div class="stage-foot" id="p3-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>消元思想</h3><span class="sub">化未知为已知</span></div>
        <div class="law lg">
          <div class="law-item"><b>·</b><span>解二元一次方程组的基本思想是<b>“消元”</b>：把解二元一次方程组转化为解<b>一元一次方程</b>。</span></div>
          <div class="law-item"><b>·</b><span>常用的消元法：<i>代入消元法</i>、<i>加减消元法</i>。</span></div>
        </div>
        <div class="note-band" style="margin:0 18px 6px;padding:8px 14px;font-size:16.5px;">二元一次方程组 <b>—消元→</b> 一元一次方程 <b>—解出→</b> 回代求另一个未知数。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>代入法的一般步骤</h3><span class="sub">四步</span></div>
        <div class="law">
          <div class="law-item"><b>①</b><span><i>变形</i>：将方程组中的一个方程变形，使一个未知数用含另一个未知数的代数式表示。</span></div>
          <div class="law-item"><b>②</b><span><i>代入</i>：用这个代数式代替另一个方程中相应的未知数，得到一元一次方程，求得一个未知数的值。</span></div>
          <div class="law-item"><b>③</b><span><i>回代</i>：把这个值代入变形后的代数式，求得另一个未知数的值。</span></div>
          <div class="law-item"><b>④</b><span><i>写解</i>：写出方程组的解，可口算检验。</span></div>
        </div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>例 1 · 例 2</h3><span class="sub">代入法的应用</span></div>
        <div class="solve">
          <div><b>例 1</b>　{ 2y−3x＝1 ①，x＝y−1 ② }：把②代入①，得 2y−3(y−1)＝1，即 2y−3y＋3＝1，解得 y＝2；代入②得 x＝1。所以 { x＝1，y＝2 }。</div>
          <div><b>例 2</b>　{ 2x−7y＝8 ①，3x−8y−10＝0 ② }：由①得 x＝(8＋7y)÷2 ③，代入②解得 y＝−<span class="fr"><span class="n">4</span><span class="d">5</span></span>，x＝<span class="fr"><span class="n">6</span><span class="d">5</span></span>。</div>
        </div>
        <div class="mini-note">变形时，通常选系数比较简单的方程。</div>
      </div>
    </div>
  </div>
</section>

<!-- ================= 04 加减消元法 ================= -->
<section class="page" id="p4">
  <div class="bar">
    <span class="mark"></span><h2>加减消元法</h2>
    <span class="desc">把两个方程相加或相减，消去一个未知数</span>
    <div class="acts"><span class="chip">2.3 节 · <b>解二元一次方程组</b></span><span class="chip">先看系数，再定加减</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3 id="p4-title">解方程组：比较同一个未知数的系数</h3>
        <div class="seg" data-state="p4m">
          <button data-v="0" class="on">例 3 · 系数相同 → 相减</button>
          <button data-v="1">例 4 · 系数相反 → 先变形</button>
        </div>
      </div>
      <svg id="p4-svg" aria-label="加减消元法解方程组"></svg>
      <div class="num-chips" data-state="p4s" id="p4-chips">
        <button data-v="0" class="on">第 1 步</button>
        <button data-v="1">第 2 步</button>
        <button data-v="2">第 3 步</button>
        <button data-v="3">第 4 步</button>
      </div>
      <div class="stage-foot" id="p4-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>加减消元法</h3><span class="sub">怎么加？怎么减？</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>两个方程中同一个未知数的系数<b>互为相反数</b>时，把两方程两边<b>相加</b>消元；系数<b>相同</b>时，把两方程两边<b>相减</b>消元。</span></div>
          <div class="law-item"><b>·</b><span>系数不同时：先把方程两边乘适当的数，使某个未知数的系数相同或互为相反数，再加减。</span></div>
        </div>
        <div class="mini-note">加减法的依据：等式的两边同时加上（或减去）相等的量，结果仍相等。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>加减法的一般步骤</h3><span class="sub">五步</span></div>
        <div class="law">
          <div class="law-item"><b>①</b><span>把其中一个未知数的系数化成相同（或互为相反数）。</span></div>
          <div class="law-item"><b>②</b><span>通过相减（或相加）消去这个未知数，得到一个一元一次方程。</span></div>
          <div class="law-item"><b>③</b><span>解这个一元一次方程，求出一个未知数的值。</span></div>
          <div class="law-item"><b>④</b><span>把这个值代入原方程组中的任意一个方程，求出另一个未知数的值。</span></div>
          <div class="law-item"><b>⑤</b><span>写出方程组的解。</span></div>
        </div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>例 3 · 例 4 回顾</h3><span class="sub">两种典型情形</span></div>
        <div class="solve">
          <div><b>例 3</b>　{ 2s＋3t＝2 ①，2s−6t＝−1 ② }：①−②，得 9t＝3，t＝<span class="fr"><span class="n">1</span><span class="d">3</span></span>；代入①得 2s＋1＝2，s＝<span class="fr"><span class="n">1</span><span class="d">2</span></span>。</div>
          <div><b>例 4</b>　{ 3x−2y＝11 ①，2x＋3y＝16 ② }：①×3 得 9x−6y＝33 ③，②×2 得 4x＋6y＝32 ④；③＋④ 得 13x＝65，x＝5；代入①得 y＝2。</div>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ================= 05 应用（一） ================= -->
<section class="page" id="p5">
  <div class="bar">
    <span class="mark"></span><h2>二元一次方程组的应用（一）</h2>
    <span class="desc">找出两个等量关系，列出两个方程</span>
    <div class="acts"><span class="chip">2.4 节 · <b>应用</b></span><span class="chip">点步骤，看木箱问题</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>木箱问题：1 000 块正方形木板、2 000 块长方形木板，恰好用完</h3>
        <div class="seg" data-state="p5">
          <button data-v="0" class="on">① 读图</button>
          <button data-v="1">② 列表</button>
          <button data-v="2">③ 列方程组</button>
          <button data-v="3">④ 解与答</button>
        </div>
      </div>
      <svg id="p5-svg" aria-label="竖式与横式木箱的木板数量关系"></svg>
      <div class="stage-foot" id="p5-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>列方程组解应用题</h3><span class="sub">一般步骤</span></div>
        <div class="law">
          <div class="law-item"><b>①</b><span><i>审题</i>：搞清已知和未知，找出<b>两个等量关系</b>。</span></div>
          <div class="law-item"><b>②</b><span><i>设元</i>：设两个未知数，并用含未知数的式子表示相关量。</span></div>
          <div class="law-item"><b>③</b><span><i>列</i>：根据两个等量关系列出两个方程，组成方程组。</span></div>
          <div class="law-item"><b>④</b><span><i>解</i>：解方程组；<i>验</i>：检验是否符合题意；<i>答</i>：写出答案。</span></div>
        </div>
      </div>
      <div class="card">
        <div class="card-head"><h3>例 1 · 表格分析</h3><span class="sub">竖式 x 个，横式 y 个</span></div>
        <div class="tblwrap">
          <table class="tbl">
            <tr><th>类别</th><th>x 个竖式</th><th>y 个横式</th><th>合计</th></tr>
            <tr><td class="l">正方形木板</td><td>x</td><td>2y</td><td class="hl">1 000</td></tr>
            <tr><td class="l">长方形木板</td><td>4x</td><td>3y</td><td class="hl">2 000</td></tr>
          </table>
        </div>
        <div class="mini-note">每列、每行都对应一个等量关系：x＋2y＝1 000，4x＋3y＝2 000。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>例 1 · 解答与变式</h3><span class="sub">怎么解更简便？</span></div>
        <div class="solve">
          <div>①×4−②，得 5y＝2 000，y＝400；代入①得 x＝200。</div>
          <div>答：竖式木箱 200 个，横式木箱 400 个。</div>
          <div><b>变式</b>　若正方形木板 500 块、长方形木板 1 001 块：①×4−② 得 5y＝999，y 不是整数，不能恰好用完。</div>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ================= 06 应用（二） ================= -->
<section class="page" id="p6">
  <div class="bar">
    <span class="mark"></span><h2>二元一次方程组的应用（二）</h2>
    <span class="desc">用方程组刻画实际情境中的数量关系</span>
    <div class="acts"><span class="chip">2.4 节 · <b>例 2 · 例 3</b></span><span class="chip">点步骤，看金属棒问题</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>金属棒的长度 l＝pt＋q：测两组数据，求 p、q</h3>
        <div class="seg" data-state="p6">
          <button data-v="0" class="on">① 读条件</button>
          <button data-v="1">② 列方程组</button>
          <button data-v="2">③ 解 p、q</button>
          <button data-v="3">④ 求温度</button>
        </div>
      </div>
      <svg id="p6-svg" aria-label="金属棒长度与温度的关系及求解步骤"></svg>
      <div class="stage-foot" id="p6-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>例 2 · 金属棒</h3><span class="sub">教材例 2</span></div>
        <div class="solve">
          <div>当 t＝100 ℃ 时 l＝2.002 m；当 t＝500 ℃ 时 l＝2.01 m。</div>
          <div>{ 100p＋q＝2.002 ①，500p＋q＝2.01 ② }</div>
          <div>②−①，得 400p＝0.008，p＝0.000 02；代入①得 q＝2。</div>
          <div>l＝0.000 02t＋2；当 l＝2.016 时，t＝800（℃）。</div>
        </div>
      </div>
      <div class="card">
        <div class="card-head"><h3>例 3 · 营养快餐</h3><span class="sub">未知量多时怎么设？</span></div>
        <div class="solve">
          <div>总质量 300 g；蛋白质＋脂肪占 50%；矿物质是脂肪的 2 倍；蛋白质＋碳水化合物占 85%。</div>
          <div>设蛋白质 x g、脂肪 y g，则矿物质 2y g、碳水化合物 (300×85%−x) g。</div>
          <div>{ x＋y＝150，−x＋2y＝−105 } ⇒ y＝15，x＝135。</div>
          <div>蛋白质 135 g（45%）、脂肪 15 g（5%）、矿物质 30 g（10%）、碳水化合物 120 g（40%）。</div>
        </div>
      </div>
      <div class="card">
        <div class="card-head"><h3>方法提示</h3><span class="sub">设元的技巧</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>未知量较多时，抓住<b>与其他量都有关系</b>的量设未知数，其余量用含未知数的式子表示。</span></div>
          <div class="law-item"><b>·</b><span>同一实际问题往往可以列<b>不同的方程组</b>，解法简便、符合实际的是好选择。</span></div>
          <div class="law-item"><b>·</b><span>求出解后要<b>检验</b>：是否符合实际意义（质量、人数、百分数合计 100% 等）。</span></div>
        </div>
        <div class="mini-note">如例 3 中百分比之和：45%＋5%＋10%＋40%＝100% ✓</div>
      </div>
    </div>
  </div>
</section>

<!-- ================= 07 三元一次方程组 ================= -->
<section class="page" id="p7">
  <div class="bar">
    <span class="mark"></span><h2>三元一次方程组及其解法</h2>
    <span class="desc">消元：三元 → 二元 → 一元</span>
    <div class="acts"><span class="chip">2.5 节 · <b>选学内容</b></span><span class="chip">点步骤，看消元路线</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>解 { 3x＋2y＋z＝13 ①，x＋5y＋2z＝7 ②，2x＋3y−z＝12 ③ }</h3>
        <div class="seg" data-state="p7">
          <button data-v="0" class="on">① 消 z：①＋③</button>
          <button data-v="1">② ①×2−②</button>
          <button data-v="2">③ 解二元一次方程组</button>
          <button data-v="3">④ 回代求 z</button>
        </div>
      </div>
      <svg id="p7-svg" aria-label="三元一次方程组的消元路线"></svg>
      <div class="stage-foot" id="p7-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>三元一次方程（组）</h3><span class="sub">概念</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>含有<b>三个未知数</b>，且含有未知数的项的次数都是<b>一次</b>的方程，叫作<i>三元一次方程</i>。</span></div>
          <div class="law-item"><b>·</b><span>由三个一次方程组成，并且含有三个未知数的方程组，叫作<i>三元一次方程组</i>。</span></div>
          <div class="law-item"><b>·</b><span>同时满足方程组中各个方程的解，叫作这个三元一次方程组的解。</span></div>
        </div>
        <div class="mini-note">如 { x＋y＋z＝54，x＝2y，y＋z＝x＋2 } 的解是 { x＝20，y＝10，z＝24 }。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>解法思想与例 1</h3><span class="sub">代入 · 加减</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>基本思想仍是<b>消元</b>：三元一次方程组 → 二元一次方程组 → 一元一次方程。</span></div>
          <div class="law-item"><b>·</b><span>消元方法仍是<i>代入法</i>或<i>加减法</i>。</span></div>
        </div>
        <div class="example-card" style="padding:0;">
          <p><b>例 1</b>　{ x＋2y−z＝1 ①，2x−y＋z＝−2 ②，x＝y−z ③ }：把③代入①②，消去 x，得 { 3y−2z＝1，y−z＝−2 }，解得 y＝5，z＝7；代入③得 x＝−2。</p>
        </div>
      </div>
      <div class="card">
        <div class="card-head"><h3>例 2 · 怎么选消哪个元？</h3><span class="sub">看系数的特点</span></div>
        <div class="solve" style="padding-top:2px;">
          <div>①＋③ 消 z：5x＋5y＝25 ④（即 x＋y＝5）；</div>
          <div>①×2−② 消 z：5x−y＝19 ⑤；</div>
          <div>④−⑤：6y＝6，y＝1；代入⑤得 x＝4；</div>
          <div>把 x＝4，y＝1 代入①：12＋2＋z＝13，z＝−1。</div>
          <div>所以 { x＝4，y＝1，z＝−1 }。</div>
        </div>
        <div class="mini-note">z 的系数 1、2、−1 最简单，所以先消 z——两次消元要消<b>同一个</b>未知数。</div>
      </div>
    </div>
  </div>
</section>

<!-- ================= 08 考点测评 ================= -->
<section class="page" id="p8">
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
          <span><b>了解</b>二元一次方程（组）及其解</span>
          <span><b>掌握</b>代入法与加减法</span>
          <span><b>会</b>列方程组解实际问题</span>
        </div>
      </div>
      <div class="card">
        <div class="card-head" style="padding-bottom:3px;"><h3>本章考点清单</h3><span class="sub">十二道题逐条对应，错哪条补哪条</span></div>
        <div class="kp-list">
          <div><b>二元一次方程的概念</b><span>2.1</span></div>
          <div><b>检验方程的解</b><span>2.1</span></div>
          <div><b>用含 x 的式子表示 y</b><span>2.1</span></div>
          <div><b>二元一次方程组的概念</b><span>2.2</span></div>
          <div><b>二元一次方程组的解</b><span>2.2</span></div>
          <div><b>代入消元法</b><span>2.3</span></div>
          <div><b>加减消元法的选择</b><span>2.3</span></div>
          <div><b>解二元一次方程组</b><span>2.3</span></div>
          <div><b>列方程组表示数量关系</b><span>2.2 · 2.4</span></div>
          <div><b>方程的正整数解</b><span>2.1 · 2.4</span></div>
          <div><b>三元一次方程组</b><span>2.5</span></div>
          <div><b>消元思想</b><span>2.5</span></div>
        </div>
      </div>
    </div>
    <div class="card q-side">
      <div class="card-head"><h3>本次得分</h3><span class="sub" id="q-count">0 / 12</span></div>
      <div class="score"><b id="q-score">0</b><span>分（按百分制折算）</span></div>
      <div class="dots" id="q-dots"></div>
      <div class="level" id="q-level">开始作答后给出分档评价</div>
      <div class="band" id="q-band">
        <div data-b="low"><b>0—59 分</b>需要巩固：回看 2.1—2.3 的概念与例题</div>
        <div data-b="mid"><b>60—79 分</b>基本掌握：重点补错题涉及的小节</div>
        <div data-b="high"><b>80—100 分</b>熟练：可以进入第 3 章的学习</div>
      </div>
      <div class="card-head" style="padding-top:0;"><h3>自测建议</h3><span class="sub">做完再看解析</span></div>
      <div class="q-guide">
        <div><i>·</i><span>先独立作答，<b>再</b>看解析；错题回到对应小节重看例题。</span></div>
        <div><i>·</i><span>本章三大失分点：<b>代入时漏括号</b>、<b>加减相减时漏项</b>、<b>应用题不检验</b>。</span></div>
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

<!-- ================= 09 小结与作业 ================= -->
<section class="page" id="p9">
  <div class="bar">
    <span class="mark"></span><h2>小结与作业</h2>
    <span class="desc">一张图收拢全章：方程 → 方程组 → 消元 → 应用</span>
    <div class="acts"><span class="chip">小结与反思</span><span class="chip">目标与评定 · <b>作业</b></span></div>
  </div>
  <div class="p7-grid">
    <div class="card">
      <div class="card-head"><h3>本章知识结构</h3><span class="sub">消元 · 转化 · 建模</span></div>
      <div class="mind">
        <div class="row">
          <div class="lb">二元一次方程</div>
          <div class="boxes">
            <div class="bx">定义<b>两个未知数 · 次数都是 1</b></div>
            <span class="ar">＋</span>
            <div class="bx">解<b>一对值 · 有无数个解</b></div>
          </div>
        </div>
        <div class="row">
          <div class="lb">二元一次方程组</div>
          <div class="boxes">
            <div class="bx">两个一次方程<b>两个未知数</b></div>
            <span class="ar">＋</span>
            <div class="bx">方程组的解<b>同时满足两个方程</b></div>
          </div>
        </div>
        <div class="row">
          <div class="lb">解法</div>
          <div class="boxes">
            <div class="bx">代入消元法<b>变形 → 代入 → 回代 → 写解</b></div>
            <span class="ar">＋</span>
            <div class="bx">加减消元法<b>化系数 → 加减 → 求解 → 回代</b></div>
            <span class="ar">→</span>
            <div class="bx">消元<b>二元 → 一元</b></div>
          </div>
        </div>
        <div class="row">
          <div class="lb">三元一次方程组</div>
          <div class="boxes">
            <div class="bx">消元<b>三元 → 二元 → 一元</b></div>
            <span class="ar">→</span>
            <div class="bx">同一元两次消去<b>代入法或加减法</b></div>
          </div>
        </div>
        <div class="row">
          <div class="lb">应用</div>
          <div class="boxes">
            <div class="bx">审题<b>找两个等量关系</b></div>
            <span class="ar">→</span>
            <div class="bx">设元 · 列方程组<b>两个未知数 · 两个方程</b></div>
            <span class="ar">→</span>
            <div class="bx">解 · 验 · 答<b>检验是否符合题意</b></div>
          </div>
        </div>
      </div>
      <div class="card-head" style="padding-top:0;"><h3>三种思想方法</h3><span class="sub">本章反复用</span></div>
      <div class="idea">
        <div><b>消元</b><span>把未知数的个数由多化少、逐一解决——化未知为已知。</span></div>
        <div><b>转化</b><span>三元一次方程组 → 二元一次方程组 → 一元一次方程，层层转化。</span></div>
        <div><b>建模</b><span>从实际问题中抽象出两个等量关系，建立方程组的模型。</span></div>
      </div>
      <div class="quote" style="margin:auto 20px 16px;">全章主线：实际问题 <b>—抽象→</b> 二元一次方程组 <b>—消元→</b> 一元一次方程 <b>—求解回代→</b> 方程组的解 <b>—检验→</b> 实际问题的答案。</div>
    </div>
    <div class="side">
      <div class="card">
        <div class="card-head"><h3>五个易错点</h3><span class="sub">对照检查</span></div>
        <div class="warn">
          <div><i>·</i><span><b>方程组的解必须同时满足两个方程</b>，只满足一个不行。</span></div>
          <div><i>·</i><span><b>代入时漏括号</b>：用 x＋10 代替 y 时，要写 2y＝2(x＋10) 的形式，注意符号。</span></div>
          <div><i>·</i><span><b>相减时漏项</b>：①−② 是左边每一项都减，右边也减。</span></div>
          <div><i>·</i><span><b>应用题不检验</b>：人数、物品数应为正整数，百分数合计为 100%。</span></div>
          <div><i>·</i><span><b>三元消元不一致</b>：两次消元必须消去同一个未知数。</span></div>
        </div>
      </div>
      <div class="card">
        <div class="card-head"><h3>作业</h3><span class="sub">教材第 70—73 页 目标与评定</span></div>
        <div class="hw">
          <div class="grp"><b>A 组 · 必做</b><p>2.1—2.4 课内练习与作业题 A 组：列方程（组）、用代入法与加减法解方程组、列方程组解应用题。</p></div>
          <div class="grp"><b>B 组 · 选做</b><p>作业题 B 组：含参数的方程组的解、较复杂的实际应用。</p></div>
          <div class="grp"><b>C 组 · 拓展</b><p>阅读材料《九章算术》中的“方程”；综合实践活动：探寻运动会中可以用方程解决的问题。</p></div>
        </div>
      </div>
      <div class="card">
        <div class="card-head"><h3>目标达成自评</h3><span class="sub">对照教材目标</span></div>
        <div class="warn" style="gap:7px;">
          <div><i>★</i><span><b>了解</b>二元一次方程、二元一次方程组及其解的概念</span></div>
          <div><i>★</i><span><b>会</b>用代入消元法、加减消元法解二元一次方程组</span></div>
          <div><i>★</i><span><b>会</b>列二元一次方程组解决简单的实际问题</span></div>
          <div><i>★</i><span><b>了解</b>三元一次方程组及其解法（选学）</span></div>
        </div>
      </div>
    </div>
  </div>
</section>
'''

JS = r'''
/* ================= 第 2 章 绘制 ================= */
function brace(x, y, h, w, o){
  o = o || {}; w = w || 22;
  var mid = y + h / 2, r = Math.min(w, h / 8);
  var d = 'M ' + (x + w) + ' ' + y + ' Q ' + x + ' ' + y + ' ' + x + ' ' + (y + r) +
    ' L ' + x + ' ' + (mid - r) + ' Q ' + x + ' ' + mid + ' ' + (x - w * 0.5) + ' ' + mid +
    ' Q ' + x + ' ' + mid + ' ' + x + ' ' + (mid + r) +
    ' L ' + x + ' ' + (y + h - r) + ' Q ' + x + ' ' + (y + h) + ' ' + (x + w) + ' ' + (y + h);
  return path(d, { stroke: o.stroke || INK, w: o.w || 3.4, cap: 'round', join: 'round', op: o.op });
}
/* 方程组：x 为大括号左侧留白起点，lines: [[左式, 右编号], ...] */
function eqsys(x, y, lines, o){
  o = o || {};
  var fs = o.size || 34, lh = o.lh || Math.round(fs * 1.5);
  var h = (lines.length - 1) * lh + fs + 6;
  brace(x + 16, y - 4, h + 6, 20, { stroke: o.stroke || INK, op: o.op });
  lines.forEach(function(L, i){
    var ty = y + fs * 0.82 + i * lh;
    txt(x + 52, ty, L[0], { anchor: 'start', size: fs, fill: o.fill || INK, weight: o.weight || 600, op: o.op });
    if (L[1]) txt(x + 52 + textW(L[0], fs) * 1.06 + 30, ty, L[1], { anchor: 'start', size: Math.round(fs * 0.72), fill: o.labelFill || BRZ, op: o.op });
  });
  return h;
}
/* 富文本行：字符串与分式混排。返回末端 x */
function segW(s, fs){ return typeof s === 'string' ? textW(s, fs) * 1.06 : Math.max(textW(s.fr[0], fs), textW(s.fr[1], fs)) * 1.04 + 18; }
function richLine(x, y, segs, o){
  o = o || {}; var fs = o.size || 30, cx = x, op = (o.op == null ? 1 : o.op);
  segs.forEach(function(s){
    if (typeof s === 'string'){
      txt(cx, y, s, { anchor: 'start', size: fs, fill: o.fill || INK, weight: o.weight || 500, op: op }); cx += segW(s, fs);
    } else {
      var w = segW(s, fs) - 2;
      var g = el('g', null, activeSvg); g.setAttribute('opacity', op);
      sfrac(cx + w / 2, y - fs * 0.30, s.fr[0], s.fr[1], { size: Math.round(fs * 0.82), fill: o.fill || INK, parent: g });
      cx += w + 2;
    }
  });
  return cx;
}
/* 步骤盒子 */
function stepBox(x, y, w, h, idx, cur, lines, o){
  o = o || {};
  var on = idx === cur, past = idx < cur, future = idx > cur, op = future ? 0.36 : 1;
  rect(x, y, w, h, { rx: 14, fill: on ? '#FFF6E6' : '#FFFCF4', stroke: on ? RED : 'rgba(122,96,60,.22)', w: on ? 2.8 : 1.4, op: op });
  circle(x + 34, y + h / 2, 17, { fill: on ? RED : (past ? JADE : LN), op: op });
  txt(x + 34, y + h / 2 + 6, String(idx + 1), { size: 22, fill: '#FFF8EC', weight: 700, op: op });
  var lh = o.lh || 36, fs = o.size || 30;
  lines.forEach(function(L, i){
    var ly = y + h / 2 + fs * 0.34 + (i - (lines.length - 1) / 2) * lh;
    if (typeof L === 'string') txt(x + 68, ly, L, { anchor: 'start', size: fs, fill: o.fill || INK, weight: on ? 600 : 500, op: op });
    else richLine(x + 68, ly, L, { size: fs, fill: o.fill || INK, weight: on ? 600 : 500, op: op });
  });
}

/* ---------- P1 二元一次方程 ---------- */
function drawP1(){
  var svg = $('#p1-svg'); if (!svg) return;
  var v = view(svg, 1800), H = v.H;
  var k = ST.p1 || 0;
  var xs = ['−2', '0', '3', '4', '…'], ys = [8, 5, null, -1], cxs = [1010, 1150, 1290, 1430, 1600];
  /* 左边：变形 */
  txt(420, 96, '3x ＋ 2y ＝ 10', { size: 56, fill: INK, weight: 700 });
  arrow(420, 122, 420, 158, { stroke: BRZ, size: 12 });
  txt(448, 148, '移项', { anchor: 'start', size: 22, fill: BRZ });
  txt(420, 212, '2y ＝ 10 − 3x', { size: 48, fill: INK, weight: 600 });
  arrow(420, 238, 420, 274, { stroke: BRZ, size: 12 });
  txt(448, 264, '两边同除以 2', { anchor: 'start', size: 22, fill: BRZ });
  txt(470, 352, 'y ＝ 5 −', { anchor: 'end', size: 48, fill: RED, weight: 700 });
  sfrac(506, 334, '3', '2', { size: 32, fill: RED });
  txt(532, 352, 'x', { anchor: 'start', size: 48, fill: RED, weight: 700 });
  /* 右边：表格 */
  rect(900, 56, 840, 300, { rx: 18, fill: '#FFFCF4', stroke: 'rgba(122,96,60,.28)', w: 1.6 });
  rect(cxs[k] - 56, 84, 112, 244, { rx: 12, fill: 'rgba(168,64,45,.09)', stroke: RED, w: 2.6 });
  txt(934, 162, 'x', { size: 36, fill: INK2, weight: 700 });
  txt(934, 286, 'y', { size: 36, fill: INK2, weight: 700 });
  xs.forEach(function(s, i){ txt(cxs[i], 162, s, { size: 40, fill: i === k ? RED : INK, weight: 600, num: i < 4 }); });
  ys.forEach(function(yv, i){
    if (i === 2) sfrac(cxs[i], 274, '1', '2', { size: 30, fill: i === k ? RED : INK });
    else txt(cxs[i], 286, i === 4 ? '…' : fmt(yv), { size: 40, fill: i === k ? RED : INK, weight: 600, num: true });
  });
  /* 验证条 */
  var Vt = [
    ['−2', '8', '3×(−2)＋2×8＝−6＋16＝10'],
    ['0', '5', '3×0＋2×5＝0＋10＝10'],
    ['3', '1/2', '3×3＋2×1/2＝9＋1＝10'],
    ['4', '−1', '3×4＋2×(−1)＝12−2＝10']
  ][k];
  rect(900, 386, 840, 96, { rx: 14, fill: 'rgba(223,237,228,.65)', stroke: 'rgba(62,107,91,.35)', w: 1.5 });
  txt(930, 426, '把 x＝' + Vt[0] + ' 代入：' + Vt[2] + ' ✓', { anchor: 'start', size: 27, fill: JADE, weight: 600 });
  txt(930, 464, '所以 x＝' + Vt[0] + '，y＝' + Vt[1] + ' 是方程 3x＋2y＝10 的一个解。', { anchor: 'start', size: 24, fill: INK2 });
  $('#p1-foot').innerHTML = 'x 每取一个值，y 就随之唯一确定；x 可以取任意实数，所以二元一次方程 3x＋2y＝10 有<b>无数个解</b>。';
}

/* ---------- P2 方程组和它的解 ---------- */
function drawP2(){
  var svg = $('#p2-svg'); if (!svg) return;
  var v = view(svg, 1800), H = v.H;
  var k = ST.p2 || 0;
  /* 两架天平 */
  function balance(cx, top, left, right, cap){
    line(cx, top + 8, cx, top + 96, { stroke: BRZ, w: 5 });
    path('M ' + (cx - 30) + ' ' + (top + 96) + ' L ' + (cx + 30) + ' ' + (top + 96), { stroke: BRZ, w: 6, cap: 'round' });
    line(cx - 150, top, cx + 150, top, { stroke: INK, w: 4, cap: 'round' });
    circle(cx, top, 6, { fill: BRZ });
    [-150, 150].forEach(function(dx){
      var px = cx + dx;
      line(px, top, px - 44, top + 62, { stroke: LN2, w: 1.6 });
      line(px, top, px + 44, top + 62, { stroke: LN2, w: 1.6 });
      path('M ' + (px - 50) + ' ' + (top + 62) + ' Q ' + px + ' ' + (top + 92) + ' ' + (px + 50) + ' ' + (top + 62), { stroke: BRZ, w: 3, fill: 'rgba(244,231,202,.55)' });
    });
    txt(cx - 150, top + 46, left, { size: 25, fill: INK, weight: 600 });
    txt(cx + 150, top + 46, right, { size: 25, fill: INK, weight: 600 });
    txt(cx, top + 132, cap, { size: 30, fill: RED, weight: 700 });
  }
  balance(430, 66, '苹果 x 克 ＋ 梨 y 克', '200 克', 'x＋y＝200');
  balance(1310, 66, '苹果 x 克 ＋ 10 克', '梨 y 克', 'y＝x＋10');
  /* 表格 */
  var cxs = [640, 880, 1120, 1360, 1600], xv = [85, 90, 95, 100, 105];
  rect(250, 250, 1420, 236, { rx: 16, fill: '#FFFCF4', stroke: 'rgba(122,96,60,.28)', w: 1.5 });
  rect(cxs[k] - 56, 256, 112, 224, { rx: 10, fill: 'rgba(168,64,45,.08)', stroke: RED, w: 2.6 });
  txt(276, 304, 'x', { anchor: 'start', size: 34, fill: INK2, weight: 700 });
  txt(276, 360, 'y₁＝200−x', { anchor: 'start', size: 24, fill: INK2 });
  txt(276, 420, 'y₂＝x＋10', { anchor: 'start', size: 24, fill: INK2 });
  xv.forEach(function(x, i){ txt(cxs[i], 304, String(x), { size: 38, fill: i === k ? RED : INK, weight: 600, num: true }); });
  xv.forEach(function(x, i){
    txt(cxs[i], 360, String(200 - x), { size: 38, fill: i === k ? RED : INK, weight: 600, num: true });
    txt(cxs[i], 420, String(x + 10), { size: 38, fill: i === k ? RED : INK, weight: 600, num: true });
  });
  if (k === 2){
    txt(1120, 470, '两行相等：y₁＝y₂＝105', { size: 24, fill: JADE, weight: 700 });
  }
  var foot = $('#p2-foot');
  if (k === 2) foot.innerHTML = '当 x＝95 时，y₁＝105，y₂＝105：<b>同一个 x 使两个方程的 y 相等</b>，所以 { x＝95，y＝105 } 是方程组的解。';
  else foot.innerHTML = '把 x＝' + xv[k] + ' 代入两个方程：y₁＝' + (200 - xv[k]) + '，y₂＝' + (xv[k] + 10) + '，不相等——这对值<b>只满足一个方程</b>，不是方程组的解。';
}

/* ---------- P3 代入消元法 ---------- */
function drawP3(){
  var svg = $('#p3-svg'); if (!svg) return;
  var v = view(svg, 1800), H = v.H;
  var s = ST.p3 || 0;
  var steps = [
    [['把 ② 代入 ①：x ＋ (x＋10) ＝ 200'], ['这样就把 y 换成了 x＋10，方程中只剩一个未知数 x']],
    [['去括号：2x ＋ 10 ＝ 200，2x ＝ 190'], ['解一元一次方程，得 x ＝ 95']],
    [['把 x＝95 代入 ②：y ＝ 95＋10'], ['得 y ＝ 105']],
    [['所以方程组的解是 { x＝95，y＝105 }'], ['检验：95＋105＝200 ✓，105＝95＋10 ✓']]
  ];
  var ys = [44, 160, 276, 392];
  for (var i = 0; i < 4; i++){
    stepBox(120, ys[i], 980, 100, i, s, steps[i], { size: 30 });
    if (i < 3) arrow(160, ys[i] + 100, 160, ys[i] + 114, { stroke: BRZ, size: 9, w: 2 });
  }
  /* 右侧方程组 */
  rect(1150, 44, 590, 300, { rx: 18, fill: '#FFFCF4', stroke: 'rgba(122,96,60,.28)', w: 1.6 });
  txt(1184, 92, '原方程组', { anchor: 'start', size: 24, fill: INK3 });
  eqsys(1230, 120, [['x＋y＝200', '①'], ['y＝x＋10', '②']], { size: 40, lh: 64, fill: INK });
  if (s === 0){
    /* ② 中的 y 指向 ① 中的 y */
    line(1570, 184, 1570, 128, { stroke: RED, w: 3, dash: '7 5' });
    arrow(1570, 128, 1412, 128, { stroke: RED, size: 12, w: 3 });
    txt(1184, 318, '② 已经用 x 表示 y → 代入 ①', { anchor: 'start', size: 24, fill: RED, weight: 600 });
  } else if (s === 2 || s === 3){
    txt(1184, 318, '把 x＝95 代回 ② 求 y', { anchor: 'start', size: 24, fill: JADE, weight: 600 });
  } else {
    txt(1184, 318, '一元一次方程：x＋(x＋10)＝200', { anchor: 'start', size: 23, fill: INK2 });
  }
  /* 右下：消元示意 */
  rect(1150, 358, 590, 80, { rx: 14, fill: 'rgba(244,231,202,.5)', stroke: 'rgba(122,96,60,.2)', w: 1.4 });
  txt(1184, 408, '二元一次方程组', { anchor: 'start', size: 26, fill: INK2 });
  arrow(1410, 398, 1480, 398, { stroke: RED, size: 11, w: 2.6 });
  txt(1494, 408, '一元一次方程', { anchor: 'start', size: 26, fill: RED, weight: 700 });
  txt(1184, 470, '思想：消元（把“二元”化为“一元”）', { anchor: 'start', size: 23, fill: BRZ });
  var foot = [
    '<b>代入消元法</b>：把 ② 中的 y 用含 x 的式子 x＋10 代替，代入 ①，消去未知数 y，得到一个一元一次方程。',
    '解这个一元一次方程：2x＋10＝200 ⇒ x＝95。',
    '把求得的 x＝95 代回 ②（也可代入 ①），求出另一个未知数 y＝105。',
    '写出方程组的解 { x＝95，y＝105 }；口算检验：x＋y＝200 ✓，y＝x＋10 ✓。'
  ][s];
  $('#p3-foot').innerHTML = foot;
}

/* ---------- P4 加减消元法 ---------- */
function drawP4(){
  var svg = $('#p4-svg'); if (!svg) return;
  var v = view(svg, 1800), H = v.H;
  var m = ST.p4m || 0, s = ST.p4s || 0;
  var title = $('#p4-title');
  if (m === 0) title.textContent = '例 3：解 { 2s＋3t＝2 ①，2s−6t＝−1 ② }——s 的系数相同';
  else title.textContent = '例 4：解 { 3x−2y＝11 ①，2x＋3y＝16 ② }——y 的系数互为相反数';
  var steps, sysLines, panelNote, foots;
  if (m === 0){
    sysLines = [['2s＋3t＝2', '①'], ['2s−6t＝−1', '②']];
    steps = [
      [['两个方程中 s 的系数都是 2'], ['系数相同 → 把 ① 与 ② 两边分别相减']],
      [['①−②：(2s＋3t)−(2s−6t)＝2−(−1)'], ['3t＋6t＝3，即 9t＝3']],
      [['解得 t＝1/3；把 t 代入 ①：2s＋3×1/3＝2'], ['2s＋1＝2，2s＝1，s＝1/2']],
      [['所以方程组的解是 { s＝1/2，t＝1/3 }'], ['检验：2×1/2＋3×1/3＝2 ✓，2×1/2−6×1/3＝−1 ✓']]
    ];
    panelNote = ['①−②：左边减左边，右边减右边', 's 的系数相同 → 相减消去 s'];
  } else {
    sysLines = [['3x−2y＝11', '①'], ['2x＋3y＝16', '②']];
    steps = [
      [['y 的系数分别是 −2 和 3，绝对值不同'], ['先把 y 的系数化成相反数：①×3，②×2']],
      [['①×3：9x−6y＝33 ③'], ['②×2：4x＋6y＝32 ④']],
      [['③＋④：(9x＋4x)＋(−6y＋6y)＝33＋32'], ['13x＝65，解得 x＝5']],
      [['把 x＝5 代入 ①：3×5−2y＝11'], ['−2y＝−4，y＝2；所以 { x＝5，y＝2 }']]
    ];
    panelNote = ['y 的系数 −2 与 3 互为相反数（变形后）', '互为相反数 → 相加消去 y'];
  }
  var ys = [28, 132, 236, 340];
  for (var i = 0; i < 4; i++){
    stepBox(120, ys[i], 980, 92, i, s, steps[i], { size: 28 });
    if (i < 3) arrow(160, ys[i] + 92, 160, ys[i] + 103, { stroke: BRZ, size: 9, w: 2 });
  }
  rect(1150, 28, 590, 292, { rx: 18, fill: '#FFFCF4', stroke: 'rgba(122,96,60,.28)', w: 1.6 });
  txt(1184, 74, '原方程组', { anchor: 'start', size: 24, fill: INK3 });
  eqsys(1230, 98, sysLines, { size: 40, lh: 64, fill: INK });
  txt(1184, 242, panelNote[0], { anchor: 'start', size: 23, fill: INK2 });
  txt(1184, 292, panelNote[1], { anchor: 'start', size: 24, fill: RED, weight: 600 });
  rect(1150, 334, 590, 76, { rx: 14, fill: 'rgba(244,231,202,.5)', stroke: 'rgba(122,96,60,.2)', w: 1.4 });
  txt(1184, 382, '二元一次方程组', { anchor: 'start', size: 26, fill: INK2 });
  arrow(1410, 372, 1480, 372, { stroke: RED, size: 11, w: 2.6 });
  txt(1494, 382, '一元一次方程', { anchor: 'start', size: 26, fill: RED, weight: 700 });
  txt(1184, 448, '系数相同 → 相减；系数互为相反数 → 相加', { anchor: 'start', size: 23, fill: BRZ });
  foots = m === 0 ? [
    '观察系数：两个方程中 s 的系数都是 2，可以直接相减消去 s。',
    '①−②：左边相减得 9t，右边 2−(−1)＝3，得到一元一次方程 9t＝3。',
    '解出 t＝1/3，再代回 ① 求 s：2s＋1＝2，s＝1/2。',
    '方程组的解 { s＝1/2，t＝1/3 }。加减法把“二元”一步消成“一元”。'
  ] : [
    'y 的系数是 −2 与 3，需要先把它们化成互为相反数：①×3，②×2。',
    '①×3 得 9x−6y＝33 ③；②×2 得 4x＋6y＝32 ④。注意每一项都要乘。',
    '③＋④：y 的项 −6y＋6y＝0 被消去，得 13x＝65，x＝5。',
    '把 x＝5 代入 ①，15−2y＝11，y＝2，所以 { x＝5，y＝2 }。'
  ];
  $('#p4-foot').innerHTML = foots[s];
}

/* ---------- P5 应用（一） ---------- */
function drawP5(){
  var svg = $('#p5-svg'); if (!svg) return;
  var v = view(svg, 1800), H = v.H;
  var s = ST.p5 || 0;
  var dim = function(i){ return i > s ? 0.25 : 1; };
  /* 两个木箱示意 */
  function boxFig(x0, kind){
    var op = dim(0);
    if (kind === 0){
      txt(x0, 44, '竖式木箱', { anchor: 'start', size: 28, fill: INK, weight: 700, op: op });
      for (var i = 0; i < 4; i++) rect(x0 + i * 48, 58, 44, 100, { fill: 'rgba(198,161,91,.28)', stroke: BRZ, w: 2.4, rx: 4, op: op });
      rect(x0 + 48, 166, 96, 96, { fill: 'rgba(168,64,45,.14)', stroke: RED, w: 2.6, rx: 4, op: op });
      txt(x0, 296, '1 个正方形 ＋ 4 个长方形', { anchor: 'start', size: 23, fill: INK2, op: op });
    } else {
      txt(x0, 44, '横式木箱', { anchor: 'start', size: 28, fill: INK, weight: 700, op: op });
      for (var j = 0; j < 3; j++) rect(x0 + j * 100, 58, 92, 66, { fill: 'rgba(198,161,91,.28)', stroke: BRZ, w: 2.4, rx: 4, op: op });
      rect(x0, 132, 92, 92, { fill: 'rgba(168,64,45,.14)', stroke: RED, w: 2.6, rx: 4, op: op });
      rect(x0 + 100, 132, 92, 92, { fill: 'rgba(168,64,45,.14)', stroke: RED, w: 2.6, rx: 4, op: op });
      txt(x0, 296, '2 个正方形 ＋ 3 个长方形', { anchor: 'start', size: 23, fill: INK2, op: op });
    }
  }
  boxFig(110, 0);
  boxFig(500, 1);
  /* 右边：列表 */
  var op1 = dim(1);
  rect(900, 38, 840, 232, { rx: 16, fill: '#FFFCF4', stroke: 'rgba(122,96,60,.28)', w: 1.5, op: op1 });
  txt(930, 80, '设竖式木箱 x 个，横式木箱 y 个', { anchor: 'start', size: 25, fill: INK2, op: op1 });
  txt(930, 130, '正方形木板：x ＋ 2y ＝ 1 000', { anchor: 'start', size: 31, fill: INK, weight: 600, op: op1 });
  txt(930, 178, '长方形木板：4x ＋ 3y ＝ 2 000', { anchor: 'start', size: 31, fill: INK, weight: 600, op: op1 });
  txt(930, 232, '两个等量关系 → 两个方程 → 方程组', { anchor: 'start', size: 23, fill: RED, op: op1 });
  /* 下方：求解 */
  var op2 = dim(2), op3 = dim(3);
  txt(110, 356, '①×4 − ②：', { anchor: 'start', size: 30, fill: INK, weight: 600, op: op2 });
  txt(300, 356, '(4x＋8y) − (4x＋3y) ＝ 4 000 − 2 000', { anchor: 'start', size: 30, fill: INK, op: op2 });
  txt(110, 410, '5y ＝ 2 000，y ＝ 400；代入 ①：x ＋ 800 ＝ 1 000，x ＝ 200', { anchor: 'start', size: 30, fill: INK, weight: 600, op: op2 });
  rect(110, 440, 1630, 66, { rx: 14, fill: 'rgba(223,237,228,.6)', stroke: 'rgba(62,107,91,.3)', w: 1.4, op: op3 });
  txt(140, 483, '答：做竖式木箱 200 个，横式木箱 400 个，恰好把库存的 1 000 块正方形木板和 2 000 块长方形木板用完。', { anchor: 'start', size: 26, fill: JADE, weight: 600, op: op3 });
  var foot = [
    '数一数：做 1 个竖式木箱用 <b>1 块正方形、4 块长方形</b>木板；做 1 个横式木箱用 <b>2 块正方形、3 块长方形</b>木板。',
    '设竖式木箱 x 个、横式木箱 y 个，分别数正方形木板与长方形木板的块数，得到两个等量关系。',
    '正方形木板：x＋2y＝1 000 ①；长方形木板：4x＋3y＝2 000 ②。两个方程合起来就是方程组。',
    '①×4−② 消去 x：5y＝2 000，y＝400；回代得 x＝200。经检验符合题意。'
  ][s];
  $('#p5-foot').innerHTML = foot;
}

/* ---------- P6 应用（二） ---------- */
function drawP6(){
  var svg = $('#p6-svg'); if (!svg) return;
  var v = view(svg, 1800), H = v.H;
  var s = ST.p6 || 0;
  /* 小坐标系：t（0..900）→ x 120..760；l（2.000..2.016）→ y 400..80 */
  var ox = 130, oy = 400, sx = 0.68, sy = (400 - 70) / 0.016;
  function P(t, l){ return { x: ox + t * sx, y: oy - (l - 2.000) * sy }; }
  line(ox, oy, 780, oy, { stroke: INK2, w: 2.4 });
  line(ox, oy, ox, 60, { stroke: INK2, w: 2.4 });
  txt(772, oy + 64, 't / ℃', { size: 24, fill: INK2, anchor: 'end' });
  txt(ox + 14, 46, 'l / m', { size: 24, fill: INK2, anchor: 'start' });
  [0, 300, 600, 900].forEach(function(t){ var p = P(t, 2.000); line(p.x, oy, p.x, oy + 8, { stroke: INK2, w: 2 }); txt(p.x, oy + 30, String(t), { size: 21, fill: INK3, num: true }); });
  [2.000, 2.004, 2.008, 2.012, 2.016].forEach(function(l){ var p = P(0, l); line(ox - 8, p.y, ox, p.y, { stroke: INK2, w: 2 }); txt(ox - 14, p.y + 6, l.toFixed(3), { size: 19, fill: INK3, num: true, anchor: 'end' }); });
  var A = P(100, 2.002), B = P(500, 2.01), Cc = P(800, 2.016);
  line(P(0, 2.0).x, P(0, 2.0).y, Cc.x + 40, P(860, 2.0 + 0.00002 * 860).y, { stroke: RED, w: 3, dash: '9 6' });
  [A, B].forEach(function(p){ dotp(p.x, p.y, { r: 6, fill: BLUE }); });
  txt(A.x - 6, A.y - 16, '(100，2.002)', { size: 22, fill: BLUE, weight: 600, anchor: 'end' });
  txt(B.x + 4, B.y - 16, '(500，2.01)', { size: 22, fill: BLUE, weight: 600, anchor: 'start' });
  if (s >= 3){ dotp(Cc.x, Cc.y, { r: 6, fill: JADE }); line(Cc.x, Cc.y, Cc.x, oy, { stroke: JADE, w: 2, dash: '6 5' }); txt(Cc.x + 10, Cc.y + 6, 't＝800', { size: 24, fill: JADE, weight: 700, anchor: 'start' }); }
  /* 右侧步骤 */
  var steps = [
    [['当 t＝100 ℃ 时，l＝2.002 m；当 t＝500 ℃ 时，l＝2.01 m'], ['把两组数据分别代入 l＝pt＋q']],
    [['100p＋q＝2.002 ①，500p＋q＝2.01 ②'], ['两个未知数 p、q，两个方程 → 二元一次方程组']],
    [['②−①：(500−100)p＝2.01−2.002'], ['400p＝0.008，p＝0.000 02；代入①得 q＝2']],
    [['当 l＝2.016 时：2.016＝0.000 02t＋2'], ['0.000 02t＝0.016，t＝800（℃）']]
  ];
  var ys = [44, 160, 276, 392];
  for (var i = 0; i < 4; i++){
    stepBox(820, ys[i], 900, 100, i, s, steps[i], { size: i === 1 ? 28 : 25, lh: 34 });
    if (i < 3) arrow(860, ys[i] + 100, 860, ys[i] + 114, { stroke: BRZ, size: 9, w: 2 });
  }
  var foot = [
    '题目给了两组对应值（t，l）＝(100，2.002) 和 (500，2.01)。把 t、l 的值代入公式 l＝pt＋q，就得到关于 p、q 的方程。',
    '得到关于 p、q 的二元一次方程组：100p＋q＝2.002 ①，500p＋q＝2.01 ②。q 的系数都是 1 → 用加减法消去 q。',
    '②−① 消去 q：400p＝0.008，p＝0.000 02；把 p 的值代入 ① 得 q＝2。所以 l＝0.000 02t＋2。',
    '把 l＝2.016 代入 l＝0.000 02t＋2，解一元一次方程得 t＝800。答：这时金属棒的温度是 800 ℃。'
  ][s];
  $('#p6-foot').innerHTML = foot;
}

/* ---------- P7 三元一次方程组 ---------- */
function drawP7(){
  var svg = $('#p7-svg'); if (!svg) return;
  var v = view(svg, 1800), H = v.H;
  var s = ST.p7 || 0;
  rect(40, 40, 500, 270, { rx: 18, fill: '#FFFCF4', stroke: 'rgba(122,96,60,.28)', w: 1.6 });
  txt(70, 84, '原方程组（三元）', { anchor: 'start', size: 23, fill: INK3 });
  eqsys(56, 104, [['3x＋2y＋z＝13', '①'], ['x＋5y＋2z＝7', '②'], ['2x＋3y−z＝12', '③']], { size: 27, lh: 46 });
  txt(70, 300, 'z 的系数 1、2、−1 → 先消 z', { anchor: 'start', size: 21, fill: BRZ });
  var steps = [
    [['①＋③：5x＋5y＝25，即 x＋y＝5 ④'], ['z 被消去：三元 → 二元']],
    [['①×2−②：5x−y＝19 ⑤'], ['仍消去 z：又得到一个二元一次方程']],
    [['解 { x＋y＝5 ④，5x−y＝19 ⑤ }'], ['④＋⑤：6x＝24，x＝4；代入④得 y＝1']],
    [['把 x＝4，y＝1 代入 ①：12＋2＋z＝13'], ['z＝−1；所以 { x＝4，y＝1，z＝−1 }']]
  ];
  var ys = [40, 152, 264, 376];
  for (var i = 0; i < 4; i++){
    stepBox(570, ys[i], 1150, 96, i, s, steps[i], { size: 28 });
    if (i < 3) arrow(610, ys[i] + 96, 610, ys[i] + 110, { stroke: BRZ, size: 9, w: 2 });
  }
  var foot = [
    '观察三个方程中 z 的系数：1、2、−1。①＋③ 正好消去 z，得到 5x＋5y＝25，化简为 x＋y＝5 ④——三元化为二元。',
    '再消一次 z（必须消同一个元）：①×2−②，得 5x−y＝19 ⑤。④ 与 ⑤ 组成二元一次方程组。',
    '解 { x＋y＝5，5x−y＝19 }：④＋⑤ 得 6x＝24，x＝4；代入 ④ 得 y＝1。',
    '把 x＝4，y＝1 代入 ① 求 z：12＋2＋z＝13，z＝−1。方程组的解是 { x＝4，y＝1，z＝−1 }。'
  ][s];
  $('#p7-foot').innerHTML = foot;
}

/* ---------- 考点测评 ---------- */
var QS = [
  { kp: '2.1 二元一次方程的概念', stem: '下列方程中，是二元一次方程的是（　）', opts: ['x²＋y＝0', '2x＋y＝5', '1/x＋y＝3', 'xy＝6'], ans: 1, exp: '2x＋y＝5 含两个未知数，含未知数的项的次数都是 1，是整式方程；A 含二次项，C 分母含未知数，D 含 xy 是二次项。' },
  { kp: '2.1 检验方程的解', stem: '下列各组数中，是方程 3x−2y＝4 的解的是（　）', opts: ['x＝2，y＝1', 'x＝1，y＝2', 'x＝2，y＝−1', 'x＝−2，y＝1'], ans: 0, exp: '把 x＝2，y＝1 代入：3×2−2×1＝6−2＝4，左边＝右边，所以是方程的解；其余各组代入均不成立。' },
  { kp: '2.1 用含 x 的式子表示 y', stem: '由 3x＋2y＝10 可得 y＝（　）', opts: ['y＝5−3x', 'y＝5−3/2 x', 'y＝10−3x', 'y＝3/2 x−5'], ans: 1, exp: '2y＝10−3x，两边同除以 2，得 y＝5−3/2 x。' },
  { kp: '2.2 二元一次方程组', stem: '下列方程组中，是二元一次方程组的是（　）', opts: ['x＋y＝1，xy＝2', 'x＋y＝3，x−y＝1', 'x²＋y＝1，x＝2', '1/x＋y＝2，x−y＝1'], ans: 1, exp: '二元一次方程组由两个一次方程组成且含两个未知数，B 符合；A、C、D 中都有不是一次方程的式子。' },
  { kp: '2.2 方程组的解', stem: '下列各组数中，是方程组 { x＋y＝5，x−y＝1 } 的解的是（　）', opts: ['x＝3，y＝2', 'x＝2，y＝3', 'x＝4，y＝1', 'x＝1，y＝4'], ans: 0, exp: 'x＝3，y＝2 时，x＋y＝5 且 x−y＝1，同时满足两个方程；x＝2，y＝3 只满足第一个方程。' },
  { kp: '2.3 代入消元法', stem: '用代入法解方程组 { y＝2x，x＋y＝6 } 时，把 y 换成 2x，得到的一元一次方程是（　）', opts: ['x＋2x＝6', 'x＝2x＋6', '2x＝6', 'x＋2x＝12'], ans: 0, exp: '把 ① 中的 y 用 2x 代替，代入 ② 得 x＋2x＝6，解得 x＝2，y＝4。' },
  { kp: '2.3 加减消元法的选择', stem: '解方程组 { 2x＋y＝8 ①，2x−y＝4 ② }，用加减法消元最简便的是（　）', opts: ['①＋②，消去 y', '①−②，消去 x', '①＋②，消去 x', '把 ① 代入 ②'], ans: 0, exp: 'y 的系数是 1 与 −1，互为相反数，①＋② 得 4x＝12，x＝3，再代入 ① 得 y＝2。' },
  { kp: '2.3 解二元一次方程组', stem: '方程组 { x＋y＝7，x−y＝3 } 的解是（　）', opts: ['x＝5，y＝2', 'x＝2，y＝5', 'x＝4，y＝3', 'x＝3，y＝4'], ans: 0, exp: '两式相加得 2x＝10，x＝5；代入 x＋y＝7 得 y＝2。' },
  { kp: '2.4 列方程组表示数量关系', stem: '篮球赛成人票 50 元/张、学生票 30 元/张，共 240 名观众，门票收入 9 900 元。设成人 x 名、学生 y 名，则列出的方程组是（　）', opts: ['x＋y＝240，50x＋30y＝9 900', 'x＋y＝9 900，50x＋30y＝240', 'x＋y＝240，30x＋50y＝9 900', 'x＋y＝240，50x−30y＝9 900'], ans: 0, exp: '两个等量关系：人数共 240；收入共 9 900 元。所以 x＋y＝240，50x＋30y＝9 900（解得 x＝135，y＝105）。' },
  { kp: '2.1 · 2.4 方程的正整数解', stem: '小杰买 2 元和 3 元的练习本若干本，共花 20 元。设 2 元的买 x 本、3 元的买 y 本，下列不是方程 2x＋3y＝20 的解的是（　）', opts: ['x＝7，y＝2', 'x＝4，y＝4', 'x＝1，y＝6', 'x＝2，y＝5'], ans: 3, exp: 'x＝2，y＝5 时 2×2＋3×5＝19≠20；其余三组代入都等于 20。' },
  { kp: '2.5 三元一次方程组', stem: '三元一次方程组 { x＋y＋z＝6，x−y＝1，y＋z＝3 } 的解是（　）', opts: ['x＝3，y＝2，z＝1', 'x＝2，y＝3，z＝1', 'x＝3，y＝1，z＝2', 'x＝1，y＝2，z＝3'], ans: 0, exp: '由 x＝y＋1，y＋z＝3 代入 x＋y＋z＝6，得 (y＋1)＋3＝6，y＝2，所以 x＝3，z＝1。' },
  { kp: '2.5 消元思想', stem: '解三元一次方程组的基本思想是（　）', opts: ['消元，把它转化为二元一次方程组', '把三元一次方程看成一元一次方程', '用列表尝试法逐个试', '先求三个未知数的和'], ans: 0, exp: '与解二元一次方程组一样，基本思想是消元：三元一次方程组 → 二元一次方程组 → 一元一次方程。' }
];
var QUIZ_TIP = ['回看 2.1—2.3 的概念与例题', '重点补错题涉及的小节', '可以进入第 3 章的学习'];

DRAW[1] = drawP1; DRAW[2] = drawP2; DRAW[3] = drawP3; DRAW[4] = drawP4;
DRAW[5] = drawP5; DRAW[6] = drawP6; DRAW[7] = drawP7;
'''