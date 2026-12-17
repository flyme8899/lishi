# -*- coding: utf-8 -*-
"""章节课件用示意图（纯内联 SVG，900×540，配合热点互动）。"""

FONT = 'font-family="Noto Sans SC,PingFang SC,Microsoft YaHei,sans-serif"'
OCEAN = "#E6F0F4"
LAND = "#F1EBD9"


def svg(inner, bg=OCEAN, base=None):
    img = ('<image href="assets/base_%s.jpg" width="900" height="540" '
           'preserveAspectRatio="none"/>' % base) if base else ''
    style = ('<style>text{paint-order:stroke;stroke:rgba(255,255,255,.82);'
             'stroke-width:3px}path[fill="#F1EBD9"]{opacity:.12}</style>')
    return ('<svg viewBox="0 0 900 540" xmlns="http://www.w3.org/2000/svg">'
            '<rect width="900" height="540" fill="%s"/>%s%s%s</svg>'
            % (bg, img, style, inner))


# ---------------------------------------------------------------- 07 亚洲地势
D07 = svg('''
<defs>
  <marker id="ar" markerWidth="9" markerHeight="9" refX="7.5" refY="4.5" orient="auto">
    <path d="M0,0 L9,4.5 L0,9 z" fill="#2F5D7C"/></marker>
  <marker id="ar2" markerWidth="9" markerHeight="9" refX="7.5" refY="4.5" orient="auto">
    <path d="M0,0 L9,4.5 L0,9 z" fill="#A9793F"/></marker>
</defs>
<!-- 按底图范围 lon38-152 lat4-73 真实经纬度落点：半透明多边形+边界线，无椭圆团块 -->
<polygon points="134,55 237,39 347,55 379,102 347,149 237,164 142,141 111,102" fill="#7FB069" fill-opacity="0.34" stroke="#4E7D3A" stroke-width="2.4" stroke-linejoin="round"/>
<polygon points="655,188 711,180 750,196 734,227 695,243 655,227" fill="#7FB069" fill-opacity="0.34" stroke="#4E7D3A" stroke-width="2.4" stroke-linejoin="round"/>
<polygon points="237,360 276,337 332,352 395,368 426,391 395,403 332,391 268,391" fill="#7FB069" fill-opacity="0.34" stroke="#4E7D3A" stroke-width="2.4" stroke-linejoin="round"/>
<polygon points="39,305 79,313 79,344 47,340 32,321" fill="#7FB069" fill-opacity="0.34" stroke="#4E7D3A" stroke-width="2.4" stroke-linejoin="round"/>
<text x="245" y="102" text-anchor="middle" font-size="14.5" fill="#3F5842" ''' + FONT + '''>西西伯利亚平原</text>
<text x="703" y="207" text-anchor="middle" font-size="14.5" fill="#3F5842" ''' + FONT + '''>东北平原</text>
<text x="332" y="373" text-anchor="middle" font-size="14.5" fill="#3F5842" ''' + FONT + '''>恒河—印度河平原</text>
<text x="59" y="322" text-anchor="middle" font-size="13.5" fill="#3F5842" ''' + FONT + '''>美索不达米亚</text>
<polygon points="237,266 276,262 316,290 347,317 395,352 450,344 466,321 450,297 411,274 363,266 316,254 268,250" fill="#C98A3D" fill-opacity="0.38" stroke="#9C5A1E" stroke-width="2.8" stroke-linejoin="round"/>
<text x="363" y="299" text-anchor="middle" font-size="17" fill="#4A3A22" font-weight="600" ''' + FONT + '''>青藏高原·帕米尔高原</text>
<text x="363" y="319" text-anchor="middle" font-size="14" fill="#6B5636" ''' + FONT + '''>亚洲地势中心，“世界屋脊”</text>
<polygon points="111,243 189,219 292,227 395,235 411,254 347,252 268,243 174,258 118,262" fill="#E0B96A" fill-opacity="0.22" stroke="#A9793F" stroke-width="2.2" stroke-linejoin="round" stroke-dasharray="8 6"/>
<text x="205" y="230" text-anchor="middle" font-size="14.5" fill="#8A6329" ''' + FONT + '''>内流区</text>
<text x="205" y="248" text-anchor="middle" font-size="12.5" fill="#8A6329" ''' + FONT + '''>塔里木河·阿姆河</text>
<path d="M395,203 L371,141 L332,86 L268,39" fill="none" stroke="#2F5D7C" stroke-width="3" stroke-linejoin="round" stroke-linecap="round" marker-end="url(#ar)"/>
<path d="M553,157 L608,102 L663,55 L703,16" fill="none" stroke="#2F5D7C" stroke-width="3" stroke-linejoin="round" stroke-linecap="round" marker-end="url(#ar)"/>
<path d="M450,321 L529,313 L608,321 L663,329" fill="none" stroke="#2F5D7C" stroke-width="3" stroke-linejoin="round" stroke-linecap="round" marker-end="url(#ar)"/>
<path d="M466,344 L489,399 L513,454 L529,501" fill="none" stroke="#2F5D7C" stroke-width="3" stroke-linejoin="round" stroke-linecap="round" marker-end="url(#ar)"/>
<path d="M347,337 L379,368 L403,399" fill="none" stroke="#2F5D7C" stroke-width="3" stroke-linejoin="round" stroke-linecap="round" marker-end="url(#ar)"/>
<path d="M292,297 L261,337 L229,380" fill="none" stroke="#2F5D7C" stroke-width="3" stroke-linejoin="round" stroke-linecap="round" marker-end="url(#ar)"/>
<path d="M347,250 L292,247 L221,258" fill="none" stroke="#A9793F" stroke-width="3" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="9 7" marker-end="url(#ar2)"/>
<text x="489" y="20" text-anchor="middle" font-size="17" fill="#2F5D7C" ''' + FONT + '''>北 冰 洋</text>
<text x="837" y="297" text-anchor="middle" font-size="17" fill="#2F5D7C" ''' + FONT + '''>太 平 洋</text>
<text x="332" y="513" text-anchor="middle" font-size="17" fill="#2F5D7C" ''' + FONT + '''>印 度 洋</text>
<text x="52" y="293" text-anchor="middle" font-size="14" fill="#2F5D7C" ''' + FONT + '''>地中海</text>
<text x="55" y="391" text-anchor="middle" font-size="14" fill="#5A5344" ''' + FONT + '''>阿拉伯半岛</text>
<text x="316" y="423" text-anchor="middle" font-size="14" fill="#5A5344" ''' + FONT + '''>印度半岛</text>
<text x="497" y="442" text-anchor="middle" font-size="14" fill="#5A5344" ''' + FONT + '''>中南半岛</text>
<g transform="translate(704,432)">
  <rect x="-10" y="-20" width="196" height="92" rx="10" fill="#FFFFFF" opacity=".88" stroke="#D8D2C2"/>
  <rect x="0" y="-8" width="16" height="12" fill="#C98A3D" fill-opacity=".38" stroke="#9C5A1E"/><text x="24" y="3" font-size="13.5" fill="#4A3A22" ''' + FONT + '''>高原、山地</text>
  <rect x="0" y="14" width="16" height="12" fill="#7FB069" fill-opacity=".34" stroke="#4E7D3A"/><text x="24" y="25" font-size="13.5" fill="#3F5842" ''' + FONT + '''>平原</text>
  <line x1="0" y1="44" x2="16" y2="44" stroke="#2F5D7C" stroke-width="3"/><text x="24" y="49" font-size="13.5" fill="#2F5D7C" ''' + FONT + '''>外流河（放射状）</text>
</g>
''', base='d_d07')

