/* ============================================================
   H2 · 王朝更替（三维沙盘推演）
   按经纬度生成中原沙盘：黄土高原、秦岭、太行、黄河、长江
   八场大事 → 小人小马沿路线行军 → 城头换旗
   ============================================================ */
var SX = 7.2, SZ = 7.6, LON0 = 112.4, LAT0 = 34.3;
var TER_W = 106.4, TER_D = 92.8;

var C_LIU = '#5C6B8A', C_XIA = '#C8752B', C_SHANG = '#2F6E62',
    C_ZHOU = '#3A6EA5', C_EAST = '#6B7E8C', C_QIN = '#26221E', C_DEAD = '#9C8E7A';

var CITIES = {
  /* born/died：第几场事件起出现 / 消失，用来按时间线显隐，避免不同时代的城挤在一处 */
  xianyang: { n: '咸阳', lon: 108.70, lat: 34.35, lx: -4.0, lz: 0.6, ly: 7.0, dx: -1.2, dz: 1.0 , born: 7, died: 99 },
  haojing: { n: '镐京', lon: 108.86, lat: 34.10, lx: -3.6, lz: 2.6, ly: 8.0, dx: -1.2, dz: -0.6 , born: 3, died: 7 },
  xia: { n: '斟鄩', lon: 111.86, lat: 34.55, lx: -3.2, lz: 4.4, ly: 7.2, dx: -4.6 , born: 0, died: 3 },
  luoyi: { n: '洛邑', lon: 112.82, lat: 34.76, lx: -4.2, lz: -3.6, ly: 8.2, dx: 4.4, dz: -3.0 , born: 6, died: 99 },
  bo: { n: '亳', lon: 115.75, lat: 34.40, lx: 2.8, lz: 0.4, ly: 6.8, dx: 2.0 , born: 1, died: 2 },
  zhi: { n: '彘', lon: 111.70, lat: 36.55, lx: 2.6, lz: 0, ly: 7.0 , born: 4, died: 5 },
  yin: { n: '殷', lon: 114.36, lat: 36.10, lx: 0.2, lz: -5.0, ly: 8.4, dz: -3.2 , born: 2, died: 4 },
  zhaoge: { n: '朝歌', lon: 114.14, lat: 35.62, lx: 4.4, lz: -2.0, ly: 6.4, dx: 2.4, dz: -1.6 , born: 2, died: 4 },
  muye: { n: '牧野', lon: 113.94, lat: 35.26, lx: 4.0, lz: 3.4, ly: 8.6, dx: 1.6, dz: 2.4 , born: 3, died: 4 },
  wei: { n: '大梁', lon: 114.42, lat: 34.78, lx: 4.6, lz: 1.2, ly: 7.0, dx: 5.0, dz: 4.0 , born: 7, died: 99 },
  han: { n: '新郑', lon: 113.72, lat: 34.38, lx: -0.4, lz: 5.0, ly: 6.2, dx: -2.6, dz: 3.0 , born: 6, died: 99 },
  zhao: { n: '邯郸', lon: 114.52, lat: 36.62, lx: 3.4, lz: 0, ly: 7.0 , born: 7, died: 99 },
  yan: { n: '蓟', lon: 116.42, lat: 39.95, lx: 2.6, lz: 0, ly: 7.0 , born: 6, died: 99 },
  qi: { n: '临淄', lon: 118.35, lat: 36.80, lx: 3.2, lz: 0, ly: 7.0 , born: 6, died: 99 },
  chu: { n: '郢', lon: 112.26, lat: 30.42, lx: 2.8, lz: 0, ly: 7.0 , born: 6, died: 99 }
};

var EV = [
  { y: '前 2070', t: '禹建夏', s: '阳城立国 · 世袭代禅让', era: '夏', c: C_XIA,
    type: 'rise', at: 'xia', dur: 2000,
    cause: '约公元前 2070 年，禹建立夏朝，在阳城修建城池、制定制度；禹死后，启取代伯益继位。',
    res: '中国历史上第一个奴隶制王朝建立。世袭制代替禅让制，“公天下”变成“家天下”。',
    kp: '夏 · 前 2070 · 禹建、启继 · 世袭制开始',
    ask: '夏朝建立的时间、人物与意义',
    map: '看位置：夏朝中心区域在今河南中西部、山西南部；洛阳附近的二里头遗址，是夏朝后期的都邑。',
    post: { xia: C_XIA } },

  { y: '前 1600', t: '汤灭夏', s: '汤起兵灭夏 · 商朝建立', era: '商', c: C_SHANG,
    type: 'war', from: 'bo', to: 'xia', dur: 3200,
    path: [[115.75, 34.40], [114.65, 34.55], [113.30, 34.95], [112.10, 34.62]],
    cause: '夏桀残暴，民怨沸腾；商人分布于今河北南部、河南东北部，汤趁机联络周边势力起兵攻夏。',
    res: '夏朝灭亡，商朝建立，都亳。此后商都多次迁徙。',
    kp: '约前 1600 · 汤灭夏建商 · 都亳',
    ask: '商朝建立的时间、人物与都城',
    map: '看方向：商人在夏的东北面，汤的联军自东北向西南推进，直指夏的统治中心。',
    post: { bo: C_SHANG, xia: C_DEAD } },

  { y: '约前 13 世纪', t: '盘庚迁殷', s: '商都自此稳定', era: '商', c: C_SHANG,
    type: 'move', from: 'bo', to: 'yin', dur: 3000,
    path: [[115.75, 34.40], [115.20, 35.25], [114.85, 35.85], [114.42, 36.05]],
    cause: '商朝前期水患频仍、王位纷争，都城屡迁；盘庚把都城迁到殷（今河南安阳）。',
    res: '此后商朝稳定下来，青铜铸造与甲骨占卜大盛，殷成为商朝后期的政治中心，后世称“殷商”。',
    kp: '盘庚迁殷 · 商后期都城在殷（今河南安阳）',
    ask: '盘庚迁殷的原因、地点与影响',
    map: '看路线：由亳北上到殷。殷墟出土的甲骨与司母戊鼎，都在这条路线的终点。',
    post: { yin: C_SHANG, bo: C_DEAD } },

  { y: '前 1046', t: '牧野之战', s: '武王伐纣 · 商亡周兴', era: '西周', c: C_ZHOU,
    type: 'war', from: 'haojing', to: 'muye', dur: 3600,
    path: [[108.86, 34.10], [110.40, 34.60], [112.10, 35.15], [113.80, 35.28]],
    cause: '商纣王暴虐，众叛亲离；周武王联合各部族，从镐京东出，在牧野与商军决战。',
    res: '商军阵前倒戈，商朝灭亡。周武王建立西周，定都镐京。',
    kp: '牧野之战 · 前 1046 · 武王伐纣 · 商军倒戈',
    ask: '牧野之战的交战双方、时间与结果',
    map: '看距离：从镐京到牧野要东出函谷、跨黄河，是一次倾国之力的远征；商人倒戈，胜负在阵前就定了。',
    pre: { zhaoge: C_SHANG, yin: C_DEAD },
    post: { zhaoge: C_DEAD, haojing: C_ZHOU } },

  { y: '前 841', t: '国人暴动', s: '厉王逃亡 · 西周转衰', era: '西周', c: C_ZHOU,
    type: 'rebel', from: 'haojing', to: 'zhi', dur: 3000,
    path: [[108.86, 34.10], [110.20, 35.20], [111.30, 36.10], [111.66, 36.50]],
    cause: '周厉王贪财好利，与民争利，又派人监视议论国事者，国人忍无可忍。',
    res: '国人攻入王宫，厉王被迫逃亡。周王室从此衰败，诸侯更加不听号令，西周的统治走向末路。',
    kp: '国人暴动 · 前 841 · 厉王与民争利而逃亡',
    ask: '国人暴动的起因、时间与结果',
    map: '看位置：镐京在王畿之内，都城一乱，周天子的威权就再也立不起来了。',
    post: {} },

  { y: '前 771', t: '犬戎破镐京', s: '西周灭亡', era: '西周', c: C_ZHOU,
    type: 'war', from: 'quanrong', to: 'haojing', dur: 3200,
    path: [[105.20, 37.90], [106.40, 37.00], [107.60, 35.55], [108.80, 34.22]],
    cause: '周幽王昏庸，废嫡立庶、失信于诸侯；西北的犬戎乘虚而入。',
    res: '镐京被攻破，西周灭亡。王畿残破，周天子再也守不住关中。',
    kp: '前 771 · 犬戎攻破镐京 · 西周灭亡',
    ask: '西周灭亡的时间与原因',
    map: '看方向：犬戎自西北压下来，镐京无险可守。关中一失，周就必须东迁。',
    quanrong: [105.20, 37.90],
    post: { haojing: C_DEAD } },

  { y: '前 770', t: '平王东迁', s: '东周开始 · 天子衰微', era: '东周', c: C_EAST,
    type: 'move', from: 'haojing', to: 'luoyi', dur: 3000,
    path: [[108.86, 34.10], [110.50, 34.02], [111.90, 34.34], [112.72, 34.70]],
    cause: '镐京残破、犬戎威胁未除；周平王在诸侯护送下把都城迁到东面的洛邑。',
    res: '东周开始。天子直接掌握的土地大大缩小，经济上还要依附诸侯，从此“礼崩乐坏”，诸侯坐大。',
    kp: '前 770 · 平王东迁洛邑 · 东周始 · 天子衰微',
    ask: '平王东迁的时间、地点与影响',
    map: '看格局：都城从关中挪到中原，周天子从此被诸侯包在中间——春秋争霸的舞台就此搭好。',
    post: { luoyi: C_EAST } },

  { y: '前 230—前 221', t: '秦灭六国', s: '远交近攻 · 天下一统', era: '秦', c: C_QIN,
    type: 'unify', from: 'xianyang', dur: 6200,
    targets: ['han', 'zhao', 'wei', 'chu', 'yan', 'qi'],
    paths: [
      [[108.70, 34.35], [110.60, 34.20], [112.60, 34.25], [113.62, 34.36]],
      [[108.70, 34.35], [110.60, 35.40], [112.90, 36.30], [114.40, 36.58]],
      [[108.70, 34.35], [110.80, 34.60], [112.90, 34.85], [114.30, 34.80]],
      [[108.70, 34.35], [110.60, 33.10], [111.60, 31.40], [112.20, 30.50]],
      [[108.70, 34.35], [111.40, 37.20], [114.20, 38.90], [116.30, 39.86]],
      [[108.70, 34.35], [111.40, 35.20], [114.90, 36.10], [118.15, 36.80]]
    ],
    cause: '战国兼并愈演愈烈；秦国经商鞅变法，国力最强，采用“远交近攻”，逐个击破。',
    res: '前 230 灭韩、前 228 灭赵、前 225 灭魏、前 223 灭楚、前 222 灭燕、前 221 灭齐，秦统一天下。',
    kp: '秦灭六国顺序 · 韩赵魏楚燕齐 · 前 221 统一',
    ask: '秦灭六国的顺序与统一的意义',
    map: '看路线：六支队伍都从咸阳出发，先打近的韩赵魏，再取远的楚燕齐——这就是“远交近攻”在地图上的样子。',
    post: { xianyang: C_QIN, han: C_DEAD, zhao: C_DEAD, wei: C_DEAD, chu: C_DEAD, yan: C_DEAD, qi: C_DEAD } }
];

var WHO = ['禹、启', '汤、夏桀', '盘庚', '周武王、商纣王', '周厉王', '周幽王、犬戎', '周平王', '秦王嬴政'];
var WHERE = ['阳城（今河南登封一带）', '亳（今河南郑州）', '殷（今河南安阳）', '牧野（朝歌郊外）',
  '镐京（厉王出逃）', '镐京（今陕西西安一带）', '镐京 → 洛邑（今河南洛阳）', '咸阳 → 韩赵魏楚燕齐'];

