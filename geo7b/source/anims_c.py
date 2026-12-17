# -*- coding: utf-8 -*-
"""地理七下动画模块 C：内联 SVG + CSS 动画（800×500，类名 gc- 前缀隔离）。

ANIMS_C: name -> dict(title, html, caption, think, remember)
底图为真实地形（Natural Earth 海岸线/水系 + Terrarium DEM 山体阴影分层设色），标注覆盖其上；剖面为示意。
动画尊重 prefers-reduced-motion：用户要求减少动态时全部暂停。
"""

_CSS = """
.gc-wrap{width:100%;max-width:800px;margin:0 auto}
.gc-wrap svg{display:block;width:100%;height:auto;border-radius:12px}
.gc-wrap text{font-family:"Noto Sans SC","PingFang SC","Microsoft YaHei",sans-serif;paint-order:stroke;stroke:rgba(255,255,255,.8);stroke-width:3px}
.gc-wrap path[fill*="-land"]{opacity:.14}.gc-wrap g[clip-path]{opacity:.62}
.gc-flow{stroke-dasharray:7 7;animation:gc-dash 1.65s linear infinite}
@keyframes gc-dash{to{stroke-dashoffset:-28}}
.gc-fall{animation:gc-fall 2.85s ease-in infinite}
@keyframes gc-fall{0%{transform:translateY(-10px);opacity:0}25%{opacity:1}100%{transform:translateY(30px);opacity:0}}
.gc-rise{animation:gc-rise 3.9s ease-out infinite}
@keyframes gc-rise{0%{transform:translateY(10px);opacity:0}30%{opacity:1}100%{transform:translateY(-34px);opacity:0}}
.gc-pulse{transform-box:fill-box;transform-origin:center;animation:gc-pulse 3.9s ease-in-out infinite}
@keyframes gc-pulse{0%,100%{transform:scale(1);opacity:.88}50%{transform:scale(1.09);opacity:1}}
.gc-sway{transform-box:fill-box;transform-origin:50% 100%;animation:gc-sway 4.8s ease-in-out infinite}
@keyframes gc-sway{0%,100%{transform:rotate(-2.4deg)}50%{transform:rotate(2.4deg)}}
.gc-drift{animation:gc-drift 9s ease-in-out infinite alternate}
@keyframes gc-drift{from{transform:translateX(-9px)}to{transform:translateX(13px)}}
.gc-spin{transform-box:fill-box;transform-origin:center;animation:gc-spin 24s linear infinite}
@keyframes gc-spin{to{transform:rotate(360deg)}}
.gc-flicker{transform-box:fill-box;transform-origin:50% 100%;animation:gc-flicker 1.5s ease-in-out infinite alternate}
@keyframes gc-flicker{from{transform:scaleY(.86) scaleX(1)}to{transform:scaleY(1.14) scaleX(.94)}}
.gc-wave{animation:gc-wave 5.1s ease-in-out infinite alternate}
@keyframes gc-wave{from{transform:translateX(-6px)}to{transform:translateX(6px)}}
.gc-mote{animation:gc-mote 5.1s ease-out infinite}
@keyframes gc-mote{0%{transform:translateY(8px);opacity:0}35%{opacity:.95}100%{transform:translateY(-30px);opacity:0}}
.gc-twinkle{transform-box:fill-box;transform-origin:center;animation:gc-twinkle 3.6s ease-in-out infinite}
@keyframes gc-twinkle{0%,100%{transform:scale(.55);opacity:.4}50%{transform:scale(1.2);opacity:1}}
.gc-leaf{transform-box:fill-box;transform-origin:center;animation:gc-leaf 6.3s ease-in-out infinite}
@keyframes gc-leaf{0%{transform:translate(0,0) rotate(0deg);opacity:0}25%{opacity:1}100%{transform:translate(34px,42px) rotate(160deg);opacity:0}}
@media (prefers-reduced-motion:reduce){
  .gc-wrap *,.gc-wrap *::before,.gc-wrap *::after{
    animation-play-state:paused!important}
}
"""


def _html(cls, label, inner):
    return ('<div class="gc-wrap ' + cls + '"><style>' + _CSS + '</style>'
            '<svg viewBox="0 0 800 500" xmlns="http://www.w3.org/2000/svg" '
            'role="img" aria-label="' + label + '">' + inner + '</svg></div>')


