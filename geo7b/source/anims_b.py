# -*- coding: utf-8 -*-
"""Geo7b 动画模块 B：非洲气候 / 东非裂谷 / 欧洲西风 / 西亚石油 / 俄罗斯铁路。

每条为 dict(title, html, caption, think, remember)。
html 为自包含内联 SVG + CSS 动画（类名统一 gb- 前缀、viewBox 800x500），
含渐变与中文标注；prefers-reduced-motion 时暂停全部动画，
且静止画面本身即为完整可读的示意图。均为示意图，未按比例绘制。
"""

_FONT = "font-family:'Noto Sans SC','PingFang SC','Microsoft YaHei',sans-serif"


def _fig(cls, label, css, inner):
    """组装 figure：作用域样式（gb- 前缀）+ SVG。"""
    base = (
        ".CLS{margin:0}"
        ".CLS svg{display:block;width:100%;height:auto;border-radius:12px}"
        ".CLS text{" + _FONT + ";paint-order:stroke;stroke:rgba(255,255,255,.8);stroke-width:3px}"".CLS path[fill*=\"-land\"]{opacity:.14}.CLS g[clip-path]{opacity:.62}"
        ".CLS .gb-dust{animation:gb-dust 5.1s ease-out infinite}@keyframes gb-dust{0%{transform:translateY(8px);opacity:0}35%{opacity:.9}100%{transform:translateY(-30px);opacity:0}}@media (prefers-reduced-motion:reduce){.CLS *{animation-play-state:paused!important}}"
    )
    style = (base + css).replace("CLS", cls)
    return (
        '<figure class="gb-anim ' + cls + '"><style>' + style + "</style>"
        '<svg viewBox="0 0 800 500" xmlns="http://www.w3.org/2000/svg" '
        'role="img" aria-label="' + label + '">' + inner + "</svg></figure>"
    )


# ============================================================ 1 非洲气候带
_AFRICA = (
    "M270,90 C320,70 430,66 500,90 C545,105 575,140 590,180 L560,205 "
    "C545,230 540,260 535,300 C528,360 505,420 465,455 C445,440 430,400 "
    "415,355 C400,315 375,292 340,278 C315,268 300,250 285,235 "
    "C250,215 225,190 222,155 C224,120 240,100 270,90 Z"
)
_africa_css = """
.CLS .gb-ac-pair{animation:gb-ac-glow 9s ease-in-out infinite}
.CLS .gb-ac-p0{animation-delay:0s}.CLS .gb-ac-p1{animation-delay:1.5s}
.CLS .gb-ac-p2{animation-delay:3s}.CLS .gb-ac-p3{animation-delay:4.5s}
@keyframes gb-ac-glow{0%,100%{filter:brightness(1)}50%{filter:brightness(1.22)}}
.CLS .gb-ac-rain{animation:gb-ac-fall 2.4s linear infinite}
@keyframes gb-ac-fall{0%{transform:translateY(-6px);opacity:0}30%{opacity:.9}
100%{transform:translateY(16px);opacity:0}}
.CLS .gb-ac-sun{transform-origin:400px 132px;animation:gb-ac-spin 36s linear infinite}
@keyframes gb-ac-spin{to{transform:rotate(360deg)}}
.CLS .gb-ac-eq{stroke-dasharray:10 6;animation:gb-ac-dash 3.6s linear infinite}
@keyframes gb-ac-dash{to{stroke-dashoffset:-32}}
"""
_africa_html = _fig(
    "gb-africa-climate", "非洲气候带以赤道为轴南北对称分布示意图", _africa_css,
    """
<defs>
 <linearGradient id="gb-ac-sea" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#DCEEF5"/><stop offset="1" stop-color="#B9D9E8"/>
 </linearGradient>
 <clipPath id="gb-ac-clip"><path d="__AFRICA__"/></clipPath>
</defs>
<rect width="800" height="500" fill="url(#gb-ac-sea)"/><image href="assets/base_b_africa_climate.jpg" width="800" height="500" preserveAspectRatio="none"/>
<text x="400" y="36" text-anchor="middle" font-size="20" font-weight="700" fill="#23405A">非洲气候带：以赤道为轴，南北对称</text>
<!-- 气候带（裁剪在大陆轮廓内）；同色南北带同相位发光 -->
<g clip-path="url(#gb-ac-clip)">
 <rect data-part="mediterranean" class="gb-ac-pair gb-ac-p3" x="200" y="58" width="420" height="40" fill="#A8C686" opacity=".42"/>
 <rect data-part="desert" class="gb-ac-pair gb-ac-p2" x="200" y="98" width="420" height="77" fill="#E9B872" opacity=".42"/>
 <rect data-part="savanna" class="gb-ac-pair gb-ac-p1" x="200" y="175" width="420" height="50" fill="#E9D27A" opacity=".42"/>
 <rect data-part="rainforest" class="gb-ac-pair gb-ac-p0" x="200" y="225" width="420" height="60" fill="#2E8B5E" opacity=".42"/>
 <rect data-part="savanna" class="gb-ac-pair gb-ac-p1" x="200" y="285" width="420" height="50" fill="#E9D27A" opacity=".42"/>
 <rect data-part="savanna" class="gb-ac-pair gb-ac-p1" x="200" y="335" width="420" height="125" fill="#E9D27A" opacity=".42"/>
 <rect data-part="desert" class="gb-ac-pair gb-ac-p2" x="315" y="335" width="165" height="62" fill="#E9B872" opacity=".42"/>
 <rect data-part="mediterranean" class="gb-ac-pair gb-ac-p3" x="395" y="412" width="105" height="52" fill="#A8C686" opacity=".42"/>
 <g stroke="#5A4A2A" stroke-width="2.2" stroke-dasharray="9 6" opacity=".8">
  <line x1="200" y1="98" x2="620" y2="98"/><line x1="200" y1="175" x2="620" y2="175"/>
  <line x1="200" y1="225" x2="620" y2="225"/><line x1="200" y1="285" x2="620" y2="285"/>
  <line x1="200" y1="335" x2="620" y2="335"/><line x1="315" y1="397" x2="480" y2="397"/>
 </g>
 <polygon data-part="highland" points="500,196 532,188 550,228 546,282 530,332 506,338 488,292 490,232" fill="#9B7EBD" opacity=".38" stroke="#6B4E9B" stroke-width="2.4" stroke-linejoin="round" stroke-dasharray="7 5"/>
</g>
<path d="__AFRICA__" fill="none" stroke="#8A7A5C" stroke-width="2.2"/>
<polygon points="566,330 590,322 602,352 596,398 580,414 564,388 560,356" fill="#E9D27A" opacity=".38" stroke="#8A7A5C" stroke-width="1.8" stroke-linejoin="round"/>
<text x="606" y="372" font-size="13" fill="#5A5344">马达加斯加岛</text>
<!-- 纬线：回归线关于赤道对称 -->
<line x1="120" y1="165" x2="600" y2="165" stroke="#C46A3A" stroke-width="1.4" stroke-dasharray="4 6" opacity=".75"/>
<line x1="120" y1="345" x2="600" y2="345" stroke="#C46A3A" stroke-width="1.4" stroke-dasharray="4 6" opacity=".75"/>
<line class="gb-ac-eq" x1="110" y1="255" x2="615" y2="255" stroke="#C0392B" stroke-width="2.6"/>
<text x="114" y="158" font-size="13.5" fill="#A8542A">北回归线</text>
<text x="114" y="362" font-size="13.5" fill="#A8542A">南回归线</text>
<text x="114" y="246" font-size="15" font-weight="700" fill="#C0392B">赤道</text>
<!-- 撒哈拉烈日 -->
<g class="gb-ac-sun" stroke="#E08A2E" stroke-width="3" stroke-linecap="round">
 <line x1="400" y1="104" x2="400" y2="114"/><line x1="400" y1="150" x2="400" y2="160"/>
 <line x1="372" y1="132" x2="382" y2="132"/><line x1="418" y1="132" x2="428" y2="132"/>
 <line x1="380" y1="112" x2="387" y2="119"/><line x1="413" y1="145" x2="420" y2="152"/>
 <line x1="420" y1="112" x2="413" y2="119"/><line x1="387" y1="145" x2="380" y2="152"/>
</g>
<circle cx="400" cy="132" r="15" fill="#F6C453" stroke="#E08A2E" stroke-width="2"/>
<text data-part="desert" x="400" y="190" text-anchor="middle" font-size="15" font-weight="600" fill="#7A4A16">撒哈拉沙漠</text>
<g fill="#E8A13A"><circle class="gb-dust" cx="330" cy="168" r="4"/><circle class="gb-dust" cx="452" cy="160" r="3.4" style="animation-delay:1.1s"/><circle class="gb-dust" cx="392" cy="176" r="3" style="animation-delay:2s"/></g>
<!-- 赤道雨林降雨 -->
<g stroke="#2F6FB2" stroke-width="2.6" stroke-linecap="round">
 <line class="gb-ac-rain" x1="330" y1="238" x2="326" y2="250"/>
 <line class="gb-ac-rain" style="animation-delay:.4s" x1="365" y1="238" x2="361" y2="250"/>
 <line class="gb-ac-rain" style="animation-delay:.8s" x1="400" y1="238" x2="396" y2="250"/>
 <line class="gb-ac-rain" style="animation-delay:1.2s" x1="435" y1="238" x2="431" y2="250"/>
</g>
<text data-part="rainforest" x="385" y="274" text-anchor="middle" font-size="14.5" font-weight="700" fill="#123D28">刚果盆地</text>
<text data-part="highland" x="518" y="258" text-anchor="middle" font-size="12.5" fill="#FFFFFF">高原</text>
<text data-part="highland" x="518" y="275" text-anchor="middle" font-size="12.5" fill="#FFFFFF">山地</text>
<text data-part="desert" x="400" y="382" text-anchor="middle" font-size="13.5" fill="#7A4A16">纳米布·卡拉哈里</text>
<text x="150" y="300" font-size="14" fill="#2F5D7C">大西洋</text>
<text x="628" y="300" font-size="14" fill="#2F5D7C">印度洋</text>
<!-- 图例 -->
<g transform="translate(632,64)">
 <rect x="-12" y="-26" width="168" height="196" rx="10" fill="#FFFFFF" opacity=".92" stroke="#C9D4DC"/>
 <text x="0" y="-4" font-size="14.5" font-weight="700" fill="#23405A">气候类型</text>
 <rect data-part="rainforest" x="0" y="8" width="18" height="13" fill="#2E8B5E"/><text data-part="rainforest" x="26" y="19" font-size="13.5" fill="#3A3A3A">热带雨林气候</text>
 <rect data-part="savanna" x="0" y="34" width="18" height="13" fill="#E9D27A"/><text data-part="savanna" x="26" y="45" font-size="13.5" fill="#3A3A3A">热带草原气候</text>
 <rect data-part="desert" x="0" y="60" width="18" height="13" fill="#E9B872"/><text data-part="desert" x="26" y="71" font-size="13.5" fill="#3A3A3A">热带沙漠气候</text>
 <rect data-part="mediterranean" x="0" y="86" width="18" height="13" fill="#A8C686"/><text data-part="mediterranean" x="26" y="97" font-size="13.5" fill="#3A3A3A">地中海气候</text>
 <rect data-part="highland" x="0" y="112" width="18" height="13" fill="#9B7EBD"/><text data-part="highland" x="26" y="123" font-size="13.5" fill="#3A3A3A">高原山地气候</text>
 <text x="0" y="150" font-size="12.5" fill="#8A6329">南北同色带同时发光</text>
</g>
<rect x="0" y="466" width="800" height="34" fill="#FFF8E8" opacity=".94"/><text x="400" y="489" text-anchor="middle" font-size="15" font-weight="700" fill="#3A3226">赤道横贯中部 → 气候带大致南北对称；南部陆地变窄，沙漠带面积较小</text>
""".replace("__AFRICA__", _AFRICA),
)

