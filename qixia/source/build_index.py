# -*- coding: utf-8 -*-
import re,os
BASE=os.path.dirname(os.path.abspath(__file__))
CSS=open(os.path.join(BASE,'theme.css'),encoding='utf-8').read()
U=[
 ('第一单元','隋唐时期：繁荣与开放的时代','Tp0zyLhIPp',[
  ('01','隋朝统一与灭亡','5SESLCQnWp'),('02','唐朝建立与“贞观之治”','O0xLqtfaJe'),
  ('03','“开元盛世”','8I40Yj7r8c'),('04','安史之乱与唐朝衰亡','3DInkRtNKR'),
  ('05','隋唐时期的民族交往与交融','zBmLu0jbS7'),('06','隋唐时期的中外文化交流','MrQylOuBuZ'),
  ('07','隋唐时期的科技与文化','OpSYWa87kj')]),
 ('第二单元','辽宋夏金元时期：民族关系发展和社会变化','2qov49Lwtz',[
  ('08','北宋的政治','FjIHfxqZMD'),('09','辽、西夏与北宋并立','dQ8HLAXVsS'),
  ('10','金与南宋对峙','RLebo8fnjk'),('11','元朝的建立与统一','kix3sqUpjH'),
  ('12','辽宋夏金元时期经济的繁荣','JGnEjr6TyX'),('13','辽宋夏金元时期的对外交流','wpx4YgXgb7'),
  ('14','辽宋夏金元时期的科技与文化','LvROAeeuvg')]),
 ('第三单元','明清时期：统一多民族国家的巩固与发展','OV7vX9YEeK',[
  ('15','明朝的统治','OIAiLFqFO2'),('16','明朝的对外关系','d0mPcoYtIO'),
  ('17','明朝的灭亡和清朝的建立','iZDIUtSr1U'),('18','清朝的边疆治理','oXBCiCeVjF'),
  ('19','清朝君主专制的强化','Dn3mgXOMxZ'),('20','明清时期社会经济的发展','IdbWTTI0dM'),
  ('21','明清时期的科技与文化','UCmy3Knlne'),
  ('22','我国传统节日的起源与传承（活动课）','ibIPY6Q0j6'),
  ('23','学史方法：读懂史料 · 把握史事（学法课）','Ta2Zzlk69t')]),
]
EXTRA='''
html,body{overflow:auto;height:auto}
#viewport{position:static;background:none}
#canvas{position:relative;width:100%;min-width:0;height:auto;transform:none!important;box-shadow:none}
.wrap{max-width:1320px;margin:0 auto;padding:28px 30px 60px}
.hero{padding:26px 0 10px;border-bottom:1px solid var(--line);display:flex;align-items:flex-end;gap:26px;flex-wrap:wrap}
.hero h1{margin:0;font-family:var(--serif);font-size:52px;letter-spacing:1px}
.hero p{margin:0 0 8px;font-size:16px;color:var(--ink2);line-height:1.8;max-width:800px}
.hero .meta{margin-left:auto;display:flex;gap:10px}
.hero .meta div{border:1px solid var(--line);border-radius:10px;padding:8px 14px;text-align:center;background:rgba(255,250,240,.7)}
.hero .meta b{display:block;font-family:var(--num);font-size:24px;color:var(--red)}
.hero .meta span{font-size:12px;color:var(--ink3)}
.vols{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:22px 0 6px}
.vol{border:1px solid var(--line);border-radius:12px;padding:12px 14px;background:rgba(255,250,240,.65)}
.vol.on{border-color:var(--red);box-shadow:0 8px 22px rgba(168,64,45,.12)}
.vol b{font-family:var(--serif);font-size:19px}.vol span{display:block;font-size:12.5px;color:var(--ink3);margin-top:3px}
.vol.dis{opacity:.55}
.unit{margin-top:24px;border:1px solid rgba(122,96,60,.22);border-radius:14px;background:linear-gradient(180deg,rgba(255,251,242,.97),rgba(250,243,230,.93));overflow:hidden}
.uhead{display:flex;align-items:center;gap:16px;padding:16px 20px;border-bottom:1px solid var(--line);background:rgba(242,229,201,.35);flex-wrap:wrap}
.uhead .no{font-family:var(--num);font-size:15px;letter-spacing:2px;color:var(--red)}
.uhead h2{margin:0;font-family:var(--serif);font-size:27px}
.uhead .r{margin-left:4px;display:flex;gap:8px}
.btn{border:1px solid var(--line2);background:#fff;border-radius:9px;padding:8px 14px;font-size:14px;color:var(--ink);text-decoration:none;display:inline-flex;align-items:center;gap:6px}
.btn.primary{background:var(--red);border-color:var(--red);color:#fff}
.btn:hover{transform:translateY(-1px)}
.lessons{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;padding:16px 20px 20px}
.lesson{display:block;text-decoration:none;color:inherit;border:1px solid var(--line);border-radius:10px;padding:12px 14px;background:rgba(255,255,255,.55);transition:.16s}
.lesson:hover{border-color:var(--red);background:#fff;transform:translateY(-2px)}
.lesson b{font-family:var(--num);color:var(--red);margin-right:7px}
.lesson span{font-size:15px;line-height:1.5}
.lesson i{display:block;font-style:normal;font-size:12px;color:var(--ink3);margin-top:5px}
.ph{margin-top:24px;border:1px dashed var(--line2);border-radius:14px;padding:26px;text-align:center;color:var(--ink3);font-size:14.5px;background:rgba(255,250,240,.4)}
@media (max-width:900px){
 .wrap{padding:16px 14px 40px}.hero h1{font-size:34px}.hero .meta{margin-left:0}
 .vols{grid-template-columns:1fr 1fr}.lessons{grid-template-columns:1fr 1fr;padding:12px}
 .uhead h2{font-size:21px}.uhead .r{width:100%;margin-left:0}
}
'''
SCREEN={'第一单元':'11','第二单元':'7','第三单元':'7'}
units=''
for no,name,uid,l in U:
    cells=''.join('<a class="lesson" href="https://aka.doubaocdn.com/s/%s" target="_blank"><b>%s</b><span>%s</span><i>%s</i></a>'%(u,n,t,('5 屏 · 活动课：导入 / 导航 / 节日知识 / 要点 / 检测' if n=='22' else ('5 屏 · 学法课：导入 / 方法地图 / 读史料 / 记史事 / 检测' if n=='23' else '5 屏 · 导入 / 时空 / 核心考点 / 教材要点 / 检测'))) for n,t,u in l)
    units+='''<section class="unit">
  <div class="uhead"><span class="no">%s</span><h2>%s</h2>
    <div class="r"><a class="btn primary" href="https://aka.doubaocdn.com/s/%s" target="_blank">单元课件（%s 屏）</a></div>
  </div>
  <div class="lessons">%s</div>
</section>'''%(no,name,uid,SCREEN.get(no,''),cells)
html='''<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>中国历史 七年级下册 · 课时目录</title><style>%s%s</style></head>
<body><div id="viewport"><div id="canvas">
<header class="nav"><div class="brand"><span class="logo">史</span><div><b>中国历史 · 七年级下册</b><small>23 课时 · 3 单元 · 互动课件</small></div></div>
<nav class="tabs"><button class="on">七下</button></nav>
<div class="pager"><span>2025 春 · 统编版</span></div></header>
<div class="wrap">
 <div class="hero">
  <div><h1>七年级下册 · 课时目录</h1><p>按“册次 → 单元 → 课时”组织。单元表头右侧为单元课件入口（第一单元 11 屏，二、三单元各 7 屏）；每课 5 屏：导入、时空定位、核心考点、教材要点、当堂检测。</p></div>
  <div class="meta"><div><b>23</b><span>课时</span></div><div><b>3</b><span>单元</span></div><div><b>5</b><span>3D 文物</span></div></div>
 </div>
 <div class="vols">
  <div class="vol"><b>七上</b><span>四单元 · 已上线</span></div>
  <div class="vol on"><b>七下</b><span>三单元 · 23 课时</span></div>
  <div class="vol dis"><b>八上</b><span>位置已预留</span></div>
  <div class="vol dis"><b>八下</b><span>位置已预留</span></div>
 </div>
 %s
 <div class="ph">八上、八下两册的位置已经留好，待教材与目录确定后按同一结构接入。</div>
</div>
</div></div></body></html>'''%(CSS,EXTRA,units)
os.makedirs(os.path.join(BASE,'out'),exist_ok=True)
open(os.path.join(BASE,'out','七下课时目录.html'),'w').write(html)
print(len(html))
