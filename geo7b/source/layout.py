"""地理七下统一版面（对齐 main 地理七上）+ 动画模块共享页（单课/章套用同一来源）。

动画互动外壳（14 模块共用，app.js 驱动）：
- 每模块在 anims_*.py 中声明 dur（时间轴秒数）、steps（分步：part/label/desc/at/vals）
  与 readouts（读数名/单位/小数位）；舞台 SVG 内以 data-part="…" 标记部件。
- 外壳提供播放/暂停、进度拖拽、上一步/下一步、重播；进度经 Web Animations API
  同步 scrub 模块内全部 CSS 动画，步进高亮舞台部件与右侧分步讲解双向联动，
  读数在各步锚点间插值。prefers-reduced-motion 时停在终帧静态呈现。
"""
import json
try:
    from anims_a import ANIMS_A
except Exception:
    ANIMS_A = {}
try:
    from anims_b import ANIMS_B
except Exception:
    ANIMS_B = {}
try:
    from anims_c import ANIMS_C
except Exception:
    ANIMS_C = {}

ANIMS = {}
for _d in (ANIMS_A, ANIMS_B, ANIMS_C):
    ANIMS.update(_d)

LESSON_ANIMS = {
    "07-1": ["asia_profile", "monsoon"], "07-2": ["monsoon"],
    "08-1": ["japan_subduction"], "08-2": ["malacca"], "08-3": ["monsoon"],
    "08-4": ["russia_rail"], "08-x": ["malacca"], "09-1": ["oil_routes"], "09-2": ["europe_westerlies"],
    "09-3": ["africa_climate", "rift"], "09-4": ["australia_rain"],
    "10-1": ["usa_profile"], "10-2": ["brazil_carbon"], "10-x": ["brazil_carbon"],
    "11-1": ["antarctic_ice", "polar_compare"],
}
CHAPTER_ANIMS = {
    "07": ["asia_profile", "monsoon"], "08": ["japan_subduction", "malacca"],
    "09": ["africa_climate", "rift", "oil_routes"], "10": ["usa_profile", "brazil_carbon"],
    "11": ["antarctic_ice", "polar_compare"],
}

CRUMB = ('<div class="uni-crumb"><a class="uc-brand" href="../"><i></i>初中三年</a>'
         '<nav><a href="../">门户</a><span>/</span><a href="../geo/">地理</a><span>/</span>'
         '<b>{cur}</b></nav></div>')

NAV_SHORT = {
    "asia_profile": "亚洲地势水系", "monsoon": "亚洲季风", "japan_subduction": "日本板块俯冲",
    "malacca": "马六甲海峡", "africa_climate": "非洲气候带", "rift": "东非大裂谷",
    "europe_westerlies": "欧洲西风暖流", "oil_routes": "西亚石油路线", "russia_rail": "俄罗斯大铁路",
    "usa_profile": "美国剖面农业", "australia_rain": "澳大利亚降水", "brazil_carbon": "巴西雨林碳汇",
    "antarctic_ice": "南极冰盖科考", "polar_compare": "两极对比",
}

_ICO_PLAY = '<svg class="ico-play" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4.5v15l13-7.5z"/></svg>'
_ICO_PAUSE = '<svg class="ico-pause" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 4.5h4.2v15H6zM13.8 4.5H18v15h-4.2z"/></svg>'
_ICO_PREV = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 5h2.6v14H6zM19 5v14L9.5 12z"/></svg>'
_ICO_NEXT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15.4 5H18v14h-2.6zM5 5v14l9.5-7z"/></svg>'
_ICO_REPLAY = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5a7 7 0 1 1-6.32 4.05'
               'L3.5 6.6 4.9 4.4l2.3 3.5A8.6 8.6 0 1 0 12 3.4z" transform="translate(0 .6)"/></svg>')