var H2 = { st: null, built: false, i: 0, playing: false, t0: 0, dur: 0, chain: false, timer: 0, dirty: true };

/* ---------- 坐标与地形 ---------- */
function P(lon, lat) { return new THREE.Vector3((lon - LON0) * SX, 0, (LAT0 - lat) * SZ); }
function sstep(a, b, t) { var u = (t - a) / (b - a); u = u < 0 ? 0 : u > 1 ? 1 : u; return u * u * (3 - 2 * u); }
function rectMask(x, z, x0, x1, z0, z1, f) {
  return sstep(x0 - f, x0, x) * sstep(x1 + f, x1, x) * sstep(z0 - f, z0, z) * sstep(z1 + f, z1, z);
}
function segDist(px, pz, ax, az, bx, bz) {
  var dx = bx - ax, dz = bz - az, l2 = dx * dx + dz * dz;
  var t = l2 ? ((px - ax) * dx + (pz - az) * dz) / l2 : 0;
  t = t < 0 ? 0 : t > 1 ? 1 : t;
  var qx = ax + dx * t, qz = az + dz * t;
  return Math.hypot(px - qx, pz - qz);
}
function polyDist(px, pz, pts) {
  var m = 1e9;
  for (var i = 0; i < pts.length - 1; i++) {
    var d = segDist(px, pz, pts[i].x, pts[i].z, pts[i + 1].x, pts[i + 1].z);
    if (d < m) m = d;
  }
  return m;
}

var HH = [[103.8, 36.1], [105.2, 37.5], [106.3, 38.5], [107.6, 39.6], [109.9, 40.6], [111.2, 40.2],
[110.8, 37.4], [110.4, 35.6], [110.3, 34.7], [111.4, 34.8], [112.6, 34.9], [113.7, 34.9],
[114.6, 34.9], [115.5, 35.5], [116.4, 36.3], [117.2, 36.8], [118.2, 37.5], [119.6, 37.9]];
var CJ = [[104.4, 28.9], [106.5, 29.6], [108.4, 30.8], [110.5, 30.9], [111.6, 30.6], [112.6, 30.3],
[114.3, 30.6], [115.9, 29.9], [117.3, 30.4], [118.8, 32.0], [120.6, 31.8], [121.9, 31.4]];
var HHW = HH.map(function (p) { return P(p[0], p[1]); });
var CJW = CJ.map(function (p) { return P(p[0], p[1]); });

var RIDGES = [
  { a: P(105.4, 33.70), b: P(108.2, 33.45), w: 4.0, h: 5.4 },
  { a: P(108.2, 33.45), b: P(111.30, 33.62), w: 4.2, h: 6.0 },   // 秦岭
  { a: P(110.30, 34.45), b: P(111.90, 34.72), w: 1.7, h: 2.0 },  // 崤山（低）
  { a: P(113.55, 35.05), b: P(113.62, 36.55), w: 3.4, h: 5.4 },  // 太行南段
  { a: P(113.66, 36.55), b: P(113.86, 38.10), w: 3.6, h: 5.8 },  // 太行中段
  { a: P(113.92, 38.10), b: P(114.20, 39.60), w: 3.2, h: 4.8 },  // 太行北段
  { a: P(111.05, 35.70), b: P(111.25, 38.30), w: 2.6, h: 4.2 },  // 吕梁
  { a: P(115.10, 40.20), b: P(117.20, 40.55), w: 3.0, h: 4.4 },
  { a: P(117.20, 40.55), b: P(119.60, 40.90), w: 2.8, h: 4.0 },  // 燕山
  { a: P(111.40, 33.25), b: P(112.90, 32.75), w: 2.6, h: 3.4 },
  { a: P(112.90, 32.75), b: P(114.30, 32.25), w: 2.6, h: 3.8 },  // 伏牛
  { a: P(115.10, 31.55), b: P(117.70, 31.15), w: 2.6, h: 2.2 },  // 大别
  { a: P(106.20, 36.30), b: P(107.50, 38.10), w: 2.0, h: 2.4 }   // 六盘
];

/* 沿山脊布置山峰，形成起伏山块 */
var PEAKS = (function () {
  var out = [];
  for (var i = 0; i < RIDGES.length; i++) {
    var r = RIDGES[i], dx = r.b.x - r.a.x, dz = r.b.z - r.a.z, dl = Math.hypot(dx, dz) || 1;
    var ux = dx / dl, uz = dz / dl, ox = -uz, oz = ux;
    var n = Math.max(1, Math.round(dl / (r.w * 1.55)));
    for (var j = 0; j <= n; j++) {
      var t = j / n;
      var jx = Math.sin(i * 7.3 + j * 3.7) * 0.42 + Math.sin(i * 1.7 + j * 5.1) * 0.2;
      var along = Math.sin(i * 2.1 + j * 1.9) * 0.3;
      var px = r.a.x + dx * t + ox * r.w * jx + ux * r.w * along;
      var pz = r.a.z + dz * t + oz * r.w * jx + uz * r.w * along;
      var ph = r.h * (0.62 + 0.36 * Math.abs(Math.sin(i * 3.1 + j * 2.3)));
      out.push({ x: px, z: pz, h: ph, r: r.w * (1.45 + 0.5 * Math.abs(Math.cos(i * 1.3 + j * 1.7))) });
    }
  }
  out.push({ x: 26.6, z: 12.0, h: 3.1, r: 3.6 });   // 泰山
  out.push({ x: -14, z: 20, h: 1.9, r: 4.2 });      // 桐柏
  return out;
})();

/* ---------- 真实地形：SRTM 高程（terrarium 瓦片采样后烘焙进页面） ---------- */
var DEMV = null;
function demInit() {
  if (DEMV) return;
  var bin = atob(DEM.b64), n = DEM.w * DEM.h, a = new Int16Array(n);
  for (var i = 0; i < n; i++) a[i] = ((bin.charCodeAt(2 * i) | (bin.charCodeAt(2 * i + 1) << 8)) << 16) >> 16;
  DEMV = a;
}
function elevAt(lon, lat) {
  if (!DEMV) demInit();
  var fx = (lon - DEM.lon0) / DEM.dlon, fy = (DEM.lat0 - lat) / DEM.dlat;
  fx = fx < 0 ? 0 : fx > DEM.w - 1.001 ? DEM.w - 1.001 : fx;
  fy = fy < 0 ? 0 : fy > DEM.h - 1.001 ? DEM.h - 1.001 : fy;
  var x0 = fx | 0, y0 = fy | 0, tx = fx - x0, ty = fy - y0, W = DEM.w, a = DEMV;
  var i0 = y0 * W + x0, i1 = i0 + W;
  return (a[i0] * (1 - tx) + a[i0 + 1] * tx) * (1 - ty) + (a[i1] * (1 - tx) + a[i1 + 1] * tx) * ty;
}
function elevAtW(x, z) { return elevAt(LON0 + x / SX, LAT0 - z / SZ); }

var PAD = null;
function padInit() {
  PAD = {};
  Object.keys(CITIES).forEach(function (id) {
    var c = CITIES[id], w = P(c.lon, c.lat);
    PAD[id] = { x: w.x + (c.dx || 0), z: w.z + (c.dz || 0), h: terrainRaw(w.x + (c.dx || 0), w.z + (c.dz || 0)) };
  });
}
function terrainRaw(x, z) {
  var e = elevAtW(x, z);
  if (e < 0) e = 0;
  var h = Math.pow((e > 3400 ? 3400 : e) / 3000, 1.02) * 10.2;
  /* 河床再下切一点，让水面嵌进真实河谷 */
  var dh = polyDist(x, z, HHW), dc = polyDist(x, z, CJW);
  h -= 0.45 * (1 - sstep(0.45, 2.3, dh));
  h -= 0.35 * (1 - sstep(0.45, 2.1, dc));
  /* 极细起伏，避免死平 */
  h += 0.10 * Math.sin(x * 0.42 + z * 0.58) + 0.05 * Math.sin(x * 1.13 - z * 0.87);
  return Math.max(0.04, h);
}
function terrainH(x, z) {
  var h = terrainRaw(x, z);
  if (!PAD) padInit();
  for (var id in PAD) {
    var p = PAD[id], d = Math.hypot(x - p.x, z - p.z);
    if (d < 7.5) {
      var w = 1 - sstep(3.4, 7.2, d);
      h = h * (1 - w * 0.92) + p.h * (w * 0.92);
    }
  }
  /* 靠边收成断崖，像真的把一块地形切下来放进木框 */
  var ex = Math.min(x + TER_W / 2, TER_W / 2 - x, z + TER_D / 2, TER_D / 2 - z);
  var ef = sstep(0.0, 2.4, ex);
  h = 1.35 + (h - 1.35) * ef;
  return h;
}
function hAt(v) { return terrainH(v.x, v.z); }

/* ---------- 场景 ---------- */
function buildScene(cv) {
  var renderer = new THREE.WebGLRenderer({ canvas: cv, antialias: true });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  if ('outputColorSpace' in renderer) renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;

  var scene = new THREE.Scene();
  scene.background = new THREE.Color('#EDE6D4');

  var camera = new THREE.PerspectiveCamera(32, 1.4, 1, 700);
  var hemi = new THREE.HemisphereLight(0xffffff, 0xB7A585, 0.52);
  scene.add(hemi);
  var sun = new THREE.DirectionalLight(0xFFF3DE, 2.55);
  sun.position.set(-46, 76, 52);
  sun.castShadow = true;
  sun.shadow.mapSize.set(2048, 2048);
  var sc = sun.shadow.camera;
  sc.left = -78; sc.right = 78; sc.top = 78; sc.bottom = -78; sc.near = 1; sc.far = 320;
  sun.shadow.bias = -0.0006; sun.shadow.normalBias = 0.04;
  scene.add(sun);
  var fill = new THREE.DirectionalLight(0xE8F0FF, 0.26);
  fill.position.set(52, 34, -48);
  scene.add(fill);

  var world = new THREE.Group();
  scene.add(world);

  var st = {
    renderer: renderer, scene: scene, camera: camera, sun: sun, world: world, canvas: cv,
    theta: -0.13, phi: 1.04, r: 156, ty: 0.2, tx: 0, tz: 0,
    fx: 0, fz: 0, fty: 0.2, fr: 156, fphi: 1.04, dirty: true, auto: false
  };
  st.resize = function () {
    var w = cv.clientWidth, h = cv.clientHeight;
    if (!w || !h) return;
    renderer.setSize(w, h, false);
    camera.aspect = w / h;
    camera.updateProjectionMatrix();
    st.dirty = true;
  };
  st.look = function () {
    var cp = Math.cos(st.phi), sp = Math.sin(st.phi);
    camera.position.set(st.tx + st.r * cp * Math.sin(st.theta), st.ty + st.r * sp, st.tz + st.r * cp * Math.cos(st.theta));
    camera.lookAt(st.tx, st.ty, st.tz);
  };
  st.render = function () { st.look(); renderer.render(scene, camera); };

  /* 交互 */
  var drag = null;
  cv.addEventListener('pointerdown', function (e) { drag = [e.clientX, e.clientY]; cv.setPointerCapture(e.pointerId); });
  cv.addEventListener('pointermove', function (e) {
    if (!drag) return;
    st.theta -= (e.clientX - drag[0]) * 0.005;
    st.fx = st.tx; st.fz = st.tz; st.fr = st.r; st.fphi = st.phi; st.auto = false;
    st.phi = Math.max(0.36, Math.min(1.30, st.phi + (e.clientY - drag[1]) * 0.004));
    drag = [e.clientX, e.clientY];
    st.dirty = true;
  });
  cv.addEventListener('pointerup', function () { drag = null; });
  cv.addEventListener('pointercancel', function () { drag = null; });
  cv.addEventListener('wheel', function (e) {
    e.preventDefault();
    st.r = Math.max(46, Math.min(330, st.r * (1 + e.deltaY * 0.0012)));
    st.fr = st.r;
    st.dirty = true;
  }, { passive: false });

  return st;
}

