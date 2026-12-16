# -*- coding: utf-8 -*-
"""地理七年级下册 · 动画模块 A（内联 SVG + CSS 动画）。

ANIMS_A: dict[str, dict]，每项含 title / html / caption / think / remember。
html 为自包含片段：<div class="ga-wrap ..."><style>…</style><svg …></svg></div>
- viewBox 统一 800×500，类名与 @keyframes 均以 ga- 为前缀并按模块再分段，
  多个模块同页共存不串样式；渐变 id 同样按模块唯一命名。
- 播放方式：纯 CSS infinite 循环，无 JS、无外链资源。
- 无障碍：prefers-reduced-motion 时暂停全部动画；svg 带 role/aria-label。
- 图形为教学示意图（轮廓与高程非等比例），科学关系按教材口径绘制，
  简化之处在 caption 中注明。
"""

__all__ = ["ANIMS_A"]


# ---------------------------------------------------------------- asia_profile
_ASIA_HTML = r"""
<div class="ga-wrap ga-asia" role="img" aria-label="亚洲地势中部高四周低，河流呈放射状流向四周海洋；下方为北纬30度地势剖面">
<style>
.ga-asia{font-family:"Noto Sans SC","PingFang SC","Microsoft YaHei",sans-serif}
.ga-asia svg{display:block;width:100%;height:auto;border-radius:14px}
.ga-asia .ga-asia-t{font-size:25px;font-weight:800;fill:#173a3a;letter-spacing:1px}
.ga-asia .ga-asia-sub{font-size:13.5px;fill:#4d6b6b}
.ga-asia .ga-asia-lab{font-size:14px;font-weight:700;fill:#173a3a}
.ga-asia .ga-asia-sm{font-size:12px;fill:#33565a}
.ga-asia .ga-asia-sea{font-size:14px;font-weight:700;fill:#0f5e8c;letter-spacing:3px}
.ga-asia .ga-asia-river{fill:none;stroke:#1b8fd6;stroke-width:4;stroke-linecap:round;stroke-dasharray:9 7;animation:ga-asia-flow 1.1s linear infinite}
.ga-asia .ga-asia-river2{fill:none;stroke:#57b6e8;stroke-width:2.6;stroke-linecap:round;stroke-dasharray:7 6;animation:ga-asia-flow 1.4s linear infinite}
@keyframes ga-asia-flow{to{stroke-dashoffset:-32}}
.ga-asia .ga-asia-ring{fill:none;stroke:#e8a13a;stroke-width:2.5;transform-origin:400px 150px;animation:ga-asia-ring 3.2s ease-out infinite}
.ga-asia .ga-asia-ring2{animation-delay:1.6s}
@keyframes ga-asia-ring{0%{transform:scale(.45);opacity:.9}100%{transform:scale(1.55);opacity:0}}
.ga-asia .ga-asia-cloud{animation:ga-asia-drift 9s ease-in-out infinite alternate}
@keyframes ga-asia-drift{from{transform:translateX(-14px)}to{transform:translateX(18px)}}
.ga-asia .ga-asia-dot{animation:ga-asia-trek 10s ease-in-out infinite}
@keyframes ga-asia-trek{0%,100%{transform:translate(0,0)}20%{transform:translate(118px,28px)}42%{transform:translate(230px,-68px)}64%{transform:translate(364px,34px)}82%{transform:translate(504px,38px)}92%{transform:translate(620px,42px)}}
.ga-asia .ga-asia-vapor{fill:#bfe6f7;animation:ga-asia-vapor 3.6s ease-out infinite}
@keyframes ga-asia-vapor{0%{transform:translateY(10px);opacity:0}35%{opacity:.95}100%{transform:translateY(-30px);opacity:0}}
.ga-asia .ga-asia-spark{fill:#ffffff;transform-origin:center;transform-box:fill-box;animation:ga-asia-spark 2.2s ease-in-out infinite}
@keyframes ga-asia-spark{0%,100%{transform:scale(.5);opacity:.35}50%{transform:scale(1.25);opacity:1}}
.ga-asia .ga-asia-wave{fill:none;stroke:#7cc4ea;stroke-width:2.4;stroke-linecap:round;stroke-dasharray:10 8;animation:ga-asia-flow 2.2s linear infinite}
@media (prefers-reduced-motion:reduce){.ga-asia *{animation-play-state:paused!important}}
</style>
<svg viewBox="0 0 800 500" xmlns="http://www.w3.org/2000/svg">
<defs>
<linearGradient id="gaAsiaBg" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#eaf6fb"/><stop offset=".58" stop-color="#fdf6e3"/><stop offset="1" stop-color="#f7ecd2"/>
</linearGradient>
<radialGradient id="gaAsiaHigh" cx=".5" cy=".45" r=".65">
<stop offset="0" stop-color="#fff7e0"/><stop offset=".45" stop-color="#f3cf8a"/><stop offset=".8" stop-color="#d99a4e"/><stop offset="1" stop-color="#b97a35"/>
</radialGradient>
<linearGradient id="gaAsiaLand" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#cfe3b8"/><stop offset="1" stop-color="#9dbf7e"/>
</linearGradient>
<linearGradient id="gaAsiaProf" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#e9b96e"/><stop offset=".55" stop-color="#c98d4b"/><stop offset="1" stop-color="#8a5a2b"/>
</linearGradient>
<linearGradient id="gaAsiaSea" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#a8dcf2"/><stop offset="1" stop-color="#4d9fd0"/>
</linearGradient>
</defs>
<rect width="800" height="500" fill="url(#gaAsiaBg)"/>
<text x="34" y="42" class="ga-asia-t">亚洲：中部高，四周低</text>
<text x="34" y="66" class="ga-asia-sub">上 · 河流呈放射状流向四周海洋　　下 · 沿 30°N 的地势剖面（示意）</text>

<!-- 上：放射状水系示意 -->
<path d="M96 150 Q120 84 250 78 Q400 62 548 82 Q690 96 700 156 Q706 218 612 240 Q520 262 400 258 Q250 262 158 238 Q84 216 96 150Z" fill="url(#gaAsiaLand)" stroke="#7ba05c" stroke-width="2"/>
<ellipse data-part="highland" cx="400" cy="150" rx="128" ry="56" fill="url(#gaAsiaHigh)" stroke="#a96f2e" stroke-width="2"/>
<ellipse class="ga-asia-ring" cx="400" cy="150" rx="128" ry="56"/>
<ellipse class="ga-asia-ring ga-asia-ring2" cx="400" cy="150" rx="128" ry="56"/>
<path data-part="highland" d="M330 150 l26-34 20 24 18-30 26 32 18-22 24 30z" fill="#fffdf4" stroke="#c9a35f" stroke-width="1.6"/>
<text data-part="highland" x="400" y="196" text-anchor="middle" class="ga-asia-lab">青藏高原 · 帕米尔高原</text>
<text data-part="highland" x="400" y="214" text-anchor="middle" class="ga-asia-sm">“世界屋脊”——亚洲地势的最高处</text>

<!-- 放射状河流：北/东/南/西南 -->
<path class="ga-asia-river2" data-part="rivers" d="M368 104 Q350 84 338 66"/>
<path class="ga-asia-river2" data-part="rivers" d="M432 104 Q452 84 466 66"/>
<text data-part="rivers" x="300" y="60" class="ga-asia-sm">鄂毕河 · 叶尼塞河 → 北冰洋</text>
<path class="ga-asia-river" data-part="rivers" d="M512 128 Q590 116 652 132"/>
<path class="ga-asia-river" data-part="rivers" d="M516 158 Q600 166 660 196"/>
<text data-part="rivers" x="596" y="112" class="ga-asia-sm">黄河</text>
<text data-part="rivers" x="612" y="192" class="ga-asia-sm">长江</text>
<path class="ga-asia-river" data-part="rivers" d="M452 202 Q478 232 474 256"/>
<path class="ga-asia-river2" data-part="rivers" d="M392 206 Q392 234 378 258"/>
<text data-part="rivers" x="486" y="244" class="ga-asia-sm">湄公河</text>
<path class="ga-asia-river" data-part="rivers" d="M330 188 Q272 214 228 244"/>
<path class="ga-asia-river2" data-part="rivers" d="M292 162 Q226 176 176 210"/>
<text data-part="rivers" x="196" y="262" class="ga-asia-sm">恒河 · 印度河</text>

<text x="30" y="128" class="ga-asia-sm">← 欧洲方向</text>
<text x="716" y="150" class="ga-asia-sea">太平洋</text>
<text x="640" y="272" class="ga-asia-sea">印度洋</text>
<g class="ga-asia-cloud" fill="#ffffff" opacity=".92">
<ellipse cx="170" cy="98" rx="34" ry="13"/><ellipse cx="196" cy="90" rx="24" ry="12"/>
<ellipse cx="618" cy="84" rx="30" ry="12"/><ellipse cx="640" cy="77" rx="20" ry="10"/>
</g>
<path class="ga-asia-wave" d="M700 196 q14-8 28 0 q14 8 28 0"/>
<path class="ga-asia-wave" d="M560 282 q14-8 28 0 q14 8 28 0"/>
<g><circle class="ga-asia-vapor" cx="726" cy="232" r="5"/><circle class="ga-asia-vapor" cx="748" cy="244" r="4" style="animation-delay:1.2s"/><circle class="ga-asia-vapor" cx="606" cy="292" r="4.6" style="animation-delay:.6s"/><circle class="ga-asia-vapor" cx="632" cy="300" r="3.6" style="animation-delay:1.8s"/><circle class="ga-asia-spark" cx="356" cy="122" r="3.4"/><circle class="ga-asia-spark" cx="420" cy="112" r="2.8" style="animation-delay:.7s"/><circle class="ga-asia-spark" cx="448" cy="128" r="3" style="animation-delay:1.4s"/></g>

<!-- 分隔与剖面 -->
<line x1="34" y1="296" x2="766" y2="296" stroke="#cbb98d" stroke-width="1.6" stroke-dasharray="6 6"/>
<text x="34" y="322" class="ga-asia-lab">30°N 剖面：西 → 东</text>
<text x="766" y="322" text-anchor="end" class="ga-asia-sm">高程示意，非等比例</text>
<rect x="34" y="436" width="732" height="34" fill="url(#gaAsiaSea)" opacity=".85"/>
<text data-part="plain" x="716" y="458" text-anchor="middle" font-size="12.5" font-weight="700" fill="#ffffff">东海</text>
<path d="M34 436 L96 402 L150 418 L214 430 L292 344 L326 330 L352 352 L420 452 L486 428 L560 436 L646 438 L700 440 L700 470 L34 470Z" fill="url(#gaAsiaProf)" stroke="#7c4f22" stroke-width="2"/>
<path d="M292 344 L326 330 L352 352 L338 356 L326 344 L312 358Z" fill="#fffdf4"/>
<line x1="34" y1="436" x2="766" y2="436" stroke="#0f5e8c" stroke-width="1.6" stroke-dasharray="5 5"/>
<text x="40" y="430" class="ga-asia-sm">海平面</text>
<g class="ga-asia-dot"><circle cx="96" cy="398" r="7" fill="#d64541" stroke="#fff" stroke-width="2.5"/></g>
<text data-part="west" x="96" y="388" text-anchor="middle" class="ga-asia-sm">伊朗高原</text>
<text data-part="indus" x="214" y="416" text-anchor="middle" class="ga-asia-sm">印度河平原</text>
<text data-part="highland" x="326" y="316" text-anchor="middle" class="ga-asia-lab">青藏高原</text>
<text data-part="basin" x="460" y="412" text-anchor="middle" class="ga-asia-sm">四川盆地</text>
<text data-part="plain" x="600" y="416" text-anchor="middle" class="ga-asia-sm">长江中下游平原</text>
<path d="M34 486 H766" stroke="#b7a678" stroke-width="1.4"/>
<text x="34" y="498" class="ga-asia-sm" font-size="11">西 → 东</text>
<text x="766" y="498" text-anchor="end" class="ga-asia-sm" font-size="11">地势起伏大 · 长河多发源于中部山地高原</text>
</svg>
</div>
"""


