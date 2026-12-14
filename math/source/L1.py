# -*- coding: utf-8 -*-
from common import *

TABS = ['导入', '探究', '例题', '归纳', '练习', '小测']

P0 = page(0, cover('1', '几何<em>图形</em>',
    '黑板是一个面，篮球是一个球，易拉罐是一个圆柱，魔方是一个正方体。把颜色、材质、图案都去掉，剩下的“样子”，就是数学要研究的几何图形。',
    '本课从一间教室出发，把实物抽象成点、线、面、体，再分成立体图形与平面图形两类。',
    [('3', '个概念<br>几何图形 · 立体 · 平面'), ('2', '道例题<br>认图形 · 数面棱顶点'), ('4', '题小测<br>25 分一题，即时判分')],
    [(1, '开始：看实物'), (4, '练习：三道题'), (5, '小测：当堂检测')],
    '从实物到图形：折扇打开是一个角，魔方拼出的是立体图形，黑板是一个面。',
    ['点线面体', '立体图形', '平面图形']), on=True)

P1 = page(1, bar('几何图形', '五个实物，五个几何体',
                 ['6.1 节 · <b>抽象</b>', '点实物，换一个看']) + '''
  <div class="stage-grid">
    <div class="card">
      <div class="card-head"><h3>实物 → 几何体</h3><span class="sub" id="fig-sub">点下面的实物，看它抽象成什么</span></div>
      <svg id="fig-svg" aria-label="从实物抽象出几何体"></svg>
      <div class="num-chips" id="fig-chips"></div>
      <div class="stage-foot" id="fig-foot">不考虑颜色、材质，只留下形状与大小——这就是几何图形。</div>
    </div>
    <div class="side">
      ''' + card('什么是几何图形', '从实物中来', law([
        ('·', '从实物中得到的<em>点、线、面、体</em>，称为几何图形。'),
        ('·', '几何图形只研究<em>形状、大小和位置关系</em>，不管颜色与材质。'),
        ('·', '夜空中的星星看作点，地图上的城市看作点，河流、公路看作线。')])) + '''
      ''' + card('立体图形与平面图形', '看各部分是否在同一平面内', law([
        ('·', '<em>立体图形</em>：各部分不在同一平面内，如立方体、长方体、圆柱、圆锥、球。'),
        ('·', '<em>平面图形</em>：各部分都在同一平面内，如直线、射线、角、三角形、圆。'),
        ('·', '立体图形的表面可以展开成平面图形，平面图形也能围成立体图形。')]),
        '本套教科书没有特别说明时，所说的图形都指平面图形。') + '''
      ''' + card('记一记', '三个“动”', law([
        ('·', '点动成线，线动成面，面动成体。'),
        ('·', '体由面围成，面与面相交成线，线与线相交成点。')]),
        '看到“笔尖、雨刷、旋转”，先想它对应哪一个“动”。') + '''
    </div>
  </div>''')

