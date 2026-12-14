# -*- coding: utf-8 -*-
from common import *

TABS = ['导入', '探究', '例题', '归纳', '练习', '小测']

P0 = page(0, cover('5', '角与角的<em>度量</em>',
    '钟面上时针与分针张开一个角，剪刀的两片刀刃也张开一个角。角有多大？要用“度、分、秒”来说清楚。',
    '本课认识角与它的三种表示法，学会用量角器量角，并熟练进行度、分、秒的换算。',
    [('3', '种表示法<br>三个字母 · 一个字母 · 数字'), ('1', '把量角器<br>中心对顶点，零线对一边'), ('4', '题小测<br>25 分一题，即时判分')],
    [(1, '开始：量一量'), (4, '练习：四道题'), (5, '小测：当堂检测')],
    '量角器的半圆上刻着 0 到 180 的刻度，一度就是周角的 1/360。',
    ['角的表示', '量角器', '度分秒']), on=True)

P1 = page(1, bar('角与角的度量', '两条射线，一个顶点；度分秒来度量',
                 ['6.5 节 · <b>角</b>', '点度数，看量角器']) + '''
  <div class="stage-grid">
    <div class="card">
      <div class="card-head"><h3>∠AOB 有多大</h3><span class="sub" id="fig-sub">量角器：中心对顶点，零线对一边</span></div>
      <svg id="fig-svg" aria-label="用量角器量角"></svg>
      <div class="num-chips" id="fig-chips"></div>
      <div class="stage-foot" id="fig-foot">1°＝60′，1′＝60″；度、分、秒是 60 进制。</div>
    </div>
    <div class="side">
      ''' + card('角的三种表示', '别把顶点字母用错', law([
        ('·', '三个大写字母：∠ABC 或 ∠CBA，<em>顶点字母写在中间</em>。'),
        ('·', '一个数字或希腊字母：∠1、∠α、∠β。'),
        ('·', '不引起混淆时，可用顶点字母：∠B；但顶点处有多个角时不能用。')])) + '''
      ''' + card('度、分、秒', '60 进制', law([
        ('·', '1°＝60′，1′＝60″；1′＝（1/60）°，1″＝（1/60）′。'),
        ('·', '例：48.32°＝48°19′12″；30°9′36″＝30.16°。'),
        ('·', '计算：180°－（45°17′＋52°57′）＝81°46′。')]),
        '相加满 60 要进 1，相减不够要借 1 当 60。') + '''
      ''' + card('量角三步', '量角器的用法', law([
        ('1', '中心对准角的<em>顶点</em>。'),
        ('2', '零刻度线对准角的<em>一边</em>。'),
        ('3', '看另一边落在哪条刻度上，读出度数。')])) + '''
    </div>
  </div>''')

P2 = page(2, bar('例题精讲', '换算三步走，加减要借位',
                 ['6.5 节 · <b>例题</b>', '先做后看']) + '''
  <div class="p7-grid">
    <div class="card">
      <div class="card-head"><h3>例 1　度化度分秒</h3><span class="sub">教材 6.5 例 1</span></div>
      <div class="law">
        <div class="law-item"><b>题</b><span>把 48.32° 用度、分、秒表示。</span></div>
        <div class="law-item"><b>1</b><span>整数部分 48° 先留下。</span></div>
        <div class="law-item"><b>2</b><span>0.32°×60＝19.2′，整数 19′ 留下。</span></div>
        <div class="law-item"><b>3</b><span>0.2′×60＝12″。所以 48.32°＝<em>48°19′12″</em>。</span></div>
      </div>
      <div class="note-band">大化小乘 60，小化大除 60；每一步只处理“剩下的小数部分”。</div>
      <div class="card-head" style="padding-top:8px;"><h3>例 2　度分秒化度</h3><span class="sub">教材 6.5 例 2</span></div>
      <div class="law">
        <div class="law-item"><b>题</b><span>把 30°9′36″ 用度表示。</span></div>
        <div class="law-item"><b>解</b><span>30＋9÷60＋36÷3600＝30＋0.15＋0.01＝<em>30.16°</em>。</span></div>
      </div>
      <div class="card-head" style="padding-top:8px;"><h3>例 3　度分秒的加减</h3><span class="sub">教材 6.5 例 3</span></div>
      <div class="law">
        <div class="law-item"><b>题</b><span>计算 180°－（45°17′＋52°57′）。</span></div>
        <div class="law-item"><b>1</b><span>先加：45°17′＋52°57′＝97°74′＝<em>98°14′</em>（74′＝1°14′）。</span></div>
        <div class="law-item"><b>2</b><span>再减：180°＝179°60′，179°60′－98°14′＝<em>81°46′</em>。</span></div>
      </div>
    </div>
    <div class="side">
      ''' + card('关键一句话', '换算的总口诀', law([
        ('·', '<em>大化小乘 60</em>：度→分、分→秒。'),
        ('·', '<em>小化大除 60</em>：秒→分、分→度。')]),
        '加减时满 60 进 1、不够借 1 当 60，不能按 100 进位。') + '''
      ''' + card('易错提醒', '三个常见错', warn([
        ('·', '<b>按十进制算</b>：0.32° 不是 32′，而是 19.2′。'),
        ('·', '<b>借位借 100</b>：应从度借 1 当 60′。'),
        ('·', '<b>角的表示写错</b>：顶点字母要在中间。')])) + '''
      ''' + card('量角器读数', '两个圈别读错', law([
        ('1', '先看零刻度对准的是哪一圈（内圈或外圈）。'),
        ('2', '沿着同一圈读到另一边。'),
        ('3', '锐角读小于 90° 的数，钝角读大于 90° 的数。')])) + '''
      ''' + card('板书要点', '一块黑板写清楚', warn([
        ('·', '1°＝60′＝3600″。'),
        ('·', '48.32°＝48°19′12″。'),
        ('·', '加减：满 60 进 1，借 1 当 60。')])) + '''
    </div>
  </div>''')