# --------------------------------------------------------------------- monsoon
_MONSOON_HTML = r"""
<div class="ga-wrap ga-mon" role="img" aria-label="亚洲季风冬夏风向相反：冬季风从陆地吹向海洋寒冷干燥，夏季风从海洋吹向陆地温暖湿润">
<style>
.ga-mon{font-family:"Noto Sans SC","PingFang SC","Microsoft YaHei",sans-serif}
.ga-mon svg{display:block;width:100%;height:auto;border-radius:14px}
.ga-mon .ga-mon-t{font-size:25px;font-weight:800;fill:#173a3a;letter-spacing:1px}
.ga-mon .ga-mon-sub{font-size:13.5px;fill:#4d6b6b}
.ga-mon .ga-mon-lab{font-size:15px;font-weight:700;fill:#173a3a}
.ga-mon .ga-mon-sm{font-size:12.5px;fill:#33565a}
.ga-mon .ga-mon-sea{font-size:15px;font-weight:700;fill:#0f5e8c;letter-spacing:4px}
.ga-mon .ga-mon-winter{animation:ga-mon-win 12s ease-in-out infinite}
.ga-mon .ga-mon-summer{animation:ga-mon-sum 12s ease-in-out infinite}
@keyframes ga-mon-win{0%,42%{opacity:1}52%,92%{opacity:0}100%{opacity:1}}
@keyframes ga-mon-sum{0%,42%{opacity:0}52%,92%{opacity:1}100%{opacity:0}}
.ga-mon .ga-mon-cold{fill:none;stroke:#2b6fd6;stroke-width:5;stroke-linecap:round;stroke-dasharray:11 8;animation:ga-mon-flow 1s linear infinite}
.ga-mon .ga-mon-warm{fill:none;stroke:#e86a4e;stroke-width:5;stroke-linecap:round;stroke-dasharray:11 8;animation:ga-mon-flow 1s linear infinite}
.ga-mon .ga-mon-wet{fill:none;stroke:#159a7c;stroke-width:5;stroke-linecap:round;stroke-dasharray:11 8;animation:ga-mon-flow 1s linear infinite}
@keyframes ga-mon-flow{to{stroke-dashoffset:-38}}
.ga-mon .ga-mon-rain{stroke:#2b8fd6;stroke-width:3;stroke-linecap:round;animation:ga-mon-rain 1.1s linear infinite}
@keyframes ga-mon-rain{0%{transform:translateY(-6px);opacity:0}35%{opacity:1}100%{transform:translateY(16px);opacity:0}}
.ga-mon .ga-mon-snow{fill:#ffffff;animation:ga-mon-snow 3.4s linear infinite}
@keyframes ga-mon-snow{0%{transform:translateY(-8px);opacity:0}30%{opacity:1}100%{transform:translateY(26px);opacity:0}}
.ga-mon .ga-mon-pulse{transform-origin:center;transform-box:fill-box;animation:ga-mon-pulse 2.6s ease-in-out infinite}
@keyframes ga-mon-pulse{0%,100%{transform:scale(1)}50%{transform:scale(1.14)}}
.ga-mon .ga-mon-mote{animation:ga-mon-mote 2.8s ease-in-out infinite}
@keyframes ga-mon-mote{0%{transform:translate(0,0);opacity:0}30%{opacity:.95}100%{transform:translate(46px,30px);opacity:0}}
.ga-mon .ga-mon-hand{animation:ga-mon-hand 12s ease-in-out infinite}
@keyframes ga-mon-hand{0%,42%{transform:translateX(0)}52%,92%{transform:translateX(300px)}100%{transform:translateX(0)}}
@media (prefers-reduced-motion:reduce){.ga-mon *{animation-play-state:paused!important}}
</style>
<svg viewBox="0 0 800 500" xmlns="http://www.w3.org/2000/svg">
<defs>
<linearGradient id="gaMonBg" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#eaf6fb"/><stop offset="1" stop-color="#fdf3dd"/>
</linearGradient>
<linearGradient id="gaMonLand" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#e7dfc2"/><stop offset=".6" stop-color="#cfe0ae"/><stop offset="1" stop-color="#a9c98b"/>
</linearGradient>
<linearGradient id="gaMonSea" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#bfe6f5"/><stop offset="1" stop-color="#5da9d6"/>
</linearGradient>
<marker id="gaMonAhB" markerWidth="9" markerHeight="9" refX="6" refY="3" orient="auto"><path d="M0 0 L7 3 L0 6Z" fill="#2b6fd6"/></marker>
<marker id="gaMonAhR" markerWidth="9" markerHeight="9" refX="6" refY="3" orient="auto"><path d="M0 0 L7 3 L0 6Z" fill="#e86a4e"/></marker>
<marker id="gaMonAhG" markerWidth="9" markerHeight="9" refX="6" refY="3" orient="auto"><path d="M0 0 L7 3 L0 6Z" fill="#159a7c"/></marker>
</defs>
<rect width="800" height="500" fill="url(#gaMonBg)"/>
<rect x="0" y="330" width="800" height="170" fill="url(#gaMonSea)"/>
<text x="34" y="42" class="ga-mon-t">亚洲季风：冬夏风向相反</text>
<text x="34" y="66" class="ga-mon-sub">成因：海陆热力性质差异 —— 陆地升温、降温都比海洋快</text>

<!-- 亚洲大陆示意：印度半岛 + 东亚 -->
<path d="M70 330 L96 168 Q130 92 300 80 Q520 66 648 118 Q726 150 716 232 Q710 292 640 318 L596 330 Q560 286 512 300 Q462 314 430 344 L392 392 L352 330 Q300 318 252 330Z" fill="url(#gaMonLand)" stroke="#7ba05c" stroke-width="2.2"/>
<path d="M252 330 L392 392 L430 344 Q390 316 330 318 Q282 320 252 330Z" fill="#b9d29a" stroke="#7ba05c" stroke-width="1.6"/>
<text data-part="land" x="352" y="150" class="ga-mon-lab">亚洲大陆</text>
<text data-part="land" x="338" y="336" class="ga-mon-sm">印度半岛</text>
<text data-part="land" x="592" y="252" class="ga-mon-sm">东亚</text>
<text x="120" y="420" class="ga-mon-sea">印度洋</text>
<text x="620" y="420" class="ga-mon-sea">太平洋</text>
<text x="452" y="448" class="ga-mon-sm">南海</text>

<!-- 冬季 -->
<g class="ga-mon-winter" data-part="winter">
<circle cx="330" cy="168" r="42" fill="#dceeff" stroke="#2b6fd6" stroke-width="2.5"/>
<g class="ga-mon-pulse"><text x="330" y="162" text-anchor="middle" font-size="30" font-weight="800" fill="#2b6fd6">高</text></g>
<text x="330" y="190" text-anchor="middle" class="ga-mon-sm">亚洲高压</text>
<text x="330" y="228" text-anchor="middle" class="ga-mon-sm">陆地冷 · 气压高</text>
<path class="ga-mon-cold" d="M470 196 Q540 252 612 322" marker-end="url(#gaMonAhB)"/>
<path class="ga-mon-cold" d="M420 240 Q486 300 540 356" marker-end="url(#gaMonAhB)"/>
<path class="ga-mon-cold" d="M300 252 Q330 312 322 372" marker-end="url(#gaMonAhB)"/>
<text x="556" y="238" class="ga-mon-lab" fill="#2b6fd6">西北风</text>
<text x="238" y="316" class="ga-mon-lab" fill="#2b6fd6">东北风</text>
<g><circle class="ga-mon-snow" cx="520" cy="150" r="4"/><circle class="ga-mon-snow" cx="556" cy="168" r="3.4" style="animation-delay:.8s"/><circle class="ga-mon-snow" cx="486" cy="176" r="3" style="animation-delay:1.6s"/></g>
<g fill="#ffffff"><circle class="ga-mon-mote" cx="452" cy="214" r="4"/><circle class="ga-mon-mote" cx="492" cy="246" r="3.4" style="animation-delay:.9s"/><circle class="ga-mon-mote" cx="318" cy="282" r="3.6" style="animation-delay:1.7s"/></g>
<rect x="34" y="84" width="150" height="64" rx="12" fill="#2b6fd6"/>
<text x="109" y="112" text-anchor="middle" font-size="21" font-weight="800" fill="#fff">❄ 冬季风</text>
<text x="109" y="136" text-anchor="middle" font-size="13" fill="#dceeff">陆 → 海 · 寒冷干燥</text>
</g>

<!-- 夏季 -->
<g class="ga-mon-summer" data-part="summer">
<circle cx="330" cy="168" r="42" fill="#ffe3d9" stroke="#e86a4e" stroke-width="2.5"/>
<g class="ga-mon-pulse"><text x="330" y="162" text-anchor="middle" font-size="30" font-weight="800" fill="#d64f35">低</text></g>
<text x="330" y="190" text-anchor="middle" class="ga-mon-sm">亚洲低压</text>
<text x="330" y="228" text-anchor="middle" class="ga-mon-sm">陆地热 · 气压低</text>
<path class="ga-mon-warm" d="M612 322 Q540 252 472 198" marker-end="url(#gaMonAhR)"/>
<path class="ga-mon-warm" d="M540 356 Q486 300 424 242" marker-end="url(#gaMonAhR)"/>
<path class="ga-mon-wet" data-part="sw" d="M196 428 Q272 368 330 300" marker-end="url(#gaMonAhG)"/>
<text x="556" y="238" class="ga-mon-lab" fill="#d64f35">东南风</text>
<text data-part="sw" x="176" y="384" class="ga-mon-lab" fill="#0f7a60">西南风（最强盛）</text>
<g fill="#ffffff" opacity=".95"><ellipse cx="508" cy="158" rx="42" ry="17"/><ellipse cx="538" cy="148" rx="28" ry="15"/></g>
<g><line class="ga-mon-rain" x1="486" y1="182" x2="480" y2="198"/><line class="ga-mon-rain" x1="512" y1="182" x2="506" y2="198" style="animation-delay:.35s"/><line class="ga-mon-rain" x1="538" y1="182" x2="532" y2="198" style="animation-delay:.7s"/></g>
<g fill="#ffffff" opacity=".95"><ellipse cx="356" cy="272" rx="36" ry="15"/><ellipse cx="382" cy="263" rx="24" ry="13"/></g>
<g><line class="ga-mon-rain" x1="338" y1="294" x2="332" y2="310"/><line class="ga-mon-rain" x1="362" y1="294" x2="356" y2="310" style="animation-delay:.4s"/></g>
<g fill="#bfe6f7"><circle class="ga-mon-mote" cx="560" cy="330" r="4.2"/><circle class="ga-mon-mote" cx="500" cy="292" r="3.6" style="animation-delay:.8s"/><circle class="ga-mon-mote" cx="252" cy="392" r="4" style="animation-delay:1.6s"/></g>
<rect x="34" y="84" width="150" height="64" rx="12" fill="#e86a4e"/>
<text x="109" y="112" text-anchor="middle" font-size="21" font-weight="800" fill="#fff">☀ 夏季风</text>
<text x="109" y="136" text-anchor="middle" font-size="13" fill="#ffe9e2">海 → 陆 · 温暖湿润</text>
</g>

<!-- 底部季节切换条 -->
<rect x="196" y="462" width="408" height="22" rx="11" fill="#ffffff" opacity=".85"/>
<rect x="204" y="467" width="92" height="12" rx="6" fill="#2b6fd6"/>
<rect x="504" y="467" width="92" height="12" rx="6" fill="#e86a4e"/>
<g class="ga-mon-hand"><circle cx="250" cy="473" r="13" fill="#173a3a" stroke="#fff" stroke-width="3"/></g>
<text x="250" y="497" text-anchor="middle" class="ga-mon-sm">冬</text>
<text x="550" y="497" text-anchor="middle" class="ga-mon-sm">夏</text>
<text x="400" y="497" text-anchor="middle" class="ga-mon-sm">东亚季风与南亚季风 · 自动切换中</text>
</svg>
</div>
"""


