"""地理七下统一版面（对齐 main 地理七上）+ 动画模块共享页（单课/章套用同一来源）。"""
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

def anim_pages(keys):
    """左大舞台动画 + 右讲解（想一想/记一记），单课与章课件引用同一页。"""
    out, names = [], []
    for k in keys:
        a = ANIMS.get(k)
        if not a:
            continue
        names.append(a.get("nav") or NAV_SHORT.get(k) or a["title"])
        out.append(
            '<section class="page animpage"><div class="bar"><span class="mark"></span>'
            '<h2>%s</h2><span class="tag">动画演示 · 左舞台右讲解</span></div>'
            '<div class="animgrid"><div class="animstage">%s'
            '<div class="animctl"><button class="anim-pause" type="button">暂停动画</button>'
            '<span>%s</span></div></div>'
            '<aside class="animside"><div class="think"><b>想一想</b><p>%s</p></div>'
            '<div class="remember"><b>记一记</b><p>%s</p></div></aside></div></section>'
            % (a["title"], a["html"], a.get("caption", ""), a.get("think", ""), a.get("remember", "")))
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
.animctl{display:flex;align-items:center;gap:14px;padding-top:10px;font-size:13px;color:var(--dim)}
.animctl button{min-height:44px;padding:9px 18px;border-radius:999px;border:1px solid var(--line);
background:#FFFDF8;cursor:pointer;font-size:14px;color:var(--accent)}
.animside{display:flex;flex-direction:column;gap:16px;justify-content:center}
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
body.anim-paused .animstage *{animation-play-state:paused!important}
@media (prefers-reduced-motion:reduce){.animstage *{animation:none!important}}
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
}
"""