# ---------------------------------------------------------------- 08 东南亚十字路口
D08 = svg('''
<!-- 中南半岛 -->
<path d="M120,104 C200,86 282,92 330,126 C366,152 380,196 372,236
         C364,278 340,312 306,330 C276,346 246,336 226,312
         C200,282 176,244 158,204 C142,168 128,130 120,104 Z"
      fill="''' + LAND + '''" stroke="#B9AF97" stroke-width="2"/>
<text x="252" y="212" text-anchor="middle" font-size="15.5" fill="#4A4437" font-weight="600" ''' + FONT + '''>中南半岛</text>
<!-- 马来半岛 -->
<path d="M296,330 C316,352 330,382 336,412 C340,434 332,448 320,444
         C306,438 296,414 290,390 C284,366 284,346 296,330 Z"
      fill="''' + LAND + '''" stroke="#B9AF97" stroke-width="2"/>
<!-- 苏门答腊 -->
<ellipse cx="330" cy="470" rx="78" ry="26" transform="rotate(-18 330 470)" fill="''' + LAND + '''" fill-opacity=".12" stroke="#B9AF97" stroke-width="2"/>
<!-- 加里曼丹 -->
<path d="M470,392 C512,372 566,376 588,402 C608,426 596,460 562,474
         C526,488 482,482 462,458 C446,438 448,406 470,392 Z"
      fill="''' + LAND + '''" stroke="#B9AF97" stroke-width="2"/>
<!-- 爪哇 -->
<ellipse cx="470" cy="500" rx="92" ry="17" fill="''' + LAND + '''" fill-opacity=".12" stroke="#B9AF97" stroke-width="2"/>
<!-- 菲律宾 -->
<path d="M600,140 C620,128 636,140 634,164 C632,190 620,210 606,206 C592,200 588,176 592,160 Z"
      fill="''' + LAND + '''" stroke="#B9AF97" stroke-width="2"/>
<path d="M636,216 C656,204 672,218 668,242 C664,266 650,282 636,276 C622,268 620,244 624,230 Z"
      fill="''' + LAND + '''" stroke="#B9AF97" stroke-width="2"/>
<text x="626" y="118" text-anchor="middle" font-size="14" fill="#4A4437" ''' + FONT + '''>菲律宾群岛</text>
<text x="536" y="440" text-anchor="middle" font-size="15" fill="#4A4437" font-weight="600" ''' + FONT + '''>马来群岛</text>
<!-- 航线 -->
<path d="M40,292 C180,306 300,318 404,304 C520,288 660,254 852,232"
      fill="none" stroke="#B4472F" stroke-width="4" stroke-linecap="round" opacity=".9"/>
<path d="M404,96 C404,158 404,240 404,304" fill="none" stroke="#B4472F" stroke-width="4" stroke-linecap="round" opacity=".9"/>
<path d="M404,304 C392,352 392,404 406,470" fill="none" stroke="#B4472F" stroke-width="4" stroke-linecap="round" opacity=".9"/>
<circle cx="404" cy="304" r="9" fill="#B4472F"/>
<circle cx="404" cy="304" r="16" fill="none" stroke="#B4472F" stroke-width="2" opacity=".55"/>
<text x="416" y="284" font-size="14.5" fill="#8E3220" font-weight="600" ''' + FONT + '''>马六甲海峡</text>
<!-- 海洋 -->
<text x="66" y="268" font-size="17" fill="#2F5D7C" font-weight="600" ''' + FONT + '''>印度洋</text>
<text x="838" y="212" text-anchor="end" font-size="17" fill="#2F5D7C" font-weight="600" ''' + FONT + '''>太平洋</text>
<text x="470" y="112" text-anchor="middle" font-size="15" fill="#2F5D7C" ''' + FONT + '''>南海</text>
<text x="806" y="470" text-anchor="end" font-size="15" fill="#2F5D7C" ''' + FONT + '''>大洋洲</text>
<!-- 航线说明 -->
<g transform="translate(52,372)">
  <rect x="-12" y="-24" width="228" height="104" rx="10" fill="#FFFFFF" opacity=".88" stroke="#D8D2C2"/>
  <line x1="0" y1="-6" x2="22" y2="-6" stroke="#B4472F" stroke-width="4"/>
  <text x="30" y="-1" font-size="13.5" fill="#6C6558" ''' + FONT + '''>东西向主航道</text>
  <line x1="0" y1="20" x2="22" y2="20" stroke="#B4472F" stroke-width="4"/>
  <text x="30" y="25" font-size="13.5" fill="#6C6558" ''' + FONT + '''>南北向航道</text>
  <text x="0" y="58" font-size="13.5" fill="#8E3220" ''' + FONT + '''>十字路口：两洋之间的最短航线</text>
</g>
''', base='d_d08')