# ============================================================ 2 东非大裂谷
_rift_css = """
.CLS .gb-rf-left{animation:gb-rf-out-l 7.5s ease-in-out infinite alternate}
.CLS .gb-rf-right{animation:gb-rf-out-r 7.5s ease-in-out infinite alternate}
@keyframes gb-rf-out-l{from{transform:translateX(6px)}to{transform:translateX(-12px)}}
@keyframes gb-rf-out-r{from{transform:translateX(-6px)}to{transform:translateX(12px)}}
.CLS .gb-rf-arrow-l{animation:gb-rf-push-l 7.5s ease-in-out infinite alternate}
.CLS .gb-rf-arrow-r{animation:gb-rf-push-r 7.5s ease-in-out infinite alternate}
@keyframes gb-rf-push-l{from{transform:translateX(10px);opacity:.55}to{transform:translateX(-14px);opacity:1}}
@keyframes gb-rf-push-r{from{transform:translateX(-10px);opacity:.55}to{transform:translateX(14px);opacity:1}}
.CLS .gb-rf-bubble{animation:gb-rf-rise 4.5s ease-in infinite}
@keyframes gb-rf-rise{0%{transform:translateY(26px);opacity:0}35%{opacity:1}
100%{transform:translateY(-34px);opacity:0}}
.CLS .gb-rf-glow{animation:gb-rf-pulse 3.9s ease-in-out infinite alternate}
@keyframes gb-rf-pulse{from{opacity:.55}to{opacity:.95}}
.CLS .gb-rf-sink{animation:gb-rf-sink 7.5s ease-in-out infinite alternate}
@keyframes gb-rf-sink{from{transform:translateY(-4px)}to{transform:translateY(6px)}}
"""
_rift_html = _fig(
    "gb-rift", "东非大裂谷板块张裂、岩浆上涌示意图", _rift_css,
    """
<defs>
 <linearGradient id="gb-rf-sky" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#FDEBD2"/><stop offset="1" stop-color="#F7D9B0"/>
 </linearGradient>
 <linearGradient id="gb-rf-top" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#C9D68F"/><stop offset="1" stop-color="#9DB86A"/>
 </linearGradient>
 <linearGradient id="gb-rf-rock" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#B98A5E"/><stop offset=".55" stop-color="#96684A"/>
  <stop offset="1" stop-color="#6E4A34"/>
 </linearGradient>
 <radialGradient id="gb-rf-magma" cx=".5" cy=".5" r=".55">
  <stop offset="0" stop-color="#FFE08A"/><stop offset=".55" stop-color="#F68B2E"/>
  <stop offset="1" stop-color="#C93B1E"/>
 </radialGradient>
 <marker id="gb-rf-ah" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto">
  <path d="M0,0 L10,5 L0,10 z" fill="#C0392B"/></marker>
</defs>
<rect width="800" height="500" fill="url(#gb-rf-sky)"/><image href="assets/base_b_rift.jpg" width="800" height="500" preserveAspectRatio="none"/>
<text x="400" y="38" text-anchor="middle" font-size="20" font-weight="700" fill="#5A3421">东非大裂谷：板块张裂，谷底下降</text>
<!-- 岩浆房与通道（在地块之后绘制，谷底露出） -->
<ellipse data-part="magma" class="gb-rf-glow" cx="400" cy="432" rx="118" ry="46" fill="url(#gb-rf-magma)"/>
<polygon data-part="magma" points="384,330 416,330 434,420 366,420" fill="url(#gb-rf-magma)"/>
<g fill="#FFE8A3">
 <circle class="gb-rf-bubble" cx="392" cy="372" r="5"/>
 <circle class="gb-rf-bubble" style="animation-delay:1s" cx="406" cy="380" r="4"/>
 <circle class="gb-rf-bubble" style="animation-delay:2s" cx="399" cy="364" r="3.4"/>
</g>
<!-- 左地块：努比亚板块（顶面 + 正面，伪3D） -->
<g class="gb-rf-left" data-part="plates">
 <polygon points="56,214 302,214 352,152 106,152" fill="url(#gb-rf-top)" stroke="#7A8A4E" stroke-width="1.6"/>
 <rect x="56" y="214" width="246" height="218" fill="url(#gb-rf-rock)"/>
 <g stroke="#5E3F2C" stroke-width="2" opacity=".55">
  <line x1="56" y1="262" x2="302" y2="262"/><line x1="56" y1="314" x2="302" y2="314"/>
  <line x1="56" y1="368" x2="302" y2="368"/>
 </g>
 <polygon data-part="fault" points="302,214 346,322 346,432 302,432" fill="#7C563E"/>
 <g fill="#5E7A3A"><path d="M120,196 l7,-18 l7,18 z"/><path d="M196,182 l7,-18 l7,18 z"/>
 <path d="M262,196 l7,-18 l7,18 z"/></g>
 <text x="180" y="196" text-anchor="middle" font-size="15" font-weight="700" fill="#3F5226">努比亚板块</text>
</g>
<!-- 右地块：索马里板块 + 乞力马扎罗山 -->
<g class="gb-rf-right" data-part="plates">
 <polygon points="498,214 744,214 694,152 448,152" fill="url(#gb-rf-top)" stroke="#7A8A4E" stroke-width="1.6"/>
 <rect x="498" y="214" width="246" height="218" fill="url(#gb-rf-rock)"/>
 <g stroke="#5E3F2C" stroke-width="2" opacity=".55">
  <line x1="498" y1="262" x2="744" y2="262"/><line x1="498" y1="314" x2="744" y2="314"/>
  <line x1="498" y1="368" x2="744" y2="368"/>
 </g>
 <polygon data-part="fault" points="498,214 454,322 454,432 498,432" fill="#7C563E"/>
 <polygon data-part="volcano" points="566,156 626,72 686,156" fill="#8A7A68" stroke="#6E5F4E" stroke-width="1.6"/>
 <polygon points="606,100 626,72 646,100 636,108 626,100 616,108" fill="#FFFFFF"/>
 <text data-part="volcano" x="626" y="60" text-anchor="middle" font-size="13" font-weight="600" fill="#5A4632">乞力马扎罗山</text>
 <text x="620" y="196" text-anchor="middle" font-size="15" font-weight="700" fill="#3F5226">索马里板块</text>
</g>
<g fill="#D9B380"><circle class="gb-dust" cx="368" cy="300" r="3.6"/><circle class="gb-dust" cx="428" cy="292" r="3" style="animation-delay:1.2s"/><circle class="gb-dust" cx="400" cy="278" r="2.6" style="animation-delay:2.1s"/></g>
<!-- 谷底与湖泊 -->
<g class="gb-rf-sink" data-part="lake">
 <polygon points="346,322 454,322 470,348 330,348" fill="#5E4A38"/>
 <ellipse cx="400" cy="320" rx="56" ry="10" fill="#4E9BC4"/>
 <text x="400" y="306" text-anchor="middle" font-size="13.5" font-weight="600" fill="#2F5D7C">谷底湖泊（如坦噶尼喀湖）</text>
</g>
<!-- 张裂箭头 -->
<g class="gb-rf-arrow-l"><line x1="252" y1="118" x2="140" y2="118" stroke="#C0392B"
 stroke-width="6" stroke-linecap="round" marker-end="url(#gb-rf-ah)"/></g>
<g class="gb-rf-arrow-r"><line x1="548" y1="118" x2="660" y2="118" stroke="#C0392B"
 stroke-width="6" stroke-linecap="round" marker-end="url(#gb-rf-ah)"/></g>
<text x="400" y="112" text-anchor="middle" font-size="16" font-weight="700" fill="#C0392B">张裂拉伸</text>
<!-- 标注 -->
<g font-size="13.5" fill="#4A3423">
 <line x1="322" y1="262" x2="238" y2="238" stroke="#4A3423" stroke-width="1.4"/>
 <text data-part="fault" x="150" y="232" font-weight="600" fill="#FFF3E0">断层陡崖</text>
 <line x1="472" y1="268" x2="560" y2="242" stroke="#4A3423" stroke-width="1.4"/>
 <text data-part="fault" x="566" y="238" font-weight="600" fill="#FFF3E0">断层陡崖</text>
 <text data-part="magma" x="400" y="404" text-anchor="middle" font-size="14.5" font-weight="700" fill="#FFFFFF">岩浆上涌 · 火山活动</text>
</g>
<rect x="0" y="456" width="800" height="34" fill="#FFF3E0" opacity=".95"/><text x="400" y="479" text-anchor="middle" font-size="15" font-weight="700" fill="#4A2C14">示意未按比例：真实张裂每年仅数毫米，裂谷形成需数百万年以上</text>
""",
)

