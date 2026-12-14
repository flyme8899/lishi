# -*- coding: utf-8 -*-
from common import *

TABS = ['导入', '探究', '例题', '归纳', '练习', '小测']

P0 = page(0, cover('7', '角的和差与<em>角平分线</em>',
    '把一个角对折，折痕把这个角分成两个一样大的角——这条折痕，就是角的平分线。',
    '本课学会角的和与差的计算，认识角平分线，并用“一半”“两倍”解决角度计算问题。',
    [('2', '组关系<br>和差 · 平分'), ('3', '类计算<br>和差型 · 平分型 · 方程型'), ('4', '题小测<br>25 分一题，即时判分')],
    [(1, '开始：折一折'), (4, '练习：四道题'), (5, '小测：当堂检测')],
    '把一张纸上的角对折，使两边重合，折痕就是这个角的平分线。',
    ['角的和差', '角平分线', '一半与两倍']), on=True)

P1 = page(1, bar('角的和差与平分线', '一半的角，两倍的关系',
                 ['6.7 节 · <b>和差 · 平分</b>', '点按钮移动 OC']) + '''
  <div class="stage-grid">
    <div class="card">
      <div class="card-head"><h3>OC 在∠AOB 的内部</h3><span class="sub" id="fig-sub">∠AOB＝120°</span></div>
      <svg id="fig-svg" aria-label="角的和差与角平分线"></svg>
      <div class="num-chips" id="fig-chips"></div>
      <div class="stage-foot" id="fig-foot">∠AOC＋∠BOC＝∠AOB；当∠AOC＝∠BOC 时，OC 就是∠AOB 的平分线。</div>
    </div>
    <div class="side">
      ''' + card('角的和与差', '和差仍是一个角', law([
        ('·', '若一个角的度数是另两个角度数的和，这个角就叫另两个角的<em>和</em>。'),
        ('·', '∠AOC＝∠AOB＋∠BOC；∠AOB＝∠AOC－∠BOC。'),
        ('·', '画一个角等于已知两角之和：先量、再算、后画。')]),
        '例：∠1＝60°，∠2＝45°，则∠1＋∠2＝105°。') + '''
      ''' + card('角平分线', '折痕就是它', law([
        ('·', '从一个角的顶点引出一条射线，把这个角分成两个相等的角，这条射线叫这个角的<em>平分线</em>。'),
        ('·', '∠AOC＝∠BOC＝<em>½∠AOB</em>，∠AOB＝2∠AOC＝2∠BOC。')]),
        '例：∠ABC＝90°，∠CBD＝30°，BP 平分∠ABD，则∠ABP＝½×120°＝60°。') + '''
      ''' + card('三类角度计算', '和差、平分、方程', law([
        ('1', '<em>和差型</em>：∠AOB＝120°，∠AOC＝30° → ∠BOC＝90°。'),
        ('2', '<em>平分型</em>：OC 平分∠AOB，∠AOC＝35° → ∠AOB＝70°。'),
        ('3', '<em>方程型</em>：设未知数，列方程求解。')])) + '''
    </div>
  </div>''')