def anim_pages(keys):
    """左大舞台动画 + 右讲解（分步看/想一想/记一记），单课与章课件引用同一页。

    共享控制外壳：播放/暂停、上一步/下一步、重播、进度条、实时读数；
    步骤元数据以 JSON 嵌入本页，app.js 据此驱动时间轴与双向联动高亮。
    """
    out, names = [], []
    for k in keys:
        a = ANIMS.get(k)
        if not a:
            continue
        names.append(a.get("nav") or NAV_SHORT.get(k) or a["title"])
        steps = a.get("steps") or []
        meta = {"dur": a.get("dur", 10), "loop": a.get("loop", "wrap"), "steps": steps,
                "readouts": a.get("readouts") or []}
        chips = "".join(
            '<button type="button" class="ac-step" data-part="%s" data-i="%d">'
            '<i>%d</i><span>%s</span></button>' % (s["part"], i, i + 1, s["label"])
            for i, s in enumerate(steps))
        readouts = "".join(
            '<span class="ac-ro"><em>%s</em><b>—</b><small>%s</small></span>' % (r[0], r[1])
            for r in meta["readouts"])
        steps_card = (
            '<div class="animsteps"><div class="as-head"><b>分步看</b>'
            '<span>点步骤或图中部件定位</span></div>'
            '<div class="as-chips">%s</div>'
            '<p class="as-desc"></p></div>' % chips) if steps else ""
        out.append(
            '<section class="page animpage" data-anim="%s"><div class="bar"><span class="mark"></span>'
            '<h2>%s</h2><span class="tag">动画演示 · 可播放 / 分步 / 拖动进度</span></div>'
            '<div class="animgrid"><div class="animstage">%s'
            '<div class="ac-readouts">%s</div>'
            '<div class="animctl">'
            '<button type="button" class="ac-btn ac-play" aria-label="暂停动画">%s%s</button>'
            '<button type="button" class="ac-btn ac-prev" aria-label="上一步">%s</button>'
            '<button type="button" class="ac-btn ac-next" aria-label="下一步">%s</button>'
            '<button type="button" class="ac-btn ac-replay" aria-label="重播动画">%s</button>'
            '<input type="range" class="ac-scrub" min="0" max="1000" step="1" value="0"'
            ' aria-label="动画进度（可拖动或用方向键）">'
            '<span class="ac-pos" aria-hidden="true"></span></div>'
            '<p class="animcap">%s</p></div>'
            '<aside class="animside">%s<div class="think"><b>想一想</b><p>%s</p></div>'
            '<div class="remember"><b>记一记</b><p>%s</p></div></aside></div>'
            '<script type="application/json" class="anim-meta">%s</script></section>'
            % (k, a["title"], a["html"], readouts, _ICO_PAUSE, _ICO_PLAY,
               _ICO_PREV, _ICO_NEXT, _ICO_REPLAY, a.get("caption", ""),
               steps_card, a.get("think", ""), a.get("remember", ""),
               json.dumps(meta, ensure_ascii=False)))
    return out, names

