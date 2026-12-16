# -*- coding: utf-8 -*-
"""科学七下版面：与仓库已统一的科学七上（science7a/index.html）同一版面，CSS 原样取自七上学科首页，仅补兼容别名。"""

PAGE_CSS = """

:root{--paper:#F6F1E7;--card:#FFFDF8;--ink:#2B2620;--muted:#6B6257;--line:#E3D9C8;
  --accent:#2563A8;--accent-deep:#1D4E82;--accent-soft:#E3EDF7;
  --serif:"Noto Serif CJK SC","Source Han Serif SC","Songti SC",serif;
  --sans:"PingFang SC","Microsoft YaHei","Noto Sans CJK SC",sans-serif;
  --shadow:0 4px 24px rgba(43,38,32,.07),0 1px 3px rgba(43,38,32,.05);}
*{box-sizing:border-box;}
body{margin:0;color:var(--ink);font-family:var(--sans);-webkit-font-smoothing:antialiased;
  background:
    radial-gradient(rgba(43,38,32,.045) 1px,transparent 1.4px) 0 0/22px 22px,
    radial-gradient(circle at 12% 0%,rgba(255,255,255,.75),transparent 34%),
    linear-gradient(180deg,var(--paper),#F1E9D9);}
a{color:inherit;text-decoration:none;}
.topbar{position:sticky;top:0;z-index:20;background:rgba(246,241,231,.9);
  backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);border-bottom:1px solid var(--line);}
.topbar-in{max-width:1100px;margin:0 auto;padding:10px 20px;display:flex;align-items:center;gap:18px;flex-wrap:wrap;}
.brand{display:flex;align-items:center;gap:11px;min-height:44px;}
.seal{width:38px;height:38px;display:grid;place-items:center;border-radius:10px;flex:none;
  background:linear-gradient(150deg,#3A7BC0,var(--accent-deep));color:#FFFDF8;
  font-family:var(--serif);font-size:22px;line-height:1;box-shadow:0 3px 10px rgba(37,99,168,.3);}
.brand b{display:block;font-family:var(--serif);font-size:19px;letter-spacing:2px;line-height:1.1;}
.brand small{display:block;font-size:10px;color:var(--muted);letter-spacing:1.6px;margin-top:3px;}
.crumb{display:flex;align-items:center;gap:7px;font-size:13px;color:var(--muted);}
.crumb a{display:inline-flex;align-items:center;min-height:44px;}
.crumb a:hover{color:var(--accent);}
.crumb i{font-style:normal;color:var(--line);}
.crumb .cur{color:var(--accent);font-weight:700;}
main{max-width:1100px;margin:0 auto;padding:34px 20px 56px;}

/* hero */
.hero{position:relative;overflow:hidden;border-radius:18px;color:#F4F8FC;box-shadow:var(--shadow);
  background:linear-gradient(128deg,var(--accent-deep) 0%,var(--accent) 56%,#4A90C4 100%);
  padding:46px 48px 40px;}
.hero::after{content:"";position:absolute;inset:0;pointer-events:none;
  background:radial-gradient(rgba(255,255,255,.14) 1px,transparent 1.4px) 0 0/22px 22px;}
.hero-in{position:relative;z-index:1;max-width:660px;}
.eyebrow{font-size:12px;letter-spacing:3px;color:#BCD6EE;display:flex;align-items:center;gap:12px;}
.eyebrow::before{content:"";width:34px;height:1px;background:#BCD6EE;}
h1{font-family:var(--serif);font-size:52px;line-height:1.15;letter-spacing:1px;margin:18px 0 14px;font-weight:700;}
h1 em{font-style:normal;color:#FFE1A8;}
.lead{font-size:15px;line-height:1.9;color:#DCE9F5;margin:0 0 26px;}
.hero-acts{display:flex;gap:12px;flex-wrap:wrap;}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:48px;
  border-radius:999px;padding:12px 24px;font-size:15px;font-weight:700;transition:.16s;}
.btn.primary{background:#FFFDF8;color:var(--accent-deep);box-shadow:0 6px 18px rgba(20,50,80,.28);}
.btn.primary:hover{transform:translateY(-1px);}
.btn.ghost{border:1px solid rgba(255,255,255,.55);color:#F4F8FC;background:rgba(255,255,255,.08);}
.btn.ghost:hover{background:rgba(255,255,255,.18);}
.stats{display:flex;gap:10px;flex-wrap:wrap;margin-top:30px;}
.stats span{display:inline-flex;align-items:baseline;gap:7px;border:1px solid rgba(255,255,255,.35);
  background:rgba(255,255,255,.12);border-radius:999px;padding:8px 16px;font-size:13px;color:#EAF2FA;}
.stats b{font-family:Georgia,serif;font-size:20px;line-height:1;color:#fff;}
.hero-icon{position:absolute;z-index:0;right:34px;top:50%;transform:translateY(-50%);
  width:250px;height:250px;opacity:.9;pointer-events:none;}

/* chapter cards：历史首页同款封面卡（科学蓝） */
.chapters{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:24px;}
.chapter{display:flex;flex-direction:column;background:var(--card);border:1px solid var(--line);
  border-radius:18px;overflow:hidden;box-shadow:var(--shadow);min-height:44px;
  transition:transform .18s ease,box-shadow .18s ease;}
.chapter.wide{grid-column:1/-1;}
.thumb{position:relative;flex:none;display:block;}
.thumb img{width:100%;height:196px;object-fit:cover;object-position:center 42%;display:block;}
/* 安全取景：宽幅主体（天平双盘/打印机）完整入画，模糊同图垫底，主体靠右避开左上徽章 */
.thumb.safe{height:196px;overflow:hidden;background:#E9E2D2;}
.thumb.safe img{position:absolute;inset:0;height:100%;}
.thumb.safe img.thumb-bg{object-fit:cover;filter:blur(22px) brightness(.94);transform:scale(1.15);}
.thumb.safe img.thumb-fg{object-fit:contain;object-position:right center;}
/* 五章全宽卡：加高取景框，打印机整图完整入画居中放大，不再偏右偏小/裁顶 */
.chapter.wide .thumb.safe{height:300px;}
.chapter.wide .thumb.safe img.thumb-fg{object-position:center;}
.thumb::after{content:"";position:absolute;inset:0;pointer-events:none;
  background:linear-gradient(180deg,transparent 55%,rgba(18,38,58,.38));}
.badge{position:absolute;z-index:1;left:16px;top:16px;display:inline-flex;align-items:center;gap:7px;
  border-radius:999px;padding:6px 14px;background:var(--accent);color:#fff;font-size:12.5px;font-weight:700;
  letter-spacing:1px;box-shadow:0 6px 16px rgba(29,78,130,.35);}
.badge b{font-family:Georgia,"Times New Roman",serif;font-size:15px;}
.body{display:flex;flex-direction:column;flex:1;padding:20px 24px 22px;}
.body h2{font-family:var(--serif);font-size:24px;line-height:1.35;letter-spacing:.5px;margin:0 0 6px;}
.body .desc{color:var(--muted);font-size:14px;line-height:1.75;margin:0;}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px;}
.chip{font-size:12px;border-radius:999px;padding:5px 12px;color:var(--accent);
  background:rgba(37,99,168,.09);border:1px solid rgba(37,99,168,.22);}
.enter{margin-top:auto;padding-top:18px;}
.btn-unit{display:inline-flex;align-items:center;gap:8px;min-height:44px;border-radius:999px;
  padding:11px 22px;font-size:14.5px;font-weight:700;background:var(--accent);color:#fff;
  transition:transform .18s ease,box-shadow .18s ease;}
.btn-unit .arr{transition:transform .18s ease;}
@media (hover:hover) and (min-width:769px){
.chapter:hover{transform:translateY(-2px);box-shadow:0 18px 38px rgba(60,45,20,.16);}
.chapter:hover .btn-unit{box-shadow:0 8px 20px rgba(37,99,168,.30);}
.chapter:hover .btn-unit .arr{transform:translateX(3px);}
}
.lessons{list-style:none;margin:16px 0 0;padding:6px 0 0;border-top:1px solid var(--line);}
.lessons li+li{border-top:1px dashed var(--line);}
.lessons a{display:flex;align-items:center;gap:13px;min-height:52px;padding:8px 10px;
  border-radius:12px;transition:.15s;}
.lessons a:hover{background:var(--accent-soft);}
.code{flex:none;min-width:44px;text-align:center;background:var(--paper);border:1px solid var(--line);
  color:var(--accent);border-radius:999px;padding:4px 10px;font-family:Georgia,serif;
  font-size:13.5px;font-weight:700;}
.lessons .t{font-size:15.5px;font-weight:600;letter-spacing:.3px;}
.lessons .arrow{margin-left:auto;color:var(--muted);font-size:16px;flex:none;}
.lessons a:hover .arrow{color:var(--accent);}

/* 学期结构：已上线 + 预留（同历史首页 reserve 样式，科学蓝配色） */
.sec-head{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap;margin:34px 0 0}
.sec-head h2{font-family:var(--serif);font-size:26px;letter-spacing:1px;margin:0}
.sec-head .tag{font-size:12px;font-weight:700;letter-spacing:1px;border-radius:999px;padding:5px 12px;color:#fff;background:var(--accent)}
.sec-head .tag.soon{color:var(--muted);background:rgba(107,98,87,.12);border:1px dashed #B9AB93}
.sec-head p{margin:0;color:var(--muted);font-size:13.5px}
.reserve-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:20px}
.soon-card{border:1.5px dashed #B9AB93;border-radius:18px;background:rgba(255,253,248,.55);box-shadow:none;color:var(--muted);overflow:hidden;display:flex;flex-direction:column}
.soon-thumb{height:120px;display:grid;place-items:center;position:relative;overflow:hidden;background:linear-gradient(135deg,rgba(37,99,168,.10),rgba(107,98,87,.14))}
.soon-thumb .glyph2{font-family:var(--serif);font-size:46px;font-weight:700;letter-spacing:4px;color:rgba(107,98,87,.30);line-height:1}
.soon-badge{position:absolute;left:14px;top:12px;font-size:12px;font-weight:700;letter-spacing:1px;color:#FFFDF8;background:#8A7E6B;border-radius:999px;padding:5px 12px}
.soon-body{padding:20px 24px 22px;display:flex;flex-direction:column;flex:1}
.soon-body h3{font-family:var(--serif);font-size:22px;margin:0 0 8px;color:var(--muted)}
.soon-body .desc{margin:0 0 14px;font-size:14px;line-height:1.7}
.soon-chips{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:18px}
.soon-chips .chip{font-size:12px;color:var(--muted);background:rgba(107,98,87,.08);border:1px solid rgba(107,98,87,.22);border-radius:999px;padding:4px 11px}
.btn-soon{margin-top:auto;display:inline-flex;align-items:center;justify-content:center;min-height:44px;border-radius:999px;padding:10px 22px;font-size:14px;font-weight:700;background:transparent;color:var(--muted);border:1.5px dashed #B9AB93;cursor:default}

.foot{margin-top:30px;padding-top:18px;border-top:1px solid var(--line);
  display:flex;gap:14px;flex-wrap:wrap;align-items:center;justify-content:space-between;
  color:var(--muted);font-size:13px;line-height:1.7;}
.foot a{display:inline-flex;align-items:center;min-height:44px;color:var(--accent);font-weight:700;}
.foot a:hover{text-decoration:underline;}

@media (max-width:768px){
  main{padding:20px 14px 42px;}
  .topbar-in{padding:8px 14px;gap:10px;}
  .hero{padding:32px 22px 30px;}
  .hero-icon{width:150px;height:150px;right:-28px;top:64px;opacity:.45;}
  h1{font-size:36px;}
  .lead{font-size:14.5px;}
  .hero-acts .btn{flex:1 1 100%;min-height:50px;}
  .chapters{grid-template-columns:1fr;gap:16px;margin-top:18px;}
  .thumb img{height:176px;}
  .thumb.safe{height:176px;}
  .chapter.wide .thumb.safe{height:240px;}
  .body{padding:18px 20px 20px;}
  .btn-unit{width:100%;justify-content:center;min-height:48px;}
  .lessons a{min-height:54px;padding:9px 8px;}
  .lessons .t{font-size:15px;}
  .sec-head{margin-top:26px}.sec-head h2{font-size:22px}
  .reserve-grid{grid-template-columns:1fr;gap:16px;margin-top:18px}
  .btn-soon{width:100%;min-height:48px}
}

/* 兼容别名（值=七上令牌） */
:root{--mut:#6B6257;--faint:#8A7E6B;--line-soft:#E3D9C8;--sci:#2563A8;--teal:#1D4E82;--teal2:#2563A8;--amber:#B97213;--shadow-hover:0 18px 38px rgba(60,45,20,.16);}
.wrap{max-width:1100px;margin:0 auto;padding:34px 20px 56px;}
.kick{font-size:12px;letter-spacing:3px;color:#2563A8;font-weight:700;}
footer{margin-top:30px;padding-top:18px;border-top:1px solid var(--line);color:var(--muted);font-size:13px;line-height:1.7;}
@media(max-width:768px){.wrap{padding:20px 14px 42px;}}
@media(prefers-reduced-motion:reduce){*,*:before,*:after{animation-duration:.01ms!important;transition-duration:.01ms!important;}}
"""


def crumbs(here):
    """七上同款顶栏：brand + 面包屑 门户/科学/当前。"""
    return ('<header class="topbar"><div class="topbar-in">'
            '<a class="brand" href="../"><span class="seal">科</span><span><b>初中三年</b>'
            '<small>科学 · 七年级下册（浙教版）</small></span></a>'
            '<nav class="crumb" aria-label="面包屑"><a href="../">门户</a><i>/</i>'
            '<a href="index.html">科学</a><i>/</i><span class="cur">' + here + '</span></nav>'
            '</div></header>')
