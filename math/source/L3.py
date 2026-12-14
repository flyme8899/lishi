# -*- coding: utf-8 -*-
from common import *

TABS = ['导入', '探究', '例题', '归纳', '练习', '小测']

P0 = page(0, cover('3', '线段的<em>长短比较</em>',
    '两支铅笔哪一支更长？光靠眼睛看不一定准——数学里比较长短，有两条可靠的路：量一量，或者叠一叠。',
    '本课学会用刻度尺度量、用圆规叠合比较线段的长短，并会用尺规作一条线段等于已知线段。',
    [('2', '种比较方法<br>度量法 · 叠合法'), ('3', '种比较结果<br>大于 · 等于 · 小于'), ('4', '题小测<br>25 分一题，即时判分')],
    [(1, '开始：比一比'), (4, '练习：四道题'), (5, '小测：当堂检测')],
    '把两支铅笔的一端对齐，看另一端谁伸得更远——这就是“叠合”的想法。',
    ['度量法', '叠合法', '尺规作图']), on=True)

P1 = page(1, bar('两种比较方法', '度量看刻度，叠合看落点',
                 ['6.3 节 · <b>比较</b>', '切换两种方法']) + '''
  <div class="stage-grid">
    <div class="card">
      <div class="card-head"><h3>AB 与 CD，谁更长？</h3><span class="sub" id="fig-sub">AB＝8 cm，CD＝4.5 cm</span></div>
      <svg id="fig-svg" aria-label="线段的长短比较"></svg>
      <div class="num-chips" id="fig-chips"></div>
      <div class="stage-foot" id="fig-foot">量出长度，或把一条线段叠到另一条上，看另一端落在哪里。</div>
    </div>
    <div class="side">
      ''' + card('两种比较方法', '量一量，或叠一叠', law([
        ('·', '<em>度量法</em>：用刻度尺量出长度，再比较数的大小。'),
        ('·', '<em>叠合法</em>：用圆规把一条线段“搬”到另一条上，一端重合，看另一端。'),
        ('·', '结果有三种：AB＞CD、AB＝CD、AB＜CD。')]),
        '只用无刻度直尺和圆规作图，叫尺规作图；作图要保留痕迹。') + '''
      ''' + card('叠合三看', '顺序不能乱', law([
        ('1', '一看：一端是否<em>重合</em>。'),
        ('2', '二看：两条线段是否在<em>同一条射线</em>上、方向一致。'),
        ('3', '三看：另一端落在<em>内部、重合还是外部</em>。')])) + '''
      ''' + card('圆规“搬”线段三步', '尺规作图的基本动作', law([
        ('1', '圆规两脚分别对准线段的两端，张开。'),
        ('2', '保持张角不变，把一只脚放在目标端点。'),
        ('3', '另一只脚在射线上截取，得到的线段与原线段相等。')])) + '''
    </div>
  </div>''')

