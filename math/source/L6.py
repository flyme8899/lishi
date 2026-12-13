# -*- coding: utf-8 -*-
from common import *

TABS = ['导入', '探究', '例题', '归纳', '练习', '小测']

P0 = page(0, cover('6', '角的大小<em>比较</em>',
    '两把扇子张开，哪一把张得更大？角也有大小，可以量出来比，也可以叠起来看。',
    '本课学会用度量法和叠合法比较角的大小，认识直角、锐角、钝角，并会数图中的角。',
    [('2', '种比较方法<br>度量法 · 叠合法'), ('3', '类角<br>直角 · 锐角 · 钝角'), ('4', '题小测<br>25 分一题，即时判分')],
    [(1, '开始：比一比'), (4, '练习：四道题'), (5, '小测：当堂检测')],
    '把两个角的顶点和一条边重合，看另一条边落在哪里——这就是叠合比较。',
    ['度量法', '叠合法', '三类角']), on=True)

P1 = page(1, bar('角的大小比较', '度数比大小，叠合看包含',
                 ['6.6 节 · <b>比较</b>', '点按钮换角度']) + '''
  <div class="stage-grid">
    <div class="card">
      <div class="card-head"><h3>∠AOC 与 ∠AOB 谁大</h3><span class="sub" id="fig-sub">∠AOB＝50°，顶点与 OA 重合</span></div>
      <svg id="fig-svg" aria-label="角的大小比较"></svg>
      <div class="num-chips" id="fig-chips"></div>
      <div class="stage-foot" id="fig-foot">落在内部则小，落在外部则大，两边都重合则相等。</div>
    </div>
    <div class="side">
      ''' + card('比较的两个办法', '量角器或叠合', law([
        ('·', '<em>度量法</em>：量出度数，度数大的角大。'),
        ('·', '<em>叠合法</em>：顶点重合、一边重合，看另一边的位置。'),
        ('·', '两边都重合，就说这两个角相等。')]),
        '12.30° 与 12°30′ 不相等：12.30°＝12°18′，比 12°30′ 小。') + '''
      ''' + card('直角、锐角、钝角', '按度数分类', law([
        ('·', '<em>直角</em>：等于 90°，记作 Rt∠，顶点处画“┐”。'),
        ('·', '<em>锐角</em>：大于 0° 且小于 90°。'),
        ('·', '<em>钝角</em>：大于 90° 且小于 180°。')])) + '''
      ''' + card('数角不重不漏', '按边数，不靠眼睛数', law([
        ('1', '以 OA 为一边：∠AOB、∠AOC、∠AOD，共 3 个。'),
        ('2', '以 OB 为一边（不回头）：∠BOC、∠BOD，共 2 个。'),
        ('3', '以 OC 为一边：∠COD，1 个。合计 3＋2＋1＝6 个。')])) + '''
    </div>
  </div>''')

