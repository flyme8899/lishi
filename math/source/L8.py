# -*- coding: utf-8 -*-
from common import *

TABS = ['导入', '探究', '例题', '归纳', '练习', '小测']

P0 = page(0, cover('8', '余角和<em>补角</em>',
    '两个角拼在一起，正好凑成一个直角，就说它们互为余角；正好凑成一个平角，就说它们互为补角。',
    '本课理解余角与补角的概念，掌握“同角或等角的余角相等、补角相等”，并会用它说理、列方程求角。',
    [('2', '个概念<br>互余 · 互补'), ('2', '条性质<br>同角等角的余（补）角相等'), ('4', '题小测<br>25 分一题，即时判分')],
    [(1, '开始：拼一拼'), (4, '练习：四道题'), (5, '小测：当堂检测')],
    '台球碰到桌边反弹，入射角与反射角相等——这也是余角的应用。',
    ['互余', '互补', '同角等角']), on=True)

P1 = page(1, bar('余角和补角', '凑成直角是互余，凑成平角是互补',
                 ['6.8 节 · <b>余角 · 补角</b>', '切换互余/互补']) + '''
  <div class="stage-grid">
    <div class="card">
      <div class="card-head"><h3>∠1 与∠2 的和是多少</h3>
        <div class="seg" id="fig-seg"><button data-v="0" class="on">互余（直角）</button><button data-v="1">互补（平角）</button></div></div>
      <svg id="fig-svg" aria-label="余角和补角"></svg>
      <div class="num-chips" id="fig-chips"></div>
      <div class="stage-foot" id="fig-foot">同角或等角的余角相等；同角或等角的补角相等。</div>
    </div>
    <div class="side">
      ''' + card('余角与补角', '两个角之间的关系', law([
        ('·', '两个锐角的和是一个<em>直角</em>，就说这两个角<em>互为余角</em>，简称互余。'),
        ('·', '两个角的和是一个<em>平角</em>，就说这两个角<em>互为补角</em>，简称互补。'),
        ('·', '∠α 的余角＝90°－∠α；∠α 的补角＝180°－∠α。')]),
        '互余、互补都是“两个角”之间的关系，单个角不能说互余。') + '''
      ''' + card('两条性质', '同角或等角', law([
        ('1', '<em>同角或等角的余角相等</em>。'),
        ('2', '<em>同角或等角的补角相等</em>。')]),
        '例：∠AOC＝∠BOD＝Rt∠，则∠AOB 与∠COD 都是∠BOC 的余角，所以∠AOB＝∠COD。') + '''
      ''' + card('三种常见问法', '都是“凑 90° 或 180°”', law([
        ('1', '<em>直接求</em>：∠α＝37°，余角 53°，补角 143°。'),
        ('2', '<em>列方程</em>：补角是余角的 4 倍 → x＝60。'),
        ('3', '<em>说理</em>：同角的余角相等。')])) + '''
    </div>
  </div>''')

P2 = page(2, bar('例题精讲', '先看凑成什么角，再说理或列式',
                 ['6.8 节 · <b>例题</b>', '先做后看']) + '''
  <div class="p7-grid">
    <div class="card">
      <div class="card-head"><h3>例 1　说理：同角的余角相等</h3><span class="sub">教材 6.8 例 1</span></div>
      <div class="law">
        <div class="law-item"><b>题</b><span>∠AOC＝∠BOD＝Rt∠，说明∠AOB＝∠COD。</span></div>
        <div class="law-item"><b>析</b><span>∠AOB＋∠BOC＝90°，∠COD＋∠BOC＝90°。</span></div>
        <div class="law-item"><b>答</b><span>∠AOB 与∠COD 都是∠BOC 的余角，同角的余角相等，所以∠AOB＝∠COD。</span></div>
      </div>
      <div class="note-band">说理要写出“谁和谁凑成 90°（或 180°）”，再点出“同角或等角”这四个字。</div>
      <div class="card-head" style="padding-top:8px;"><h3>例 2　列方程求角</h3><span class="sub">教材 6.8 例 2</span></div>
      <div class="law">
        <div class="law-item"><b>题</b><span>一个角的补角是它的余角的 4 倍，求这个角。</span></div>
        <div class="law-item"><b>解</b><span>设这个角为 x°，则 180－x＝4（90－x）。</span></div>
        <div class="law-item"><b>解</b><span>180－x＝360－4x，3x＝180，<em>x＝60</em>。</span></div>
        <div class="law-item"><b>验</b><span>补角 120°，余角 30°，120＝4×30 ✓。</span></div>
      </div>
      <div class="card-head" style="padding-top:8px;"><h3>例 3　实际应用</h3><span class="sub">台球与方位角</span></div>
      <div class="law">
        <div class="law-item"><b>1</b><span>台球碰边反弹：<em>入射角＝反射角</em>，两角与桌边所成的角互余。</span></div>
        <div class="law-item"><b>2</b><span>方位角：北偏西 30°，与正北方向夹角 30°，与正西方向夹角 60°——互余。</span></div>
      </div>
    </div>
    <div class="side">
      ''' + card('关键一句话', '先看和是 90° 还是 180°', law([
        ('·', '和是 90° → 互余。'),
        ('·', '和是 180° → 互补。')]),
        '互余的两个角都是锐角；互补的两个角不一定都是钝角。') + '''
      ''' + card('易错提醒', '三个常见错', warn([
        ('·', '<b>余角补角混淆</b>：余角凑 90°，补角凑 180°。'),
        ('·', '<b>说“这个角的余角”却按补角算</b>。'),
        ('·', '<b>认为互补的两角一定都是钝角</b>：90°＋90° 也互补。')])) + '''
      ''' + card('方程套路', '三步列式', law([
        ('1', '设所求角为 x°。'),
        ('2', '把余角写成 90－x，补角写成 180－x。'),
        ('3', '按题意列方程，解完检验。')])) + '''
      ''' + card('板书要点', '一块黑板写清楚', warn([
        ('·', '余角：90°－∠α。'),
        ('·', '补角：180°－∠α。'),
        ('·', '同角等角的余（补）角相等。')])) + '''
    </div>
  </div>''')

