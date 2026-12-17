# -*- coding: utf-8 -*-
"""地理七年级下册 · 动画模块 A（内联 SVG + CSS 动画）。

ANIMS_A: dict[str, dict]，每项含 title / html / caption / think / remember。
html 为自包含片段：<div class="ga-wrap ..."><style>…</style><svg …></svg></div>
- viewBox 统一 800×500，类名与 @keyframes 均以 ga- 为前缀并按模块再分段，
  多个模块同页共存不串样式；渐变 id 同样按模块唯一命名。
- 播放方式：纯 CSS infinite 循环，无 JS。底图为同目录 assets/ 下的
  真实地形图 base_a_<module>.jpg（Terrarium 高程 DEM 山体阴影 +
  Natural Earth 海岸线/国界/河流，tools/make_bases_a.py 生成，
  无烘焙文字），页面与 assets/ 同级故以相对路径引用。
- 标注覆盖层按等距圆柱线性投影定位，与底图同一 extent/地图矩形，
  公式写在各模块 SVG 注释里；箭头/航线/剖面几何为教学示意走向，
  简化之处在 caption 中注明。
- 无障碍：prefers-reduced-motion 时暂停全部动画；svg 带 role/aria-label。
"""

__all__ = ["ANIMS_A"]


# ---------------------------------------------------------------- asia_profile
_ASIA_HTML = r"""
<div class="ga-wrap ga-asia" role="img" aria-label="亚洲真实地形图上标注放射状水系：中部青藏高原高、四周低，河流流向四周海洋；下方为北纬30度真实高程剖面">
<style>
.ga-asia{font-family:"Noto Sans SC","PingFang SC","Microsoft YaHei",sans-serif}
.ga-asia svg{display:block;width:100%;height:auto;border-radius:14px}
.ga-asia .ga-asia-t{font-size:25px;font-weight:800;fill:#173a3a;letter-spacing:1px}
.ga-asia .ga-asia-sub{font-size:13.5px;fill:#4d6b6b}
.ga-asia .ga-asia-lab{font-size:14px;font-weight:700;fill:#173a3a;paint-order:stroke;stroke:rgba(255,255,255,.88);stroke-width:3.5px;stroke-linejoin:round}
.ga-asia .ga-asia-sm{font-size:12px;fill:#26474b;paint-order:stroke;stroke:rgba(255,255,255,.88);stroke-width:3.5px;stroke-linejoin:round}
.ga-asia .ga-asia-sea{font-size:15px;font-weight:700;fill:#0f5e8c;letter-spacing:3px;paint-order:stroke;stroke:rgba(255,255,255,.85);stroke-width:3.5px;stroke-linejoin:round}
.ga-asia .ga-asia-river{fill:none;stroke:#0b6fb8;stroke-width:3.6;stroke-linecap:round;stroke-dasharray:9 7;animation:ga-asia-flow 1.65s linear infinite}
.ga-asia .ga-asia-river2{fill:none;stroke:#2f9bd8;stroke-width:2.8;stroke-linecap:round;stroke-dasharray:7 6;animation:ga-asia-flow 2.1s linear infinite}
@keyframes ga-asia-flow{to{stroke-dashoffset:-32}}
.ga-asia .ga-asia-ring{fill:none;stroke:#e8a13a;stroke-width:2.5;transform-origin:340px 198px;animation:ga-asia-ring 4.8s ease-out infinite}
.ga-asia .ga-asia-ring2{animation-delay:1.6s}
@keyframes ga-asia-ring{0%{transform:scale(.45);opacity:.9}100%{transform:scale(1.55);opacity:0}}
.ga-asia .ga-asia-cloud{animation:ga-asia-drift 13.5s ease-in-out infinite alternate}
@keyframes ga-asia-drift{from{transform:translateX(-10px)}to{transform:translateX(14px)}}
.ga-asia .ga-asia-dot{animation:ga-asia-trek 15s ease-in-out infinite}
@keyframes ga-asia-trek{0%,100%{transform:translate(0,0)}20%{transform:translate(170px,25px)}42%{transform:translate(286px,-43px)}56%{transform:translate(357px,-37px)}70%{transform:translate(464px,22px)}88%{transform:translate(563px,25px)}92%{transform:translate(620px,27px)}}
.ga-asia .ga-asia-vapor{fill:#bfe6f7;animation:ga-asia-vapor 5.4s ease-out infinite}
@keyframes ga-asia-vapor{0%{transform:translateY(10px);opacity:0}35%{opacity:.95}100%{transform:translateY(-30px);opacity:0}}
.ga-asia .ga-asia-spark{fill:#ffffff;transform-origin:center;transform-box:fill-box;animation:ga-asia-spark 3.3s ease-in-out infinite}
@keyframes ga-asia-spark{0%,100%{transform:scale(.5);opacity:.35}50%{transform:scale(1.25);opacity:1}}
.ga-asia .ga-asia-wave{fill:none;stroke:#5aa7d4;stroke-width:2.4;stroke-linecap:round;stroke-dasharray:10 8;animation:ga-asia-flow 3.3s linear infinite}
.ga-asia .ga-asia-leader{stroke:#7a8b8d;stroke-width:1.4;stroke-dasharray:4 4;fill:none}
@media (prefers-reduced-motion:reduce){.ga-asia *{animation-play-state:paused!important}}
</style>
<svg viewBox="0 0 800 500" xmlns="http://www.w3.org/2000/svg">
<!-- 真实地形底图 base_a_asia_profile.jpg（Terrarium DEM + Natural Earth，
     tools/make_bases_a.py 生成，无烘焙文字）。
     地图范围 lon 40..150, lat 7..70，地图矩形 x158 y0 w484 h352，
     等距圆柱线性投影：x=158+(lon-40)/110*484，y=(70-lat)/63*352。
     下方 y352..500 为 30N 剖面区，剖面折线为 DEM 真实高程采样。 -->
<defs>
<linearGradient id="gaAsiaProf" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#e9b96e"/><stop offset=".55" stop-color="#c98d4b"/><stop offset="1" stop-color="#8a5a2b"/>
</linearGradient>
<linearGradient id="gaAsiaSea" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#a8dcf2"/><stop offset="1" stop-color="#4d9fd0"/>
</linearGradient>
<marker id="gaAsiaAh" markerWidth="5.5" markerHeight="5.5" refX="4" refY="2.5" orient="auto"><path d="M0 0 L5 2.5 L0 5Z" fill="#0b6fb8"/></marker>
</defs>
<image href="assets/base_a_asia_profile.jpg" width="800" height="500" preserveAspectRatio="none"/>
<rect x="158" y="0" width="484" height="352" fill="none" stroke="#5d7a7d" stroke-width="1.6"/>

<!-- 两侧海洋/方向标注（引线指向地图内真实位置） -->
<text x="79" y="122" text-anchor="middle" class="ga-asia-sm">← 欧洲方向</text>
<text x="79" y="320" text-anchor="middle" class="ga-asia-sea">印度洋</text>
<path class="ga-asia-leader" d="M112 314 L196 320"/>
<text x="721" y="54" text-anchor="middle" class="ga-asia-sea">北冰洋</text>
<path class="ga-asia-leader" d="M682 48 L630 20"/>
<text x="721" y="198" text-anchor="middle" class="ga-asia-sea">太平洋</text>
<path class="ga-asia-leader" d="M676 192 L646 192"/>
<path class="ga-asia-wave" d="M688 228 q14-8 28 0 q14 8 28 0"/>
<path class="ga-asia-wave" d="M44 282 q14-8 28 0 q14 8 28 0"/>
<g class="ga-asia-cloud" fill="#ffffff" opacity=".92">
<ellipse cx="706" cy="118" rx="32" ry="12"/><ellipse cx="730" cy="110" rx="22" ry="11"/>
<ellipse cx="76" cy="212" rx="28" ry="11"/><ellipse cx="98" cy="205" rx="19" ry="9"/>
</g>
<g><circle class="ga-asia-vapor" cx="712" cy="262" r="5"/><circle class="ga-asia-vapor" cx="736" cy="274" r="4" style="animation-delay:1.2s"/><circle class="ga-asia-vapor" cx="62" cy="296" r="4.6" style="animation-delay:.6s"/></g>

<!-- 中部高原高亮（真实地形之上） -->
<polygon data-part="highland" points="272,190 300,164 348,156 396,168 416,196 400,226 352,240 302,232 274,214" fill="rgba(255,190,80,.20)" stroke="#a96f2e" stroke-width="2.4" stroke-linejoin="round" stroke-dasharray="7 5"/>
<polygon class="ga-asia-ring" points="272,190 300,164 348,156 396,168 416,196 400,226 352,240 302,232 274,214"/>
<polygon class="ga-asia-ring ga-asia-ring2" points="272,190 300,164 348,156 396,168 416,196 400,226 352,240 302,232 274,214"/>
<g><circle class="ga-asia-spark" cx="322" cy="188" r="3.4"/><circle class="ga-asia-spark" cx="362" cy="180" r="2.8" style="animation-delay:.7s"/><circle class="ga-asia-spark" cx="398" cy="192" r="3" style="animation-delay:1.4s"/></g>
<rect data-part="highland" x="8" y="166" width="142" height="54" rx="10" fill="#ffffff" opacity=".9"/>
<text data-part="highland" x="79" y="190" text-anchor="middle" class="ga-asia-lab">青藏高原</text>
<text data-part="highland" x="79" y="210" text-anchor="middle" class="ga-asia-sm">帕米尔 · “世界屋脊”</text>
<path class="ga-asia-leader" d="M150 193 L264 197"/>

<!-- 放射状河流：沿真实河道走向的流向箭头（坐标按投影公式） -->
<path class="ga-asia-river2" data-part="rivers" d="M360 117 Q330 88 303 50 Q292 32 286 20" marker-end="url(#gaAsiaAh)"/>
<path class="ga-asia-river2" data-part="rivers" d="M400 103 Q392 78 378 56 Q360 28 347 9" marker-end="url(#gaAsiaAh)"/>
<text data-part="rivers" x="478" y="36" text-anchor="middle" class="ga-asia-sm">鄂毕河 · 叶尼塞河 → 北冰洋</text>
<path class="ga-asia-leader" d="M402 42 L384 52"/>
<path class="ga-asia-river" data-part="rivers" d="M404 196 Q439 189 473 163 Q488 182 482 197 Q495 188 506 180" marker-end="url(#gaAsiaAh)"/>
<path class="ga-asia-river" data-part="rivers" d="M385 204 Q415 222 442 230 Q465 224 485 220 Q502 218 517 217" marker-end="url(#gaAsiaAh)"/>
<text data-part="rivers" x="516" y="160" class="ga-asia-sm">黄河</text>
<text data-part="rivers" x="528" y="238" class="ga-asia-sm">长江</text>
<path class="ga-asia-river" data-part="rivers" d="M396 204 Q420 245 433 291 Q440 315 444 336" marker-end="url(#gaAsiaAh)"/>
<text data-part="rivers" x="462" y="302" class="ga-asia-sm">湄公河</text>
<path class="ga-asia-river" data-part="rivers" d="M330 219 Q345 235 356 248 Q368 260 376 268" marker-end="url(#gaAsiaAh)"/>
<path class="ga-asia-river2" data-part="rivers" d="M338 212 Q312 222 290 229 Q284 245 281 258" marker-end="url(#gaAsiaAh)"/>
<text data-part="rivers" x="302" y="290" text-anchor="middle" class="ga-asia-sm">恒河 · 印度河</text>
<rect x="18" y="14" width="330" height="62" rx="12" fill="#ffffff" opacity=".9"/>
<text x="34" y="42" class="ga-asia-t">亚洲：中部高，四周低</text>
<text x="34" y="64" class="ga-asia-sub">上 · 真实地形图上看放射状水系　下 · 30°N 剖面</text>

<!-- 30N 剖面：DEM 沿 30N 真实高程采样（29.5..30.5N 平均并平滑，
     x=34+(lon-42)/82*732，y=470-elev/6500*84，纵轴夸大） -->
<line x1="34" y1="360" x2="766" y2="360" stroke="#cbb98d" stroke-width="1.6" stroke-dasharray="6 6"/>
<text x="34" y="382" class="ga-asia-lab">30°N 地势剖面：西 → 东</text>
<text x="766" y="382" text-anchor="end" class="ga-asia-sm">DEM 真实高程采样 · 纵轴夸大</text>
<rect x="738" y="440" width="28" height="30" fill="url(#gaAsiaSea)" opacity=".85"/>
<text data-part="plain" x="752" y="459" text-anchor="middle" font-size="11.5" font-weight="700" fill="#ffffff">东海</text>
<path d="M34.0 463.7 L42.9 464.7 L51.9 465.0 L60.8 466.4 L69.7 467.6 L78.6 468.5 L87.6 469.8 L96.5 470.0 L105.4 469.5 L114.3 461.0 L123.3 443.7 L132.2 444.9 L141.1 444.8 L150.0 445.2 L159.0 442.4 L167.9 441.2 L176.8 459.1 L185.8 464.4 L194.7 452.4 L203.6 459.2 L212.5 463.2 L221.5 460.0 L230.4 456.2 L239.3 457.5 L248.2 454.6 L257.2 446.7 L266.1 455.5 L275.0 455.2 L284.0 458.3 L292.9 468.4 L301.8 468.3 L310.7 468.0 L319.7 467.7 L328.6 467.3 L337.5 467.0 L346.4 466.5 L355.4 463.1 L364.3 451.2 L373.2 435.6 L382.1 418.6 L391.1 414.9 L400.0 406.6 L408.9 404.7 L417.9 400.3 L426.8 401.4 L435.7 402.0 L444.6 403.1 L453.6 404.6 L462.5 403.1 L471.4 409.6 L480.3 406.8 L489.3 406.1 L498.2 412.1 L507.1 419.6 L516.0 412.9 L525.0 408.7 L533.9 413.1 L542.8 416.5 L551.8 412.5 L560.7 419.1 L569.6 423.5 L578.5 453.1 L587.5 464.0 L596.4 464.9 L605.3 465.8 L614.2 464.3 L623.2 459.6 L632.1 456.2 L641.0 456.3 L650.0 462.3 L658.9 469.4 L667.8 469.6 L676.7 469.1 L685.7 468.6 L694.6 468.5 L703.5 468.0 L712.4 465.0 L721.4 464.7 L730.3 467.9 L739.2 468.5 L748.1 469.8 L757.1 470.0 L766.0 470.0 L766 470 L34 470Z" fill="url(#gaAsiaProf)" stroke="#7c4f22" stroke-width="2"/>
<line x1="34" y1="470" x2="766" y2="470" stroke="#0f5e8c" stroke-width="1.6" stroke-dasharray="5 5"/>
<g class="ga-asia-dot"><circle cx="132" cy="436" r="7" fill="#d64541" stroke="#fff" stroke-width="2.5"/></g>
<text data-part="west" x="132" y="428" text-anchor="middle" class="ga-asia-sm">伊朗高原</text>
<text data-part="indus" x="302" y="452" text-anchor="middle" class="ga-asia-sm">印度河平原</text>
<text data-part="highland" x="440" y="392" text-anchor="middle" class="ga-asia-lab">青藏高原</text>
<text data-part="basin" x="596" y="448" text-anchor="middle" class="ga-asia-sm">四川盆地</text>
<text data-part="plain" x="688" y="448" text-anchor="middle" class="ga-asia-sm">长江中下游平原</text>
<text x="34" y="494" class="ga-asia-sm">西 → 东 · 海平面为基准</text>
<text x="766" y="494" text-anchor="end" class="ga-asia-sm">地势起伏大 · 长河多发源于中部山地高原</text>
</svg>
</div>
"""


