# -*- coding: utf-8 -*-
TITLE = '第1章 相交线与平行线 · 互动课件'
OUT = '第1章 相交线与平行线互动课件.html'
CSS = '''
  /* 第 1 章 */
  .p1-panel{fill:#FFFCF4;stroke:rgba(122,96,60,.28);stroke-width:1.5;}
  #p1-svg text{font-weight:600;}
'''

HTML = r'''
<div class="nav">
  <div class="brand">
    <div class="logo">交</div>
    <div><b>第 1 章 相交线与平行线</b><small>浙教版 · 七年级下册</small></div>
  </div>
  <div class="tabs" id="tabs">
    <button data-p="0">章节首页</button>
    <button data-p="1">对顶角</button>
    <button data-p="2">垂线</button>
    <button data-p="3">三线八角</button>
    <button data-p="4">平行线</button>
    <button data-p="5">平行线的判定</button>
    <button data-p="6">平行线的性质</button>
    <button data-p="7">图形的平移</button>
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
      <div class="cover-ch">第 1 章</div>
      <h1>相交线与<em>平行线</em></h1>
      <div class="cover-sub">港珠澳大桥的斜拉索与主梁<b>相交</b>，各条斜拉索彼此<b>平行</b>；笔直的铁轨、窗格的对边，也都给我们以平行线的形象。</div>
      <div class="cover-sub" style="margin-top:6px;font-size:18px;color:var(--ink3);">本章从两条直线相交所成的角出发，学习对顶角、垂线、三线八角，再研究平行线的判定与性质，最后认识图形的平移。</div>
      <div class="stats">
        <div class="stat"><b>6</b><span>节内容<br>1.1 — 1.6</span></div>
        <div class="stat"><b>2</b><span>种位置关系<br>相交 · 平行</span></div>
        <div class="stat"><b>3</b><span>类角<br>同位角 · 内错角 · 同旁内角</span></div>
        <div class="stat"><b>2</b><span>组互逆<br>判定 ⇄ 性质</span></div>
      </div>
      <div class="cover-btns">
        <button data-go="1">开始：对顶角</button>
        <button data-go="5">直达：平行线的判定</button>
        <button data-go="8">测评：考点自测</button>
      </div>
    </div>
    <div class="hero-frame">
      <img src="@image:img/hero1.jpg" alt="斜拉桥与作业本上的相交线、平行线水墨插画">
      <div class="hero-tags"><span>对顶角</span><span>垂线</span><span>三线八角</span><span>平移</span></div>
      <div class="hero-caption"><b>桥上有相交，也有平行</b>斜拉索与索塔、主梁相交成角，各条斜拉索之间互相平行；纸上的两条直线，要么相交，要么平行。<em>AI 生成示意图，非实景照片</em></div>
    </div>
  </div>
</section>

<!-- ================= 01 对顶角 ================= -->
<section class="page" id="p1">
  <div class="bar">
    <span class="mark"></span><h2>对顶角</h2>
    <span class="desc">两条直线相交，相对的两个角相等</span>
    <div class="acts"><span class="chip">1.1 节 · <b>直线的相交</b></span><span class="chip">点度数，看 ∠1、∠2、∠3</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>两条直线相交所成的四个角</h3><span class="sub">点选 ∠1 的度数，观察另外三个角怎样变化</span></div>
      <svg id="p1-svg" aria-label="两条直线相交，对顶角与邻补角"></svg>
      <div class="num-chips" data-state="p1" id="p1-chips">
        <button data-v="0" class="on">∠1＝40°</button>
        <button data-v="1">∠1＝55°</button>
        <button data-v="2">∠1＝70°</button>
        <button data-v="3">∠1＝90°</button>
      </div>
      <div class="stage-foot" id="p1-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>相交线 · 对顶角 · 邻补角</h3><span class="sub">概念</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>两条直线只有<b>一个</b>公共点，叫作这两条直线<i>相交</i>，公共点叫作<i>交点</i>。</span></div>
          <div class="law-item"><b>·</b><span><i>对顶角</i>：∠1 与 ∠2 的顶点相同，两边互为反向延长线。</span></div>
          <div class="law-item"><b>·</b><span><i>邻补角</i>：∠1 与 ∠3 有一条公共边，另一边互为反向延长线，两角互补。</span></div>
        </div>
        <div class="mini-note">两条直线相交，组成 <b>2 组对顶角</b>、<b>4 组邻补角</b>。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>对顶角相等</h3><span class="sub">说理与性质</span></div>
        <div class="law">
          <div class="law-item"><b>①</b><span>∠1 与 ∠3 互补：∠1＋∠3＝180°。</span></div>
          <div class="law-item"><b>②</b><span>∠2 与 ∠3 也互补：∠2＋∠3＝180°。</span></div>
          <div class="law-item"><b>③</b><span>根据“同角的补角相等”，得 <i>∠1＝∠2</i>。</span></div>
        </div>
        <div class="note-band" style="margin:0 18px 8px;padding:8px 14px;font-size:18px;">性质：<b>对顶角相等</b>。</div>
        <div class="mini-note">反过来，相等的两个角不一定是对顶角，还要看两边是否互为反向延长线。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>例 2 · 互余与对顶角</h3><span class="sub">教材例 2</span></div>
        <p>直线 AD 与 BE 相交于点 O，∠DOE 与 ∠COE 互余。若 ∠COE＝62°，求 ∠AOB 的度数。</p>
        <div class="ans hide" id="p1-ans">∠DOE＝90°−62°＝28°；<br>∠AOB 与 ∠DOE 是对顶角，<br>所以 ∠AOB＝∠DOE＝28°。</div>
        <button class="reveal" data-show="#p1-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 02 垂线 ================= -->
<section class="page" id="p2">
  <div class="bar">
    <span class="mark"></span><h2>垂线</h2>
    <span class="desc">垂线段最短，它的长度是点到直线的距离</span>
    <div class="acts"><span class="chip">1.1 节 · <b>垂直</b></span><span class="chip">点线段，比一比长短</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head"><h3>点 P 到直线 l 的各条线段</h3><span class="sub">点选一条线段，读它的长度（图中 1 cm＝100 单位）</span></div>
      <svg id="p2-svg" aria-label="点 P 到直线 l 的垂线段与斜线段"></svg>
      <div class="num-chips" data-state="p2" id="p2-chips">
        <button data-v="0" class="on">垂线段 PO</button>
        <button data-v="1">斜线段 PA₁</button>
        <button data-v="2">斜线段 PA₂</button>
        <button data-v="3">斜线段 PA₃</button>
        <button data-v="4">全部比较</button>
      </div>
      <div class="stage-foot" id="p2-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>互相垂直</h3><span class="sub">概念与记法</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>两条直线相交所成的四个角中，有<b>一个</b>是直角时，就说这两条直线<i>互相垂直</i>。</span></div>
          <div class="law-item"><b>·</b><span>其中的一条直线叫作另一条直线的<i>垂线</i>，交点叫作<i>垂足</i>。</span></div>
          <div class="law-item"><b>·</b><span>记作 <em>AB⊥CD</em>（或 CD⊥AB），读作“AB 垂直于 CD”。</span></div>
        </div>
        <div class="mini-note">垂直是相交的一种<b>特殊情况</b>：四个角都是 90°。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>两个结论</h3><span class="sub">基本事实与距离</span></div>
        <div class="law">
          <div class="law-item"><b>①</b><span>在同一平面内，过一点<b>有且只有一条</b>直线与已知直线垂直。</span></div>
          <div class="law-item"><b>②</b><span>连结直线外一点与直线上各点的所有线段中，<i>垂线段最短</i>。</span></div>
          <div class="law-item"><b>③</b><span>从直线外一点到这条直线的<b>垂线段的长度</b>，叫作<i>点到直线的距离</i>。</span></div>
        </div>
        <div class="mini-note">距离是一个“长度”（数），不是线段本身。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>例 3 · 垂直与对顶角</h3><span class="sub">教材例 3</span></div>
        <p>直线 AB 与 CD 相交于点 O，OE⊥AB。已知 ∠BOD＝45°，求 ∠COE 的度数。</p>
        <div class="ans hide" id="p2-ans">OE⊥AB ⇒ ∠AOE＝90°；<br>∠AOC＝∠BOD＝45°（对顶角相等）；<br>∠COE＝∠AOC＋∠AOE＝135°。</div>
        <button class="reveal" data-show="#p2-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 03 三线八角 ================= -->
<section class="page" id="p3">
  <div class="bar">
    <span class="mark"></span><h2>三线八角</h2>
    <span class="desc">同位角、内错角、同旁内角</span>
    <div class="acts"><span class="chip">1.2 节 · <b>同位角、内错角、同旁内角</b></span><span class="chip">先找截线，再看位置</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head">
        <h3>两条直线 l₁、l₂ 被第三条直线 l₃ 所截</h3>
        <div class="seg" data-state="p3m">
          <button data-v="0" class="on">同位角</button>
          <button data-v="1">内错角</button>
          <button data-v="2">同旁内角</button>
        </div>
      </div>
      <svg id="p3-svg" aria-label="三线八角：同位角、内错角、同旁内角"></svg>
      <div class="num-chips" data-state="p3p" id="p3-chips"></div>
      <div class="stage-foot" id="p3-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>三种角的位置特征</h3><span class="sub">都看“截线”</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span><i>同位角</i>：在截线 l₃ 的<b>同侧</b>，并分别在 l₁、l₂ 的<b>同侧</b>，如 ∠1 与 ∠5。</span></div>
          <div class="law-item"><b>·</b><span><i>内错角</i>：在截线 l₃ 的<b>两侧</b>，并且都在 l₁ 与 l₂ <b>之间</b>，如 ∠3 与 ∠5。</span></div>
          <div class="law-item"><b>·</b><span><i>同旁内角</i>：在截线 l₃ 的<b>同侧</b>，并且都在 l₁ 与 l₂ <b>之间</b>，如 ∠3 与 ∠6。</span></div>
        </div>
        <div class="mini-note">两个角的两边都分别落在 l₃ 与 l₁、l₂ 上。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>数一数 · 辨一辨</h3><span class="sub">各有几对？</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>在八个角中，有 <b>4 对</b>同位角：∠1∠5、∠2∠6、∠3∠7、∠4∠8。</span></div>
          <div class="law-item"><b>·</b><span>有 <b>2 对</b>内错角：∠3∠5、∠4∠6。</span></div>
          <div class="law-item"><b>·</b><span>有 <b>2 对</b>同旁内角：∠3∠6、∠4∠5。</span></div>
        </div>
        <div class="mini-note">图中还有 4 对对顶角、4 组邻补角；∠1 与 ∠2 是邻补角，不是同旁内角。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>例题 · 内错角与同位角</h3><span class="sub">教材例题</span></div>
        <p>直线 DE 交 ∠ABC 的边 BA 于点 F。如果内错角 ∠1 与 ∠2 相等，那么同位角 ∠1 与 ∠4 相等，同旁内角 ∠1 与 ∠3 互补。请说明理由。</p>
        <div class="ans hide" id="p3-ans">∠2 与 ∠4 是对顶角 ⇒ ∠2＝∠4；<br>又 ∠1＝∠2 ⇒ ∠1＝∠4。<br>∠2＋∠3＝180° ⇒ ∠1＋∠3＝180°。</div>
        <button class="reveal" data-show="#p3-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 04 平行线 ================= -->
<section class="page" id="p4">
  <div class="bar">
    <span class="mark"></span><h2>平行线</h2>
    <span class="desc">同一平面内不相交的两条直线</span>
    <div class="acts"><span class="chip">1.3 节 · <b>平行线</b></span><span class="chip">点按钮，切换位置关系</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head">
        <h3>同一平面内两条直线的位置关系</h3>
        <div class="seg" data-state="p4">
          <button data-v="0" class="on">相交</button>
          <button data-v="1">平行</button>
          <button data-v="2">过点 P 画平行线</button>
          <button data-v="3">三角尺与直尺画法</button>
        </div>
      </div>
      <svg id="p4-svg" aria-label="同一平面内两条直线的位置关系、平行公理与画法"></svg>
      <div class="stage-foot" id="p4-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>平行线的定义与表示</h3><span class="sub">1.3 节</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>在<b>同一个平面内</b>，<b>不相交</b>的两条直线叫作<i>平行线</i>。</span></div>
          <div class="law-item"><b>·</b><span>“平行”用符号“<em>∥</em>”表示，直线 AB 与 CD 平行记作 <em>AB∥CD</em>，读作“AB 平行 CD”。</span></div>
          <div class="law-item"><b>·</b><span>同一平面内两条直线的位置关系只有两种：<i>相交</i>或<i>平行</i>。</span></div>
        </div>
        <div class="mini-note">“在同一平面内”不能丢：空间中还存在既不相交也不平行的两条直线。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>基本事实与画法</h3><span class="sub">1.3 节</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>基本事实：经过直线外一点，<b>有且只有一条</b>直线与这条直线平行。</span></div>
          <div class="law-item"><b>·</b><span>用三角尺和直尺画平行线：<i>一落、二靠、三移、四画</i>。</span></div>
          <div class="law-item"><b>·</b><span>画已知直线的平行线可以画<b>无数条</b>；过直线外一点只能画<b>一条</b>。</span></div>
        </div>
        <div class="mini-note">三角尺沿直尺的边移动时，方向没有改变，所以画出的直线与已知直线平行。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>例题 · 规划公路</h3><span class="sub">教材例题</span></div>
        <p>点 M，N 代表两个城市，MA，MB 是两条公路。现要建两条经过 N 市的公路，分别与 MA，MB 平行，并与 MB，MA 各建一座立交桥。请画出两条公路及立交桥的位置。</p>
        <div class="ans hide" id="p4-ans">过点 N 作 NP∥MA，交 MB 于点 P；<br>过点 N 作 NQ∥MB，交 MA 于点 Q。<br>立交桥分别建在点 P，Q 处。</div>
        <button class="reveal" data-show="#p4-ans"><span>显示解答</span></button>
      </div>
    </div>
  </div>
</section>

<!-- ================= 05 平行线的判定 ================= -->
<section class="page" id="p5">
  <div class="bar">
    <span class="mark"></span><h2>平行线的判定</h2>
    <span class="desc">由角的关系，判定两直线平行</span>
    <div class="acts"><span class="chip">1.4 节 · <b>平行线的判定</b></span><span class="chip">以角定线</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head">
        <h3>由角的数量关系判断 l₁ 与 l₂ 是否平行</h3>
        <div class="seg" data-state="p5m">
          <button data-v="0" class="on">同位角相等</button>
          <button data-v="1">内错角相等</button>
          <button data-v="2">同旁内角互补</button>
          <button data-v="3">垂直于同一直线</button>
        </div>
      </div>
      <svg id="p5-svg" aria-label="平行线的判定"></svg>
      <div class="stage-foot" id="p5-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>平行线的判定方法</h3><span class="sub">1.4 节</span></div>
        <div class="law">
          <div class="law-item"><b>①</b><span><i>同位角相等，两直线平行</i>。（基本事实）</span></div>
          <div class="law-item"><b>②</b><span><i>内错角相等，两直线平行</i>。</span></div>
          <div class="law-item"><b>③</b><span><i>同旁内角互补，两直线平行</i>。</span></div>
          <div class="law-item"><b>④</b><span>在同一平面内，<b>垂直于同一条直线</b>的两条直线互相平行。</span></div>
        </div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>例 1 · 例 2</h3><span class="sub">看角说平行</span></div>
        <p><b>例 1</b>　l₁、l₂ 被 l₃ 所截，∠1＝45°，∠2＝135°，判断 l₁ 与 l₂ 是否平行。</p>
        <div class="solve">
          <div>∠3 与 ∠2 互补 ⇒ ∠3＝180°−135°＝45°。</div>
          <div>∠1＝∠3，∠1 与 ∠3 是同位角 ⇒ <b>l₁∥l₂</b>。</div>
        </div>
        <p style="margin-top:4px;"><b>例 2</b>　AB⊥EF，CD⊥EF ⇒ ∠1＝∠2＝90° ⇒ AB∥CD（同位角相等）。</p>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>例 3 · 例 4</h3><span class="sub">综合说理</span></div>
        <div class="solve">
          <div><b>例 3</b>　AC⊥CD，∠1 与 ∠2 互余 ⇒ ∠2 与 ∠3 互余（∠ACD＝90°）⇒ ∠1＝∠3（同角的余角相等）⇒ AB∥CD（内错角相等）。</div>
          <div><b>例 4</b>　AP 平分 ∠BAC，CP 平分 ∠ACD，∠1＋∠2＝90° ⇒ ∠BAC＋∠ACD＝2(∠1＋∠2)＝180° ⇒ AB∥CD（同旁内角互补）。</div>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ================= 06 平行线的性质 ================= -->
<section class="page" id="p6">
  <div class="bar">
    <span class="mark"></span><h2>平行线的性质</h2>
    <span class="desc">由两直线平行，得出角的关系</span>
    <div class="acts"><span class="chip">1.5 节 · <b>平行线的性质</b></span><span class="chip">以线定角</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head">
        <h3>已知 l₁∥l₂，看三个角之间的数量关系</h3>
        <div class="seg" data-state="p6m">
          <button data-v="0" class="on">同位角相等</button>
          <button data-v="1">内错角相等</button>
          <button data-v="2">同旁内角互补</button>
        </div>
      </div>
      <svg id="p6-svg" aria-label="平行线的性质"></svg>
      <div class="stage-foot" id="p6-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>平行线的三条性质</h3><span class="sub">1.5 节</span></div>
        <div class="law">
          <div class="law-item"><b>①</b><span>两直线平行，<i>同位角相等</i>。</span></div>
          <div class="law-item"><b>②</b><span>两直线平行，<i>内错角相等</i>。</span></div>
          <div class="law-item"><b>③</b><span>两直线平行，<i>同旁内角互补</i>。</span></div>
        </div>
        <div class="mini-note">性质是说理的工具：知道了“线平行”，才有“角相等或互补”。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>例 1 · 例 2</h3><span class="sub">性质的应用</span></div>
        <p><b>例 1</b>　梯子的横档 AB∥CD，∠1＝100°，求 ∠2。</p>
        <div class="solve">
          <div>AB∥CD ⇒ ∠3＝∠1＝100°（同位角相等）；</div>
          <div>∠2＋∠3＝180° ⇒ ∠2＝180°−100°＝80°。</div>
        </div>
        <p style="margin-top:4px;"><b>例 2</b>　∠1＝∠2 ⇒ a∥b（同位角相等）；b⊥m ⇒ ∠4＝90° ⇒ ∠3＝∠4＝90° ⇒ a⊥m。</p>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>例 4 · 判定与性质</h3><span class="sub">别混淆</span></div>
        <p><b>例 4</b>　∠ABC＋∠C＝180°，BD 平分 ∠ABC。∠CBD 与 ∠D 相等吗？</p>
        <div class="solve">
          <div>∠ABC＋∠C＝180° ⇒ AB∥CD（同旁内角互补）；</div>
          <div>AB∥CD ⇒ ∠D＝∠ABD（内错角相等）；</div>
          <div>BD 平分 ∠ABC ⇒ ∠CBD＝∠ABD ⇒ <b>∠CBD＝∠D</b>。</div>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ================= 07 图形的平移 ================= -->
<section class="page" id="p7">
  <div class="bar">
    <span class="mark"></span><h2>图形的平移</h2>
    <span class="desc">方向相同、距离相等的一种图形运动</span>
    <div class="acts"><span class="chip">1.6 节 · <b>图形的平移</b></span><span class="chip">点步骤，看平移作图</span></div>
  </div>
  <div class="wide-grid">
    <div class="card">
      <div class="card-head">
        <h3>把 △ABC 沿箭头方向平移得到 △A′B′C′</h3>
        <div class="seg" data-state="p7">
          <button data-v="0" class="on">① 原图形</button>
          <button data-v="1">② 平移后</button>
          <button data-v="2">③ 对应点连线</button>
          <button data-v="3">找平移距离</button>
        </div>
      </div>
      <svg id="p7-svg" aria-label="三角形平移与对应点连线"></svg>
      <div class="stage-foot" id="p7-foot"></div>
    </div>
    <div class="row3">
      <div class="card">
        <div class="card-head"><h3>什么是平移</h3><span class="sub">概念</span></div>
        <div class="law">
          <div class="law-item"><b>·</b><span>一个图形沿某个方向移动，在移动的过程中，原图形上<b>所有的点</b>都沿<b>同一个方向</b>移动<b>相等的距离</b>，这样的图形运动叫作<i>图形的平移</i>。</span></div>
          <div class="law-item"><b>·</b><span>平移由<b>平移的方向</b>和<b>平移的距离</b>决定。</span></div>
        </div>
        <div class="mini-note">滑雪运动员直线滑行、自动扶梯升降、火车在直轨上行驶，都给我们以平移的形象。</div>
      </div>
      <div class="card">
        <div class="card-head"><h3>平移的性质</h3><span class="sub">什么变了？什么没变？</span></div>
        <div class="law">
          <div class="law-item"><b>①</b><span>平移<b>不改变</b>图形的形状和大小（对应线段相等、对应角相等）。</span></div>
          <div class="law-item"><b>②</b><span>一个图形和它经过平移所得的图形中，两组对应点的连线<b>平行（或在同一条直线上）且相等</b>。</span></div>
        </div>
        <div class="mini-note">如 AA′∥BB′∥CC′，且 AA′＝BB′＝CC′＝平移的距离。</div>
      </div>
      <div class="card example-card">
        <div class="card-head"><h3>例题 · 平移长方形</h3><span class="sub">教材例题</span></div>
        <p>把长方形 ABCD 沿箭头所指的方向平移，使点 C 落在点 C′。画出经这一平移后所得的图形。</p>
        <div class="ans hide" id="p7-ans">① 过点 B、D 分别作 AC 的平行线 BM、DN；<br>② 在射线 AC′、BM、DN 上截取 AA′＝BB′＝DD′＝CC′；<br>③ 连结 A′B′、B′C′、C′D′、D′A′。</div>
        <button class="reveal" data-show="#p7-ans"><span>显示步骤</span></button>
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
          <span><b>了解</b>对顶角、垂线、平移</span>
          <span><b>理解</b>三线八角的位置关系</span>
          <span><b>掌握</b>平行线的判定与性质</span>
        </div>
      </div>
      <div class="card">
        <div class="card-head" style="padding-bottom:3px;"><h3>本章考点清单</h3><span class="sub">十二道题逐条对应，错哪条补哪条</span></div>
        <div class="kp-list">
          <div><b>对顶角相等</b><span>1.1</span></div>
          <div><b>邻补角互补</b><span>1.1</span></div>
          <div><b>垂直的概念与记法</b><span>1.1</span></div>
          <div><b>垂线段最短 · 点到直线的距离</b><span>1.1</span></div>
          <div><b>内错角的识别</b><span>1.2</span></div>
          <div><b>同旁内角的识别</b><span>1.2</span></div>
          <div><b>平行公理</b><span>1.3</span></div>
          <div><b>同位角相等，两直线平行</b><span>1.4</span></div>
          <div><b>同旁内角互补，两直线平行</b><span>1.4</span></div>
          <div><b>两直线平行，内错角相等</b><span>1.5</span></div>
          <div><b>垂直于同一直线的两直线平行</b><span>1.4</span></div>
          <div><b>平移的性质</b><span>1.6</span></div>
        </div>
      </div>
    </div>
    <div class="card q-side">
      <div class="card-head"><h3>本次得分</h3><span class="sub" id="q-count">0 / 12</span></div>
      <div class="score"><b id="q-score">0</b><span>分（按百分制折算）</span></div>
      <div class="dots" id="q-dots"></div>
      <div class="level" id="q-level">开始作答后给出分档评价</div>
      <div class="band" id="q-band">
        <div data-b="low"><b>0—59 分</b>需要巩固：回看 1.1—1.5 的定义与例题</div>
        <div data-b="mid"><b>60—79 分</b>基本掌握：重点补错题涉及的小节</div>
        <div data-b="high"><b>80—100 分</b>熟练：可以进入第 2 章的学习</div>
      </div>
      <div class="card-head" style="padding-top:0;"><h3>自测建议</h3><span class="sub">做完再看解析</span></div>
      <div class="q-guide">
        <div><i>·</i><span>先独立作答，<b>再</b>看解析；错题回到对应小节重看例题。</span></div>
        <div><i>·</i><span>本章三大失分点：<b>角的识别找错截线</b>、<b>判定与性质用反</b>、<b>距离说成线段</b>。</span></div>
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
    <span class="desc">一张图收拢全章：相交 → 三线八角 → 平行 → 平移</span>
    <div class="acts"><span class="chip">小结与反思</span><span class="chip">目标与评定 · <b>作业</b></span></div>
  </div>
  <div class="p7-grid">
    <div class="card">
      <div class="card-head"><h3>本章知识结构</h3><span class="sub">角 ⇄ 线 ⇄ 运动</span></div>
      <div class="mind">
        <div class="row">
          <div class="lb">相交线</div>
          <div class="boxes">
            <div class="bx">对顶角<b>对顶角相等</b></div>
            <span class="ar">＋</span>
            <div class="bx">邻补角<b>互补 · 和为 180°</b></div>
            <span class="ar">＋</span>
            <div class="bx">垂直<b>垂线段最短</b></div>
          </div>
        </div>
        <div class="row">
          <div class="lb">三线八角</div>
          <div class="boxes">
            <div class="bx">同位角<b>截线同侧 · 两线同侧（F）</b></div>
            <div class="bx">内错角<b>截线两侧 · 两线之间（Z）</b></div>
            <div class="bx">同旁内角<b>截线同侧 · 两线之间（U）</b></div>
          </div>
        </div>
        <div class="row">
          <div class="lb">平行线</div>
          <div class="boxes">
            <div class="bx">定义<b>同一平面内不相交</b></div>
            <span class="ar">→</span>
            <div class="bx">基本事实<b>过直线外一点，有且只有一条</b></div>
          </div>
        </div>
        <div class="row">
          <div class="lb">判定（角→线）</div>
          <div class="boxes">
            <div class="bx">同位角相等<b>→ 两直线平行</b></div>
            <div class="bx">内错角相等<b>→ 两直线平行</b></div>
            <div class="bx">同旁内角互补<b>→ 两直线平行</b></div>
          </div>
        </div>
        <div class="row">
          <div class="lb">性质（线→角）</div>
          <div class="boxes">
            <div class="bx">两直线平行<b>→ 同位角相等</b></div>
            <div class="bx">两直线平行<b>→ 内错角相等</b></div>
            <div class="bx">两直线平行<b>→ 同旁内角互补</b></div>
          </div>
        </div>
        <div class="row">
          <div class="lb">图形的平移</div>
          <div class="boxes">
            <div class="bx">要素<b>方向 ＋ 距离</b></div>
            <span class="ar">→</span>
            <div class="bx">形状大小不变<b>对应线段、对应角相等</b></div>
            <span class="ar">→</span>
            <div class="bx">对应点连线<b>平行（或共线）且相等</b></div>
          </div>
        </div>
      </div>
      <div class="card-head" style="padding-top:0;"><h3>三种思想方法</h3><span class="sub">本章反复用</span></div>
      <div class="idea">
        <div><b>转化</b><span>“由角定线”与“由线定角”互为逆向，判定与性质互相转化。</span></div>
        <div><b>推理</b><span>每一步都要写依据：定义、基本事实、性质或推论。</span></div>
        <div><b>抽象</b><span>从斜拉桥、铁轨、窗格中抽象出相交线与平行线。</span></div>
      </div>
      <div class="quote" style="margin:auto 20px 16px;">全章主线：两条直线<b>相交</b> → 添一条截线得到<b>三线八角</b> → 由角的关系<b>判定</b>平行 → 由平行得到角的关系（<b>性质</b>）→ 用<b>平移</b>看图形的运动。</div>
    </div>
    <div class="side">
      <div class="card">
        <div class="card-head"><h3>五个易错点</h3><span class="sub">对照检查</span></div>
        <div class="warn">
          <div><i>·</i><span><b>相等的角不一定是对顶角</b>：两边必须互为反向延长线。</span></div>
          <div><i>·</i><span><b>找错截线</b>：识别同位角、内错角、同旁内角，先找截线再看位置。</span></div>
          <div><i>·</i><span><b>判定、性质用反</b>：已知角得平行是判定，已知平行得角才是性质。</span></div>
          <div><i>·</i><span><b>距离说成线段</b>：点到直线的距离是垂线段的“长度”。</span></div>
          <div><i>·</i><span><b>平移距离说成线段长</b>：平移的距离是对应点连线的长度。</span></div>
        </div>
      </div>
      <div class="card">
        <div class="card-head"><h3>作业</h3><span class="sub">教材第 39—42 页 目标与评定</span></div>
        <div class="hw">
          <div class="grp"><b>A 组 · 必做</b><p>1.1—1.6 课内练习与作业题 A 组：对顶角、垂线、三线八角、平行线的判定与性质、平移作图。</p></div>
          <div class="grp"><b>B 组 · 选做</b><p>作业题 B 组：平行线判定与性质的简单推理、角度计算。</p></div>
          <div class="grp"><b>C 组 · 实践</b><p>用平移设计一幅图案；用折叠的方法检验纸带的两边线是否平行。</p></div>
        </div>
      </div>
      <div class="card">
        <div class="card-head"><h3>目标达成自评</h3><span class="sub">对照教材目标</span></div>
        <div class="warn" style="gap:7px;">
          <div><i>★</i><span><b>了解</b>对顶角、垂线、垂线段与点到直线的距离</span></div>
          <div><i>★</i><span><b>会</b>识别同位角、内错角、同旁内角</span></div>
          <div><i>★</i><span><b>掌握</b>平行线的判定与性质，并会作简单说理</span></div>
          <div><i>★</i><span><b>了解</b>平移的概念，会识别平移、画平移后的图形</span></div>
        </div>
      </div>
    </div>
  </div>
</section>
'''