# ============================================================ 3 欧洲西风与暖流
_west_css = """
.CLS .gb-ew-wind{stroke-dasharray:16 12;animation:gb-ew-flow 2.25s linear infinite}
.CLS .gb-ew-current{stroke-dasharray:18 13;animation:gb-ew-flow 2.85s linear infinite}
@keyframes gb-ew-flow{to{stroke-dashoffset:-56}}
.CLS .gb-ew-cloud{animation:gb-ew-drift 10.5s ease-in-out infinite alternate}
@keyframes gb-ew-drift{from{transform:translateX(-26px);opacity:.75}
to{transform:translateX(64px);opacity:1}}
.CLS .gb-ew-rain{animation:gb-ew-fall 2.1s linear infinite}
@keyframes gb-ew-fall{0%{transform:translateY(-4px);opacity:0}35%{opacity:.9}
100%{transform:translateY(14px);opacity:0}}
.CLS .gb-ew-mote{animation:gb-ew-mote 4.8s ease-in-out infinite}@keyframes gb-ew-mote{0%{transform:translateX(-16px);opacity:0}30%{opacity:.95}100%{transform:translateX(74px);opacity:0}}.CLS .gb-ew-pulse{animation:gb-ew-pulse 4.2s ease-in-out infinite alternate}
@keyframes gb-ew-pulse{from{opacity:.45}to{opacity:.9}}
"""
_west_html = _fig(
    "gb-europe-westerlies", "欧洲西部西风带与北大西洋暖流示意图", _west_css,
    """
<defs>
 <linearGradient id="gb-ew-sea" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="#A9CFE4"/><stop offset="1" stop-color="#D8EDF5"/>
 </linearGradient>
 <linearGradient id="gb-ew-land" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="#CFE3B8"/><stop offset="1" stop-color="#A9C98A"/>
 </linearGradient>
 <marker id="gb-ew-ah" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto">
  <path d="M0,0 L10,5 L0,10 z" fill="#2F6FB2"/></marker>
 <marker id="gb-ew-ah2" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto">
  <path d="M0,0 L10,5 L0,10 z" fill="#D95F2E"/></marker>
</defs>
<rect width="800" height="500" fill="url(#gb-ew-sea)"/><image href="assets/base_b_europe_westerlies.jpg" width="800" height="500" preserveAspectRatio="none"/>
<text x="520" y="36" text-anchor="middle" font-size="20" font-weight="700" fill="#23405A">欧洲西部：西风 + 暖流 = 温和湿润</text>
<!-- 欧洲大陆（西部海岸） -->
<path d="M360,44 C440,32 540,48 630,74 L800,96 L800,500 L438,500 C408,452 366,432
 334,448 C294,458 266,432 276,402 C286,372 322,362 337,332 C302,302 286,262 312,222
 332,192 322,150 347,110 C357,82 352,58 360,44 Z"
 fill="url(#gb-ew-land)" stroke="#7A9A5E" stroke-width="2.2"/>
<path d="M292,140 C316,128 336,146 330,178 C324,208 306,230 290,224 C274,218
 268,188 276,164 C280,152 284,146 292,140 Z" fill="url(#gb-ew-land)" stroke="#7A9A5E" stroke-width="2"/>
<ellipse cx="240" cy="212" rx="30" ry="22" transform="rotate(-14 240 212)"
 fill="url(#gb-ew-land)" stroke="#7A9A5E" stroke-width="2"/>
<text x="300" y="262" text-anchor="middle" font-size="13" fill="#4A5E3A">英国</text>
<text x="118" y="250" font-size="17" font-weight="600" fill="#2F5D7C">大西洋</text>
<text x="600" y="150" font-size="16" font-weight="600" fill="#4A5E3A">欧洲西部</text>
<!-- 北大西洋暖流 -->
<path data-part="current" d="M66,478 C120,400 176,318 226,238 C268,172 306,112 362,74 C420,36 520,34 612,56" fill="none" stroke="#F2A65A" stroke-width="22" stroke-linecap="round" opacity=".20"/>
<path data-part="current" class="gb-ew-current" d="M66,478 C120,400 176,318 226,238 C268,172 306,112 362,74
 C420,36 520,34 612,56" fill="none" stroke="#D95F2E" stroke-width="9"
 stroke-linecap="round" opacity=".88" marker-end="url(#gb-ew-ah2)"/>
<text data-part="current" x="86" y="392" font-size="15" font-weight="700" fill="#B44A20"
 transform="rotate(-52 86 392)">北大西洋暖流</text>
<text data-part="current" x="52" y="452" font-size="13" fill="#B44A20">增温增湿</text>
<!-- 盛行西风 -->
<g data-part="wind" fill="none" stroke="#2F6FB2" stroke-width="5" stroke-linecap="round">
 <path class="gb-ew-wind" d="M70,150 C220,138 400,142 560,158" marker-end="url(#gb-ew-ah)"/>
 <path class="gb-ew-wind" style="animation-delay:.3s" d="M60,232 C220,220 420,226 600,244" marker-end="url(#gb-ew-ah)"/>
 <path class="gb-ew-wind" style="animation-delay:.6s" d="M66,318 C220,306 410,312 580,330" marker-end="url(#gb-ew-ah)"/>
 <path class="gb-ew-wind" style="animation-delay:.9s" d="M120,402 C260,392 420,398 560,414" marker-end="url(#gb-ew-ah)"/>
</g>
<text data-part="wind" x="150" y="128" font-size="15" font-weight="700" fill="#2F6FB2">西风带（盛行西风）</text>
<text data-part="wind" x="150" y="296" font-size="13.5" fill="#2F6FB2">从大西洋带来暖湿气流</text>
<g fill="#FFFFFF"><circle class="gb-ew-mote" cx="180" cy="196" r="4.4"/><circle class="gb-ew-mote" cx="240" cy="276" r="3.8" style="animation-delay:1s"/><circle class="gb-ew-mote" cx="200" cy="356" r="4" style="animation-delay:2s"/></g>
<!-- 云与雨 -->
<g class="gb-ew-cloud" data-part="rain">
 <g fill="#FFFFFF" opacity=".95">
  <ellipse cx="430" cy="196" rx="46" ry="20"/><ellipse cx="462" cy="184" rx="34" ry="18"/>
  <ellipse cx="400" cy="186" rx="28" ry="15"/>
 </g>
 <g stroke="#2F6FB2" stroke-width="2.6" stroke-linecap="round">
  <line class="gb-ew-rain" x1="408" y1="220" x2="404" y2="234"/>
  <line class="gb-ew-rain" style="animation-delay:.45s" x1="436" y1="220" x2="432" y2="234"/>
  <line class="gb-ew-rain" style="animation-delay:.9s" x1="464" y1="220" x2="460" y2="234"/>
 </g>
</g>
<g class="gb-ew-cloud" data-part="rain" style="animation-delay:2.2s">
 <g fill="#FFFFFF" opacity=".9">
  <ellipse cx="540" cy="356" rx="42" ry="18"/><ellipse cx="568" cy="346" rx="30" ry="16"/>
 </g>
 <g stroke="#2F6FB2" stroke-width="2.6" stroke-linecap="round">
  <line class="gb-ew-rain" x1="524" y1="378" x2="520" y2="392"/>
  <line class="gb-ew-rain" style="animation-delay:.6s" x1="552" y1="378" x2="548" y2="392"/>
 </g>
</g>
<!-- 城市与结论 -->
<g fill="#8E3220"><circle cx="304" cy="196" r="4.5"/><circle cx="372" cy="300" r="4.5"/>
<circle cx="540" cy="252" r="4.5"/></g>
<g font-size="13" fill="#5A3421">
 <text data-part="pasture" x="316" y="200">伦敦</text><text data-part="pasture" x="384" y="304">巴黎</text><text data-part="pasture" x="552" y="256">柏林</text>
</g>
<g data-part="pasture" transform="translate(452,428)">
 <rect x="-14" y="-26" width="332" height="82" rx="10" fill="#FFFFFF" opacity=".93" stroke="#C9D4DC"/>
 <text x="0" y="0" font-size="14.5" font-weight="700" fill="#23405A">温带海洋性气候分布广：终年温和湿润</text>
 <text x="0" y="24" font-size="13.5" fill="#4A5E3A">平原广阔、地势低平 → 西风深入内陆</text>
 <text x="0" y="46" font-size="13.5" fill="#4A5E3A">利于多汁牧草生长 → 畜牧业发达</text>
</g>
""",
)