# --------------------------------------------------------------------- monsoon
_MONSOON_HTML = r"""
<div class="ga-wrap ga-mon" role="img" aria-label="亚洲真实地形图上标注季风：冬季风从陆地吹向海洋寒冷干燥，夏季风从海洋吹向陆地温暖湿润">
<style>
.ga-mon{font-family:"Noto Sans SC","PingFang SC","Microsoft YaHei",sans-serif}
.ga-mon svg{display:block;width:100%;height:auto;border-radius:14px}
.ga-mon .ga-mon-t{font-size:25px;font-weight:800;fill:#173a3a;letter-spacing:1px}
.ga-mon .ga-mon-sub{font-size:13.5px;fill:#4d6b6b}
.ga-mon .ga-mon-lab{font-size:15px;font-weight:700;fill:#173a3a;paint-order:stroke;stroke:rgba(255,255,255,.88);stroke-width:3.5px;stroke-linejoin:round}
.ga-mon .ga-mon-sm{font-size:12.5px;fill:#26474b;paint-order:stroke;stroke:rgba(255,255,255,.88);stroke-width:3.5px;stroke-linejoin:round}
.ga-mon .ga-mon-sea{font-size:15px;font-weight:700;fill:#ffffff;letter-spacing:4px;paint-order:stroke;stroke:rgba(10,60,100,.55);stroke-width:3.5px;stroke-linejoin:round}
.ga-mon .ga-mon-seasm{font-size:12.5px;font-weight:700;fill:#ffffff;paint-order:stroke;stroke:rgba(10,60,100,.55);stroke-width:3.5px;stroke-linejoin:round}
.ga-mon .ga-mon-winter{animation:ga-mon-win 18s ease-in-out infinite}
.ga-mon .ga-mon-summer{animation:ga-mon-sum 18s ease-in-out infinite}
@keyframes ga-mon-win{0%,42%{opacity:1}52%,92%{opacity:0}100%{opacity:1}}
@keyframes ga-mon-sum{0%,42%{opacity:0}52%,92%{opacity:1}100%{opacity:0}}
.ga-mon .ga-mon-cold{fill:none;stroke:#1d5fd6;stroke-width:5;stroke-linecap:round;stroke-dasharray:11 8;animation:ga-mon-flow 1.5s linear infinite}
.ga-mon .ga-mon-warm{fill:none;stroke:#e0532f;stroke-width:5;stroke-linecap:round;stroke-dasharray:11 8;animation:ga-mon-flow 1.5s linear infinite}
.ga-mon .ga-mon-wet{fill:none;stroke:#0d8a68;stroke-width:5;stroke-linecap:round;stroke-dasharray:11 8;animation:ga-mon-flow 1.5s linear infinite}
@keyframes ga-mon-flow{to{stroke-dashoffset:-38}}
.ga-mon .ga-mon-rain{stroke:#2b8fd6;stroke-width:3;stroke-linecap:round;animation:ga-mon-rain 1.65s linear infinite}
@keyframes ga-mon-rain{0%{transform:translateY(-6px);opacity:0}35%{opacity:1}100%{transform:translateY(16px);opacity:0}}
.ga-mon .ga-mon-snow{fill:#ffffff;animation:ga-mon-snow 5.1s linear infinite}
@keyframes ga-mon-snow{0%{transform:translateY(-8px);opacity:0}30%{opacity:1}100%{transform:translateY(26px);opacity:0}}
.ga-mon .ga-mon-pulse{transform-origin:center;transform-box:fill-box;animation:ga-mon-pulse 3.9s ease-in-out infinite}
@keyframes ga-mon-pulse{0%,100%{transform:scale(1)}50%{transform:scale(1.14)}}
.ga-mon .ga-mon-mote{animation:ga-mon-mote 4.2s ease-in-out infinite}
@keyframes ga-mon-mote{0%{transform:translate(0,0);opacity:0}30%{opacity:.95}100%{transform:translate(46px,30px);opacity:0}}
.ga-mon .ga-mon-hand{animation:ga-mon-hand 18s ease-in-out infinite}
@keyframes ga-mon-hand{0%,42%{transform:translateX(0)}52%,92%{transform:translateX(300px)}100%{transform:translateX(0)}}
@media (prefers-reduced-motion:reduce){.ga-mon *{animation-play-state:paused!important}}
</style>
<svg viewBox="0 0 800 500" xmlns="http://www.w3.org/2000/svg">
<!-- 真实地形底图 base_a_monsoon.jpg（Terrarium DEM + Natural Earth，
     tools/make_bases_a.py 生成，无烘焙文字）。
     地图范围 lon 58..150, lat -6..54，全幅 800x500，
     等距圆柱线性投影：x=(lon-58)/92*800，y=(54-lat)/60*500。 -->
<defs>
<marker id="gaMonAhB" markerWidth="6" markerHeight="6" refX="4.5" refY="3" orient="auto"><path d="M0 0 L6 3 L0 6Z" fill="#1d5fd6"/></marker>
<marker id="gaMonAhR" markerWidth="6" markerHeight="6" refX="4.5" refY="3" orient="auto"><path d="M0 0 L6 3 L0 6Z" fill="#e0532f"/></marker>
<marker id="gaMonAhG" markerWidth="6" markerHeight="6" refX="4.5" refY="3" orient="auto"><path d="M0 0 L6 3 L0 6Z" fill="#0d8a68"/></marker>
</defs>
<image href="assets/base_a_monsoon.jpg" width="800" height="500" preserveAspectRatio="none"/>
<rect x="18" y="14" width="392" height="62" rx="12" fill="#ffffff" opacity=".9"/>
<text x="34" y="42" class="ga-mon-t">亚洲季风：冬夏风向相反</text>
<text x="34" y="64" class="ga-mon-sub">成因：海陆热力性质差异（陆地快、海洋慢）</text>

<text data-part="land" x="496" y="36" text-anchor="middle" class="ga-mon-lab">亚洲大陆</text>
<text data-part="land" x="174" y="284" text-anchor="middle" class="ga-mon-sm">印度半岛</text>
<text data-part="land" x="548" y="118" text-anchor="middle" class="ga-mon-sm">东亚</text>
<text x="104" y="442" text-anchor="middle" class="ga-mon-sea">印度洋</text>
<text x="724" y="252" text-anchor="middle" class="ga-mon-sea">太平洋</text>
<text x="487" y="342" text-anchor="middle" class="ga-mon-seasm">南海</text>

<!-- 冬季：气压中心在蒙古高原一带（100E,42N -> 365,100） -->
<g class="ga-mon-winter" data-part="winter">
<circle cx="365" cy="112" r="38" fill="#dceeff" fill-opacity=".92" stroke="#1d5fd6" stroke-width="2.5"/>
<g class="ga-mon-pulse"><text x="365" y="108" text-anchor="middle" font-size="28" font-weight="800" fill="#1d5fd6">高</text></g>
<text x="365" y="132" text-anchor="middle" class="ga-mon-sm">亚洲高压</text>
<text x="365" y="170" text-anchor="middle" class="ga-mon-sm">陆地冷 · 气压高</text>
<path class="ga-mon-cold" d="M435 108 Q540 140 643 200" marker-end="url(#gaMonAhB)"/>
<path class="ga-mon-cold" d="M400 158 Q490 205 574 250" marker-end="url(#gaMonAhB)"/>
<path class="ga-mon-cold" d="M278 225 Q200 285 122 333" marker-end="url(#gaMonAhB)"/>
<text x="562" y="126" class="ga-mon-lab" style="fill:#1d5fd6">西北风</text>
<text x="196" y="262" class="ga-mon-lab" style="fill:#1d5fd6">东北风</text>
<g><circle class="ga-mon-snow" cx="520" cy="82" r="4"/><circle class="ga-mon-snow" cx="556" cy="100" r="3.4" style="animation-delay:.8s"/><circle class="ga-mon-snow" cx="486" cy="104" r="3" style="animation-delay:1.6s"/></g>
<g fill="#ffffff"><circle class="ga-mon-mote" cx="470" cy="126" r="4"/><circle class="ga-mon-mote" cx="500" cy="196" r="3.4" style="animation-delay:.9s"/><circle class="ga-mon-mote" cx="228" cy="262" r="3.6" style="animation-delay:1.7s"/></g>
<rect x="34" y="92" width="150" height="64" rx="12" fill="#1d5fd6"/>
<text x="109" y="120" text-anchor="middle" font-size="21" font-weight="800" fill="#fff">❄ 冬季风</text>
<text x="109" y="144" text-anchor="middle" font-size="13" fill="#dceeff">陆 → 海 · 寒冷干燥</text>
</g>

<!-- 夏季 -->
<g class="ga-mon-summer" data-part="summer">
<circle cx="365" cy="112" r="38" fill="#ffe3d9" fill-opacity=".92" stroke="#e0532f" stroke-width="2.5"/>
<g class="ga-mon-pulse"><text x="365" y="108" text-anchor="middle" font-size="28" font-weight="800" fill="#c7431f">低</text></g>
<text x="365" y="132" text-anchor="middle" class="ga-mon-sm">亚洲低压</text>
<text x="365" y="170" text-anchor="middle" class="ga-mon-sm">陆地热 · 气压低</text>
<path class="ga-mon-warm" d="M696 283 Q610 220 513 167" marker-end="url(#gaMonAhR)"/>
<path class="ga-mon-warm" d="M626 325 Q550 275 470 225" marker-end="url(#gaMonAhR)"/>
<path class="ga-mon-wet" data-part="sw" d="M70 417 Q115 365 157 325 Q205 275 261 233" marker-end="url(#gaMonAhG)"/>
<text x="612" y="208" class="ga-mon-lab" style="fill:#c7431f">东南风</text>
<text data-part="sw" x="128" y="378" class="ga-mon-lab" style="fill:#0a6e53">西南风（最强盛）</text>
<g fill="#ffffff" opacity=".95"><ellipse cx="545" cy="152" rx="40" ry="16"/><ellipse cx="574" cy="143" rx="26" ry="14"/></g>
<g><line class="ga-mon-rain" x1="522" y1="176" x2="516" y2="192"/><line class="ga-mon-rain" x1="548" y1="176" x2="542" y2="192" style="animation-delay:.35s"/><line class="ga-mon-rain" x1="574" y1="176" x2="568" y2="192" style="animation-delay:.7s"/></g>
<g fill="#ffffff" opacity=".95"><ellipse cx="252" cy="252" rx="34" ry="14"/><ellipse cx="278" cy="244" rx="22" ry="12"/></g>
<g><line class="ga-mon-rain" x1="236" y1="274" x2="230" y2="290"/><line class="ga-mon-rain" x1="260" y1="274" x2="254" y2="290" style="animation-delay:.4s"/></g>
<g fill="#bfe6f7"><circle class="ga-mon-mote" cx="620" cy="262" r="4.2"/><circle class="ga-mon-mote" cx="545" cy="292" r="3.6" style="animation-delay:.8s"/><circle class="ga-mon-mote" cx="110" cy="372" r="4" style="animation-delay:1.6s"/></g>
<rect x="34" y="92" width="150" height="64" rx="12" fill="#e0532f"/>
<text x="109" y="120" text-anchor="middle" font-size="21" font-weight="800" fill="#fff">☀ 夏季风</text>
<text x="109" y="144" text-anchor="middle" font-size="13" fill="#ffe9e2">海 → 陆 · 温暖湿润</text>
</g>

<!-- 底部季节切换条 -->
<rect x="196" y="462" width="408" height="22" rx="11" fill="#ffffff" opacity=".9"/>
<rect x="204" y="467" width="92" height="12" rx="6" fill="#1d5fd6"/>
<rect x="504" y="467" width="92" height="12" rx="6" fill="#e0532f"/>
<g class="ga-mon-hand"><circle cx="250" cy="473" r="13" fill="#173a3a" stroke="#fff" stroke-width="3"/></g>
<text x="250" y="497" text-anchor="middle" class="ga-mon-sm">冬</text>
<text x="550" y="497" text-anchor="middle" class="ga-mon-sm">夏</text>
<text x="400" y="497" text-anchor="middle" class="ga-mon-sm">东亚季风与南亚季风 · 自动切换中</text>
</svg>
</div>
"""