/* ---------- 沙盘底座与地形 ---------- */
function buildSandbox(st) {
  var W = TER_W, D = TER_D;

  /* 底座木框 */
  var wood = new THREE.MeshStandardMaterial({ color: 0x8A6B48, roughness: 0.68, metalness: 0.05 });
  var brass = new THREE.MeshStandardMaterial({ color: 0xA98E5E, roughness: 0.42, metalness: 0.45 });
  var plate = new THREE.Mesh(new THREE.BoxGeometry(W + 6, 2.2, D + 6), wood);
  plate.position.y = -1.15; plate.receiveShadow = true; plate.castShadow = true;
  st.world.add(plate);
  var rimH = 1.5, rimT = 2.2;
  [[0, -(D + 7) / 2 + rimT / 2], [0, (D + 7) / 2 - rimT / 2]].forEach(function (p) {
    var m = new THREE.Mesh(new THREE.BoxGeometry(W + 7, rimH, rimT), wood);
    m.position.set(p[0], rimH / 2 - 0.9, p[1]); m.castShadow = true; m.receiveShadow = true; st.world.add(m);
  });
  [[-(W + 7) / 2 + rimT / 2, 0], [(W + 7) / 2 - rimT / 2, 0]].forEach(function (p) {
    var m = new THREE.Mesh(new THREE.BoxGeometry(rimT, rimH, D + 7), wood);
    m.position.set(p[0], rimH / 2 - 0.9, p[1]); m.castShadow = true; m.receiveShadow = true; st.world.add(m);
  });
  /* 铜边 */
  [[0, -(D + 7) / 2 + rimT], [0, (D + 7) / 2 - rimT]].forEach(function (p) {
    var m = new THREE.Mesh(new THREE.BoxGeometry(W + 7, 0.16, 0.3), brass);
    m.position.set(p[0], 0.62, p[1]); st.world.add(m);
  });
  [[-(W + 7) / 2 + rimT, 0], [(W + 7) / 2 - rimT, 0]].forEach(function (p) {
    var m = new THREE.Mesh(new THREE.BoxGeometry(0.3, 0.16, D + 7), brass);
    m.position.set(p[0], 0.62, p[1]); st.world.add(m);
  });

  /* 铜包角 */
  var cw = (W + 7) / 2 - 1.05, cd = (D + 7) / 2 - 1.05;
  [[-cw, -cd], [cw, -cd], [-cw, cd], [cw, cd]].forEach(function (q) {
    var b = new THREE.Mesh(new THREE.BoxGeometry(2.2, 1.62, 2.2), brass);
    b.position.set(q[0], 0.55, q[1]); b.castShadow = true; st.world.add(b);
  });
  /* 地形 */
  var seg = 300, segZ = 262;
  var geo = new THREE.PlaneGeometry(W, D, seg, segZ);
  geo.rotateX(-Math.PI / 2);
  var pos = geo.attributes.position;
  var col = new Float32Array(pos.count * 3);
  var cTemp = new THREE.Color(),
    cPlain = new THREE.Color('#C3C79B'), cLoess = new THREE.Color('#DCC08C'),
    cHill = new THREE.Color('#B79B70'), cMt = new THREE.Color('#9A8163'),
    cAlp = new THREE.Color('#8B8075'), cGreen = new THREE.Color('#9DB173'),
    cSand = new THREE.Color('#DDCB9B'), cRock = new THREE.Color('#85745A'),
    cWet = new THREE.Color('#B3A47E');
  var heights = new Float32Array(pos.count);
  for (var i = 0; i < pos.count; i++) {
    var x = pos.getX(i), z = pos.getZ(i);
    var e = elevAtW(x, z), h = terrainH(x, z);
    pos.setY(i, h); heights[i] = h;
    var lat = LAT0 - z / SZ, lon = LON0 + x / SX;
    if (e < 0) e = 0;
    if (e < 150) cTemp.copy(cPlain);
    else if (e < 600) cTemp.copy(cPlain).lerp(cLoess, (e - 150) / 450);
    else if (e < 1200) cTemp.copy(cLoess).lerp(cHill, (e - 600) / 600);
    else if (e < 2100) cTemp.copy(cHill).lerp(cMt, (e - 1200) / 900);
    else cTemp.copy(cMt).lerp(cAlp, Math.min(1, (e - 2100) / 800));
    /* 南边湿润、北边干爽；河旁滩地泛绿 */
    var south = sstep(33.0, 30.4, lat), north = sstep(38.5, 40.8, lat);
    cTemp.lerp(cGreen, south * 0.42);
    cTemp.lerp(cSand, north * (e > 400 ? 0.30 : 0.14));
    var plainG = sstep(320, 90, e) * sstep(111.4, 114.4, lon) * 0.34;
    cTemp.lerp(cGreen, plainG);
    var nearR = Math.max(0, 1 - sstep(0.8, 3.4, polyDist(x, z, HHW)));
    cTemp.lerp(cGreen, nearR * 0.16);
    cTemp.lerp(cWet, Math.max(0, 1 - sstep(0.8, 2.4, polyDist(x, z, CJW))) * 0.18);
    var v = 0.965 + 0.05 * Math.sin(x * 2.7 + z * 1.9) + 0.03 * Math.sin(x * 0.61 - z * 1.33);
    cTemp.multiplyScalar(v);
    col[i * 3] = cTemp.r; col[i * 3 + 1] = cTemp.g; col[i * 3 + 2] = cTemp.b;
  }
  geo.setAttribute('color', new THREE.BufferAttribute(col, 3));
  geo.computeVertexNormals();
  var nor = geo.attributes.normal;
  for (var j = 0; j < pos.count; j++) {
    var ny = nor.getY(j), slope = Math.max(0, 1 - ny);
    if (slope > 0.02) {
      cTemp.setRGB(col[j * 3], col[j * 3 + 1], col[j * 3 + 2]);
      cTemp.lerp(cRock, Math.min(0.78, slope * 2.3));
      col[j * 3] = cTemp.r; col[j * 3 + 1] = cTemp.g; col[j * 3 + 2] = cTemp.b;
    }
  }
  var bump = null;
  if (TEXG.loess) {
    bump = TEXG.loess.clone();
    bump.wrapS = bump.wrapT = THREE.RepeatWrapping;
    bump.repeat.set(46, 40);
    bump.needsUpdate = true;
  }
  var sandMat = new THREE.MeshStandardMaterial({
    vertexColors: true, roughness: 0.97, metalness: 0,
    bumpMap: bump, bumpScale: 0.011
  });
  var terrain = new THREE.Mesh(geo, sandMat);
  terrain.receiveShadow = true;
  st.world.add(terrain);
  st.terrain = terrain;

  /* 地形注记：山川与关隘，让沙盘读得出“这是哪” */
  var GEON = [
    ['黄土高原', 108.9, 37.30, 4.9, '#7A6446', 0.62],
    ['秦岭', 108.30, 33.62, 4.2, '#6B5B45', 0.60],
    ['太行山', 113.42, 37.15, 4.2, '#6B5B45', 0.60],
    ['华北平原', 117.05, 34.35, 4.6, '#7A6A48', 0.55],
    ['黄河', 114.55, 34.98, 3.0, '#41697A', 0.72],
    ['渭水', 108.05, 34.42, 2.7, '#41697A', 0.62],
    ['长江', 111.60, 30.22, 3.0, '#41697A', 0.68],
    ['函谷关', 110.92, 34.56, 2.4, '#8A3E2A', 0.62],
    ['孟津', 112.60, 34.92, 2.2, '#8A3E2A', 0.55]
  ];
  GEON.forEach(function (g) {
    var w = P(g[1], g[2]);
    var lb = makeLabel(g[0], g[4]);
    lb.scale.set(g[3] * 1.5, g[3] * 1.5 * 176 / 512, 1);
    lb.material.opacity = Math.min(0.85, g[5] + 0.16);
    lb.userData.base = g[3] * 1.5; lb.userData.geo = 1; LBLSPR.push(lb);
    lb.position.set(w.x, terrainH(w.x, w.z) + 2.6, w.z);
    st.world.add(lb);
  });

  /* 河流 */
  function ribbon(pts, w0, w1, color, lift, op) {
    var cps = pts.map(function (p) { return new THREE.Vector3(p.x, 0, p.z); });
    var curve = new THREE.CatmullRomCurve3(cps);
    var N = 220, verts = [], idx = [];
    var bx = TER_W / 2 - 3.2, bz = TER_D / 2 - 3.2;
    var u0 = 0, u1 = 1, found = false;
    for (var q = 0; q <= 400; q++) {
      var qp = curve.getPointAt(q / 400);
      var inside = Math.abs(qp.x) < bx && Math.abs(qp.z) < bz;
      if (inside && !found) { u0 = q / 400; found = true; }
      if (inside) u1 = q / 400;
    }
    if (!found) return null;
    for (var i = 0; i <= N; i++) {
      var u = u0 + (u1 - u0) * (i / N), p = curve.getPointAt(u), tg = curve.getTangentAt(u);
      var nx = -tg.z, nz = tg.x, nl = Math.hypot(nx, nz) || 1;
      nx /= nl; nz /= nl;
      var w = w0 + (w1 - w0) * u;
      var y = terrainH(p.x, p.z) + lift;
      verts.push(p.x + nx * w, y, p.z + nz * w);
      verts.push(p.x - nx * w, y, p.z - nz * w);
      if (i < N) {
        var a = i * 2;
        idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2);
      }
    }
    var g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute(verts, 3));
    g.setIndex(idx);
    g.computeVertexNormals();
    var m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({
      color: color, roughness: 0.36, metalness: 0.02, transparent: op < 1, opacity: op, side: THREE.DoubleSide
    }));
    m.receiveShadow = true;
    st.world.add(m);
    return m;
  }
  /* 树丛点缀（南部与东部低地） */
  var treeMat = mStd(0x5C6B44, 0.95), seedN = 0;
  function rnd() { seedN++; return (Math.sin(seedN * 12.9898) * 43758.5453) % 1; }
  var treeGeo = new THREE.ConeGeometry(0.78, 2.9, 7);
  var trunks = new THREE.Group();
  for (var ti = 0; ti < 62; ti++) {
    var tx = (Math.abs(rnd()) * 2 - 1) * 44, tz = (Math.abs(rnd()) * 2 - 1) * 38 + 8;
    var th = terrainH(tx, tz);
    if (th > 1.6 || th < 0.1) continue;
    if (Math.hypot(tx + 4, tz) < 16) continue;
    for (var tk = 0; tk < 3; tk++) {
      var tr = new THREE.Mesh(treeGeo, treeMat);
      tr.position.set(tx + (tk - 1) * 1.5, th + 1.3, tz + (tk === 1 ? -1.2 : 0.7));
      tr.rotation.y = rnd() * 3;
      tr.scale.setScalar(0.62 + Math.abs(rnd()) * 0.55);
      tr.castShadow = true;
      trunks.add(tr);
    }
  }
  st.world.add(trunks);

  ribbon(HHW, 0.26, 0.38, '#7EA0AC', 0.05, 0.78);
  ribbon(CJW, 0.30, 0.44, '#7EA0AC', 0.05, 0.78);

  return st;
}

/* ---------- 材质小工具 ---------- */
function mStd(color, rough, metal) {
  return new THREE.MeshStandardMaterial({ color: color, roughness: rough == null ? 0.9 : rough, metalness: metal || 0 });
}
var MAT = {
  sand: null, wall: null, roof: null, wood: null, bronze: null, dark: null, cloth: null
};
function initMats() {
  MAT.sand = mStd(0xD9CBA6, 0.98);
  MAT.wall = mStd(0xCDBB93, 0.95);
  MAT.roof = mStd(0x7A5A3C, 0.86);
  MAT.wood = mStd(0x6A4F35, 0.82);
  MAT.bronze = mStd(0x8A7A4E, 0.46, 0.55);
  MAT.dark = mStd(0x3A2F24, 0.9);
  MAT.cloth = mStd(0xEADFC4, 0.9);
}