# ---------------------------------------------------------------- 1 美国剖面+农业带
_USA = _html("gc-usa", "美国沿北纬40度地形剖面与农业带示意", """
<defs>
  <linearGradient id="gc-usa-sky" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#DCEEF7"/><stop offset="1" stop-color="#F7F3E3"/>
  </linearGradient>
  <linearGradient id="gc-usa-land" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#C9A46A"/><stop offset=".55" stop-color="#A8B97E"/>
    <stop offset="1" stop-color="#7E9B5E"/>
  </linearGradient>
  <linearGradient id="gc-usa-sea" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#7FB3D5"/><stop offset="1" stop-color="#2F5D7C"/>
  </linearGradient>
  <marker id="gc-usa-ar" markerWidth="9" markerHeight="9" refX="7.5" refY="4.5" orient="auto">
    <path d="M0,0 L9,4.5 L0,9 z" fill="#2F7C8C"/></marker>
  <clipPath id="gc-usa-clip">
    <g stroke="#5A4A2A" stroke-width="2.4" stroke-dasharray="8 5" opacity=".85">
  <line x1="260" y1="338" x2="260" y2="460"/><line x1="410" y1="336" x2="410" y2="462"/>
  <line x1="560" y1="334" x2="560" y2="424"/><line x1="410" y1="424" x2="700" y2="424"/>
</g>
<path d="M92,352 L214,342 L336,348 L472,338 L578,334 L638,348 L700,382
             L692,424 L648,448 L612,436 L596,462 L574,440 L470,462 L318,460
             L186,452 L104,424 L88,386 Z"/>
  </clipPath>
</defs>
<rect width="800" height="500" fill="url(#gc-usa-sky)"/><image href="assets/base_c_usa_profile.jpg" width="800" height="500" preserveAspectRatio="none"/>
<rect x="10" y="44" width="780" height="288" rx="14" fill="#FFFFFF" opacity=".78" stroke="#B9C4CE" stroke-width="1.6"/>
<text x="28" y="34" font-size="19" font-weight="800" fill="#1E2E3A">上：沿 40°N 地形剖面（西 → 东，高度夸大示意）</text>
<g class="gc-spin" stroke="#F0A83A" stroke-width="4" stroke-linecap="round"><line x1="742" y1="14" x2="742" y2="24"/><line x1="742" y1="80" x2="742" y2="90"/><line x1="704" y1="52" x2="714" y2="52"/><line x1="770" y1="52" x2="780" y2="52"/><line x1="715" y1="25" x2="722" y2="32"/><line x1="762" y1="72" x2="769" y2="79"/><line x1="769" y1="25" x2="762" y2="32"/><line x1="722" y1="72" x2="715" y2="79"/></g>
<circle cx="742" cy="52" r="22" fill="#F6C453" class="gc-pulse"/>
<!-- 海洋 -->
<path d="M0,252 L92,252 L92,306 L0,306 Z" fill="url(#gc-usa-sea)"/>
<path d="M716,252 L800,252 L800,306 L716,306 Z" fill="url(#gc-usa-sea)"/>
<text x="44" y="286" text-anchor="middle" font-size="16" font-weight="700" fill="#FFFFFF">太平洋</text>
<text x="758" y="286" text-anchor="middle" font-size="16" font-weight="700" fill="#FFFFFF">大西洋</text>
<!-- 剖面：海岸山脉-中央谷地-内华达-大盆地-落基-大平原-中央平原-阿巴拉契亚-沿海平原 -->
<path d="M92,252 L116,196 L136,182 L156,232 L176,240 L202,150 L222,128 L244,196
         L292,204 L322,196 L352,112 L376,92 L402,168 L446,206 L516,230 L566,240
         L606,238 L640,196 L664,178 L690,226 L716,246 L716,306 L92,306 Z"
      fill="url(#gc-usa-land)" stroke="#7A6A45" stroke-width="2"/>
<path d="M210,140 L222,128 L236,146 L226,152 L218,144 L212,152 Z" fill="#FFFFFF"/>
<path d="M362,104 L376,92 L392,110 L380,116 L372,106 L364,116 Z" fill="#FFFFFF"/>
<!-- 密西西比河 -->
<path data-part="central" d="M586,238 C582,258 590,278 584,300" fill="none" stroke="#2F7C8C" stroke-width="4" stroke-linecap="round"/>
<text data-part="central" x="596" y="282" font-size="13" fill="#2F5D7C">密西西比河</text>
<!-- 标注 -->
<g font-size="16.5" font-weight="700" fill="#1E2E3A" text-anchor="middle" style="paint-order:stroke;stroke:rgba(255,255,255,.95);stroke-width:4.5px;stroke-linejoin:round">
  <text data-part="west" x="128" y="168" font-weight="700">海岸山脉</text>
  <text data-part="west" x="216" y="112" font-weight="700">内华达山脉</text>
  <text data-part="west" x="272" y="188">大盆地</text>
  <text data-part="west" x="376" y="76" font-weight="700">落基山脉</text>
  <text data-part="plains" x="478" y="196" font-weight="700">大平原</text>
  <text data-part="central" x="560" y="218">中央平原</text>
  <text data-part="east" x="652" y="162" font-weight="700">阿巴拉契亚山脉</text>
  <text data-part="east" x="652" y="182" font-size="14" fill="#4A4234">低缓</text>
  <text data-part="west" x="376" y="52" font-size="13" fill="#8A6329">西部高山（科迪勒拉山系）</text>
  <text data-part="central" x="516" y="150" font-size="13" fill="#4A6B3A">中部平原广阔</text>
</g>
<!-- 太平洋湿润气流与降雨 -->
<path data-part="west" d="M26,150 C70,132 104,140 132,168" fill="none" stroke="#2F7C8C" stroke-width="3.5"
      class="gc-flow" marker-end="url(#gc-usa-ar)"/>
<text data-part="west" x="30" y="128" font-size="13" fill="#2F5D7C">太平洋湿润气流</text>
<g stroke="#4A90C4" stroke-width="3" stroke-linecap="round">
  <line x1="118" y1="196" x2="112" y2="212" class="gc-fall"/>
  <line x1="140" y1="196" x2="134" y2="212" class="gc-fall" style="animation-delay:-.6s"/>
  <line x1="640" y1="196" x2="634" y2="212" class="gc-fall" style="animation-delay:-1.1s"/>
  <line x1="664" y1="196" x2="658" y2="212" class="gc-fall" style="animation-delay:-.3s"/>
</g>
<line x1="92" y1="252" x2="716" y2="252" stroke="#8A97A3" stroke-dasharray="5 5"/>
<text x="404" y="326" text-anchor="middle" font-size="14.5" font-weight="700" fill="#33424E">地势：西高、东低，中部低平——呈南北纵列的三大地形区</text>
<!-- 下：农业带示意 -->
<text x="28" y="352" font-size="0" fill="none">.</text>
<g clip-path="url(#gc-usa-clip)">
  <rect data-part="west" x="80" y="330" width="180" height="140" fill="#D9B380" opacity=".52"/>
  <rect data-part="plains" x="260" y="330" width="150" height="140" fill="#EFD27A" opacity=".52"/>
  <rect data-part="central" x="410" y="330" width="150" height="140" fill="#8FBC6B" opacity=".52"/>
  <rect data-part="east" x="560" y="330" width="150" height="72" fill="#8FC1D9" opacity=".52"/>
  <rect data-part="south" x="410" y="424" width="300" height="46" fill="#E8A0A8" opacity=".52"/>
  <rect data-part="west" x="80" y="424" width="330" height="46" fill="#C9A46A" opacity=".52"/>
</g>
<g stroke="#5A4A2A" stroke-width="2.4" stroke-dasharray="8 5" opacity=".85">
  <line x1="260" y1="338" x2="260" y2="460"/><line x1="410" y1="336" x2="410" y2="462"/>
  <line x1="560" y1="334" x2="560" y2="424"/><line x1="410" y1="424" x2="700" y2="424"/>
</g>
<path d="M92,352 L214,342 L336,348 L472,338 L578,334 L638,348 L700,382
         L692,424 L648,448 L612,436 L596,462 L574,440 L470,462 L318,460
         L186,452 L104,424 L88,386 Z"
      fill="none" stroke="#7A6A45" stroke-width="2"/>
<line x1="84" y1="384" x2="706" y2="384" stroke="#B4472F" stroke-width="2" stroke-dasharray="8 6"/>
<text x="712" y="388" font-size="13" fill="#B4472F" font-weight="700">40°N</text>
<g font-size="15" font-weight="700" text-anchor="middle" fill="#33424E">
  <text data-part="west" x="172" y="392">畜牧和灌溉</text><text data-part="west" x="172" y="412">农业区</text>
  <text data-part="west" x="172" y="432" font-size="12" font-weight="400" fill="#6B5636">西部干旱</text>
  <text data-part="plains" x="335" y="396">小麦区</text>
  <text x="335" y="416" font-size="12" font-weight="400" fill="#7A6420">大平原</text>
  <text data-part="central" x="485" y="396">玉米带</text>
  <text x="485" y="416" font-size="12" font-weight="400" fill="#33512A">中央平原</text>
  <text data-part="east" x="632" y="372">乳畜带</text>
  <text data-part="east" x="632" y="390" font-size="12" font-weight="400" fill="#2F5D7C">东北部·五大湖</text>
  <text data-part="south" x="540" y="450">棉花带（南部）</text>
</g>
<g class="gc-sway" stroke="#4A7C3A" stroke-width="3" stroke-linecap="round">
  <path d="M470,432 L470,448 M462,438 L470,432 L478,438" fill="none"/>
</g>
<g fill="#E8A13A"><circle class="gc-mote" cx="170" cy="440" r="4"/><circle class="gc-mote" cx="330" cy="436" r="3.6" style="animation-delay:1.1s"/><circle class="gc-mote" cx="540" cy="440" r="3.4" style="animation-delay:2s"/></g>
<text x="28" y="488" font-size="14" fill="#33424E">下：农业带分布示意（与剖面上下对应大致经度）——因地制宜，地区专业化</text>
""")