# ------------------------------------------------------------- japan_subduction
_JAPAN_HTML = r"""
<div class="ga-wrap ga-jp" role="img" aria-label="上图为日本群岛真实地形与日本海沟、岛弧火山位置；下图剖面示意太平洋板块向西俯冲到欧亚板块之下">
<style>
.ga-jp{font-family:"Noto Sans SC","PingFang SC","Microsoft YaHei",sans-serif}
.ga-jp svg{display:block;width:100%;height:auto;border-radius:14px}
.ga-jp .ga-jp-t{font-size:25px;font-weight:800;fill:#173a3a;letter-spacing:1px}
.ga-jp .ga-jp-sub{font-size:13.5px;fill:#4d6b6b}
.ga-jp .ga-jp-lab{font-size:14.5px;font-weight:700;fill:#173a3a;paint-order:stroke;stroke:rgba(255,255,255,.88);stroke-width:3.5px;stroke-linejoin:round}
.ga-jp .ga-jp-sm{font-size:12.5px;fill:#26474b;paint-order:stroke;stroke:rgba(255,255,255,.88);stroke-width:3.5px;stroke-linejoin:round}
.ga-jp .ga-jp-sea{font-size:14px;font-weight:700;fill:#ffffff;letter-spacing:3px;paint-order:stroke;stroke:rgba(10,60,100,.55);stroke-width:3.5px;stroke-linejoin:round}
.ga-jp .ga-jp-white{font-size:13px;font-weight:700;fill:#ffffff;paint-order:stroke;stroke:rgba(40,20,10,.45);stroke-width:3px;stroke-linejoin:round}
.ga-jp .ga-jp-arrow{fill:none;stroke:#ffffff;stroke-width:4.5;stroke-linecap:round;stroke-dasharray:11 8;animation:ga-jp-flow 1.5s linear infinite}
.ga-jp .ga-jp-arrow-d{fill:none;stroke:#173a3a;stroke-width:4;stroke-linecap:round;stroke-dasharray:10 8;animation:ga-jp-flow 1.8s linear infinite}
.ga-jp .ga-jp-arrow-r{fill:none;stroke:#c0392b;stroke-width:5;stroke-linecap:round;stroke-dasharray:11 8;animation:ga-jp-flow 1.5s linear infinite}
@keyframes ga-jp-flow{to{stroke-dashoffset:-38}}
.ga-jp .ga-jp-magma{fill:#ffb03a;animation:ga-jp-rise 3.9s ease-in infinite}
@keyframes ga-jp-rise{0%{transform:translateY(18px);opacity:0}30%{opacity:1}100%{transform:translateY(-34px);opacity:0}}
.ga-jp .ga-jp-plume{fill:#8d99a6;fill-opacity:.72;transform-origin:center;transform-box:fill-box;animation:ga-jp-plume 5.4s ease-out infinite}
@keyframes ga-jp-plume{0%{transform:translateY(8px) scale(.55);opacity:0}35%{opacity:.85}100%{transform:translateY(-26px) scale(1.3);opacity:0}}
.ga-jp .ga-jp-ring{fill:none;stroke:#d64541;stroke-width:2.6;transform-origin:center;transform-box:fill-box;animation:ga-jp-ring 3.6s ease-out infinite}
@keyframes ga-jp-ring{0%{transform:scale(.3);opacity:1}100%{transform:scale(2.6);opacity:0}}
.ga-jp .ga-jp-shake{animation:ga-jp-shake 3.6s ease-in-out infinite}
@keyframes ga-jp-shake{0%,88%,100%{transform:translateX(0)}91%{transform:translateX(-2px)}94%{transform:translateX(2px)}97%{transform:translateX(-1px)}}
.ga-jp .ga-jp-wave{fill:none;stroke:#bfe6f5;stroke-width:3;stroke-linecap:round;stroke-dasharray:12 9;animation:ga-jp-flow 3s linear infinite}
.ga-jp .ga-jp-strata{fill:none;stroke:rgba(90,55,25,.35);stroke-width:2;stroke-dasharray:14 9}
.ga-jp .ga-jp-lava{fill:none;stroke:#ff7a2f;stroke-width:4;stroke-linecap:round;stroke-dasharray:8 6;animation:ga-jp-flow 1.35s linear infinite}
.ga-jp .ga-jp-leader{stroke:#7a8b8d;stroke-width:1.4;stroke-dasharray:4 4;fill:none}

.ga-jp .ga-jp-slab{transform-box:view-box;transform-origin:540px 384px;transform:rotate(-28deg);animation:ga-jp-bend 20s ease-in-out infinite}
@keyframes ga-jp-bend{0%,14%{transform:rotate(0deg)}42%,94%{transform:rotate(-28deg)}100%{transform:rotate(0deg)}}
.ga-jp .ga-jp-tracer{animation:ga-jp-tracer 20s linear infinite}
@keyframes ga-jp-tracer{0%{transform:translateX(150px);opacity:0}4%{opacity:1}14%{transform:translateX(0);opacity:1}18%,100%{transform:translateX(-14px);opacity:0}}
.ga-jp .ga-jp-appear{animation:ga-jp-appear 20s ease-in-out infinite}
@keyframes ga-jp-appear{0%,30%{opacity:0}44%,94%{opacity:1}100%{opacity:0}}
.ga-jp .ga-jp-chamber{transform-origin:center;transform-box:fill-box;animation:ga-jp-chamber 20s ease-in-out infinite}
@keyframes ga-jp-chamber{0%,44%{transform:scale(.35);opacity:.25}62%,94%{transform:scale(1);opacity:1}100%{transform:scale(.35);opacity:.25}}
.ga-jp .ga-jp-channel{stroke-dasharray:80;stroke-dashoffset:0;animation:ga-jp-channel 20s ease-in-out infinite}
@keyframes ga-jp-channel{0%,54%{stroke-dashoffset:80}70%,94%{stroke-dashoffset:0}100%{stroke-dashoffset:80}}
.ga-jp .ga-jp-erupt{animation:ga-jp-erupt 20s ease-in-out infinite}
@keyframes ga-jp-erupt{0%,66%{opacity:0}76%,94%{opacity:1}100%{opacity:0}}
.ga-jp .ga-jp-focus{transform-origin:center;transform-box:fill-box;animation:ga-jp-focus 20s ease-in-out infinite}
@keyframes ga-jp-focus{0%,80%{opacity:0;transform:scale(.4)}88%,94%{opacity:1;transform:scale(1)}100%{opacity:0;transform:scale(.4)}}
.ga-jp .ga-jp-trenchline{stroke-dasharray:9 6;animation:ga-jp-flow 2.4s linear infinite}
.ga-jp .ga-jp-volc{animation:ga-jp-volc 20s ease-in-out infinite}
@keyframes ga-jp-volc{0%,62%{opacity:.55}76%,94%{opacity:1}100%{opacity:.55}}
@media (prefers-reduced-motion:reduce){.ga-jp *{animation:none!important}}
</style>
<svg viewBox="0 0 800 500" xmlns="http://www.w3.org/2000/svg">
<!-- 真实地形底图 base_a_japan_subduction.jpg（Terrarium DEM + Natural Earth，
     tools/make_bases_a.py 生成，无烘焙文字）。
     上图范围 lon 126..149, lat 29.5..46.5，地图矩形 x238 y0 w324 h322，
     等距圆柱线性投影：x=238+(lon-126)/23*324，y=(46.5-lat)/17*322。
     下方 y322..500 为俯冲剖面（几何示意，底图为地层色背景）。 -->
<defs>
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
<marker id="gaJpAhW" markerWidth="6" markerHeight="6" refX="4.5" refY="3" orient="auto"><path d="M0 0 L6 3 L0 6Z" fill="#ffffff"/></marker>
<marker id="gaJpAhD" markerWidth="6" markerHeight="6" refX="4.5" refY="3" orient="auto"><path d="M0 0 L6 3 L0 6Z" fill="#173a3a"/></marker>
<marker id="gaJpAhR" markerWidth="6" markerHeight="6" refX="4.5" refY="3" orient="auto"><path d="M0 0 L6 3 L0 6Z" fill="#c0392b"/></marker>
</defs>
<image href="assets/base_a_japan_subduction.jpg" width="800" height="500" preserveAspectRatio="none"/>
<rect x="238" y="0" width="324" height="322" fill="none" stroke="#5d7a7d" stroke-width="1.6"/>

<!-- 左侧标题与欧亚板块 -->
<rect x="18" y="14" width="204" height="118" rx="12" fill="#ffffff" opacity=".82"/>
<text x="34" y="46" class="ga-jp-t">日本群岛：</text>
<text x="34" y="76" class="ga-jp-t">板块俯冲带上</text>
<text x="34" y="102" class="ga-jp-sub">太平洋板块向西俯冲</text>
<text x="34" y="122" class="ga-jp-sub">海沟 + 岛弧 + 火山地震带</text>
<text x="34" y="168" class="ga-jp-lab">欧亚板块</text>
<text x="34" y="190" class="ga-jp-sm">日本位于其东缘</text>
<path class="ga-jp-arrow-d" d="M34 214 H148" marker-end="url(#gaJpAhD)"/>
<text x="34" y="256" class="ga-jp-lab">岛弧火山</text>
<text x="34" y="278" class="ga-jp-sm">▲ 火山沿岛弧排列</text>
<path class="ga-jp-leader" d="M118 250 L292 276"/>

<!-- 右侧太平洋板块与海沟 -->
<text data-part="pacific" x="766" y="64" text-anchor="end" class="ga-jp-lab" style="fill:#a93226">太平洋板块</text>
<text x="766" y="88" text-anchor="end" class="ga-jp-sm">向西移动、俯冲</text>
<path data-part="pacific" class="ga-jp-arrow-r" d="M740 122 H588" marker-end="url(#gaJpAhR)"/>
<text data-part="trench" x="766" y="178" text-anchor="end" class="ga-jp-lab" style="fill:#123f5e">日本海沟</text>
<text data-part="trench" x="766" y="200" text-anchor="end" class="ga-jp-sm">板块在此弯折下潜</text>
<path class="ga-jp-leader" d="M642 172 L486 158"/>
<text x="766" y="256" text-anchor="end" class="ga-jp-lab">多火山 · 地震频繁</text>
<text x="766" y="278" text-anchor="end" class="ga-jp-sm">板块消亡边界</text>

<!-- 上图：真实地形上的海沟线与火山点（坐标按投影公式） -->
<text x="351" y="123" text-anchor="middle" class="ga-jp-sea">日本海</text>
<text x="527" y="199" text-anchor="middle" class="ga-jp-sea">太平洋</text>
<path data-part="trench" class="ga-jp-trenchline" d="M499 47 L489 95 L475 152 L463 203 L449 237 L442 265" fill="none" stroke="#0b3556" stroke-width="4" stroke-linecap="round" stroke-dasharray="9 6"/>
<g class="ga-jp-shake ga-jp-volc" data-part="volcano" fill="#d64541" stroke="#ffffff" stroke-width="1.2">
<path d="M476 52 L482 64 L470 64Z"/><path d="M448 67 L454 79 L442 79Z"/>
<path d="M445 105 L451 117 L439 117Z"/><path d="M442 133 L448 145 L436 145Z"/>
<path d="M432 165 L438 177 L426 177Z"/><path d="M417 202 L425 217 L409 217Z"/>
<path d="M401 194 L407 206 L395 206Z"/><path d="M344 204 L350 216 L338 216Z"/>
<path d="M310 243 L316 255 L304 255Z"/><path d="M299 275 L305 287 L293 287Z"/>
</g>
<text data-part="volcano" x="417" y="234" text-anchor="middle" class="ga-jp-sm">富士山</text>

<!-- 下图：俯冲剖面重做——板片以海沟铰链点 (540,384) 为轴弯折下潜：
     0-14% 平直西移示踪点抵铰链，14-42% 深部板片段旋转 0→-28°（弯折），
     随后脱水→岩浆房长大→通道充填→喷发→震源沿板片由浅到深点亮，
     20 秒一循环与分步 at 对齐；无动画时呈现弯折终态。几何示意非等比例。 -->
<line x1="0" y1="322" x2="800" y2="322" stroke="#5d7a7d" stroke-width="1.6"/>
<!-- 地幔背景 -->
<rect x="0" y="322" width="800" height="178" fill="#7a4a26"/>
<rect x="0" y="322" width="800" height="178" fill="url(#gaJpEurasia)" opacity=".35"/>
<!-- 深部俯冲板片（铰链旋转组，终态 -28°） -->
<g class="ga-jp-slab" data-part="pacific">
<path d="M540 384 L262 384 L262 416 L540 418Z" fill="url(#gaJpPacific)" stroke="#2c3947" stroke-width="2"/>
<path d="M540 392 L280 392" stroke="rgba(255,255,255,.35)" stroke-width="2" stroke-dasharray="12 8"/>
<path class="ga-jp-arrow" d="M500 402 L330 402" marker-end="url(#gaJpAhW)"/>
</g>
<!-- 欧亚板块楔形体（界面与终态板片上表面贴合） -->
<path d="M0 374 L512 374 Q528 384 540 384 L320 500 L0 500Z" fill="url(#gaJpEurasia)" stroke="#6e4a22" stroke-width="2"/>
<path class="ga-jp-strata" d="M10 404 Q160 388 300 404 Q400 416 460 402"/>
<path class="ga-jp-strata" d="M10 438 Q150 424 270 438"/>
<text x="96" y="416" text-anchor="middle" class="ga-jp-lab">欧亚板块</text>
<!-- 太平洋与水平板片段 -->
<path d="M512 344 H800 V384 H540 Q524 366 512 344Z" fill="url(#gaJpSea)" opacity=".95"/>
<path class="ga-jp-wave" d="M648 354 q14-8 28 0 q14 8 28 0 q14-8 28 0"/>
<text x="700" y="374" text-anchor="middle" class="ga-jp-sea">太平洋</text>
<path data-part="pacific" d="M540 384 H800 V418 H540Z" fill="url(#gaJpPacific)" stroke="#2c3947" stroke-width="2"/>
<g fill="#ffd166" stroke="#ffffff" stroke-width="1.6">
<circle class="ga-jp-tracer" cx="560" cy="401" r="6"/>
<circle class="ga-jp-tracer" cx="560" cy="401" r="6" style="animation-delay:.7s"/>
<circle class="ga-jp-tracer" cx="560" cy="401" r="6" style="animation-delay:1.4s"/>
</g>
<path class="ga-jp-arrow-r" d="M760 401 H640" marker-end="url(#gaJpAhR)"/>
<!-- 海沟凹陷与弯折角 -->
<path data-part="trench" d="M512 374 Q528 392 540 384 Q552 378 566 384" fill="none" stroke="#123f5e" stroke-width="5" stroke-linecap="round"/>
<circle cx="540" cy="384" r="5" fill="#123f5e" stroke="#ffffff" stroke-width="2"/>
<text data-part="trench" x="556" y="360" class="ga-jp-lab" style="fill:#123f5e">日本海沟 · 弯折点</text>
<g class="ga-jp-appear">
<path d="M492 384 A48 48 0 0 0 498 407" fill="none" stroke="#ffd166" stroke-width="3"/>
<text x="452" y="380" text-anchor="middle" class="ga-jp-sm" style="fill:#8a5a10">弯折角约 28°</text>
<text x="470" y="466" class="ga-jp-white" transform="rotate(28 470 466)">俯冲板片</text>
</g>
<!-- 深度刻度（示意） -->
<g stroke="#ffffff" stroke-width="1.6" opacity=".85">
<line x1="784" y1="384" x2="784" y2="500"/>
<line x1="778" y1="384" x2="790" y2="384"/><line x1="778" y1="423" x2="790" y2="423"/>
<line x1="778" y1="462" x2="790" y2="462"/><line x1="778" y1="498" x2="790" y2="498"/>
</g>
<g font-size="11" font-weight="700" fill="#ffffff" text-anchor="end">
<text x="774" y="380">0</text><text x="774" y="419">100</text>
<text x="774" y="458">200</text><text x="774" y="494">300 千米</text>
</g>
<!-- 脱水水滴：自板片界面升入地幔楔 -->
<g class="ga-jp-appear" fill="#bfe6f7">
<circle cx="430" cy="438" r="4.4"/><circle cx="402" cy="452" r="3.8"/><circle cx="458" cy="424" r="3.8"/>
</g>
<text data-part="magma" x="150" y="449" text-anchor="middle" class="ga-jp-lab" style="fill:#a83a14">岩浆房</text>
<text data-part="magma" x="150" y="469" text-anchor="middle" class="ga-jp-sm">板片脱水 → 岩浆上升喷发</text>
<!-- 岩浆房与通道 -->
<path data-part="magma" class="ga-jp-channel" d="M300 424 L300 352" fill="none" stroke="#ff8a2f" stroke-width="9" stroke-linecap="round"/>
<ellipse data-part="magma" class="ga-jp-chamber" cx="300" cy="445" rx="54" ry="25" fill="url(#gaJpMagma)"/>
<circle class="ga-jp-magma" cx="300" cy="404" r="5.4"/>
<circle class="ga-jp-magma" cx="295" cy="384" r="4.2" style="animation-delay:.9s"/>
<!-- 岛弧火山与喷发 -->
<g class="ga-jp-shake" data-part="volcano">
<path d="M250 374 L300 336 L350 374Z" fill="#6f7f8c" stroke="#46545f" stroke-width="2"/>
<path d="M284 348 L300 336 L316 348 L307 354 L300 346 L293 354Z" fill="#ffffff"/>
</g>
<g class="ga-jp-erupt" data-part="volcano">
<path class="ga-jp-lava" d="M300 344 Q290 360 272 372"/>
<path class="ga-jp-lava" d="M300 344 Q312 360 330 372"/>
<circle class="ga-jp-plume" cx="300" cy="330" r="13"/>
<circle class="ga-jp-plume" cx="318" cy="324" r="10" style="animation-delay:1.2s"/>
<circle class="ga-jp-plume" cx="284" cy="322" r="8" style="animation-delay:2.3s"/>
</g>
<text data-part="volcano" x="34" y="352" class="ga-jp-lab">岛弧火山（如富士山）</text>
<!-- 震源沿板片界面由浅到深 -->
<g data-part="quake">
<g class="ga-jp-focus"><circle cx="505" cy="398" r="11" class="ga-jp-ring"/><path d="M505 388 l3 6.2 6.8 1-4.9 4.8 1.2 6.7-6.1-3.2-6.1 3.2 1.2-6.7-4.9-4.8 6.8-1Z" fill="#d64541" stroke="#fff" stroke-width="1.3"/></g>
<g class="ga-jp-focus" style="animation-delay:.5s"><circle cx="462" cy="421" r="11" class="ga-jp-ring"/><path d="M462 411 l3 6.2 6.8 1-4.9 4.8 1.2 6.7-6.1-3.2-6.1 3.2 1.2-6.7-4.9-4.8 6.8-1Z" fill="#d64541" stroke="#fff" stroke-width="1.3"/></g>
<g class="ga-jp-focus" style="animation-delay:1s"><circle cx="419" cy="444" r="11" class="ga-jp-ring"/><path d="M419 434 l3 6.2 6.8 1-4.9 4.8 1.2 6.7-6.1-3.2-6.1 3.2 1.2-6.7-4.9-4.8 6.8-1Z" fill="#d64541" stroke="#fff" stroke-width="1.3"/></g>
<g class="ga-jp-focus" style="animation-delay:1.5s"><circle cx="376" cy="467" r="11" class="ga-jp-ring"/><path d="M376 457 l3 6.2 6.8 1-4.9 4.8 1.2 6.7-6.1-3.2-6.1 3.2 1.2-6.7-4.9-4.8 6.8-1Z" fill="#d64541" stroke="#fff" stroke-width="1.3"/></g>
</g>
<text data-part="quake" x="520" y="440" class="ga-jp-sm" style="fill:#a52a26">★ 震源沿俯冲带由浅到深</text>
<text x="34" y="492" class="ga-jp-white">地幔（软流层）</text>
<text x="700" y="492" text-anchor="end" class="ga-jp-white">多火山 · 地震频繁 · 消亡边界</text>
</svg>
</div>
"""