/* ---------- 城市 ---------- */
function makeLabel(text, color, big) {
  var w = 512, h = 176;
  var cv = document.createElement('canvas'); cv.width = w; cv.height = h;
  var g = cv.getContext('2d');
  g.clearRect(0, 0, w, h);
  g.font = '700 ' + (big ? 104 : 92) + 'px "Noto Sans CJK SC","PingFang SC","Microsoft YaHei",sans-serif';
  g.textAlign = 'center'; g.textBaseline = 'middle';
  g.lineWidth = 20; g.strokeStyle = 'rgba(255,255,255,.92)';
  g.strokeText(text, w / 2, h / 2);
  g.fillStyle = color || '#40301E';
  g.fillText(text, w / 2, h / 2);
  var tex = new THREE.CanvasTexture(cv);
  if (THREE.SRGBColorSpace) tex.colorSpace = THREE.SRGBColorSpace;
  tex.anisotropy = 4;
  var mat = new THREE.SpriteMaterial({ map: tex, transparent: true, depthTest: false, depthWrite: false });
  var sp = new THREE.Sprite(mat);
  sp.scale.set(big ? 6.4 : 5.6, (big ? 6.4 : 5.6) * h / w, 1);
  sp.renderOrder = 20;
  return sp;
}

function buildCity(id, st) {
  var c = CITIES[id];
  var v = P(c.lon, c.lat);
  v.x += (c.dx || 0); v.z += (c.dz || 0);
  var y = terrainH(v.x, v.z);
  var g = new THREE.Group();
  g.position.set(v.x, y, v.z);
  g.scale.setScalar(0.96);

  /* 夯土台基：下宽上窄，嵌入地表 */
  var skirt = new THREE.Mesh(new THREE.CylinderGeometry(2.25, 2.72, 2.2, 26), mStd(0xC2A574, 1));
  skirt.position.y = -0.95; skirt.receiveShadow = true; skirt.castShadow = true; g.add(skirt);
  var base = new THREE.Mesh(new THREE.CylinderGeometry(1.8, 2.06, 0.55, 26), mStd(0xD8C69C, 0.97));
  base.position.y = 0.27; base.receiveShadow = true; base.castShadow = true; g.add(base);

  /* 四面城墙 + 城垛 */
  var wallMat = mStd(0xB48E5A, 0.95), topMat = mStd(0x96713F, 0.95);
  if (TEXG.rammed) {
    var rt = TEXG.rammed.clone(); rt.wrapS = rt.wrapT = THREE.RepeatWrapping;
    rt.repeat.set(2, 1); rt.needsUpdate = true;
    wallMat.map = rt; wallMat.needsUpdate = true;
  }
  [[0, -1.5, 3.1, 0.4], [0, 1.5, 3.1, 0.4],
   [-1.5, 0, 0.4, 3.1], [1.5, 0, 0.4, 3.1]].forEach(function (w) {
    var m = new THREE.Mesh(new THREE.BoxGeometry(w[2], 1.28, w[3]), wallMat);
    m.position.set(w[0], 1.16, w[1]); m.castShadow = true; m.receiveShadow = true; g.add(m);
    var cap = new THREE.Mesh(new THREE.BoxGeometry(w[2] + 0.1, 0.16, w[3] + 0.1), topMat);
    cap.position.set(w[0], 1.86, w[1]); cap.castShadow = true; g.add(cap);
  });
  /* 南门（门洞） */
  var gate = new THREE.Mesh(new THREE.BoxGeometry(0.78, 0.92, 0.12), mStd(0x4A3520, 1));
  gate.position.set(0, 0.94, 1.7); g.add(gate);
  var gateTop = new THREE.Mesh(new THREE.BoxGeometry(1.16, 0.2, 0.5), MAT.roof);
  gateTop.position.set(0, 2.05, 1.5); gateTop.castShadow = true; g.add(gateTop);

  /* 城内：主殿 + 两座茅舍（四注顶） */
  function hut(x, z, w, hh, roofC) {
    var body = new THREE.Mesh(new THREE.BoxGeometry(w, hh, w * 0.82), mStd(0xDCC9A2, 0.95));
    body.position.set(x, 0.55 + hh / 2, z); body.castShadow = true; g.add(body);
    var roof = new THREE.Mesh(new THREE.ConeGeometry(w * 0.86, w * 0.56, 4), mStd(roofC, 0.92));
    roof.rotation.y = Math.PI / 4;
    roof.position.set(x, 0.55 + hh + w * 0.28, z); roof.castShadow = true; g.add(roof);
  }
  hut(0, -0.55, 1.55, 0.86, 0x7A5A34);
  hut(-1.05, 0.78, 0.92, 0.55, 0x6E5230);
  hut(1.05, 0.78, 0.92, 0.55, 0x6E5230);
  hut(-1.05, -0.62, 0.66, 0.42, 0x8A6A3E);
  hut(1.08, -0.55, 0.66, 0.42, 0x8A6A3E);
  hut(-0.08, 0.92, 0.58, 0.38, 0x8A6A3E);
  hut(0.95, 0.18, 0.52, 0.34, 0x8A6A3E);
  hut(-0.98, 0.18, 0.52, 0.34, 0x8A6A3E);

  /* 旗 */
  var pole = new THREE.Mesh(new THREE.CylinderGeometry(0.07, 0.07, 4.8, 8), mStd(0x4E3A24, 0.85));
  pole.position.set(1.28, 3.4, -1.18); pole.castShadow = true; g.add(pole);
  var fg = new THREE.PlaneGeometry(1.9, 1.12);
  fg.translate(0.95, 0, 0);
  var fMat = new THREE.MeshStandardMaterial({ color: 0x999999, roughness: 0.8, metalness: 0, side: THREE.DoubleSide });
  var flag = new THREE.Mesh(fg, fMat);
  flag.position.set(1.28, 5.05, -1.18);
  flag.rotation.y = -0.25;
  flag.castShadow = true;
  g.add(flag);

  var lab = makeLabel(c.n, '#3E2E1C', id === 'xia' || id === 'haojing');
  lab.userData.base = id === 'xia' || id === 'haojing' ? 5.8 : 4.8;
  lab.userData.geo = 0;
  lab.userData.major = (id === 'xia' || id === 'yin' || id === 'haojing' || id === 'luoyi' || id === 'xianyang') ? 1 : 0;
  LBLSPR.push(lab);
  lab.position.set(c.lx || 0, c.ly || 7.2, c.lz || 0);
  g.add(lab);

  st.world.add(g);
  return { id: id, g: g, flag: flag, fMat: fMat, wallMat: wallMat, label: lab, base: base };
}

/* ---------- 小人 / 小马 / 战车 ---------- */
function makeHorse() {
  var g = new THREE.Group();
  var body = new THREE.Mesh(new THREE.CapsuleGeometry(0.20, 0.44, 4, 8), mStd(0x4E3626, 0.9));
  body.rotation.x = Math.PI / 2; body.position.y = 0.62; body.castShadow = true; g.add(body);
  var neck = new THREE.Mesh(new THREE.CylinderGeometry(0.09, 0.13, 0.42, 8), mStd(0x4E3626, 0.9));
  neck.position.set(0, 0.82, 0.34); neck.rotation.x = -0.5; neck.castShadow = true; g.add(neck);
  var head = new THREE.Mesh(new THREE.BoxGeometry(0.15, 0.16, 0.34), mStd(0x422C1E, 0.9));
  head.position.set(0, 0.98, 0.52); head.castShadow = true; g.add(head);
  [[-0.14, 0.2], [0.14, 0.2], [-0.14, -0.2], [0.14, -0.2]].forEach(function (p) {
    var leg = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.045, 0.5, 6), mStd(0x6B4C30, 0.92));
    leg.position.set(p[0], 0.28, p[1]); leg.castShadow = true; g.add(leg);
  });
  return g;
}

function makeChariot(color) {
  var g = new THREE.Group();
  var cw = new THREE.Mesh(new THREE.BoxGeometry(0.98, 0.5, 0.78), MAT.wood);
  cw.position.set(0, 0.9, 0); cw.castShadow = true; g.add(cw);
  var rail = new THREE.Mesh(new THREE.BoxGeometry(1.06, 0.1, 0.86), mStd(0x8A6A45, 0.8));
  rail.position.set(0, 1.18, 0); g.add(rail);
  [-0.54, 0.54].forEach(function (x) {
    var wh = new THREE.Mesh(new THREE.CylinderGeometry(0.52, 0.52, 0.09, 18), MAT.wood);
    wh.rotation.z = Math.PI / 2; wh.position.set(x, 0.54, 0.05); wh.castShadow = true; g.add(wh);
    var hub = new THREE.Mesh(new THREE.CylinderGeometry(0.11, 0.11, 0.16, 8), MAT.bronze);
    hub.rotation.z = Math.PI / 2; hub.position.set(x, 0.54, 0.05); g.add(hub);
  });
  var pole = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.05, 1.5, 8), MAT.wood);
  pole.rotation.x = Math.PI / 2; pole.position.set(0, 0.86, 1.05); pole.castShadow = true; g.add(pole);
  var yoke = new THREE.Mesh(new THREE.BoxGeometry(1.0, 0.07, 0.07), MAT.wood);
  yoke.position.set(0, 0.86, 1.72); g.add(yoke);
  /* 驭手 */
  var drv = new THREE.Mesh(new THREE.CylinderGeometry(0.14, 0.17, 0.5, 8), mStd(0x4A5560, 0.92));
  drv.position.set(0, 1.5, -0.05); drv.castShadow = true; g.add(drv);
  var dh = new THREE.Mesh(new THREE.SphereGeometry(0.12, 10, 8), mStd(0xC9A882, 0.9));
  dh.position.set(0, 1.84, -0.05); g.add(dh);
  var banner = new THREE.Mesh(new THREE.PlaneGeometry(0.5, 0.34),
    new THREE.MeshStandardMaterial({ color: new THREE.Color(color), roughness: 0.85, side: THREE.DoubleSide }));
  banner.position.set(0.38, 1.72, -0.34); g.add(banner);
  /* 双马 */
  [-0.3, 0.3].forEach(function (x) {
    var h = makeHorse(); h.position.set(x, 0, 1.62); g.add(h);
  });
  return g;
}