# ---------------------------------------------------------------- 09 非洲气候带
D09A = svg('''
<defs>
  <clipPath id="af"><path d="M246,74 C300,52 380,48 430,66 C470,80 500,96 516,120
    C528,142 548,150 566,166 C586,182 602,196 590,216 C578,238 560,248 552,270
    C540,302 536,342 520,380 C506,414 486,442 462,460 C440,476 416,488 398,478
    C370,464 350,436 336,404 C322,372 306,344 288,320 C268,294 246,276 228,252
    C208,226 196,196 204,170 C212,144 224,120 232,100 C238,86 242,80 246,74 Z"/></clipPath>
</defs>
<g clip-path="url(#af)">
  <rect x="150" y="40" width="520" height="120" fill="#CBB07A"/>
  <rect x="150" y="160" width="520" height="60" fill="#E4CE96"/>
  <rect x="150" y="220" width="520" height="52" fill="#BFCF90"/>
  <rect x="150" y="272" width="520" height="46" fill="#86A98A"/>
  <rect x="150" y="318" width="520" height="56" fill="#BFCF90"/>
  <rect x="150" y="374" width="520" height="60" fill="#E4CE96"/>
  <rect x="150" y="434" width="520" height="90" fill="#CBB07A"/>
</g>
<path d="M246,74 C300,52 380,48 430,66 C470,80 500,96 516,120 C528,142 548,150 566,166
  C586,182 602,196 590,216 C578,238 560,248 552,270 C540,302 536,342 520,380
  C506,414 486,442 462,460 C440,476 416,488 398,478 C370,464 350,436 336,404
  C322,372 306,344 288,320 C268,294 246,276 228,252 C208,226 196,196 204,170
  C212,144 224,120 232,100 C238,86 242,80 246,74 Z"
  fill="none" stroke="#8C8069" stroke-width="2.5"/>
<line x1="196" y1="295" x2="606" y2="295" stroke="#B4472F" stroke-width="2.5" stroke-dasharray="10 8"/>
<text x="606" y="286" text-anchor="end" font-size="14.5" fill="#8E3220" ''' + FONT + '''>赤道 0°</text>
<text x="596" y="190" text-anchor="end" font-size="14" fill="#6B5636" ''' + FONT + '''>北回归线附近</text>
<text x="600" y="406" text-anchor="end" font-size="14" fill="#6B5636" ''' + FONT + '''>南回归线附近</text>
<g transform="translate(646,96)">
  <rect x="-16" y="-28" width="238" height="286" rx="12" fill="#FFFFFF" opacity=".9" stroke="#D8D2C2"/>
  <text x="0" y="-6" font-size="15" fill="#2F5D7C" font-weight="600" ''' + FONT + '''>气候带（南北对称）</text>
  <rect x="0" y="10" width="20" height="14" fill="#CBB07A"/><text x="30" y="22" font-size="14" ''' + FONT + ''' fill="#3E382E">地中海气候</text>
  <rect x="0" y="48" width="20" height="14" fill="#E4CE96"/><text x="30" y="60" font-size="14" ''' + FONT + ''' fill="#3E382E">热带沙漠气候</text>
  <rect x="0" y="86" width="20" height="14" fill="#BFCF90"/><text x="30" y="98" font-size="14" ''' + FONT + ''' fill="#3E382E">热带草原气候</text>
  <rect x="0" y="124" width="20" height="14" fill="#86A98A"/><text x="30" y="136" font-size="14" ''' + FONT + ''' fill="#3E382E">热带雨林气候</text>
  <text x="0" y="176" font-size="13.5" fill="#6C6558" ''' + FONT + '''>以赤道为轴，南北</text>
  <text x="0" y="198" font-size="13.5" fill="#6C6558" ''' + FONT + '''>依次对称分布</text>
  <text x="0" y="230" font-size="13.5" fill="#8E3220" ''' + FONT + '''>赤道穿中部 → 热</text>
  <text x="0" y="250" font-size="13.5" fill="#8E3220" ''' + FONT + '''>带面积最大</text>
</g>
''', base='d_d09a')

