# -*- coding: utf-8 -*-
from common import *

TABS = ['导入', '探究', '例题', '归纳', '练习', '小测']

P0 = page(0, cover('2', '线段、射线和<em>直线</em>',
    '拉紧的绳、手电筒的光、笔直的公路——它们都是“直”的，但端点和延伸的方式不同。',
    '本课把三种线摆在一起，看清端点、延伸与表示方法，再记住两条基本事实。',
    [('3', '种线<br>线段 · 射线 · 直线'), ('2', '条基本事实<br>确定直线 · 线段最短'), ('4', '题小测<br>25 分一题，即时判分')],
    [(1, '开始：三种线'), (4, '练习：四道题'), (5, '小测：当堂检测')],
    '绷紧的琴弦是线段，探照灯的光柱像射线，笔直的公路向两端延伸像直线。',
    ['端点', '延伸', '表示法']), on=True)

P1 = page(1, bar('三种线', '端点、延伸与表示方法，一样也不能混',
                 ['6.2 节 · <b>三线</b>', '点一下，换一种线']) + '''
  <div class="stage-grid">
    <div class="card">
      <div class="card-head"><h3>三种线，三种“长法”</h3><span class="sub" id="fig-sub">点下面的按钮切换</span></div>
      <svg id="fig-svg" aria-label="线段、射线和直线"></svg>
      <div class="num-chips" id="fig-chips"></div>
      <div class="stage-foot" id="fig-foot">线段有两个端点，射线有一个端点，直线没有端点。</div>
    </div>
    <div class="side">
      ''' + card('表示法三注意', '字母的顺序有讲究', warn([
        ('·', '<b>射线 AB</b>：端点是 A，经过 B；写成射线 BA 就变成以 B 为端点了。'),
        ('·', '直线、线段交换两个字母不影响：直线 AB 与直线 BA 是同一条。'),
        ('·', '用一个小写字母表示时，字母要写在图形旁边。')])) + '''
      ''' + card('两条基本事实', '本章的“公理”', law([
        ('1', '<em>两点确定一条直线</em>：经过两点有一条而且只有一条直线。'),
        ('2', '<em>两点之间线段最短</em>：连结两点的所有线中，线段最短。')]),
        '植树拉线、砌墙挂线，用的都是“两点确定一条直线”。') + '''
      ''' + card('一句话分清', '看端点，不看长短', law([
        ('·', '线段：两个端点，不能延伸，可以度量。'),
        ('·', '射线：一个端点，向一方无限延伸，不能度量。'),
        ('·', '直线：没有端点，向两方无限延伸，不能度量。')])) + '''
    </div>
  </div>''')

P2 = page(2, bar('例题精讲', '先辨表示法，再数线段与射线',
                 ['6.2 节 · <b>例题</b>', '先做后看']) + '''
  <div class="p7-grid">
    <div class="card">
      <div class="card-head"><h3>例 1　判断表示法</h3><span class="sub">教材 6.2 例</span></div>
      <div class="law">
        <div class="law-item"><b>题</b><span>判断下列说法是否正确：①射线 AB 与射线 BA 是同一条射线；②直线 AB 与直线 BA 是同一条直线；③线段 AB 与线段 BA 不是同一条线段。</span></div>
        <div class="law-item"><b>析</b><span>射线的端点必须写在<em>前面</em>：射线 AB 端点是 A，射线 BA 端点是 B，方向也不同，所以①错。</span></div>
        <div class="law-item"><b>析</b><span>直线、线段交换两个字母不影响，②对、③错。</span></div>
        <div class="law-item"><b>答</b><span>①×　②√　③×。</span></div>
      </div>
      <div class="note-band">看射线先找“端点字母”：写在前面的是端点，写反了就换了端点、也换了方向。</div>
      <div class="card-head" style="padding-top:8px;"><h3>例 2　数一数</h3><span class="sub">A、B、C 在同一条直线上</span></div>
      <div class="law">
        <div class="law-item"><b>题</b><span>点 A、B、C 在同一条直线上，图中共有几条线段？以这些点为端点的射线共有几条？</span></div>
        <div class="law-item"><b>1</b><span>线段：AB、AC、BC，共 <em>3 条</em>（每两点确定一条）。</span></div>
        <div class="law-item"><b>2</b><span>射线：每个点作端点都有向左、向右 2 条，3 个点共 <em>6 条</em>。</span></div>
        <div class="law-item"><b>3</b><span>注意：射线 AB 与射线 AC 的端点相同、方向相同，其实是<em>同一条</em>，数的时候要合起来看。</span></div>
      </div>
      <div class="card-head" style="padding-top:8px;"><h3>例 3　用基本事实说理</h3><span class="sub">为什么这样做事</span></div>
      <div class="law">
        <div class="law-item"><b>题</b><span>植树时，只要定出两个树坑的位置，就能使同一行树坑在一条直线上；砌墙时，先在两端的墙脚拉一条线。道理是什么？</span></div>
        <div class="law-item"><b>答</b><span>都是“<em>两点确定一条直线</em>”：两个点一定，这条直线就唯一确定了。</span></div>
      </div>
    </div>
    <div class="side">
      ''' + card('关键区别', '一张小表', law([
        ('·', '端点：2 / 1 / 0。'),
        ('·', '延伸：不能 / 向一方 / 向两方。'),
        ('·', '度量：能 / 不能 / 不能。')])) + '''
      ''' + card('易错提醒', '三个常见错', warn([
        ('·', '<b>射线写反</b>：射线 AB 与射线 BA 不是同一条。'),
        ('·', '<b>把直线说成线段</b>：直线画出来的一段只是它的一部分。'),
        ('·', '<b>说“线段最短”却画成折线</b>：要连结两点画线段。')])) + '''
      ''' + card('数线段的方法', '按端点顺序数', law([
        ('1', '以 A 为左端点：AB、AC。'),
        ('2', '以 B 为左端点：BC。'),
        ('3', '合计 2＋1＝3 条。')]),
        'n 个点共线，线段条数为 1＋2＋…＋(n－1)。') + '''
      ''' + card('板书要点', '一块黑板写清楚', warn([
        ('·', '三个端点、三种延伸。'),
        ('·', '射线字母，端点在前。'),
        ('·', '两条基本事实：确定直线、线段最短。')])) + '''
    </div>
  </div>''')

