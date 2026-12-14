/* 单课课件 · SVG 图示库（教材示意图，480×290 视窗；文字块用 foreignObject 自动换行） */
(function () {
  var G = window.FIGS = {};
  var BLUE = '#2E7FA8', WARM = '#C08A3E', GREEN = '#5E9268', INK = '#33454F', MUTE = '#7E959F', RED = '#C9402C';
  var FONT = "font-family:'PingFang SC','Microsoft YaHei',sans-serif";

  function svg(inner) {
    return '<svg viewBox="0 0 480 290" xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="xMidYMid meet">' + inner + '</svg>';
  }
  function t(x, y, s, o) {
    o = o || {};
    return '<text x="' + x + '" y="' + y + '" font-size="' + (o.fs || 11.5) + '" fill="' + (o.c || INK) +
      '" text-anchor="' + (o.a || 'start') + '" font-weight="' + (o.w || 500) + '" ' + FONT + '>' + s + '</text>';
  }
  function box(x, y, w, h, fill, stroke, rx) {
    return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="' + (rx === undefined ? 6 : rx) +
      '" fill="' + fill + '"' + (stroke ? ' stroke="' + stroke + '" stroke-width="1"' : '') + '/>';
  }
  /* 自动换行的文字卡片 */
  function card(x, y, w, h, title, items, tc) {
    var inner = '<div xmlns="http://www.w3.org/1999/xhtml" style="' + FONT +
      ';box-sizing:border-box;width:100%;height:100%;padding:9px 10px;font-size:10.5px;line-height:1.56;color:' + INK + '">' +
      '<div style="font-size:11.6px;font-weight:700;color:' + (tc || BLUE) + ';margin-bottom:5px">' + title + '</div>' +
      items.map(function (it) {
        var s = (typeof it === 'string') ? it : ('<span style="color:' + (it.c || INK) + '">' + it.s + '</span>');
        return '<div style="margin:0 0 3px">' + s + '</div>';
      }).join('') + '</div>';
    return box(x, y, w, h, '#FFFFFF', '#DDE9F0', 9) +
      '<foreignObject x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '">' + inner + '</foreignObject>';
  }
  /* 底部整行说明（自动换行） */
  function foot(y, s, c) {
    var inner = '<div xmlns="http://www.w3.org/1999/xhtml" style="' + FONT +
      ';box-sizing:border-box;width:100%;padding:0 4px;font-size:10.6px;line-height:1.55;color:' + (c || INK) + '">' + s + '</div>';
    return '<foreignObject x="20" y="' + y + '" width="440" height="34">' + inner + '</foreignObject>';
  }

  /* 1.1 太阳系 */
  G.solar = function () {
    var s = box(0, 0, 480, 290, '#F7FBFD');
    s += '<circle cx="40" cy="150" r="20" fill="#F5B43F"/><circle cx="40" cy="150" r="27" fill="none" stroke="#F0C979" stroke-width="2.6" opacity=".7"/>';
    s += t(40, 190, '太阳', { a: 'middle', fs: 10.4, w: 700, c: WARM });
    var pl = [[92, '水星', 4, '#B9B4AC'], [112, '金星', 5.6, '#E6C48A'], [134, '地球', 6.6, '#5C9BC8'],
              [156, '火星', 5, '#C97C55'], [190, '木星', 11, '#D6B082'], [218, '土星', 9.2, '#D9C08A'],
              [238, '天王星', 7, '#9FC7D4'], [276, '海王星', 6.4, '#7FA8C9']];
    pl.forEach(function (p) {
      var rx = p[0] - 40, dy = rx * .32, py = 150 - dy;
      var far = (p[1] === '天王星' || p[1] === '海王星');
      s += '<ellipse cx="40" cy="150" rx="' + rx + '" ry="' + Math.round(rx * .62) + '" fill="none" stroke="#D7E6EF" stroke-width="1"/>';
      s += '<circle cx="' + p[0] + '" cy="' + py + '" r="' + p[2] + '" fill="' + p[3] + '"/>';
      s += t(p[0], far ? py + p[2] + 12 : py - p[2] - 6, p[1], { a: 'middle', fs: far ? 8.6 : 9.2, c: MUTE });
    });
    s += t(18, 24, '太阳系：八大行星沿同一方向绕日公转', { fs: 11.2, w: 700, c: BLUE });
    s += card(316, 34, 148, 116, '行星公转的共同特征', ['同向性：都自西向东', '共面性：轨道近同一平面', '近圆性：轨道近圆形']);
    s += card(316, 156, 148, 96, '地球的特殊性', ['距日第三近，温度适宜', '有大气、液态水', { s: '唯一有生命的行星', c: RED }]);
    s += foot(258, '类地行星（水金地火）体积小、密度大；巨行星（木土）体积大；远日行星（天海）寒冷。');
    return svg(s);
  };

  /* 1.2 地球仪与经纬网 */
  G.globe = function () {
    var s = box(0, 0, 480, 290, '#F7FBFD');
    var cx = 166, cy = 142, r = 92;
    s += '<circle cx="' + cx + '" cy="' + cy + '" r="' + r + '" fill="#CFE7F0"/>';
    s += '<path d="M' + cx + ',' + (cy - r) + ' Q' + (cx + 72) + ',' + cy + ' ' + cx + ',' + (cy + r) + ' Q' + (cx - 72) + ',' + cy + ' ' + cx + ',' + (cy - r) + '" fill="#7FB2D0" opacity=".78"/>';
    for (var i = -2; i <= 2; i++) {
      s += '<ellipse cx="' + cx + '" cy="' + (cy + i * 32) + '" rx="' + Math.round(r * Math.sqrt(1 - Math.pow(i * 32 / r, 2))) + '" ry="6.5" fill="none" stroke="#3D7E9E" stroke-width="1"/>';
    }
    for (var k = -2; k <= 2; k++) {
      s += '<ellipse cx="' + cx + '" cy="' + cy + '" rx="' + Math.round(Math.abs(r * Math.sin(k * 18 * Math.PI / 180))) + '" ry="' + r + '" fill="none" stroke="#3D7E9E" stroke-width="1"/>';
    }
    s += '<line x1="' + cx + '" y1="' + (cy - r) + '" x2="' + cx + '" y2="' + (cy + r) + '" stroke="#1F6E96" stroke-width="1.6"/>';
    s += '<line x1="' + (cx - r) + '" y1="' + cy + '" x2="' + (cx + r) + '" y2="' + cy + '" stroke="' + RED + '" stroke-width="1.8"/>';
    s += t(cx, cy - r - 22, '北极 90°N', { a: 'middle', fs: 9.6, c: MUTE });
    s += t(cx, cy + r + 16, '南极 90°S', { a: 'middle', fs: 9.6, c: MUTE });
    s += t(cx + 6, cy - r - 6, '本初子午线 0°', { fs: 9.6, w: 700, c: '#1F6E96' });
    s += t(cx - r - 6, cy - 2, '赤道 0°', { fs: 9.6, w: 700, c: RED, a: 'end' });
    s += card(292, 36, 172, 212, '经纬网的作用', [
      '① 确定地表任意一点的位置',
      '② 判断方向：经线指示南北，纬线指示东西',
      '③ 划分东西半球、南北半球',
      { s: '经度 0°—180°（E/W）', c: GREEN },
      { s: '纬度 0°—90°（N/S）', c: GREEN },
      { s: '低纬 0°—30°', c: MUTE },
      { s: '中纬 30°—60°', c: MUTE },
      { s: '高纬 60°—90°', c: MUTE }
    ]);
    s += foot(256, '经线等长、都是半圆；纬线是圆圈，赤道最长，向两极逐渐缩短。');
    return svg(s);
  };

  /* 1.3 自转 */
  G.rotate = function () {
    var s = box(0, 0, 480, 290, '#F7FBFD');
    var cx = 160, cy = 150, r = 88;
    s += '<circle cx="' + cx + '" cy="' + cy + '" r="' + r + '" fill="#DCE9F2"/>';
    s += '<path d="M' + cx + ',' + (cy - r) + ' A' + r + ',' + r + ' 0 0 0 ' + cx + ',' + (cy + r) + ' Z" fill="#F7D98A" opacity=".62"/>';
    s += '<path d="M' + cx + ',' + (cy - r) + ' A' + r + ',' + r + ' 0 0 1 ' + cx + ',' + (cy + r) + ' Z" fill="#2E6E92" opacity=".30"/>';
    s += '<line x1="' + (cx - r) + '" y1="' + cy + '" x2="' + (cx + r) + '" y2="' + cy + '" stroke="#8FA9B8" stroke-width="1.2" stroke-dasharray="4 3"/>';
    s += '<line x1="' + cx + '" y1="' + (cy - r - 10) + '" x2="' + cx + '" y2="' + (cy + r + 10) + '" stroke="#8FA9B8" stroke-width="1.2" stroke-dasharray="4 3"/>';
    s += '<path d="M' + (cx + r + 4) + ',' + (cy - 26) + ' a34,34 0 0 1 0,52" fill="none" stroke="' + WARM + '" stroke-width="2.2"/>';
    s += '<path d="M' + (cx + r + 4) + ',' + (cy + 26) + ' l-6,-6 l11,0" fill="' + WARM + '" stroke="' + WARM + '"/>';
    s += t(cx - r - 8, cy + 4, '夜', { a: 'end', fs: 12, w: 700, c: '#2E6E92' });
    s += t(cx + 14, cy - 18, '昼', { fs: 12, w: 700, c: WARM });
    s += t(cx, 34, '自转：绕地轴自西向东，约 24 小时一圈', { a: 'middle', fs: 11.8, w: 700, c: BLUE });
    s += card(292, 50, 172, 176, '自转的后果', [
      '① 昼夜交替（晨昏线移动）',
      '② 时间差异：东边早于西边',
      '③ 水平运动物体偏转',
      '④ 日月星辰东升西落',
      { s: '周期：1 天（约 24 小时）', c: GREEN },
      { s: '方向：自西向东', c: GREEN }
    ]);
    s += foot(262, '经度每差 15°，地方时相差 1 小时；地球自转是昼夜交替与时间差异的根本原因。');
    return svg(s);
  };

  /* 1.3 公转 */
  G.revolve = function () {
    var s = box(0, 0, 480, 290, '#F7FBFD');
    s += '<circle cx="150" cy="150" r="21" fill="#F5B43F"/>';
    s += '<ellipse cx="150" cy="150" rx="104" ry="78" fill="none" stroke="#DCE9F2" stroke-width="1.6"/>';
    var pos = [[254, 150, '夏至 6.22', RED], [150, 228, '秋分 9.23', WARM], [46, 150, '冬至 12.22', BLUE], [150, 72, '春分 3.21', GREEN]];
    pos.forEach(function (p) {
      s += '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="9" fill="' + p[3] + '"/>';
      s += '<line x1="' + (p[0] - 13) + '" y1="' + (p[1] - 13) + '" x2="' + (p[0] + 13) + '" y2="' + (p[1] + 13) + '" stroke="#8FA9B8" stroke-width="1.1"/>';
      s += t(p[0], p[1] + (p[1] > 150 ? 26 : -18), p[2], { a: 'middle', fs: 9.8, w: 600, c: p[3] });
    });
    s += t(18, 26, '公转：绕日一年一圈，地轴倾斜约 66.5°', { fs: 11.6, w: 700, c: BLUE });
    s += card(298, 50, 166, 190, '公转造成', [
      '正午太阳高度变化',
      '昼夜长短变化',
      '四季更替（南北半球相反）',
      '五带划分',
      { s: '周期：1 年（约 365 天）', c: GREEN },
      { s: '方向：自西向东', c: GREEN }
    ]);
    s += foot(262, '二分二至是太阳直射点移动的关键节点：直射北回归线为夏至，直射南回归线为冬至。');
    return svg(s);
  };

  /* 2.1 地图三要素 */
  G.map3 = function () {
    var s = box(0, 0, 480, 290, '#F7FBFD');
    s += box(24, 30, 252, 196, '#FFFFFF', '#DCE9F0', 8);
    s += '<path d="M44,182 Q96,112 150,140 T268,92" fill="none" stroke="#8FB8A0" stroke-width="2.2"/>';
    s += '<path d="M44,196 Q108,158 176,170 T268,132" fill="none" stroke="#7FB2D0" stroke-width="1.8"/>';
    s += '<circle cx="140" cy="140" r="4.5" fill="' + RED + '"/>' + t(148, 136, '甲', { fs: 10.5, w: 700, c: RED });
    s += '<circle cx="220" cy="118" r="4.5" fill="' + BLUE + '"/>' + t(228, 114, '乙', { fs: 10.5, w: 700, c: BLUE });
    s += '<path d="M252,48 l0,26" stroke="' + INK + '" stroke-width="2"/><path d="M252,78 l-7,-11 l14,0" fill="' + INK + '"/>';
    s += t(252, 42, '北', { a: 'middle', fs: 10.5, w: 700 });
    for (var i = 0; i < 4; i++) s += box(44 + i * 26, 190, 26, 12, i % 2 ? '#7E9AA8' : '#33454F', '', 0);
    s += t(48, 218, '0', { fs: 9.6, c: MUTE, a: 'middle' });
    s += t(78, 218, '1', { fs: 9.6, c: MUTE, a: 'middle' });
    s += t(108, 218, '2', { fs: 9.6, c: MUTE, a: 'middle' });
    s += t(124, 218, '千米', { fs: 9.6, c: MUTE });
    s += card(288, 30, 172, 224, '地图的语言', [
      { s: '① 比例尺', c: BLUE },
      '数字式、线段式、文字式',
      '大比例尺：范围小、内容详',
      { s: '② 方向', c: BLUE },
      '一般定向：上北下南、左西右东',
      '指向标定向：箭头指北',
      '经纬网定向：经线南北、纬线东西',
      { s: '③ 图例表符号，注记载文字数字', c: BLUE }
    ]);
    s += foot(260, '比例尺＝图上距离÷实地距离；实地距离＝图上距离×比例尺分母。');
    return svg(s);
  };

  /* 2.2 等高线 */
  G.contour = function () {
    var s = box(0, 0, 480, 290, '#F7FBFD');
    s += '<ellipse cx="150" cy="150" rx="112" ry="92" fill="#F3EEDF"/>';
    var rings = [[104], [76], [50], [26]];
    rings.forEach(function (p, i) {
      s += '<ellipse cx="' + (150 - i * 5) + '" cy="' + (150 - i * 3) + '" rx="' + p[0] + '" ry="' + Math.round(p[0] * .82) + '" fill="none" stroke="#B08A5E" stroke-width="1.4"/>';
      s += t(150 - i * 5, 150 - i * 3 - Math.round(p[0] * .82) + 13, (i + 1) * 200 + 'm', { a: 'middle', fs: 9.4, c: '#8A5A2A' });
    });
    s += '<circle cx="150" cy="132" r="3.6" fill="' + RED + '"/>' + t(158, 128, '山峰', { fs: 9.8, w: 700, c: RED });
    s += '<path d="M196,152 Q220,132 244,152" fill="none" stroke="' + BLUE + '" stroke-width="2"/>';
    s += '<path d="M78,186 Q100,210 122,186" fill="none" stroke="' + GREEN + '" stroke-width="2"/>';
    s += t(60, 226, '山脊：凸向低处', { fs: 9.6, c: GREEN });
    s += t(206, 176, '山谷：凸向高处', { fs: 9.6, c: BLUE });
    s += card(286, 34, 174, 214, '等高线判读', [
      '同线等高，同图等高距相同',
      '密陡疏缓：线密处坡陡',
      '闭合圈：中间高为山峰',
      { s: '凸低为脊，凸高为谷', c: GREEN },
      { s: '等高线重合处为陡崖', c: RED },
      '海拔：高出海平面的垂直距离',
      '相对高度：两点海拔之差'
    ]);
    s += foot(256, '河流多发育在山谷（集水线）；等高线地形图＋分层设色，可读出地势起伏与坡度陡缓。');
    return svg(s);
  };

  /* 3.1 大洲大洋 */
  G.world = function () {
    var s = box(0, 0, 480, 290, '#F7FBFD');
    s += box(24, 34, 432, 196, '#DCEBF6', '#CFE3EF', 6);
    /* 北美洲 */
    s += '<path d="M62,52 L96,46 L124,58 L138,78 L128,96 L112,104 L104,120 L92,110 L86,92 L70,82 L58,68 Z" fill="#B9C99F"/>';
    /* 南美洲 */
    s += '<path d="M112,122 L132,120 L140,140 L134,168 L120,192 L108,188 L104,166 L106,142 Z" fill="#C7B98E"/>';
    /* 欧洲 */
    s += '<path d="M204,54 L232,48 L246,62 L240,80 L222,86 L208,76 Z" fill="#B9C99F"/>';
    /* 亚洲 */
    s += '<path d="M246,50 L286,42 L330,50 L356,66 L362,88 L344,100 L326,96 L310,108 L294,104 L284,118 L270,112 L258,120 L248,104 L240,86 Z" fill="#B9C99F"/>';
    /* 非洲 */
    s += '<path d="M216,106 L246,100 L262,112 L264,140 L252,170 L236,190 L222,180 L212,152 L208,126 Z" fill="#C7B98E"/>';
    /* 大洋洲 */
    s += '<path d="M352,166 L376,160 L392,172 L388,190 L368,194 L352,184 Z" fill="#B9C99F"/>';
    /* 南极洲 */
    s += '<path d="M52,206 L150,200 L250,204 L356,200 L420,208 L420,224 L52,224 Z" fill="#E4EDF2"/>';
    s += t(92, 78, '北美洲', { fs: 9.2, w: 600 }); s += t(118, 156, '南美洲', { fs: 9.2, w: 600 });
    s += t(296, 78, '亚洲', { fs: 9.2, w: 600 }); s += t(230, 144, '非洲', { fs: 9.2, w: 600 });
    s += t(220, 70, '欧洲', { fs: 9.2, w: 600 }); s += t(368, 180, '大洋洲', { fs: 9.2, w: 600 });
    s += t(236, 216, '南极洲', { fs: 9.2, w: 600, c: MUTE });
    s += t(168, 152, '太平洋', { fs: 10, w: 700, c: '#1F6E96' });
    s += t(176, 72, '大西洋', { fs: 9.6, w: 700, c: '#1F6E96' });
    s += t(300, 152, '印度洋', { fs: 9.6, w: 700, c: '#1F6E96' });
    s += t(406, 96, '北冰洋', { fs: 9.6, w: 700, c: '#1F6E96' });
    s += foot(242, '海洋 71%、陆地 29%；陆地集中在北半球。排序：亚非北南美，南极欧大洋；太、大、印、北。');
    return svg(s);
  };

  /* 3.2 五种地形 */
  G.terrain = function () {
    var s = box(0, 0, 480, 290, '#F7FBFD');
    s += '<path d="M20,190 Q60,184 96,188 Q140,192 176,188 Q200,184 232,188" fill="none" stroke="#8FA9B8" stroke-width="1.4"/>';
    s += '<path d="M20,192 h76 v20 h-76 Z" fill="#C9D8B8" stroke="#8FA9B8"/>';
    s += t(58, 228, '平原 <200m', { a: 'middle', fs: 9.4, c: GREEN });
    s += '<path d="M116,192 q14,-16 28,0 q14,-14 28,0 q14,-16 28,0 v20 h-84 Z" fill="#C9D8B8" stroke="#8FA9B8"/>';
    s += t(158, 228, '丘陵 200—500m', { a: 'middle', fs: 9.4, c: GREEN });
    s += '<path d="M214,192 l22,-52 l16,24 l12,-36 l28,64 Z" fill="#C7B98E" stroke="#9C855C"/>';
    s += t(248, 228, '山地 >500m', { a: 'middle', fs: 9.4, c: WARM });
    s += '<path d="M290,192 h70 v22 h-70 Z" fill="#D9C9A6" stroke="#9C855C"/>';
    s += t(325, 228, '高原 面广边陡', { a: 'middle', fs: 9.4, c: WARM });
    s += '<path d="M372,192 q16,-30 32,0 q16,30 32,0 q16,-30 20,0" fill="none" stroke="#8FA9B8"/>';
    s += t(414, 228, '盆地 中低周高', { a: 'middle', fs: 9.4, c: MUTE });
    s += t(240, 40, '陆地五种基本地形', { a: 'middle', fs: 12.4, w: 700, c: BLUE });
    s += t(240, 60, '判断看两样：海拔高度、地面起伏', { a: 'middle', fs: 10.4, c: MUTE });
    s += foot(248, '海拔：某点高出海平面的垂直距离；相对高度：两点海拔之差。高原内部起伏小、边缘陡，与山地不同。');
    return svg(s);
  };

  /* 3.3 板块 */
  G.plates = function () {
    var s = box(0, 0, 480, 290, '#F7FBFD');
    s += box(24, 36, 432, 158, '#EAF4FA', '#CFE3EF', 6);
    var bl = [[74, 78, '亚欧板块'], [198, 70, '太平洋板块'], [356, 84, '美洲板块'], [122, 152, '印度洋板块'], [268, 148, '非洲板块'], [378, 152, '南极洲板块']];
    bl.forEach(function (b) {
      s += '<ellipse cx="' + b[0] + '" cy="' + b[1] + '" rx="52" ry="25" fill="#CBDDE8" stroke="#9FC0D4"/>';
      s += t(b[0], b[1] + 4, b[2], { a: 'middle', fs: 9.4, w: 600, c: '#33505F' });
    });
    s += '<path d="M152,116 l28,-7" stroke="' + RED + '" stroke-width="2"/><path d="M182,108 l-8,-3 l3,7" fill="' + RED + '"/>';
    s += t(166, 132, '碰撞挤压', { a: 'middle', fs: 9.2, c: RED, w: 600 });
    s += '<path d="M96,124 l-26,10" stroke="' + BLUE + '" stroke-width="2"/><path d="M68,138 l8,-4 l-2,7" fill="' + BLUE + '"/>';
    s += t(80, 150, '张裂拉伸', { a: 'middle', fs: 9.2, c: BLUE, w: 600 });
    s += t(240, 24, '板块运动：内部稳定、边界活跃', { a: 'middle', fs: 11.2, w: 700, c: BLUE });
    s += card(24, 204, 432, 56, '结论', ['碰撞挤压→山脉、海沟；张裂拉伸→裂谷、海洋']);
    return svg(s);
  };

  /* 4.1 天气 */
  G.weather = function () {
    var s = box(0, 0, 480, 290, '#F7FBFD');
    s += '<circle cx="60" cy="76" r="16" fill="#F5B43F"/>' + t(60, 110, '晴', { a: 'middle', fs: 10, c: WARM, w: 600 });
    s += '<circle cx="128" cy="76" r="16" fill="#DCE9F2" stroke="#9FC0D4"/><path d="M128,76 a16,16 0 0 1 16,16 h-16 Z" fill="#7E9AA8"/>' + t(128, 110, '多云', { a: 'middle', fs: 10, c: MUTE });
    s += '<path d="M186,80 q0,-13 13,-13 q5,-10 18,-7 q13,-2 13,12 h-44 Z" fill="#B9C6CF"/>';
    for (var i = 0; i < 3; i++) s += '<line x1="' + (192 + i * 12) + '" y1="84" x2="' + (188 + i * 12) + '" y2="104" stroke="' + BLUE + '" stroke-width="1.8"/>';
    s += t(206, 120, '中雨', { a: 'middle', fs: 10, c: BLUE });
    s += '<circle cx="266" cy="76" r="15" fill="#EAF2F7" stroke="#9FC0D4"/>' + t(266, 110, '雪', { a: 'middle', fs: 10, c: BLUE });
    s += '<path d="M330,88 l32,-8" stroke="' + INK + '" stroke-width="1.8"/>';
    s += '<path d="M362,80 l-6,-6 M362,80 l-8,-1 M358,86 l-6,-6" stroke="' + INK + '" stroke-width="1.6"/>';
    s += t(346, 110, '风（风向杆）', { a: 'middle', fs: 9.4, c: INK });
    s += card(24, 132, 210, 128, '天气与气候', [
      { s: '天气：短时间，多变', c: BLUE },
      { s: '气候：多年平均，稳定', c: WARM },
      '例："今天多云转晴"是天气；',
      '"昆明四季如春"是气候'
    ]);
    s += card(248, 132, 208, 128, '天气预报与空气质量', [
      '卫星云图：白=云雨区',
      '绿=陆地，蓝=海洋',
      { s: '污染指数越大，空气越差', c: RED }
    ]);
    s += foot(266, '风向杆尾羽表示风力大小，尾羽指向风的来向。');
    return svg(s);
  };

  /* 4.2 气温 */
  G.temp = function () {
    var s = box(0, 0, 480, 290, '#F7FBFD');
    s += box(24, 40, 246, 186, '#FFFFFF', '#DCE9F0', 8);
    s += '<line x1="46" y1="196" x2="256" y2="196" stroke="#C9D8E0"/><line x1="46" y1="54" x2="46" y2="196" stroke="#C9D8E0"/>';
    var pts = [[52, 168], [76, 130], [100, 92], [124, 66], [148, 68], [172, 82], [196, 112], [220, 150], [246, 178]];
    s += '<polyline points="' + pts.map(function (p) { return p[0] + ',' + p[1]; }).join(' ') + '" fill="none" stroke="' + RED + '" stroke-width="2.2"/>';
    pts.forEach(function (p) { s += '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="2.4" fill="' + RED + '"/>'; });
    s += t(52, 212, '1月', { fs: 9.2, c: MUTE, a: 'middle' }); s += t(148, 212, '7月', { fs: 9.2, c: MUTE, a: 'middle' }); s += t(246, 212, '12月', { fs: 9.2, c: MUTE, a: 'middle' });
    s += t(36, 196, '低', { fs: 9.2, c: MUTE, a: 'end' }); s += t(36, 60, '高', { fs: 9.2, c: MUTE, a: 'end' });
    s += t(146, 34, '气温年变化曲线', { a: 'middle', fs: 10.8, w: 700, c: BLUE });
    s += card(284, 38, 172, 196, '气温分布规律', [
      '低纬高、高纬低',
      '同纬：夏季陆高海低',
      { s: '山地：每升 100m 降 0.6℃', c: GREEN },
      '等温线密集处温差大',
      { s: '北半球陆地 7 月最热', c: MUTE },
      { s: '1 月最冷', c: MUTE }
    ]);
    s += foot(248, '年较差＝最热月均温－最冷月均温。日均温取 2 时、8 时、14 时、20 时四次平均。');
    return svg(s);
  };

  /* 4.3 降水 */
  G.rain = function () {
    var s = box(0, 0, 480, 290, '#F7FBFD');
    s += box(24, 40, 246, 186, '#FFFFFF', '#DCE9F0', 8);
    s += '<line x1="46" y1="200" x2="256" y2="200" stroke="#C9D8E0"/>';
    var bars = [20, 28, 42, 58, 82, 98, 112, 90, 68, 46, 30, 22];
    bars.forEach(function (b, i) { s += box(54 + i * 16.6, 200 - b, 10, b, '#4E8CB4', '', 2); });
    s += t(46, 216, '1月', { fs: 9.2, c: MUTE }); s += t(256, 216, '12月', { fs: 9.2, c: MUTE, a: 'end' });
    s += t(146, 34, '降水柱状图（月降水量）', { a: 'middle', fs: 10.8, w: 700, c: BLUE });
    s += card(284, 38, 172, 196, '降水分布', [
      '赤道多雨（对流雨）',
      '两极少雨',
      '回归线：东岸多、西岸少',
      '中纬：沿海多、内陆少',
      { s: '迎风坡多、背风坡少', c: GREEN },
      { s: '类型：对流雨、地形雨、锋面雨', c: MUTE }
    ]);
    s += foot(248, '年降水量＝各月降水之和；我国降水由东南沿海向西北内陆递减。');
    return svg(s);
  };

  /* 4.4 气候 */
  G.climate = function () {
    var s = box(0, 0, 480, 290, '#F7FBFD');
    var bands = [[44, 40, '#8FBF72', '热带'], [84, 42, '#E8C97A', '亚热带'], [126, 40, '#C9A46A', '温带'], [166, 32, '#B7C7D2', '亚寒带'], [198, 28, '#DCE9F2', '寒带']];
    bands.forEach(function (b) {
      s += box(26, b[0], 222, b[1], b[2], '', 4);
      s += t(137, b[0] + b[1] / 2 + 4, b[3], { a: 'middle', fs: 10, w: 600, c: '#33505F' });
    });
    s += t(137, 30, '气候带随纬度更替', { a: 'middle', fs: 11.2, w: 700, c: BLUE });
    s += card(278, 38, 178, 196, '影响气候的因素', [
      '① 纬度：低纬热、高纬冷',
      '② 海陆：沿海温差小、内陆大',
      '③ 地形：高处冷、迎风多雨',
      '④ 洋流：暖流增温增湿',
      '⑤ 人类：热岛、温室效应',
      { s: '判读：以温定带，以水定型', c: GREEN }
    ]);
    s += foot(246, '气候类型：热带雨林、草原、沙漠、季风；地中海、亚热带季风；温带海洋性、大陆性、季风。');
    return svg(s);
  };

  /* 5.1 人口 */
  G.pop = function () {
    var s = box(0, 0, 480, 290, '#F7FBFD');
    s += box(24, 40, 240, 186, '#FFFFFF', '#DCE9F0', 8);
    s += '<line x1="46" y1="200" x2="254" y2="200" stroke="#C9D8E0"/><line x1="46" y1="58" x2="46" y2="200" stroke="#C9D8E0"/>';
    var pts = [[52, 194], [82, 188], [112, 172], [142, 146], [172, 114], [202, 86], [232, 62]];
    s += '<polyline points="' + pts.map(function (p) { return p[0] + ',' + p[1]; }).join(' ') + '" fill="none" stroke="' + BLUE + '" stroke-width="2.4"/>';
    s += t(58, 78, '世界人口增长', { fs: 9.8, w: 700, c: BLUE });
    s += t(150, 220, '时间 →', { a: 'middle', fs: 9.4, c: MUTE });
    s += card(278, 38, 178, 196, '人口分布与增长', [
      '稠密：东亚、南亚、欧洲西部、北美东部',
      '稀疏：沙漠、雨林、高原、极地',
      { s: '密度＝人口数÷面积', c: GREEN },
      { s: '自然增长率＝出生率－死亡率', c: MUTE }
    ]);
    s += foot(250, '人口向中低纬近海平原集中：地形平坦、气候适宜、水源充足、交通便利。');
    return svg(s);
  };

  /* 5.2 语言与宗教 */
  G.culture = function () {
    var s = box(0, 0, 480, 290, '#F7FBFD');
    s += box(24, 34, 206, 200, '#FFFFFF', '#DDE9F0', 9);
    s += t(36, 56, '世界主要语言', { fs: 11.2, w: 700, c: BLUE });
    var lg = [['汉语', '使用人数最多', RED], ['英语', '使用最广泛', BLUE], ['西班牙语', '拉美多数国家', WARM], ['俄语', '俄罗斯及周边', GREEN], ['法语', '非洲西部、中部', MUTE], ['阿拉伯语', '西亚、北非', '#A9762F']];
    lg.forEach(function (l, i) {
      s += '<circle cx="40" cy="' + (76 + i * 24) + '" r="3.4" fill="' + l[2] + '"/>';
      s += t(50, 80 + i * 24, l[0], { fs: 10.2, w: 600 });
      s += t(104, 80 + i * 24, l[1], { fs: 9.6, c: MUTE });
    });
    s += box(242, 34, 214, 200, '#FFFFFF', '#DDE9F0', 9);
    s += t(254, 56, '三大宗教', { fs: 11.2, w: 700, c: WARM });
    var rl = [['基督教', '欧洲、美洲、大洋洲', '教堂'], ['伊斯兰教', '西亚、北非、中亚', '清真寺'], ['佛教', '亚洲东部、东南部', '寺庙佛塔']];
    rl.forEach(function (r, i) {
      s += box(254, 68 + i * 52, 190, 42, '#F7FBFD', '#E3EDF3', 8);
      s += t(264, 86 + i * 52, r[0], { fs: 10.6, w: 700 });
      s += t(264, 102 + i * 52, r[1], { fs: 9.4, c: MUTE });
      s += t(436, 86 + i * 52, r[2], { fs: 9, c: '#7E959F', a: 'end' });
    });
    s += foot(246, '三大宗教均起源于亚洲；语言与宗教的分布与人口迁移、历史传播密切相关。');
    return svg(s);
  };

  /* 5.3 聚落 */
  G.settle = function () {
    var s = box(0, 0, 480, 290, '#F7FBFD');
    s += box(24, 34, 202, 190, '#FFFFFF', '#DDE9F0', 9);
    s += t(125, 54, '乡村聚落', { a: 'middle', fs: 10.8, w: 700, c: GREEN });
    s += '<path d="M34,182 Q68,166 102,176 Q138,186 174,178 L174,196 L34,196 Z" fill="#C9D8B8" stroke="#A8BE96"/>';
    s += '<path d="M56,138 l16,-12 l16,12 v20 h-32 Z" fill="#C7B98E" stroke="#9C855C"/>';
    s += '<path d="M108,146 l13,-10 l13,10 v14 h-26 Z" fill="#C7B98E" stroke="#9C855C"/>';
    s += '<circle cx="152" cy="132" r="8" fill="#8FAE86"/><line x1="152" y1="140" x2="152" y2="160" stroke="#7A8E6E" stroke-width="2"/>';
    s += t(125, 212, '规模小 · 房屋低 · 道路少', { a: 'middle', fs: 9.2, c: MUTE });
    s += box(238, 34, 218, 190, '#FFFFFF', '#DDE9F0', 9);
    s += t(347, 54, '城市聚落', { a: 'middle', fs: 10.8, w: 700, c: BLUE });
    s += '<line x1="252" y1="182" x2="442" y2="182" stroke="#C9D8E0"/>';
    [[258, 140, 16], [280, 120, 18], [304, 132, 14], [324, 104, 20], [350, 126, 16], [372, 112, 14], [392, 136, 16], [414, 120, 16]].forEach(function (b) {
      s += '<rect x="' + b[0] + '" y="' + b[1] + '" width="' + b[2] + '" height="' + (182 - b[1]) + '" fill="#9AAEBD"/>';
    });
    s += t(347, 212, '规模大 · 楼房高 · 道路密', { a: 'middle', fs: 9.2, c: MUTE });
    s += foot(236, '聚落形成条件：地形平坦、水源充足、土壤肥沃、交通便利、气候适宜。民居与自然环境相适应。');
    return svg(s);
  };
})();