function makeSoldier(color) {
  var g = new THREE.Group();
  var skin = mStd(0xC9A882, 0.92), cloth = mStd(color || 0x2F3A46, 0.94);
  var leather = mStd(0x5A4330, 0.92), bronze = mStd(0x9A8A55, 0.42, 0.55);
  /* 腿 */
  [-0.075, 0.075].forEach(function (x) {
    var leg = new THREE.Mesh(new THREE.CylinderGeometry(0.045, 0.05, 0.34, 6), leather);
    leg.position.set(x, 0.17, 0); leg.castShadow = true; g.add(leg);
    var boot = new THREE.Mesh(new THREE.BoxGeometry(0.1, 0.07, 0.16), leather);
    boot.position.set(x, 0.035, 0.02); g.add(boot);
  });
  /* 战裙 */
  var skirt = new THREE.Mesh(new THREE.CylinderGeometry(0.135, 0.185, 0.22, 10), cloth);
  skirt.position.y = 0.42; skirt.castShadow = true; g.add(skirt);
  /* 躯干 + 甲片 */
  var torso = new THREE.Mesh(new THREE.CylinderGeometry(0.125, 0.145, 0.30, 10), cloth);
  torso.position.y = 0.66; torso.castShadow = true; g.add(torso);
  var plate = new THREE.Mesh(new THREE.BoxGeometry(0.24, 0.20, 0.20), leather);
  plate.position.set(0, 0.67, 0.02); plate.castShadow = true; g.add(plate);
  /* 肩甲 */
  [-0.15, 0.15].forEach(function (x) {
    var pad = new THREE.Mesh(new THREE.SphereGeometry(0.075, 8, 6), leather);
    pad.position.set(x, 0.795, 0); pad.scale.y = 0.7; pad.castShadow = true; g.add(pad);
  });
  /* 手臂 */
  [-1, 1].forEach(function (sgn) {
    var arm = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.04, 0.28, 6), cloth);
    arm.position.set(sgn * 0.155, 0.66, 0.02); arm.rotation.z = sgn * 0.16; g.add(arm);
  });
  /* 头 + 盔 */
  var head = new THREE.Mesh(new THREE.SphereGeometry(0.105, 10, 8), skin);
  head.position.y = 0.885; head.castShadow = true; g.add(head);
  var helm = new THREE.Mesh(new THREE.SphereGeometry(0.115, 10, 6, 0, Math.PI * 2, 0, Math.PI * 0.55), bronze);
  helm.position.y = 0.90; helm.castShadow = true; g.add(helm);
  var crest = new THREE.Mesh(new THREE.BoxGeometry(0.02, 0.09, 0.13), mStd(0x8A3B2A, 0.85));
  crest.position.y = 1.0; g.add(crest);
  /* 盾 */
  var shield = new THREE.Mesh(new THREE.BoxGeometry(0.05, 0.34, 0.24), leather);
  shield.position.set(-0.21, 0.62, 0.06); shield.rotation.z = 0.08; shield.castShadow = true; g.add(shield);
  /* 矛 */
  var shaft = new THREE.Mesh(new THREE.CylinderGeometry(0.016, 0.016, 1.35, 6), MAT.wood);
  shaft.position.set(0.22, 0.78, 0.02); shaft.castShadow = true; g.add(shaft);
  var blade = new THREE.Mesh(new THREE.ConeGeometry(0.04, 0.17, 6), bronze);
  blade.position.set(0.22, 1.52, 0.02); g.add(blade);
  return g;
}
function makePhalanx(color, rows, cols) {
  var g = new THREE.Group();
  rows = rows || 2; cols = cols || 3;
  for (var r = 0; r < rows; r++) {
    for (var c = 0; c < cols; c++) {
      var s = makeSoldier(color);
      s.position.set((c - (cols - 1) / 2) * 0.62, 0, (r - (rows - 1) / 2) * 0.62);
      s.rotation.y = (r % 2 ? 0.06 : -0.04);
      s.scale.setScalar(1.14);
      g.add(s);
    }
  }
  return g;
}
function makeCamp(hex) {
  var g = new THREE.Group();
  var earth = mStd(0xB49A6C, 0.98), wood = MAT.wood, cloth = mStd(0xD9C79E, 0.94);
  /* 夯土矮垣（留南门） */
  [[0, -2.4, 5.0, 0.5], [-2.4, 0, 0.5, 4.6], [2.4, 0, 0.5, 4.6],
   [-1.55, 2.3, 1.9, 0.45], [1.55, 2.3, 1.9, 0.45]].forEach(function (w) {
    var m = new THREE.Mesh(new THREE.BoxGeometry(w[2], 0.42, w[3]), earth);
    m.position.set(w[0], 0.21, w[1]); m.castShadow = true; m.receiveShadow = true; g.add(m);
    for (var i = -1; i <= 1; i++) {
      var sp = new THREE.Mesh(new THREE.ConeGeometry(0.07, 0.26, 5), wood);
      sp.position.set(w[0] + (w[2] > w[3] ? i * w[2] * 0.32 : 0), 0.55, w[1] + (w[2] > w[3] ? 0 : i * w[3] * 0.32));
      g.add(sp);
    }
  });
  /* 帐 */
  [[-1.0, -1.1], [0.9, -1.3], [0.1, 0.6]].forEach(function (p, k) {
    var t = new THREE.Mesh(new THREE.ConeGeometry(0.62, 0.66, 8), cloth);
    t.position.set(p[0], 0.55, p[1]); t.castShadow = true; g.add(t);
    var pole = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.03, 0.8, 5), wood);
    pole.position.set(p[0], 0.5, p[1]); g.add(pole);
  });
  /* 望楼 */
  var tower = new THREE.Group();
  var leg = new THREE.Mesh(new THREE.BoxGeometry(0.12, 1.1, 0.12), wood); leg.position.y = 0.55; tower.add(leg);
  var deck = new THREE.Mesh(new THREE.BoxGeometry(0.5, 0.08, 0.5), wood); deck.position.y = 1.12; tower.add(deck);
  var roof = new THREE.Mesh(new THREE.ConeGeometry(0.42, 0.3, 4), mStd(0x6E5230, 0.9)); roof.position.y = 1.3; roof.rotation.y = Math.PI / 4; tower.add(roof);
  tower.position.set(2.0, 0, -1.9); tower.castShadow = true; g.add(tower);
  /* 旗 */
  var pole = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.035, 2.2, 6), wood);
  pole.position.set(-2.0, 1.1, -1.9); g.add(pole);
  var fg = new THREE.PlaneGeometry(0.9, 0.55); fg.translate(0.45, 0, 0);
  var fm = new THREE.MeshStandardMaterial({ color: new THREE.Color(hex), roughness: 0.85, side: THREE.DoubleSide });
  var flag = new THREE.Mesh(fg, fm); flag.position.set(-2.0, 1.9, -1.9); flag.rotation.y = -0.3; g.add(flag);
  return g;
}
function makeSoldierOld(color) {
  var g = new THREE.Group();
  var robe = new THREE.Mesh(new THREE.ConeGeometry(0.26, 0.62, 9), mStd(0x2F3A46, 0.92));
  robe.position.y = 0.31; robe.castShadow = true; g.add(robe);
  var body = new THREE.Mesh(new THREE.CylinderGeometry(0.13, 0.16, 0.34, 8), mStd(0x3A4650, 0.92));
  body.position.y = 0.62; body.castShadow = true; g.add(body);
  var head = new THREE.Mesh(new THREE.SphereGeometry(0.115, 10, 8), mStd(0xC9A882, 0.9));
  head.position.y = 0.86; head.castShadow = true; g.add(head);
  var cap = new THREE.Mesh(new THREE.CylinderGeometry(0.14, 0.14, 0.07, 10), mStd(0x3C3730, 0.9));
  cap.position.y = 0.94; g.add(cap);
  var spear = new THREE.Mesh(new THREE.CylinderGeometry(0.022, 0.022, 1.5, 6), MAT.wood);
  spear.position.set(0.21, 0.85, 0.02); spear.castShadow = true; g.add(spear);
  var blade = new THREE.Mesh(new THREE.ConeGeometry(0.05, 0.2, 6), mStd(0x9A8A55, 0.4, 0.6));
  blade.position.set(0.21, 1.66, 0.02); g.add(blade);
  return g;
}

/* ---------- 事件状态 ---------- */
var cityObjs = {};
var LBLSPR = [];
function setCityState(id, color) {
  var o = cityObjs[id];
  if (!o) return;
  if (!color || color === C_DEAD) {
    o.flag.visible = false;
    o.wallMat.color.set(0xB4A583);
    o.wallMat.needsUpdate = true;
    o.base.material.color.set(0xC6B893);
    return;
  }
  o.flag.visible = true;
  o.fMat.color.set(color);
  o.wallMat.color.set(0xD3C193);
  o.base.material.color.set(0xDCCEAA);
}
function applyState(dict) {
  if (!dict) return;
  Object.keys(dict).forEach(function (id) { setCityState(id, dict[id]); });
}
function stateBefore(i) {
  var st = {};
  for (var k = 0; k < i; k++) {
    var p = EV[k].post || {};
    Object.keys(p).forEach(function (id) { st[id] = p[id]; });
  }
  return st;
}

/* ---------- 行军与演出 ---------- */
var UNITG = null, BURSTS = [];

function clearUnits() {
  if (UNITG && H2.st) { H2.st.world.remove(UNITG); }
  UNITG = null;
  SIEGE = null;
  FLASHES.forEach(function (f) { if (H2.st) H2.st.world.remove(f.g); });
  FLASHES = [];
  Object.keys(cityObjs).forEach(function (id) {
    var o = cityObjs[id];
    if (o && o.garrison) { o.g.remove(o.garrison); o.garrison = null; o.defs = null; }
  });
  BURSTS.forEach(function (b) { H2.st.world.remove(b.g); });
  BURSTS = [];
}

function curveFrom(ev, pts) {
  var v = pts.map(function (p) {
    var w = P(p[0], p[1]);
    return new THREE.Vector3(w.x, terrainH(w.x, w.z), w.z);
  });
  var c = new THREE.CatmullRomCurve3(v, false, 'catmullrom', 0.35);
  c.arcLengthDivisions = 400;
  return c;
}