# ---------------------------------------------------------------- 2 澳大利亚降水半环
_AUS = _html("gc-aus", "澳大利亚年降水量半环状分布示意", """
<defs>
  <linearGradient id="gc-aus-sea" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#E6F0F4"/><stop offset="1" stop-color="#C8DFEA"/>
  </linearGradient>
  <marker id="gc-aus-ar" markerWidth="9" markerHeight="9" refX="7.5" refY="4.5" orient="auto">
    <path d="M0,0 L9,4.5 L0,9 z" fill="#2F7C8C"/></marker>
  <clipPath id="gc-aus-clip">
    <path d="M212,152 L258,122 L322,104 L352,132 L398,124 L438,152 L472,112
             L504,66 L526,104 L546,162 L576,232 L592,302 L576,362 L542,406
             L472,428 L392,412 L302,428 L216,406 L186,342 L176,262 L192,192 Z"/>
  </clipPath>
</defs>
<rect width="800" height="500" fill="url(#gc-aus-sea)"/><image href="assets/base_c_australia_rain.jpg" width="800" height="500" preserveAspectRatio="none"/>
<text x="28" y="36" font-size="18" font-weight="700" fill="#33424E">澳大利亚年降水量：半环状分布（等降水量线示意）</text>
<text x="104" y="270" font-size="16" font-weight="700" fill="#2F5D7C">印度洋</text>
<text x="600" y="200" font-size="16" font-weight="700" fill="#2F5D7C">太平洋</text>
<text x="392" y="450" text-anchor="middle" font-size="14" fill="#2F5D7C">大澳大利亚湾</text>
<g clip-path="url(#gc-aus-clip)">
  <!-- 半环降水带：半透明色带透出真实地形 + 等降水量边界线，不再一坨色块 -->
  <path data-part="east" d="M258,96 A205,205 0 1 1 258,434" fill="none" stroke="#2E8B6E" stroke-width="46" opacity=".34"/>
  <path data-part="inland" d="M292,128 A162,162 0 1 1 292,402" fill="none" stroke="#7FB069" stroke-width="44" opacity=".34"/>
  <path data-part="inland" d="M326,162 A118,118 0 1 1 326,368" fill="none" stroke="#E3C878" stroke-width="42" opacity=".38"/>
  <path data-part="center" d="M356,196 A76,76 0 1 1 356,334" fill="none" stroke="#E8A868" stroke-width="40" opacity=".38"/>
  <polygon data-part="north" points="282,104 330,82 404,80 446,102 430,132 366,144 300,130" fill="#2E8B6E" opacity=".28" stroke="#1E6B4F" stroke-width="2.2" stroke-dasharray="8 5" stroke-linejoin="round"/>
  <polygon data-part="southwest" points="176,392 214,374 262,384 272,414 236,432 188,424" fill="#7FB069" opacity=".30" stroke="#4E7D3A" stroke-width="2.2" stroke-dasharray="8 5" stroke-linejoin="round"/>
  <polygon data-part="center" points="336,238 386,216 444,232 458,278 424,316 362,312 330,278" fill="#C95F38" opacity=".30" stroke="#A8842C" stroke-width="2.2" stroke-dasharray="8 5" stroke-linejoin="round"/>
  <!-- 等降水量线（边界） -->
  <g fill="none" stroke-width="2.6" stroke-dasharray="8 5">
    <path d="M275,118 A183,183 0 1 1 275,412" stroke="#1E6B4F"/>
    <path d="M309,145 A140,140 0 1 1 309,385" stroke="#4E7D3A"/>
    <path d="M341,179 A97,97 0 1 1 341,351" stroke="#A8842C"/>
  </g>
</g>
<g font-size="13" font-weight="700" paint-order="stroke" stroke="rgba(255,255,255,.9)" stroke-width="3.5">
  <text x="548" y="150" fill="#1E6B4F">1000mm</text>
  <text x="516" y="196" fill="#4E7D3A">500mm</text>
  <text x="478" y="238" fill="#8A6A1C">200mm</text>
</g>
<path d="M212,152 L258,122 L322,104 L352,132 L398,124 L438,152 L472,112
         L504,66 L526,104 L546,162 L576,232 L592,302 L576,362 L542,406
         L472,428 L392,412 L302,428 L216,406 L186,342 L176,262 L192,192 Z"
      fill="none" stroke="#7A6A45" stroke-width="2.5"/>
<!-- 大分水岭 -->
<path data-part="range" d="M528,150 C548,210 562,272 556,336 C552,372 540,396 522,410" fill="none"
      stroke="#6B4A2A" stroke-width="4" stroke-dasharray="2 9" stroke-linecap="round"/>
<text data-part="range" x="500" y="300" font-size="14" font-weight="700" fill="#5A3A1E"
      transform="rotate(78 500 300)">大分水岭</text>
<!-- 太平洋湿润气流被阻挡 -->
<path data-part="range" d="M664,252 C626,246 596,248 570,258" fill="none" stroke="#2F7C8C" stroke-width="4"
      class="gc-flow" marker-end="url(#gc-aus-ar)"/>
<text data-part="range" x="618" y="232" font-size="13" fill="#2F5D7C">湿润气流</text>
<g stroke="#4A90C4" stroke-width="3" stroke-linecap="round">
  <line x1="566" y1="282" x2="560" y2="298" class="gc-fall"/>
  <line x1="584" y1="300" x2="578" y2="316" class="gc-fall" style="animation-delay:-.7s"/>
  <line x1="392" y1="96" x2="386" y2="112" class="gc-fall" style="animation-delay:-1.2s"/>
  <line x1="420" y1="100" x2="414" y2="116" class="gc-fall" style="animation-delay:-.4s"/>
</g>
<!-- 城市 -->
<g font-size="13.5" fill="#26333D">
  <circle cx="338" cy="116" r="4.5" fill="#26333D"/><text data-part="north" x="300" y="104">达尔文</text>
  <circle cx="578" cy="316" r="4.5" fill="#26333D"/><text data-part="east" x="540" y="306">布里斯班</text>
  <circle cx="566" cy="368" r="4.5" fill="#26333D"/><text data-part="east" x="574" y="388">悉尼</text>
  <circle cx="528" cy="408" r="4.5" fill="#26333D"/><text data-part="east" x="492" y="446">墨尔本</text>
  <circle cx="208" cy="398" r="4.5" fill="#26333D"/><text data-part="southwest" x="168" y="428">珀斯</text>
  <circle cx="392" cy="265" r="4.5" fill="#FFFFFF"/><text data-part="center" x="404" y="260" fill="#7A2E14" font-weight="700">艾丽斯斯普林斯</text>
  <text data-part="center" x="392" y="292" text-anchor="middle" fill="#7A2E14" font-weight="700">中西部干旱</text>
</g>
<!-- 图例与成因 -->
<g transform="translate(642,286)">
  <rect x="-14" y="-16" width="158" height="196" rx="10" fill="#FFFFFF" opacity=".92" stroke="#C9D4DA"/>
  <text x="0" y="6" font-size="14" font-weight="700" fill="#33424E">年降水量</text>
  <rect data-part="east" x="0" y="16" width="20" height="13" fill="#2E8B6E"/><text x="28" y="27" font-size="13" fill="#33424E">&gt;1000 mm</text>
  <rect data-part="inland" x="0" y="38" width="20" height="13" fill="#7FB069"/><text x="28" y="49" font-size="13" fill="#33424E">500–1000 mm</text>
  <rect data-part="inland" x="0" y="60" width="20" height="13" fill="#E3C878"/><text x="28" y="71" font-size="13" fill="#33424E">200–500 mm</text>
  <rect data-part="center" x="0" y="82" width="20" height="13" fill="#C95F38"/><text x="28" y="93" font-size="13" fill="#33424E">&lt;200 mm</text>
  <text x="0" y="122" font-size="12.5" fill="#6C6558">沿海多 → 内陆少</text>
  <text x="0" y="144" font-size="12.5" fill="#6C6558">呈半环状递减</text>
  <text x="0" y="166" font-size="12.5" fill="#6C6558">开口朝向西部</text>
</g>
<g fill="#E8762D"><circle class="gc-mote" cx="372" cy="286" r="4"/><circle class="gc-mote" cx="414" cy="278" r="3.4" style="animation-delay:1.2s"/></g>
<g font-size="13.5" fill="#33424E">
  <text x="28" y="470">成因：东部大分水岭阻挡太平洋湿润气流，东侧多雨、西侧少雨；</text>
  <text x="28" y="492">中西部受副热带高压与西澳大利亚寒流影响干旱；北部受季风影响多雨。</text>
</g>
""")

