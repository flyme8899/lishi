# -*- coding: utf-8 -*-
"""三单元封面：程序化原创示意画（非文物/原画复刻），3:2 安全取景，徽章不压图。"""

def _sky(uid, c1, c2):
    return (f'<defs><linearGradient id="{uid}s" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
            f'<linearGradient id="{uid}w" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="#7FB3B0"/><stop offset="1" stop-color="#3E7C7B"/></linearGradient></defs>'
            f'<rect width="1200" height="800" fill="url(#{uid}s)"/>')

def cover1():
    # 赵州桥 + 远山 + 河面（示意）
    voussoirs = ""
    import math
    for i in range(28):
        a = math.pi * (i + .5) / 28
        x, y = 600 + 330 * math.cos(a), 560 - 250 * math.sin(a)
        x2, y2 = 600 + 385 * math.cos(a), 560 - 300 * math.sin(a)
        voussoirs += f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="#8A7A63" stroke-width="3"/>'
    rails = "".join(f'<rect x="{215+i*52}" y="{318-abs(i-7.5)*7:.0f}" width="10" height="34" rx="4" fill="#9A8871"/>' for i in range(16))
    return f'''<svg viewBox="0 0 1200 800" role="img" aria-label="赵州桥示意封面">
{_sky("c1","#F3DFC0","#E8C9A0")}
<circle cx="985" cy="130" r="62" fill="#E8A34C" opacity=".85"/>
<path d="M0 430 L210 300 L390 415 L560 320 L760 430 L940 330 L1200 445 L1200 800 L0 800Z" fill="#9DB08A" opacity=".55"/>
<path d="M0 500 L260 405 L520 495 L820 410 L1200 510 L1200 800 L0 800Z" fill="#7E9470" opacity=".6"/>
<rect y="560" width="1200" height="240" fill="url(#c1w)"/>
<g stroke="#DCEEEA" stroke-width="5" stroke-linecap="round" opacity=".7">
<path d="M80 640 q60-16 120 0 t120 0"/><path d="M760 700 q60-16 120 0 t120 0"/>
<path d="M300 740 q60-16 120 0 t120 0"/></g>
<path d="M170 560 A430 300 0 0 1 1030 560 L1030 600 L170 600Z" fill="#D8C6A8"/>
<path d="M270 560 A330 250 0 0 1 930 560Z" fill="url(#c1w)"/>
{voussoirs}
<circle cx="330" cy="470" r="42" fill="url(#c1w)" stroke="#B49B78" stroke-width="10"/>
<circle cx="870" cy="470" r="42" fill="url(#c1w)" stroke="#B49B78" stroke-width="10"/>
<circle cx="445" cy="408" r="26" fill="#F3DFC0" stroke="#B49B78" stroke-width="8"/>
<circle cx="755" cy="408" r="26" fill="#F3DFC0" stroke="#B49B78" stroke-width="8"/>
<path d="M180 372 Q600 268 1020 372 L1020 398 Q600 298 180 398Z" fill="#C9B28C"/>
{rails}
<path d="M180 366 Q600 260 1020 366" fill="none" stroke="#8A7A63" stroke-width="9"/>
<g fill="#5C7350"><path d="M96 560 l26-88 26 88z"/><path d="M1052 560 l26-88 26 88z"/>
<path d="M140 560 l20-64 20 64z"/><path d="M1012 560 l20-64 20 64z"/></g>
<text x="60" y="96" font-family="serif" font-size="54" font-weight="700" fill="#7A2A1E">隋唐</text>
<text x="62" y="140" font-size="25" fill="#6B4A2E">繁荣与开放 · 赵州桥敞肩拱（示意）</text>
</svg>'''