P2 = page(2, bar('例题精讲', '看到“平分”，先写两等式',
                 ['6.7 节 · <b>例题</b>', '先做后看']) + '''
  <div class="p7-grid">
    <div class="card">
      <div class="card-head"><h3>例 1　平分型</h3><span class="sub">教材 6.7 例 1</span></div>
      <div class="law">
        <div class="law-item"><b>题</b><span>已知∠AOB＝120°，OC 平分∠AOB，求∠AOC 的度数。</span></div>
        <div class="law-item"><b>解</b><span>因为 OC 平分∠AOB，所以∠AOC＝½∠AOB。</span></div>
        <div class="law-item"><b></b><span>∠AOC＝½×120°＝<em>60°</em>。同理∠BOC＝60°。</span></div>
      </div>
      <div class="note-band">“平分”两个字一出现，先写“∠AOC＝∠BOC＝½∠AOB”，再代数字。</div>
      <div class="card-head" style="padding-top:8px;"><h3>例 2　和差＋平分</h3><span class="sub">教材 6.7 例 2</span></div>
      <div class="law">
        <div class="law-item"><b>题</b><span>已知∠ABC＝90°，∠CBD＝30°，BP 平分∠ABD，求∠ABP。</span></div>
        <div class="law-item"><b>1</b><span>先求和：∠ABD＝∠ABC＋∠CBD＝90°＋30°＝120°。</span></div>
        <div class="law-item"><b>2</b><span>再平分：∠ABP＝½∠ABD＝½×120°＝<em>60°</em>。</span></div>
      </div>
      <div class="card-head" style="padding-top:8px;"><h3>例 3　方程型</h3><span class="sub">设未知数更清楚</span></div>
      <div class="law">
        <div class="law-item"><b>题</b><span>∠AOB＝140°，OC 在内部，∠AOC 比∠BOC 大 20°，求∠BOC。</span></div>
        <div class="law-item"><b>解</b><span>设∠BOC＝x°，则∠AOC＝(x＋20)°，x＋(x＋20)＝140，解得 <em>x＝60</em>。</span></div>
      </div>
    </div>
    <div class="side">
      ''' + card('关键一句话', '和差与平分', law([
        ('·', '和差：两个角拼成一个大角。'),
        ('·', '平分：一个大角分成两个相等的角。')]),
        '所有角度计算，都从这两句话出发。') + '''
      ''' + card('易错提醒', '三个常见错', warn([
        ('·', '<b>平分写成一半却算成两倍</b>：∠AOC＝½∠AOB。'),
        ('·', '<b>和差位置搞错</b>：OC 在外部时应为差。'),
        ('·', '<b>设元后忘记单位</b>：度符号不能丢。')])) + '''
      ''' + card('三类题的识别', '看关键词', law([
        ('1', '看到“平分”→ 两等式。'),
        ('2', '看到“和、差、比…大”→ 加减或方程。'),
        ('3', '看到“折叠”→ 折痕是平分线。')])) + '''
      ''' + card('板书要点', '一块黑板写清楚', warn([
        ('·', '∠AOC＋∠BOC＝∠AOB。'),
        ('·', '∠AOC＝∠BOC＝½∠AOB。'),
        ('·', '∠AOB＝2∠AOC。')])) + '''
    </div>
  </div>''')

P3 = page(3, bar('归纳整理', '两组式子、三类题型',
                 ['6.7 节 · <b>归纳</b>', '对照检查']) + '''
  <div class="p7-grid">
    <div class="card">
      <div class="card-head"><h3>和差与平分的式子</h3><span class="sub">背下来，直接用</span></div>
      <table class="cmp">
        <tr><th>关系</th><th>式子</th><th>用法</th></tr>
        <tr><td>和</td><td>∠AOC＋∠BOC＝∠AOB</td><td>两角拼成大角</td></tr>
        <tr><td>差</td><td>∠BOC＝∠AOB－∠AOC</td><td>大角减去一部分</td></tr>
        <tr><td>平分</td><td>∠AOC＝∠BOC＝½∠AOB</td><td>已知大角求一半</td></tr>
        <tr><td>反向</td><td>∠AOB＝2∠AOC</td><td>已知一半求大角</td></tr>
      </table>
      <div class="card-head" style="padding-top:8px;"><h3>三类计算</h3><span class="sub">对号入座</span></div>
      <div class="law">
        <div class="law-item"><b>1</b><span>和差型：∠AOB＝120°，∠AOC＝30° → ∠BOC＝90°。</span></div>
        <div class="law-item"><b>2</b><span>平分型：OC 平分，∠AOC＝35° → ∠AOB＝70°。</span></div>
        <div class="law-item"><b>3</b><span>方程型：∠ABC＝90°，∠CBD＝30°，BP 平分∠ABD → ∠ABP＝60°。</span></div>
      </div>
      <div class="note-band">角的和差与线段的和差是“同一套思路”：拼起来是加，去掉一段是减，平分就是一半。</div>
      <div class="mind" style="margin-top:12px;">
        <div class="row"><div class="lb">关系</div><div class="boxes">
          <div class="bx">两个角<b>和差</b></div><span class="ar">→</span>
          <div class="bx">相等<b>平分线</b></div><span class="ar">→</span>
          <div class="bx">一半／两倍<b>计算</b></div></div></div>
      </div>
    </div>
    <div class="side">
      ''' + card('口诀', '背下来不混', law([
        ('·', '和是拼起来，差是去掉一块。'),
        ('·', '平分一半，一半两倍。')])) + '''
      ''' + card('三个易错点', '当堂对照', warn([
        ('·', '把平分当成两倍。'),
        ('·', 'OC 在外部时仍用加法。'),
        ('·', '方程解完不检验角度和。')])) + '''
      ''' + card('两种常见问法', '考试就考这些', law([
        ('1', '给大角和一部分，求另一部分。'),
        ('2', '给平分线和差，求未知角。')])) + '''
    </div>
  </div>''')