P3 = page(3, bar('归纳整理', '三种表示、一个量角器、一套 60 进制',
                 ['6.5 节 · <b>归纳</b>', '对照检查']) + '''
  <div class="p7-grid">
    <div class="card">
      <div class="card-head"><h3>角的表示与度量</h3><span class="sub">写对、量准、算清</span></div>
      <table class="cmp">
        <tr><th>项目</th><th>要点</th><th>注意</th></tr>
        <tr><td>表示（三字母）</td><td>∠AOB，顶点 O 在中间</td><td>顶点处有多个角时不能用单字母</td></tr>
        <tr><td>表示（单字母）</td><td>∠O、∠1、∠α</td><td>不能引起混淆</td></tr>
        <tr><td>量角</td><td>中心对顶点，零线对一边</td><td>看清内圈还是外圈</td></tr>
        <tr><td>换算</td><td>1°＝60′，1′＝60″</td><td>满 60 进 1，借 1 当 60</td></tr>
      </table>
      <div class="card-head" style="padding-top:8px;"><h3>度分秒互化三步</h3><span class="sub">照这个流程走</span></div>
      <div class="law">
        <div class="law-item"><b>1</b><span>度的小数部分 ×60 → 分（取整数）。</span></div>
        <div class="law-item"><b>2</b><span>分的小数部分 ×60 → 秒。</span></div>
        <div class="law-item"><b>3</b><span>反向：秒÷60＋分÷60＋度。</span></div>
      </div>
      <div class="note-band">1°＝60′＝3600″；度分秒的进率是 60，不是 100。</div>
      <div class="mind" style="margin-top:12px;">
        <div class="row"><div class="lb">换算</div><div class="boxes">
          <div class="bx">度<b>48°</b></div><span class="ar">×60→</span>
          <div class="bx">分<b>19′</b></div><span class="ar">×60→</span>
          <div class="bx">秒<b>12″</b></div></div></div>
      </div>
    </div>
    <div class="side">
      ''' + card('口诀', '背下来不混', law([
        ('·', '大化小乘 60，小化大除 60。'),
        ('·', '满 60 进 1，借 1 当 60。'),
        ('·', '量角：中心对顶点，零线对一边。')])) + '''
      ''' + card('三个易错点', '当堂对照', warn([
        ('·', '把 0.32° 当成 32′。'),
        ('·', '借位时从度借 1 却当 100′。'),
        ('·', '量角时内圈外圈读混。')])) + '''
      ''' + card('两种常见问法', '考试就考这些', law([
        ('1', '度化度分秒，或度分秒化度。'),
        ('2', '度分秒的加减计算。')])) + '''
    </div>
  </div>''')