P3 = page(3, bar('归纳整理', '两个概念、两条性质、三种问法',
                 ['6.8 节 · <b>归纳</b>', '对照检查']) + '''
  <div class="p7-grid">
    <div class="card">
      <div class="card-head"><h3>互余与互补</h3><span class="sub">只差一个 90°</span></div>
      <table class="cmp">
        <tr><th>比较项</th><th>互为余角</th><th>互为补角</th></tr>
        <tr><td>和</td><td>90°</td><td>180°</td></tr>
        <tr><td>图形</td><td>拼成直角</td><td>拼成平角</td></tr>
        <tr><td>求法</td><td>90°－∠α</td><td>180°－∠α</td></tr>
        <tr><td>性质</td><td>同角或等角的余角相等</td><td>同角或等角的补角相等</td></tr>
      </table>
      <div class="card-head" style="padding-top:8px;"><h3>三种问法</h3><span class="sub">对号入座</span></div>
      <div class="law">
        <div class="law-item"><b>1</b><span>直接求：∠α＝37° → 余角 53°，补角 143°。</span></div>
        <div class="law-item"><b>2</b><span>列方程：补角是余角的 4 倍 → 180－x＝4（90－x），x＝60。</span></div>
        <div class="law-item"><b>3</b><span>说理：∠AOC＝∠BOD＝Rt∠ → ∠AOB＝∠COD。</span></div>
      </div>
      <div class="note-band">互余、互补都是“两个角”的关系；说理时必须指出“同角”或“等角”，否则结论不成立。</div>
      <div class="mind" style="margin-top:12px;">
        <div class="row"><div class="lb">两个角</div><div class="boxes">
          <div class="bx">和为 90°<b>互余</b></div><span class="ar">→</span>
          <div class="bx">和为 180°<b>互补</b></div><span class="ar">→</span>
          <div class="bx">同角等角<b>余（补）角相等</b></div></div></div>
      </div>
    </div>
    <div class="side">
      ''' + card('口诀', '背下来不混', law([
        ('·', '余角九十，补角一百八。'),
        ('·', '同角等角，余补都相等。')])) + '''
      ''' + card('三个易错点', '当堂对照', warn([
        ('·', '把余角当补角算。'),
        ('·', '说理时漏掉“同角或等角”。'),
        ('·', '认为互补的两角都是钝角。')])) + '''
      ''' + card('两种常见问法', '考试就考这些', law([
        ('1', '已知一个角，求它的余角、补角。'),
        ('2', '给倍数关系，列方程求角。')])) + '''
    </div>
  </div>''')