def cover2():
    houses = ""
    for i, (x, w, h, c) in enumerate([(90,150,120,"#E4D3B2"),(270,120,95,"#DCC7A4"),(700,140,110,"#E4D3B2"),(870,160,130,"#D8C09A")]):
        houses += (f'<rect x="{x}" y="{470-h}" width="{w}" height="{h}" fill="{c}" stroke="#A98F68" stroke-width="3"/>'
                   f'<path d="M{x-16} {470-h} L{x+w/2} {470-h-58} L{x+w+16} {470-h}Z" fill="#5A4632"/>'
                   f'<rect x="{x+w/2-16}" y="{470-62}" width="32" height="62" fill="#6B4A2E"/>')
    types = ""
    chars = "活字印刷文明"
    for r in range(3):
        for c in range(6):
            x, y = 455 + c * 48, 520 + r * 48
            types += (f'<rect x="{x}" y="{y}" width="40" height="40" rx="5" fill="#3E2E20"/>'
                      f'<text x="{x+20}" y="{y+29}" text-anchor="middle" font-size="24" fill="#F3E5C8" font-family="serif">{chars[(r*6+c)%6]}</text>')
    return f'''<svg viewBox="0 0 1200 800" role="img" aria-label="活字与市井示意封面">
{_sky("c2","#F6E7C8","#EFD3A8")}
<circle cx="1075" cy="118" r="54" fill="#E8A34C" opacity=".8"/>
<path d="M0 470 L1200 470 L1200 800 L0 800Z" fill="#C9B28C"/>
<path d="M0 620 Q300 580 620 620 T1200 610 L1200 800 L0 800Z" fill="url(#c2w)"/>
{houses}
<path d="M400 470 Q600 385 800 470" fill="none" stroke="#8A6A44" stroke-width="20"/>
<path d="M430 470 Q600 405 770 470" fill="none" stroke="#6B4A2E" stroke-width="7"/>
<g stroke="#5A4632" stroke-width="6"><line x1="520" y1="428" x2="520" y2="470"/><line x1="600" y1="415" x2="600" y2="470"/><line x1="680" y1="428" x2="680" y2="470"/></g>
<rect x="425" y="500" width="330" height="180" rx="12" fill="#8A6A44"/>
{types}
<g font-size="23" fill="#7A2A1E"><circle cx="330" cy="560" r="17" fill="#E8C39A"/><path d="M312 640 q18-66 36 0z" fill="#7A4A6B"/>
<circle cx="880" cy="560" r="17" fill="#E8C39A"/><path d="M862 640 q18-66 36 0z" fill="#2E6B6B"/></g>
<text x="60" y="96" font-family="serif" font-size="54" font-weight="700" fill="#7A2A1E">辽宋夏金元</text>
<text x="62" y="140" font-size="25" fill="#6B4A2E">民族交融与社会变化 · 活字版（示意）</text>
</svg>'''

def cover3():
    roofs = ""
    for (x, y, w) in [(470,300,260),(440,390,320),(405,490,390)]:
        roofs += (f'<path d="M{x} {y} L600 {y-64} L{x+w} {y} L{x+w-34} {y+16} L{x+34} {y+16}Z" fill="#C9862E"/>'
                  f'<rect x="{x+34}" y="{y+16}" width="{w-68}" height="58" fill="#A63A2C"/>'
                  f'<g fill="#F3E5C8">' + "".join(f'<rect x="{x+58+i*44}" y="{y+30}" width="24" height="34"/>' for i in range(int((w-120)//44))) + '</g>')
    return f'''<svg viewBox="0 0 1200 800" role="img" aria-label="北京城中轴线示意封面">
{_sky("c3","#F3DFC0","#EAC9A2")}
<circle cx="1020" cy="118" r="56" fill="#E8A34C" opacity=".85"/>
<path d="M0 520 L300 440 L520 510 L820 435 L1200 525 L1200 800 L0 800Z" fill="#93A87E" opacity=".55"/>
<rect x="150" y="600" width="900" height="130" fill="#D8C6A8"/>
<rect x="150" y="600" width="900" height="26" fill="#B49B78"/>
<g fill="#8A7A63">{''.join(f'<rect x="{170+i*58}" y="572" width="30" height="30"/>' for i in range(15))}</g>
<rect x="255" y="505" width="690" height="100" fill="#C4AC84"/>
<rect x="340" y="425" width="520" height="85" fill="#D0B992"/>
{roofs}
<line x1="600" y1="150" x2="600" y2="760" stroke="#B23A2E" stroke-width="5" stroke-dasharray="14 10"/>
<circle cx="600" cy="205" r="15" fill="#B23A2E"/>
<path d="M90 730 q40-90 84 0z" fill="#5C7350"/><path d="M1026 730 q40-90 84 0z" fill="#5C7350"/>
<g><path d="M120 640 l90 0 l-16 34 l-58 0z" fill="#6B4A2E"/><rect x="158" y="560" width="7" height="82" fill="#5A4632"/>
<path d="M165 562 q52 26 0 62z" fill="#F6EEDC"/></g>
<text x="60" y="96" font-family="serif" font-size="54" font-weight="700" fill="#7A2A1E">明清</text>
<text x="62" y="140" font-size="25" fill="#6B4A2E">统一多民族国家巩固 · 北京城中轴线（示意）</text>
</svg>'''

COVERS = {1: cover1, 2: cover2, 3: cover3}