P4 = page(4, bar('当堂练习', '四道题，先做后对',
                 ['6.5 节 · <b>练习</b>', '点按钮看答案']) + '''
  <div class="p7-grid">
    <div class="card">
      <div class="card-head"><h3>练一练</h3><span class="sub">先在本子上写，再点开答案</span></div>
      <div style="padding:2px;">
        <div class="qa"><div class="qs"><b>1.</b> 1°＝______′，1′＝______″，1°＝______″。</div>
          <button class="reveal">点这里看答案</button>
          <div class="ans">60′，60″，3600″。度分秒是 60 进制。</div></div>
        <div class="qa"><div class="qs"><b>2.</b> 把 36.24° 用度、分、秒表示，结果是（　　）<br>A. 36°24′　B. 36°14′24″　C. 36°2′4″　D. 36°14′4″</div>
          <button class="reveal">点这里看答案</button>
          <div class="ans">B。0.24°×60＝14.4′，0.4′×60＝24″，所以是 36°14′24″。</div></div>
        <div class="qa"><div class="qs"><b>3.</b> 计算 90°－37°28′＝______。</div>
          <button class="reveal">点这里看答案</button>
          <div class="ans">52°32′。90°＝89°60′，89°60′－37°28′＝52°32′。</div></div>
        <div class="qa"><div class="qs"><b>4.</b> 钟表上 3 点整时，时针与分针的夹角是多少度？</div>
          <button class="reveal">点这里看答案</button>
          <div class="ans">90°。钟面 12 个大格，每格 30°，3 点整相差 3 格，3×30°＝90°。</div></div>
      </div>
    </div>
    <div class="side">
      ''' + card('做题顺序', '三步走', law([
        ('1', '先看是“化”还是“算”。'),
        ('2', '化：确定乘 60 还是除 60。'),
        ('3', '算：先统一单位，再满 60 进位。')])) + '''
      ''' + card('被问到的“为什么”', '说理要完整', law([
        ('·', '为什么是 60 进制？因为把周角平均分成 360 份，每份 1°，1° 再分 60 份。'),
        ('·', '为什么 0.32° 是 19.2′？因为 1°＝60′，0.32×60＝19.2。')])) + '''
      ''' + card('动笔提示', '写答案要规范', warn([
        ('·', '度分秒用 °、′、″ 三个符号。'),
        ('·', '秒可以带小数，分和度一般写整数。'),
        ('·', '计算过程要写出借位或进位。')])) + '''
    </div>
  </div>''')

P5 = page(5, bar('课堂小测', '四道题，25 分一题，点选项即时判分',
                 ['6.5 节 · <b>小测</b>', '错题当场回看']) + quiz_page(
    [('度分秒换算', '6.5'), ('度分秒化度', '6.5'), ('度分秒加减', '6.5'), ('角的表示', '6.5')],
    ['先独立作答，<b>再</b>看解析；错题回到第 3 页的三步流程。',
     '本课最容易错的是<b>按十进制算</b>。',
     '点“上一题/下一题”切换，答题卡上的圆点会显示对错。'],
    ['换算错：回看第 3 页“大化小乘 60”。',
     '加减错：回看第 2 页例 3 的借位。',
     '表示错：回看第 4 页对比表第一行。']))