# ============================================================ 4 西亚石油路线
_oil_css = """
.CLS .gb-or-route{fill:none;stroke-width:4.6;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:13 9;animation:gb-or-flow 2.25s linear infinite;paint-order:stroke}
@keyframes gb-or-flow{to{stroke-dashoffset:-44}}
.CLS .gb-or-node{animation:gb-or-pulse 3.6s ease-in-out infinite alternate}
@keyframes gb-or-pulse{from{opacity:.55}to{opacity:1}}
.CLS .gb-or-lab{font-weight:700;paint-order:stroke;stroke:rgba(255,255,255,.92);stroke-width:3.6px;stroke-linejoin:round}
.CLS .gb-or-sea{font-weight:700;fill:#FFFFFF;paint-order:stroke;stroke:rgba(10,60,100,.6);stroke-width:3.4px;stroke-linejoin:round}
.CLS .gb-or-star{transform-origin:406px 147px;animation:gb-or-spin 21s linear infinite}
@keyframes gb-or-spin{to{transform:rotate(360deg)}}
"""
_oil_html = _fig(
    "gb-oil-routes", "西亚石油三条海上运输路线示意图", _oil_css,
    """
<!-- 真实地形底图 base_b_oil_routes.jpg 范围 lon -14..114, lat -38..54 全幅 800x500，
     x=(lon+14)*6.25, y=(54-lat)*5.435；航线点按真实海峡/运河经纬度落水道，
     无大陆色块覆盖，路线半透明描边透地形 -->
<defs>
 <marker id="gb-or-ah1" markerWidth="8" markerHeight="8" refX="6.5" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#C0392B"/></marker>
 <marker id="gb-or-ah2" markerWidth="8" markerHeight="8" refX="6.5" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#2F6FB2"/></marker>
 <marker id="gb-or-ah3" markerWidth="8" markerHeight="8" refX="6.5" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#1E7A4C"/></marker>
 <g id="gbOrTanker">
  <!-- 俯视油轮：船头朝 +x、左右对称，rotate=auto 时任何航向船头顺航向不倒置 -->
  <path d="M-28 -3 Q-44 -8 -54 -12 M-28 3 Q-44 8 -54 12" stroke="#FFFFFF" stroke-width="2.2" fill="none" opacity=".55" stroke-linecap="round"/>
  <path d="M34 0 L14 -8 L-24 -8 Q-30 -8 -30 -3 L-30 3 Q-30 8 -24 8 L14 8Z" fill="#37474F" stroke="#1C262B" stroke-width="1.1"/>
  <path d="M34 0 L14 -8 L14 8Z" fill="#546E7A"/>
  <rect x="-12" y="-4.5" width="24" height="9" rx="4" fill="#8D6E63" stroke="rgba(0,0,0,.3)" stroke-width=".7"/>
  <path d="M-4 -4.5 L-4 4.5 M4 -4.5 L4 4.5" stroke="rgba(0,0,0,.35)" stroke-width="1"/>
  <rect x="-29" y="-6" width="12" height="12" rx="2" fill="#ECEFF1" stroke="#90A4AE"/>
  <rect x="-20" y="-4" width="3" height="8" fill="#173A3A"/>
  <circle cx="-25" cy="0" r="2.4" fill="#C62828"/>
 </g>
</defs>
<image href="assets/base_b_oil_routes.jpg" width="800" height="500" preserveAspectRatio="none"/>
<rect x="238" y="8" width="324" height="36" rx="10" fill="#FFFFFF" opacity=".88"/>
<text x="400" y="32" text-anchor="middle" font-size="20" font-weight="800" fill="#23405A">西亚石油：三条海上运输路线</text>
<g font-size="14" fill="#4A3B22">
 <text class="gb-or-lab" x="556" y="92">亚洲</text><text class="gb-or-lab" x="352" y="176">阿拉伯半岛</text>
 <text class="gb-or-lab" x="206" y="272">非洲</text><text class="gb-or-lab" x="712" y="206">东南亚</text>
 <text class="gb-or-lab" x="128" y="92">欧洲</text>
</g>
<g font-size="15">
 <text class="gb-or-sea" x="556" y="392">印度洋</text>
 <text class="gb-or-sea" x="66" y="330">大西洋</text>
 <text class="gb-or-sea" x="196" y="104" font-size="13">地中海</text>
 <text class="gb-or-sea" x="470" y="196" font-size="12.5">阿拉伯海</text>
</g>
<!-- 1 东线：波斯湾→霍尔木兹→阿拉伯海→斯里兰卡以南→孟加拉湾→马六甲→新加坡→南海→东亚 -->
<path data-part="east" class="gb-or-route" stroke="#C0392B" marker-end="url(#gb-or-ah1)"
 d="M406 147 L441 149 L463 174 L494 212 L545 242 L591 264 L650 255 L681 261 L713 274 L737 286 L763 261 L788 228"/>
<!-- 2 苏伊士线：霍尔木兹→亚丁湾→曼德海峡→红海→苏伊士运河→地中海→直布罗陀→西欧/北美 -->
<path data-part="suez" class="gb-or-route" stroke="#2F6FB2" style="animation-delay:.35s" marker-end="url(#gb-or-ah2)"
 d="M406 147 L441 149 L463 174 L450 205 L400 232 L358 225 L338 196 L306 163 L291 131 L275 120 L213 103 L120 100 L53 98 L34 72"/>
<!-- 3 好望角线：霍尔木兹→印度洋→莫桑比克海峡以东→好望角以南→大西洋北上→西欧/北美 -->
<path data-part="cape" class="gb-or-route" stroke="#1E7A4C" style="animation-delay:.7s" marker-end="url(#gb-or-ah3)"
 d="M406 147 L441 149 L470 190 L494 240 L470 310 L420 380 L320 452 L206 488 L140 440 L96 360 L70 260 L44 160 L30 84"/>
<!-- 油轮沿三条航线航行 -->
<g><use href="#gbOrTanker"><animateMotion dur="24s" repeatCount="indefinite" rotate="auto" path="M406 147 L441 149 L463 174 L494 212 L545 242 L591 264 L650 255 L681 261 L713 274 L737 286 L763 261 L788 228"/></use></g>
<g><use href="#gbOrTanker"><animateMotion dur="24s" begin="-7.95s" repeatCount="indefinite" rotate="auto" path="M406 147 L441 149 L463 174 L450 205 L400 232 L358 225 L338 196 L306 163 L291 131 L275 120 L213 103 L120 100 L53 98 L34 72"/></use></g>
<g><use href="#gbOrTanker"><animateMotion dur="27s" begin="-15.9s" repeatCount="indefinite" rotate="auto" path="M406 147 L441 149 L470 190 L494 240 L470 310 L420 380 L320 452 L206 488 L140 440 L96 360 L70 260 L44 160 L30 84"/></use></g>
<!-- 波斯湾油源 -->
<g class="gb-or-star" data-part="source"><path d="M406 129 L411 142 L424 147 L411 152 L406 165 L401 152 L388 147 L401 142 Z" fill="#F6C453" stroke="#D98A1E" stroke-width="1.6"/></g>
<text data-part="source" class="gb-or-lab" x="406" y="120" text-anchor="middle" font-size="14.5" fill="#8A5A10">波斯湾沿岸</text>
<text data-part="source" class="gb-or-lab" x="406" y="104" text-anchor="middle" font-size="12.5" fill="#8A5A10">“世界石油宝库”</text>
<g class="gb-or-node" fill="#FFFFFF" stroke-width="2.4">
 <circle data-part="hormuz" cx="441" cy="149" r="5" stroke="#8A5A10"/>
 <circle data-part="east" cx="713" cy="274" r="5" stroke="#C0392B"/>
 <circle data-part="suez" cx="291" cy="131" r="5" stroke="#2F6FB2"/>
 <circle data-part="suez" cx="53" cy="98" r="5" stroke="#2F6FB2"/>
 <circle data-part="cape" cx="206" cy="488" r="5" stroke="#1E7A4C"/>
</g>
<g font-size="13" fill="#26333D">
 <text data-part="hormuz" class="gb-or-lab" x="448" y="140">霍尔木兹海峡</text>
 <text data-part="east" class="gb-or-lab" x="668" y="300">马六甲海峡</text>
 <text data-part="suez" class="gb-or-lab" x="298" y="124">苏伊士运河</text>
 <text data-part="suez" class="gb-or-lab" x="62" y="90">直布罗陀海峡</text>
 <text data-part="cape" class="gb-or-lab" x="216" y="484">好望角</text>
 <text class="gb-or-lab" x="322" y="190">红海</text>
</g>
<text data-part="east" class="gb-or-lab" x="792" y="216" text-anchor="end" font-size="15" fill="#C0392B">东亚</text>
<text class="gb-or-lab" x="24" y="58" font-size="15" fill="#2F5D7C">西欧、北美</text>
<g font-size="14" font-weight="700" fill="#FFFFFF" text-anchor="middle">
 <circle cx="620" cy="252" r="12" fill="#C0392B"/><text x="620" y="257">1</text>
 <circle cx="250" cy="112" r="12" fill="#2F6FB2"/><text x="250" y="117">2</text>
 <circle cx="96" cy="360" r="12" fill="#1E7A4C"/><text x="96" y="365">3</text>
</g>
<g transform="translate(470,428)">
 <rect x="-14" y="-24" width="330" height="76" rx="10" fill="#FFFFFF" opacity=".92" stroke="#C9D4DC"/>
 <text x="0" y="0" font-size="13" fill="#C0392B">1 波斯湾→霍尔木兹→印度洋→马六甲→东亚</text>
 <text x="0" y="24" font-size="13" fill="#2F6FB2">2 波斯湾→红海→苏伊士→地中海→西欧、北美</text>
 <text x="0" y="48" font-size="13" fill="#1E7A4C">3 波斯湾→印度洋→好望角→西欧、北美</text>
</g>
""",
)