P2 = page(2, bar('例题精讲', '先认图形，再数面、棱、顶点',
                 ['6.1 节 · <b>例题</b>', '先做后看']) + '''
  <div class="p7-grid">
    <div class="card">
      <div class="card-head"><h3>例 1　说出几何体，并数一数</h3><span class="sub">教材 6.1 例</span></div>
      <div class="law">
        <div class="law-item"><b>题</b><span>把下列物体抽象成几何体，并说出它有几个面、几条棱、几个顶点：①篮球　②易拉罐　③交通锥　④魔方。</span></div>
        <div class="law-item"><b>1</b><span>篮球→<em>球</em>：1 个曲面，没有棱，没有顶点。</span></div>
        <div class="law-item"><b>2</b><span>易拉罐→<em>圆柱</em>：2 个平面（圆）＋1 个曲面，没有顶点。</span></div>
        <div class="law-item"><b>3</b><span>交通锥→<em>圆锥</em>：1 个平面＋1 个曲面，1 个顶点。</span></div>
        <div class="law-item"><b>4</b><span>魔方→<em>正方体</em>：6 个平面，12 条棱，8 个顶点。</span></div>
      </div>
      <div class="note-band">数面、棱、顶点时按“上下、前后、左右”成对地数，不容易漏：正方体 6 个面、12 条棱、8 个顶点。</div>
      <div class="card-head" style="padding-top:6px;"><h3>例 2　分一分</h3><span class="sub">立体还是平面</span></div>
      <div class="law">
        <div class="law-item"><b>题</b><span>下列图形中，哪些是立体图形，哪些是平面图形？圆柱、圆、三角形、球、直线、圆锥。</span></div>
        <div class="law-item"><b>答</b><span>立体图形：圆柱、球、圆锥；平面图形：圆、三角形、直线。</span></div>
      </div>
      <div class="card-head" style="padding-top:6px;"><h3>例 3　说理题</h3><span class="sub">为什么不是</span></div>
      <div class="law">
        <div class="law-item"><b>题</b><span>小明说：“球就是圆，正方体就是正方形。”他错在哪里？</span></div>
        <div class="law-item"><b>析</b><span>球和正方体都占有空间，各部分<em>不在同一平面内</em>，是立体图形；圆和正方形都在同一平面内，是平面图形。</span></div>
        <div class="law-item"><b>答</b><span>他把立体图形说成了平面图形。判断的关键不是“看起来像”，而是“各部分是否在同一平面内”。</span></div>
      </div>
      <div class="note-band">一句话记住：<b>立体图形有“厚度”，平面图形没有厚度。</b>球、圆柱、圆锥、正方体、长方体都是立体图形。</div>
      <div class="card-head" style="padding-top:8px;"><h3>变式训练</h3><span class="sub">换一个问法</span></div>
      <div class="qa"><div class="qs"><b>变式</b>　一个长方体的长、宽、高都变为原来的 2 倍，它的面、棱、顶点的个数会变吗？</div>
        <button class="reveal">点这里看答案</button>
        <div class="ans">都不变。长方体无论大小，都是 6 个面、12 条棱、8 个顶点；变的只是棱的长度和面的大小，个数不变。</div></div>
    </div>
    <div class="side">
      ''' + card('关键一句话', '判断的总标准', law([
        ('·', '各部分<em>不在同一平面内</em> → 立体图形。'),
        ('·', '各部分<em>都在同一平面内</em> → 平面图形。')]),
        '“球”是立体图形，“圆”是平面图形，一字之差，两类图形。') + '''
      ''' + card('易错提醒', '三组最像的', warn([
        ('·', '<b>球与圆</b>：球是立体的，圆是平面的。'),
        ('·', '<b>正方体与正方形</b>：一个 6 个面，一个只有 1 个面。'),
        ('·', '<b>圆柱与圆</b>：圆柱有曲面和高，圆只是平面上的封闭曲线。')])) + '''
      ''' + card('课堂追问', '说出来才算懂', law([
        ('1', '教室里还有哪些物体可以抽象成圆柱？'),
        ('2', '一个正方体，从一个顶点出发有几条棱？'),
        ('3', '把圆柱的侧面展开，得到什么平面图形？')])) + '''
      ''' + card('板书要点', '一块黑板写清楚', warn([
        ('·', '判断标准：各部分是否在同一平面内。'),
        ('·', '三类数：6 面 12 棱 8 顶点（正方体、长方体）。'),
        ('·', '三个动：点动成线、线动成面、面动成体。')])) + '''
    </div>
  </div>''')