P2 = page(2, bar('例题精讲', '先比大小，再分类，最后数角',
                 ['6.6 节 · <b>例题</b>', '先做后看']) + '''
  <div class="p7-grid">
    <div class="card">
      <div class="card-head"><h3>例 1　叠合比较</h3><span class="sub">教材 6.6 例</span></div>
      <div class="law">
        <div class="law-item"><b>题</b><span>已知∠AOB＝50°，∠AOC＝80°，且 OA 是公共边，比较∠AOB 与∠AOC 的大小。</span></div>
        <div class="law-item"><b>析</b><span>顶点 O 重合、边 OA 重合，看另一边：OC 落在∠AOB 的外部。</span></div>
        <div class="law-item"><b>答</b><span>∠AOC＞∠AOB（80°＞50°）。</span></div>
      </div>
      <div class="note-band">叠合比较三步：顶点重合 → 一边重合 → 看另一边落在内部、外部还是重合。</div>
      <div class="card-head" style="padding-top:8px;"><h3>例 2　数一数图中有几个角</h3><span class="sub">教材图 6-37</span></div>
      <div class="law">
        <div class="law-item"><b>题</b><span>∠AOC＝∠BOD＝90°，A、O、E 在一条直线上，图中有几个直角、几个锐角、几个钝角？</span></div>
        <div class="law-item"><b>1</b><span>直角：∠AOC、∠BOD、∠COE，共 <em>3 个</em>。</span></div>
        <div class="law-item"><b>2</b><span>锐角：∠AOB、∠BOC、∠COD、∠DOE，共 <em>4 个</em>。</span></div>
        <div class="law-item"><b>3</b><span>钝角：∠AOD、∠BOE，共 <em>2 个</em>。</span></div>
      </div>
      <div class="card-head" style="padding-top:8px;"><h3>例 3　度数要统一</h3><span class="sub">别被写法骗了</span></div>
      <div class="law">
        <div class="law-item"><b>题</b><span>比较 12.30° 与 12°30′ 的大小。</span></div>
        <div class="law-item"><b>解</b><span>12.30°＝12°18′，18′＜30′，所以 12.30°＜12°30′。</span></div>
      </div>
    </div>
    <div class="side">
      ''' + card('关键一句话', '比较的本质', law([
        ('·', '角的大小只看<em>张开的程度</em>，与边画多长无关。'),
        ('·', '度数大的角大；叠合时看另一边的位置。')]),
        '把角的两边延长，角的大小不变。') + '''
      ''' + card('易错提醒', '三个常见错', warn([
        ('·', '<b>以为边长的角大</b>：角的大小与边长无关。'),
        ('·', '<b>12.30°＝12°30′</b>：错，0.30°＝18′。'),
        ('·', '<b>数角重复</b>：∠AOB 与∠BOA 是同一个角。')])) + '''
      ''' + card('三类角的判断', '看与 90° 的关系', law([
        ('1', '等于 90° → 直角，标“┐”。'),
        ('2', '小于 90° → 锐角。'),
        ('3', '大于 90° 小于 180° → 钝角。')])) + '''
      ''' + card('板书要点', '一块黑板写清楚', warn([
        ('·', '比较：量度数或叠合看落点。'),
        ('·', '分类：锐角＜90°＝直角＜钝角＜180°。'),
        ('·', '数角：按边顺序数，3＋2＋1。')])) + '''
    </div>
  </div>''')

P3 = page(3, bar('归纳整理', '两种方法、三类角、一个数角公式',
                 ['6.6 节 · <b>归纳</b>', '对照检查']) + '''
  <div class="p7-grid">
    <div class="card">
      <div class="card-head"><h3>比较与分类</h3><span class="sub">一张表看懂</span></div>
      <table class="cmp">
        <tr><th>项目</th><th>做法</th><th>注意</th></tr>
        <tr><td>度量法</td><td>量出度数比大小</td><td>内圈外圈别读混</td></tr>
        <tr><td>叠合法</td><td>顶点、一边重合，看另一边</td><td>必须在同一平面内叠</td></tr>
        <tr><td>直角</td><td>90°，标“┐”</td><td>Rt∠</td></tr>
        <tr><td>锐角 / 钝角</td><td>0°—90° / 90°—180°</td><td>不包含 0°、180°</td></tr>
      </table>
      <div class="card-head" style="padding-top:8px;"><h3>数角的公式</h3><span class="sub">n 条射线共顶点</span></div>
      <div class="law">
        <div class="law-item"><b>1</b><span>从第一条边开始，依次与后面的边配对。</span></div>
        <div class="law-item"><b>2</b><span>角的总数＝1＋2＋…＋(n－1)＝n(n－1)/2。</span></div>
        <div class="law-item"><b>3</b><span>例：4 条射线，1＋2＋3＝6 个角。</span></div>
      </div>
      <div class="note-band">角的大小与边画多长无关；比较时先统一单位（都化成度或都化成度分秒）。</div>
      <div class="mind" style="margin-top:12px;">
        <div class="row"><div class="lb">比较</div><div class="boxes">
          <div class="bx">量度数<b>度量法</b></div><span class="ar">→</span>
          <div class="bx">看落点<b>叠合法</b></div><span class="ar">→</span>
          <div class="bx">三类角<b>锐 · 直 · 钝</b></div></div></div>
      </div>
    </div>
    <div class="side">
      ''' + card('口诀', '背下来不混', law([
        ('·', '角的大小看张开，边画多长都不改。'),
        ('·', '内部小、外部大、重合等。')])) + '''
      ''' + card('三个易错点', '当堂对照', warn([
        ('·', '把边长的角当成大角。'),
        ('·', '12.30° 与 12°30′ 混为一谈。'),
        ('·', '数角时把同一个角数两遍。')])) + '''
      ''' + card('两种常见问法', '考试就考这些', law([
        ('1', '比较两个角的大小并说明方法。'),
        ('2', '数图中直角、锐角、钝角各几个。')])) + '''
    </div>
  </div>''')