# --------------------------------------------------------------------- malacca
_MALACCA_HTML = r"""
<div class="ga-wrap ga-mal" role="img" aria-label="马六甲海峡真实地形图：海峡夹在马来半岛与苏门答腊岛之间，连接印度洋与太平洋，是咽喉要道">
<style>
.ga-mal{font-family:"Noto Sans SC","PingFang SC","Microsoft YaHei",sans-serif}
.ga-mal svg{display:block;width:100%;height:auto;border-radius:14px}
.ga-mal .ga-mal-t{font-size:25px;font-weight:800;fill:#173a3a;letter-spacing:1px}
.ga-mal .ga-mal-sub{font-size:13.5px;fill:#4d6b6b}
.ga-mal .ga-mal-lab{font-size:15px;font-weight:700;fill:#173a3a;paint-order:stroke;stroke:rgba(255,255,255,.88);stroke-width:3.5px;stroke-linejoin:round}
.ga-mal .ga-mal-sm{font-size:12.5px;fill:#26474b;paint-order:stroke;stroke:rgba(255,255,255,.88);stroke-width:3.5px;stroke-linejoin:round}
.ga-mal .ga-mal-sea{font-size:16px;font-weight:700;fill:#ffffff;letter-spacing:4px;paint-order:stroke;stroke:rgba(10,60,100,.55);stroke-width:3.5px;stroke-linejoin:round}
.ga-mal .ga-mal-seasm{font-size:12.5px;font-weight:700;fill:#ffffff;paint-order:stroke;stroke:rgba(10,60,100,.55);stroke-width:3.5px;stroke-linejoin:round}
.ga-mal .ga-mal-route{fill:none;stroke-width:4.2;stroke-linecap:round;stroke-dasharray:11 8;animation:ga-mal-flow 1.58s linear infinite}
.ga-mal .ga-mal-r1{stroke:#d64541}.ga-mal .ga-mal-r2{stroke:#e8a13a}.ga-mal .ga-mal-r3{stroke:#0d8a68}
@keyframes ga-mal-flow{to{stroke-dashoffset:-38}}
.ga-mal .ga-mal-hub{fill:none;stroke:#d64541;stroke-width:2.6;transform-origin:center;transform-box:fill-box;animation:ga-mal-hub 3.6s ease-out infinite}
@keyframes ga-mal-hub{0%{transform:scale(.4);opacity:1}100%{transform:scale(2.8);opacity:0}}
.ga-mal .ga-mal-wake{fill:#ffffff;transform-origin:center;transform-box:fill-box;animation:ga-mal-wake 3.9s ease-out infinite}
@keyframes ga-mal-wake{0%{transform:scale(.4);opacity:.9}100%{transform:scale(1.9);opacity:0}}
.ga-mal .ga-mal-wave{fill:none;stroke:#cfeaf8;stroke-width:2.6;stroke-linecap:round;stroke-dasharray:11 9;animation:ga-mal-flow 3.6s linear infinite}
@media (prefers-reduced-motion:reduce){.ga-mal *{animation-play-state:paused!important}}
</style>
<svg viewBox="0 0 800 500" xmlns="http://www.w3.org/2000/svg">
<!-- 真实地形/海底地形底图 base_a_malacca.jpg（Terrarium DEM + Natural Earth，
     tools/make_bases_a.py 生成，无烘焙文字）。
     地图范围 lon 92..112, lat -4..9，全幅 800x500，
     等距圆柱线性投影：x=(lon-92)/20*800，y=(9-lat)/13*500。
     新加坡 103.85E,1.29N -> (474,297)。 -->
<defs>
<marker id="gaMalAhR" markerWidth="6" markerHeight="6" refX="4.5" refY="3" orient="auto"><path d="M0 0 L6 3 L0 6Z" fill="#d64541"/></marker>
<marker id="gaMalAhO" markerWidth="6" markerHeight="6" refX="4.5" refY="3" orient="auto"><path d="M0 0 L6 3 L0 6Z" fill="#e8a13a"/></marker>
<marker id="gaMalAhG" markerWidth="6" markerHeight="6" refX="4.5" refY="3" orient="auto"><path d="M0 0 L6 3 L0 6Z" fill="#0d8a68"/></marker>
</defs>
<image href="assets/base_a_malacca.jpg" width="800" height="500" preserveAspectRatio="none"/>

<text x="400" y="84" text-anchor="middle" class="ga-mal-lab" transform="rotate(42 400 84)">马来半岛</text>
<text x="320" y="404" text-anchor="middle" class="ga-mal-lab" transform="rotate(38 320 404)">苏门答腊岛</text>
<text x="604" y="452" text-anchor="middle" class="ga-mal-sm">印度尼西亚</text>
<text data-part="indian" x="120" y="308" text-anchor="middle" class="ga-mal-sea">印度洋</text>
<text data-part="pacific" x="640" y="108" text-anchor="middle" class="ga-mal-sea">南海</text>
<text data-part="pacific" x="640" y="134" text-anchor="middle" class="ga-mal-seasm">→ 太平洋</text>
<path class="ga-mal-wave" d="M56 356 q16-9 32 0 q16 9 32 0"/>
<path class="ga-mal-wave" d="M612 396 q16-9 32 0 q16 9 32 0"/>

<!-- 海峡本体高亮（沿真实海峡中线：西北口 95.0E,5.9N → 新加坡 103.85E,1.29N，
     航道点均按经纬度落在水道内，不穿马来半岛/苏门答腊陆地） -->
<path data-part="strait" d="M120 119 L192 142 L248 165 L304 196 L356 231 L400 258 L440 281 L474 297" fill="none" stroke="#ffffff" stroke-width="24" stroke-linecap="round" stroke-linejoin="round" opacity=".32"/>
<text data-part="strait" x="330" y="172" text-anchor="middle" class="ga-mal-lab" style="fill:#0b4f78" font-size="18" transform="rotate(34 330 172)">马六甲海峡</text>
<!-- 汇聚航线：三道分道航行，全部沿海峡水道中线进出，
     东南端经新加坡海峡（马来半岛南端以南）再北上南海，不穿陆地 -->
<path data-part="west-route" class="ga-mal-route ga-mal-r1" d="M60 115 L120 119 L192 142 L248 165 L304 196 L356 231 L400 258 L440 281 L474 297 L504 294 L536 262 L592 200 L660 123 L736 60" marker-end="url(#gaMalAhR)"/>
<path data-part="west-route" class="ga-mal-route ga-mal-r2" d="M52 132 L116 133 L188 155 L246 178 L302 208 L354 242 L398 268 L438 290 L470 305 L502 303 L528 272 L582 212 L648 138 L722 78" marker-end="url(#gaMalAhO)"/>
<path data-part="pacific" class="ga-mal-route ga-mal-r3" d="M748 44 L672 108 L604 188 L546 252 L514 284 L482 288 L448 272 L408 248 L364 220 L312 185 L256 154 L198 131 L128 107 L66 100" marker-end="url(#gaMalAhG)"/>
<text data-part="west-route" x="40" y="92" class="ga-mal-lab" style="fill:#b2322e">中东石油 · 欧洲货物 →</text>
<text x="40" y="228" class="ga-mal-sm" style="fill:#9a6414">非洲 · 南亚航线 →</text>
<text data-part="pacific" x="760" y="34" text-anchor="end" class="ga-mal-lab" style="fill:#0a6e53">← 中国 · 日本 · 韩国</text>
<rect x="18" y="14" width="376" height="62" rx="12" fill="#ffffff" opacity=".9"/>
<text x="34" y="42" class="ga-mal-t">马六甲海峡：咽喉要道</text>
<text x="34" y="64" class="ga-mal-sub">连接印度洋与太平洋（经南海）· 欧洲—东亚最短通道</text>

<!-- 新加坡枢纽 -->
<circle cx="474" cy="297" r="15" class="ga-mal-hub"/>
<circle data-part="singapore" cx="474" cy="297" r="8" fill="#d64541" stroke="#ffffff" stroke-width="3"/>
<rect data-part="singapore" x="488" y="312" width="164" height="52" rx="10" fill="#ffffff" opacity=".94"/>
<text data-part="singapore" x="570" y="336" text-anchor="middle" class="ga-mal-lab">新加坡</text>
<text data-part="singapore" x="570" y="356" text-anchor="middle" class="ga-mal-sm">海峡东南端 · 世界大港</text>

<!-- 精致货轮：沿海峡航道中线 animateMotion 航行（船头朝航向），
     一艘东行入南海、一艘西行出印度洋，均不穿陆地 -->
<defs>
<linearGradient id="gaMalHull" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#546e7a"/><stop offset=".55" stop-color="#37474f"/><stop offset="1" stop-color="#263238"/>
</linearGradient>
<g id="gaMalCargo">
<!-- 俯视船型：船头朝 +x、左右对称，rotate=auto 时任何航向船头顺航向不倒置 -->
<path d="M-30 -4 Q-48 -9 -60 -13 M-30 4 Q-48 9 -60 13" stroke="#ffffff" stroke-width="2.4" fill="none" opacity=".55" stroke-linecap="round"/>
<path d="M36 0 L16 -10 L-26 -10 Q-32 -10 -32 -4 L-32 4 Q-32 10 -26 10 L16 10Z" fill="url(#gaMalHull)" stroke="#1c262b" stroke-width="1.2"/>
<path d="M36 0 L16 -10 L16 10Z" fill="#455a64"/>
<g stroke="rgba(0,0,0,.28)" stroke-width=".7">
<rect x="-12" y="-8" width="12" height="7" fill="#d64541"/><rect x="1" y="-8" width="12" height="7" fill="#e8a13a"/>
<rect x="-12" y="1" width="12" height="7" fill="#0d8a68"/><rect x="1" y="1" width="12" height="7" fill="#2f6fb2"/>
</g>
<rect x="-30" y="-7" width="13" height="14" rx="2" fill="#eceff1" stroke="#90a4ae" stroke-width="1"/>
<rect x="-20" y="-5" width="3" height="10" fill="#173a3a"/>
<circle cx="-26" cy="0" r="2.6" fill="#c62828"/>
</g>
</defs>
<g><use href="#gaMalCargo"><animateMotion dur="22.5s" repeatCount="indefinite" rotate="auto" path="M60 115 L120 119 L192 142 L248 165 L304 196 L356 231 L400 258 L440 281 L474 297 L504 294 L536 262 L592 200 L660 123 L736 60"/></use></g>
<g opacity=".96"><use href="#gaMalCargo"><animateMotion dur="25.5s" begin="-12s" repeatCount="indefinite" rotate="auto" path="M748 44 L672 108 L604 188 L546 252 L514 284 L482 288 L448 272 L408 248 L364 220 L312 185 L256 154 L198 131 L128 107 L66 100"/></use></g>

<rect x="34" y="448" width="430" height="36" rx="10" fill="#0b4f78" opacity=".9"/>
<text x="52" y="471" font-size="14" font-weight="700" fill="#ffffff">“海上生命线”：东亚进口石油多经此运输</text>
</svg>
</div>
"""