# ---------------------------------------------------------------- 3 亚马孙碳循环
_BRA = _html("gc-bra", "亚马孙热带雨林碳循环与破坏的影响示意", """
<defs>
  <linearGradient id="gc-bra-sky" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#D6EDF7"/><stop offset="1" stop-color="#FFF6DE"/>
  </linearGradient>
  <linearGradient id="gc-bra-canopy" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#4E9B47"/><stop offset="1" stop-color="#256B33"/>
  </linearGradient>
  <linearGradient id="gc-bra-river" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#3E7CB1"/><stop offset="1" stop-color="#7FB3D5"/>
  </linearGradient>
  <marker id="gc-bra-ar" markerWidth="9" markerHeight="9" refX="7.5" refY="4.5" orient="auto">
    <path d="M0,0 L9,4.5 L0,9 z" fill="#1E7A5A"/></marker>
  <marker id="gc-bra-arr" markerWidth="9" markerHeight="9" refX="7.5" refY="4.5" orient="auto">
    <path d="M0,0 L9,4.5 L0,9 z" fill="#B4472F"/></marker>
</defs>
<rect width="800" height="500" fill="url(#gc-bra-sky)"/><image href="assets/base_c_brazil_carbon.jpg" width="800" height="500" preserveAspectRatio="none"/>
<circle cx="70" cy="58" r="26" fill="#F6C453" class="gc-pulse"/>
<g class="gc-drift" data-part="rain" fill="#FFFFFF" opacity=".95">
  <ellipse cx="300" cy="64" rx="66" ry="22"/><ellipse cx="348" cy="52" rx="46" ry="20"/>
</g>
<text x="250" y="34" text-anchor="middle" font-size="18" font-weight="700" fill="#1E5B33">完整雨林：碳汇</text>
<text x="640" y="34" text-anchor="middle" font-size="18" font-weight="700" fill="#8E3220">砍伐焚烧后：碳源</text>
<line x1="508" y1="48" x2="508" y2="408" stroke="#FFFFFF" stroke-width="3" stroke-dasharray="8 7"/>
<!-- 左：雨林 -->
<g>
  <rect x="96" y="300" width="16" height="104" fill="#6B4A2A"/>
  <rect x="226" y="286" width="18" height="118" fill="#5A3A1E"/>
  <rect x="356" y="302" width="15" height="102" fill="#6B4A2A"/>
  <g data-part="store" fill="url(#gc-bra-canopy)">
    <circle cx="104" cy="262" r="66"/><circle cx="190" cy="226" r="76"/>
    <circle cx="282" cy="252" r="72"/><circle cx="376" cy="268" r="60"/>
    <circle cx="238" cy="196" r="58"/><circle cx="140" cy="200" r="50"/>
  </g>
  <g fill="#6FBF5E" opacity=".8">
    <circle cx="168" cy="208" r="26"/><circle cx="292" cy="224" r="24"/>
    <circle cx="104" cy="244" r="20"/><circle cx="372" cy="250" r="20"/>
  </g>
</g>
<rect x="0" y="398" width="508" height="38" fill="#3A2A14"/>
<text x="254" y="423" text-anchor="middle" font-size="16" font-weight="700" fill="#FFF3D6">碳库：树木 + 土壤中储存大量碳</text>
<path d="M0,446 C120,432 240,458 360,446 C430,440 478,448 508,444 L508,470 L0,470 Z"
      fill="url(#gc-bra-river)" class="gc-wave"/>
<text x="150" y="463" font-size="16" font-weight="700" fill="#FFFFFF" stroke="#14486B" stroke-width="4" paint-order="stroke">亚马孙河</text>
<!-- CO2 吸收 / O2 释放 / 蒸腾降雨 -->
<path data-part="absorb" d="M96,120 C96,158 100,182 112,206" fill="none" stroke="#1E7A5A" stroke-width="4"
      class="gc-flow" marker-end="url(#gc-bra-ar)"/>
<text data-part="absorb" x="52" y="108" font-size="15" font-weight="700" fill="#1E7A5A">CO₂</text>
<text data-part="absorb" x="40" y="152" font-size="13" fill="#1E7A5A">光合作用</text>
<text data-part="absorb" x="40" y="170" font-size="13" fill="#1E7A5A">吸收</text>
<path data-part="absorb" d="M404,206 C416,172 420,146 418,118" fill="none" stroke="#2F7C8C" stroke-width="4"
      class="gc-flow" marker-end="url(#gc-bra-ar)"/>
<text data-part="absorb" x="424" y="112" font-size="15" font-weight="700" fill="#2F7C8C">O₂ 释放</text>
<path data-part="rain" d="M262,150 C262,124 270,104 286,88" fill="none" stroke="#4A90C4" stroke-width="3.5"
      class="gc-flow" marker-end="url(#gc-bra-ar)"/>
<text data-part="rain" x="196" y="96" font-size="13" fill="#2F5D7C">蒸腾水汽 ↑</text>
<g stroke="#4A90C4" stroke-width="3" stroke-linecap="round">
  <line x1="286" y1="92" x2="280" y2="108" class="gc-fall"/>
  <line x1="316" y1="92" x2="310" y2="108" class="gc-fall" style="animation-delay:-.6s"/>
  <line x1="346" y1="92" x2="340" y2="108" class="gc-fall" style="animation-delay:-1.2s"/>
</g>
<text data-part="rain" x="356" y="104" font-size="13" fill="#2F5D7C">降雨回落</text>
<g fill="#1E7A5A"><circle cx="96" cy="150" r="5" class="gc-fall"/>
  <circle cx="404" cy="180" r="5" fill="#2F7C8C" class="gc-rise"/></g>
<!-- 右：破坏 -->
<rect x="508" y="398" width="292" height="72" fill="#A8743C"/>
<g fill="#8A6A42">
  <path d="M556,400 L562,362 L578,362 L584,400 Z"/><path d="M648,400 L654,368 L668,368 L674,400 Z"/>
  <path d="M728,400 L734,358 L750,358 L756,400 Z"/>
</g>
<text x="654" y="424" text-anchor="middle" font-size="16" font-weight="700" fill="#2E1F0A">树桩 · 牧场 · 耕地</text>
<g class="gc-flicker" data-part="cut">
  <path d="M606,402 C590,368 606,344 618,316 C632,346 646,368 634,402 Z" fill="#E8762D"/>
  <path d="M612,402 C604,380 614,364 620,348 C628,366 632,382 626,402 Z" fill="#F6C453"/>
</g>
<g fill="#9AA5AD" opacity=".8">
  <circle cx="622" cy="286" r="16" class="gc-rise"/>
  <circle cx="646" cy="252" r="20" class="gc-rise" style="animation-delay:-.9s"/>
  <circle cx="676" cy="212" r="24" class="gc-rise" style="animation-delay:-1.7s"/>
</g>
<path data-part="release" d="M700,330 C706,282 712,232 714,182" fill="none" stroke="#B4472F" stroke-width="4"
      class="gc-flow" marker-end="url(#gc-bra-arr)"/>
<text data-part="release" x="690" y="162" font-size="15" font-weight="700" fill="#B4472F">CO₂ 大量释放</text>
<text x="654" y="458" text-anchor="middle" font-size="15.5" font-weight="700" fill="#5E1A0C">碳汇减弱 → 温室气体增多</text>
<g fill="#7FB069"><ellipse class="gc-leaf" cx="180" cy="240" rx="9" ry="5"/><ellipse class="gc-leaf" cx="300" cy="210" rx="8" ry="4.6" style="animation-delay:1.4s"/><ellipse class="gc-leaf" cx="120" cy="300" rx="8" ry="4.6" style="animation-delay:2.6s"/></g>
<g fill="#F0A83A"><circle class="gc-mote" cx="600" cy="380" r="4"/><circle class="gc-mote" cx="648" cy="372" r="3.4" style="animation-delay:1s"/></g>
<!-- 底部功能条 -->
<rect x="0" y="470" width="800" height="30" fill="#14401F"/>
<text x="400" y="491" text-anchor="middle" font-size="16" font-weight="700" fill="#FFFFFF">
  “地球之肺” · 调节全球气候 · 涵养水源 · 保护土壤 · 生物基因宝库</text>
""")