JS = r'''
/* ================= 第 1 章 绘制 ================= */
var L3 = { y1:150, y2:350, P1x:760, P2x:644.5, x0:200, x1:1400 };
var SEC = { NE:[300,360], NW:[180,300], SW:[120,180], SE:[0,120] };
var NUM2SEC = {1:'NE',2:'NW',3:'SW',4:'SE',5:'NE',6:'NW',7:'SW',8:'SE'};
var NUM2V = {1:[760,150],2:[760,150],3:[760,150],4:[760,150],5:[644.5,350],6:[644.5,350],7:[644.5,350],8:[644.5,350]};
var PAIRS = { sbt:[[1,5],[2,6],[3,7],[4,8]], ncd:[[3,5],[4,6]], tpnc:[[3,6],[4,5]] };

/* 三线八角基础图：hi 为要高亮的角号数组 */
function threeFig(svg, hi, o){
  o = o || {};
  var y1 = L3.y1, y2 = L3.y2;
  line(L3.x0, y1, L3.x1, y1, { stroke: INK, w: 3.4, cap: 'round' });
  line(L3.x0, y2, L3.x1, y2, { stroke: INK, w: 3.4, cap: 'round' });
  line(820, 46, 589, 446, { stroke: INK, w: 3.4, cap: 'round' });
  hi.forEach(function(n){
    var s = NUM2SEC[n], V = NUM2V[n], a = SEC[s];
    sector(V[0], V[1], 76, a[0], a[1], { fill: '#F6D9CE' });
    arc(V[0], V[1], 46, a[0], a[1], { stroke: RED, w: 3.2 });
  });
  for (var n = 1; n <= 8; n++){
    var s = NUM2SEC[n], V = NUM2V[n], mid = (SEC[s][0] + SEC[s][1]) / 2, p = pt(V[0], V[1], 62, mid);
    var on = hi.indexOf(n) >= 0;
    txt(p.x, p.y + 10, String(n), { size: 30, fill: on ? RED : INK2, weight: on ? 700 : 400, num: true });
  }
  subTxt(172, 136, 'l', 1, { size: 30, fill: INK });
  subTxt(172, 336, 'l', 2, { size: 30, fill: INK });
  subTxt(846, 62, 'l', 3, { size: 30, fill: INK });
  if (o.par){
    /* 平行的双箭头标记 */
    [y1, y2].forEach(function(yy){
      var ax = 1230;
      path('M ' + (ax - 16) + ' ' + (yy - 9) + ' L ' + ax + ' ' + yy + ' L ' + (ax - 16) + ' ' + (yy + 9), { stroke: RED, w: 3, cap: 'round', join: 'round' });
      path('M ' + (ax + 6) + ' ' + (yy - 9) + ' L ' + (ax + 22) + ' ' + yy + ' L ' + (ax + 6) + ' ' + (yy + 9), { stroke: RED, w: 3, cap: 'round', join: 'round' });
    });
  }
  if (o.tag){
    txt(1500, 150, o.tag[0], { size: 34, fill: RED, weight: 700, anchor: 'start' });
    txt(1500, 205, o.tag[1], { size: 26, fill: INK2, anchor: 'start' });
    txt(1500, 250, o.tag[2], { size: 26, fill: INK2, anchor: 'start' });
  }
}

/* ---------- P1 对顶角 ---------- */
function drawP1(){
  var svg = $('#p1-svg'); if (!svg) return;
  var v = view(svg, 1800), H = v.H;
  var degs = [40, 55, 70, 90], th = degs[ST.p1 || 0];
  var O = { x: 640, y: 252 }, L = (th === 90 ? 178 : 200);
  var angB = 15, angD = 15 - th, angA = 195, angC = 195 - th;
  function E(a, l){ return pt(O.x, O.y, l || L, a); }
  var A = E(angA), B = E(angB), D = E(angD), C = E(angC);
  sector(O.x, O.y, 78, angD, angB, { fill: '#F6D9CE' });
  sector(O.x, O.y, 78, angC, angA, { fill: '#F6D9CE' });
  sector(O.x, O.y, 78, angA, angD + 360, { fill: 'rgba(244,231,202,.8)' });
  line(A.x, A.y, B.x, B.y, { stroke: INK, w: 3.6, cap: 'round' });
  line(C.x, C.y, D.x, D.y, { stroke: INK, w: 3.6, cap: 'round' });
  arc(O.x, O.y, 78, angD, angB, { stroke: RED, w: 3 });
  arc(O.x, O.y, 78, angC, angA, { stroke: RED, w: 3 });
  arc(O.x, O.y, 96, angA, angD + 360, { stroke: BRZ, w: 3 });
  dotp(O.x, O.y, { r: 6 });
  txt(O.x - 6, O.y + 36, 'O', { size: 28, fill: INK, num: true, weight: 700 });
  var pA = E(angA, L + 26), pB = E(angB, L + 28), pC = E(angC, L + 28), pD = E(angD, L + 26);
  txt(pA.x, pA.y + 10, 'A', { size: 30, fill: INK, num: true, weight: 700, italic: true });
  txt(pB.x, pB.y + 10, 'B', { size: 30, fill: INK, num: true, weight: 700, italic: true });
  txt(pC.x, pC.y + 10, 'C', { size: 30, fill: INK, num: true, weight: 700, italic: true });
  txt(pD.x, pD.y + 10, 'D', { size: 30, fill: INK, num: true, weight: 700, italic: true });
  var p1 = E((angD + angB) / 2, 118), p2 = E(195 - th / 2, 128), p3 = E(285 - th / 2, 130);
  txt(p1.x, p1.y + 11, '1', { size: 34, fill: RED, weight: 700, num: true });
  txt(p2.x, p2.y + 11, '2', { size: 34, fill: RED, weight: 700, num: true });
  txt(p3.x, p3.y + 11, '3', { size: 34, fill: BRZ, weight: 700, num: true });
  /* 右侧数据面板 */
  rect(1150, 52, 610, 352, { rx: 18, fill: '#FFFCF4', stroke: 'rgba(122,96,60,.28)', w: 1.6 });
  txt(1196, 122, '∠1 ＝ ∠2 ＝ ' + th + '°', { anchor: 'start', size: 44, fill: INK, weight: 700 });
  txt(1196, 160, '对顶角相等', { anchor: 'start', size: 25, fill: RED, weight: 600 });
  line(1196, 188, 1716, 188, { stroke: LN, w: 1.5, dash: '5 5' });
  txt(1196, 248, '∠3 ＝ 180° − ' + th + '° ＝ ' + (180 - th) + '°', { anchor: 'start', size: 38, fill: INK, weight: 600 });
  txt(1196, 286, '邻补角互补', { anchor: 'start', size: 25, fill: BRZ, weight: 600 });
  line(1196, 314, 1716, 314, { stroke: LN, w: 1.5, dash: '5 5' });
  if (th === 90) txt(1196, 372, '四个角都是 90°：两直线互相垂直', { anchor: 'start', size: 27, fill: JADE, weight: 700 });
  else txt(1196, 372, '∠1＋∠3＝180°，∠2＋∠3＝180°', { anchor: 'start', size: 25, fill: INK3 });
  $('#p1-foot').innerHTML = th === 90
    ? '当 ∠1＝90° 时，另外三个角也都是 90°——这时两条直线<b>互相垂直</b>，垂直是相交的一种特殊情况。'
    : '改变 ∠1 的度数：∠2 总等于 ∠1（<b>对顶角相等</b>），∠3 总等于 180°−∠1（<b>邻补角互补</b>）。';
}

/* ---------- P2 垂线 ---------- */
function drawP2(){
  var svg = $('#p2-svg'); if (!svg) return;
  var v = view(svg, 1800), H = v.H;
  var st = (ST.p2 === undefined ? 0 : ST.p2);
  var P = { x: 590, y: 96 }, Oy = 344;
  var pts = [
    { k: 0, x: 590, n: 'O', len: 248 },
    { k: 1, x: 746, n: 'A₁', len: Math.round(Math.sqrt(248 * 248 + 156 * 156)) },
    { k: 2, x: 902, n: 'A₂', len: Math.round(Math.sqrt(248 * 248 + 312 * 312)) },
    { k: 3, x: 1060, n: 'A₃', len: Math.round(Math.sqrt(248 * 248 + 470 * 470)) },
    { k: -1, x: 434, n: 'B₁', len: Math.round(Math.sqrt(248 * 248 + 156 * 156)) },
    { k: -2, x: 278, n: 'B₂', len: Math.round(Math.sqrt(248 * 248 + 312 * 312)) },
    { k: -3, x: 130, n: 'B₃', len: Math.round(Math.sqrt(248 * 248 + 460 * 460)) }
  ];
  line(70, Oy, 1180, Oy, { stroke: INK, w: 3.4, cap: 'round' });
  txt(1150, Oy + 46, 'l', { size: 32, fill: INK, num: true, italic: true, weight: 700 });
  /* 全部斜线段（浅色虚线） */
  pts.forEach(function(q){
    if (q.k === 0) return;
    var on = (st === 4) || (st === Math.abs(q.k));
    line(P.x, P.y, q.x, Oy, { stroke: on ? BLUE : LN2, w: on ? 3.4 : 1.8, dash: on ? null : '7 6', cap: 'round' });
    txt(q.x, Oy + 34, q.n, { size: 23, fill: on ? BLUE : INK3, weight: on ? 700 : 400 });
  });
  /* 垂线段 PO */
  var poOn = (st === 0 || st === 4);
  line(P.x, P.y, P.x, Oy, { stroke: RED, w: poOn ? 4.6 : 3.0, cap: 'round' });
  rmark(P.x, Oy, 0, -1, 1, 0, 20, { stroke: RED, w: 2.6 });
  txt(P.x, Oy + 34, 'O', { size: 24, fill: RED, weight: 700, num: true });
  dotp(P.x, P.y, { r: 7, fill: INK });
  txt(P.x - 26, P.y + 6, 'P', { size: 30, fill: INK, weight: 700, num: true, italic: true });
  /* 选中的斜线段强调 */
  if (st >= 1 && st <= 3){
    var q = pts[st];
    line(P.x, P.y, q.x, Oy, { stroke: BLUE, w: 4.6, cap: 'round' });
    txt(q.x, Oy + 34, q.n, { size: 24, fill: BLUE, weight: 700 });
  }
  /* 右侧数据面板 */
  rect(1250, 44, 510, 372, { rx: 18, fill: '#FFFCF4', stroke: 'rgba(122,96,60,.28)', w: 1.6 });
  txt(1284, 96, '各条线段的长度（cm）', { anchor: 'start', size: 24, fill: INK3 });
  var rows = [['PO', pts[0].len, RED], ['PA₁', pts[1].len, BLUE], ['PA₂', pts[2].len, BLUE], ['PA₃', pts[3].len, BLUE]];
  rows.forEach(function(r, i){
    var y = 154 + i * 52, sel = (st === 4) || (st === i);
    txt(1284, y, r[0], { anchor: 'start', size: 30, fill: sel ? r[2] : INK3, weight: 700 });
    txt(1404, y - 2, i === 0 ? '垂线段' : '斜线段', { anchor: 'start', size: 21, fill: sel ? r[2] : INK3 });
    txt(1732, y, (r[1] / 100).toFixed(2), { anchor: 'end', size: 32, fill: sel ? r[2] : INK3, weight: sel ? 700 : 400 });
  });
  line(1284, 336, 1732, 336, { stroke: LN, w: 1.5, dash: '5 5' });
  txt(1284, 376, '垂线段 PO 最短：2.48 cm', { anchor: 'start', size: 24, fill: RED, weight: 700 });
  var foot = $('#p2-foot');
  if (st === 0) foot.innerHTML = 'PO⊥l，O 为垂足：<b>PO 是点 P 到直线 l 的垂线段</b>，它的长度 2.48 cm 就是点 P 到直线 l 的距离。';
  else if (st === 4) foot.innerHTML = '比较四条线段：<b>PO＜PA₁＜PA₂＜PA₃</b>——连结直线外一点与直线上各点的所有线段中，<b>垂线段最短</b>。';
  else {
    var nm = ['', 'PA₁', 'PA₂', 'PA₃'][st], ln = (pts[st].len / 100).toFixed(2);
    foot.innerHTML = nm + '＝' + ln + ' cm，而垂线段 PO＝2.48 cm：<b>PO＜' + nm + '</b>，斜线段越长，离垂足越远。';
  }
}

/* ---------- P3 三线八角 ---------- */
var P3KEYS = ['sbt', 'ncd', 'tpnc'];
var P3TEXT = [
  ['同位角', '在截线 l₃ 的同侧，且分别在被截两线 l₁、l₂ 的同侧。', '形如字母 “F”：同一方向“平移”过去的两个角。'],
  ['内错角', '在截线 l₃ 的两侧，且都在被截两线 l₁、l₂ 之间。', '形如字母 “Z”：一上一下、一左一右。'],
  ['同旁内角', '在截线 l₃ 的同侧，且都在被截两线 l₁、l₂ 之间。', '形如字母 “U”：同侧夹在两线之间。']
];
function drawP3(){
  var svg = $('#p3-svg'); if (!svg) return;
  var v = view(svg, 1800), H = v.H;
  var m = ST.p3m || 0, key = P3KEYS[m], list = PAIRS[key];
  var box = $('#p3-chips');
  if (box.dataset.curm !== String(m)){
    box.dataset.curm = String(m); box.textContent = ''; ST.p3p = 0;
    list.forEach(function(p, i){
      var b = document.createElement('button');
      b.setAttribute('data-v', String(i));
      b.textContent = '∠' + p[0] + ' 与 ∠' + p[1];
      b.addEventListener('click', function(){
        ST.p3p = i;
        Array.prototype.forEach.call(box.querySelectorAll('button'), function(x){ x.classList.toggle('on', x === b); });
        render();
      });
      box.appendChild(b);
    });
  }
  var pi = clamp(ST.p3p || 0, 0, list.length - 1);
  ST.p3p = pi;
  $$('#p3-chips button').forEach(function(b, k){ b.classList.toggle('on', k === pi); });
  var pair = list[pi];
  threeFig(svg, pair);
  var t = P3TEXT[m];
  rect(1436, 56, 348, 316, { rx: 16, fill: '#FFFCF4', stroke: 'rgba(122,96,60,.28)', w: 1.6 });
  txt(1466, 108, t[0], { anchor: 'start', size: 34, fill: RED, weight: 700 });
  txt(1466, 156, '∠' + pair[0] + ' 与 ∠' + pair[1], { anchor: 'start', size: 32, fill: INK, weight: 700 });
  txt(1466, 198, '第 ' + (pi + 1) + ' 对 / 共 ' + list.length + ' 对', { anchor: 'start', size: 22, fill: INK3 });
  txt(1466, 240, '同类角还有：', { anchor: 'start', size: 21, fill: INK3 });
  var rest = list.filter(function(_, k){ return k !== pi; }).map(function(q){ return '∠' + q[0] + '∠' + q[1]; }).join('、');
  txt(1466, 272, rest, { anchor: 'start', size: 20, fill: INK2 });
  txt(1466, 322, '截线：l₃　被截线：l₁、l₂', { anchor: 'start', size: 21, fill: BRZ });
  $('#p3-foot').innerHTML = '<b>' + t[0] + '</b>：' + t[1] + t[2];
}

/* ---------- P4 平行线 ---------- */
function drawP4(){
  var svg = $('#p4-svg'); if (!svg) return;
  var v = view(svg, 1800), H = v.H;
  var st = ST.p4 || 0, foot = $('#p4-foot');
  if (st === 0){
    line(260, 330, 1340, 330, { stroke: INK, w: 3.6, cap: 'round' });
    line(430, 110, 1150, 470, { stroke: INK, w: 3.6, cap: 'round' });
    /* 交点 (855,330) */
    dotp(855, 330, { r: 6 });
    txt(870, 372, 'O', { size: 28, fill: INK, weight: 700, num: true });
    arc(855, 330, 54, 0, 33.4, { stroke: RED, w: 3 });
    txt(948, 370, '∠1', { size: 26, fill: RED, weight: 700, anchor: 'start' });
    txt(1330, 290, 'l₁', { size: 30, fill: INK, weight: 700, anchor: 'start' });
    txt(1220, 470, 'l₂', { size: 30, fill: INK, weight: 700, anchor: 'start' });
    txt(900, 180, '两条直线相交：只有一个公共点', { size: 30, fill: INK2 });
    foot.innerHTML = '在同一平面内，两条直线<b>相交</b>：有且只有一个公共点 O。转动其中一条直线，还可能得到什么位置关系？';
  } else if (st === 1){
    line(260, 230, 1340, 230, { stroke: INK, w: 3.6, cap: 'round' });
    line(260, 400, 1340, 400, { stroke: INK, w: 3.6, cap: 'round' });
    txt(1360, 240, 'l₁', { size: 30, fill: INK, weight: 700, anchor: 'start' });
    txt(1360, 410, 'l₂', { size: 30, fill: INK, weight: 700, anchor: 'start' });
    /* 距离标记 */
    line(700, 230, 700, 400, { stroke: BRZ, w: 2.4, dash: '6 5' });
    arrow(700, 300, 700, 234, { stroke: BRZ, size: 10 }); arrow(700, 300, 700, 396, { stroke: BRZ, size: 10 });
    txt(724, 322, '处处相等', { size: 24, fill: BRZ, anchor: 'start' });
    txt(900, 130, 'l₁ ∥ l₂　（l₁ 平行 l₂）', { size: 36, fill: RED, weight: 700 });
    txt(900, 470, '在同一平面内，不相交的两条直线叫作平行线', { size: 28, fill: INK2 });
    foot.innerHTML = '在同一平面内，两条直线<b>不相交</b>就是平行。记作 <b>l₁∥l₂</b>，读作“l₁ 平行 l₂”。';
  } else if (st === 2){
    line(260, 360, 1340, 360, { stroke: INK, w: 3.6, cap: 'round' });
    line(260, 170, 1340, 170, { stroke: RED, w: 3.8, cap: 'round' });
    dotp(800, 170, { r: 7 }); txt(776, 162, 'P', { size: 30, fill: INK, weight: 700, num: true, italic: true });
    txt(1360, 370, 'l', { size: 30, fill: INK, weight: 700, anchor: 'start' });
    txt(1360, 180, 'm', { size: 30, fill: RED, weight: 700, anchor: 'start' });
    /* 过 P 的另一条斜线（反例：不平行） */
    line(420, 60, 1080, 460, { stroke: LN2, w: 2.2, dash: '8 6' });
    txt(1040, 96, '过 P 的其他直线都与 l 相交', { size: 24, fill: INK3, anchor: 'end' });
    txt(900, 268, 'm∥l，且这样的直线只有一条', { size: 30, fill: RED, weight: 700 });
    foot.innerHTML = '基本事实：经过直线外一点，<b>有且只有一条</b>直线与这条直线平行。图中的 m 就是这条唯一的平行线。';
  } else {
    /* 三角尺与直尺 */
    rect(250, 330, 1120, 46, { rx: 8, fill: SOFT_GOLD, stroke: BRZ, w: 2 });
    txt(1340, 364, '直尺', { size: 22, fill: BRZ, anchor: 'start' });
    /* 原三角尺 */
    path('M 470 330 L 470 150 L 690 330 Z', { fill: 'rgba(168,64,45,.12)', stroke: RED, w: 3, join: 'round' });
    line(470, 110, 470, 330, { stroke: INK, w: 3.4, cap: 'round' });
    txt(450, 100, 'a', { size: 30, fill: INK, weight: 700, anchor: 'end' });
    /* 平移后的三角尺 */
    path('M 800 330 L 800 150 L 1020 330 Z', { fill: 'rgba(62,99,120,.10)', stroke: BLUE, w: 3, dash: '8 6', join: 'round' });
    line(800, 110, 800, 330, { stroke: BLUE, w: 3.4, cap: 'round' });
    txt(822, 104, 'b', { size: 30, fill: BLUE, weight: 700, anchor: 'start' });
    arrow(720, 220, 790, 220, { stroke: BRZ, size: 12 });
    txt(755, 204, '平移', { size: 22, fill: BRZ });
    txt(900, 60, '一落（直尺） · 二靠（三角尺） · 三移 · 四画', { size: 30, fill: INK, weight: 600 });
    txt(1150, 250, 'a∥b', { size: 40, fill: RED, weight: 700 });
    foot.innerHTML = '三角尺紧靠直尺的边移动，移动时方向不变，所以沿三角尺的边画出的两条直线 <b>a∥b</b>。';
  }
}

/* ---------- P5 平行线的判定 ---------- */
function drawP5(){
  var svg = $('#p5-svg'); if (!svg) return;
  var v = view(svg, 1800), H = v.H;
  var m = ST.p5m || 0, foot = $('#p5-foot');
  if (m === 3){
    line(260, 300, 1340, 300, { stroke: INK, w: 3.6, cap: 'round' });
    line(560, 90, 560, 430, { stroke: RED, w: 3.6, cap: 'round' });
    line(960, 90, 960, 430, { stroke: BLUE, w: 3.6, cap: 'round' });
    rmark(560, 300, 0, -1, 1, 0, 22, { stroke: RED, w: 2.6 });
    rmark(960, 300, 0, -1, 1, 0, 22, { stroke: BLUE, w: 2.6 });
    txt(540, 330, 'a', { size: 30, fill: RED, weight: 700, anchor: 'end' });
    txt(940, 330, 'b', { size: 30, fill: BLUE, weight: 700, anchor: 'end' });
    txt(250, 290, 'E', { size: 26, fill: INK, weight: 700, anchor: 'end' });
    txt(1350, 310, 'F', { size: 26, fill: INK, weight: 700, anchor: 'start' });
    txt(900, 484, 'a⊥EF，b⊥EF ⇒ a∥b', { size: 36, fill: RED, weight: 700 });
    foot.innerHTML = '<b>在同一平面内，垂直于同一条直线的两条直线互相平行。</b>依据：∠1＝∠2＝90°，同位角相等，两直线平行。';
    return;
  }
  var hi = [[1, 5], [3, 5], [3, 6]][m];
  threeFig(svg, hi);
  var tagTxt = [['∠1＝∠5＝60°', '同位角相等', '⇒ l₁∥l₂'], ['∠3＝∠5＝60°', '内错角相等', '⇒ l₁∥l₂'], ['∠3＝60°，∠6＝120°', '同旁内角互补', '⇒ l₁∥l₂']][m];
  rect(1470, 60, 300, 270, { rx: 16, fill: '#FFFCF4', stroke: 'rgba(122,96,60,.28)', w: 1.6 });
  txt(1500, 108, tagTxt[0], { anchor: 'start', size: m === 2 ? 24 : 28, fill: INK, weight: 700 });
  txt(1500, 158, tagTxt[1], { anchor: 'start', size: 28, fill: RED, weight: 700 });
  txt(1500, 208, tagTxt[2], { anchor: 'start', size: 32, fill: RED, weight: 700 });
  txt(1500, 262, m === 0 ? '基本事实' : '由方法 ① 推出', { anchor: 'start', size: 22, fill: INK3 });
  txt(1500, 300, '作用：由角定线', { anchor: 'start', size: 22, fill: BRZ });
  var f = [
    '<b>判定 ①</b>　两条直线被第三条直线所截，如果同位角相等，那么这两条直线平行。<br>简单地说：<b>同位角相等，两直线平行。</b>',
    '<b>判定 ②</b>　内错角相等，两直线平行。说理：∠5＝∠3，∠5 与 ∠1 是对顶角（∠1＝∠5），得 ∠1＝∠3，同位角相等 ⇒ l₁∥l₂。',
    '<b>判定 ③</b>　同旁内角互补，两直线平行。说理：∠6＋∠3＝180°，∠6＋∠5＝180° ⇒ ∠5＝∠3，内错角相等 ⇒ l₁∥l₂。'
  ][m];
  foot.innerHTML = f;
}

/* ---------- P6 平行线的性质 ---------- */
function drawP6(){
  var svg = $('#p6-svg'); if (!svg) return;
  var v = view(svg, 1800), H = v.H;
  var m = ST.p6m || 0, foot = $('#p6-foot');
  var hi = [[1, 5], [3, 5], [3, 6]][m];
  threeFig(svg, hi, { par: true });
  var tagTxt = [['∠1＝∠5＝60°', '同位角相等', '两直线平行'], ['∠3＝∠5＝60°', '内错角相等', '两直线平行'], ['∠3＝60°，∠6＝120°', '∠3＋∠6＝180°', '两直线平行']][m];
  rect(1470, 60, 300, 270, { rx: 16, fill: '#FFFCF4', stroke: 'rgba(122,96,60,.28)', w: 1.6 });
  txt(1500, 106, '已知 l₁∥l₂', { anchor: 'start', size: 28, fill: JADE, weight: 700 });
  txt(1500, 152, tagTxt[0], { anchor: 'start', size: m === 2 ? 24 : 28, fill: INK, weight: 700 });
  txt(1500, 200, tagTxt[1], { anchor: 'start', size: 28, fill: RED, weight: 700 });
  txt(1500, 250, tagTxt[2], { anchor: 'start', size: 24, fill: INK2 });
  txt(1500, 300, '作用：由线定角', { anchor: 'start', size: 22, fill: BRZ });
  var f = [
    '<b>性质 ①</b>　两条平行线被第三条直线所截，同位角相等。<br>简单地说：<b>两直线平行，同位角相等。</b>',
    '<b>性质 ②</b>　两直线平行，内错角相等。说理：由性质 ① 得 ∠1＝∠5，又 ∠1 与 ∠3 是对顶角，所以 ∠3＝∠5。',
    '<b>性质 ③</b>　两直线平行，同旁内角互补。说理：由性质 ① 得 ∠1＝∠5，又 ∠1＋∠6＝180°，所以 ∠5＋∠6＝180°。'
  ][m];
  foot.innerHTML = f;
}

/* ---------- P7 图形的平移 ---------- */
function drawP7(){
  var svg = $('#p7-svg'); if (!svg) return;
  var v = view(svg, 1800), H = v.H;
  var st = ST.p7 || 0, foot = $('#p7-foot');
  var A = { x: 300, y: 380 }, B = { x: 620, y: 380 }, C = { x: 440, y: 160 };
  var dx = 560, dy = -60;
  var A2 = { x: A.x + dx, y: A.y + dy }, B2 = { x: B.x + dx, y: B.y + dy }, C2 = { x: C.x + dx, y: C.y + dy };
  function tri(p, q, r, o){
    path('M ' + p.x + ' ' + p.y + ' L ' + q.x + ' ' + q.y + ' L ' + r.x + ' ' + r.y + ' Z', o);
  }
  /* 平移箭头 */
  arrow(250, 486, 810, 426, { stroke: BRZ, size: 14, w: 3 });
  txt(540, 478, '平移方向', { size: 24, fill: BRZ });
  /* 原三角形 */
  tri(A, B, C, { fill: 'rgba(168,64,45,.12)', stroke: RED, w: 3.4, join: 'round' });
  txt(A.x - 14, A.y + 32, 'A', { size: 30, fill: RED, weight: 700, num: true });
  txt(B.x + 14, B.y + 32, 'B', { size: 30, fill: RED, weight: 700, num: true });
  txt(C.x - 4, C.y - 16, 'C', { size: 30, fill: RED, weight: 700, num: true });
  if (st >= 1){
    tri(A2, B2, C2, { fill: 'rgba(62,99,120,.12)', stroke: BLUE, w: 3.4, join: 'round', dash: st === 1 ? null : null });
    txt(A2.x - 18, A2.y + 34, 'A′', { size: 30, fill: BLUE, weight: 700, num: true });
    txt(B2.x + 18, B2.y + 34, 'B′', { size: 30, fill: BLUE, weight: 700, num: true });
    txt(C2.x + 4, C2.y - 16, 'C′', { size: 30, fill: BLUE, weight: 700, num: true });
  }
  if (st >= 2){
    [[A, A2, 'AA′'], [B, B2, 'BB′'], [C, C2, 'CC′']].forEach(function(p){
      line(p[0].x, p[0].y, p[1].x, p[1].y, { stroke: JADE, w: 2.6, dash: '8 6' });
    });
    dotp(A.x, A.y, { r: 5, fill: RED }); dotp(A2.x, A2.y, { r: 5, fill: BLUE });
    dotp(B.x, B.y, { r: 5, fill: RED }); dotp(B2.x, B2.y, { r: 5, fill: BLUE });
    dotp(C.x, C.y, { r: 5, fill: RED }); dotp(C2.x, C2.y, { r: 5, fill: BLUE });
  }
  if (st === 3){
    /* 高亮 AA′ 与 BB′，标注相等 */
    line(A.x, A.y, A2.x, A2.y, { stroke: RED, w: 4.4 });
    line(B.x, B.y, B2.x, B2.y, { stroke: RED, w: 4.4 });
    txt((A.x + A2.x) / 2 - 30, (A.y + A2.y) / 2 - 14, 'AA′', { size: 26, fill: RED, weight: 700 });
    txt((B.x + B2.x) / 2 + 20, (B.y + B2.y) / 2 + 26, 'BB′', { size: 26, fill: RED, weight: 700 });
  }
  /* 右侧说明 */
  var notes = [
    ['①', '△ABC', '原图形：三个顶点 A、B、C'],
    ['②', '△A′B′C′', '沿箭头方向平移后所得'],
    ['③', 'AA′、BB′、CC′', '对应点连线平行且相等'],
    ['④', 'AA′ 的长', '就是平移的距离']
  ];
  var note = notes[st];
  rect(1250, 70, 510, 300, { rx: 18, fill: '#FFFCF4', stroke: 'rgba(122,96,60,.28)', w: 1.6 });
  txt(1284, 132, note[0] + '　' + note[1], { anchor: 'start', size: 32, fill: RED, weight: 700 });
  txt(1284, 190, note[2], { anchor: 'start', size: 26, fill: INK2 });
  if (st >= 2){
    txt(1284, 250, 'AA′∥BB′∥CC′', { anchor: 'start', size: 30, fill: JADE, weight: 700 });
    txt(1284, 294, 'AA′＝BB′＝CC′', { anchor: 'start', size: 30, fill: JADE, weight: 700 });
  } else {
    txt(1284, 250, '对应线段相等、对应角相等', { anchor: 'start', size: 25, fill: INK3 });
    txt(1284, 294, '形状、大小都不改变', { anchor: 'start', size: 25, fill: INK3 });
  }
  var f = [
    '三角形 ABC 的三个顶点 A、B、C 各按箭头方向移动同样的距离，得到对应点 A′、B′、C′。',
    '连结对应顶点得到 △A′B′C′：<b>平移不改变图形的形状和大小</b>，△ABC ≌ △A′B′C′。',
    '连结对应对点：<b>AA′∥BB′∥CC′ 且 AA′＝BB′＝CC′</b>。',
    '对应点连线的长度就是<b>平移的距离</b>；由 A 到 A′ 的方向就是平移的方向。'
  ][st];
  foot.innerHTML = f;
}

/* ---------- 考点测评 ---------- */
var QS = [
  { kp: '1.1 对顶角', stem: '直线 AB 与 CD 相交于点 O，若 ∠AOC＝50°，则 ∠BOD 的度数是（　）', opts: ['40°', '50°', '130°', '150°'], ans: 1, exp: '∠BOD 与 ∠AOC 是对顶角，对顶角相等，所以 ∠BOD＝∠AOC＝50°。' },
  { kp: '1.1 邻补角', stem: '上题中，∠AOD 的度数是（　）', opts: ['40°', '50°', '130°', '150°'], ans: 2, exp: '∠AOD 与 ∠AOC 互为邻补角，∠AOD＝180°−50°＝130°。' },
  { kp: '1.1 垂直', stem: '下列说法正确的是（　）', opts: ['两条直线相交所成的四个角中，有一个是直角，则这两条直线互相垂直', '两条直线相交，四个角一定都是直角', '过直线外一点可以画两条直线与已知直线垂直', '垂线段就是点到直线的距离'], ans: 0, exp: '有一个角是直角即互相垂直；过一点有且只有一条直线与已知直线垂直；点到直线的距离是垂线段的长度，不是垂线段本身。' },
  { kp: '1.1 垂线段最短', stem: '点 P 在直线 l 外，PO⊥l 于点 O，A，B 是 l 上异于 O 的两点，则下列关系一定成立的是（　）', opts: ['PO＞PA', 'PO＝PA', 'PO＜PA', 'PO≥PA'], ans: 2, exp: '连结直线外一点与直线上各点的所有线段中，垂线段最短，所以 PO＜PA，PO＜PB。' },
  { kp: '1.2 内错角', stem: '两条直线被第三条直线所截，两个角分别在截线的两侧，并且都在两条直线之间，这样的一对角叫作（　）', opts: ['对顶角', '同位角', '内错角', '同旁内角'], ans: 2, exp: '在截线两侧、两线之间的是内错角，形如 “Z”。' },
  { kp: '1.2 同旁内角', stem: '两条直线被第三条直线所截，两个角都在截线的同侧，并且都在两条直线之间，这样的一对角叫作（　）', opts: ['同位角', '内错角', '同旁内角', '邻补角'], ans: 2, exp: '在截线同侧、两线之间的是同旁内角，形如 “U”。' },
  { kp: '1.3 平行公理', stem: '经过直线外一点，有几条直线与这条直线平行（　）', opts: ['0 条', '1 条', '2 条', '无数条'], ans: 1, exp: '基本事实：经过直线外一点，有且只有一条直线与这条直线平行。' },
  { kp: '1.4 判定 · 同位角', stem: '若 ∠1 与 ∠2 是同位角，且 ∠1＝∠2＝70°，则（　）', opts: ['两直线平行', '两直线相交', '两直线垂直', '不能确定'], ans: 0, exp: '同位角相等，两直线平行。' },
  { kp: '1.4 判定 · 同旁内角', stem: '已知 ∠A 与 ∠B 是同旁内角，若 ∠A＝65°，要使两直线平行，则 ∠B 应为（　）', opts: ['65°', '115°', '25°', '155°'], ans: 1, exp: '同旁内角互补，两直线平行：∠B＝180°−65°＝115°。' },
  { kp: '1.5 性质 · 内错角', stem: '已知 a∥b，直线 c 与 a，b 相交，∠1 与 ∠2 是内错角，若 ∠1＝55°，则 ∠2＝（　）', opts: ['35°', '55°', '125°', '145°'], ans: 1, exp: '两直线平行，内错角相等，所以 ∠2＝∠1＝55°。' },
  { kp: '1.4 判定推论', stem: '在同一平面内，a⊥c，b⊥c，则 a 与 b（　）', opts: ['垂直', '平行', '相交', '不能确定'], ans: 1, exp: '在同一平面内，垂直于同一条直线的两条直线互相平行。' },
  { kp: '1.6 平移', stem: '把三角形 ABC 沿水平方向向右平移 4 cm 得到三角形 A′B′C′，则下列说法错误的是（　）', opts: ['BC＝B′C′', 'AA′∥BB′ 且 AA′＝BB′', '三角形的形状不变，面积变大', '∠A＝∠A′'], ans: 2, exp: '平移不改变图形的形状和大小，面积不变；对应线段相等，对应角相等，对应点连线平行且相等。' }
];
var QUIZ_TIP = ['回看 1.1—1.5 的定义与例题', '重点补错题涉及的小节', '可以进入第 2 章的学习'];

DRAW[1] = drawP1; DRAW[2] = drawP2; DRAW[3] = drawP3; DRAW[4] = drawP4;
DRAW[5] = drawP5; DRAW[6] = drawP6; DRAW[7] = drawP7;
'''