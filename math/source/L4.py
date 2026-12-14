# -*- coding: utf-8 -*-
from common import *

TABS = ['导入', '探究', '例题', '归纳', '练习', '小测']

P0 = page(0, cover('4', '线段的<em>和差</em>',
    '一根绳子剪成两段，两段接起来还是一根；知道全长和一段，另一段就能算出来。线段的“加加减减”，就是本课要学的和与差。',
    '本课从“AC＋CB＝AB”出发，学会线段的和差计算，认识线段的中点，并用它解决计算问题。',
    [('1', '个核心式子<br>AC＋CB＝AB'), ('1', '个关键点<br>中点：一半'), ('4', '题小测<br>25 分一题，即时判分')],
    [(1, '开始：分与合'), (4, '练习：四道题'), (5, '小测：当堂检测')],
    '把一根绳子对折，折痕处就是这根绳子的“中点”。',
    ['线段和差', '中点', '方程思想']), on=True)

P1 = page(1, bar('线段的和差', '两段接起来是全长，减去一段得另一段',
                 ['6.4 节 · <b>和差</b>', '点按钮换位置']) + '''
  <div class="stage-grid">
    <div class="card">
      <div class="card-head"><h3>点 C 在 AB 上，AC 与 CB 各多长</h3><span class="sub" id="fig-sub">AB＝10 cm</span></div>
      <svg id="fig-svg" aria-label="线段的和差与中点"></svg>
      <div class="num-chips" id="fig-chips"></div>
      <div class="stage-foot" id="fig-foot">AC＋CB＝AB；当 C 是 AB 的中点时，AC＝CB＝½AB。</div>
    </div>
    <div class="side">
      ''' + card('线段的和与差', '和差仍是一条线段', law([
        ('·', '若一条线段的长度是另两条线段长度的和，这条线段就叫另两条线段的<em>和</em>。'),
        ('·', 'AC＋CB＝AB；AC＝AB－CB；CB＝AB－AC。'),
        ('·', '画一条线段等于已知两条线段的和：先画一条，再在延长线上截取另一条。')]),
        '和差的前提是三条线段在同一条直线上，并且有公共端点。') + '''
      ''' + card('线段的中点', '一半与两倍', law([
        ('·', '点 C 在线段 AB 上，且 AC＝CB，点 C 就叫线段 AB 的<em>中点</em>。'),
        ('·', 'AC＝CB＝<em>½AB</em>；AB＝2AC＝2CB。'),
        ('·', '中点只有一个，它把线段分成相等的两段。')]),
        '写结论时要写全：AC＝CB＝½AB，不能只写“AC＝½AB”。') + '''
      ''' + card('三种常见位置', '先画图再算', law([
        ('1', 'C 在 A、B 之间：AB＝AC＋CB。'),
        ('2', 'C 在 AB 的延长线上：AB＝AC－CB。'),
        ('3', 'C 与 A 或 B 重合：是特殊情形。')])) + '''
    </div>
  </div>''')