# ---------------------------------------------------------------- 09 澳大利亚半环状
D09B = svg('''
<defs>
  <clipPath id="au"><path d="M250,180 C300,150 380,142 440,150 C500,158 560,150 600,170
    C640,190 655,230 650,270 C646,310 630,350 600,380 C570,410 520,424 470,420
    C420,416 370,400 330,376 C290,352 262,318 250,280 C240,246 236,206 250,180 Z"/></clipPath>
</defs>
<g clip-path="url(#au)">
  <rect x="230" y="130" width="440" height="310" fill="#D9C79B" opacity=".28"/>
  <ellipse cx="450" cy="288" rx="188" ry="118" fill="none" stroke="#9FB894" stroke-width="34" opacity=".42"/><ellipse cx="450" cy="288" rx="205" ry="135" fill="none" stroke="#4E7D3A" stroke-width="2.4" stroke-dasharray="8 5"/>
  <ellipse cx="450" cy="288" rx="128" ry="78" fill="none" stroke="#C6B183" stroke-width="30" opacity=".42"/><ellipse cx="450" cy="288" rx="143" ry="93" fill="none" stroke="#8A6A1C" stroke-width="2.4" stroke-dasharray="8 5"/>
  <ellipse cx="450" cy="290" rx="66" ry="40" fill="#E2CB93" opacity=".45" stroke="#A8842C" stroke-width="2.4" stroke-dasharray="7 5"/>
  <circle cx="306" cy="366" r="30" fill="#8FAFC0" opacity=".45" stroke="#2F5D7C" stroke-width="2.2" stroke-dasharray="7 5"/>
  <circle cx="600" cy="330" r="22" fill="#9FB894" opacity=".45" stroke="#4E7D3A" stroke-width="2.2" stroke-dasharray="7 5"/>
</g>
<path d="M250,180 C300,150 380,142 440,150 C500,158 560,150 600,170 C640,190 655,230 650,270
  C646,310 630,350 600,380 C570,410 520,424 470,420 C420,416 370,400 330,376
  C290,352 262,318 250,280 C240,246 236,206 250,180 Z"
  fill="none" stroke="#8C8069" stroke-width="2.5"/>
<polygon points="518,456 540,448 562,456 558,472 536,478 520,470" fill="#D9C79B" fill-opacity=".4" stroke="#8C8069" stroke-width="2" stroke-linejoin="round"/>
<text x="540" y="492" text-anchor="middle" font-size="13" fill="#6C6558" ''' + FONT + '''>塔斯马尼亚岛</text>
<text x="470" y="292" text-anchor="middle" font-size="15" fill="#6B5636" ''' + FONT + '''>中部干旱区</text>
<text x="470" y="314" text-anchor="middle" font-size="13.5" fill="#6B5636" ''' + FONT + '''>沙漠·半沙漠</text>
<text x="590" y="404" text-anchor="middle" font-size="13.5" fill="#3F5842" ''' + FONT + '''>大分水岭</text>
<text x="330" y="196" text-anchor="middle" font-size="13.5" fill="#5A5344" ''' + FONT + '''>西部高原</text>
<g transform="translate(682,116)">
  <rect x="-16" y="-28" width="222" height="300" rx="12" fill="#FFFFFF" opacity=".9" stroke="#D8D2C2"/>
  <text x="0" y="-6" font-size="15" fill="#2F5D7C" font-weight="600" ''' + FONT + '''>降水：半环状</text>
  <rect x="0" y="10" width="20" height="14" fill="#9FB894"/><text x="30" y="22" font-size="13.5" ''' + FONT + ''' fill="#3E382E">北、东、南三面湿润</text>
  <rect x="0" y="44" width="20" height="14" fill="#C6B183"/><text x="30" y="56" font-size="13.5" ''' + FONT + ''' fill="#3E382E">向内陆过渡为半干旱</text>
  <rect x="0" y="78" width="20" height="14" fill="#E2CB93"/><text x="30" y="90" font-size="13.5" ''' + FONT + ''' fill="#3E382E">中部干旱</text>
  <rect x="0" y="112" width="20" height="14" fill="#8FAFC0"/><text x="30" y="124" font-size="13.5" ''' + FONT + ''' fill="#3E382E">西南、东南地中海气候</text>
  <text x="0" y="166" font-size="13.5" fill="#6C6558" ''' + FONT + '''>成因：三面环海 + 大分</text>
  <text x="0" y="186" font-size="13.5" fill="#6C6558" ''' + FONT + '''>水岭阻挡 + 副高控制</text>
  <text x="0" y="218" font-size="13.5" fill="#8E3220" ''' + FONT + '''>人口与农业随之“半环”</text>
  <text x="0" y="238" font-size="13.5" fill="#8E3220" ''' + FONT + '''>状”分布在东南沿海</text>
</g>
''', base='d_d09b')