# ---------------------------------------------------------------- 4 南极冰盖沙盘
# 底图 base_c_antarctic_ice.jpg = DEM 方位网格斜透视沙盘（tools/make_polar_maps.py，
# 垂直夸大）；站址按真实经纬度投影：长城(250,410) 中山(610,252) 昆仑(497,208)
# 泰山(564,219) 秦岭(368,199)。右下剖面小窗为冰盖厚度示意剖面。
_ANT = _html("gc-ant", "南极冰盖沙盘立体地形与中国科考站", """
<image href="assets/base_c_antarctic_ice.jpg" width="800" height="500" preserveAspectRatio="none"/>
<rect x="18" y="14" width="430" height="58" rx="12" fill="#FFFFFF" opacity=".92"/>
<text x="36" y="42" font-size="19" font-weight="700" fill="#16303F">南极冰盖沙盘（DEM 立体地形）</text>
<text x="36" y="64" font-size="13" fill="#3E5A6B">真实海岸线 · 冰面高程渲染 · 垂直夸大 · 站址按真实经纬度</text>
<text x="96" y="392" font-size="15" font-weight="700" fill="#FFFFFF">南冰洋</text>
<g data-part="dome">
  <path d="M497,196 C470,238 440,268 404,292" fill="none" stroke="#2F7C8C" stroke-width="3.5" class="gc-flow"/>
  <path d="M540,220 C580,240 606,262 628,292" fill="none" stroke="#2F7C8C" stroke-width="3.5" class="gc-flow"/>
  <text x="430" y="330" text-anchor="middle" font-size="14" font-weight="700" fill="#16303F">冰流自冰穹向沿海移动</text>
  <circle cx="400" cy="240" r="5" fill="#16303F"/>
  <text x="400" y="262" text-anchor="middle" font-size="13" font-weight="700" fill="#16303F">南极点</text>
</g>
<g font-size="14" font-weight="700" fill="#7A1F10" text-anchor="middle">
  <g data-part="changcheng"><circle cx="250" cy="410" r="7" fill="#D63A2F" stroke="#FFFFFF" stroke-width="2.5"/><text x="250" y="436">长城站 1985</text></g>
  <g data-part="zhongshan"><circle cx="610" cy="252" r="7" fill="#D63A2F" stroke="#FFFFFF" stroke-width="2.5"/><text x="642" y="246">中山站 1989</text></g>
  <g data-part="kunlun"><circle cx="497" cy="208" r="7" fill="#D63A2F" stroke="#FFFFFF" stroke-width="2.5"/><text x="497" y="188">昆仑站·冰穹A 2009</text></g>
  <g data-part="taishan"><circle cx="564" cy="219" r="7" fill="#D63A2F" stroke="#FFFFFF" stroke-width="2.5"/><text x="592" y="212">泰山站 2014</text></g>
  <g data-part="qinling"><circle cx="368" cy="199" r="7" fill="#D63A2F" stroke="#FFFFFF" stroke-width="2.5"/><text x="340" y="182">秦岭站 2024</text></g>
</g>
<g>
  <rect x="512" y="322" width="272" height="132" rx="12" fill="#FFFFFF" opacity=".94" stroke="#B9D2E2"/>
  <text x="648" y="346" text-anchor="middle" font-size="14" font-weight="700" fill="#16303F">冰盖剖面小窗（纵向夸大）</text>
  <path d="M528,420 C570,372 612,352 648,352 C686,352 724,374 768,420 L768,434 L528,434 Z" fill="#D8EBF5" stroke="#7FB3D5" stroke-width="2"/>
  <path d="M528,434 C590,424 706,424 768,434 L768,444 L528,444 Z" fill="#6B5A44"/>
  <line x1="648" y1="352" x2="648" y2="432" stroke="#B4472F" stroke-width="2.5" stroke-dasharray="5 4"/>
  <text x="658" y="398" font-size="12.5" font-weight="700" fill="#B4472F">平均厚约2000多米</text>
  <text x="648" y="426" text-anchor="middle" font-size="12" fill="#2F5D7C">冰盖 · 淡水宝库</text>
</g>
<rect x="0" y="470" width="800" height="30" fill="#16222B"/>
<text x="400" y="491" text-anchor="middle" font-size="16" font-weight="700" fill="#FFFFFF">世界的寒极（极端低温 −89.2℃）· 风库 · 白色沙漠（降水稀少）</text>
""")