# ============================================================ 5 俄罗斯铁路
_rail_css = """
.CLS .gb-rr-flow{stroke-dasharray:12 10;animation:gb-rr-flow 2.1s linear infinite}
@keyframes gb-rr-flow{to{stroke-dashoffset:-44}}
.CLS .gb-rr-train{animation:gb-rr-run 21s ease-in-out infinite alternate}
@keyframes gb-rr-run{
 0%{transform:translate(0,0)}18%{transform:translate(122px,30px)}
 38%{transform:translate(247px,60px)}55%{transform:translate(337px,65px)}
 72%{transform:translate(427px,80px)}88%{transform:translate(557px,80px)}
 100%{transform:translate(602px,110px)}}
.CLS .gb-rr-station{animation:gb-rr-pulse 3.9s ease-in-out infinite alternate}
@keyframes gb-rr-pulse{from{opacity:.45}to{opacity:1}}
.CLS .gb-rr-snow{animation:gb-rr-snow 4.5s linear infinite}@keyframes gb-rr-snow{0%{transform:translateY(-8px);opacity:0}35%{opacity:.95}100%{transform:translateY(30px);opacity:0}}.CLS .gb-rr-steam{animation:gb-dust 2.7s ease-out infinite}.CLS .gb-rr-pop{animation:gb-rr-pulse 4.8s ease-in-out infinite alternate}
"""
_rail_html = _fig(
    "gb-russia-rail", "俄罗斯人口、资源与西伯利亚大铁路示意图", _rail_css,
    """
<defs>
 <linearGradient id="gb-rr-sea" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#DCEEF5"/><stop offset="1" stop-color="#C4DFEC"/>
 </linearGradient>
 <linearGradient id="gb-rr-land" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="#F3E2C2"/><stop offset=".45" stop-color="#E8E4C8"/>
  <stop offset="1" stop-color="#CFE0D2"/>
 </linearGradient>
</defs>
<rect width="800" height="500" fill="url(#gb-rr-sea)"/><image href="assets/base_b_russia_rail.jpg" width="800" height="500" preserveAspectRatio="none"/>
<text x="400" y="34" text-anchor="middle" font-size="20" font-weight="700" fill="#23405A">俄罗斯：人口在西，资源在东，铁路相连</text>
<text x="400" y="62" text-anchor="middle" font-size="14" fill="#2F5D7C">北 冰 洋</text>
<text x="794" y="360" text-anchor="end" font-size="13" fill="#2F5D7C">太平洋</text>
<!-- 国土轮廓（示意） -->
<path d="M58,196 C92,128 220,88 380,78 C540,68 688,92 752,142 C776,178 748,222
 696,248 C640,276 560,292 478,300 C392,308 316,332 238,324 C156,316 84,272 58,222 Z"
 fill="url(#gb-rr-land)" stroke="#9AA583" stroke-width="2.2"/>
<path d="M716,238 C736,252 742,282 730,308 C720,328 702,324 700,300 C698,274
 704,250 716,238 Z" fill="url(#gb-rr-land)" stroke="#9AA583" stroke-width="1.8"/>
<!-- 乌拉尔山分界 -->
<line data-part="ural" x1="248" y1="104" x2="240" y2="320" stroke="#8A7A5C" stroke-width="2.4" stroke-dasharray="8 6"/>
<text data-part="ural" x="244" y="96" text-anchor="middle" font-size="13.5" fill="#6B5A34">乌拉尔山</text>
<text data-part="west" x="150" y="140" text-anchor="middle" font-size="15" font-weight="700" fill="#8A5A10">欧洲部分</text>
<text data-part="west" x="150" y="162" text-anchor="middle" font-size="12.5" fill="#8A5A10">面积约 1/4 · 人口约 3/4</text>
<text data-part="resources" x="520" y="140" text-anchor="middle" font-size="15" font-weight="700" fill="#3F6B4E">亚洲部分（西伯利亚等）</text>
<text data-part="resources" x="520" y="162" text-anchor="middle" font-size="12.5" fill="#3F6B4E">面积大 · 人口稀少 · 资源丰富</text>
<!-- 西部人口稠密（密集点）与东部稀疏 -->
<g class="gb-rr-pop" data-part="west" fill="#C0392B">
 <circle cx="104" cy="196" r="3.4"/><circle cx="126" cy="182" r="3.4"/><circle cx="148" cy="200" r="3.4"/>
 <circle cx="118" cy="222" r="3.4"/><circle cx="142" cy="230" r="3.4"/><circle cx="168" cy="214" r="3.4"/>
 <circle cx="186" cy="232" r="3.4"/><circle cx="164" cy="252" r="3.4"/><circle cx="198" cy="256" r="3.4"/>
 <circle cx="132" cy="256" r="3.4"/><circle cx="214" cy="226" r="3.4"/><circle cx="92" cy="228" r="3.4"/>
</g>
<g fill="#C0392B" opacity=".65">
 <circle cx="420" cy="226" r="3"/><circle cx="540" cy="232" r="3"/><circle cx="650" cy="226" r="3"/>
</g>
<text data-part="west" x="150" y="292" text-anchor="middle" font-size="13.5" font-weight="600" fill="#A93226">人口、城市稠密</text>
<!-- 东部资源 -->
<g data-part="resources" font-size="13" fill="#3A3A3A">
 <path d="M300,198 c8,12 8,20 0,26 c-8,-6 -8,-14 0,-26" fill="#3A3A3A"/>
 <text x="318" y="214">西西伯利亚</text><text x="318" y="232">石油、天然气</text>
 <polygon points="452,214 476,214 464,192" fill="#4A4A4A"/>
 <text x="430" y="238">库兹巴斯煤</text>
 <g fill="#2E7A4F">
  <path d="M566,206 l9,-22 l9,22 z"/><path d="M592,206 l9,-22 l9,22 z"/>
  <path d="M618,206 l9,-22 l9,22 z"/>
 </g>
 <text x="560" y="228">森林资源</text>
 <circle cx="672" cy="196" r="8" fill="#B4652E"/>
 <text x="652" y="222">铁矿等矿产</text>
</g>
<!-- 西伯利亚大铁路（沿南部） -->
<path d="M96,182 L133,205 L255,235 L380,265 L470,270 L560,285 L690,285 L735,315"
 fill="none" stroke="#5A4A3A" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
<path class="gb-rr-flow" d="M96,182 L133,205 L255,235 L380,265 L470,270 L560,285
 L690,285 L735,315" fill="none" stroke="#F6C453" stroke-width="3.4"
 stroke-linecap="round" stroke-linejoin="round"/>
<g class="gb-rr-station" fill="#FFFFFF" stroke="#8E3220" stroke-width="2.4">
 <circle cx="96" cy="182" r="5"/><circle cx="133" cy="205" r="6"/><circle cx="255" cy="235" r="5"/>
 <circle cx="380" cy="265" r="5"/><circle cx="470" cy="270" r="5"/><circle cx="560" cy="285" r="5"/>
 <circle cx="690" cy="285" r="5"/><circle cx="735" cy="315" r="5"/>
</g>
<g font-size="12.5" fill="#4A3423">
 <text data-part="west" x="62" y="168">圣彼得堡</text><text data-part="west" x="118" y="228">莫斯科</text>
 <text data-part="ural" x="222" y="222">叶卡捷琳堡</text><text data-part="resources" x="342" y="290">新西伯利亚</text>
 <text data-part="resources" x="432" y="254">克拉斯诺亚尔斯克</text><text data-part="baikal" x="532" y="310">伊尔库茨克</text>
 <text data-part="east" x="652" y="310">哈巴罗夫斯克</text><text data-part="east" x="672" y="340">符拉迪沃斯托克</text>
</g>
<path data-part="baikal" d="M512,238 C528,224 548,228 552,244 C540,252 520,250 512,238 Z" fill="#4E9BC4"/><text data-part="baikal" x="532" y="222" text-anchor="middle" font-size="12.5" fill="#2F5D7C">贝加尔湖</text>
<g fill="#FFFFFF"><circle class="gb-rr-snow" cx="380" cy="176" r="3.4"/><circle class="gb-rr-snow" cx="500" cy="188" r="3" style="animation-delay:1s"/><circle class="gb-rr-snow" cx="636" cy="180" r="3.4" style="animation-delay:2s"/></g>
<!-- 列车（沿站间位移往返） -->
<g class="gb-rr-train">
 <rect x="121" y="188" width="26" height="13" rx="4" fill="#C0392B"/>
 <rect x="126" y="192" width="7" height="6" fill="#FFFFFF"/>
 <rect x="137" y="192" width="7" height="6" fill="#FFFFFF"/>
 <circle cx="128" cy="204" r="3.4" fill="#3A3A3A"/><circle cx="141" cy="204" r="3.4" fill="#3A3A3A"/><circle class="gb-rr-steam" cx="146" cy="182" r="4.6" fill="#FFFFFF" opacity=".9"/><circle class="gb-rr-steam" cx="150" cy="176" r="3.6" fill="#FFFFFF" opacity=".8" style="animation-delay:.9s"/>
</g>
<text x="416" y="352" text-anchor="middle" font-size="14.5" font-weight="700" fill="#8E3220">西伯利亚大铁路（第一亚欧大陆桥）</text>
<!-- 结论框 -->
<g transform="translate(64,392)">
 <rect x="-14" y="-26" width="700" height="88" rx="10" fill="#FFFFFF" opacity=".94" stroke="#C9D4DC"/>
 <text x="0" y="0" font-size="14.5" font-weight="700" fill="#23405A">铁路为何沿南部修建？</text>
 <text x="0" y="26" font-size="13.5" fill="#4A4437">南部气候较温暖、人口和城市较多，便于资源开发与运输；</text>
 <text x="0" y="50" font-size="13.5" fill="#4A4437">北部纬度高、严寒漫长、冻土广布，修建和维护困难。</text>
</g>
""",
)