# ------------------------------------------------------------- japan_subduction
_JAPAN_HTML = r"""
<div class="ga-wrap ga-jp" role="img" aria-label="太平洋板块向西俯冲到欧亚板块之下，形成日本海沟、岛弧火山和地震带">
<style>
.ga-jp{font-family:"Noto Sans SC","PingFang SC","Microsoft YaHei",sans-serif}
.ga-jp svg{display:block;width:100%;height:auto;border-radius:14px}
.ga-jp .ga-jp-t{font-size:25px;font-weight:800;fill:#173a3a;letter-spacing:1px}
.ga-jp .ga-jp-sub{font-size:13.5px;fill:#4d6b6b}
.ga-jp .ga-jp-lab{font-size:14.5px;font-weight:700;fill:#173a3a}
.ga-jp .ga-jp-sm{font-size:12.5px;fill:#33565a}
.ga-jp .ga-jp-white{font-size:13px;font-weight:700;fill:#ffffff}
.ga-jp .ga-jp-arrow{fill:none;stroke:#ffffff;stroke-width:4.5;stroke-linecap:round;stroke-dasharray:11 8;animation:ga-jp-flow 1s linear infinite}
.ga-jp .ga-jp-arrow-d{fill:none;stroke:#173a3a;stroke-width:4;stroke-linecap:round;stroke-dasharray:10 8;animation:ga-jp-flow 1.2s linear infinite}
@keyframes ga-jp-flow{to{stroke-dashoffset:-38}}
.ga-jp .ga-jp-magma{fill:#ffb03a;animation:ga-jp-rise 2.6s ease-in infinite}
@keyframes ga-jp-rise{0%{transform:translateY(26px);opacity:0}30%{opacity:1}100%{transform:translateY(-52px);opacity:0}}
.ga-jp .ga-jp-plume{fill:#8d99a6;transform-origin:center;transform-box:fill-box;animation:ga-jp-plume 3.6s ease-out infinite}
@keyframes ga-jp-plume{0%{transform:translateY(10px) scale(.55);opacity:0}35%{opacity:.85}100%{transform:translateY(-46px) scale(1.35);opacity:0}}
.ga-jp .ga-jp-ring{fill:none;stroke:#d64541;stroke-width:2.6;transform-origin:center;transform-box:fill-box;animation:ga-jp-ring 2.4s ease-out infinite}
@keyframes ga-jp-ring{0%{transform:scale(.3);opacity:1}100%{transform:scale(2.6);opacity:0}}
.ga-jp .ga-jp-shake{animation:ga-jp-shake 2.4s ease-in-out infinite}
@keyframes ga-jp-shake{0%,88%,100%{transform:translateX(0)}91%{transform:translateX(-3px)}94%{transform:translateX(3px)}97%{transform:translateX(-2px)}}
.ga-jp .ga-jp-wave{fill:none;stroke:#bfe6f5;stroke-width:3;stroke-linecap:round;stroke-dasharray:12 9;animation:ga-jp-flow 2s linear infinite}
.ga-jp .ga-jp-strata{fill:none;stroke:rgba(90,55,25,.35);stroke-width:2;stroke-dasharray:14 9}
.ga-jp .ga-jp-lava{fill:none;stroke:#ff7a2f;stroke-width:4;stroke-linecap:round;stroke-dasharray:8 6;animation:ga-jp-flow .9s linear infinite}
@media (prefers-reduced-motion:reduce){.ga-jp *{animation-play-state:paused!important}}
</style>
<svg viewBox="0 0 800 500" xmlns="http://www.w3.org/2000/svg">
<defs>
<linearGradient id="gaJpSky" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#dff2fb"/><stop offset="1" stop-color="#fdf3dd"/>
</linearGradient>
<linearGradient id="gaJpSea" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#5da9d6"/><stop offset="1" stop-color="#1d5f8f"/>
</linearGradient>
<linearGradient id="gaJpEurasia" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#a9c98b"/><stop offset=".35" stop-color="#c9a35f"/><stop offset="1" stop-color="#8a5a2b"/>
</linearGradient>
<linearGradient id="gaJpPacific" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#7d8fa3"/><stop offset="1" stop-color="#3d4c5e"/>
</linearGradient>
<radialGradient id="gaJpMagma" cx=".5" cy=".5" r=".55">
<stop offset="0" stop-color="#ffe08a"/><stop offset=".55" stop-color="#ff8a2f"/><stop offset="1" stop-color="#d63c1e"/>
</radialGradient>
<marker id="gaJpAhW" markerWidth="9" markerHeight="9" refX="6" refY="3" orient="auto"><path d="M0 0 L7 3 L0 6Z" fill="#ffffff"/></marker>
<marker id="gaJpAhD" markerWidth="9" markerHeight="9" refX="6" refY="3" orient="auto"><path d="M0 0 L7 3 L0 6Z" fill="#173a3a"/></marker>
</defs>
<rect width="800" height="500" fill="url(#gaJpSky)"/>
<text x="34" y="42" class="ga-jp-t">日本群岛：板块俯冲带上</text>
<text x="34" y="66" class="ga-jp-sub">太平洋板块向西俯冲 → 海沟 + 岛弧 + 火山地震带（剖面示意）</text>

<!-- 海洋 -->
<path d="M470 196 H800 V500 H560 Q520 360 470 196Z" fill="url(#gaJpSea)"/>
<path class="ga-jp-wave" d="M620 224 q16-9 32 0 q16 9 32 0 q16-9 32 0"/>
<text x="688" y="262" text-anchor="middle" font-size="16" font-weight="700" fill="#ffffff" letter-spacing="4">太平洋</text>

<!-- 地幔背景 -->
<path d="M0 300 H560 Q520 400 560 500 H0Z" fill="#5b3a24"/>
<path d="M0 368 Q200 344 400 368 Q520 382 560 420 L560 500 H0Z" fill="#7a2e1a" opacity=".75"/>
<text x="84" y="452" class="ga-jp-white" opacity=".9">地幔（软流层）</text>

<!-- 欧亚板块 -->
<path d="M0 216 L250 216 L330 196 L420 216 L486 252 L430 330 L300 386 L120 392 L0 372Z" fill="url(#gaJpEurasia)" stroke="#6e4a22" stroke-width="2"/>
<text x="128" y="282" class="ga-jp-lab">欧亚板块</text>
<text x="128" y="302" class="ga-jp-sm">日本位于其东缘</text>
<path class="ga-jp-arrow-d" d="M84 240 H196" marker-end="url(#gaJpAhD)"/>

<!-- 太平洋板块（俯冲板片） -->
<path data-part="pacific" d="M800 300 L560 300 L486 252 L430 330 L300 452 L356 486 L486 372 L580 344 L800 344Z" fill="url(#gaJpPacific)" stroke="#2c3947" stroke-width="2"/>
<text data-part="pacific" x="676" y="330" text-anchor="middle" class="ga-jp-white">太平洋板块</text>
<path data-part="pacific" class="ga-jp-arrow" d="M742 316 H612" marker-end="url(#gaJpAhW)"/>
<path class="ga-jp-arrow" d="M520 330 Q452 386 392 438" marker-end="url(#gaJpAhW)"/>
<text x="470" y="420" class="ga-jp-white" transform="rotate(38 470 420)">俯冲板片</text>

<path class="ga-jp-strata" d="M10 300 Q160 282 300 300 Q400 314 452 292"/>
<path class="ga-jp-strata" d="M10 340 Q150 324 280 340 Q380 352 430 330"/>
<!-- 日本海沟 -->
<path data-part="trench" d="M452 216 Q486 252 512 300" fill="none" stroke="#123f5e" stroke-width="5" stroke-linecap="round"/>
<text data-part="trench" x="528" y="238" class="ga-jp-lab" fill="#123f5e">日本海沟</text>
<text data-part="trench" x="528" y="258" class="ga-jp-sm">板块在此弯折下潜</text>

<!-- 岛弧与火山 -->
<g class="ga-jp-shake" data-part="volcano">
<path d="M214 216 L300 118 L386 216Z" fill="#6f7f8c" stroke="#46545f" stroke-width="2"/>
<path d="M272 150 L300 118 L328 150 L314 158 L300 146 L286 158Z" fill="#ffffff"/>
<path class="ga-jp-lava" d="M300 132 Q288 168 262 202"/>
<path class="ga-jp-lava" d="M300 132 Q316 170 344 204"/>
<path d="M120 216 Q170 178 226 216Z" fill="#8fbf7a" stroke="#5d8a4a" stroke-width="1.8"/>
<path d="M374 216 Q414 186 452 216Z" fill="#8fbf7a" stroke="#5d8a4a" stroke-width="1.8"/>
</g>
<text data-part="volcano" x="300" y="104" text-anchor="middle" class="ga-jp-lab">岛弧火山（如富士山）</text>
<g>
<circle class="ga-jp-plume" cx="300" cy="96" r="17"/>
<circle class="ga-jp-plume" cx="322" cy="88" r="13" style="animation-delay:1.2s"/>
<circle class="ga-jp-plume" cx="282" cy="84" r="11" style="animation-delay:2.3s"/>
</g>

<!-- 岩浆房与上升通道 -->
<ellipse data-part="magma" cx="300" cy="330" rx="58" ry="30" fill="url(#gaJpMagma)"/>
<path data-part="magma" d="M288 306 L296 150 L306 150 L314 306Z" fill="#ff8a2f" opacity=".9"/>
<circle class="ga-jp-magma" cx="300" cy="286" r="6"/>
<circle class="ga-jp-magma" cx="294" cy="262" r="4.6" style="animation-delay:.9s"/>
<circle class="ga-jp-magma" cx="306" cy="240" r="3.8" style="animation-delay:1.7s"/>
<circle class="ga-jp-magma" cx="298" cy="206" r="3.2" style="animation-delay:.4s"/>
<circle class="ga-jp-magma" cx="303" cy="176" r="2.6" style="animation-delay:1.3s"/>
<text data-part="magma" x="178" y="336" class="ga-jp-lab" fill="#a83a14">岩浆房</text>
<text data-part="magma" x="178" y="356" class="ga-jp-sm">板片脱水 → 岩浆上升喷发</text>

<!-- 震源带 -->
<g data-part="quake">
<circle cx="452" cy="316" r="13" class="ga-jp-ring"/>
<path d="M452 304 l3.6 7.4 8.2 1.2-5.9 5.8 1.4 8.1-7.3-3.9-7.3 3.9 1.4-8.1-5.9-5.8 8.2-1.2Z" fill="#d64541" stroke="#fff" stroke-width="1.4"/>
<circle cx="402" cy="380" r="11" class="ga-jp-ring" style="animation-delay:1.1s"/>
<path d="M402 370 l3 6.2 6.8 1-4.9 4.8 1.2 6.8-6.1-3.2-6.1 3.2 1.2-6.8-4.9-4.8 6.8-1Z" fill="#d64541" stroke="#fff" stroke-width="1.2"/>
</g>
<text data-part="quake" x="470" y="300" class="ga-jp-sm" fill="#a52a26">★ 震源沿俯冲带分布</text>
<text x="34" y="486" class="ga-jp-sm">多火山、地震频繁 · 岛弧呈弧形排列 · 板块边界为消亡边界</text>
</svg>
</div>
"""