# ---------------------------------------------------------------- 5 两极对比
# 底图 base_c_polar_compare.jpg = 北/南极等距方位投影真实海岸线并排
# （tools/make_polar_maps.py）；左中心 SVG(200,235) 右中心(600,235)。
_POL = _html("gc-pol", "北极地区与南极地区对比：方位投影地图与对比表", """
<image href="assets/base_c_polar_compare.jpg" width="800" height="500" preserveAspectRatio="none"/>
<line x1="400" y1="0" x2="400" y2="470" stroke="#FFFFFF" stroke-width="3"/>
<g text-anchor="middle">
  <rect x="96" y="12" width="208" height="52" rx="12" fill="#FFFFFF" opacity=".92"/>
  <text x="200" y="38" font-size="19" font-weight="700" fill="#1E4A66">北极地区</text>
  <text x="200" y="58" font-size="12.5" fill="#3E5A6B">北极圈 66.5°N 以北 · 陆包洋</text>
  <rect x="496" y="12" width="208" height="52" rx="12" fill="#FFFFFF" opacity=".92"/>
  <text x="600" y="38" font-size="19" font-weight="700" fill="#3A2E5E">南极地区</text>
  <text x="600" y="58" font-size="12.5" fill="#3E5A6B">南极圈 66.5°S 以南 · 洋包陆</text>
</g>
<g data-part="north-sea" font-size="14" font-weight="700" fill="#16303F">
  <text x="200" y="239" text-anchor="middle" fill="#FFFFFF">北冰洋·海冰</text>
  <text x="86" y="150">格陵兰岛</text><text x="268" y="330">亚洲</text>
  <text x="70" y="330">北美洲</text><text x="292" y="140">欧洲</text>
</g>
<g data-part="south-land" font-size="14" font-weight="700" fill="#16303F">
  <text x="600" y="239" text-anchor="middle">南极洲·冰盖</text>
  <text x="452" y="150" fill="#FFFFFF">南极半岛</text>
  <text x="688" y="330" fill="#FFFFFF">南冰洋</text>
</g>
<circle data-part="compare" cx="400" cy="235" r="27" fill="#F6C453" stroke="#FFFFFF" stroke-width="4" class="gc-pulse"/>
<text x="400" y="243" text-anchor="middle" font-size="16" font-weight="700" fill="#6B4A00">VS</text>
<g font-size="13.5">
  <rect x="16" y="356" width="368" height="108" rx="12" fill="#FFFFFF" opacity=".94"/>
  <rect x="416" y="356" width="368" height="108" rx="12" fill="#FFFFFF" opacity=".94"/>
  <g fill="#16303F">
    <text data-part="north-sea" x="32" y="382">气温：严寒，相对较暖（约 −40℃）</text>
    <text data-part="north-sea" x="32" y="406">冰层：海冰，厚约数米</text>
    <text data-part="north-life" x="32" y="430">动物：北极熊、海豹</text>
    <text data-part="north-life" x="32" y="454">居民：周边原住民定居</text>
    <text data-part="south-land" x="432" y="382">气温：更冷干燥多狂风（最低 −89.2℃）</text>
    <text data-part="south-land" x="432" y="406">冰层：大陆冰盖，平均厚约2000多米</text>
    <text data-part="south-life" x="432" y="430">动物：企鹅、海豹、磷虾</text>
    <text data-part="south-life" x="432" y="454">居民：无定居人口，仅科考人员</text>
  </g>
</g>
<rect x="0" y="470" width="800" height="30" fill="#1E2E3A"/>
<text x="400" y="491" text-anchor="middle" font-size="16" font-weight="700" fill="#FFFFFF">相同点：都有极昼、极夜现象（半年白天、半年黑夜）· 海陆分布正好相反</text>
""")