P3 = page(3, bar('归纳整理', '一张表分清两类图形，三条线串起四个概念',
                 ['6.1 节 · <b>归纳</b>', '对照检查']) + '''
  <div class="p7-grid">
    <div class="card">
      <div class="card-head"><h3>立体图形与平面图形</h3><span class="sub">判断标准只有一条：各部分是否在同一平面内</span></div>
      <table class="cmp">
        <tr><th>比较项</th><th>立体图形</th><th>平面图形</th></tr>
        <tr><td>各部分位置</td><td>不在同一平面内</td><td>都在同一平面内</td></tr>
        <tr><td>典型例子</td><td>正方体、长方体、圆柱、圆锥、球</td><td>直线、射线、角、三角形、圆</td></tr>
        <tr><td>面、棱、顶点</td><td>都有（球没有棱和顶点）</td><td>没有面、棱、顶点的说法</td></tr>
        <tr><td>相互转化</td><td>表面可展开成平面图形</td><td>可以围成立体图形</td></tr>
      </table>
      <div class="card-head" style="padding-top:6px;"><h3>判断三步走</h3><span class="sub">照这个顺序问自己</span></div>
      <div class="law">
        <div class="law-item"><b>1</b><span>它占有空间吗？各部分在同一平面内吗？——不在，就是<em>立体图形</em>。</span></div>
        <div class="law-item"><b>2</b><span>它有没有曲面？球、圆柱、圆锥都带曲面。</span></div>
        <div class="law-item"><b>3</b><span>最后才报名称，并数出面上的棱与顶点。</span></div>
      </div>
      <div class="note-band">本章后面研究的线段、角，都是平面图形；立体图形只在 6.1 认一认、分一分。</div>
      <div class="mind" style="margin-top:14px;">
        <div class="row"><div class="lb">抽象</div><div class="boxes">
          <div class="bx">实物<b>黑板 · 篮球</b></div><span class="ar">→</span>
          <div class="bx">几何图形<b>只留形状、大小</b></div><span class="ar">→</span>
          <div class="bx">分两类<b>立体 / 平面</b></div></div></div>
        <div class="row"><div class="lb">运动</div><div class="boxes">
          <div class="bx">点动成线<b>笔尖移动</b></div><span class="ar">→</span>
          <div class="bx">线动成面<b>雨刷摆动</b></div><span class="ar">→</span>
          <div class="bx">面动成体<b>长方形旋转</b></div></div></div>
      </div>
    </div>
    <div class="side">
      ''' + card('点、线、面、体', '运动的观点', law([
        ('·', '点动成<em>线</em>：笔尖移动留下笔迹。'),
        ('·', '线动成<em>面</em>：雨刷摆动扫出扇面。'),
        ('·', '面动成<em>体</em>：长方形绕一边旋转得到圆柱。')]),
        '体由面围成，面与面相交成线，线与线相交成点。') + '''
      ''' + card('三个“数”的口诀', '立体图形不数错', law([
        ('1', '正方体、长方体：6 面、12 棱、8 顶点。'),
        ('2', '圆柱：2 个平面＋1 个曲面，0 顶点。'),
        ('3', '圆锥：1 个平面＋1 个曲面，1 顶点。')]),
        '球：1 个曲面，0 棱，0 顶点。') + '''
      ''' + card('三个易错点', '当堂对照', warn([
        ('·', '把“球”说成“圆”。'),
        ('·', '把“正方体”说成“正方形”。'),
        ('·', '认为平面图形也有厚度。')])) + '''
    </div>
  </div>''')

P4 = page(4, bar('当堂练习', '三道题，先做后对',
                 ['6.1 节 · <b>练习</b>', '点按钮看答案']) + '''
  <div class="p7-grid">
    <div class="card">
      <div class="card-head"><h3>练一练</h3><span class="sub">先在本子上写，再点开答案</span></div>
      <div style="padding:4px 2px;">
        <div class="qa"><div class="qs"><b>1.</b> 下列物体中，可以抽象成圆柱的是（　　）<br>A. 篮球　B. 易拉罐　C. 交通锥　D. 魔方</div>
          <button class="reveal">点这里看答案</button>
          <div class="ans">B。易拉罐上下两个底面是大小相同的圆，侧面是曲面，是圆柱；篮球是球，交通锥是圆锥，魔方是正方体。</div></div>
        <div class="qa"><div class="qs"><b>2.</b> 一个正方体有 ______ 个面、______ 条棱、______ 个顶点。</div>
          <button class="reveal">点这里看答案</button>
          <div class="ans">6 个面、12 条棱、8 个顶点。可以按“上下、前后、左右”成对地数。</div></div>
        <div class="qa"><div class="qs"><b>3.</b> 下列说法正确的是（　　）<br>A. 球是平面图形　B. 圆是立体图形　C. 圆柱的侧面是曲面　D. 正方体有 8 条棱</div>
          <button class="reveal">点这里看答案</button>
          <div class="ans">C。球是立体图形，圆是平面图形，正方体有 12 条棱。</div></div>
        <div class="qa"><div class="qs"><b>4.</b> 把圆柱的侧面沿高展开，得到的平面图形是（　　）<br>A. 三角形　B. 长方形　C. 圆　D. 梯形</div>
          <button class="reveal">点这里看答案</button>
          <div class="ans">B。圆柱的侧面展开后是一个长方形，长等于底面圆的周长，宽等于圆柱的高。</div></div>
      </div>
    </div>
    <div class="side">
      ''' + card('做题顺序', '三步走', law([
        ('1', '先看它是不是“各部分在同一平面内”。'),
        ('2', '再看有没有曲面、有几个顶点。'),
        ('3', '最后才报名称：球、圆柱、圆锥、正方体、长方体。')])) + '''
      ''' + card('被问到的“为什么”', '说理要完整', law([
        ('·', '为什么篮球不是圆？因为篮球占有空间，各部分不在同一平面内。'),
        ('·', '为什么易拉罐不是棱柱？它的侧面是曲面，不是平面。')]),
        '说理时把“面是平的还是曲的”讲清楚，比只报名称更有说服力。') + '''
    </div>
  </div>''')