P4 = page(4, bar('当堂练习', '四道题，先做后对',
                 ['6.7 节 · <b>练习</b>', '点按钮看答案']) + '''
  <div class="p7-grid">
    <div class="card">
      <div class="card-head"><h3>练一练</h3><span class="sub">先在本子上写，再点开答案</span></div>
      <div style="padding:2px;">
        <div class="qa"><div class="qs"><b>1.</b> 已知∠AOB＝100°，OC 平分∠AOB，则∠AOC＝（　　）<br>A. 25°　B. 50°　C. 100°　D. 200°</div>
          <button class="reveal">点这里看答案</button>
          <div class="ans">B。∠AOC＝½∠AOB＝½×100°＝50°。</div></div>
        <div class="qa"><div class="qs"><b>2.</b> 已知∠AOC＝40°，∠BOC＝35°，OC 在∠AOB 内部，则∠AOB＝______。</div>
          <button class="reveal">点这里看答案</button>
          <div class="ans">75°。∠AOB＝∠AOC＋∠BOC＝40°＋35°＝75°。</div></div>
        <div class="qa"><div class="qs"><b>3.</b> ∠AOB＝150°，OC 在内部，∠AOC＝2∠BOC，则∠BOC＝______。</div>
          <button class="reveal">点这里看答案</button>
          <div class="ans">50°。设∠BOC＝x，则 2x＋x＝150，x＝50。</div></div>
        <div class="qa"><div class="qs"><b>4.</b> 把一张纸上的 80° 角对折，使两边重合，折痕分成的每个角是多少度？</div>
          <button class="reveal">点这里看答案</button>
          <div class="ans">40°。折痕是角平分线，每个角是 ½×80°＝40°。</div></div>
      </div>
    </div>
    <div class="side">
      ''' + card('做题顺序', '三步走', law([
        ('1', '先标出角的位置关系（内部还是外部）。'),
        ('2', '再写和差或平分的式子。'),
        ('3', '最后代数字，写单位。')])) + '''
      ''' + card('被问到的“为什么”', '说理要完整', law([
        ('·', '为什么折痕是平分线？对折后两边重合，两个角相等。'),
        ('·', '为什么∠AOB＝2∠AOC？因为 OC 把∠AOB 平均分成两份。')])) + '''
      ''' + card('动笔提示', '画图要规范', warn([
        ('·', '角弧画在靠近顶点处，别画到边上。'),
        ('·', '平分线要标出两个相等的角弧。'),
        ('·', '设未知数要写清单位。')])) + '''
    </div>
  </div>''')

P5 = page(5, bar('课堂小测', '四道题，25 分一题，点选项即时判分',
                 ['6.7 节 · <b>小测</b>', '错题当场回看']) + quiz_page(
    [('角平分线', '6.7'), ('角的和', '6.7'), ('角的差', '6.7'), ('方程求角', '6.7')],
    ['先独立作答，<b>再</b>看解析；错题回到第 2 页移动 OC 再看一遍。',
     '本课最容易错的是<b>把平分当成两倍</b>。',
     '点“上一题/下一题”切换，答题卡上的圆点会显示对错。'],
    ['平分错：回看第 4 页对比表第三行。',
     '和差错：回看第 2 页例 2 的两步。',
     '方程错：回看第 3 页例 3。']))