P3 = page(3, bar('归纳整理', '一张表分清三种线，两条事实撑起骨架',
                 ['6.2 节 · <b>归纳</b>', '对照检查']) + '''
  <div class="p7-grid">
    <div class="card">
      <div class="card-head"><h3>一张表分清三种线</h3><span class="sub">端点决定能不能延伸、能不能度量</span></div>
      <table class="cmp">
        <tr><th>比较项</th><th>线段</th><th>射线</th><th>直线</th></tr>
        <tr><td>端点个数</td><td>2 个</td><td>1 个</td><td>0 个</td></tr>
        <tr><td>能否延伸</td><td>不能</td><td>向一方</td><td>向两方</td></tr>
        <tr><td>能否度量</td><td>能</td><td>不能</td><td>不能</td></tr>
        <tr><td>表示方法</td><td>AB、BA、a</td><td>AB（A 在前）</td><td>AB 或 BA</td></tr>
      </table>
      <div class="card-head" style="padding-top:8px;"><h3>两条基本事实</h3><span class="sub">会背，更要会用</span></div>
      <div class="law">
        <div class="law-item"><b>1</b><span>两点确定一条直线——植树、砌墙、拉线都用它。</span></div>
        <div class="law-item"><b>2</b><span>两点之间线段最短——走直路最近，三角形两边之和大于第三边也由它说明。</span></div>
      </div>
      <div class="note-band">“两点间的距离”指的是<em>线段的长度</em>，是一个数，不是线段这个图形。</div>
      <div class="mind" style="margin-top:12px;">
        <div class="row"><div class="lb">一条直线</div><div class="boxes">
          <div class="bx">取一个端点<b>射线</b></div><span class="ar">→</span>
          <div class="bx">取两个端点<b>线段</b></div><span class="ar">→</span>
          <div class="bx">两个端点间<b>距离</b></div></div></div>
      </div>
    </div>
    <div class="side">
      ''' + card('口诀', '背下来不混', law([
        ('·', '两点确定一条直线，两点之间线段最短。'),
        ('·', '射线一端无限长，直线两端都无限。'),
        ('·', '线段两端都有限，量多长就多长。')])) + '''
      ''' + card('三个易错点', '当堂对照', warn([
        ('·', '把射线 AB 与射线 BA 当成同一条。'),
        ('·', '把“距离”说成“线段”。'),
        ('·', '数射线时把同一条数了两遍。')])) + '''
      ''' + card('两种常见问法', '考试就考这些', law([
        ('1', '判断表示法对错：看端点字母在不在前。'),
        ('2', '数线段、数射线：按端点顺序数，不重不漏。')])) + '''
    </div>
  </div>''')