ANIMS_B = {
    "africa_climate": dict(
        title="非洲气候带：以赤道为轴南北对称",
        dur=6,
        readouts=[["年降水量约", "毫米", 0], ["年均温约", "℃", 0]],
        steps=[
            {"part": "rainforest", "at": 0.0, "label": "赤道雨林带", "vals": [2000, 26],
             "desc": "赤道横贯中部，刚果盆地终年高温多雨，是热带雨林气候，年降水量 2 000 毫米以上。"},
            {"part": "savanna", "at": 0.25, "label": "南北草原带", "vals": [1000, 26],
             "desc": "雨林南北两侧是热带草原气候，干湿季分明——南北同色带同时发光，正是对称的证据。"},
            {"part": "desert", "at": 0.5, "label": "沙漠带（撒哈拉）", "vals": [100, 30],
             "desc": "回归线附近受副热带高压控制，北部形成世界最大的撒哈拉沙漠；南部陆地变窄，沙漠面积较小。"},
            {"part": "mediterranean", "at": 0.75, "label": "两端地中海气候", "vals": [600, 18],
             "desc": "大陆南北两端纬度较高，为地中海气候，夏季炎热干燥、冬季温和多雨。"},
            {"part": "highland", "at": 0.92, "label": "东部高原山地", "vals": [1200, 15],
             "desc": "东部高原海拔高、气温低，形成高原山地气候，是对称格局中的例外——地形打破了纬度规律。"},
        ],
        html=_africa_html,
        caption="赤道横贯非洲中部，气候带自赤道向南北依次为热带雨林、热带草原、"
                "热带沙漠和地中海气候，大致南北对称；东部高原为高原山地气候。"
                "动画中南北同色带同时发光，便于对照。",
        think="为什么非洲南部的热带沙漠带比北部的撒哈拉面积小得多？",
        remember="赤道为轴南北对称：雨林居中，草原、沙漠、地中海依次向外排。",
    ),
    "rift": dict(
        title="东非大裂谷：板块张裂",
        loop="pingpong",
        dur=5,
        readouts=[["裂谷宽度约", "千米", 0], ["谷底海拔（示意）", "米", 0]],
        steps=[
            {"part": "plates", "at": 0.0, "label": "两板块张裂拉伸", "vals": [30, 1800],
             "desc": "努比亚板块与索马里板块相背运动、张裂拉伸——拖动进度，看两侧地块如何缓缓分离。"},
            {"part": "fault", "at": 0.3, "label": "断层陡崖形成", "vals": [45, 1400],
             "desc": "岩层被拉断错动，两侧形成陡峭的断层崖，中间地块相对下降。"},
            {"part": "lake", "at": 0.58, "label": "谷底下降成湖", "vals": [60, 1100],
             "desc": "谷底下降积水成湖，如坦噶尼喀湖——裂谷、陡崖、湖泊相伴出现。"},
            {"part": "magma", "at": 0.8, "label": "岩浆沿裂缝上涌", "vals": [80, 900],
             "desc": "地壳变薄处岩浆上涌，火山活动频繁，裂谷带也是火山带。"},
            {"part": "volcano", "at": 0.95, "label": "乞力马扎罗山", "vals": [90, 900],
             "desc": "裂谷旁的乞力马扎罗山是非洲最高峰，山顶终年积雪——真实张裂每年仅数毫米，需数百万年。"},
        ],
        html=_rift_html,
        caption="东非大裂谷是努比亚板块与索马里板块张裂拉伸形成的断裂带："
                "两侧地块分离、谷底下降成湖，岩浆沿裂缝上涌，形成火山活动。"
                "真实张裂每年仅数毫米，动画为夸张示意。",
        think="裂谷继续张裂下去，未来东非的地理面貌可能发生什么变化？",
        remember="张裂拉伸 → 谷底下降、岩浆上涌，裂谷、湖泊、火山相伴生。",
    ),
    "europe_westerlies": dict(
        title="欧洲西部：西风与北大西洋暖流",
        dur=8,
        readouts=[["沿途年降水量约", "毫米", 0], ["气温年较差约", "℃", 0]],
        steps=[
            {"part": "current", "at": 0.0, "label": "北大西洋暖流北上", "vals": [1200, 10],
             "desc": "北大西洋暖流沿欧洲西部海岸北上，增温增湿，使同纬度地区冬季明显偏暖。"},
            {"part": "wind", "at": 0.3, "label": "西风送来暖湿气流", "vals": [1000, 12],
             "desc": "欧洲西部常年受西风带控制，西风从大西洋上空带来温暖湿润的气流。"},
            {"part": "rain", "at": 0.58, "label": "全年降水较均匀", "vals": [800, 14],
             "desc": "暖湿气流深入内陆，全年降水分配较均匀；平原广阔、地势低平，西风不易被阻挡。"},
            {"part": "pasture", "at": 0.85, "label": "温和湿润宜畜牧", "vals": [600, 16],
             "desc": "温带海洋性气候分布广，终年温和湿润，利于多汁牧草生长，畜牧业发达——伦敦、巴黎、柏林皆在其中。"},
        ],
        html=_west_html,
        caption="欧洲西部常年受西风带控制，西风从大西洋带来暖湿气流；"
                "北大西洋暖流沿岸北上，增温增湿。加上平原广阔、地势低平，"
                "西风可深入内陆，温带海洋性气候分布广，终年温和湿润。",
        think="同纬度的欧洲西部与亚洲内陆，冬季气温和降水为什么差别很大？",
        remember="西风送暖湿、暖流增温湿、平原迎西风：温和湿润牧草丰。",
    ),
    "oil_routes": dict(
        title="西亚石油三条海上运输路线",
        dur=8,
        readouts=[["已认识的咽喉节点", "个", 0], ["已展开的出口航线", "条", 0]],
        steps=[
            {"part": "source", "at": 0.0, "label": "波斯湾油源", "vals": [0, 0],
             "desc": "西亚石油主要产自波斯湾沿岸，这里被称为“世界石油宝库”，油轮在此装载出发。"},
            {"part": "hormuz", "at": 0.25, "label": "先出霍尔木兹海峡", "vals": [1, 0],
             "desc": "三条海运路线都要先经霍尔木兹海峡进入阿拉伯海——这是共同的咽喉。"},
            {"part": "east", "at": 0.5, "label": "路线1：东行东亚", "vals": [2, 1],
             "desc": "向东经印度洋、马六甲海峡，抵达中国、日本等东亚国家，运量最大。"},
            {"part": "suez", "at": 0.72, "label": "路线2：苏伊士西行", "vals": [4, 2],
             "desc": "向西经红海、苏伊士运河、地中海，再出直布罗陀海峡，抵达西欧和北美。"},
            {"part": "cape", "at": 0.92, "label": "路线3：绕好望角", "vals": [5, 3],
             "desc": "巨型油轮无法通过苏伊士运河时，绕道非洲南端好望角前往西欧和北美，航程最长。"},
        ],
        html=_oil_html,
        caption="西亚石油主要产自波斯湾沿岸，海运出口均先经霍尔木兹海峡进入阿拉伯海，"
                "再分三路：经马六甲海峡到东亚；经红海、苏伊士运河、地中海到西欧和北美；"
                "绕道好望角到西欧和北美。",
        think="苏伊士运河通航受阻时，西亚石油运往西欧可改走哪条路线？运距有何变化？",
        remember="先出霍尔木兹，再分三路：马六甲向东、苏伊士向西、好望角绕行。",
    ),
    "russia_rail": dict(
        title="俄罗斯：人口、资源与西伯利亚大铁路",
        loop="pingpong",
        dur=14,
        readouts=[["自莫斯科里程约", "千米", 0], ["当地时区（UTC+）", "", 0]],
        steps=[
            {"part": "west", "at": 0.0, "label": "莫斯科：人口在西", "vals": [0, 3],
             "desc": "欧洲部分面积约占 1/4，却集中了约 3/4 的人口，莫斯科、圣彼得堡等大城市多在此。"},
            {"part": "ural", "at": 0.18, "label": "越乌拉尔山入亚洲", "vals": [1800, 5],
             "desc": "列车经叶卡捷琳堡越过乌拉尔山，进入亚洲部分——国土辽阔，横跨多个时区。"},
            {"part": "resources", "at": 0.45, "label": "西伯利亚资源带", "vals": [4100, 7],
             "desc": "石油、天然气、库兹巴斯煤、森林等资源多分布在亚洲部分，铁路把资源运向西部。"},
            {"part": "baikal", "at": 0.62, "label": "伊尔库茨克·贝加尔湖", "vals": [5200, 8],
             "desc": "铁路沿南部行进，经伊尔库茨克与贝加尔湖——南部气候较暖、人口较多，便于修建维护。"},
            {"part": "east", "at": 0.9, "label": "终点符拉迪沃斯托克", "vals": [9300, 10],
             "desc": "全程约 9 300 千米抵达太平洋沿岸的符拉迪沃斯托克，西伯利亚大铁路是第一亚欧大陆桥。"},
        ],
        html=_rail_html,
        caption="俄罗斯欧洲部分面积约占 1/4，却集中了约 3/4 的人口；"
                "石油、天然气、煤、森林等资源多分布在亚洲部分。"
                "西伯利亚大铁路沿南部横贯东西，连接人口稠密区与资源产地。",
        think="西伯利亚大铁路为什么不沿北冰洋沿岸修建，而要走南部？",
        remember="人口在西、资源在东，南部铁路一条线：暖、密、便开发。",
    ),
}