P5 = page(5, bar('课堂小测', '四道题，25 分一题，点选项即时判分',
                 ['6.1 节 · <b>小测</b>', '错题当场回看']) + quiz_page(
    [('几何图形的识别', '6.1'), ('立体图形的面棱顶点', '6.1'), ('立体与平面的区分', '6.1'), ('点线面体的关系', '6.1')],
    ['先独立作答，<b>再</b>看解析；错题回到第 2 页的图重看一遍。',
     '本课最容易错的是<b>球与圆</b>、<b>正方体与正方形</b>。',
     '点“上一题/下一题”切换，答题卡上的圆点会显示对错。'],
    ['图形识别错：回看第 2 页“实物→几何体”的五个例子。',
     '面棱顶点数错：回看第 4 页口诀“6 面、12 棱、8 顶点”。',
     '立体平面混淆：回看第 4 页对比表的“各部分位置”一行。']))

JS = r"""
    /* ================= 6.1 几何图形 ================= */
    var QUIZ = [
      { kp: '6.1 几何图形', stem: '下列物体的表面形状可以抽象成圆柱的是（　）', opts: ['篮球', '易拉罐', '交通锥', '魔方'], ans: 1, exp: '易拉罐上下两个底面是大小相同的圆，侧面是曲面，抽象成圆柱；篮球是球，交通锥是圆锥，魔方是正方体。' },
      { kp: '6.1 面棱顶点', stem: '下列说法正确的是（　）', opts: ['球是平面图形', '圆是立体图形', '圆柱有 2 个平面和 1 个曲面', '正方体有 8 条棱'], ans: 2, exp: '球是立体图形，圆是平面图形；圆柱上下两个底面是平面、侧面是曲面；正方体有 12 条棱、8 个顶点。' },
      { kp: '6.1 正方体', stem: '一个正方体的顶点个数是（　）', opts: ['6 个', '8 个', '12 个', '24 个'], ans: 1, exp: '正方体有 6 个面、12 条棱、8 个顶点。可以按上下、前后、左右成对地数。' },
      { kp: '6.1 点线面体', stem: '笔尖在纸上移动留下一道笔迹，这说明（　）', opts: ['点动成线', '线动成面', '面动成体', '点动成面'], ans: 0, exp: '笔尖看作点，移动的轨迹是线，所以是点动成线；雨刷摆动是线动成面，长方形旋转是面动成体。' }
    ];
    var OBJ = [
      { t: '篮球', s: '球', f: '1 个曲面', e: '没有棱', v: '没有顶点', note: '球面上任意一点到球心的距离都相等。' },
      { t: '易拉罐', s: '圆柱', f: '2 个平面（圆）＋1 个曲面', e: '2 条曲线（上下底的边）', v: '没有顶点', note: '上下两个底面是大小相同的圆，侧面展开是长方形。' },
      { t: '交通锥', s: '圆锥', f: '1 个平面（圆）＋1 个曲面', e: '1 条曲线（底面的边）', v: '1 个顶点', note: '圆锥只有一个顶点，侧面展开是扇形。' },
      { t: '魔方', s: '正方体', f: '6 个平面（正方形）', e: '12 条棱', v: '8 个顶点', note: '六个面都是大小相同的正方形。' },
      { t: '书本', s: '长方体', f: '6 个平面（长方形）', e: '12 条棱', v: '8 个顶点', note: '相对的两个面完全相同，一个顶点出发有 3 条棱。' }
    ];
    function zoomGroup(parent, cx, cy, k){
      var gg = el('g', { transform: 'translate(' + cx + ',' + cy + ') scale(' + k + ') translate(' + (-cx) + ',' + (-cy) + ')' });
      parent.appendChild(gg); return gg;
    }
    function drawObj(svg, k, cx, cy){
      if (k === 0) {
        svg.appendChild(circle(cx, cy, 52, { fill: 'rgba(168,64,45,.08)', stroke: RED, w: 2.6 }));
        svg.appendChild(path('M' + (cx - 52) + ',' + cy + ' Q' + cx + ',' + (cy - 30) + ' ' + (cx + 52) + ',' + cy, { stroke: RED, w: 1.8, fill: 'none', opacity: .7 }));
        svg.appendChild(path('M' + cx + ',' + (cy - 52) + ' Q' + (cx + 30) + ',' + cy + ' ' + cx + ',' + (cy + 52), { stroke: RED, w: 1.8, fill: 'none', opacity: .7 }));
      } else if (k === 1) {
        svg.appendChild(rect(cx - 42, cy - 50, 84, 100, { rx: 8, fill: 'rgba(169,121,63,.10)', stroke: BRZ, w: 2.4 }));
        svg.appendChild(el('ellipse', { cx: cx, cy: cy - 50, rx: 42, ry: 13, fill: 'rgba(251,245,232,.9)', stroke: BRZ, 'stroke-width': 2.2 }));
        svg.appendChild(line(cx - 42, cy - 30, cx - 42, cy + 30, { stroke: BRZ, w: 1.4, opacity: .5 }));
        svg.appendChild(line(cx + 42, cy - 30, cx + 42, cy + 30, { stroke: BRZ, w: 1.4, opacity: .5 }));
      } else if (k === 2) {
        svg.appendChild(path('M' + cx + ',' + (cy - 56) + ' L' + (cx + 44) + ',' + (cy + 44) + ' L' + (cx - 44) + ',' + (cy + 44) + ' Z', { fill: 'rgba(168,64,45,.08)', stroke: RED, w: 2.4 }));
        svg.appendChild(el('ellipse', { cx: cx, cy: cy + 44, rx: 52, ry: 14, fill: 'rgba(169,121,63,.12)', stroke: BRZ, 'stroke-width': 2 }));
        svg.appendChild(line(cx - 22, cy + 6, cx + 22, cy + 6, { stroke: RED, w: 2, opacity: .5 }));
      } else if (k === 3) {
        svg.appendChild(rect(cx - 48, cy - 48, 76, 76, { rx: 4, fill: 'rgba(169,121,63,.10)', stroke: BRZ, w: 2.4 }));
        svg.appendChild(path('M' + (cx + 28) + ',' + (cy - 48) + ' L' + (cx + 52) + ',' + (cy - 60) + ' L' + (cx + 52) + ',' + (cy + 16) + ' L' + (cx + 28) + ',' + (cy + 28) + ' Z', { fill: 'rgba(169,121,63,.16)', stroke: BRZ, w: 2, opacity: .9 }));
        svg.appendChild(path('M' + (cx - 48) + ',' + (cy - 48) + ' L' + (cx - 24) + ',' + (cy - 60) + ' L' + (cx + 52) + ',' + (cy - 60), { stroke: BRZ, w: 2, fill: 'none', opacity: .8 }));
        [0, 1, 2].forEach(function(i){ svg.appendChild(line(cx - 48 + i * 25.3, cy - 48, cx - 48 + i * 25.3, cy + 28, { stroke: BRZ, w: 1, opacity: .45 })); });
        [0, 1, 2].forEach(function(i){ svg.appendChild(line(cx - 48, cy - 48 + i * 25.3, cx + 28, cy - 48 + i * 25.3, { stroke: BRZ, w: 1, opacity: .45 })); });
      } else {
        svg.appendChild(rect(cx - 54, cy - 40, 96, 80, { rx: 3, fill: 'rgba(169,121,63,.10)', stroke: BRZ, w: 2.4 }));
        svg.appendChild(path('M' + (cx + 42) + ',' + (cy - 40) + ' L' + (cx + 62) + ',' + (cy - 50) + ' L' + (cx + 62) + ',' + (cy + 30) + ' L' + (cx + 42) + ',' + (cy + 40) + ' Z', { fill: 'rgba(169,121,63,.16)', stroke: BRZ, w: 2 }));
        [0, 1, 2].forEach(function(i){ svg.appendChild(line(cx - 40, cy - 22 + i * 22, cx + 32, cy - 22 + i * 22, { stroke: BRZ, w: 1.2, opacity: .5 })); });
      }
    }
    function drawSolid(svg, k, cx, cy){
      var st = { stroke: RED, w: 2.6, fill: 'rgba(168,64,45,.05)' };
      if (k === 0) {
        svg.appendChild(circle(cx, cy, 62, st));
        svg.appendChild(el('ellipse', { cx: cx, cy: cy, rx: 62, ry: 22, fill: 'none', stroke: RED, 'stroke-width': 1.6, 'stroke-dasharray': '6 5', opacity: .6 }));
        svg.appendChild(el('ellipse', { cx: cx, cy: cy, rx: 22, ry: 62, fill: 'none', stroke: RED, 'stroke-width': 1.4, 'stroke-dasharray': '4 6', opacity: .45 }));
      } else if (k === 1) {
        svg.appendChild(el('ellipse', { cx: cx, cy: cy - 62, rx: 56, ry: 16, fill: 'none', stroke: RED, 'stroke-width': 2.4 }));
        svg.appendChild(el('ellipse', { cx: cx, cy: cy + 62, rx: 56, ry: 16, fill: 'none', stroke: RED, 'stroke-width': 2.4 }));
        svg.appendChild(line(cx - 56, cy - 62, cx - 56, cy + 62, { stroke: RED, w: 2.4 }));
        svg.appendChild(line(cx + 56, cy - 62, cx + 56, cy + 62, { stroke: RED, w: 2.4 }));
        svg.appendChild(el('ellipse', { cx: cx, cy: cy + 62, rx: 56, ry: 16, fill: 'none', stroke: RED, 'stroke-width': 1.2, 'stroke-dasharray': '5 5', opacity: .5 }));
      } else if (k === 2) {
        svg.appendChild(el('ellipse', { cx: cx, cy: cy + 62, rx: 58, ry: 16, fill: 'rgba(168,64,45,.05)', stroke: RED, 'stroke-width': 2.4 }));
        svg.appendChild(path('M' + cx + ',' + (cy - 78) + ' L' + (cx + 58) + ',' + (cy + 62) + ' M' + cx + ',' + (cy - 78) + ' L' + (cx - 58) + ',' + (cy + 62), { stroke: RED, w: 2.4, fill: 'none' }));
        svg.appendChild(path('M' + (cx - 58) + ',' + (cy + 62) + ' A58,16 0 0 0 ' + (cx + 58) + ',' + (cy + 62), { stroke: RED, w: 1.2, opacity: .5, fill: 'none' }));
      } else if (k === 3) {
        var s = 96, o = 30;
        svg.appendChild(rect(cx - s / 2, cy - s / 2, s, s, { fill: 'rgba(168,64,45,.05)', stroke: RED, w: 2.4 }));
        svg.appendChild(path('M' + (cx - s / 2) + ',' + (cy - s / 2) + ' L' + (cx - s / 2 + o) + ',' + (cy - s / 2 - o) + ' L' + (cx + s / 2 + o) + ',' + (cy - s / 2 - o) + ' L' + (cx + s / 2) + ',' + (cy - s / 2), { stroke: RED, w: 2.4, fill: 'none' }));
        svg.appendChild(path('M' + (cx + s / 2) + ',' + (cy - s / 2) + ' L' + (cx + s / 2 + o) + ',' + (cy - s / 2 - o) + ' L' + (cx + s / 2 + o) + ',' + (cy + s / 2 - o) + ' L' + (cx + s / 2) + ',' + (cy + s / 2), { stroke: RED, w: 2.4, fill: 'none' }));
        svg.appendChild(line(cx + s / 2 + o, cy - s / 2 - o, cx + s / 2 + o, cy + s / 2 - o, { stroke: RED, w: 2, opacity: .55 }));
      } else {
        var w = 120, h = 76, o2 = 28;
        svg.appendChild(rect(cx - w / 2, cy - h / 2, w, h, { fill: 'rgba(168,64,45,.05)', stroke: RED, w: 2.4 }));
        svg.appendChild(path('M' + (cx - w / 2) + ',' + (cy - h / 2) + ' L' + (cx - w / 2 + o2) + ',' + (cy - h / 2 - o2) + ' L' + (cx + w / 2 + o2) + ',' + (cy - h / 2 - o2) + ' L' + (cx + w / 2) + ',' + (cy - h / 2), { stroke: RED, w: 2.4, fill: 'none' }));
        svg.appendChild(path('M' + (cx + w / 2) + ',' + (cy - h / 2) + ' L' + (cx + w / 2 + o2) + ',' + (cy - h / 2 - o2) + ' L' + (cx + w / 2 + o2) + ',' + (cy + h / 2 - o2) + ' L' + (cx + w / 2) + ',' + (cy + h / 2), { stroke: RED, w: 2.4, fill: 'none' }));
        svg.appendChild(line(cx + w / 2 + o2, cy - h / 2 - o2, cx + w / 2 + o2, cy + h / 2 - o2, { stroke: RED, w: 2, opacity: .55 }));
      }
    }
    function drawFig(){
      var svg = $('#fig-svg'); if (!svg) return;
      var v = view(svg, 1200), W = v.W, H = v.H;
      var o = OBJ[ST.k], cy = Math.round(H * 0.30);
      svg.appendChild(txt(180, cy - 150, '实物', { size: 20, fill: INK3, num: false }));
      svg.appendChild(txt(520, cy - 150, '几何体', { size: 20, fill: INK3, num: false }));
      svg.appendChild(rect(70, cy - 116, 220, 232, { rx: 12, fill: 'rgba(255,250,238,.55)', stroke: 'rgba(185,155,107,.35)', w: 1.2, dash: '5 5' }));
      drawObj(zoomGroup(svg, 180, cy, 1.05), ST.k, 180, cy);
      svg.appendChild(txt(180, cy + 158, o.t, { size: 24, fill: INK, weight: 600 }));
      svg.appendChild(line(320, cy, 402, cy, { stroke: BRZ, w: 2 }));
      svg.appendChild(path('M386,' + (cy - 10) + ' L404,' + cy + ' L386,' + (cy + 10), { stroke: BRZ, w: 2, fill: 'none' }));
      svg.appendChild(txt(362, cy - 26, '抽象', { size: 18, fill: INK3, num: false }));
      drawSolid(zoomGroup(svg, 520, cy, 1.0), ST.k, 520, cy);
      svg.appendChild(txt(520, cy + 158, o.s, { size: 32, fill: RED, weight: 700, num: false }));
      var x = 700;
      svg.appendChild(rect(x - 24, cy - 122, W - x + 8, 250, { rx: 12, fill: 'rgba(169,121,63,.06)', stroke: 'rgba(169,121,63,.22)', w: 1 }));
      svg.appendChild(txt(x + 4, cy - 60, o.s, { size: 40, fill: RED, anchor: 'start', num: false, weight: 700 }));
      svg.appendChild(txt(x + 128, cy - 62, '（' + o.t + '的几何形状）', { size: 18, fill: INK3, anchor: 'start', num: false }));
      svg.appendChild(txt(x + 4, cy - 8, '面：' + o.f, { size: 21, fill: INK2, anchor: 'start', num: false }));
      svg.appendChild(txt(x + 4, cy + 38, '棱：' + o.e, { size: 21, fill: INK2, anchor: 'start', num: false }));
      svg.appendChild(txt(x + 4, cy + 84, '顶点：' + o.v, { size: 21, fill: INK2, anchor: 'start', num: false }));
      svg.appendChild(txt(x + 4, cy + 108, o.note, { size: 18, fill: INK3, anchor: 'start', num: false }));
      /* 立体 / 平面 */
      var by = cy + 196;
      svg.appendChild(rect(70, by, W - 140, 84, { rx: 10, fill: 'rgba(169,121,63,.07)', stroke: 'rgba(169,121,63,.26)', w: 1 }));
      svg.appendChild(txt(92, by + 33, '立体图形：各部分不在同一平面内（球、圆柱、圆锥、正方体、长方体）。', { size: 19, fill: INK2, anchor: 'start', num: false }));
      svg.appendChild(txt(92, by + 65, '平面图形：各部分都在同一平面内（直线、射线、角、三角形、平行四边形、梯形、圆）。', { size: 19, fill: INK2, anchor: 'start', num: false }));
      /* 点动成线 · 线动成面 · 面动成体 */
      var sy = by + 108, sh = Math.max(90, H - sy - 16);
      [0, 1, 2].forEach(function(i){
        var cw = (W - 140 - 24) / 3, bx = 70 + i * (cw + 12);
        svg.appendChild(rect(bx, sy, cw, sh, { rx: 10, fill: 'rgba(255,250,238,.5)', stroke: 'rgba(185,155,107,.26)', w: 1 }));
        var cx0 = bx + 34, cy0 = sy + sh / 2;
        if (i === 0) {
          [0, 1, 2, 3].forEach(function(k){ svg.appendChild(circle(cx0 + k * 13, cy0, 3.2, { fill: RED, stroke: 'none', opacity: .35 + k * 0.2 })); });
          seg(svg, cx0 + 56, cy0, cx0 + 120, cy0, { color: RED, w: 3 });
          arrowEnd(svg, cx0 + 56, cy0, cx0 + 126, cy0, RED, 2.6);
        } else if (i === 1) {
          seg(svg, cx0, cy0 - 26, cx0, cy0 + 26, { color: RED, w: 3 });
          [0, 1, 2, 3].forEach(function(k){ seg(svg, cx0 + 8 + k * 10, cy0 - 26, cx0 + 30 + k * 10, cy0 + 26, { color: RED, w: 1.2, dash: '4 4' }); });
          svg.appendChild(path('M' + (cx0 + 8) + ',' + (cy0 - 26) + ' L' + (cx0 + 30) + ',' + (cy0 + 26), { stroke: BRZ, w: 1.6, dash: '5 4', opacity: .7, fill: 'none' }));
        } else {
          svg.appendChild(rect(cx0, cy0 - 24, 12, 48, { rx: 2, fill: 'rgba(168,64,45,.12)', stroke: RED, w: 2 }));
          arrowEnd(svg, cx0 + 22, cy0, cx0 + 52, cy0, BRZ, 2.2);
          svg.appendChild(el('ellipse', { cx: cx0 + 88, cy: cy0 - 22, rx: 28, ry: 9, fill: 'none', stroke: RED, 'stroke-width': 2.2 }));
          svg.appendChild(el('ellipse', { cx: cx0 + 88, cy: cy0 + 22, rx: 28, ry: 9, fill: 'none', stroke: RED, 'stroke-width': 2.2 }));
          svg.appendChild(line(cx0 + 60, cy0 - 22, cx0 + 60, cy0 + 22, { stroke: RED, w: 2.2 }));
          svg.appendChild(line(cx0 + 116, cy0 - 22, cx0 + 116, cy0 + 22, { stroke: RED, w: 2.2 }));
        }
        svg.appendChild(txt(bx + 170, cy0 - 6, ['点动成线', '线动成面', '面动成体'][i], { size: 22, fill: INK, anchor: 'start', num: false, weight: 700 }));
        svg.appendChild(txt(bx + 170, cy0 + 26, ['笔尖移动留下笔迹', '雨刷摆动扫出扇面', '长方形旋转得到圆柱'][i], { size: 17, fill: INK3, anchor: 'start', num: false }));
      });
      var sub = $('#fig-sub'); if (sub) sub.textContent = '当前：' + o.t + ' → ' + o.s;
      var ft = $('#fig-foot'); if (ft) ft.textContent = '不考虑颜色、材质，只留下形状与大小——' + o.t + '抽象成' + o.s + '。';
    }
    function drawEx(){
      var svg = $('#ex-svg'); if (!svg) return;
      var v = view(svg, 1200), W = v.W, H = v.H;
      var items = [['球', '0 棱 · 0 顶点'], ['圆柱', '0 顶点'], ['圆锥', '1 顶点'], ['正方体', '12 棱 · 8 顶点']];
      items.forEach(function(it, i){
        var cx = 150 + i * 250, cy = Math.round(H * 0.40);
        drawSolid(zoomGroup(svg, cx, cy, 0.52), [0, 1, 2, 3][i], cx, cy);
        svg.appendChild(txt(cx, H - 26, it[0], { size: 19, fill: INK, weight: 600, num: false }));
        svg.appendChild(txt(cx, H - 4, it[1], { size: 15, fill: INK3, num: false }));
      });
    }
    function initChips(){
      buildChips('#fig-chips', OBJ.map(function(o){ return o.t; }), ST.k, function(k){ ST.k = k; drawFig(); barAll(); });
    }
"""

LESSON = {
    'no': '1', 'title': '几何图形', 'short': '几何图形',
    'tabs': TABS, 'pages': [P0, P1, P2, P3, P4, P5], 'js': JS,
}