P4 = page(4, bar('当堂练习', '四道题，先做后对',
                 ['6.2 节 · <b>练习</b>', '点按钮看答案']) + '''
  <div class="p7-grid">
    <div class="card">
      <div class="card-head"><h3>练一练</h3><span class="sub">先在本子上写，再点开答案</span></div>
      <div style="padding:2px;">
        <div class="qa"><div class="qs"><b>1.</b> 下列说法正确的是（　　）<br>A. 射线 AB 与射线 BA 是同一条射线　B. 直线 AB 与直线 BA 是同一条直线<br>C. 线段 AB 与线段 BA 不是同一条线段　D. 射线 AB 可以记作射线 BA</div>
          <button class="reveal">点这里看答案</button>
          <div class="ans">B。直线、线段交换字母不影响；射线必须把端点字母写在前面。</div></div>
        <div class="qa"><div class="qs"><b>2.</b> 经过平面内两点，可以画 ______ 条直线；经过一点，可以画 ______ 条直线。</div>
          <button class="reveal">点这里看答案</button>
          <div class="ans">1 条；无数条。两点确定一条直线，而经过一点的直线有无数条。</div></div>
        <div class="qa"><div class="qs"><b>3.</b> 点 A、B、C 在同一条直线上，以 A 为端点的射线有（　　）<br>A. 1 条　B. 2 条　C. 3 条　D. 4 条</div>
          <button class="reveal">点这里看答案</button>
          <div class="ans">B。以 A 为端点，向左、向右各一条，共 2 条。</div></div>
        <div class="qa"><div class="qs"><b>4.</b> 把一根木条固定在墙上，至少要钉几个钉子？为什么？</div>
          <button class="reveal">点这里看答案</button>
          <div class="ans">2 个。两点确定一条直线，两个钉子把木条的位置唯一确定下来。</div></div>
      </div>
    </div>
    <div class="side">
      ''' + card('做题顺序', '三步走', law([
        ('1', '先看有几个端点。'),
        ('2', '再看能不能延伸、能不能度量。'),
        ('3', '最后看表示法：射线的端点字母在前。')])) + '''
      ''' + card('被问到的“为什么”', '说理要完整', law([
        ('·', '为什么钉两个钉子就固定？因为两点确定一条直线。'),
        ('·', '为什么走直路最近？因为两点之间线段最短。')]),
        '说理时把“基本事实”的名字说出来。') + '''
      ''' + card('动笔提示', '画图要规范', warn([
        ('·', '线段两端点上画实心点，标字母。'),
        ('·', '射线只在一端画端点，另一端画箭头。'),
        ('·', '直线两端都画箭头。')])) + '''
    </div>
  </div>''')

P5 = page(5, bar('课堂小测', '四道题，25 分一题，点选项即时判分',
                 ['6.2 节 · <b>小测</b>', '错题当场回看']) + quiz_page(
    [('三种线的区别', '6.2'), ('表示方法', '6.2'), ('两点确定一条直线', '6.2'), ('两点之间线段最短', '6.2')],
    ['先独立作答，<b>再</b>看解析；错题回到第 2 页看图。',
     '本课最容易错的是<b>射线 AB 与射线 BA</b>。',
     '点“上一题/下一题”切换，答题卡上的圆点会显示对错。'],
    ['三种线混淆：回看第 4 页的对比表。',
     '表示法错：回看第 3 页例 1 的“端点字母在前”。',
     '基本事实用错：回看第 4 页的两条基本事实。']))