ANIMS_C = {
    "usa_profile": {
        "title": "美国：40°N 剖面与农业带",
        "dur": 14,
        "readouts": [["地势海拔（示意）", "米", 0], ["年降水量约", "毫米", 0]],
        "steps": [
            {"part": "west", "at": 0.0, "label": "西部高山·畜牧灌溉", "vals": [4000, 400],
             "desc": "西部是科迪勒拉山系，海岸山脉、内华达山脉、落基山脉高耸，气候干旱，以畜牧和灌溉农业为主。"},
            {"part": "plains", "at": 0.28, "label": "大平原·小麦区", "vals": [900, 500],
             "desc": "落基山以东是大平原，地势渐低、降水渐增，适宜小麦生长，是重要的小麦区。"},
            {"part": "central", "at": 0.52, "label": "中央平原·玉米带", "vals": [300, 900],
             "desc": "中央平原地势低平、土壤肥沃、春夏气温高，密西西比河贯穿，是著名的玉米带。"},
            {"part": "east", "at": 0.76, "label": "东北部·乳畜带", "vals": [1200, 1000],
             "desc": "阿巴拉契亚山脉低缓；东北部及五大湖沿岸气候冷湿、城市人口密集，乳畜带应运而生。"},
            {"part": "south", "at": 0.92, "label": "南部·棉花带", "vals": [150, 1100],
             "desc": "南部纬度低、热量充足，是棉花带——农业带布局正是因地制宜、地区专业化的结果。"},
        ],
        "html": _USA,
        "caption": "沿40°N自西向东：太平洋—海岸山脉—内华达山脉—大盆地—落基山脉—大平原—中央平原—阿巴拉契亚山脉—大西洋，地势西高东低、中部低平。农业带与地形、气候对应：西部干旱为畜牧和灌溉农业区，大平原为小麦区，中央平原为玉米带，东北部及五大湖沿岸为乳畜带，南部为棉花带。",
        "think": "为什么玉米带在中央平原、乳畜带在东北部？想一想地形、气候与市场（城市人口）各起了什么作用。",
        "remember": "西高东低中平原；西牧中麦玉米，东北乳畜南棉花——因地制宜、地区专业化。",
    },
    "australia_rain": {
        "title": "澳大利亚：降水半环状分布",
        "dur": 14,
        "readouts": [["年降水量约", "毫米", 0], ["距海岸（示意）", "千米", 0]],
        "steps": [
            {"part": "east", "at": 0.0, "label": "东部沿海多雨", "vals": [1200, 0],
             "desc": "东部沿海年降水量超过 1 000 毫米，悉尼、布里斯班一带湿润，是人口城市集中区。"},
            {"part": "range", "at": 0.24, "label": "大分水岭阻挡湿气", "vals": [800, 150],
             "desc": "大分水岭纵贯东部，阻挡太平洋湿润气流深入内陆：东侧迎风坡多雨，西侧背风坡少雨。"},
            {"part": "inland", "at": 0.44, "label": "向内陆递减", "vals": [350, 600],
             "desc": "越过山岭向西，降水由 500～1 000 毫米递减到 200～500 毫米，草原渐变为荒漠。"},
            {"part": "center", "at": 0.64, "label": "中西部干旱", "vals": [150, 1200],
             "desc": "中西部受副热带高压与西澳大利亚寒流影响，年降水不足 200 毫米，是干旱的中心。"},
            {"part": "southwest", "at": 0.8, "label": "西南角冬雨", "vals": [700, 0],
             "desc": "西南角珀斯一带为地中海气候，冬季多雨，成为半环开口处的一块湿润飞地。"},
            {"part": "north", "at": 0.93, "label": "北部季风多雨", "vals": [1500, 0],
             "desc": "北部达尔文受季风影响，雨季降水丰沛——降水自北、东、南沿海向内陆递减，呈半环状。"},
        ],
        "html": _AUS,
        "caption": "澳大利亚年降水量从北、东、南沿海向内陆递减，呈半环状，开口朝向西部：东部沿海超过1000毫米，中西部不足200毫米。东部大分水岭阻挡太平洋湿润气流，迎风坡多雨、背风坡少雨；中西部受副热带高压和西澳大利亚寒流影响而干旱；北部受季风影响降水较多。",
        "think": "同样在沿海，为什么悉尼多雨而中西部沿海干旱？大分水岭、副热带高压和寒流分别怎样影响降水？",
        "remember": "半环开口朝西：沿海多、内陆少；东岭挡湿气，中西高压加寒流。",
    },
    "brazil_carbon": {
        "title": "巴西：亚马孙雨林的碳循环",
        "dur": 14,
        "readouts": [["碳储量（示意指数）", "", 0], ["净吸碳（示意指数）", "", 0]],
        "steps": [
            {"part": "absorb", "at": 0.0, "label": "光合作用吸碳放氧", "vals": [100, 100],
             "desc": "完整雨林通过光合作用吸收二氧化碳、释放氧气，被称为“地球之肺”。"},
            {"part": "rain", "at": 0.28, "label": "蒸腾降雨·涵养水源", "vals": [100, 90],
             "desc": "雨林蒸腾大量水汽、促进降雨，涵养亚马孙河水源，调节区域乃至全球气候。"},
            {"part": "store", "at": 0.52, "label": "碳锁在林木与土壤", "vals": [100, 80],
             "desc": "吸收的碳大量储存在树木和土壤中形成碳库，完整雨林是重要的碳汇。"},
            {"part": "cut", "at": 0.76, "label": "砍伐焚烧开牧场", "vals": [70, -40],
             "desc": "砍伐、焚烧雨林开辟牧场耕地，碳库被打开，储存的碳开始释放。"},
            {"part": "release", "at": 0.92, "label": "碳汇变碳源", "vals": [45, -90],
             "desc": "二氧化碳大量释放，碳汇减弱甚至变为碳源，加剧全球气候变暖——保护与开发须并重。"},
        ],
        "html": _BRA,
        "caption": "亚马孙热带雨林通过光合作用吸收二氧化碳、释放氧气，碳大量储存在树木和土壤中，同时蒸腾水汽、促进降雨，起到调节全球气候、涵养水源、保护土壤的作用，是生物基因宝库。砍伐和焚烧会把储存的碳以二氧化碳形式释放，碳汇减弱，加剧全球气候变暖。",
        "think": "雨林既吸收二氧化碳（光合作用），也释放二氧化碳（呼吸、分解）。为什么保护完整雨林仍然有利于减缓气候变暖？",
        "remember": "吸碳储碳在林土，蒸腾降雨调气候；砍伐焚烧变碳源，保护开发要并重。",
    },
    "antarctic_ice": {
        "title": "南极：冰盖剖面与中国科考站",
        "dur": 14,
        "readouts": [["科考站建成年份", "年", 0], ["冰层厚度约", "米", 0]],
        "steps": [
            {"part": "dome", "at": 0.0, "label": "巨厚冰盖·淡水宝库", "vals": [1985, 2000],
             "desc": "南极洲 98% 被冰雪覆盖，冰层平均厚约 2 000 多米，冰流自冰穹向沿海移动，是淡水资源宝库。"},
            {"part": "changcheng", "at": 0.2, "label": "长城站（1985）", "vals": [1985, 100],
             "desc": "1985 年建成的长城站是中国第一个南极科考站，位于南极半岛附近的沿海地区。"},
            {"part": "zhongshan", "at": 0.4, "label": "中山站（1989）", "vals": [1989, 800],
             "desc": "1989 年建成的中山站位于东南极沿海，是深入内陆考察的重要基地。"},
            {"part": "kunlun", "at": 0.6, "label": "昆仑站·冰穹A（2009）", "vals": [2009, 3000],
             "desc": "2009 年建成的昆仑站位于南极内陆冰盖最高点冰穹 A 附近，冰层厚达约 3 000 米。"},
            {"part": "taishan", "at": 0.8, "label": "泰山站（2014）", "vals": [2014, 2000],
             "desc": "2014 年建成的泰山站位于中山站与昆仑站之间，是内陆考察的中继站。"},
            {"part": "qinling", "at": 0.94, "label": "秦岭站（2024）", "vals": [2024, 500],
             "desc": "2024 年开站的秦岭站位于罗斯海沿岸，中国南极科考站已达五座，布局不断完善。"},
        ],
        "html": _ANT,
        "caption": "南极洲98%的面积被冰雪覆盖，冰层平均厚度约2000多米，是地球上淡水资源最丰富的地区，冰流自内陆冰穹向沿海移动，边缘形成冰架并崩解为冰山。中国已建成长城站（1985）、中山站（1989）、昆仑站（2009，冰穹A）、泰山站（2014）和秦岭站（2024）。",
        "think": "南极降水稀少被称为“白色沙漠”，为什么却拥有世界最丰富的淡水资源？冰盖融化又会对海平面产生什么影响？",
        "remember": "寒极风库白色漠，冰盖两千米厚；长城中山昆仑泰山秦岭，科考向内陆走。",
    },
    "polar_compare": {
        "title": "两极对比：北极与南极",
        "dur": 14,
        "readouts": [["最低气温（示意）", "℃", 0], ["冰层厚度约", "米", 0]],
        "steps": [
            {"part": "north-sea", "at": 0.0, "label": "北极：陆包洋", "vals": [-40, 3],
             "desc": "北极地区以北冰洋为中心，周围是亚洲、欧洲、北美洲大陆，表面覆盖着海冰。"},
            {"part": "north-life", "at": 0.26, "label": "北极熊与原住民", "vals": [-45, 3],
             "desc": "代表动物是北极熊；周边陆地有原住民定居，气候严寒但相对南极较暖。"},
            {"part": "south-land", "at": 0.5, "label": "南极：洋包陆", "vals": [-70, 2000],
             "desc": "南极地区以南极洲大陆为中心，周围是太平洋、大西洋、印度洋，覆盖巨厚冰盖。"},
            {"part": "south-life", "at": 0.74, "label": "企鹅与科考人员", "vals": [-65, 2000],
             "desc": "代表动物是企鹅；南极无定居人口，只有各国科考人员，气候更寒冷、干燥、多狂风。"},
            {"part": "compare", "at": 0.92, "label": "相同点：极昼极夜", "vals": [-70, 2000],
             "desc": "两地海陆分布正好相反，但都有极昼、极夜现象——记住“北陆包洋熊海冰，南洋包陆鹅冰盖”。"},
        ],
        "html": _POL,
        "caption": "北极地区以北冰洋为中心、周围是大陆，表面多海冰，代表动物是北极熊，周边有原住民定居；南极地区以南极洲大陆为中心、周围是海洋，覆盖巨厚冰盖，代表动物是企鹅，无定居人口、只有科考人员，气候比北极更寒冷、干燥、多狂风。两地都有极昼、极夜现象。",
        "think": "为什么南极比北极更冷？从海陆分布（冰盖大陆与海洋）和海拔两个角度想一想。",
        "remember": "北陆包洋熊海冰，南洋包陆鹅冰盖；极昼极夜两地有，南极更冷无人住。",
    },
}