P2 = page(2, bar('例题精讲', '先量后比，再动手作图',
                 ['6.3 节 · <b>例题</b>', '先做后看']) + '''
  <div class="p7-grid">
    <div class="card">
      <div class="card-head"><h3>例 1　比较两条线段</h3><span class="sub">教材 6.3 例</span></div>
      <div class="law">
        <div class="law-item"><b>题</b><span>已知线段 AB＝8 cm，CD＝4.5 cm，比较 AB 与 CD 的长短。</span></div>
        <div class="law-item"><b>1</b><span><em>度量法</em>：8＞4.5，所以 AB＞CD。</span></div>
        <div class="law-item"><b>2</b><span><em>叠合法</em>：把 CD 移到 AB 上，C 与 A 重合，D 落在 AB 内部，所以 CD＜AB。</span></div>
        <div class="law-item"><b>答</b><span>AB＞CD（或 CD＜AB）。</span></div>
      </div>
      <div class="note-band">两种方法结论必须一致；若不一致，先检查刻度尺的 0 刻度是否对准了端点。</div>
      <div class="card-head" style="padding-top:8px;"><h3>例 2　尺规作图</h3><span class="sub">作一条线段等于已知线段 a</span></div>
      <div class="law">
        <div class="law-item"><b>1</b><span>作射线 AM（端点 A，方向 M）。</span></div>
        <div class="law-item"><b>2</b><span>用圆规量出已知线段 a 的长度（两脚对准 a 的两端）。</span></div>
        <div class="law-item"><b>3</b><span>以 A 为圆心、a 的长为半径画弧，交射线 AM 于点 B。</span></div>
        <div class="law-item"><b>4</b><span>线段 AB 就是所求作的线段，AB＝a。</span></div>
      </div>
      <div class="card-head" style="padding-top:8px;"><h3>例 3　比一比再算一算</h3><span class="sub">先估后量</span></div>
      <div class="law">
        <div class="law-item"><b>题</b><span>已知 AB＝6 cm，点 C 在 AB 上，AC＝2.5 cm，比较 AC 与 CB 的长短。</span></div>
        <div class="law-item"><b>解</b><span>CB＝AB－AC＝6－2.5＝3.5（cm），所以 AC＜CB。</span></div>
      </div>
    </div>
    <div class="side">
      ''' + card('关键一句话', '比较的总思路', law([
        ('·', '能量就量：<em>长度是数</em>，数好比较。'),
        ('·', '不能量就叠：<em>端点对齐</em>，看落点。')]),
        '叠合时两条线段必须在同一条射线上，否则比较没有意义。') + '''
      ''' + card('易错提醒', '三个常见错', warn([
        ('·', '<b>0 刻度没对准端点</b>：读出来的数偏大或偏小。'),
        ('·', '<b>视线斜着读</b>：读数会偏。'),
        ('·', '<b>叠合时方向不一致</b>：一条向左、一条向右，结论就错了。')])) + '''
      ''' + card('尺规作图要求', '中考也考', law([
        ('·', '只准用无刻度直尺和圆规。'),
        ('·', '作图痕迹要保留：弧线、交点不能擦掉。'),
        ('·', '最后要写“线段 AB 就是所求作的线段”。')])) + '''
      ''' + card('板书要点', '一块黑板写清楚', warn([
        ('·', '度量法：量→比数。'),
        ('·', '叠合法：移→看落点。'),
        ('·', '作图：射线→截取→写结论。')])) + '''
    </div>
  </div>''')

P3 = page(3, bar('归纳整理', '两种方法一张表，三种结果记心间',
                 ['6.3 节 · <b>归纳</b>', '对照检查']) + '''
  <div class="p7-grid">
    <div class="card">
      <div class="card-head"><h3>度量法与叠合法</h3><span class="sub">各有各的用处</span></div>
      <table class="cmp">
        <tr><th>比较项</th><th>度量法</th><th>叠合法</th></tr>
        <tr><td>工具</td><td>刻度尺</td><td>圆规（或无刻度直尺）</td></tr>
        <tr><td>做法</td><td>量出长度，比数的大小</td><td>一端重合，看另一端落点</td></tr>
        <tr><td>优点</td><td>能读出具体长度</td><td>不用读数，直接看长短</td></tr>
        <tr><td>注意</td><td>0 刻度对准端点，视线正对</td><td>同一条射线、方向一致</td></tr>
      </table>
      <div class="card-head" style="padding-top:8px;"><h3>三种结果</h3><span class="sub">只有这三种</span></div>
      <div class="law">
        <div class="law-item"><b>1</b><span>D 落在 AB 内部 → CD＜AB。</span></div>
        <div class="law-item"><b>2</b><span>D 与 B 重合 → CD＝AB。</span></div>
        <div class="law-item"><b>3</b><span>D 落在 AB 外部 → CD＞AB。</span></div>
      </div>
      <div class="note-band">比较的结果是一个“关系”，不是长度；要写 AB＞CD，不能只写“AB 长”。</div>
      <div class="mind" style="margin-top:12px;">
        <div class="row"><div class="lb">比较</div><div class="boxes">
          <div class="bx">度量法<b>量出长度</b></div><span class="ar">→</span>
          <div class="bx">比数<b>8＞4.5</b></div><span class="ar">→</span>
          <div class="bx">结论<b>AB＞CD</b></div></div></div>
        <div class="row"><div class="lb">叠合</div><div class="boxes">
          <div class="bx">一端重合<b>C 与 A</b></div><span class="ar">→</span>
          <div class="bx">看落点<b>D 在内部</b></div><span class="ar">→</span>
          <div class="bx">结论<b>CD＜AB</b></div></div></div>
      </div>
    </div>
    <div class="side">
      ''' + card('口诀', '背下来不混', law([
        ('·', '量一量，比一比；叠一叠，看落点。'),
        ('·', '内部小，重合等，外部大。')])) + '''
      ''' + card('三个易错点', '当堂对照', warn([
        ('·', '0 刻度没对准线段端点。'),
        ('·', '叠合时两条线段不在同一条射线上。'),
        ('·', '作图后擦掉了弧线，丢了作图痕迹。')])) + '''
      ''' + card('两种常见问法', '考试就考这些', law([
        ('1', '给两条线段，比较长短并说明方法。'),
        ('2', '尺规作图：作线段等于已知线段（和、差）。')])) + '''
    </div>
  </div>''')