P4 = page(4, bar('当堂练习', '四道题，先做后对',
                 ['6.8 节 · <b>练习</b>', '点按钮看答案']) + '''
  <div class="p7-grid">
    <div class="card">
      <div class="card-head"><h3>练一练</h3><span class="sub">先在本子上写，再点开答案</span></div>
      <div style="padding:2px;">
        <div class="qa"><div class="qs"><b>1.</b> 已知∠α＝35°，则它的余角是 ______，补角是 ______。</div>
          <button class="reveal">点这里看答案</button>
          <div class="ans">55°，145°。余角＝90°－35°＝55°，补角＝180°－35°＝145°。</div></div>
        <div class="qa"><div class="qs"><b>2.</b> 下列说法正确的是（　　）<br>A. 一个角的余角一定是锐角　B. 一个角的补角一定是钝角<br>C. 两个角互补，则这两个角都是钝角　D. 互余的两个角一定相等</div>
          <button class="reveal">点这里看答案</button>
          <div class="ans">A。余角是 90° 减去一个锐角，仍是锐角；90°＋90° 也互补，所以补角不一定是钝角。</div></div>
        <div class="qa"><div class="qs"><b>3.</b> 一个角的补角是它的 3 倍，求这个角。</div>
          <button class="reveal">点这里看答案</button>
          <div class="ans">45°。设这个角为 x°，则 180－x＝3x，4x＝180，x＝45。</div></div>
        <div class="qa"><div class="qs"><b>4.</b> ∠1 与∠2 互余，∠1 与∠3 互余，则∠2 与∠3 有什么关系？为什么？</div>
          <button class="reveal">点这里看答案</button>
          <div class="ans">∠2＝∠3。因为它们都是∠1 的余角，同角的余角相等。</div></div>
      </div>
    </div>
    <div class="side">
      ''' + card('做题顺序', '三步走', law([
        ('1', '先看“和是 90° 还是 180°”。'),
        ('2', '再写 90°－x 或 180°－x。'),
        ('3', '最后列式或说理。')])) + '''
      ''' + card('被问到的“为什么”', '说理要完整', law([
        ('·', '为什么同角的余角相等？因为都等于 90° 减去同一个角。'),
        ('·', '为什么方位角互余？北偏西 30° 与正西方向夹角 60°，30＋60＝90。')])) + '''
      ''' + card('动笔提示', '写答案要规范', warn([
        ('·', '说理要写“因为…所以…”。'),
        ('·', '方程解完要检验。'),
        ('·', '角度后面带“°”。')])) + '''
    </div>
  </div>''')

P5 = page(5, bar('课堂小测', '四道题，25 分一题，点选项即时判分',
                 ['6.8 节 · <b>小测</b>', '错题当场回看']) + quiz_page(
    [('互余与互补', '6.8'), ('求余角补角', '6.8'), ('同角等角', '6.8'), ('列方程求角', '6.8')],
    ['先独立作答，<b>再</b>看解析；错题回到第 2 页切换互余/互补再看一遍。',
     '本课最容易错的是<b>余角与补角混淆</b>。',
     '点“上一题/下一题”切换，答题卡上的圆点会显示对错。'],
    ['概念混淆：回看第 4 页对比表第一行。',
     '求值错：回看第 2 页例 1 的算式。',
     '方程错：回看第 3 页例 2 的解法。']))