function makeWagon(color) {
  var g = new THREE.Group();
  var wood = mStd(0x7A5230, 0.92), dark = mStd(0x4A3521, 0.9), cloth = mStd(0xD8C49B, 0.94);
  var wc = document.createElement('canvas'); wc.width = 128; wc.height = 128;
  var wg2 = wc.getContext('2d');
  wg2.fillStyle = '#CBB184'; wg2.fillRect(0, 0, 128, 128);
  for (var pi = 0; pi < 128; pi += 18) {
    wg2.strokeStyle = 'rgba(112,80,46,0.40)'; wg2.lineWidth = 2;
    wg2.beginPath(); wg2.moveTo(pi, 0); wg2.lineTo(pi, 128); wg2.stroke();
    wg2.strokeStyle = 'rgba(255,240,205,0.28)'; wg2.lineWidth = 1;
    wg2.beginPath(); wg2.moveTo(pi + 3, 0); wg2.lineTo(pi + 3, 128); wg2.stroke();
  }
  for (var gi = 0; gi < 40; gi++) {
    wg2.strokeStyle = 'rgba(120,86,48,0.10)'; wg2.lineWidth = 1;
    wg2.beginPath(); wg2.moveTo(Math.random() * 128, Math.random() * 128);
    wg2.quadraticCurveTo(Math.random() * 128, Math.random() * 128, Math.random() * 128, Math.random() * 128); wg2.stroke();
  }
  var wt = new THREE.CanvasTexture(wc);
  wt.wrapS = wt.wrapT = THREE.RepeatWrapping; wt.repeat.set(2, 1);
  var panel = new THREE.MeshStandardMaterial({ map: wt, color: 0xFFFFFF, roughness: .92 });
  /* 车厢：长轴沿 Z（前进方向），竖直方厢 + 弧形车顶 */
  var bed = new THREE.Mesh(new THREE.BoxGeometry(0.86, 0.14, 1.24), dark);
  bed.position.set(0, 0.56, 0); bed.castShadow = true; g.add(bed);
  var cabin = new THREE.Mesh(new THREE.BoxGeometry(0.80, 0.74, 1.02), panel);
  cabin.position.set(0, 1.00, 0.02); cabin.castShadow = true; g.add(cabin);
  [[-0.40, 0.49], [0.40, 0.49], [-0.40, -0.46], [0.40, -0.46]].forEach(function (p) {
    var post = new THREE.Mesh(new THREE.BoxGeometry(0.07, 0.80, 0.07), wood);
    post.position.set(p[0], 1.00, p[1]); g.add(post);
  });
  /* 弧形车顶：扁圆弧沿车长挤出 */
  var rs = new THREE.Shape();
  rs.moveTo(-0.46, 0); rs.quadraticCurveTo(0, 0.20, 0.46, 0); rs.lineTo(-0.46, 0);
  var rg = new THREE.ExtrudeGeometry(rs, { depth: 1.16, bevelEnabled: true, bevelSize: 0.015, bevelThickness: 0.015, bevelSegments: 2, curveSegments: 12 });
  var roof = new THREE.Mesh(rg, cloth);
  roof.position.set(0, 1.37, -0.56); roof.castShadow = true; g.add(roof);
  /* 侧面压条 */
  [-1, 1].forEach(function (sd) {
    var bar = new THREE.Mesh(new THREE.BoxGeometry(0.05, 0.05, 1.06), wood);
    bar.position.set(sd * 0.405, 0.70, 0.02); g.add(bar);
    var bar2 = new THREE.Mesh(new THREE.BoxGeometry(0.05, 0.05, 1.06), wood);
    bar2.position.set(sd * 0.405, 1.32, 0.02); g.add(bar2);
  });
  /* 前窗与后门 */
  var win = new THREE.Mesh(new THREE.BoxGeometry(0.34, 0.26, 0.03), mStd(0x2E2418, 0.8));
  win.position.set(0, 1.10, 0.535); g.add(win);
  var door = new THREE.Mesh(new THREE.BoxGeometry(0.46, 0.60, 0.03), wood);
  door.position.set(0, 0.98, -0.515); g.add(door);
  /* 车轮：左右各一 */
  [-0.44, 0.44].forEach(function (x) {
    var wh = new THREE.Mesh(new THREE.CylinderGeometry(0.34, 0.34, 0.08, 18), dark);
    wh.rotation.z = Math.PI / 2; wh.position.set(x, 0.34, -0.04); wh.castShadow = true; g.add(wh);
    var hub = new THREE.Mesh(new THREE.CylinderGeometry(0.07, 0.07, 0.11, 8), mStd(0x9A7B4E, 0.8));
    hub.rotation.z = Math.PI / 2; hub.position.set(x, 0.34, -0.04); g.add(hub);
  });
  /* 双辕 + 横轭 */
  [-0.25, 0.25].forEach(function (x) {
    var bx = new THREE.Mesh(new THREE.BoxGeometry(0.05, 0.05, 0.62), dark);
    bx.position.set(x, 0.55, 0.91); g.add(bx);
  });
  var yoke = new THREE.Mesh(new THREE.BoxGeometry(0.56, 0.06, 0.06), dark);
  yoke.position.set(0, 0.55, 1.20); g.add(yoke);
  /* 马：车头方向 +Z */
  var h = makeHorse(); h.scale.set(0.86, 0.84, 0.86);
  h.position.set(0, 0, 1.26); g.add(h);
  /* 车尾小旗 */
  var pole = new THREE.Mesh(new THREE.CylinderGeometry(0.02, 0.02, 0.95, 6), dark);
  pole.position.set(0.32, 1.05, -0.55); g.add(pole);
  var flag = new THREE.Mesh(new THREE.PlaneGeometry(0.44, 0.30),
    new THREE.MeshStandardMaterial({ color: new THREE.Color(color), roughness: .9, side: THREE.DoubleSide }));
  flag.rotation.y = Math.PI / 2;
  flag.position.set(0.54, 1.30, -0.55); g.add(flag);
  return g;
}
function makeColumn(ev, curve, delay, span, kind) {
  var grp = new THREE.Group();
  var ch = makeChariot(ev.c);
  ch.scale.set(3.15, 3.15, 3.15);
  ch.visible = false;               // 只保留步兵
  grp.add(ch);
  var disc = new THREE.Mesh(new THREE.CircleGeometry(4.2, 28),
    new THREE.MeshBasicMaterial({ color: 0x3A2A18, transparent: true, opacity: 0.22, depthWrite: false }));
  disc.rotation.x = -Math.PI / 2; disc.position.y = 0.06; disc.renderOrder = 3;
  grp.add(disc);
  var soldiers = [];
  if (kind !== 'caravan') {
    [[-1.9, -2.2], [0, -2.2], [1.9, -2.2], [-1.9, -3.8], [0, -3.8], [1.9, -3.8]].forEach(function (p) {
      var ph = makePhalanx(ev.c, 2, 2);
      ph.scale.set(2.2, 2.2, 2.2);
      ph.position.set(p[0], 0, p[1]);
      grp.add(ph); soldiers.push(ph);
    });
    var banner = new THREE.Mesh(new THREE.PlaneGeometry(1.5, 0.9), new THREE.MeshStandardMaterial({ color: new THREE.Color(ev.c), roughness: .85, side: THREE.DoubleSide }));
    banner.position.set(0, 4.4, -4.6); banner.rotation.y = Math.PI / 2; grp.add(banner);
  } else {
    /* 迁都：一辆小马车，不配小人 */
    var wg = makeWagon(ev.c);
    wg.scale.setScalar(3.0);
    wg.position.set(0, 0, -0.9);
    grp.add(wg); soldiers.push(wg);
  }
  UNITG.add(grp);
  return { grp: grp, curve: curve, delay: delay, span: span, u: 0, hit: false, soldiers: soldiers, kind: kind };
}

function makeRoute(curve, color) {
  var len = curve.getLength();
  var n = Math.max(7, Math.min(30, Math.round(len / 3.4)));
  var grp = new THREE.Group();
  var shape = new THREE.Shape();
  shape.moveTo(0, 1.05); shape.lineTo(-0.62, -0.55); shape.lineTo(0, -0.18); shape.lineTo(0.62, -0.55);
  var geo = new THREE.ShapeGeometry(shape);
  geo.rotateX(Math.PI / 2);
  var mat = new THREE.MeshBasicMaterial({
    color: new THREE.Color(color), transparent: true, opacity: 0.9,
    side: THREE.DoubleSide, depthWrite: false
  });
  for (var i = 0; i < n; i++) {
    var u = (i + 0.5) / n;
    var p = curve.getPointAt(u), t2 = curve.getPointAt(Math.min(1, u + 0.01));
    var m = new THREE.Mesh(geo, mat);
    m.position.set(p.x, terrainH(p.x, p.z) + 0.3, p.z);
    m.rotation.y = Math.atan2(t2.x - p.x, t2.z - p.z);
    m.renderOrder = 11;
    m.visible = false;
    grp.add(m);
  }
  grp.userData.n = n;
  UNITG.add(grp);
  return grp;
}

/* 守军：站在城墙顶上，四面朝外 */
function garrisonCity(id, hex) {
  var o = cityObjs[id]; if (!o) return null;
  var g = new THREE.Group();
  var defs = [];
  var slots = [
    [-1.02, 1.54, 0], [0, 1.54, 0], [1.02, 1.54, 0],
    [-1.02, -1.54, Math.PI], [0, -1.54, Math.PI], [1.02, -1.54, Math.PI],
    [1.54, -0.74, Math.PI / 2], [1.54, 0.74, Math.PI / 2],
    [-1.54, -0.74, -Math.PI / 2], [-1.54, 0.74, -Math.PI / 2]
  ];
  slots.forEach(function (sl) {
    var m = makeSoldier(hex);
    m.scale.setScalar(0.94);
    m.position.set(sl[0], 1.94, sl[1]);
    m.rotation.y = sl[2];
    g.add(m); defs.push(m);
  });
  o.g.add(g);
  o.garrison = g; o.defs = defs;
  return g;
}

var SIEGE = null, FLASHES = [];
function buildSiege(id, hex) {
  var c = CITIES[id];
  var v = P(c.lon, c.lat); v.x += (c.dx || 0); v.z += (c.dz || 0);
  var g = new THREE.Group();
  g.position.set(v.x, terrainH(v.x, v.z) + 0.03, v.z);
  UNITG.add(g);
  var units = [], N = 12;
  for (var i = 0; i < N; i++) {
    var a = i / N * Math.PI * 2 + 0.16;
    var s = makeSoldier(hex);
    s.scale.setScalar(1.14);
    s.userData.a = a;
    s.position.set(Math.cos(a) * 5.6, 0, Math.sin(a) * 5.6);
    s.rotation.y = Math.atan2(-Math.cos(a), -Math.sin(a));
    g.add(s); units.push(s);
  }
  SIEGE = { g: g, units: units, id: id };
}

function updateSiege(p) {
  if (!SIEGE) return;
  var o = cityObjs[SIEGE.id];
  var k = Math.min(1, Math.max(0, (p - 0.50) / 0.12));
  var e = k * k * (3 - 2 * k);
  var rad = 5.6 - 1.4 * e;
  var fight = p > 0.62 && p < 0.85;
  var lunge = fight ? (0.18 + 0.14 * Math.sin((p - 0.62) * 110)) : 0;
  var cc = CITIES[SIEGE.id], cx = SIEGE.g.position.x, cz = SIEGE.g.position.z, gy = SIEGE.g.position.y;
  SIEGE.units.forEach(function (s, i) {
    var a = s.userData.a, rr = rad - lunge * (i % 2 ? 1 : 0.35);
    var wx = cx + Math.cos(a) * rr, wz = cz + Math.sin(a) * rr;
    var ty = Math.max(0.02, Math.min(0.75, terrainH(wx, wz) - gy));
    s.position.set(Math.cos(a) * rr, ty + 0.03 + Math.abs(Math.sin(p * 40 + i)) * 0.05, Math.sin(a) * rr);
    s.rotation.z = fight ? Math.sin(p * 70 + i) * 0.09 : 0;
  });
  if (o) {
    var wy = o.g.position.y;
    if (o.defs) o.defs.forEach(function (d, i) {
      var fall = 0.835 + i * 0.005;
      if (p > fall) {
        var q = Math.min(1, (p - fall) / 0.055);
        d.scale.y = 0.94 * (1 - 0.86 * q);
        d.position.y = 1.94 - 0.8 * q;
        d.rotation.z = 0.55 * q;
      } else if (fight) {
        d.position.y = 1.94 + Math.abs(Math.sin(p * 58 + i * 1.6)) * 0.05;
        d.rotation.z = Math.sin(p * 52 + i) * 0.06;
      }
    });
    if (fight && Math.random() < 0.22) {
      var a2 = Math.random() * Math.PI * 2;
      flashAt(o.g.position.x + Math.cos(a2) * 1.55, wy + 2.0, o.g.position.z + Math.sin(a2) * 1.55);
    }
  }
}

function flashAt(x, y, z) {
  var g = new THREE.Group(); g.position.set(x, y, z);
  H2.st.world.add(g);
  var ring = new THREE.Mesh(new THREE.RingGeometry(0.22, 0.4, 18),
    new THREE.MeshBasicMaterial({ color: 0xFFD98A, transparent: true, opacity: 0.95, side: THREE.DoubleSide, depthTest: false }));
  ring.rotation.x = -Math.PI / 2; ring.renderOrder = 12; g.add(ring);
  FLASHES.push({ g: g, ring: ring, t: 0 });
}
function updateFlashes() {
  for (var i = FLASHES.length - 1; i >= 0; i--) {
    var f = FLASHES[i]; f.t += 0.055;
    if (f.t >= 1) { H2.st.world.remove(f.g); FLASHES.splice(i, 1); continue; }
    f.ring.scale.setScalar(0.8 + f.t * 2.4);
    f.ring.material.opacity = 1 - f.t;
  }
}

/* 把行军终点从城心退到城外，避免队伍走进城里 */
function trimCurve(cur, dist) {
  var end = cur.getPointAt(1), t = 0.99;
  for (var k = 0; k < 60; k++) {
    if (cur.getPointAt(t).distanceTo(end) >= dist) break;
    t -= 0.015;
  }
  var pts = [];
  for (var i = 0; i <= 24; i++) pts.push(cur.getPointAt(Math.max(0, t) * i / 24));
  var c2 = new THREE.CatmullRomCurve3(pts, false, 'catmullrom', 0.35);
  c2.arcLengthDivisions = 400;
  return c2;
}

function buildBurst(text, hex) {
  var g = new THREE.Group();
  var ring = new THREE.Mesh(new THREE.RingGeometry(1.15, 1.9, 48),
    new THREE.MeshBasicMaterial({ color: new THREE.Color(hex), transparent: true, opacity: 0.95, side: THREE.DoubleSide, depthTest: false }));
  ring.rotation.x = -Math.PI / 2; ring.position.y = 0.24; ring.renderOrder = 15;
  g.add(ring);
  var lab = makeLabel(text, hex, true);
  lab.position.set(0, 5.2, 0);
  lab.scale.set(7.2, 7.2 * 0.344, 1);
  g.add(lab);
  return { g: g, ring: ring, sp: lab, t: 0 };
}