P4 = page(4, bar('当堂练习', '四道题，先做后对',
                 ['6.3 节 · <b>练习</b>', '点按钮看答案']) + '''
  <div class="p7-grid">
    <div class="card">
      <div class="card-head"><h3>练一练</h3><span class="sub">先在本子上写，再点开答案</span></div>
      <div style="padding:2px;">
        <div class="qa"><div class="qs"><b>1.</b> 已知 AB＝7 cm，CD＝7 cm，则 AB 与 CD 的关系是（　　）<br>A. AB＞CD　B. AB＝CD　C. AB＜CD　D. 无法确定</div>
          <button class="reveal">点这里看答案</button>
          <div class="ans">B。长度相等，两条线段就相等。</div></div>
        <div class="qa"><div class="qs"><b>2.</b> 用刻度尺量线段时，应该把刻度尺的 ______ 刻度对准线段的一个端点。</div>
          <button class="reveal">点这里看答案</button>
          <div class="ans">0 刻度。若把尺的边缘当 0，读数就会偏大。</div></div>
        <div class="qa"><div class="qs"><b>3.</b> 把 CD 叠到 AB 上，C 与 A 重合，D 落在 AB 内部，则（　　）<br>A. CD＞AB　B. CD＝AB　C. CD＜AB　D. 无法比较</div>
          <button class="reveal">点这里看答案</button>
          <div class="ans">C。另一端落在内部，说明 CD 比 AB 短。</div></div>
        <div class="qa"><div class="qs"><b>4.</b> 已知 AB＝9 cm，点 C 在 AB 上，AC＝4 cm，求 CB 的长，并比较 AC 与 CB。</div>
          <button class="reveal">点这里看答案</button>
          <div class="ans">CB＝9－4＝5（cm），AC＝4＜5＝CB，所以 AC＜CB。</div></div>
      </div>
    </div>
    <div class="side">
      ''' + card('做题顺序', '三步走', law([
        ('1', '先看给的是长度还是图形。'),
        ('2', '有长度就直接比数。'),
        ('3', '没有长度就用叠合，看落点。')])) + '''
      ''' + card('被问到的“为什么”', '说理要完整', law([
        ('·', '为什么尺规作图不能量长度？因为直尺没有刻度，只能“搬”线段。'),
        ('·', '为什么要保留弧线？痕迹是作图的证据。')])) + '''
      ''' + card('动笔提示', '画图要规范', warn([
        ('·', '端点画实心点并标字母。'),
        ('·', '叠合时用虚线画出移动后的位置。'),
        ('·', '结论写成“AB＞CD”这样的式子。')])) + '''
    </div>
  </div>''')

