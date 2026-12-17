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
<!-- 按底图 lon90-144 lat-12-29 真实经纬度：航线沿海峡水道，不穿陆，无椭圆团块 -->
<path d="M17,303 L67,304 L117,313 L158,332 L192,348 L230,365 L258,342 L300,303 L350,250 L400,198 L467,145 L550,92 L667,66 L833,66" fill="none" stroke="#B4472F" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" opacity=".92"/>
<path d="M533,26 L483,92 L433,158 L367,224 L300,290 L258,342 L230,365" fill="none" stroke="#B4472F" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" opacity=".92"/>
<path d="M230,365 L250,382 L275,408 L300,441 L333,464 L400,474 L500,487 L633,500" fill="none" stroke="#B4472F" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" opacity=".92"/>
<circle cx="230" cy="365" r="9" fill="#B4472F"/><circle cx="230" cy="365" r="16" fill="none" stroke="#B4472F" stroke-width="2" opacity=".55"/>
<text x="150" y="366" text-anchor="middle" font-size="14.5" fill="#8E3220" font-weight="600" ''' + FONT + '''>马六甲海峡</text>
<text x="275" y="398" text-anchor="middle" font-size="13" fill="#8E3220" ''' + FONT + '''>新加坡</text>
<text x="183" y="158" text-anchor="middle" font-size="15.5" fill="#4A4437" font-weight="600" ''' + FONT + '''>中南半岛</text>
<text x="205" y="306" text-anchor="middle" font-size="13.5" fill="#4A4437" ''' + FONT + '''>马来半岛</text>
<text x="175" y="406" text-anchor="middle" font-size="13.5" fill="#4A4437" ''' + FONT + '''>苏门答腊岛</text>
<text x="400" y="362" text-anchor="middle" font-size="14" fill="#4A4437" font-weight="600" ''' + FONT + '''>加里曼丹岛</text>
<text x="333" y="495" text-anchor="middle" font-size="13.5" fill="#4A4437" ''' + FONT + '''>爪哇岛</text>
<text x="533" y="198" text-anchor="middle" font-size="14" fill="#4A4437" ''' + FONT + '''>菲律宾群岛</text>
<text x="50" y="250" text-anchor="middle" font-size="17" fill="#2F5D7C" font-weight="600" ''' + FONT + '''>印度洋</text>
<text x="800" y="198" text-anchor="middle" font-size="17" fill="#2F5D7C" font-weight="600" ''' + FONT + '''>太平洋</text>
<text x="408" y="178" text-anchor="middle" font-size="15" fill="#2F5D7C" ''' + FONT + '''>南海</text>
<text x="800" y="487" text-anchor="middle" font-size="15" fill="#2F5D7C" ''' + FONT + '''>大洋洲</text>
<g transform="translate(652,442)">
  <rect x="-12" y="-24" width="228" height="104" rx="10" fill="#FFFFFF" opacity=".9" stroke="#D8D2C2"/>
  <line x1="0" y1="-6" x2="22" y2="-6" stroke="#B4472F" stroke-width="4"/>
  <text x="30" y="-1" font-size="13.5" fill="#6C6558" ''' + FONT + '''>东西向主航道（经马六甲）</text>
  <line x1="0" y1="20" x2="22" y2="20" stroke="#B4472F" stroke-width="4"/>
  <text x="30" y="25" font-size="13.5" fill="#6C6558" ''' + FONT + '''>南北向航道（南海—爪哇海）</text>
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
# 参考单课图 map_usa 做法：按底图 lon-127..-65 lat23..51 真实经纬度落点，
# 半透明多边形+深色边界，地形透出；无不透明矩形团块，农业带为示意范围。
D10 = svg('''
<defs>
  <pattern id="cot" width="9" height="9" patternUnits="userSpaceOnUse">
    <circle cx="2" cy="2" r="1.5" fill="#6E5F45" opacity=".8"/></pattern>
</defs>
<polygon points="44,77 145,77 232,116 261,193 232,289 189,357 102,328 58,251 44,154" fill="#7FA88A" fill-opacity=".55" stroke="#3E5F4A" stroke-width="3.2" stroke-linejoin="round" stroke-dasharray="8 5"/>
<polygon points="218,39 435,39 443,106 334,116 232,87" fill="#D98A2B" fill-opacity=".68" stroke="#8A5410" stroke-width="3.4" stroke-linejoin="round"/>
<polygon points="334,222 450,216 457,309 406,338 341,318 327,270" fill="#D98A2B" fill-opacity=".68" stroke="#8A5410" stroke-width="3.4" stroke-linejoin="round"/>
<polygon points="421,145 523,139 624,164 675,193 668,241 595,255 508,247 435,222 414,183" fill="#F0B90B" fill-opacity=".70" stroke="#9C6E00" stroke-width="3.4" stroke-linejoin="round"/>
<polygon points="494,68 581,58 653,87 740,106 856,87 856,145 769,183 682,174 595,145 523,125 494,106" fill="#3E92CC" fill-opacity=".62" stroke="#17557F" stroke-width="3.4" stroke-linejoin="round"/>
<polygon points="363,328 479,299 595,305 697,299 733,328 697,366 610,390 508,395 421,415 370,376" fill="#D8C7A8" fill-opacity=".72" stroke="#6E5F45" stroke-width="3.4" stroke-linejoin="round"/>
<polygon points="363,328 479,299 595,305 697,299 733,328 697,366 610,390 508,395 421,415 370,376" fill="url(#cot)" stroke="none"/>
<text x="697" y="126" text-anchor="middle" font-size="21" fill="#0B3A5C" font-weight="700" ''' + FONT + '''>乳畜带</text>
<text x="544" y="203" text-anchor="middle" font-size="21" fill="#5C4200" font-weight="700" ''' + FONT + '''>玉米带</text>
<text x="334" y="79" text-anchor="middle" font-size="17.5" fill="#5C3A0E" font-weight="700" ''' + FONT + '''>小麦区</text>
<text x="392" y="280" text-anchor="middle" font-size="17.5" fill="#5C3A0E" font-weight="700" ''' + FONT + '''>小麦区</text>
<text x="566" y="361" text-anchor="middle" font-size="21" fill="#453B2A" font-weight="700" ''' + FONT + '''>棉花带</text>
<text x="152" y="204" text-anchor="middle" font-size="15.5" fill="#26402F" font-weight="700" ''' + FONT + '''>西部高原山地</text>
<text x="152" y="226" text-anchor="middle" font-size="14.5" fill="#26402F" font-weight="600" ''' + FONT + '''>畜牧和灌溉农业</text>
<text x="624" y="86" text-anchor="middle" font-size="13.5" fill="#1C4E79" ''' + FONT + '''>五大湖</text>
<text x="52" y="392" text-anchor="middle" font-size="15" fill="#1C4E79" font-style="italic" ''' + FONT + '''>太平洋</text>
<text x="838" y="392" text-anchor="middle" font-size="15" fill="#1C4E79" font-style="italic" ''' + FONT + '''>大西洋</text>
<text x="537" y="478" text-anchor="middle" font-size="14" fill="#1C4E79" font-style="italic" ''' + FONT + '''>墨西哥湾</text>
<g transform="translate(24,486)">
  <rect x="0" y="0" width="852" height="40" rx="10" fill="#FFFFFF" opacity=".88" stroke="#D8D2C2"/>
  <text x="426" y="26" text-anchor="middle" font-size="14.5" fill="#3E382E" ''' + FONT + '''>农业带为示意范围 · 专业化地带 = 自然条件 × 市场距离 × 交通与科技</text>
</g>
''', base='d_d10')