function placeColumn(col, u) {
  var p = col.curve.getPointAt(Math.min(0.999, u));
  var t2 = col.curve.getPointAt(Math.min(1, u + 0.004));
  var y = terrainH(p.x, p.z);
  col.grp.position.set(p.x, y + 0.03, p.z);
  var ang = Math.atan2(t2.x - p.x, t2.z - p.z);
  col.grp.rotation.y = ang;
  col.soldiers.forEach(function (s, k) {
    s.position.y = Math.abs(Math.sin((u * 60) + k * 1.7)) * 0.06;
  });
}

function fireBurst(id, text, hex) {
  var c = CITIES[id] || { lon: 0, lat: 0 };
  var b = buildBurst(text, hex);
  var v = P(c.lon, c.lat); v.x += (c.dx || 0); v.z += (c.dz || 0);
  b.g.position.set(v.x, terrainH(v.x, v.z) + 0.4, v.z);
  H2.st.world.add(b.g);
  BURSTS.push(b);
}

function clearBursts() {
  BURSTS.forEach(function (b) { H2.st.world.remove(b.g); });
  BURSTS = [];
}

var ANIM = { cols: [], t0: 0, dur: 0, ev: null, mode: '' };

function cityAlive(id, i) {
  var c = CITIES[id]; if (!c) return true;
  return i >= (c.born == null ? 0 : c.born) && i < (c.died == null ? 99 : c.died);
}
function syncCityLifespan(i, keep) {
  Object.keys(cityObjs).forEach(function (id) {
    var o = cityObjs[id], c = CITIES[id]; if (!o || !c) return;
    var born = (c.born == null ? 0 : c.born), died = (c.died == null ? 99 : c.died);
    var dead = i >= died;
    if (keep && keep.indexOf(id) < 0) dead = true;
    o.g.visible = !dead;
    /* 未到时代的城仍留在沙盘上，但不标名字；已亡的城整座撤掉，避免与后世都城重叠 */
    if (o.label) o.label.visible = !dead && i >= born;
  });
}

function play(i, instant) {
  if (!H2.st) return;
  i = Math.max(0, Math.min(EV.length - 1, i));
  H2.i = i;
  var ev = EV[i];
  renderSide(i);
  $$('#ev-strip .ev-chip').forEach(function (b, k) {
    b.classList.toggle('on', k === i);
    b.classList.toggle('done', k < i);
  });

  Object.keys(CITIES).forEach(function (id) { setCityState(id, null); });
  var keep = null;
  if (ev.type === 'war') keep = [ev.from, ev.to].concat(ev.pre ? Object.keys(ev.pre) : []);
  else if (ev.type === 'rise') keep = [ev.at];
  syncCityLifespan(i, keep);
  applyState(stateBefore(i));
  if (ev.pre) applyState(ev.pre);
  if (ev.type === 'unify') {
    applyState({ han: C_LIU, zhao: C_LIU, wei: C_LIU, chu: C_LIU, yan: C_LIU, qi: C_LIU });
  }
  clearUnits();
  clearBursts();
  if (H2.st.qr) { H2.st.world.remove(H2.st.qr); H2.st.qr = null; }

  ANIM.ev = ev; ANIM.cols = []; ANIM.mode = ev.type;
  ANIM._flag = 0; ANIM._seal = 0; ANIM._sh = 0; ANIM._b = 0;
  ANIM.defC = (ev.pre && ev.pre[ev.to]) || (ev.to && stateBefore(i)[ev.to]) || (ev.to === 'muye' ? C_SHANG : '#8A7A62');
  UNITG = new THREE.Group();
  H2.st.world.add(UNITG);

  if (ev.type === 'rise') {
    var fo = cityObjs[ev.at];
    if (fo) { fo.flag.visible = true; fo.fMat.color.set(ev.c); fo.flag.scale.y = 0.02; }
  } else if (ev.type === 'unify') {
    ev.targets.forEach(function (tid, k) {
      var c = curveFrom(ev, ev.paths[k]);
      ANIM.cols.push(makeColumn(ev, c, k * 0.105, 0.46, 'war'));
      if (k === 0) ANIM.route = makeRoute(c, ev.c);
    });
  } else {
    if (ev.quanrong) {
      var q = new THREE.Group();
      var qs = makeSoldier('#8C3B2C'); qs.scale.set(1.15, 1.15, 1.15);
      var qh = makeHorse(); qh.position.set(0.55, 0, -0.35); qh.rotation.y = 0.5;
      q.add(qs); q.add(qh);
      var w = P(ev.quanrong[0], ev.quanrong[1]);
      q.position.set(w.x, terrainH(w.x, w.z) + 0.03, w.z);
      UNITG.add(q);
      H2.st.qr = q;
    }
    var cur = curveFrom(ev, ev.path);
    if (ev.type === 'war') cur = trimCurve(cur, 5.7);
    ANIM.cols.push(makeColumn(ev, cur, 0.02, ev.type === 'war' ? 0.50 : 0.80, ev.type === 'move' ? 'caravan' : 'war'));
    ANIM.route = makeRoute(cur, ev.type === 'move' ? '#8A99A8' : ev.c);
    if (ev.type === 'war' && CITIES[ev.to]) {
      garrisonCity(ev.to, ANIM.defC);
      ANIM._def = 1;
    }
  }

  /* 镜头：每个事件飞到事发地，做局部特写 */
  if (ev.type === 'unify') {
    focusAt(-1, 2, 176, 0.96);
  } else if (ev.type === 'rise') {
    var c0 = CITIES[ev.at];
    if (c0) focusAt(P(c0.lon, c0.lat).x + (c0.dx || 0), P(c0.lon, c0.lat).z + (c0.dz || 0), 92, 0.90);
  } else if (ev.type === 'war' && CITIES[ev.to]) {
    var B0 = CITIES[ev.to];
    var tvv = P(B0.lon, B0.lat); tvv.x += (B0.dx || 0); tvv.z += (B0.dz || 0);
    focusAt(tvv.x, tvv.z, 50, 0.74);
  } else {
    var A = CITIES[ev.from], B = CITIES[ev.to];
    if (A && B) {
      var p1 = P(A.lon, A.lat), p2 = P(B.lon, B.lat);
      p1.x += (A.dx || 0); p1.z += (A.dz || 0); p2.x += (B.dx || 0); p2.z += (B.dz || 0);
      var mx = (p1.x + p2.x) / 2, mz = (p1.z + p2.z) / 2;
      var span = Math.hypot(p2.x - p1.x, p2.z - p1.z);
      focusAt(mx, mz, ev.type === 'move' ? 40 : Math.max(68, Math.min(96, span * 0.8 + 54)), ev.type === 'move' ? 0.84 : 0.90);
    }
  }

  ANIM.routeSpan = ev.type === 'war' ? 0.50 : (ev.type === 'unify' ? 0.46 : 0.78);
  ANIM.dur = ev.dur || 3000;
  ANIM.t0 = performance.now();
  H2.playing = true;
  H2.st.dirty = true;
  h2frame();
}

function focusAt(x, z, r, phi) {
  var st = H2.st; if (!st) return;
  st.fx = x; st.fz = z; st.fr = r; st.fphi = phi;
  st.fty = terrainH(x, z) * 0.75 + 1.0;
  st.auto = false; st.dirty = true;
}
function camEase() {
  var st = H2.st; if (!st) return;
  var k = 0.2, e = 0;
  ['tx:fx', 'tz:fz', 'ty:fty', 'r:fr', 'phi:fphi'].forEach(function (pair) {
    var a = pair.split(':'), cur = st[a[0]], tgt = st[a[1]], d = tgt - cur;
    if (Math.abs(d) > 1e-4) { st[a[0]] = cur + d * k; e = 1; }
  });
  if (e) st.dirty = true;
}

function h2frame() {
  camEase();
  var st0 = H2.st;
  if (st0) {
    var kk = st0.r / 148;
    for (var li = 0; li < LBLSPR.length; li++) {
      var sp = LBLSPR[li], b = sp.userData.base || 5.6;
      sp.scale.set(b * kk, b * kk * 176 / 512, 1);
      var geo = sp.userData.geo;
      if (geo) sp.visible = st0.r > 98;
      else if (sp.userData.major === 0) sp.visible = st0.r < 132;
    }
  }
  if (H2.playing) {
    var p = Math.min(1, (performance.now() - ANIM.t0) / ANIM.dur);
    drawFrame(p);
    H2.st.dirty = true;
    if (p >= 1) { H2.playing = false; finish(); }
  }
  if (H2.st && H2.st.auto) { H2.st.theta += 0.0022; H2.st.dirty = true; }
  if (H2.st && H2.st.dirty) { H2.st.render(); H2.st.dirty = false; }
}
function step() { h2frame(); }

function drawFrame(p) {
  var ev = ANIM.ev;

  if (ev.type === 'rise') {
    var o = cityObjs[ev.at];
    if (o) {
      var k = Math.min(1, p / 0.5);
      o.flag.scale.y = 0.03 + 0.97 * (k * k * (3 - 2 * k));
    }
    if (!ANIM._b && p > 0.42) {
      ANIM._b = 1;
      fireBurst(ev.at, '夏', ev.c);
    }
    updateBursts();
    return;
  }

  if (ANIM.route) {
    var ru = Math.min(1, Math.max(0, (p - 0.02) / (ANIM.routeSpan || 0.8)));
    var rn = ANIM.route.userData.n, rk = Math.floor(ru * rn);
    ANIM.route.children.forEach(function (m, k) { m.visible = k <= rk; });
  }
  ANIM.cols.forEach(function (col) {
    var u = Math.max(0, Math.min(1, (p - col.delay) / col.span));
    col.u = u;
    placeColumn(col, u);
    if (u >= 0.99 && !col.hit) {
      col.hit = true;
    }
  });

  if (ev.type === 'unify') {
    ev.targets.forEach(function (tid, k) {
      var col = ANIM.cols[k];
      if (col.u >= 0.985) {
        setCityState(tid, null);
        if (!col.burst) { col.burst = 1; fireBurst(tid, '亡', '#8C3B2C'); }
      } else if (col.u > 0.02) {
        setCityState(tid, C_LIU);
      }
    });
    if (p > 0.92 && !ANIM._seal) {
      ANIM._seal = 1;
      /* 咸阳立旗 */
      setCityState('xianyang', C_QIN);
    }
  } else if (ev.type === 'war') {
    var col0 = ANIM.cols[0];
    if (p >= 0.50 && !SIEGE) {
      col0.grp.visible = false;
      buildSiege(ev.to, ev.c);
    }
    updateSiege(p);
    if (p > 0.86 && !ANIM._flag) {
      ANIM._flag = 1;
      var cf0 = cityObjs[ev.to];
      if (cf0) { cf0.flag.visible = true; cf0.fMat.color.set(ev.c); cf0.flag.scale.y = 0.03; }
    }
    if (ANIM._flag) {
      var kf = Math.min(1, (p - 0.86) / 0.10);
      var cf1 = cityObjs[ev.to];
      if (cf1) cf1.flag.scale.y = 0.03 + 0.97 * (kf * kf * (3 - 2 * kf));
    }
    if (p > 0.95 && !col0.burst) {
      col0.burst = 1;
      var t = (ev.to === 'haojing') ? '破' : (ev.era === '商' ? '亡' : '克');
      fireBurst(ev.to, t, '#8C3B2C');
      if (ev.to === 'xia' || ev.to === 'muye' || ev.to === 'haojing') {
        if (ev.post[ev.to] === C_DEAD) setCityState(ev.to, null);
      }
      if (ev.to === 'muye') setCityState('zhaoge', null);
    }
  } else if (ev.type === 'rebel') {
    var c1 = ANIM.cols[0];
    if (c1.u > 0.55) {
      var o2 = cityObjs['haojing'];
      if (o2 && !ANIM._sh) {
        ANIM._sh = 1;
        var b = buildBurst('乱', '#8C3B2C');
        var v = P(CITIES.haojing.lon, CITIES.haojing.lat);
        b.g.position.set(v.x, terrainH(v.x, v.z) + 0.3, v.z);
        H2.st.world.add(b.g); BURSTS.push(b);
      }
    }
    if (c1.u >= 0.97 && !c1.burst) {
      c1.burst = 1;
      fireBurst('zhi', '逃亡', '#8C3B2C');
    }
  } else if (ev.type === 'move') {
    var c2 = ANIM.cols[0];
    if (c2) {
      var wp2 = new THREE.Vector3(); c2.grp.getWorldPosition(wp2);
      H2.st.tx = wp2.x; H2.st.tz = wp2.z; H2.st.ty = wp2.y + 0.85;
    }
    if (c2.u > 0.72) {
      var of = cityObjs[ev.from];
      if (of) of.flag.scale.y = Math.max(0.03, 1 - (c2.u - 0.72) / 0.18);
    }
    if (c2.u > 0.80) {
      var nf = cityObjs[ev.to];
      if (nf) {
        var kk = Math.min(1, (c2.u - 0.80) / 0.20);
        nf.flag.visible = true;
        nf.fMat.color.set(ev.c);
        nf.flag.scale.y = 0.03 + 0.97 * kk;
      }
    }
  }

  updateBursts();
  updateClashes();
  updateFlashes();
}