P2 = page(2, bar('例题精讲', '先写式子，再代数字',
                 ['6.4 节 · <b>例题</b>', '先做后看']) + '''
  <div class="p7-grid">
    <div class="card">
      <div class="card-head"><h3>例 1　和差的基本用法</h3><span class="sub">教材 6.4 例 1</span></div>
      <div class="law">
        <div class="law-item"><b>题</b><span>已知线段 AB＝10 cm，点 C 在 AB 上，AC＝4 cm，求 CB 的长。</span></div>
        <div class="law-item"><b>解</b><span>因为 C 在 AB 上，所以 AC＋CB＝AB，</span></div>
        <div class="law-item"><b></b><span>CB＝AB－AC＝10－4＝<em>6</em>（cm）。</span></div>
      </div>
      <div class="note-band">先写“AC＋CB＝AB”，再代数字——式子写对了，计算才不会错位。</div>
      <div class="card-head" style="padding-top:8px;"><h3>例 2　两个中点</h3><span class="sub">教材 6.4 例 2</span></div>
      <div class="law">
        <div class="law-item"><b>题</b><span>点 C 在线段 AB 上，M、N 分别是 AC、CB 的中点，AB＝9 cm，求 MN 的长。</span></div>
        <div class="law-item"><b>1</b><span>M 是 AC 的中点 → MC＝½AC；N 是 CB 的中点 → CN＝½CB。</span></div>
        <div class="law-item"><b>2</b><span>MN＝MC＋CN＝½AC＋½CB＝½（AC＋CB）＝½AB。</span></div>
        <div class="law-item"><b>3</b><span>所以 MN＝½×9＝<em>4.5</em>（cm）。</span></div>
      </div>
      <div class="card-head" style="padding-top:8px;"><h3>例 3　反过来求全长</h3><span class="sub">已知一半求整体</span></div>
      <div class="law">
        <div class="law-item"><b>题</b><span>点 P 是线段 AB 的中点，CP＝1.5 cm，C 在 AB 上且 AC＝6 cm，求 AB。</span></div>
        <div class="law-item"><b>解</b><span>AP＝AC＋CP＝6＋1.5＝7.5（cm）；P 是中点，所以 AB＝2AP＝<em>15</em>（cm）。</span></div>
      </div>
    </div>
    <div class="side">
      ''' + card('关键一句话', '和差的本质', law([
        ('·', '三条线段共线且有公共端点，才能写和差。'),
        ('·', '大减小得小，小加小得大。')]),
        '不会做时先画图，把已知长度标在图上。') + '''
      ''' + card('易错提醒', '三个常见错', warn([
        ('·', '<b>中点只写一半</b>：要写 AC＝CB＝½AB。'),
        ('·', '<b>忘记公共端点</b>：乱用 AC＋CB＝AB。'),
        ('·', '<b>单位漏写</b>：结果后面要带 cm。')])) + '''
      ''' + card('方程思想', '设未知数更快', law([
        ('1', '设所求线段为 x。'),
        ('2', '用中点、和差把其他线段用 x 表示。'),
        ('3', '列方程求解，最后检验是否符合图形。')])) + '''
      ''' + card('板书要点', '一块黑板写清楚', warn([
        ('·', '和：AC＋CB＝AB。'),
        ('·', '中点：AC＝CB＝½AB。'),
        ('·', '两中点：MN＝½AB。')])) + '''
    </div>
  </div>''')

P3 = page(3, bar('归纳整理', '一个式子、一个中点、三种位置',
                 ['6.4 节 · <b>归纳</b>', '对照检查']) + '''
  <div class="p7-grid">
    <div class="card">
      <div class="card-head"><h3>和差与中点</h3><span class="sub">所有计算都从这两组式子出发</span></div>
      <table class="cmp">
        <tr><th>关系</th><th>式子</th><th>用法</th></tr>
        <tr><td>和</td><td>AC＋CB＝AB</td><td>已知两段求全长</td></tr>
        <tr><td>差</td><td>CB＝AB－AC</td><td>已知全长与一段求另一段</td></tr>
        <tr><td>中点</td><td>AC＝CB＝½AB</td><td>已知全长求一半，或反过来</td></tr>
        <tr><td>两中点</td><td>MN＝½AB</td><td>两个中点之间的距离</td></tr>
      </table>
      <div class="card-head" style="padding-top:8px;"><h3>三种位置，三种式子</h3><span class="sub">先画图，再选式子</span></div>
      <div class="law">
        <div class="law-item"><b>1</b><span>C 在 AB 之间：AB＝AC＋CB。</span></div>
        <div class="law-item"><b>2</b><span>C 在 AB 延长线上：AB＝AC－CB。</span></div>
        <div class="law-item"><b>3</b><span>C 与端点重合：AC＝0 或 AC＝AB，是特殊情形。</span></div>
      </div>
      <div class="note-band">遇到“中点”，先写两等式；遇到“和差”，先写一条等式再代数字。</div>
      <div class="mind" style="margin-top:12px;">
        <div class="row"><div class="lb">已知</div><div class="boxes">
          <div class="bx">全长与一段<b>求另一段</b></div><span class="ar">→</span>
          <div class="bx">中点<b>一半</b></div><span class="ar">→</span>
          <div class="bx">两中点<b>MN＝½AB</b></div></div></div>
      </div>
    </div>
    <div class="side">
      ''' + card('口诀', '背下来不混', law([
        ('·', '两段相加是全长，全长减段是另一段。'),
        ('·', '中点一半，一半两倍。'),
        ('·', '两个中点连起来，正好是全长的一半。')])) + '''
      ''' + card('三个易错点', '当堂对照', warn([
        ('·', '不画图就套式子。'),
        ('·', '中点只写“AC＝½AB”，漏了 CB。'),
        ('·', '把“延长线上”当成“之间”。')])) + '''
      ''' + card('两种常见问法', '考试就考这些', law([
        ('1', '给全长和一段，求另一段（和差型）。'),
        ('2', '给中点、给两中点距离，求全长（倍分型）。')])) + '''
    </div>
  </div>''')