# --------------------------------------------------------------------- malacca
_MALACCA_HTML = r"""
<div class="ga-wrap ga-mal" role="img" aria-label="马六甲海峡连接印度洋与太平洋，是欧洲东亚航线和中东石油运输的咽喉要道">
<style>
.ga-mal{font-family:"Noto Sans SC","PingFang SC","Microsoft YaHei",sans-serif}
.ga-mal svg{display:block;width:100%;height:auto;border-radius:14px}
.ga-mal .ga-mal-t{font-size:25px;font-weight:800;fill:#173a3a;letter-spacing:1px}
.ga-mal .ga-mal-sub{font-size:13.5px;fill:#4d6b6b}
.ga-mal .ga-mal-lab{font-size:15px;font-weight:700;fill:#173a3a}
.ga-mal .ga-mal-sm{font-size:12.5px;fill:#33565a}
.ga-mal .ga-mal-sea{font-size:16px;font-weight:700;fill:#0f5e8c;letter-spacing:4px}
.ga-mal .ga-mal-route{fill:none;stroke-width:4.2;stroke-linecap:round;stroke-dasharray:11 8;animation:ga-mal-flow 1.05s linear infinite}
.ga-mal .ga-mal-r1{stroke:#d64541}.ga-mal .ga-mal-r2{stroke:#e8a13a}.ga-mal .ga-mal-r3{stroke:#159a7c}
@keyframes ga-mal-flow{to{stroke-dashoffset:-38}}
.ga-mal .ga-mal-ship1{animation:ga-mal-ship1 11s ease-in-out infinite}
@keyframes ga-mal-ship1{0%{transform:translate(0,0) rotate(18deg);opacity:0}8%{opacity:1}46%{transform:translate(330px,118px) rotate(38deg)}58%{transform:translate(438px,196px) rotate(-24deg)}92%{opacity:1}100%{transform:translate(646px,86px) rotate(-32deg);opacity:0}}
.ga-mal .ga-mal-ship2{animation:ga-mal-ship2 13s ease-in-out infinite}
@keyframes ga-mal-ship2{0%{transform:translate(0,0) rotate(160deg);opacity:0}10%{opacity:1}48%{transform:translate(-268px,118px) rotate(150deg)}62%{transform:translate(-384px,42px) rotate(196deg)}92%{opacity:1}100%{transform:translate(-612px,-34px) rotate(178deg);opacity:0}}
.ga-mal .ga-mal-hub{fill:none;stroke:#d64541;stroke-width:2.6;transform-origin:center;transform-box:fill-box;animation:ga-mal-hub 2.4s ease-out infinite}
@keyframes ga-mal-hub{0%{transform:scale(.4);opacity:1}100%{transform:scale(2.8);opacity:0}}
.ga-mal .ga-mal-wake{fill:#ffffff;transform-origin:center;transform-box:fill-box;animation:ga-mal-wake 2.6s ease-out infinite}
@keyframes ga-mal-wake{0%{transform:scale(.4);opacity:.9}100%{transform:scale(1.9);opacity:0}}
.ga-mal .ga-mal-depth{fill:none;stroke:rgba(255,255,255,.55);stroke-width:2;stroke-dasharray:10 8}
.ga-mal .ga-mal-wave{fill:none;stroke:#8ecfec;stroke-width:2.6;stroke-linecap:round;stroke-dasharray:11 9;animation:ga-mal-flow 2.4s linear infinite}
@media (prefers-reduced-motion:reduce){.ga-mal *{animation-play-state:paused!important}}
</style>
<svg viewBox="0 0 800 500" xmlns="http://www.w3.org/2000/svg">
<defs>
<linearGradient id="gaMalSea" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#c9ecf8"/><stop offset=".55" stop-color="#7cc0e2"/><stop offset="1" stop-color="#3f8fc4"/>
</linearGradient>
<linearGradient id="gaMalLand" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#d8e6b2"/><stop offset="1" stop-color="#8fb96e"/>
</linearGradient>
<linearGradient id="gaMalLand2" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#cfe0a4"/><stop offset="1" stop-color="#7aa85c"/>
</linearGradient>
<marker id="gaMalAhR" markerWidth="9" markerHeight="9" refX="6" refY="3" orient="auto"><path d="M0 0 L7 3 L0 6Z" fill="#d64541"/></marker>
<marker id="gaMalAhO" markerWidth="9" markerHeight="9" refX="6" refY="3" orient="auto"><path d="M0 0 L7 3 L0 6Z" fill="#e8a13a"/></marker>
<marker id="gaMalAhG" markerWidth="9" markerHeight="9" refX="6" refY="3" orient="auto"><path d="M0 0 L7 3 L0 6Z" fill="#159a7c"/></marker>
</defs>
<rect width="800" height="500" fill="url(#gaMalSea)"/>
<text x="34" y="42" class="ga-mal-t">马六甲海峡：咽喉要道</text>
<text x="34" y="66" class="ga-mal-sub">连接印度洋与太平洋（经南海）· 欧洲—东亚航线的最短通道</text>

<!-- 马来半岛（东北侧）与苏门答腊岛（西南侧），海峡夹于其间 -->
<path d="M800 0 H470 Q520 92 560 168 Q596 236 612 300 Q618 332 596 344 Q566 356 528 318 Q452 240 402 150 Q366 84 380 0Z" fill="url(#gaMalLand)" stroke="#5d8a4a" stroke-width="2.2"/>
<text x="612" y="150" class="ga-mal-lab" transform="rotate(52 612 150)">马来半岛</text>
<path d="M0 500 V392 Q120 372 238 398 Q386 430 478 500Z" fill="url(#gaMalLand2)" stroke="#5d8a4a" stroke-width="2.2"/>
<path d="M238 398 Q330 352 430 356 Q520 360 560 402 Q500 438 396 434 Q292 430 238 398Z" fill="url(#gaMalLand2)" stroke="#5d8a4a" stroke-width="2"/>
<text x="356" y="402" class="ga-mal-lab" transform="rotate(-4 356 402)">苏门答腊岛</text>
<text x="120" y="462" class="ga-mal-sm">印度尼西亚</text>

<text data-part="indian" x="96" y="210" class="ga-mal-sea">印度洋</text>
<text data-part="pacific" x="676" y="420" class="ga-mal-sea">南海</text>
<text data-part="pacific" x="676" y="446" class="ga-mal-sm">→ 太平洋</text>
<path class="ga-mal-wave" d="M60 252 q16-9 32 0 q16 9 32 0"/>
<path class="ga-mal-wave" d="M636 330 q16-9 32 0 q16 9 32 0"/>

<!-- 海峡本体高亮 -->
<path data-part="strait" d="M300 168 Q420 252 540 330 Q576 352 606 344" fill="none" stroke="#ffffff" stroke-width="26" stroke-linecap="round" opacity=".45"/>
<text data-part="strait" x="392" y="252" class="ga-mal-lab" fill="#0b4f78" transform="rotate(34 392 252)" font-size="18">马六甲海峡</text>

<path class="ga-mal-depth" d="M270 140 Q410 232 552 318"/>
<path class="ga-mal-depth" d="M330 196 Q452 278 574 352"/>
<!-- 汇聚航线 -->
<path data-part="west-route" class="ga-mal-route ga-mal-r1" d="M52 128 Q240 176 430 268 Q540 322 604 340 Q680 306 744 196" marker-end="url(#gaMalAhR)"/>
<path data-part="west-route" class="ga-mal-route ga-mal-r2" d="M44 300 Q220 318 420 326 Q540 330 604 340 Q676 330 748 268" marker-end="url(#gaMalAhO)"/>
<path data-part="pacific" class="ga-mal-route ga-mal-r3" d="M748 128 Q690 240 624 322 Q604 342 560 352 Q380 386 150 420" marker-end="url(#gaMalAhG)"/>
<text data-part="west-route" x="52" y="112" class="ga-mal-lab" fill="#b2322e">中东石油 · 欧洲货物 →</text>
<text x="44" y="284" class="ga-mal-sm" fill="#9a6414">非洲 · 南亚航线 →</text>
<text data-part="pacific" x="748" y="112" text-anchor="end" class="ga-mal-lab" fill="#0f7a60">← 中国 · 日本 · 韩国</text>

<!-- 新加坡枢纽 -->
<circle cx="606" cy="340" r="15" class="ga-mal-hub"/>
<circle data-part="singapore" cx="606" cy="340" r="8" fill="#d64541" stroke="#ffffff" stroke-width="3"/>
<rect data-part="singapore" x="622" y="306" width="142" height="52" rx="10" fill="#ffffff" opacity=".94"/>
<text data-part="singapore" x="693" y="330" text-anchor="middle" class="ga-mal-lab">新加坡</text>
<text data-part="singapore" x="693" y="350" text-anchor="middle" class="ga-mal-sm">海峡东南端 · 世界大港</text>

<!-- 船只 -->
<g><circle class="ga-mal-wake" cx="150" cy="176" r="7"/><circle class="ga-mal-wake" cx="300" cy="232" r="7" style="animation-delay:.9s"/><circle class="ga-mal-wake" cx="470" cy="300" r="7" style="animation-delay:1.7s"/></g>
<g class="ga-mal-ship1"><g transform="translate(70 138)">
<path d="M-20 6 L20 6 L13 16 L-13 16Z" fill="#37474f"/><rect x="-12" y="-6" width="22" height="11" rx="2" fill="#d64541"/><rect x="12" y="-12" width="7" height="17" fill="#eceff1"/>
</g></g>
<g class="ga-mal-ship2"><g transform="translate(724 146)">
<path d="M-20 6 L20 6 L13 16 L-13 16Z" fill="#37474f"/><rect x="-12" y="-6" width="22" height="11" rx="2" fill="#159a7c"/><rect x="12" y="-12" width="7" height="17" fill="#eceff1"/>
</g></g>

<rect x="34" y="448" width="430" height="36" rx="10" fill="#0b4f78" opacity=".88"/>
<text x="52" y="471" font-size="14" font-weight="700" fill="#ffffff">“海上生命线”：东亚进口石油多经此运输</text>
</svg>
</div>
"""