JS = r"""
    /* ================= 6.8 余角和补角 ================= */
    var QUIZ = [
      { kp: '6.8 余角', stem: '∠α＝35°，则∠α 的余角是（　）', opts: ['45°', '55°', '145°', '155°'], ans: 1, exp: '余角＝90°－35°＝55°；补角才是 180°－35°＝145°。' },
      { kp: '6.8 补角', stem: '一个角的补角是它的余角的 4 倍，这个角是（　）', opts: ['30°', '45°', '60°', '75°'], ans: 2, exp: '设这个角为 x°，则 180－x＝4（90－x），解得 x＝60。检验：补角 120°，余角 30°，120＝4×30。' },
      { kp: '6.8 同角余角', stem: '∠1 与∠2 互余，∠1 与∠3 互余，则（　）', opts: ['∠2＞∠3', '∠2＝∠3', '∠2＜∠3', '无法确定'], ans: 1, exp: '∠2 与∠3 都是∠1 的余角，同角的余角相等，所以∠2＝∠3。' },
      { kp: '6.8 补角计算', stem: '一个角的补角是它的 3 倍，这个角是（　）', opts: ['30°', '45°', '60°', '90°'], ans: 1, exp: '设这个角为 x°，则 180－x＝3x，4x＝180，x＝45。' }
    ];
    var ANG = [25.5, 30, 45, 60];
    ST.comp = 0;
    function drawFig(){
      var svg = $('#fig-svg'); if (!svg) return;
      var v = view(svg, 1200), W = v.W, H = v.H;
      var comp = ST.comp === 0, tot = comp ? 90 : 180;
      var a = ANG[ST.k], b = Math.round((tot - a) * 10) / 10;
      var cx = Math.round(W * 0.40), cy = Math.round(H * 0.80), R = Math.round(Math.min(comp ? H * 0.58 : H * 0.50, W * 0.34));
      var pb = pt(cx, cy, R, a), pc = pt(cx, cy, R, tot);
      /* 两条射线与“整角”另一边 */
      seg(svg, cx, cy, cx + R, cy, { color: INK, w: 3.2 });
      seg(svg, cx, cy, pb.x, pb.y, { color: RED, w: 3.6 });
      seg(svg, cx, cy, pc.x, pc.y, { color: JADE, w: 3, dash: comp ? '9 6' : '' });
      dotP(svg, cx, cy, 'O', -12, 34, INK);
      svg.appendChild(txt(cx + R - 22, cy + 34, 'A', { size: 22, fill: INK, weight: 600 }));
      svg.appendChild(txt(pb.x + 14, pb.y - 16, 'B', { size: 22, fill: RED, weight: 600 }));
      svg.appendChild(txt(pc.x + 16, pc.y - 12, 'C', { size: 22, fill: JADE, weight: 600 }));
      if (comp) rightMark(svg, cx, cy, 1, -1, 28);
      /* 角弧 */
      svg.appendChild(path(arcD(cx, cy, 104, 0, a), { stroke: RED, w: 2.2, fill: 'none' }));
      svg.appendChild(path(arcD(cx, cy, 104, a, tot), { stroke: JADE, w: 2.2, fill: 'none' }));
      var m1 = pt(cx, cy, 138, a / 2), m2 = pt(cx, cy, 138, (a + tot) / 2);
      svg.appendChild(txt(m1.x + 16, m1.y + 6, '∠1', { size: 19, fill: RED, num: false }));
      svg.appendChild(txt(m2.x + 10, m2.y + 6, '∠2', { size: 19, fill: JADE, num: false }));
      svg.appendChild(txt(m1.x + 16, m1.y + 34, a + '°', { size: 18, fill: RED, num: false }));
      svg.appendChild(txt(m2.x + 10, m2.y + 34, b + '°', { size: 18, fill: JADE, num: false }));
      /* 结论卡 */
      var bx = Math.round(W * 0.58), by = Math.round(H * 0.16);
      svg.appendChild(rect(bx, by, W - bx - 50, 240, { rx: 12, fill: 'rgba(255,250,238,.92)', stroke: 'rgba(168,64,45,.28)', w: 1.2 }));
      svg.appendChild(txt(bx + 26, by + 44, comp ? '∠1＋∠2＝90°' : '∠1＋∠2＝180°', { size: 26, fill: RED, anchor: 'start', num: false, weight: 700 }));
      svg.appendChild(txt(bx + 26, by + 90, a + '°＋' + b + '°＝' + tot + '°', { size: 22, fill: INK2, anchor: 'start', num: false }));
      svg.appendChild(txt(bx + 26, by + 140, comp ? '∠1 与∠2 互为余角' : '∠1 与∠2 互为补角', { size: 24, fill: BRZ, anchor: 'start', num: false }));
      svg.appendChild(txt(bx + 26, by + 184, comp ? '∠1 的余角＝90°－∠1' : '∠1 的补角＝180°－∠1', { size: 19, fill: INK3, anchor: 'start', num: false }));
      svg.appendChild(txt(bx + 26, by + 216, '同角或等角的' + (comp ? '余角' : '补角') + '相等', { size: 18, fill: JADE, anchor: 'start', num: false }));
      var sub = $('#fig-sub'); if (sub) sub.textContent = (comp ? '互余：和为 90°' : '互补：和为 180°') + '（∠1＝' + a + '°）';
      var ft = $('#fig-foot'); if (ft) ft.textContent = '同角或等角的' + (comp ? '余角' : '补角') + '相等。';
    }
    function initChips(){
      buildChips('#fig-chips', ['∠1＝25.5°', '∠1＝30°', '∠1＝45°', '∠1＝60°'], ST.k, function(k){ ST.k = k; drawFig(); barAll(); });
      $$('#fig-seg button').forEach(function(b){
        b.addEventListener('click', function(){
          ST.comp = +b.dataset.v;
          $$('#fig-seg button').forEach(function(o){ o.classList.toggle('on', o === b); });
          drawFig(); barAll();
        });
      });
    }
"""

LESSON = {'no': '8', 'title': '余角和补角', 'short': '余角补角',
          'tabs': TABS, 'pages': [P0, P1, P2, P3, P4, P5], 'js': JS}