P5 = page(5, bar('课堂小测', '四道题，25 分一题，点选项即时判分',
                 ['6.3 节 · <b>小测</b>', '错题当场回看']) + quiz_page(
    [('两种比较方法', '6.3'), ('叠合三看', '6.3'), ('尺规作图', '6.3'), ('线段长度计算', '6.3')],
    ['先独立作答，<b>再</b>看解析；错题回到第 2 页切换两种方法再看一遍。',
     '本课最容易错的是<b>0 刻度没对准</b>和<b>叠合方向不一致</b>。',
     '点“上一题/下一题”切换，答题卡上的圆点会显示对错。'],
    ['比较方法混淆：回看第 4 页对比表。',
     '叠合判断错：回看第 2 页“内部小、重合等、外部大”。',
     '作图不规范：回看第 3 页例 2 的三步。']))

JS = r"""
    /* ================= 6.3 线段的长短比较 ================= */
    var QUIZ = [
      { kp: '6.3 比较方法', stem: '已知 AB＝7 cm，CD＝7 cm，则 AB 与 CD 的关系是（　）', opts: ['AB＞CD', 'AB＝CD', 'AB＜CD', '无法确定'], ans: 1, exp: '两条线段的长度相等，就说这两条线段相等，即 AB＝CD。' },
      { kp: '6.3 叠合', stem: '把 CD 叠到 AB 上，C 与 A 重合，D 落在 AB 内部，则（　）', opts: ['CD＞AB', 'CD＝AB', 'CD＜AB', '无法比较'], ans: 2, exp: '一端重合后，另一端落在内部说明 CD 比 AB 短，即 CD＜AB。' },
      { kp: '6.3 读数', stem: '用刻度尺量线段长度时，正确的是（　）', opts: ['把尺的边缘当 0 刻度', '把 0 刻度对准线段的一个端点', '斜着视线读数', '从 1 cm 处开始量'], ans: 1, exp: '0 刻度要对准线段的一个端点，视线正对刻度读数，否则结果会偏大或偏小。' },
      { kp: '6.3 尺规作图', stem: '作一条线段等于已知线段 a，第一步是（　）', opts: ['作射线 AM', '画一个圆', '量出 a 的长度', '画一条直线'], ans: 0, exp: '尺规作图先作射线 AM，再用圆规在射线上截取长度 a，得到 AB＝a。' }
    ];
    var MODES = ['度量法', '叠合法'];
    var AB = 8, CD = 4.5;
    function drawFig(){
      var svg = $('#fig-svg'); if (!svg) return;
      var v = view(svg, 1200), W = v.W, H = v.H;
      var x0 = 190, unit = 118, yAB = Math.round(H * 0.26), yCD = Math.round(H * 0.42), yR = Math.round(H * 0.66);
      var overlay = ST.k === 1;
      /* AB */
      seg(svg, x0, yAB, x0 + AB * unit, yAB, { color: RED, w: 4 });
      if (!overlay) dotP(svg, x0, yAB, 'A', -4, 34, RED); dotP(svg, x0 + AB * unit, yAB, 'B', 14, 34, RED);
      svg.appendChild(txt((x0 + x0 + AB * unit) / 2, yAB - 22, 'AB＝8 cm', { size: 21, fill: RED, num: false }));
      /* CD */
      var cy = overlay ? yAB : yCD, cx = x0;
      seg(svg, cx, cy, cx + CD * unit, cy, { color: JADE, w: 4, dash: overlay ? '10 6' : '' });
      dotP(svg, cx, cy, overlay ? 'C（A）' : 'C', -30, 34, JADE);
      dotP(svg, cx + CD * unit, cy, 'D', 6, 34, JADE);
      svg.appendChild(txt(cx + CD * unit / 2, cy + (overlay ? -20 : 40), 'CD＝4.5 cm', { size: 20, fill: JADE, num: false }));
      /* 刻度尺 */
      svg.appendChild(rect(x0 - 8, yR - 34, AB * unit + 16, 68, { rx: 6, fill: 'rgba(255,250,238,.9)', stroke: 'rgba(185,155,107,.55)', w: 1.2 }));
      for (var i = 0; i <= AB; i++) {
        var xx = x0 + i * unit;
        svg.appendChild(line(xx, yR - 34, xx, yR - (i % 1 === 0 ? 10 : 18), { stroke: '#B9A279', w: 1.2 }));
        svg.appendChild(txt(xx, yR + 26, String(i), { size: 16, fill: INK3, num: false }));
      }
      svg.appendChild(txt(x0 + AB * unit + 34, yR + 26, 'cm', { size: 16, fill: INK3, anchor: 'start', num: false }));
      /* 虚线读数 */
      if (!overlay) {
        svg.appendChild(line(x0, yCD, x0, yR - 34, { stroke: 'rgba(62,107,91,.5)', w: 1.2, dash: '4 4' }));
        var dx = x0 + CD * unit;
        svg.appendChild(line(dx, yCD, dx, yR - 34, { stroke: 'rgba(62,107,91,.5)', w: 1.2, dash: '4 4' }));
        svg.appendChild(txt(dx, yR + 52, '4.5', { size: 17, fill: JADE, num: false }));
      } else {
        var dx2 = x0 + CD * unit;
        svg.appendChild(line(dx2, yAB + 8, dx2, yR - 34, { stroke: 'rgba(62,107,91,.5)', w: 1.2, dash: '4 4' }));
        svg.appendChild(txt(dx2, yR + 52, '4.5', { size: 17, fill: JADE, num: false }));
        /* 剩下的 4.5 cm */
        var rx1 = dx2, rx2 = x0 + AB * unit, ry = yR + 86;
        svg.appendChild(line(rx1, ry, rx2, ry, { stroke: BRZ, w: 2 }));
        svg.appendChild(path('M' + (rx1 + 12) + ',' + (ry - 7) + ' L' + rx1 + ',' + ry + ' L' + (rx1 + 12) + ',' + (ry + 7), { stroke: BRZ, w: 2, fill: 'none' }));
        svg.appendChild(path('M' + (rx2 - 12) + ',' + (ry - 7) + ' L' + rx2 + ',' + ry + ' L' + (rx2 - 12) + ',' + (ry + 7), { stroke: BRZ, w: 2, fill: 'none' }));
        svg.appendChild(txt((rx1 + rx2) / 2, ry + 28, '剩下的 4.5 cm', { size: 18, fill: BRZ, num: false }));
      }
      /* 结论 */
      var by = H - 78;
      svg.appendChild(rect(70, by, W - 140, 62, { rx: 10, fill: 'rgba(168,64,45,.06)', stroke: 'rgba(168,64,45,.28)', w: 1 }));
      svg.appendChild(txt(96, by + 39, overlay ? '叠合法：C 与 A 重合，D 落在 AB 内部 → CD＜AB（4.5＜8）。'
        : '度量法：CD＝4.5 cm，AB＝8 cm，4.5＜8 → CD＜AB。', { size: 20, fill: RED, anchor: 'start', num: false }));
      var sub = $('#fig-sub'); if (sub) sub.textContent = '当前：' + MODES[ST.k] + '（AB＝8 cm，CD＝4.5 cm）';
      var ft = $('#fig-foot'); if (ft) ft.textContent = overlay ? '一端重合，另一端落在内部——CD 比 AB 短。' : '0 刻度对准端点，读出长度再比较。';
    }
    function initChips(){
      buildChips('#fig-chips', MODES, ST.k, function(k){ ST.k = k; drawFig(); barAll(); });
    }
"""

LESSON = {'no': '3', 'title': '线段的长短比较', 'short': '线段比较',
          'tabs': TABS, 'pages': [P0, P1, P2, P3, P4, P5], 'js': JS}