JS = r"""
    /* ================= 6.7 角的和差与角平分线 ================= */
    var QUIZ = [
      { kp: '6.7 角平分线', stem: '∠AOB＝120°，OC 平分∠AOB，则∠AOC 的度数是（　）', opts: ['30°', '60°', '90°', '120°'], ans: 1, exp: '角平分线把角分成相等的两个角：∠AOC＝∠BOC＝½×120°＝60°。' },
      { kp: '6.7 角的和', stem: '∠AOC＝40°，∠BOC＝35°，OC 在∠AOB 内部，则∠AOB 的度数是（　）', opts: ['5°', '40°', '75°', '105°'], ans: 2, exp: 'OC 在内部时∠AOB＝∠AOC＋∠BOC＝40°＋35°＝75°。' },
      { kp: '6.7 角平分线', stem: '∠AOB＝100°，OC 平分∠AOB，则∠BOC 的度数是（　）', opts: ['25°', '50°', '100°', '200°'], ans: 1, exp: 'OC 平分∠AOB，所以∠AOC＝∠BOC＝½×100°＝50°。' },
      { kp: '6.7 方程求角', stem: '∠AOB＝150°，∠AOC＝2∠BOC，则∠BOC 的度数是（　）', opts: ['30°', '50°', '75°', '100°'], ans: 1, exp: '设∠BOC＝x°，则 2x＋x＝150，解得 x＝50，所以∠BOC＝50°。' }
    ];
    var AOB = 120, ACS = [30, 45, 60, 90];
    function drawFig(){
      var svg = $('#fig-svg'); if (!svg) return;
      var v = view(svg, 1200), W = v.W, H = v.H;
      var cx = Math.round(W * 0.26), cy = Math.round(H * 0.76), R = Math.round(Math.min(H * 0.60, W * 0.33));
      var a = ACS[ST.k], bis = a === 60;
      var pb = pt(cx, cy, R, AOB), pc = pt(cx, cy, R, a);
      /* 角的两边与 OC */
      seg(svg, cx, cy, cx + R, cy, { color: INK, w: 3.4 });
      seg(svg, cx, cy, pb.x, pb.y, { color: INK, w: 3.4 });
      seg(svg, cx, cy, pc.x, pc.y, { color: bis ? RED : BRZ, w: 3.6, dash: bis ? '' : '10 6' });
      dotP(svg, cx, cy, 'O', -12, 34, INK);
      svg.appendChild(txt(cx + R - 24, cy + 34, 'A', { size: 22, fill: INK, weight: 600 }));
      svg.appendChild(txt(pb.x - 34, pb.y - 6, 'B', { size: 22, fill: INK, weight: 600 }));
      svg.appendChild(txt(pc.x + 18, pc.y - 10, 'C', { size: 22, fill: bis ? RED : BRZ, weight: 600 }));
      /* 两段弧 */
      var r1 = bis ? 120 : 120, r2 = bis ? 120 : 170;
      svg.appendChild(path(arcD(cx, cy, r1, 0, a), { stroke: bis ? RED : BRZ, w: 2, fill: 'none' }));
      svg.appendChild(path(arcD(cx, cy, r2, a, AOB), { stroke: bis ? RED : JADE, w: 2, fill: 'none' }));
      var m1 = pt(cx, cy, r1 + 34, a / 2), m2 = pt(cx, cy, r2 + 34, (a + AOB) / 2);
      svg.appendChild(txt(m1.x + 18, m1.y + 6, bis ? '60°' : a + '°', { size: 19, fill: bis ? RED : BRZ, num: false }));
      svg.appendChild(txt(m2.x + 22, m2.y + 6, bis ? '60°' : (AOB - a) + '°', { size: 19, fill: bis ? RED : JADE, num: false }));
      /* 平分提示 */
      if (bis) {
        svg.appendChild(txt(m1.x + 60, m1.y - 34, 'OC 平分∠AOB', { size: 19, fill: RED, num: false }));
      }
      /* 结论卡 */
      var bx = Math.round(W * 0.60), by = Math.round(H * 0.16);
      svg.appendChild(rect(bx, by, W - bx - 50, 250, { rx: 12, fill: 'rgba(255,250,238,.92)', stroke: 'rgba(168,64,45,.28)', w: 1.2 }));
      svg.appendChild(txt(bx + 26, by + 46, '∠AOB＝120°', { size: 24, fill: INK2, anchor: 'start', num: false }));
      svg.appendChild(txt(bx + 26, by + 92, '∠AOC＝' + a + '°，∠BOC＝' + (AOB - a) + '°', { size: 22, fill: INK2, anchor: 'start', num: false }));
      svg.appendChild(txt(bx + 26, by + 142, a + '°＋' + (AOB - a) + '°＝120°', { size: 26, fill: BRZ, anchor: 'start', num: false, weight: 700 }));
      svg.appendChild(txt(bx + 26, by + 190, bis ? 'OC 是∠AOB 的平分线：60°＝60°＝½×120°' : '∠AOC＋∠BOC＝∠AOB', { size: 19, fill: bis ? RED : INK3, anchor: 'start', num: false }));
      svg.appendChild(txt(bx + 26, by + 228, bis ? '∠AOB＝2∠AOC＝2∠BOC' : 'OC 不在中点，两角不相等', { size: 17, fill: INK3, anchor: 'start', num: false }));
      var sub = $('#fig-sub'); if (sub) sub.textContent = '∠AOB＝120°，∠AOC＝' + a + '°' + (bis ? '（平分）' : '');
      var ft = $('#fig-foot'); if (ft) ft.textContent = bis ? 'OC 平分∠AOB：∠AOC＝∠BOC＝½∠AOB＝60°。' : '∠AOC＋∠BOC＝∠AOB＝120°。';
    }
    function initChips(){
      buildChips('#fig-chips', ['∠AOC＝30°', '∠AOC＝45°', '∠AOC＝60°（平分）', '∠AOC＝90°'], ST.k, function(k){ ST.k = k; drawFig(); barAll(); });
    }
"""

LESSON = {'no': '7', 'title': '角的和差与角平分线', 'short': '角平分线',
          'tabs': TABS, 'pages': [P0, P1, P2, P3, P4, P5], 'js': JS}