EXTRA_CSS = """
/* ===== 统一版面对齐 main 地理七上：纸面/白卡/墨色/地理绿 ===== */
:root{--paper:#F6F1E7;--paper2:#FFFDF8;--ink:#2B2620;--dim:#6F6557;--line:#E3D9C8;
--accent:#2E7D5B;--accent2:#A9793F;--shadow:0 10px 30px rgba(60,45,20,.10)}
body{background:#EFE7D6}
.stage{background:var(--paper);background-image:radial-gradient(rgba(60,45,20,.055) 1px,transparent 1.15px);background-size:22px 22px}
.uni-crumb{height:44px;display:flex;align-items:center;gap:18px;padding:0 26px;border-bottom:1px solid var(--line);
background:rgba(246,241,231,.92);font-size:13px;color:var(--dim);position:relative;z-index:5}
.uni-crumb .uc-brand{font-family:"Noto Serif SC",serif;font-size:15px;font-weight:700;letter-spacing:.06em;color:var(--ink);
display:inline-flex;align-items:center;gap:8px;text-decoration:none;height:44px}
.uni-crumb .uc-brand i{width:9px;height:9px;border-radius:50%;background:var(--accent)}
.uni-crumb nav{display:flex;gap:8px;align-items:center}
.uni-crumb a{color:var(--dim);text-decoration:none;display:inline-flex;align-items:center;height:44px}
.uni-crumb a:hover{color:var(--accent)} .uni-crumb b{color:var(--accent)}
/* 导航栏字体大小排列对齐 main（科学七下同值） */
header.nav{height:78px;padding:0 26px;gap:14px;background:rgba(255,253,248,.92)}
.brand{flex:0 1 auto;gap:11px}
.seal{width:42px;height:42px;border-radius:12px;font-size:20px;background:linear-gradient(135deg,#35936B,#1E5B41)}
.brand h1{font-size:17.3px;letter-spacing:1.6px}
.brand span.sub{font-size:11.3px;letter-spacing:1.2px}
nav.tabs{justify-content:flex-start;overflow-x:auto;overflow-y:hidden;gap:6px;scrollbar-width:none;padding:4px 2px;
-webkit-mask-image:linear-gradient(90deg,#000 92%,transparent);mask-image:linear-gradient(90deg,#000 92%,transparent)}
nav.tabs::-webkit-scrollbar{display:none}
nav.tabs button{font-size:16.2px;padding:9px 16px;min-height:44px;flex:none}
.pager{font-size:13px}.pager button{width:44px;height:44px;border-radius:999px;background:#FFFDF8}
main.pages{height:calc(900px - 44px - 78px)}
.card,.node,.qz,.q,.goal,.diagram,.spotpanel,.mitem{border-radius:18px;background:#FFFDF8}
figure .frame,.band .frame{border-radius:18px;background:#FFFDF8}
.spot{width:44px;height:44px}
.q>button{min-height:44px}.quiz .opts button{min-height:44px;border-radius:999px}
.animgrid{display:grid;grid-template-columns:1.55fr .75fr;gap:20px;flex:1;min-height:0}
.animstage{background:#FFFDF8;border:1px solid var(--line);border-radius:18px;box-shadow:var(--shadow);
padding:16px;display:flex;flex-direction:column;min-height:0}
.animstage svg{width:100%;flex:1;min-height:0}
/* ===== 动画共享控制外壳：播放/分步/重播/进度/读数（触控 ≥44px） ===== */
.animstage{position:relative}
.ac-readouts{display:flex;flex-wrap:wrap;gap:8px;padding-top:10px;min-height:44px;align-items:stretch}
.ac-ro{display:inline-flex;align-items:baseline;gap:7px;background:linear-gradient(180deg,#FFFDF8,#F7EFE0);
border:1px solid var(--line);border-radius:12px;padding:7px 14px;box-shadow:0 3px 10px rgba(60,45,20,.06)}
.ac-ro em{font-style:normal;font-size:12.5px;color:var(--dim);letter-spacing:.5px}
.ac-ro b{font-family:"Noto Serif SC",serif;font-size:21px;line-height:1;color:var(--accent);
font-variant-numeric:tabular-nums;min-width:2.2ch;text-align:right}
.ac-ro small{font-size:12px;color:var(--accent2);font-weight:700}
.animctl{display:flex;align-items:center;gap:8px;padding-top:8px}
.ac-btn{flex:none;width:44px;height:44px;border-radius:999px;border:1px solid var(--line);
background:#FFFDF8;cursor:pointer;display:grid;place-items:center;color:var(--accent);
transition:border-color .18s,background .18s,transform .12s}
.ac-btn svg{width:20px;height:20px;fill:currentColor;display:block}
.ac-btn:hover{border-color:var(--accent);background:#F1F7F2}
.ac-btn:active{transform:scale(.94)}
.ac-btn:focus-visible,.ac-step:focus-visible,.ac-scrub:focus-visible{
outline:3px solid rgba(46,125,91,.45);outline-offset:2px}
.ac-play{background:var(--accent);border-color:var(--accent);color:#fff;width:52px}
.ac-play:hover{background:#256B4D;color:#fff}
.ac-play .ico-play{display:none}
.animpage.is-paused .ac-play .ico-play{display:block}
.animpage.is-paused .ac-play .ico-pause{display:none}
.ac-scrub{flex:1 1 auto;min-width:60px;height:44px;margin:0;accent-color:var(--accent);cursor:pointer;
background:transparent;-webkit-appearance:none;appearance:none}
.ac-scrub::-webkit-slider-runnable-track{height:8px;border-radius:99px;
background:linear-gradient(90deg,var(--accent) var(--fill,0%),#E7DCC6 var(--fill,0%))}
.ac-scrub::-webkit-slider-thumb{-webkit-appearance:none;width:26px;height:26px;margin-top:-9px;
border-radius:50%;background:#FFFDF8;border:3px solid var(--accent);
box-shadow:0 2px 8px rgba(60,45,20,.25);cursor:grab}
.ac-scrub::-moz-range-track{height:8px;border-radius:99px;background:#E7DCC6}
.ac-scrub::-moz-range-progress{height:8px;border-radius:99px;background:var(--accent)}
.ac-scrub::-moz-range-thumb{width:20px;height:20px;border-radius:50%;background:#FFFDF8;
border:3px solid var(--accent);box-shadow:0 2px 8px rgba(60,45,20,.25);cursor:grab}
.ac-pos{flex:none;font-size:12.5px;color:var(--dim);font-variant-numeric:tabular-nums;min-width:64px;text-align:right}
.animcap{margin:6px 2px 0;font-size:12.8px;line-height:1.65;color:var(--dim)}
/* 舞台部件联动高亮：当前步部件浮起发光，其余部件退淡（背景/标题不受影响） */
.animstage [data-part]{transition:opacity .35s ease,filter .35s ease;cursor:pointer}
.animstage.has-active [data-part]:not(.part-on):not(:has(.part-on)){opacity:.45}
.animstage.has-active [data-part].part-on{opacity:1;
filter:drop-shadow(0 0 5px rgba(46,125,91,.75)) drop-shadow(0 3px 7px rgba(60,45,20,.35))}
.animstage [data-part]:focus{outline:none}
.animstage [data-part]:focus-visible{opacity:1;
filter:drop-shadow(0 0 6px rgba(169,121,63,.95))}
/* 右侧分步讲解 */
.animside{display:flex;flex-direction:column;gap:14px;justify-content:center;min-height:0}
.animsteps{background:#FFFDF8;border:1px solid var(--line);border-radius:18px;padding:16px 18px 14px;
box-shadow:var(--shadow)}
.as-head{display:flex;align-items:baseline;gap:10px;margin-bottom:10px}
.as-head b{font-family:"Noto Serif SC",serif;color:var(--accent);font-size:17px;letter-spacing:2px}
.as-head span{font-size:12px;color:var(--dim)}
.as-chips{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.ac-step{display:flex;align-items:center;gap:8px;min-height:44px;padding:7px 11px;text-align:left;
border:1px solid var(--line);border-radius:12px;background:#FBF7EC;cursor:pointer;
font-size:13.8px;line-height:1.35;color:#3E382E;transition:border-color .18s,background .18s,box-shadow .18s}
.ac-step i{flex:none;width:22px;height:22px;border-radius:50%;display:grid;place-items:center;
font-style:normal;font-size:12px;font-weight:700;background:#E7DCC6;color:var(--dim);transition:.18s}
.ac-step:hover{border-color:var(--accent)}
.ac-step.on{border-color:var(--accent);background:#EAF3ED;box-shadow:0 0 0 3px rgba(46,125,91,.16);
color:var(--ink);font-weight:700}
.ac-step.on i{background:var(--accent);color:#fff}
.as-desc{margin:11px 2px 0;font-size:14.6px;line-height:1.8;color:#3E382E;min-height:3.6em}
.as-desc b{color:var(--accent)}
.think,.remember{background:#FFFDF8;border:1px solid var(--line);border-radius:18px;padding:22px 24px;box-shadow:var(--shadow)}
.think b,.remember b{font-family:"Noto Serif SC",serif;color:var(--accent);font-size:17px;letter-spacing:2px}
.remember b{color:var(--accent2)}
.think p,.remember p{font-size:16.5px;line-height:1.95;margin:10px 0 0;color:#3E382E}
/* 页签溢出：左右箭头按钮（app.js 注入），渐隐只作辅助 */
.tabwrap{position:relative;flex:1 1 auto;min-width:0;display:flex;align-items:center}
.tabwrap nav.tabs{flex:1 1 auto;min-width:0}
.tabarrow{flex:none;width:36px;height:44px;border:1px solid var(--line);background:#FFFDF8;border-radius:999px;
cursor:pointer;font-size:18px;line-height:1;color:var(--accent);display:none;place-items:center;z-index:2}
.tabwrap.can-left .tabarrow.left,.tabwrap.can-right .tabarrow.right{display:grid}
.tabarrow:hover{border-color:var(--accent)}
/* 配图等比框：素材均为 3:2，框随图走，消除上下空白带、标签放大可读 */
.hero{align-items:center}
.hero .right{aspect-ratio:3/2;height:auto;max-height:100%}
figure{justify-content:center}
figure .frame{flex:0 1 auto;width:100%;aspect-ratio:3/2;max-height:100%}
figure .frame img{width:100%;height:100%;object-fit:contain}
figure.band{justify-content:flex-start}
figure.band .frame{flex:1 1 auto;width:auto;aspect-ratio:auto}
/* 减少动态：先冻结（JS 随即把时间轴停到终帧静态呈现，手动播放/分步仍可用） */
@media (prefers-reduced-motion:reduce){.animstage *{animation-play-state:paused!important}
.ac-btn,.ac-step,.animstage [data-part]{transition:none!important}}
/* 手机单列：舞台上讲解下，不缩放整页 */
@media (max-width:768px){
 #app{position:static;display:block;overflow:visible}
 .stage{position:static;width:100%;height:auto;transform:none!important;box-shadow:none}
 header.nav{height:auto;min-height:64px;flex-wrap:wrap;padding:8px 14px}
 .brand h1{font-size:15px;letter-spacing:.5px} nav.tabs button{font-size:14px;padding:8px 13px}
 main.pages{height:auto}.page{position:static;display:none;padding:18px 16px 26px}
 .page.on{display:flex}.hero,.grid2,.grid2.rev,.animgrid,.hotwrap,.sumgrid,.matchwrap{grid-template-columns:1fr}
 .cards,.cards.f4,.quiz{grid-template-columns:1fr}.hero h2{font-size:34px}
 .diagram,.spotpanel{height:auto}.dwrap{width:100%;height:auto;aspect-ratio:5/3}
 .flow{grid-template-columns:1fr}.uni-crumb{padding:0 14px;overflow-x:auto;white-space:nowrap}
 .animctl{flex-wrap:wrap}.ac-scrub{flex:1 1 100%;order:5}.ac-pos{margin-left:auto}
 .as-chips{grid-template-columns:1fr 1fr}.as-desc{min-height:0}
 .animstage svg{height:auto}
}

/* ===== 2026-12-17 五类缺陷修复（全章扫查） =====
   1 顶栏：品牌区不收缩，标题不再被「章首页」等页签盖住；页签区自行横滚。
   2 图注：导入图图注移出图面、排在图下方，图内大字/署名与 HTML 图注不再叠压。 */
header.nav .brand{flex:none;max-width:48%}
header.nav .brand>div{min-width:0;overflow:hidden}
header.nav .brand h1{overflow:hidden;text-overflow:ellipsis}
.hero .right{display:flex;flex-direction:column;background:#FFFDF8}
.hero .right img{flex:1 1 auto;min-height:0;width:100%;height:auto;object-fit:contain}
.hero .right .cap{position:static;flex:none;padding:10px 16px 12px;color:var(--dim);
font-size:13.5px;line-height:1.65;background:#FFFDF8;border-top:1px solid var(--line)}
figure figcaption{margin-top:10px}
@media (max-width:768px){header.nav .brand{max-width:100%}}
/* ===== 2026-12-17 复查第二轮 =====
   3 实拍/封面图白边：导入图框不再固定 3/2 把图注算进框高（contain 会留
     两侧白带），改为图按 3/2 自然高、图注排在图下，整框垂直居中；
     band 横图框贴合图片本身，不再整行白框居中一小图。
   4 标题单字折行：标题均衡折行，图注 pretty 折行。 */
.hero .right{aspect-ratio:auto;align-self:center}
.hero .right img{flex:none;height:auto;aspect-ratio:3/2;object-fit:cover}
figure.band{align-items:center}
figure.band .frame{flex:1 1 auto;min-height:0;width:fit-content;max-width:100%;
margin-inline:auto;background:transparent;border:none;box-shadow:none}
figure.band .frame img{height:100%;width:auto;max-width:100%;object-fit:contain;
border-radius:18px;border:1px solid var(--line);box-shadow:var(--shadow)}
.hero h2,.bar h2,.card h3,.node b,.think b,.remember b{text-wrap:balance}
figcaption,.hero .right .cap,.animcap{text-wrap:pretty}
/* ===== 2026-12-17 剖面图放大（owner 截图：亚洲 30°N 剖面太小）=====
   band 页（亚洲/美国/东非裂谷/南极剖面，章+单课共 7 页）原为整行
   min-height 280–330px，3:2 图被压到约 450px 宽、标注不可读。
   改左大图右卡片：剖面图占满左侧整高（约 930px 宽，标注放大一倍），
   4 张卡片与因果链移入右侧栏纵排。 */
.bandgrid{display:grid;grid-template-columns:minmax(0,1fr) 440px;gap:22px;flex:1;min-height:0}
.bandgrid figure.band{align-items:stretch;justify-content:flex-start;min-height:0;margin:0}
.bandgrid figure.band .frame{flex:1 1 auto;min-height:0;width:100%;display:flex;
align-items:center;justify-content:center;background:transparent;border:none;box-shadow:none}
.bandgrid figure.band .frame img{width:100%;height:100%;max-width:100%;object-fit:contain}
.bandgrid figure.band figcaption{flex:none;font-size:14.5px;line-height:1.6;margin-top:9px}
.bandaside{display:flex;flex-direction:column;gap:12px;min-height:0}
.bandaside .cards.f4{grid-template-columns:1fr;gap:12px;flex:1 1 auto;align-content:stretch}
.bandaside .card{padding:13px 18px;justify-content:center}
.bandaside .card h3{font-size:19px;margin:0 0 5px}
.bandaside .card p{font-size:15.8px;line-height:1.72}
.bandaside .note{flex:none;font-size:15px;line-height:1.7;padding:12px 16px}
@media (max-width:768px){
 .bandgrid{grid-template-columns:1fr}
 .bandgrid figure.band .frame img{height:auto}
}
"""