JS = r"""
    /* ================= 6.2 线段、射线和直线 ================= */
    var QUIZ = [
      { kp: '6.2 三种线', stem: '下列说法正确的是（　）', opts: ['射线 AB 与射线 BA 是同一条射线', '直线 AB 与直线 BA 是同一条直线', '线段 AB 与线段 BA 不是同一条线段', '射线 AB 可以记作射线 BA'], ans: 1, exp: '直线、线段交换两个字母不影响；射线必须把端点字母写在前面，射线 AB 与射线 BA 端点不同，是两条射线。' },
      { kp: '6.2 基本事实', stem: '经过平面内两点，可以画直线的条数是（　）', opts: ['0 条', '1 条', '2 条', '无数条'], ans: 1, exp: '两点确定一条直线：经过两点有一条而且只有一条直线，所以只能画 1 条。' },
      { kp: '6.2 数射线', stem: '点 A、B、C 在同一条直线上，以 A 为端点的射线有（　）', opts: ['1 条', '2 条', '3 条', '4 条'], ans: 1, exp: '以 A 为端点，向左、向右各有一条射线，共 2 条。' },
      { kp: '6.2 线段最短', stem: '从 A 地到 B 地有直线、折线、曲线三条路，最短的是（　）', opts: ['线段 AB', '折线 A→C→B', '曲线', '三条一样长'], ans: 0, exp: '在所有连结两点的线中，线段最短，所以走直路最近。' }
    ];
    var FIG = [
      { t: '线段', sub: '两个端点', name: '线段 AB（或线段 BA、线段 a）', tip: '两个端点，不能延伸，可以度量长度。' },
      { t: '射线', sub: '一个端点', name: '射线 AB（端点是 A，经过 B）', tip: '一个端点，向一方无限延伸，不能度量。' },
      { t: '直线', sub: '没有端点', name: '直线 AB（或直线 BA、直线 l）', tip: '没有端点，向两方无限延伸，不能度量。' }
    ];
    function drawFig(){
      var svg = $('#fig-svg'); if (!svg) return;
      var v = view(svg, 1200), W = v.W, H = v.H;
      var top = Math.round(H * 0.10), gap = Math.round((H * 0.72) / 3);
      var x1 = 250, x2 = 1050;
      FIG.forEach(function(d, k){
        var on = ST.k === k, y = top + gap * k + 24, col = on ? RED : '#9C917D';
        svg.appendChild(rect(60, y - 66, W - 120, gap - 18, {
          rx: 12, fill: on ? 'rgba(255,248,235,.95)' : 'rgba(255,250,238,.45)',
          stroke: on ? 'rgba(168,64,45,.5)' : 'rgba(185,155,107,.22)', w: 1.2
        }));
        svg.appendChild(txt(96, y - 16, d.t, { size: 24, fill: on ? RED : INK, anchor: 'start', num: false, weight: 700 }));
        svg.appendChild(txt(96, y + 18, d.sub, { size: 17, fill: INK3, anchor: 'start', num: false }));
        if (k === 0) {
          seg(svg, x1, y, x2, y, { color: col, w: 3.6 });
          dotP(svg, x1, y, 'A', -6, 36, col); dotP(svg, x2, y, 'B', 14, 36, col);
        } else if (k === 1) {
          seg(svg, x1, y, x2 - 6, y, { color: col, w: 3.6 });
          svg.appendChild(path('M' + (x2 - 20) + ',' + (y - 11) + ' L' + x2 + ',' + y + ' L' + (x2 - 20) + ',' + (y + 11), { stroke: col, w: 3.4, fill: 'none' }));
          dotP(svg, x1, y, 'A', -6, 36, col);
          dotP(svg, 650, y, 'B', 14, 36, col);
        } else {
          seg(svg, x1 + 8, y, x2 - 6, y, { color: col, w: 3.6 });
          svg.appendChild(path('M' + (x2 - 20) + ',' + (y - 11) + ' L' + x2 + ',' + y + ' L' + (x2 - 20) + ',' + (y + 11), { stroke: col, w: 3.4, fill: 'none' }));
          svg.appendChild(path('M' + (x1 + 22) + ',' + (y - 11) + ' L' + (x1 + 2) + ',' + y + ' L' + (x1 + 22) + ',' + (y + 11), { stroke: col, w: 3.4, fill: 'none' }));
          dotP(svg, 500, y, 'A', -6, 36, col); dotP(svg, 800, y, 'B', 14, 36, col);
        }
        svg.appendChild(txt(650, y - 26, d.name, { size: 19, fill: on ? RED : INK2, num: false }));
      });
      var by = Math.round(H * 0.86);
      svg.appendChild(rect(60, by, W - 120, 64, { rx: 10, fill: 'rgba(169,121,63,.07)', stroke: 'rgba(169,121,63,.26)', w: 1 }));
      svg.appendChild(txt(88, by + 40, '端点个数决定能不能延伸、能不能度量：2 个 → 线段，1 个 → 射线，0 个 → 直线。', { size: 19, fill: INK2, anchor: 'start', num: false }));
      var sub = $('#fig-sub'); if (sub) sub.textContent = '当前：' + FIG[ST.k].t + '（' + FIG[ST.k].sub + '）';
      var ft = $('#fig-foot'); if (ft) ft.textContent = FIG[ST.k].tip;
    }
    function initChips(){
      buildChips('#fig-chips', FIG.map(function(d){ return d.t; }), ST.k, function(k){ ST.k = k; drawFig(); barAll(); });
    }
"""

LESSON = {'no': '2', 'title': '线段、射线和直线', 'short': '线段射线直线',
          'tabs': TABS, 'pages': [P0, P1, P2, P3, P4, P5], 'js': JS}