P4 = page(4, bar('当堂练习', '四道题，先做后对',
                 ['6.4 节 · <b>练习</b>', '点按钮看答案']) + '''
  <div class="p7-grid">
    <div class="card">
      <div class="card-head"><h3>练一练</h3><span class="sub">先在本子上写，再点开答案</span></div>
      <div style="padding:2px;">
        <div class="qa"><div class="qs"><b>1.</b> 已知 AB＝12 cm，点 C 在 AB 上，AC＝5 cm，则 CB＝______ cm。</div>
          <button class="reveal">点这里看答案</button>
          <div class="ans">7。CB＝AB－AC＝12－5＝7（cm）。</div></div>
        <div class="qa"><div class="qs"><b>2.</b> 点 C 是线段 AB 的中点，AB＝18 cm，则 AC＝（　　）<br>A. 6 cm　B. 9 cm　C. 18 cm　D. 36 cm</div>
          <button class="reveal">点这里看答案</button>
          <div class="ans">B。中点把线段分成相等的两段：AC＝½AB＝9 cm。</div></div>
        <div class="qa"><div class="qs"><b>3.</b> 点 C、D 把线段 AB 分成三段，AC＝3 cm，CD＝4 cm，DB＝5 cm，则 AB＝______ cm。</div>
          <button class="reveal">点这里看答案</button>
          <div class="ans">12。AB＝AC＋CD＋DB＝3＋4＋5＝12（cm）。</div></div>
        <div class="qa"><div class="qs"><b>4.</b> 点 C 在 AB 上，M、N 分别是 AC、CB 的中点，AB＝14 cm，求 MN。</div>
          <button class="reveal">点这里看答案</button>
          <div class="ans">MN＝½AB＝7 cm。MC＋CN＝½AC＋½CB＝½（AC＋CB）＝½AB。</div></div>
      </div>
    </div>
    <div class="side">
      ''' + card('做题顺序', '三步走', law([
        ('1', '先画图，把已知标在图上。'),
        ('2', '再写等式：和、差还是中点。'),
        ('3', '最后代数字，带单位。')])) + '''
      ''' + card('被问到的“为什么”', '说理要完整', law([
        ('·', '为什么 MN＝½AB？因为 MC＝½AC、CN＝½CB，相加提取 ½。'),
        ('·', '为什么中点唯一？若有两个点都平分 AB，它们到 A 的距离都是 ½AB，只能重合。')])) + '''
      ''' + card('动笔提示', '画图要规范', warn([
        ('·', '按比例画图，别把 2 cm 画得比 6 cm 长。'),
        ('·', '中点用小短线标出两段相等。'),
        ('·', '结果后面写单位。')])) + '''
    </div>
  </div>''')

P5 = page(5, bar('课堂小测', '四道题，25 分一题，点选项即时判分',
                 ['6.4 节 · <b>小测</b>', '错题当场回看']) + quiz_page(
    [('线段的和差', '6.4'), ('线段的中点', '6.4'), ('两个中点', '6.4'), ('和差计算', '6.4')],
    ['先独立作答，<b>再</b>看解析；错题回到第 2 页切换位置再看一遍。',
     '本课最容易错的是<b>中点只写一半</b>。',
     '点“上一题/下一题”切换，答题卡上的圆点会显示对错。'],
    ['和差算错：回看第 4 页对比表的第一行。',
     '中点错：回看第 3 页例 2 的推导。',
     '位置判断错：回看第 4 页“三种位置”。']))