var CLASHES = [];
function clashAt(x, z, cA, cB) {
  var g = new THREE.Group();
  g.position.set(x, terrainH(x, z) + 0.05, z);
  H2.st.world.add(g);
  var A = [], B = [];
  for (var i = 0; i < 7; i++) {
    var a = makeSoldier(cA); a.scale.setScalar(1.05);
    a.position.set((i - 3) * 0.42, 0, -1.5 - Math.random() * 0.4);
    a.rotation.y = Math.PI; g.add(a); A.push(a);
    var b = makeSoldier(cB); b.scale.setScalar(1.05);
    b.position.set((i - 3) * 0.42 + 0.2, 0, 1.5 + Math.random() * 0.4);
    g.add(b); B.push(b);
  }
  var parts = [];
  var pg = new THREE.BufferGeometry();
  var pn = 26, arr = new Float32Array(pn * 3);
  for (var k = 0; k < pn; k++) { arr[k * 3] = (Math.random() - .5) * 3; arr[k * 3 + 1] = 0.6 + Math.random() * 0.8; arr[k * 3 + 2] = (Math.random() - .5) * 2; }
  pg.setAttribute('position', new THREE.BufferAttribute(arr, 3));
  var pm = new THREE.PointsMaterial({ color: 0xE4B34A, size: 0.22, transparent: true, opacity: 1 });
  var pts = new THREE.Points(pg, pm); g.add(pts);
  CLASHES.push({ g: g, A: A, B: B, pts: pts, t: 0 });
}

function updateClashes() {
  for (var i = CLASHES.length - 1; i >= 0; i--) {
    var c = CLASHES[i];
    c.t += 0.016;
    if (c.t > 2.4) { H2.st.world.remove(c.g); CLASHES.splice(i, 1); continue; }
    var k = Math.min(1, c.t / 0.55);
    var e = k * k * (3 - 2 * k);
    c.A.forEach(function (a, j) { a.position.z = -1.5 + e * 1.15 + Math.sin(c.t * 22 + j) * 0.06; a.rotation.z = Math.sin(c.t * 18 + j) * 0.12; });
    c.B.forEach(function (b, j) { b.position.z = 1.5 - e * 1.15 + Math.cos(c.t * 20 + j) * 0.06; b.rotation.z = Math.cos(c.t * 17 + j) * 0.12; });
    if (c.t > 1.5) {
      var f = Math.max(0, 1 - (c.t - 1.5) / 0.8);
      c.A.concat(c.B).forEach(function (s, j) { s.scale.y = Math.max(0.15, f); s.position.y = (1 - f) * -0.2; });
    }
    c.pts.material.opacity = Math.max(0, 1 - c.t / 1.4);
    c.pts.position.y = Math.min(1.2, c.t * 0.9);
  }
}

function updateBursts() {
  for (var i = BURSTS.length - 1; i >= 0; i--) {
    var b = BURSTS[i];
    b.t += 0.028;
    if (b.t >= 1) { H2.st.world.remove(b.g); BURSTS.splice(i, 1); continue; }
    var e = 1 - Math.pow(1 - b.t, 2);
    b.ring.scale.setScalar(0.6 + e * 4.4);
    b.ring.material.opacity = (1 - b.t) * 0.9;
    b.sp.position.y = 4.6 + e * 1.6;
    b.sp.material.opacity = 1 - Math.pow(b.t, 3.2);
  }
}

function finish() {
  var ev = EV[H2.i];
  /* 归位：把城旗恢复到这一场的结局 */
  Object.keys(CITIES).forEach(function (id) { setCityState(id, null); });
  applyState(stateBefore(H2.i));
  if (ev.pre) applyState(ev.pre);
  applyState(ev.post || {});
  if (ev.type === 'unify') {
    setCityState('xianyang', C_QIN);
  }
  if (ev.type === 'move') {
    var f = cityObjs[ev.from]; if (f) f.flag.visible = false;
  }
  if (H2.st.qr) { H2.st.world.remove(H2.st.qr); H2.st.qr = null; }
  clearUnits();
  syncCityLifespan(H2.i);
  H2.st.dirty = true;
  if (H2.chain) {
    var nxt = H2.i + 1;
    if (nxt < EV.length) H2.timer = setTimeout(function () { play(nxt); }, 1000);
    else { H2.chain = false; var a = $('#ev-play'); a.classList.remove('on'); a.textContent = '▶ 连播八场'; }
  }
}

/* ---------- 侧栏 / 时间条 ---------- */
function renderSide(i) {
  var e = EV[i];
  var h = '<div class="side-in">';
  h += '<div class="g1"><div class="side-k"><span class="era" style="color:' + e.c + ';background:' + e.c + '14">' + e.era + ' · ' + e.y + ' 年</span>' +
    '<span class="ord">第 ' + (i + 1) + ' / ' + EV.length + ' 场</span></div>' +
    '<h3>' + e.t + '</h3><p class="sub">' + e.s + '</p></div>';
  h += '<div class="g2 cq">';
  h += '<div class="c"><em>因</em><p>' + e.cause + '</p></div>';
  h += '<div class="arw"><i></i><b>于是</b></div>';
  h += '<div class="c res"><em>果</em><p>' + e.res + '</p></div>';
  h += '</div>';
  h += '<div class="g3">';
  h += '<div class="side-pp"><div><b>人物</b><span>' + WHO[i] + '</span></div><div><b>地点</b><span>' + WHERE[i] + '</span></div></div>';
  if (typeof PHKEY !== 'undefined' && PHKEY[i]) h += '<button class="ph-btn" data-ph="' + PHKEY[i] + '">▣ 看遗址照片<span>实景对照</span></button>';
  h += '<div class="side-kp"><b>考点</b><span>' + e.kp + '</span></div>';
  h += '<div class="side-ask"><b>问法</b><span>' + e.ask + '</span></div>';
  h += '</div>';
  h += '<div class="g4 side-map"><s>◎</s>' + e.map + '</div>';
  h += '<div class="chainv"><div class="cv-h">一条链 · 点任一环可重演</div>';
  EV.forEach(function (x, k) {
    h += '<div class="cv ' + (k === i ? 'on' : (k < i ? 'past' : 'future')) + '" data-i="' + k + '">' +
      '<i style="background:' + x.c + '"></i><span class="yy">' + x.y + '</span><span class="nm">' + x.t + '</span>' +
      (k < i ? '<u>✓</u>' : '') + '</div>';
  });
  h += '</div></div>';
  h += '<em class="side-wm" style="color:' + e.c + '">' + e.era.charAt(0) + '</em>';
  $('#ev-side').innerHTML = h;
  var pb = $('#ev-side .ph-btn');
  if (pb) pb.addEventListener('click', function () { showPhoto(pb.getAttribute('data-ph')); });
  $$('#ev-side .cv').forEach(function (r) {
    r.addEventListener('click', function () { stopChain(); play(+r.getAttribute('data-i')); });
  });
}

function renderStrip() {
  var box = $('#ev-strip');
  if (box.dataset.built) return;
  box.dataset.built = '1';
  var h = '';
  EV.forEach(function (e, i) {
    h += '<button class="ev-chip" data-i="' + i + '"><i class="tint" style="background:' + e.c + '"></i>' +
      '<span class="yr">' + e.y + '</span><span class="nm">' + e.t + '</span></button>';
  });
  box.innerHTML = h;
  box.addEventListener('click', function (ev2) {
    var b = ev2.target.closest('.ev-chip');
    if (!b) return;
    stopChain();
    play(+b.getAttribute('data-i'));
  });
}

function stopChain() {
  H2.chain = false;
  if (H2.timer) { clearTimeout(H2.timer); H2.timer = 0; }
  var a = $('#ev-play');
  if (a) { a.classList.remove('on'); a.textContent = '▶ 连播八场'; }
}

/* ---------- 主循环 ---------- */
function loop() {
  h2frame();
  requestAnimationFrame(loop);
}

/* ---------- 入口 ---------- */
function initH2() {
  if (!H2.built) {
    var cv = $('#ev-cv');
    H2.st = buildScene(cv);
    initMats();
    buildSandbox(H2.st);
    Object.keys(CITIES).forEach(function (id) { cityObjs[id] = buildCity(id, H2.st); });
    H2.built = true;
    renderStrip();
    renderSide(0);
    H2.st.resize();
    loop();
    setInterval(h2frame, 33);
    setTimeout(function () { H2.st.resize(); play(0); wideShot(); }, 80);
    return;
  }
  H2.st.resize();
  play(H2.i, true);
  wideShot();
  layoutH2();
}
function wideShot() {
  var st = H2.st; if (!st) return;
  if (H2.i != null) syncCityLifespan(H2.i);
  var hh = (st.canvas && st.canvas.clientHeight) || 780;
  var k = Math.max(0.86, Math.min(1.0, hh / 780));
  st.fx = 0; st.fz = 0; st.fr = 196 * k; st.fphi = 1.0 + 0.09 * k; st.fty = 0.2;
  st.r = st.fr;
}
function layoutH2() { if (H2.st) H2.st.resize(); }
window.addEventListener('resize', function () { layoutH2(); });

window.addEventListener('load', function () {
  var a = document.getElementById('ev-play'), b = document.getElementById('ev-replay');
  if (a) a.addEventListener('click', function () {
    if (H2.chain) { stopChain(); return; }
    H2.chain = true;
    a.classList.add('on');
    a.textContent = '■ 停止连播';
    play(0);
  });
  if (b) b.addEventListener('click', function () { stopChain(); play(H2.i); });
  $$('#ev-stage .tools button').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var v = btn.getAttribute('data-v');
      $$('#ev-stage .tools button').forEach(function (x) { x.classList.remove('on'); });
      btn.classList.add('on');
      if (v === 'bird') { H2.st.fphi = 1.22; H2.st.fr = 190; H2.st.fx = 0; H2.st.fz = 0; H2.st.fty = 0.2; H2.st.auto = false; }
      if (v === 'tilt') { H2.st.fphi = 0.90; H2.st.fr = 132; H2.st.auto = false; }
      if (v === 'spin') { H2.st.auto = !H2.st.auto; }
      if (v === 'reset') { H2.st.phi = 0.95; H2.st.r = 148; H2.st.theta = -0.10; H2.st.fx = 0; H2.st.fz = 0; H2.st.fty = 0.2; H2.st.fr = 148; H2.st.fphi = 0.95; H2.st.tx = 0; H2.st.tz = 0; H2.st.ty = 0.2; H2.st.auto = false; }
      H2.st.dirty = true;
    });
  });
});