# ---------------------------------------------------------------- 10 美国农业带
D10 = svg('''
<defs>
  <clipPath id="us"><path d="M206,178 L300,166 L382,158 L470,156 L560,160 L622,166 L642,200
    L638,252 L622,302 L600,342 L560,354 L470,358 L380,354 L302,346 L252,332
    L220,302 L204,252 Z"/></clipPath>
</defs>
<g clip-path="url(#us)">
  <rect x="190" y="140" width="470" height="240" fill="#F1EBD9"/>
  <path d="M466,150 L646,158 L644,228 L466,224 Z" fill="#8FB08A" opacity=".48" stroke="#5A4A2A" stroke-width="2" stroke-dasharray="8 5"/>
  <path d="M378,224 L562,224 L558,278 L378,278 Z" fill="#E0C070" opacity=".48" stroke="#5A4A2A" stroke-width="2" stroke-dasharray="8 5"/>
  <path d="M262,224 L378,224 L374,314 L262,308 Z" fill="#D8C59A" opacity=".48" stroke="#5A4A2A" stroke-width="2" stroke-dasharray="8 5"/>
  <path d="M378,278 L590,280 L578,336 L378,334 Z" fill="#C9A9A0" opacity=".48" stroke="#5A4A2A" stroke-width="2" stroke-dasharray="8 5"/>
  <path d="M200,170 L262,170 L262,330 L226,318 L206,268 Z" fill="#B9C2B0" opacity=".48" stroke="#5A4A2A" stroke-width="2" stroke-dasharray="8 5"/>
</g>
<path d="M206,178 L300,166 L382,158 L470,156 L560,160 L622,166 L642,200 L638,252
  L622,302 L600,342 L560,354 L470,358 L380,354 L302,346 L252,332 L220,302 L204,252 Z"
  fill="none" stroke="#8C8069" stroke-width="2.5"/>
<text x="548" y="196" text-anchor="middle" font-size="15" fill="#2F4C36" font-weight="600" ''' + FONT + '''>乳畜带</text>
<text x="468" y="256" text-anchor="middle" font-size="15" fill="#6B5320" font-weight="600" ''' + FONT + '''>玉米带</text>
<text x="318" y="272" text-anchor="middle" font-size="15" fill="#5E4A22" font-weight="600" ''' + FONT + '''>小麦区</text>
<text x="482" y="312" text-anchor="middle" font-size="15" fill="#6E3A33" font-weight="600" ''' + FONT + '''>棉花带</text>
<text x="230" y="248" text-anchor="middle" font-size="13.5" fill="#3F5145" ''' + FONT + '''>西部灌溉</text>
<text x="230" y="266" text-anchor="middle" font-size="13.5" fill="#3F5145" ''' + FONT + '''>农业区</text>
<line x1="200" y1="392" x2="650" y2="392" stroke="#B9AF97" stroke-width="1.6"/>
<text x="200" y="416" font-size="13.5" fill="#6C6558" ''' + FONT + '''>← 太平洋</text>
<text x="650" y="416" text-anchor="end" font-size="13.5" fill="#6C6558" ''' + FONT + '''>大西洋 →</text>
<text x="426" y="452" text-anchor="middle" font-size="14" fill="#3E382E" ''' + FONT + '''>专业化地带 = 自然条件 × 市场距离 × 交通与科技</text>
<g transform="translate(676,120)">
  <rect x="-14" y="-26" width="216" height="248" rx="12" fill="#FFFFFF" opacity=".9" stroke="#D8D2C2"/>
  <text x="0" y="-4" font-size="15" fill="#2F5D7C" font-weight="600" ''' + FONT + '''>五个农业带</text>
  <rect x="0" y="12" width="18" height="13" fill="#8FB08A"/><text x="26" y="23" font-size="13.5" ''' + FONT + ''' fill="#3E382E">乳畜带（东北部）</text>
  <rect x="0" y="44" width="18" height="13" fill="#E0C070"/><text x="26" y="55" font-size="13.5" ''' + FONT + ''' fill="#3E382E">玉米带（中北部）</text>
  <rect x="0" y="76" width="18" height="13" fill="#D8C59A"/><text x="26" y="87" font-size="13.5" ''' + FONT + ''' fill="#3E382E">小麦区（中西部）</text>
  <rect x="0" y="108" width="18" height="13" fill="#C9A9A0"/><text x="26" y="119" font-size="13.5" ''' + FONT + ''' fill="#3E382E">棉花带（南部）</text>
  <rect x="0" y="140" width="18" height="13" fill="#B9C2B0"/><text x="26" y="151" font-size="13.5" ''' + FONT + ''' fill="#3E382E">灌溉农业（西部）</text>
  <text x="0" y="188" font-size="13" fill="#8E3220" ''' + FONT + '''>乳畜带靠市场，玉米带</text>
  <text x="0" y="206" font-size="13" fill="#8E3220" ''' + FONT + '''>靠土壤气候</text>
</g>
''', base='d_d10')