P4 = page(4, bar('当堂练习', '四道题，先做后对',
                 ['6.6 节 · <b>练习</b>', '点按钮看答案']) + '''
  <div class="p7-grid">
    <div class="card">
      <div class="card-head"><h3>练一练</h3><span class="sub">先在本子上写，再点开答案</span></div>
      <div style="padding:2px;">
        <div class="qa"><div class="qs"><b>1.</b> 下列说法正确的是（　　）<br>A. 角的两边越长，角越大　B. 直角等于 90°<br>C. 钝角小于 90°　D. 12.30°＝12°30′</div>
          <button class="reveal">点这里看答案</button>
          <div class="ans">B。角的大小与边长无关；钝角大于 90°；12.30°＝12°18′。</div></div>
        <div class="qa"><div class="qs"><b>2.</b> 把一个 30° 的角的两边都延长一倍，得到的角是 ______ 度。</div>
          <button class="reveal">点这里看答案</button>
          <div class="ans">30°。角的大小只与张开的程度有关，与边长无关。</div></div>
        <div class="qa"><div class="qs"><b>3.</b> 从同一点引出 4 条射线，图中共有 ______ 个角。</div>
          <button class="reveal">点这里看答案</button>
          <div class="ans">6 个。1＋2＋3＝6（个），即 4×3÷2。</div></div>
        <div class="qa"><div class="qs"><b>4.</b> 已知∠AOB＝65°，∠BOC＝40°，OC 在∠AOB 内部，则∠AOC＝______。</div>
          <button class="reveal">点这里看答案</button>
          <div class="ans">25°。∠AOC＝∠AOB－∠BOC＝65°－40°＝25°。</div></div>
      </div>
    </div>
    <div class="side">
      ''' + card('做题顺序', '三步走', law([
        ('1', '先看是“比大小”还是“分类”。'),
        ('2', '比大小：量度数或看落点。'),
        ('3', '数角：按边顺序数，不回头。')])) + '''
      ''' + card('被问到的“为什么”', '说理要完整', law([
        ('·', '为什么边延长角不变？因为角是两条射线张开的程度，射线无限长。'),
        ('·', '为什么 4 条射线有 6 个角？每两条射线确定一个角。')])) + '''
      ''' + card('动笔提示', '画图要规范', warn([
        ('·', '直角要标“┐”。'),
        ('·', '比较时两条边要画在同一平面。'),
        ('·', '数角时在图上标序号。')])) + '''
    </div>
  </div>''')

P5 = page(5, bar('课堂小测', '四道题，25 分一题，点选项即时判分',
                 ['6.6 节 · <b>小测</b>', '错题当场回看']) + quiz_page(
    [('比较方法', '6.6'), ('三类角', '6.6'), ('数角', '6.6'), ('角度计算', '6.6')],
    ['先独立作答，<b>再</b>看解析；错题回到第 2 页切换角度再看一遍。',
     '本课最容易错的是<b>以为边长的角大</b>。',
     '点“上一题/下一题”切换，答题卡上的圆点会显示对错。'],
    ['比较错：回看第 4 页对比表。',
     '分类错：回看第 2 页“三类角的判断”。',
     '数角错：回看第 4 页数角公式。']))