JS = r"""
    /* ================= 6.5 角与角的度量 ================= */
    var QUIZ = [
      { kp: '6.5 度分秒', stem: '把 48.32° 用度、分、秒表示，结果是（　）', opts: ['48°32′', '48°19′12″', '48°3′2″', '48°19′2″'], ans: 1, exp: '0.32°＝60′×0.32＝19.2′，0.2′＝60″×0.2＝12″，所以 48.32°＝48°19′12″。' },
      { kp: '6.5 化度', stem: '把 30°9′36″ 用度表示，结果是（　）', opts: ['30.9°', '30.16°', '30.36°', '30.096°'], ans: 1, exp: '9÷60＝0.15，36÷3600＝0.01，所以 30＋0.15＋0.01＝30.16°。' },
      { kp: '6.5 加减', stem: '计算 180°－（45°17′＋52°57′）的结果是（　）', opts: ['81°46′', '82°46′', '81°26′', '82°26′'], ans: 0, exp: '45°17′＋52°57′＝97°74′＝98°14′；180°＝179°60′，179°60′－98°14′＝81°46′。' },
      { kp: '6.5 角的表示', stem: '如图，以 O 为顶点的角可以表示为（　）', opts: ['∠AOB', '∠ABO', '∠OAB', '∠BAO'], ans: 0, exp: '用三个字母表示角时，顶点字母必须写在中间，所以应写作∠AOB。' }
    ];
    var ANGS = [30, 60, 90, 120, 48.32];
    function drawFig(){
      var svg = $('#fig-svg'); if (!svg) return;
      var v = view(svg, 1200), W = v.W, H = v.H;
      var R = Math.round(Math.min(H * 0.54, W * 0.33)), cx = R + 70, cy = Math.round(H * 0.80);
      var a = ANGS[ST.k];
      /* 半圆 */
      svg.appendChild(path('M' + (cx - R) + ',' + cy + ' A' + R + ',' + R + ' 0 0 1 ' + (cx + R) + ',' + cy, { stroke: '#C9B695', w: 2, fill: 'rgba(255,250,238,.55)' }));
      svg.appendChild(line(cx - R - 16, cy, cx + R + 16, cy, { stroke: '#C9B695', w: 1.6 }));
      /* 刻度 */
      for (var d = 0; d <= 180; d += 10) {
        var p1 = pt(cx, cy, R, d), p2 = pt(cx, cy, d % 30 === 0 ? R - 20 : R - 11, d);
        svg.appendChild(line(p1.x, p1.y, p2.x, p2.y, { stroke: '#B9A279', w: d % 30 === 0 ? 1.4 : 1 }));
        if (d % 30 === 0 && d > 0 && d < 180 && Math.abs(d - a) > 9) {
          var p3 = pt(cx, cy, R + 32, d);
          svg.appendChild(txt(p3.x, p3.y + 6, String(d), { size: 16, fill: INK3, num: false }));
        }
      }
      svg.appendChild(txt(cx - R - 26, cy + 8, '180', { size: 16, fill: INK3, num: false }));
      svg.appendChild(txt(cx + R + 26, cy + 8, '0', { size: 16, fill: INK3, num: false }));
      /* 角 */
      var pb = pt(cx, cy, R - 6, a);
      seg(svg, cx, cy, cx + R - 6, cy, { color: INK, w: 3.4 });
      seg(svg, cx, cy, pb.x, pb.y, { color: RED, w: 3.6 });
      dotP(svg, cx, cy, 'O', -8, 34, INK);
      svg.appendChild(txt(cx + R - 40, cy + 34, 'A', { size: 22, fill: INK, weight: 600 }));
      svg.appendChild(txt(pb.x + 16, pb.y - 18, 'B', { size: 22, fill: INK, weight: 600 }));
      /* 角弧与标注 */
      var arc = pt(cx, cy, 120, a / 2);
      svg.appendChild(path(arcD(cx, cy, 110, 0, a), { stroke: RED, w: 2, fill: 'none' }));
      svg.appendChild(txt(arc.x + 40, arc.y + 8, '∠AOB', { size: 19, fill: RED, num: false }));
      /* 度数卡 */
      var bx = Math.round(W * 0.70), by = Math.round(H * 0.14);
      svg.appendChild(rect(bx, by, W - bx - 40, 150, { rx: 12, fill: 'rgba(255,250,238,.9)', stroke: 'rgba(168,64,45,.35)', w: 1.2 }));
      var deg = a === 48.32 ? '48.32°' : a + '°';
      var dms = a === 48.32 ? '＝48°19′12″' : '';
      svg.appendChild(txt(bx + 24, by + 54, '∠AOB＝' + deg, { size: 30, fill: RED, anchor: 'start', num: false, weight: 700 }));
      if (dms) svg.appendChild(txt(bx + 24, by + 96, dms, { size: 24, fill: INK2, anchor: 'start', num: false }));
      svg.appendChild(txt(bx + 24, by + 130, dms ? '读作：四十八度十九分十二秒' : '1°＝60′，1′＝60″', { size: 17, fill: INK3, anchor: 'start', num: false }));
      /* 底部说明 */
      var fy = H - 62;
      svg.appendChild(txt(70, fy, '1°＝60′，1′＝60″；度、分、秒之间是 60 进制。', { size: 19, fill: INK3, anchor: 'start', num: false }));
      var sub = $('#fig-sub'); if (sub) sub.textContent = '当前：∠AOB＝' + deg;
      var ft = $('#fig-foot'); if (ft) ft.textContent = '零刻度线对准 OA，看 OB 落在量角器的哪一条刻度上。';
    }
    function initChips(){
      buildChips('#fig-chips', ['30°', '60°', '90°', '120°', '48.32°'], ST.k, function(k){ ST.k = k; drawFig(); barAll(); });
    }
"""

LESSON = {'no': '5', 'title': '角与角的度量', 'short': '角的度量',
          'tabs': TABS, 'pages': [P0, P1, P2, P3, P4, P5], 'js': JS}