# ---------------------------------------------------------------- 11 南极科考站
D11 = svg('''
<circle cx="430" cy="290" r="238" fill="none" stroke="#CFE0E8" stroke-width="26" opacity=".75"/>
<text x="150" y="72" font-size="15" fill="#2F5D7C" ''' + FONT + '''>南 大 洋</text>
<text x="700" y="500" font-size="15" fill="#2F5D7C" ''' + FONT + '''>南 大 洋</text>
<path d="M300,186 C356,156 424,146 492,158 C552,168 596,200 602,244
  C608,290 590,332 556,362 C520,394 470,410 420,404 C366,398 320,370 296,332
  C274,296 274,250 284,220 C290,204 294,194 300,186 Z"
  fill="#F4F7F8" stroke="#AEBCC6" stroke-width="2.2"/>
<path d="M300,186 C276,172 250,154 228,142 C210,133 200,142 206,155
  C216,174 242,190 266,202 Z" fill="#F4F7F8" stroke="#AEBCC6" stroke-width="2.2"/>
<text x="150" y="130" font-size="13.5" fill="#5A5344" ''' + FONT + '''>南极半岛</text>
<text x="444" y="286" text-anchor="middle" font-size="15" fill="#3E382E" font-weight="600" ''' + FONT + '''>南极洲</text>
<text x="444" y="308" text-anchor="middle" font-size="13" fill="#6C6558" ''' + FONT + '''>98% 冰雪覆盖</text>
<text x="500" y="240" font-size="13.5" fill="#6C6558" ''' + FONT + '''>冰穹 A</text>
<text x="556" y="398" font-size="13.5" fill="#6C6558" ''' + FONT + '''>罗斯海</text>
<text x="264" y="336" font-size="13.5" fill="#6C6558" ''' + FONT + '''>威德尔海</text>
<g fill="#B4472F">
  <circle cx="214" cy="150" r="7"/><circle cx="560" cy="300" r="7"/>
  <circle cx="430" cy="238" r="7"/><circle cx="470" cy="278" r="7"/>
  <circle cx="522" cy="352" r="7"/>
</g>
<text x="654" y="196" font-size="13.5" fill="#6C6558" ''' + FONT + '''>五个考察站</text>
<text x="654" y="218" font-size="13.5" fill="#8E3220" ''' + FONT + '''>沿海 4 站 + 内陆 1 站</text>
''', base='d_d11')
