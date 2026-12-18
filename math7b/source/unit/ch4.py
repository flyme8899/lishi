# -*- coding: utf-8 -*-
import os
TITLE = '第4章 因式分解 · 互动课件'
OUT = '第4章 因式分解互动课件.html'
CSS = '''
  /* 第 4 章 */
'''

HTML = r'''
<div class="nav">
  <div class="brand">
    <div class="logo">因</div>
    <div><b>第 4 章 因式分解</b><small>浙教版 · 七年级下册</small></div>
  </div>
  <div class="tabs" id="tabs">
    <button data-p="0">章节首页</button>
    <button data-p="1">因式分解的意义</button>
    <button data-p="2">提取公因式法</button>
    <button data-p="3">添括号与整体</button>
    <button data-p="4">平方差公式分解</button>
    <button data-p="5">完全平方公式分解</button>
    <button data-p="6">一般步骤</button>
    <button data-p="7">考点测评</button>
    <button data-p="8">小结作业</button>
  </div>
  <div class="pager">
    <button id="pg-prev" aria-label="上一页">‹</button>
    <span id="pg-now">1 / 9</span>
    <button id="pg-next" aria-label="下一页">›</button>
    <button id="pg-full" aria-label="全屏" style="font-size:13px;padding:0 10px;">全屏</button>
  </div>
</div>

<!-- ================= 00 章节首页 ================= -->
<section class="page on" id="p0">
  <div class="cover">
    <div class="cover-left">
      <div class="eyebrow">浙教版 · 2025 春版 · 七年级下册</div>
      <div class="cover-ch">第 4 章</div>
      <h1>因式<em>分解</em></h1>
      <div class="cover-sub">边长 a 的正方形卡纸剪去边长 b 的小正方形，剩下的 L 形纸片能剪拼成一张长 a＋b、宽 a－b 的长方形衬底：a²－b²＝（a＋b）（a－b）。</div>
      <div class="cover-sub" style="margin-top:6px;font-size:18px;color:var(--ink3);">把多项式化成几个整式的积，叫作因式分解。它与整式乘法是方向相反的变形，本章学习提取公因式法与公式法，并用于简便计算。</div>
      <div class="stats">
        <div class="stat"><b>3</b><span>节内容<br>4.1 — 4.3</span></div>
        <div class="stat"><b>2</b><span>类方法<br>提取公因式法 · 公式法</span></div>
        <div class="stat"><b>3</b><span>个乘法公式<br>平方差 · 完全平方（和、差）</span></div>
        <div class="stat"><b>1</b><span>组互逆变形<br>整式乘法 ⇄ 因式分解</span></div>
      </div>
      <div class="cover-btns">
        <button data-go="1">开始：因式分解的意义</button>
        <button data-go="4">直达：用公式分解</button>
        <button data-go="7">测评：考点自测</button>
      </div>
    </div>
    <div class="hero-frame">
      <img src="@image:img/hero4.jpg" alt="拼布靠垫、环形绿化带与七巧板的水彩插画">
      <div class="hero-tags"><span>剪纸</span><span>拼布</span><span>逆变形</span><span>公式法</span></div>
      <div class="hero-caption"><b>剪一剪，拼一拼</b>靠垫面子的五块拼布、环形绿化带与七巧板，都在把“差”“和”变成“积”。因式分解，就是把多项式还原成几个整式的积。<em>AI 生成示意图，非实景照片</em></div>
    </div>
  </div>
</section>

<!-- ================= 01 因式分解的意义 ================= -->
<section class="page" id="p1">
  <div class="bar">
    <span class="mark"></span><h2>因式分解的意义</h2>
    <span class="desc">把多项式化成几个整式的积的形式</span>
    <div class="acts"><span class="chip">4.1 节 · <b>因式分解</b></span><span class="chip">点选一组式子，看两个方向的变化</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>整式乘法与因式分解：方向相反的变形</h3><span class="sub">点选一组式子，观察“展开”与“化成积”两个方向</span></div>
      <svg id="p1-svg" aria-label="整式乘法与因式分解互为相反的变形"></svg>
      <div class="num-chips" data-state="p1" id="p1-chips">
        <button data-v="0" class="on">a²＋a</button>
        <button data-v="1">a²－b²</button>
        <button data-v="2">a²＋2a＋1</button>
      </div>
      <div class="stage-foot" id="p1-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>因式分解</h3><span class="sub">概念</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>把一个<b>多项式</b>化成几个<b>整式的积</b>的形式，叫作<i>因式分解</i>，也叫分解因式。</span></div>
          <div class="law-item"><b>·</b><span>如 x²－xy＝x（x－y）：左边是多项式，右边是两个整式 x 与 x－y 的积。</span></div>
        </div>
        <div class="note-band" style="margin:6px 18px 8px;padding:8px 14px;font-size:18px;text-align:center;">多项式　→　几个整式的积</div>
        <div class="mini-note">判断三看：① 左边是多项式；② 右边是积的形式；③ 右边不能还有多项式相加的项（如 x(x－3)＋1 不是）。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>与整式乘法的关系</h3><span class="sub">互逆变形</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>整式乘法：积 → 多项式（展开）；因式分解：多项式 → 积（还原）。两者是<b>过程相反</b>的变形。</span></div>
          <div class="law-item"><b>·</b><span>检验因式分解是否正确：只要把右边几个整式<b>相乘</b>，看积是否等于左边的多项式。</span></div>
        </div>
        <div class="mini-note">例：因为 xy(x－y)＝x²y－xy²，所以 x²y－xy²＝xy(x－y) 正确；而 (2x＋1)(2x－1)＝4x²－1≠2x²－1，所以 2x²－1＝(2x＋1)(2x－1) 不正确。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>辨一辨 · 哪些是因式分解</h3><span class="sub">教材“做一做”</span></div>
        <p>下列变形中，哪些是因式分解？<br>① 2m(m－n)＝2m²－2mn；② ½ab²－ab＝½ab(b－2)；③ 4x²－4x＋1＝(2x－1)²；④ x²－3x＋1＝x(x－3)＋1。</p>
        <div class="ans hide" id="p1-ans">②③ 是因式分解。<br>① 是整式乘法（方向反了）；④ 右边不是积的形式。</div>
        <button class="reveal" data-show="#p1-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 02 提取公因式法 ================= -->
<section class="page" id="p2">
  <div class="bar">
    <span class="mark"></span><h2>提取公因式法</h2>
    <span class="desc">各项都含有的相同因式，叫作公因式</span>
    <div class="acts"><span class="chip">4.2 节 · <b>提取公因式法</b></span><span class="chip">点选式子，看公因式与另一个因式</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>先确定公因式，再用公因式去除多项式</h3><span class="sub">点选一个式子，看公因式怎样确定、商怎样得到</span></div>
      <svg id="p2-svg" aria-label="提取公因式法：确定公因式，商作为另一个因式"></svg>
      <div class="num-chips" data-state="p2" id="p2-chips">
        <button data-v="0" class="on">2x³＋6x²</button>
        <button data-v="1">6pq³＋15p³q</button>
        <button data-v="2">－4x²＋8ax＋2x</button>
        <button data-v="3">－3ab＋6abx－9aby</button>
      </div>
      <div class="stage-foot" id="p2-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>公因式与提取公因式法</h3><span class="sub">概念与步骤</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>一个多项式中每一项都含有的相同的因式，叫作各项的<i>公因式</i>。</span></div>
          <div class="law-item"><b>·</b><span>把公因式提取出来进行因式分解的方法，叫作<i>提取公因式法</i>：ma＋mb＝m(a＋b)。</span></div>
          <div class="law-item"><b>·</b><span>公因式＝各项系数的<b>最大公因数</b> × 各项都含有的相同字母的<b>最低次幂</b>。</span></div>
        </div>
        <div class="mini-note">步骤：① 确定公因式；② 用公因式去除多项式，商作另一个因式；③ 写成积的形式。提取后括号内各项不能再有公因式。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>例 1 · 分解因式</h3><span class="sub">教材例 1</span></div>
        <div class="law">
          <div class="law-item"><b>(1)</b><span>2x³＋6x²＝2x²(x＋3)</span></div>
          <div class="law-item"><b>(2)</b><span>6pq³＋15p³q＝3pq(2q²＋5p²)</span></div>
          <div class="law-item"><b>(3)</b><span>－4x²＋8ax＋2x＝－2x(2x－4a－1)</span></div>
          <div class="law-item"><b>(4)</b><span>－3ab＋6abx－9aby＝－3ab(1－2x＋3y)</span></div>
        </div>
        <div class="mini-note">首项系数为负时，通常提取负因数，此时括号里各项都要变号。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>用简便方法计算</h3><span class="sub">提取公因式的应用</span></div>
        <p>计算：87²＋87×13；101²－99²。</p>
        <div class="ans hide" id="p2-ans">87²＋87×13＝87×(87＋13)＝87×100＝8 700；<br>101²－99²＝(101＋99)(101－99)＝200×2＝400。</div>
        <button class="reveal" data-show="#p2-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 03 添括号与整体 ================= -->
<section class="page" id="p3">
  <div class="bar">
    <span class="mark"></span><h2>添括号与整体思想</h2>
    <span class="desc">把式子看成整体，再提取公因式</span>
    <div class="acts"><span class="chip">4.2 节 · <b>添括号 · 例 2</b></span><span class="chip">点步骤，看怎样变形成整体</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>分解因式 2(a－b)² － a ＋ b</h3>
        <div class="seg" data-state="p3" id="p3-seg">
          <button data-v="0" class="on">① 添括号</button>
          <button data-v="1">② 变形成整体</button>
          <button data-v="2">③ 提公因式得结果</button>
        </div>
      </div>
      <svg id="p3-svg" aria-label="添括号法则与例 2 的整体提公因式"></svg>
      <div class="stage-foot" id="p3-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>添括号法则</h3><span class="sub">加括号不变值</span></div>
        <div class="law">
          <div class="law-item"><b>＋</b><span>括号前面添“＋”号，括到括号里的各项都<b>不变号</b>：1－2x＝＋(1－2x)。</span></div>
          <div class="law-item"><b>－</b><span>括号前面添“－”号，括到括号里的各项都<b>变号</b>：－x－2＝－(x＋2)。</span></div>
          <div class="law-item"><b>·</b><span>添括号与去括号一样，都是为了把某一部分“打包”成一个整体。</span></div>
        </div>
        <div class="note-band" style="margin:6px 18px 8px;padding:8px 14px;font-size:18px;">－a＋b＝－(a－b)；　－x²－2x＋1＝－(x²＋2x－1)</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>例 2 · 整体提公因式</h3><span class="sub">教材例 2</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>2(a－b)²－a＋b</span></div>
          <div class="law-item"><b>·</b><span>＝2(a－b)²－(a－b)　（把 －a＋b 添括号成 －(a－b)）</span></div>
          <div class="law-item"><b>·</b><span>＝(a－b)[2(a－b)－1]　（把 a－b 看成一个整体作公因式）</span></div>
          <div class="law-item"><b>·</b><span>＝(a－b)(2a－2b－1)</span></div>
        </div>
        <div class="mini-note">检验：(a－b)(2a－2b－1)＝2(a－b)²－(a－b)＝2(a－b)²－a＋b ✓。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>变式 · 分解因式</h3><span class="sub">先添括号，再提公因式</span></div>
        <p>(2a－b)²－2a＋b；　3(x－y)²－6(y－x)³（选做）。</p>
        <div class="ans hide" id="p3-ans">(2a－b)²－2a＋b＝(2a－b)²－(2a－b)＝(2a－b)(2a－b－1)；<br>3(x－y)²－6(y－x)³＝3(x－y)²＋6(x－y)³＝3(x－y)²[1＋2(x－y)]＝3(x－y)²(2x－2y＋1)。</div>
        <button class="reveal" data-show="#p3-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 04 平方差公式分解 ================= -->
<section class="page" id="p4">
  <div class="bar">
    <span class="mark"></span><h2>用平方差公式分解因式</h2>
    <span class="desc">a²－b²＝(a＋b)(a－b)：两个数的平方差，等于这两数的和与差的积</span>
    <div class="acts"><span class="chip">4.3 节 · <b>公式法（一）</b></span><span class="chip">点选式子，看它对应 a²－b² 中的 a 与 b</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>把多项式化成 a²－b² 的形式，再套公式</h3><span class="sub">点选一个式子，看“谁是 a、谁是 b”</span></div>
      <svg id="p4-svg" aria-label="用平方差公式分解因式"></svg>
      <div class="num-chips" data-state="p4" id="p4-chips">
        <button data-v="0" class="on">16a²−1</button>
        <button data-v="1">−m²n²＋4l²</button>
        <button data-v="2">4x³y−9xy³</button>
        <button data-v="3">(x＋z)²−(y＋z)²</button>
      </div>
      <div class="stage-foot" id="p4-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>平方差公式（因式分解）</h3><span class="sub">逆向使用</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>由 (a＋b)(a－b)＝a²－b² 反向得：<b>a²－b²＝(a＋b)(a－b)</b>。</span></div>
          <div class="law-item"><b>·</b><span>两项、符号相反、都能写成平方的形式——形如 a²－b² 的多项式可用它分解。</span></div>
        </div>
        <div class="note-band" style="margin:6px 18px 8px;padding:8px 14px;font-size:19px;text-align:center;">a² － b² ＝ (a＋b)(a－b)</div>
        <div class="mini-note">a、b 可以是数、字母或整体：4x²＝(2x)²，9y²＝(3y)²，(x＋z)² 整体就是 a²。注意符号：－m²n²＋4l² 要先写成 (2l)²－(mn)²。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>例 1 · 例 2</h3><span class="sub">教材例题</span></div>
        <div class="law">
          <div class="law-item"><b>(1)</b><span>16a²－1＝(4a)²－1²＝(4a＋1)(4a－1)</span></div>
          <div class="law-item"><b>(2)</b><span>－m²n²＋4l²＝(2l)²－(mn)²＝(2l＋mn)(2l－mn)</span></div>
          <div class="law-item"><b>(3)</b><span>(x＋z)²－(y＋z)²＝[(x＋z)＋(y＋z)][(x＋z)－(y＋z)]＝(x＋y＋2z)(x－y)</span></div>
          <div class="law-item"><b>(4)</b><span>4x³y－9xy³＝xy(4x²－9y²)＝xy[(2x)²－(3y)²]＝xy(2x＋3y)(2x－3y)</span></div>
        </div>
        <div class="mini-note">(4) 先提公因式 xy，再套平方差公式；因式分解要分解到不能再分解为止。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>简便计算 · 环形绿化带</h3><span class="sub">平方差公式的应用</span></div>
        <p>环形绿化带外圆半径 7.5 m、内圆半径 5.5 m，求面积（π 取 3.14）。计算 999²－998²。</p>
        <div class="ans hide" id="p4-ans">S＝π×7.5²－π×5.5²＝π(7.5²－5.5²)＝π(7.5＋5.5)(7.5－5.5)＝π×13×2＝26π≈81.64（m²）。<br>999²－998²＝(999＋998)(999－998)＝1 997。</div>
        <button class="reveal" data-show="#p4-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 05 完全平方公式分解 ================= -->
<section class="page" id="p5">
  <div class="bar">
    <span class="mark"></span><h2>用完全平方公式分解因式</h2>
    <span class="desc">a²±2ab＋b²＝(a±b)²：首平方，尾平方，2 倍乘积在中央</span>
    <div class="acts"><span class="chip">4.3 节 · <b>公式法（二）</b></span><span class="chip">点选式子，看它是不是完全平方式</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>判断是不是完全平方式：找 a、b，验 2ab</h3><span class="sub">点选一个式子，看三项分别对应什么</span></div>
      <svg id="p5-svg" aria-label="用完全平方公式分解因式"></svg>
      <div class="num-chips" data-state="p5" id="p5-chips">
        <button data-v="0" class="on">4a²＋12ab＋9b²</button>
        <button data-v="1">−x²＋4xy−4y²</button>
        <button data-v="2">3ax²＋6axy＋3ay²</button>
        <button data-v="3">(2x＋y)²−6(2x＋y)＋9</button>
      </div>
      <div class="stage-foot" id="p5-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>完全平方式与公式</h3><span class="sub">形如 a²±2ab＋b²</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>a²＋2ab＋b²＝(a＋b)²；a²－2ab＋b²＝(a－b)²。</span></div>
          <div class="law-item"><b>·</b><span>多项式 a²＋2ab＋b²、a²－2ab＋b² 叫作<i>完全平方式</i>。</span></div>
          <div class="law-item"><b>·</b><span>用公式 a²－b²＝(a＋b)(a－b) 或 a²±2ab＋b²＝(a±b)² 分解因式的方法，叫作<i>公式法</i>。</span></div>
        </div>
        <div class="mini-note">判断三看：① 三项；② 首尾两项是平方且同号（完全平方项）；③ 中间项是首尾两数积的 2 倍（符号可正可负）。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>例 3 · 例 4</h3><span class="sub">教材例题</span></div>
        <div class="law">
          <div class="law-item"><b>(1)</b><span>4a²＋12ab＋9b²＝(2a)²＋2·(2a)·(3b)＋(3b)²＝(2a＋3b)²</span></div>
          <div class="law-item"><b>(2)</b><span>－x²＋4xy－4y²＝－(x²－4xy＋4y²)＝－(x－2y)²</span></div>
          <div class="law-item"><b>(3)</b><span>3ax²＋6axy＋3ay²＝3a(x²＋2xy＋y²)＝3a(x＋y)²</span></div>
          <div class="law-item"><b>(4)</b><span>(2x＋y)²－6(2x＋y)＋9＝[(2x＋y)－3]²＝(2x＋y－3)²</span></div>
        </div>
        <div class="mini-note">(2) 首项为负先提负号；(3) 先提公因式 3a；(4) 把 (2x＋y) 看成一个整体。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>填表 · 哪些是完全平方式</h3><span class="sub">教材“做一做”</span></div>
        <p>判断并分解：4y²＋4y＋1；1＋4a²；x²＋½x＋¼；1＋m＋¼m²。</p>
        <div class="ans hide" id="p5-ans">4y²＋4y＋1＝(2y＋1)² ✓<br>1＋4a²：中间缺 2 倍乘积项，不是完全平方式 ✗<br>x²＋½x＋¼＝(x＋½)² ✓<br>1＋m＋¼m²＝(1＋½m)² ✓</div>
        <button class="reveal" data-show="#p5-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 06 一般步骤 ================= -->
<section class="page" id="p6">
  <div class="bar">
    <span class="mark"></span><h2>因式分解的一般步骤</h2>
    <span class="desc">一提、二套、三检查——分解到不能再分解为止</span>
    <div class="acts"><span class="chip">4.3 节 · <b>综合运用</b></span><span class="chip">切换：步骤 / 简便计算</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>先看有没有公因式，再看能不能套公式</h3>
        <div class="seg" data-state="p6" id="p6-seg">
          <button data-v="0" class="on">① 一提 · 二套 · 三检查</button>
          <button data-v="1">② 简便计算</button>
        </div>
      </div>
      <svg id="p6-svg" aria-label="因式分解的一般步骤与简便计算"></svg>
      <div class="stage-foot" id="p6-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>一般步骤</h3><span class="sub">一提 · 二套 · 三检查</span></div>
        <div class="law">
          <div class="law-item"><b>①</b><span>提：各项有公因式，先<b>提取公因式</b>。</span></div>
          <div class="law-item"><b>②</b><span>套：看有没有符合乘法公式形式的，用<b>平方差公式或完全平方公式</b>。</span></div>
          <div class="law-item"><b>③</b><span>查：分解到每个因式都<b>不能再分解</b>为止；可用整式乘法检验。</span></div>
        </div>
        <div class="mini-note">例：3x²－12 → 3(x²－4) → 3(x＋2)(x－2)；括号里还能用平方差，必须继续分解。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>综合例题</h3><span class="sub">先提再套 · 整体代换</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>(a＋b)²－4(a＋b)＋4＝(a＋b－2)²</span></div>
          <div class="law-item"><b>·</b><span>16m⁴－8m²n²＋n⁴＝(4m²)²－2·(4m²)·n²＋(n²)²＝(4m²－n²)²</span></div>
          <div class="law-item"><b>·</b><span>＝[(2m＋n)(2m－n)]²＝(2m＋n)²(2m－n)²</span></div>
          <div class="law-item"><b>·</b><span>－ab＋2a²b－a³b＝－ab(1－2a＋a²)＝－ab(a－1)²</span></div>
        </div>
        <div class="mini-note">“检查”这一关最容易丢分：括号里的平方差或完全平方往往还能再分解。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>简便计算</h3><span class="sub">用因式分解简化运算</span></div>
        <p>2 025²－4 050×2 023＋2 023²；　（a＋b）²－4ab（说明它等于 (a－b)²）。</p>
        <div class="ans hide" id="p6-ans">原式＝2 025²－2×2 025×2 023＋2 023²＝(2 025－2 023)²＝2²＝4。<br>(a＋b)²－4ab＝a²＋2ab＋b²－4ab＝a²－2ab＋b²＝(a－b)²。</div>
        <button class="reveal" data-show="#p6-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 07 考点测评 ================= -->
<section class="page" id="p7">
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
          <span><b>了解</b>因式分解的意义</span>
          <span><b>会</b>提取公因式法、公式法</span>
          <span><b>会</b>综合分解与简便计算</span>
        </div>
      </div>
      <div class="card">
        <div class="card-head" style="padding-bottom:3px;"><h3>本章考点清单</h3><span class="sub">十二道题逐条对应，错哪条补哪条</span></div>
        <div class="kp-list">
          <div><b>因式分解的意义</b><span>4.1</span></div>
          <div><b>检验因式分解</b><span>4.1</span></div>
          <div><b>确定公因式</b><span>4.2</span></div>
          <div><b>提取公因式法</b><span>4.2</span></div>
          <div><b>首项为负的公因式</b><span>4.2</span></div>
          <div><b>添括号法则</b><span>4.2</span></div>
          <div><b>能用平方差公式的判断</b><span>4.3</span></div>
          <div><b>平方差公式分解</b><span>4.3</span></div>
          <div><b>完全平方式的判断</b><span>4.3</span></div>
          <div><b>完全平方公式分解</b><span>4.3</span></div>
          <div><b>综合：先提再套</b><span>4.3</span></div>
          <div><b>因式分解的简便计算</b><span>4.1 · 4.3</span></div>
        </div>
      </div>
    </div>
    <div class="card q-side">
      <div class="card-head"><h3>本次得分</h3><span class="sub" id="q-count">0 / 12</span></div>
      <div class="score"><b id="q-score">0</b><span>分（按百分制折算）</span></div>
      <div class="dots" id="q-dots"></div>
      <div class="level" id="q-level">开始作答后给出分档评价</div>
      <div class="band" id="q-band">
        <div data-b="low"><b>0—59 分</b>需要巩固：回看 4.1—4.3 的概念与例题</div>
        <div data-b="mid"><b>60—79 分</b>基本掌握：重点补错题涉及的小节</div>
        <div data-b="high"><b>80—100 分</b>熟练：可以进入第 5 章的学习</div>
      </div>
      <div class="card-head" style="padding-top:0;"><h3>自测建议</h3><span class="sub">做完再看解析</span></div>
      <div class="q-guide">
        <div><i>·</i><span>先独立作答，<b>再</b>看解析；错题回到对应小节重看例题。</span></div>
        <div><i>·</i><span>本章三大失分点：<b>公因式没提尽</b>、<b>提负号后不变号</b>、<b>分解不彻底</b>。</span></div>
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

<!-- ================= 08 小结与作业 ================= -->
<section class="page" id="p8">
  <div class="bar">
    <span class="mark"></span><h2>小结与作业</h2>
    <span class="desc">一张图收拢全章：互逆变形 → 两种方法 → 一般步骤</span>
    <div class="acts"><span class="chip">小结与反思</span><span class="chip">目标与评定 · <b>作业</b></span></div>
  </div>
  <div class="p7-grid">
    <div class="card">
      <div class="card-head"><h3>本章知识结构</h3><span class="sub">逆变形 · 公式法 · 整体思想</span></div>
      <div class="mind">
        <div class="row">
          <div class="lb">因式分解意义</div>
          <div class="boxes">
            <div class="bx">多项式 → 整式的积<b>化成几个整式的积</b></div>
            <span class="ar">⇄</span>
            <div class="bx">与整式乘法互逆<b>可用乘法检验</b></div>
          </div>
        </div>
        <div class="row">
          <div class="lb">提取公因式法</div>
          <div class="boxes">
            <div class="bx">公因式<b>系数最大公因数 × 相同字母最低次幂</b></div>
            <span class="ar">＋</span>
            <div class="bx">添括号<b>添“−”各项都变号</b></div>
            <span class="ar">→</span>
            <div class="bx">提负因数<b>括号里各项都变号</b></div>
          </div>
        </div>
        <div class="row">
          <div class="lb">公式法</div>
          <div class="boxes">
            <div class="bx">平方差公式<b>a²−b²＝(a＋b)(a−b)</b></div>
            <span class="ar">·</span>
            <div class="bx">完全平方公式<b>a²±2ab＋b²＝(a±b)²</b></div>
          </div>
        </div>
        <div class="row">
          <div class="lb">一般步骤</div>
          <div class="boxes">
            <div class="bx">一提<b>提取公因式</b></div>
            <span class="ar">→</span>
            <div class="bx">二套<b>平方差 / 完全平方</b></div>
            <span class="ar">→</span>
            <div class="bx">三检查<b>分解到不能再分解</b></div>
          </div>
        </div>
        <div class="row">
          <div class="lb">应用</div>
          <div class="boxes">
            <div class="bx">简便计算<b>87²＋87×13、999²−998²</b></div>
            <span class="ar">→</span>
            <div class="bx">面积与几何<b>环形绿化带、剪纸衬底</b></div>
          </div>
        </div>
      </div>
      <div class="card-head" style="padding-top:0;"><h3>三种思想方法</h3><span class="sub">本章反复用</span></div>
      <div class="idea">
        <div><b>逆向思考</b><span>把乘法公式与分配律反过来用：由积变回“积”。</span></div>
        <div><b>整体思想</b><span>把 (a−b)、(2x＋y) 看成一个整体作公因式或“一个数”。</span></div>
        <div><b>类比</b><span>类比数的分解质因数，把多项式“分解”到不能再分。</span></div>
      </div>
      <div class="quote" style="margin:auto 20px 16px;">全章主线：整式乘法 <b>—相反变形→</b> 因式分解 <b>—方法→</b> 提取公因式法、公式法 <b>—步骤→</b> 一提二套三检查 <b>—应用→</b> 简便计算与几何面积。</div>
    </div>
    <div class="side">
      <div class="card">
        <div class="card-head"><h3>五个易错点</h3><span class="sub">对照检查</span></div>
        <div class="warn">
          <div><i>·</i><span><b>公因式没提尽</b>：4x²−2x 应分解为 2x(2x−1)，不是 x(4x−2)。</span></div>
          <div><i>·</i><span><b>提负号后不变号</b>：−4x²＋8ax＋2x＝−2x(2x−4a−1)，括号里每项都要变号。</span></div>
          <div><i>·</i><span><b>分解不彻底</b>：3x²−12＝3(x＋2)(x−2)，别停在 3(x²−4)。</span></div>
          <div><i>·</i><span><b>完全平方漏中间项</b>：a²＋b² 不是完全平方式，必须有 ±2ab。</span></div>
          <div><i>·</i><span><b>符号方向错</b>：a²−b²＝(a＋b)(a−b)，不是 (a−b)²；首项为负先提出负号。</span></div>
        </div>
      </div>
      <div class="card">
        <div class="card-head"><h3>作业</h3><span class="sub">教材第 125—128 页 目标与评定</span></div>
        <div class="hw">
          <div class="grp"><b>A 组 · 必做</b><p>4.1—4.3 课内练习与作业题 A 组：判断因式分解、提取公因式、公式法分解、简便计算。</p></div>
          <div class="grp"><b>B 组 · 选做</b><p>作业题 B 组：含整体代换的因式分解、先提再套的综合题。</p></div>
          <div class="grp"><b>C 组 · 拓展</b><p>设计题《图说因式分解》：用边长 x 的正方形、长 x 宽 1 的长方形和边长 1 的正方形纸片拼图，解释 x²＋3x＋2＝(x＋1)(x＋2) 与 a²－b²＝(a＋b)(a－b)。</p></div>
        </div>
      </div>
      <div class="card">
        <div class="card-head"><h3>目标达成自评</h3><span class="sub">对照教材目标</span></div>
        <div class="warn" style="gap:7px;">
          <div><i>★</i><span><b>了解</b>因式分解的意义，知道它与整式乘法的关系</span></div>
          <div><i>★</i><span><b>会</b>用提取公因式法分解因式，理解添括号法则</span></div>
          <div><i>★</i><span><b>会</b>用平方差公式、完全平方公式分解因式</span></div>
          <div><i>★</i><span><b>会</b>综合运用因式分解解决简便计算等简单问题</span></div>
        </div>
      </div>
    </div>
  </div>
</section>
'''

JS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ch4.js'), encoding='utf-8').read()