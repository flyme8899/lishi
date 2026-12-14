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
    /* ---- 立体感小件：渐变 / 投影 / 多边形（左实物贴近真实，右几何体保持单色抽象） ---- */
    var _uid = 0;
    function grad(svg, stops, o){
      o = o || {};
      var id = 'mg' + (++_uid), defs = el('defs', {}), g;
      if (o.radial) {
        g = el('radialGradient', { id: id, cx: o.cx == null ? .38 : o.cx, cy: o.cy == null ? .32 : o.cy,
          r: o.r == null ? .85 : o.r, fx: o.cx == null ? .30 : o.cx, fy: o.cy == null ? .26 : o.cy });
      } else {
        g = el('linearGradient', { id: id, x1: o.x1 || 0, y1: o.y1 || 0, x2: o.x2 == null ? 1 : o.x2, y2: o.y2 || 0 });
      }
      stops.forEach(function(st){
        var a = { offset: st[0], 'stop-color': st[1] };
        if (st[2] != null) a['stop-opacity'] = st[2];
        g.appendChild(el('stop', a));
      });
      defs.appendChild(g); svg.appendChild(defs);
      return 'url(#' + id + ')';
    }
    function groundShadow(svg, cx, cy, rx){
      svg.appendChild(el('ellipse', { cx: cx + rx * .08, cy: cy, rx: rx, ry: rx * .15, fill: 'rgba(96,64,32,.13)' }));
      svg.appendChild(el('ellipse', { cx: cx + rx * .05, cy: cy, rx: rx * .68, ry: rx * .10, fill: 'rgba(96,64,32,.12)' }));
    }
    function poly(svg, pts, fill, stroke, w, opacity){
      var d = 'M' + pts.map(function(q){ return q[0].toFixed(1) + ',' + q[1].toFixed(1); }).join(' L') + ' Z';
      var e = path(d, { fill: fill || 'none', stroke: stroke || 'none', w: w || 2, opacity: opacity });
      e.setAttribute('stroke-linejoin', 'round');
      svg.appendChild(e); return e;
    }
    function clipTo(svg, shapeEl){
      var id = 'mc' + (++_uid), defs = el('defs', {}), cp = el('clipPath', { id: id });
      cp.appendChild(shapeEl); defs.appendChild(cp); svg.appendChild(defs);
      var g = el('g', { 'clip-path': 'url(#' + id + ')' });
      svg.appendChild(g); return g;
    }
    /* 圆柱/圆锥底圆：后半弧虚线（看不见），前半弧实线 */
    function baseArcs(svg, cx, cy, rx, ry, color, w){
      svg.appendChild(path('M' + (cx - rx) + ',' + cy + ' A' + rx + ',' + ry + ' 0 0 1 ' + (cx + rx) + ',' + cy,
        { stroke: color, w: w * .62, dash: '5 5', opacity: .55, fill: 'none' }));
      svg.appendChild(path('M' + (cx - rx) + ',' + cy + ' A' + rx + ',' + ry + ' 0 0 0 ' + (cx + rx) + ',' + cy,
        { stroke: color, w: w, fill: 'none' }));
    }
    function drawObj(svg, k, cx, cy){
      if (k === 0) { /* 篮球：皮面渐变 + 四道球缝 + 高光 */
        groundShadow(svg, cx, cy + 54, 50);
        var bg = grad(svg, [[0, '#F0B27E'], [.45, '#D97F45'], [.82, '#B85A2C'], [1, '#8F3F1E']], { radial: 1 });
        svg.appendChild(circle(cx, cy, 52, { fill: bg, stroke: '#7A3418', w: 2.2 }));
        var cg = clipTo(svg, el('circle', { cx: cx, cy: cy, r: 52 }));
        var seam = { stroke: '#5E2A14', w: 2.1, fill: 'none', opacity: .85 };
        cg.appendChild(path('M' + (cx - 52) + ',' + cy + ' Q' + cx + ',' + (cy + 16) + ' ' + (cx + 52) + ',' + cy, seam));
        cg.appendChild(path('M' + cx + ',' + (cy - 52) + ' Q' + (cx + 15) + ',' + cy + ' ' + cx + ',' + (cy + 52), seam));
        cg.appendChild(path('M' + (cx - 40) + ',' + (cy - 40) + ' Q' + (cx - 13) + ',' + cy + ' ' + (cx - 40) + ',' + (cy + 40), seam));
        cg.appendChild(path('M' + (cx + 40) + ',' + (cy - 40) + ' Q' + (cx + 13) + ',' + cy + ' ' + (cx + 40) + ',' + (cy + 40), seam));
        var hl = el('ellipse', { cx: cx - 20, cy: cy - 26, rx: 17, ry: 9, fill: 'rgba(255,244,220,.5)',
          transform: 'rotate(-28 ' + (cx - 20) + ' ' + (cy - 26) + ')' });
        cg.appendChild(hl);
      } else if (k === 1) { /* 易拉罐：金属渐变 + 罐盖拉环 + 标签带 + 收口底 */
        groundShadow(svg, cx, cy + 56, 44);
        var bodyD = 'M' + (cx - 37) + ',' + (cy - 44) + ' L' + (cx - 42) + ',' + (cy + 42) +
          ' A42,11 0 0 0 ' + (cx + 42) + ',' + (cy + 42) + ' L' + (cx + 37) + ',' + (cy - 44) + ' Z';
        var metal = grad(svg, [[0, '#B9B0A0'], [.16, '#E9E2D2'], [.34, '#FBF7EC'], [.55, '#D8CFBB'], [.8, '#A99E88'], [1, '#8E8471']]);
        svg.appendChild(path(bodyD, { fill: metal, stroke: '#7C7260', w: 2 }));
        var cg1 = clipTo(svg, el('path', { d: bodyD }));
        cg1.appendChild(rect(cx - 44, cy - 16, 88, 40, { fill: 'rgba(168,64,45,.88)' }));
        cg1.appendChild(rect(cx - 44, cy - 16, 88, 5, { fill: 'rgba(244,231,202,.9)' }));
        cg1.appendChild(rect(cx - 44, cy + 19, 88, 5, { fill: 'rgba(244,231,202,.9)' }));
        cg1.appendChild(rect(cx - 44, cy - 2, 88, 9, { fill: 'rgba(251,245,232,.35)' }));
        cg1.appendChild(rect(cx - 24, cy - 46, 11, 102, { fill: 'rgba(255,255,255,.38)' }));
        cg1.appendChild(rect(cx + 24, cy - 46, 15, 102, { fill: 'rgba(70,58,40,.16)' }));
        svg.appendChild(el('ellipse', { cx: cx, cy: cy - 44, rx: 37, ry: 11, fill: '#E7DFCE', stroke: '#7C7260', 'stroke-width': 2 }));
        svg.appendChild(el('ellipse', { cx: cx, cy: cy - 44, rx: 29, ry: 8, fill: 'none', stroke: '#A79B84', 'stroke-width': 1.6 }));
        svg.appendChild(el('ellipse', { cx: cx + 3, cy: cy - 44, rx: 9, ry: 3.6, fill: '#CFC5AE', stroke: '#7C7260', 'stroke-width': 1.4 }));
        svg.appendChild(circle(cx - 4, cy - 44, 2.6, { fill: '#8E8471', stroke: '#6E6453', w: 1 }));
        svg.appendChild(path('M' + (cx - 42) + ',' + (cy + 42) + ' A42,11 0 0 0 ' + (cx + 42) + ',' + (cy + 42),
          { stroke: '#7C7260', w: 2, fill: 'none' }));
      } else if (k === 2) { /* 交通锥：截顶锥身 + 反光带 + 方形底座 */
        groundShadow(svg, cx, cy + 56, 54);
        poly(svg, [[cx - 54, cy + 54], [cx + 54, cy + 54], [cx + 46, cy + 40], [cx - 46, cy + 40]], '#8A4A2A', '#6E3520', 1.8);
        poly(svg, [[cx - 46, cy + 40], [cx + 46, cy + 40], [cx + 40, cy + 34], [cx - 40, cy + 34]], '#B85A2C', 'none');
        var coneD = 'M' + (cx - 9) + ',' + (cy - 54) + ' L' + (cx + 9) + ',' + (cy - 54) +
          ' L' + (cx + 38) + ',' + (cy + 40) + ' A38,9 0 0 1 ' + (cx - 38) + ',' + (cy + 40) + ' Z';
        var og = grad(svg, [[0, '#C96F3B'], [.3, '#EE9A5C'], [.55, '#E07F42'], [1, '#A34E24']]);
        svg.appendChild(path(coneD, { fill: og, stroke: '#8F3F1E', w: 2 }));
        var cg2 = clipTo(svg, el('path', { d: coneD }));
        poly(cg2, [[cx - 21, cy - 12], [cx + 21, cy - 12], [cx + 28, cy + 14], [cx - 28, cy + 14]], 'rgba(250,246,236,.94)', 'none');
        poly(cg2, [[cx + 6, cy - 54], [cx + 38, cy + 40], [cx + 18, cy + 40], [cx - 2, cy - 54]], 'rgba(110,50,20,.18)', 'none');
        cg2.appendChild(rect(cx - 20, cy - 54, 8, 96, { fill: 'rgba(255,240,214,.30)' }));
        svg.appendChild(el('ellipse', { cx: cx, cy: cy - 54, rx: 9, ry: 3.2, fill: '#7A3418', stroke: '#8F3F1E', 'stroke-width': 1.4 }));
      } else if (k === 3) { /* 魔方：三面贴纸网格，顶面最亮、侧面最暗 */
        groundShadow(svg, cx + 4, cy + 46, 56);
        var s = 78, dx = 30, dy = -22, x0 = cx - (s + dx) / 2, y0 = cy - (s + dy) / 2;
        var F = [[x0, y0], [x0 + s, y0], [x0 + s, y0 + s], [x0, y0 + s]];
        var T = [[x0, y0], [x0 + dx, y0 + dy], [x0 + s + dx, y0 + dy], [x0 + s, y0]];
        var R = [[x0 + s, y0], [x0 + s + dx, y0 + dy], [x0 + s + dx, y0 + s + dy], [x0 + s, y0 + s]];
        var colsF = ['#C25A44', '#EFE3C8', '#3E6B5B', '#D9A441', '#A8402D', '#4A7186', '#EFE3C8', '#3E6B5B', '#C25A44'];
        var colsT = ['#EFE3C8', '#D9A441', '#C25A44', '#4A7186', '#EFE3C8', '#3E6B5B', '#D9A441', '#C25A44', '#EFE3C8'];
        var colsR = ['#33586B', '#8F3F1E', '#B98A35', '#2F5547', '#CFC0A0', '#8F3F1E', '#33586B', '#B98A35', '#2F5547'];
        function face(quad, cols){
          poly(svg, quad, '#2E2A24', '#2E2A24', 2);
          function P(u, v){
            var top = [quad[0][0] + (quad[3][0] - quad[0][0]) * u, quad[0][1] + (quad[3][1] - quad[0][1]) * u];
            var bot = [quad[1][0] + (quad[2][0] - quad[1][0]) * u, quad[1][1] + (quad[2][1] - quad[1][1]) * u];
            return [top[0] + (bot[0] - top[0]) * v, top[1] + (bot[1] - top[1]) * v];
          }
          for (var i = 0; i < 3; i++) for (var j = 0; j < 3; j++) {
            var a = .045 + i / 3, b = (i + 1) / 3 - .045, c = .045 + j / 3, d = (j + 1) / 3 - .045;
            poly(svg, [P(c, a), P(c, b), P(d, b), P(d, a)], cols[i * 3 + j], 'none');
          }
        }
        face(T, colsT); face(R, colsR); face(F, colsF);
      } else { /* 书本：封面 + 书脊 + 顶/侧页块的页纹 */
        groundShadow(svg, cx + 4, cy + 54, 56);
        var w = 86, h = 98, bx = cx - 52, by = cy - 43, px = 18, py = -12;
        poly(svg, [[bx, by], [bx + px, by + py], [bx + w + px, by + py], [bx + w, by]], '#F3EAD2', BRZ, 1.8);
        poly(svg, [[bx + w, by], [bx + w + px, by + py], [bx + w + px, by + h + py], [bx + w, by + h]], '#EADFC4', BRZ, 1.8);
        [0.25, 0.5, 0.75].forEach(function(t){
          svg.appendChild(line(bx + w + px * t, by + py * t, bx + w + px * t, by + h + py * t, { stroke: 'rgba(169,121,63,.45)', w: 1.1 }));
          svg.appendChild(line(bx + px * t, by + py * t, bx + w + px * t, by + py * t, { stroke: 'rgba(169,121,63,.4)', w: 1.1 }));
        });
        var coverG = grad(svg, [[0, '#4E7D6B'], [.5, '#3E6B5B'], [1, '#2F5547']]);
        svg.appendChild(rect(bx, by, w, h, { rx: 3, fill: coverG, stroke: '#24443A', w: 2.2 }));
        svg.appendChild(rect(bx, by, 10, h, { fill: 'rgba(20,40,32,.35)' }));
        svg.appendChild(line(bx + 10, by, bx + 10, by + h, { stroke: 'rgba(244,231,202,.5)', w: 1.2 }));
        svg.appendChild(rect(bx + 22, by + 16, 42, 30, { fill: 'none', stroke: 'rgba(217,180,110,.85)', w: 1.6 }));
        [0, 1].forEach(function(i){
          svg.appendChild(line(bx + 29, by + 27 + i * 11, bx + 57, by + 27 + i * 11, { stroke: 'rgba(244,231,202,.9)', w: 3, cap: 'round' }));
        });
        svg.appendChild(line(bx + 22, by + h - 18, bx + 64, by + h - 18, { stroke: 'rgba(244,231,202,.55)', w: 2, cap: 'round' }));
      }
    }
    function drawSolid(svg, k, cx, cy){
      /* 抽象几何体：单色红，靠明暗分面；看不见的棱/弧用虚线 */
      if (k === 0) {
        groundShadow(svg, cx, cy + 66, 54);
        var sg = grad(svg, [[0, '#FFF6E6'], [.35, '#F2D9C4'], [.72, '#DFA98C'], [1, '#C07A5A']], { radial: 1 });
        svg.appendChild(circle(cx, cy, 62, { fill: sg, stroke: RED, w: 2.6 }));
        svg.appendChild(path('M' + (cx - 62) + ',' + cy + ' A62,22 0 0 1 ' + (cx + 62) + ',' + cy,
          { stroke: RED, w: 1.5, dash: '6 5', opacity: .55, fill: 'none' }));
        svg.appendChild(path('M' + (cx - 62) + ',' + cy + ' A62,22 0 0 0 ' + (cx + 62) + ',' + cy,
          { stroke: RED, w: 1.9, opacity: .85, fill: 'none' }));
        svg.appendChild(path('M' + cx + ',' + (cy - 62) + ' A22,62 0 0 0 ' + cx + ',' + (cy + 62),
          { stroke: RED, w: 1.4, dash: '4 6', opacity: .45, fill: 'none' }));
        svg.appendChild(path('M' + cx + ',' + (cy - 62) + ' A22,62 0 0 1 ' + cx + ',' + (cy + 62),
          { stroke: RED, w: 1.7, opacity: .7, fill: 'none' }));
        svg.appendChild(el('ellipse', { cx: cx - 24, cy: cy - 30, rx: 15, ry: 8, fill: 'rgba(255,255,255,.55)',
          transform: 'rotate(-28 ' + (cx - 24) + ' ' + (cy - 30) + ')' }));
      } else if (k === 1) {
        groundShadow(svg, cx, cy + 82, 52);
        var cg = grad(svg, [[0, '#A8402D', .34], [.2, '#A8402D', .10], [.42, '#A8402D', .04], [.72, '#A8402D', .18], [1, '#A8402D', .40]]);
        svg.appendChild(path('M' + (cx - 56) + ',' + (cy - 62) + ' L' + (cx - 56) + ',' + (cy + 62) +
          ' A56,16 0 0 0 ' + (cx + 56) + ',' + (cy + 62) + ' L' + (cx + 56) + ',' + (cy - 62) + ' Z',
          { fill: cg, stroke: 'none' }));
        svg.appendChild(line(cx - 56, cy - 62, cx - 56, cy + 62, { stroke: RED, w: 2.4 }));
        svg.appendChild(line(cx + 56, cy - 62, cx + 56, cy + 62, { stroke: RED, w: 2.4 }));
        baseArcs(svg, cx, cy + 62, 56, 16, RED, 2.4);
        svg.appendChild(el('ellipse', { cx: cx, cy: cy - 62, rx: 56, ry: 16, fill: 'rgba(255,246,230,.85)', stroke: RED, 'stroke-width': 2.4 }));
      } else if (k === 2) {
        groundShadow(svg, cx, cy + 82, 54);
        svg.appendChild(el('ellipse', { cx: cx, cy: cy + 62, rx: 58, ry: 16, fill: 'rgba(168,64,45,.16)', stroke: 'none' }));
        var kg = grad(svg, [[0, '#A8402D', .30], [.28, '#A8402D', .07], [.55, '#A8402D', .14], [1, '#A8402D', .42]]);
        svg.appendChild(path('M' + cx + ',' + (cy - 78) + ' L' + (cx + 58) + ',' + (cy + 62) +
          ' A58,16 0 0 1 ' + (cx - 58) + ',' + (cy + 62) + ' Z', { fill: kg, stroke: 'none' }));
        poly(svg, [[cx - 7, cy - 60], [cx - 32, cy + 52], [cx - 17, cy + 56], [cx + 3, cy - 52]], 'rgba(255,246,230,.35)', 'none');
        svg.appendChild(line(cx, cy - 78, cx - 58, cy + 62, { stroke: RED, w: 2.4 }));
        svg.appendChild(line(cx, cy - 78, cx + 58, cy + 62, { stroke: RED, w: 2.4 }));
        baseArcs(svg, cx, cy + 62, 58, 16, RED, 2.4);
        svg.appendChild(circle(cx, cy - 78, 3.4, { fill: RED, stroke: '#FFFCF4', w: 1.4 }));
      } else {
        var w2 = k === 3 ? 92 : 118, h2 = k === 3 ? 92 : 74, dx2 = 34, dy2 = -24;
        var x0 = cx - (w2 + dx2) / 2, y0 = cy - (h2 + dy2) / 2;
        groundShadow(svg, cx + 4, y0 + h2 + 12, (w2 + dx2) * .44);
        poly(svg, [[x0, y0], [x0 + dx2, y0 + dy2], [x0 + w2 + dx2, y0 + dy2], [x0 + w2, y0]], 'rgba(255,246,230,.9)', 'none');
        poly(svg, [[x0 + w2, y0], [x0 + w2 + dx2, y0 + dy2], [x0 + w2 + dx2, y0 + h2 + dy2], [x0 + w2, y0 + h2]], 'rgba(168,64,45,.26)', 'none');
        var fg = grad(svg, [[0, '#A8402D', .05], [1, '#A8402D', .16]], { x2: .4, y2: 1 });
        svg.appendChild(rect(x0, y0, w2, h2, { fill: fg, stroke: 'none' }));
        /* 被遮住的三条棱：虚线透视，方便数 12 条棱 */
        var hid = { stroke: RED, w: 1.5, dash: '5 5', opacity: .5 };
        svg.appendChild(line(x0, y0 + h2, x0 + dx2, y0 + h2 + dy2, hid));
        svg.appendChild(line(x0 + dx2, y0 + dy2, x0 + dx2, y0 + h2 + dy2, hid));
        svg.appendChild(line(x0 + dx2, y0 + h2 + dy2, x0 + w2 + dx2, y0 + h2 + dy2, hid));
        poly(svg, [[x0, y0], [x0 + dx2, y0 + dy2], [x0 + w2 + dx2, y0 + dy2], [x0 + w2, y0]], 'none', RED, 2.4);
        poly(svg, [[x0 + w2, y0], [x0 + w2 + dx2, y0 + dy2], [x0 + w2 + dx2, y0 + h2 + dy2], [x0 + w2, y0 + h2]], 'none', RED, 2.4);
        svg.appendChild(rect(x0, y0, w2, h2, { fill: 'none', stroke: RED, w: 2.4 }));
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
          svg.appendChild(path('M' + (cx0 + 60) + ',' + (cy0 - 22) + ' L' + (cx0 + 60) + ',' + (cy0 + 22) +
            ' A28,9 0 0 0 ' + (cx0 + 116) + ',' + (cy0 + 22) + ' L' + (cx0 + 116) + ',' + (cy0 - 22) + ' Z',
            { fill: 'rgba(168,64,45,.10)', stroke: 'none' }));
          svg.appendChild(line(cx0 + 60, cy0 - 22, cx0 + 60, cy0 + 22, { stroke: RED, w: 2.2 }));
          svg.appendChild(line(cx0 + 116, cy0 - 22, cx0 + 116, cy0 + 22, { stroke: RED, w: 2.2 }));
          baseArcs(svg, cx0 + 88, cy0 + 22, 28, 9, RED, 2.2);
          svg.appendChild(el('ellipse', { cx: cx0 + 88, cy: cy0 - 22, rx: 28, ry: 9, fill: 'rgba(255,246,230,.85)', stroke: RED, 'stroke-width': 2.2 }));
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