JS = r"""
    /* ================= 6.4 线段的和差 ================= */
    var QUIZ = [
      { kp: '6.4 线段中点', stem: '点 C 是线段 AB 的中点，AB＝18 cm，则 AC 的长是（　）', opts: ['6 cm', '9 cm', '18 cm', '36 cm'], ans: 1, exp: '中点把线段分成相等的两段：AC＝CB＝½AB＝9 cm。' },
      { kp: '6.4 线段和差', stem: '点 C 在 AB 上，AB＝12 cm，AC＝5 cm，则 CB 的长是（　）', opts: ['5 cm', '7 cm', '12 cm', '17 cm'], ans: 1, exp: 'C 在 AB 上，AC＋CB＝AB，所以 CB＝12－5＝7 cm。' },
      { kp: '6.4 两个中点', stem: 'M、N 分别是 AC、CB 的中点，AB＝14 cm，则 MN 的长是（　）', opts: ['3.5 cm', '7 cm', '14 cm', '28 cm'], ans: 1, exp: 'MN＝MC＋CN＝½AC＋½CB＝½（AC＋CB）＝½AB＝7 cm。' },
      { kp: '6.4 逆向求值', stem: '点 P 是 AB 的中点，AP＝7.5 cm，则 AB 的长是（　）', opts: ['3.75 cm', '7.5 cm', '15 cm', '30 cm'], ans: 2, exp: 'P 是中点，AB＝2AP＝2×7.5＝15 cm。' }
    ];
    var POS = [2, 4, 6, 5];
    function drawFig(){
      var svg = $('#fig-svg'); if (!svg) return;
      var v = view(svg, 1200), W = v.W, H = v.H;
      var x0 = 150, unit = 90, AB = 10, y = Math.round(H * 0.28);
      var ac = POS[ST.k], mid = ST.k === 3;
      var xc = x0 + ac * unit, xb = x0 + AB * unit;
      /* AB */
      seg(svg, x0, y, xb, y, { color: INK, w: 4 });
      dotP(svg, x0, y, 'A', -6, 34, RED); dotP(svg, xb, y, 'B', 16, 34, RED);
      /* AC 与 CB 着色 */
      seg(svg, x0, y, xc, y, { color: RED, w: 6 });
      seg(svg, xc, y, xb, y, { color: JADE, w: 6 });
      dotP(svg, xc, y, 'C', -6, -22, BRZ);
      svg.appendChild(txt((x0 + xc) / 2, y - 26, 'AC＝' + ac + ' cm', { size: 19, fill: RED, num: false }));
      svg.appendChild(txt((xc + xb) / 2, y - 26, 'CB＝' + (AB - ac) + ' cm', { size: 19, fill: JADE, num: false }));
      svg.appendChild(txt((x0 + xb) / 2, y + 62, 'AB＝10 cm', { size: 21, fill: INK2, num: false }));
      /* 中点标记 */
      if (mid) {
        seg(svg, xc - 8, y - 8, xc + 8, y + 8, { color: BRZ, w: 2 });
        svg.appendChild(txt(xc, y + 96, 'C 是中点', { size: 18, fill: BRZ, num: false }));
      }
      /* 公式区 */
      var fy = Math.round(H * 0.56);
      svg.appendChild(rect(70, fy, W - 140, 92, { rx: 10, fill: 'rgba(169,121,63,.06)', stroke: 'rgba(169,121,63,.24)', w: 1 }));
      svg.appendChild(txt(96, fy + 36, mid ? 'C 是 AB 的中点：AC＝CB＝½AB＝5 cm，AB＝2AC＝10 cm。'
        : 'AC＋CB＝AB：' + ac + '＋' + (AB - ac) + '＝10（cm）；CB＝AB－AC＝' + (AB - ac) + ' cm。', { size: 20, fill: INK2, anchor: 'start', num: false }));
      svg.appendChild(txt(96, fy + 70, mid ? '反过来：已知 AC＝5 cm，则 AB＝2AC＝10 cm。'
        : '反过来：已知 AB 与 AC，就能求出 CB；三条线段共线且有公共端点，才能这样写。', { size: 18, fill: INK3, anchor: 'start', num: false }));
      /* 两中点提示 */
      var ny = fy + 128;
      svg.appendChild(rect(70, ny, W - 140, 76, { rx: 10, fill: 'rgba(62,107,91,.05)', stroke: 'rgba(62,107,91,.24)', w: 1 }));
      svg.appendChild(txt(96, ny + 34, '拓展：取 AC、CB 的中点 M、N，则 MN＝½AC＋½CB＝½AB＝5 cm——与 C 的位置无关。', { size: 19, fill: JADE, anchor: 'start', num: false }));
      var sub = $('#fig-sub'); if (sub) sub.textContent = 'AB＝10 cm，AC＝' + ac + ' cm' + (mid ? '（C 为中点）' : '');
      var ft = $('#fig-foot'); if (ft) ft.textContent = 'AC＋CB＝AB；C 为中点时 AC＝CB＝½AB。';
    }
    function initChips(){
      buildChips('#fig-chips', ['AC＝2', 'AC＝4', 'AC＝6', 'C 是中点'], ST.k, function(k){ ST.k = k; drawFig(); barAll(); });
    }
"""

LESSON = {'no': '4', 'title': '线段的和差', 'short': '线段和差',
          'tabs': TABS, 'pages': [P0, P1, P2, P3, P4, P5], 'js': JS}