ANIMS_A = {
    "asia_profile": {
        "title": "亚洲地势与放射状水系",
        "dur": 10,
        "readouts": [["剖面海拔（示意）", "米", 0], ["距东海（示意）", "千米", 0]],
        "steps": [
            {"part": "west", "at": 0.0, "label": "西部：伊朗高原", "vals": [1500, 5200],
             "desc": "沿 30°N 自西向东走：起点是伊朗高原，海拔约一千多米。红点将带你横穿亚洲。"},
            {"part": "indus", "at": 0.2, "label": "印度河平原", "vals": [200, 3800],
             "desc": "地势骤降到印度河平原，海拔只有几百米——中部高、四周低，先低后高。"},
            {"part": "highland", "at": 0.42, "label": "青藏高原隆起", "vals": [4500, 2600],
             "desc": "青藏高原平均海拔 4 000 米以上，是“世界屋脊”，与帕米尔高原同为亚洲地势最高处。"},
            {"part": "rivers", "at": 0.56, "label": "河流放射状外流", "vals": [4000, 2100],
             "desc": "长河多发源于中部山地高原：向北入北冰洋、向东入太平洋、向南入印度洋，呈放射状。"},
            {"part": "basin", "at": 0.7, "label": "四川盆地", "vals": [500, 1500],
             "desc": "越过高原陡降入四川盆地，海拔回落到几百米，地势起伏之大一目了然。"},
            {"part": "plain", "at": 0.88, "label": "平原直抵东海", "vals": [50, 0],
             "desc": "长江中下游平原海拔几十米，一路向东汇入东海——记住“高原—盆地—平原—海洋”。"},
        ],
        "html": _ASIA_HTML,
        "caption": "上图为水系示意：亚洲中部高、四周低，长河多发源于中部山地高原，呈放射状流向北冰洋、太平洋与印度洋；下图沿 30°N 自西向东剖开，青藏高原隆起最高，向东经四川盆地降至长江中下游平原与东海。轮廓与高程均为示意，非等比例。",
        "think": "如果亚洲地势改成四周高、中部低，河流流向和内流区范围会怎样变化？",
        "remember": "中部高、四周低 → 河流放射状；30°N 剖面记住“高原—盆地—平原—海洋”的起伏顺序。",
    },
    "monsoon": {
        "title": "亚洲季风：冬夏风向相反",
        "dur": 12,
        "readouts": [["海陆温差（陆−海，示意）", "℃", 0], ["陆地月降水（示意）", "毫米", 0]],
        "steps": [
            {"part": "winter", "at": 0.02, "label": "冬季风：陆→海", "vals": [-20, 10],
             "desc": "冬季陆地降温快，形成亚洲高压；风从陆地吹向海洋，东亚西北风、南亚东北风，寒冷干燥。"},
            {"part": "land", "at": 0.44, "label": "海陆热力反转", "vals": [0, 60],
             "desc": "成因在海陆热力性质差异：陆地升温、降温都比海洋快，冬夏气压中心随之反转。"},
            {"part": "summer", "at": 0.62, "label": "夏季风：海→陆", "vals": [15, 170],
             "desc": "夏季陆地升温快，形成亚洲低压；风从海洋吹向陆地，东亚东南风，温暖湿润、降水集中。"},
            {"part": "sw", "at": 0.85, "label": "南亚西南季风最强", "vals": [15, 220],
             "desc": "南亚夏季吹西南风，来自印度洋，水汽最充沛，是世界上最强盛的季风，带来丰沛雨季降水。"},
        ],
        "html": _MONSOON_HTML,
        "caption": "亚洲东部和南部季风最显著。冬季陆地降温快、形成亚洲高压，风从陆地吹向海洋，寒冷干燥（东亚西北风、南亚东北风）；夏季陆地升温快、形成亚洲低压，风从海洋吹向陆地，温暖湿润（东亚东南风、南亚西南风，南亚西南季风最强盛）。动画自动在冬、夏之间切换。",
        "think": "同样是夏季风，为什么南亚吹西南风、东亚吹东南风？提示：看风分别从哪片海洋吹来。",
        "remember": "海陆热力差异定方向：冬陆→海干冷，夏海→陆湿热；南亚西南、东亚东南。",
    },
    "japan_subduction": {
        "title": "日本群岛与板块俯冲",
        "dur": 8,
        "readouts": [["俯冲板片深度（示意）", "千米", 0], ["岩浆温度（示意）", "℃", 0]],
        "steps": [
            {"part": "pacific", "at": 0.0, "label": "太平洋板块西移", "vals": [0, 0],
             "desc": "太平洋板块向西移动，逼近欧亚板块东缘——日本正位于两大板块的消亡边界上。"},
            {"part": "trench", "at": 0.28, "label": "弯折成日本海沟", "vals": [50, 600],
             "desc": "板块在此弯折下潜，海底陷落形成深邃的日本海沟，板片开始向深部俯冲。"},
            {"part": "magma", "at": 0.52, "label": "脱水生岩浆", "vals": [150, 1200],
             "desc": "俯冲板片脱水，促使上方地幔熔融形成岩浆，汇入岩浆房并沿通道上升。"},
            {"part": "volcano", "at": 0.76, "label": "岛弧火山喷发", "vals": [220, 1200],
             "desc": "岩浆喷出地表，堆积成弧形排列的岛弧火山，如富士山——海沟、岛弧、火山依次排开。"},
            {"part": "quake", "at": 0.92, "label": "震源沿俯冲带", "vals": [300, 1200],
             "desc": "板块挤压摩擦使震源沿俯冲带分布、越向内陆越深，故日本地震频繁、多火山。"},
        ],
        "html": _JAPAN_HTML,
        "caption": "日本位于欧亚板块东缘与太平洋板块的消亡边界（教材简化口径；日本南部还受菲律宾海板块影响）。太平洋板块向西俯冲，在弯折处形成日本海沟，板片下潜脱水促使岩浆上升，喷发形成弧形排列的岛弧火山，震源沿俯冲带分布，故日本多火山、地震频繁。",
        "think": "从海沟到岛弧再到火山，排列顺序与俯冲方向有什么关系？若俯冲方向反过来，顺序会怎样？",
        "remember": "俯冲三件套：海沟—岛弧—火山地震带；日本在消亡边界上。",
    },
    "malacca": {
        "title": "马六甲海峡：咽喉要道",
        "dur": 11,
        "readouts": [["航程进度", "%", 0], ["距新加坡（示意）", "千米", 0]],
        "steps": [
            {"part": "indian", "at": 0.0, "label": "自印度洋驶入", "vals": [0, 850],
             "desc": "中东石油、欧洲货物自印度洋而来，要去东亚，最短通道就是穿过马六甲海峡。"},
            {"part": "west-route", "at": 0.22, "label": "航线在此汇聚", "vals": [30, 560],
             "desc": "来自欧洲、非洲、南亚的航线在海峡西北口汇聚，船流密度居世界前列。"},
            {"part": "strait", "at": 0.45, "label": "穿行狭窄航道", "vals": [55, 300],
             "desc": "海峡夹在马来半岛与苏门答腊岛之间，航道狭窄，是名副其实的咽喉要道。"},
            {"part": "singapore", "at": 0.68, "label": "新加坡守东南端", "vals": [78, 0],
             "desc": "海峡东南端的新加坡扼守出口，凭借这一位置成为世界著名大港与转口贸易中心。"},
            {"part": "pacific", "at": 0.9, "label": "出南海达太平洋", "vals": [100, 600],
             "desc": "驶出海峡进入南海、通向太平洋，抵达中国、日本、韩国——东亚“海上生命线”全程贯通。"},
        ],
        "html": _MALACCA_HTML,
        "caption": "马六甲海峡位于马来半岛与苏门答腊岛之间，东南端是新加坡，连接印度洋与太平洋（经南海），是欧洲、非洲、南亚与东亚之间航线的最短通道。东亚进口的中东石油多经此运输，故被称为东亚的“海上生命线”。图中航线为示意走向。",
        "think": "若马六甲海峡临时关闭，中东石油运往东亚要绕行哪里？航程和成本会怎样变化？",
        "remember": "两洋一峡：印度洋—马六甲海峡—南海—太平洋；记住新加坡守在东南端。",
    },
}