# ---------------------------------------------------------------- 11 南极科考站
# 底图 base_d_d11.jpg = 南极等距方位投影真实海岸线（tools/make_polar_d11.py，
# 中心南极点 SVG(450,270)，r=(90+lat)*250/30，0°经线向上、90°E向右）。
# 站址真实坐标投影：长城(252,151) 中山(617,229) 昆仑(528,252) 泰山(581,240) 秦岭(485,391)
D11 = svg("""
<text x="120" y="80" font-size="16" font-weight="700" fill="#FFFFFF" FONTATTR>南冰洋</text>
<text x="740" y="480" font-size="16" font-weight="700" fill="#FFFFFF" FONTATTR>南冰洋</text>
<text x="215" y="205" font-size="14" font-weight="700" fill="#16303F" FONTATTR>南极半岛</text>
<text x="450" y="266" text-anchor="middle" font-size="15" font-weight="700" fill="#16303F" FONTATTR>南极点</text>
<text x="450" y="292" text-anchor="middle" font-size="13" fill="#3E5A6B" FONTATTR>南极洲 · 98%冰雪覆盖</text>
<text x="330" y="150" font-size="13.5" font-weight="700" fill="#FFFFFF" FONTATTR>威德尔海</text>
<text x="500" y="430" font-size="13.5" font-weight="700" fill="#FFFFFF" FONTATTR>罗斯海</text>
<text x="450" y="42" text-anchor="middle" font-size="13" fill="#FFFFFF" FONTATTR>0°经线</text>
<text x="716" y="274" font-size="13" fill="#FFFFFF" FONTATTR>90°E</text>
<g font-size="14" font-weight="700" fill="#7A1F10">
  <circle cx="252" cy="151" r="7" fill="#D63A2F" stroke="#FFFFFF" stroke-width="2.5"/><text x="196" y="140" FONTATTR>长城站</text>
  <circle cx="617" cy="229" r="7" fill="#D63A2F" stroke="#FFFFFF" stroke-width="2.5"/><text x="632" y="224" FONTATTR>中山站</text>
  <circle cx="528" cy="252" r="7" fill="#D63A2F" stroke="#FFFFFF" stroke-width="2.5"/><text x="540" y="268" FONTATTR>昆仑站·冰穹A</text>
  <circle cx="581" cy="240" r="7" fill="#D63A2F" stroke="#FFFFFF" stroke-width="2.5"/><text x="560" y="222" FONTATTR>泰山站</text>
  <circle cx="485" cy="391" r="7" fill="#D63A2F" stroke="#FFFFFF" stroke-width="2.5"/><text x="500" y="396" FONTATTR>秦岭站</text>
</g>
<g transform="translate(24,486)"><rect width="852" height="40" rx="10" fill="#FFFFFF" opacity=".92"/>
<text x="426" y="26" text-anchor="middle" font-size="14.5" font-weight="700" fill="#16303F" FONTATTR>南极等距方位投影 · 真实海岸线 · 五站按真实经纬度落点（沿海4站+内陆1站）</text></g>
""".replace("FONTATTR", FONT), base='d_d11')
