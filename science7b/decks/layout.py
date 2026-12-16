# -*- coding: utf-8 -*-
"""科学七下统一版面令牌：目录 / 验收入口 / 单课目录共用。

与 common.py 课件内页同一设计系统：纸面 #F6F1E7、白卡 #FFFDF8 圆角 18、
墨色 #2B2620、衬线标题、科学蓝 #2563A8 + 青绿互动色、44px 触控。
"""

PAGE_CSS = """
:root{--paper:#F6F1E7;--card:#FFFDF8;--ink:#2B2620;--mut:#5F574C;--faint:#8A7F70;
 --line:#E3D9C6;--line-soft:#ECE3D2;--sci:#2563A8;--teal:#0E6E7E;--teal2:#16909F;
 --amber:#B97213;--serif:"Songti SC","STSong","Noto Serif CJK SC","SimSun",serif;
 --sans:"PingFang SC","Microsoft YaHei","Noto Sans CJK SC",sans-serif;
 --shadow:0 1px 2px rgba(43,38,32,.04),0 10px 28px rgba(43,38,32,.06);
 --shadow-hover:0 2px 4px rgba(43,38,32,.05),0 18px 42px rgba(37,99,168,.14);}
*{box-sizing:border-box;}
html{scroll-behavior:smooth;}
body{margin:0;min-height:100vh;color:var(--ink);font-family:var(--sans);
 background:radial-gradient(circle at 88% 0%,rgba(37,99,168,.10),transparent 42%),
 radial-gradient(circle at 4% 96%,rgba(185,114,19,.08),transparent 40%),
 linear-gradient(160deg,#FBF7EE,#F6F1E7 54%,#EEF2EC);}
a{color:inherit;}
button,input{-webkit-tap-highlight-color:transparent;}
a:focus-visible,button:focus-visible,input:focus-visible{outline:2px solid var(--teal2);outline-offset:2px;}
.wrap{max-width:1320px;margin:0 auto;padding:34px 40px 70px;}
.crumbs{display:flex;align-items:center;gap:9px;flex-wrap:wrap;font-size:13px;color:var(--faint);
 letter-spacing:.5px;margin-bottom:26px;}
.crumbs .seal{width:34px;height:34px;border-radius:10px;display:grid;place-items:center;color:#fff;
 font-family:var(--serif);font-weight:800;font-size:17px;margin-right:4px;
 background:linear-gradient(140deg,var(--sci),var(--teal2));box-shadow:0 6px 16px rgba(37,99,168,.25);}
.crumbs b{color:var(--ink);font-weight:700;}
.crumbs .sep{opacity:.55;}
.crumbs .here{color:var(--sci);font-weight:700;}
.kick{font-size:13px;letter-spacing:4px;color:var(--sci);font-weight:700;}
h1{font-family:var(--serif);letter-spacing:1px;line-height:1.14;}
h2{font-family:var(--serif);}
footer{margin-top:34px;font-size:13px;color:var(--faint);line-height:1.9;
 border-top:1px dashed var(--line);padding-top:18px;}
@media(max-width:820px){
 .wrap{padding:22px 16px 48px;}
 .crumbs{margin-bottom:18px;font-size:12.5px;}
}
@media(prefers-reduced-motion:reduce){
 *,*:before,*:after{animation-duration:.01ms!important;transition-duration:.01ms!important;scroll-behavior:auto!important;}
}
"""


def crumbs(here):
    return ('<nav class="crumbs" aria-label="面包屑"><span class="seal">科</span>'
            '<b>初中三年</b><span class="sep">/</span><span>科学</span>'
            '<span class="sep">/</span><span>七年级下册</span>'
            f'<span class="sep">/</span><span class="here">{here}</span></nav>')