JS = r"""
    /* ================= 6.6 角的大小比较 ================= */
    var QUIZ = [
      { kp: '6.6 角的大小', stem: '下列说法正确的是（　）', opts: ['角的两边越长，角越大', '直角等于 90°', '钝角小于 90°', '12.30°＝12°30′'], ans: 1, exp: '角的大小与边长无关；钝角大于 90° 小于 180°；12.30°＝12°18′，不等于 12°30′。' },
      { kp: '6.6 叠合比较', stem: '∠AOB＝50°，∠AOC＝80°，OA 为公共边，则（　）', opts: ['∠AOB＞∠AOC', '∠AOB＝∠AOC', '∠AOB＜∠AOC', '无法比较'], ans: 2, exp: '顶点与一边重合时，OC 落在∠AOB 外部，说明∠AOC 更大，即∠AOB＜∠AOC。' },
      { kp: '6.6 数角', stem: '从同一点引出 4 条射线，图中共有角的个数是（　）', opts: ['4 个', '5 个', '6 个', '8 个'], ans: 2, exp: '每两条射线确定一个角，共 1＋2＋3＝6 个，即 4×3÷2＝6。' },
      { kp: '6.6 角的计算', stem: '∠AOB＝65°，∠BOC＝40°，OC 在∠AOB 内部，则∠AOC 的度数是（　）', opts: ['15°', '25°', '40°', '105°'], ans: 1, exp: 'OC 在内部时∠AOC＝∠AOB－∠BOC＝65°－40°＝25°。' }
    ];
    var AOB = 50, AOCS = [30, 50, 80];
    function drawFig(){
      var svg = $('#fig-svg'); if (!svg) return;
      var v = view(svg, 1200), W = v.W, H = v.H;
      var cx = Math.round(W * 0.28), cy = Math.round(H * 0.80), R = Math.round(Math.min(H * 0.56, W * 0.34));
      var a = AOCS[ST.k];
      var rel = a > AOB ? '外部' : (a < AOB ? '内部' : '重合');
      /* 射线 */
      seg(svg, cx, cy, cx + R, cy, { color: INK, w: 3.4 });
      var pb = pt(cx, cy, R, AOB), pc = pt(cx, cy, R, a);
      seg(svg, cx, cy, pb.x, pb.y, { color: RED, w: 3.4 });
      seg(svg, cx, cy, pc.x, pc.y, { color: JADE, w: 3, dash: a === AOB ? '' : '9 6' });
      dotP(svg, cx, cy, 'O', -10, 34, INK);
      svg.appendChild(txt(cx + R - 26, cy + 34, 'A', { size: 22, fill: INK, weight: 600 }));
      svg.appendChild(txt(pb.x + 16, pb.y - 14, 'B', { size: 22, fill: RED, weight: 600 }));
      svg.appendChild(txt(pc.x + 16, pc.y + 22, 'C', { size: 22, fill: JADE, weight: 600 }));
      /* 两个弧 */
      var r1 = 110, r2 = 150;
      svg.appendChild(path(arcD(cx, cy, a > AOB ? r2 : r1, 0, AOB), { stroke: RED, w: 2, fill: 'none' }));
      svg.appendChild(path(arcD(cx, cy, a > AOB ? r1 : r2, 0, a), { stroke: JADE, w: 2, fill: 'none' }));
      var m1 = pt(cx, cy, (a > AOB ? r2 : r1) + 36, AOB / 2), m2 = pt(cx, cy, (a > AOB ? r1 : r2) + 36, a / 2);
      svg.appendChild(txt(m1.x + 26, m1.y, '∠AOB', { size: 18, fill: RED, num: false }));
      svg.appendChild(txt(m2.x + 26, m2.y + 20, '∠AOC', { size: 18, fill: JADE, num: false }));
      /* 结论卡 */
      var bx = Math.round(W * 0.62), by = Math.round(H * 0.14);
      svg.appendChild(rect(bx, by, W - bx - 46, 220, { rx: 12, fill: 'rgba(255,250,238,.92)', stroke: 'rgba(168,64,45,.3)', w: 1.2 }));
      svg.appendChild(txt(bx + 26, by + 46, '∠AOB＝50°，∠AOC＝' + a + '°', { size: 22, fill: INK2, anchor: 'start', num: false }));
      svg.appendChild(txt(bx + 26, by + 100, 'OC 落在∠AOB 的' + rel, { size: 24, fill: BRZ, anchor: 'start', num: false }));
      var eq = a > AOB ? '∠AOC＞∠AOB' : (a < AOB ? '∠AOC＜∠AOB' : '∠AOC＝∠AOB');
      svg.appendChild(txt(bx + 26, by + 154, eq, { size: 30, fill: RED, anchor: 'start', num: false, weight: 700 }));
      svg.appendChild(txt(bx + 26, by + 196, a === AOB ? '两边都重合，两角相等。' : '叠合：顶点重合、OA 重合，看 OC。', { size: 17, fill: INK3, anchor: 'start', num: false }));
      /* 分类提示 */

      var sub = $('#fig-sub'); if (sub) sub.textContent = '∠AOB＝50°，∠AOC＝' + a + '°';
      var ft = $('#fig-foot'); if (ft) ft.textContent = 'OC 落在' + rel + '：' + eq + '。';
    }
    function initChips(){
      buildChips('#fig-chips', ['∠AOC＝30°', '∠AOC＝50°', '∠AOC＝80°'], ST.k, function(k){ ST.k = k; drawFig(); barAll(); });
    }
"""

LESSON = {'no': '6', 'title': '角的大小比较', 'short': '角比较',
          'tabs': TABS, 'pages': [P0, P1, P2, P3, P4, P5], 'js': JS}