ANIMS_A = {
    "asia_profile": {
        "title": "亚洲地势与放射状水系",
        "dur": 18,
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
        "caption": "上图为真实地形底图（Terrarium 高程 DEM 山体阴影 + Natural Earth 海岸线、国界与河流，等距圆柱投影）上标注的放射状水系：亚洲中部高、四周低，长河多发源于中部山地高原，呈放射状流向北冰洋、太平洋与印度洋，箭头沿真实河道走向示意。下图剖面由 DEM 沿 30°N 真实高程采样（29.5°–30.5°N 纬度带平均并平滑，纵轴夸大），自西向东经伊朗高原、印度河平原、青藏高原、四川盆地、长江中下游平原直抵东海。",
        "think": "如果亚洲地势改成四周高、中部低，河流流向和内流区范围会怎样变化？",
        "remember": "中部高、四周低 → 河流放射状；30°N 剖面记住“高原—盆地—平原—海洋”的起伏顺序。",
    },
    "monsoon": {
        "title": "亚洲季风：冬夏风向相反",
        "dur": 22,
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
        "caption": "底图为真实地形（Terrarium 高程 DEM + Natural Earth 海岸线、国界与河流，等距圆柱投影），风向箭头为教材示意走向。亚洲东部和南部季风最显著：冬季陆地降温快、形成亚洲高压，风从陆地吹向海洋，寒冷干燥（东亚西北风、南亚东北风）；夏季陆地升温快、形成亚洲低压，风从海洋吹向陆地，温暖湿润（东亚东南风、南亚西南风，南亚西南季风最强盛）。动画自动在冬、夏之间切换。",
        "think": "同样是夏季风，为什么南亚吹西南风、东亚吹东南风？提示：看风分别从哪片海洋吹来。",
        "remember": "海陆热力差异定方向：冬陆→海干冷，夏海→陆湿热；南亚西南、东亚东南。",
    },
    "japan_subduction": {
        "title": "日本群岛与板块俯冲",
        "dur": 20,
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
        "caption": "上图为真实地形底图（Terrarium 高程 DEM + Natural Earth 海岸线，等距圆柱投影）上的日本岛弧：虚线为日本海沟大致位置，▲ 为主要火山大致位置。下图为俯冲剖面示意（几何非等比例，地层色背景之上）：日本位于欧亚板块东缘与太平洋板块的消亡边界（教材简化口径；日本南部还受菲律宾海板块影响），太平洋板块向西俯冲，在弯折处形成海沟，板片下潜脱水促使岩浆上升，喷发形成弧形排列的岛弧火山，震源沿俯冲带分布，故日本多火山、地震频繁。",
        "think": "从海沟到岛弧再到火山，排列顺序与俯冲方向有什么关系？若俯冲方向反过来，顺序会怎样？",
        "remember": "俯冲三件套：海沟—岛弧—火山地震带；日本在消亡边界上。",
    },
    "malacca": {
        "title": "马六甲海峡：咽喉要道",
        "dur": 20,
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
        "caption": "底图为真实地形与海底地形（Terrarium 高程 DEM + Natural Earth 海岸线，等距圆柱投影），航线为示意走向。马六甲海峡位于马来半岛与苏门答腊岛之间，东南端是新加坡，连接印度洋与太平洋（经南海），是欧洲、非洲、南亚与东亚之间航线的最短通道。东亚进口的中东石油多经此运输，故被称为东亚的“海上生命线”。",
        "think": "若马六甲海峡临时关闭，中东石油运往东亚要绕行哪里？航程和成本会怎样变化？",
        "remember": "两洋一峡：印度洋—马六甲海峡—南海—太平洋；记住新加坡守在东南端。",
    },
}
