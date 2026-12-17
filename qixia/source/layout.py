# -*- coding: utf-8 -*-
"""统一版面：对齐 main 历史七上学科首页 + 科学/地理七下课件壳规格。
纸面 #F6F1E7 / 白卡 #FFFDF8 圆角18 / 墨 #2B2620 / 历史红 #B23A2E / 衬线标题。
课件导航：78px 高、标题 17.3px 字距1.6、页签 16.2px padding9x16 圆角999 gap6、pager 44px。
面包屑 44px 占位顶栏。"""
CSS = r"""
:root{--paper:#F6F1E7;--card:#FFFDF8;--ink:#2B2620;--muted:#6B6257;--line:#E3D9C8;
--c:#B23A2E;--c2:#D96A4A;--gold:#B8862E;
--serif:"Noto Serif SC","Noto Serif CJK SC","Songti SC",serif;
--sans:"Noto Sans SC","Noto Sans CJK SC","PingFang SC","Microsoft YaHei",sans-serif;
--shadow:0 10px 30px rgba(60,45,20,.10)}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;color:var(--ink);font-family:var(--sans);-webkit-font-smoothing:antialiased;
background-color:var(--paper);
background-image:radial-gradient(rgba(120,95,55,.10) 1px,transparent 1.4px),
linear-gradient(rgba(120,95,55,.035) 1px,transparent 1px),
linear-gradient(90deg,rgba(120,95,55,.035) 1px,transparent 1px);
background-size:22px 22px,44px 44px,44px 44px}
a{color:inherit;text-decoration:none}
:focus-visible{outline:2px solid var(--c);outline-offset:2px;border-radius:6px}
.topbar{position:sticky;top:0;z-index:30;height:44px;display:flex;align-items:center;gap:10px;
padding:0 22px;background:rgba(246,241,231,.88);backdrop-filter:blur(10px);
border-bottom:1px solid var(--line);font-size:13px;color:var(--muted);white-space:nowrap;overflow:hidden}
.brand{font-family:var(--serif);font-weight:700;font-size:16px;letter-spacing:2px;color:var(--ink);
display:inline-flex;align-items:center;gap:8px;min-height:44px;flex:none}
.brand i{width:8px;height:8px;border-radius:50%;background:var(--c)}
.crumb{display:flex;align-items:center;gap:8px;min-width:0}
.crumb a{display:inline-flex;align-items:center;min-height:44px}.crumb a:hover{color:var(--c)}
.crumb .sep{color:#C9BBA0}.crumb .cur{color:var(--c);font-weight:700}
.wrap{max-width:1080px;margin:0 auto;padding:36px 22px 20px}
.hero{position:relative;overflow:hidden;border-radius:18px;color:#FFF6E8;
background:linear-gradient(120deg,#8E2B20,var(--c) 55%,var(--c2));
box-shadow:0 16px 38px rgba(150,45,30,.28);padding:44px 48px 38px}
.hero .glyph{position:absolute;right:26px;top:50%;transform:translateY(-50%);
font-family:var(--serif);font-size:170px;font-weight:700;line-height:1;color:rgba(255,246,232,.16)}
.hero .eyebrow{font-size:12px;letter-spacing:4px;opacity:.88}
.hero h1{font-family:var(--serif);font-size:52px;line-height:1.12;letter-spacing:3px;margin:6px 0 0}
.hero p{position:relative;margin:18px 0 0;font-size:15px;line-height:1.9;opacity:.94;max-width:640px}
.stats{position:relative;display:flex;flex-wrap:wrap;gap:10px;margin-top:26px}
.stat{display:inline-flex;align-items:center;gap:8px;border-radius:999px;padding:8px 16px;
background:rgba(255,246,232,.14);border:1px solid rgba(255,246,232,.35);font-size:13px}
.stat b{font-family:Georgia,serif;font-size:19px;line-height:1}
.sec-head{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap;margin:34px 0 0}
.sec-head h2{font-family:var(--serif);font-size:26px;letter-spacing:1px;margin:0}
.sec-head .tag{font-size:12px;font-weight:700;letter-spacing:1px;border-radius:999px;padding:5px 12px;color:#fff;background:var(--c)}
.sec-head .tag.soon{color:var(--muted);background:rgba(107,98,87,.12);border:1px dashed #B9AB93}
.sec-head p{margin:0;color:var(--muted);font-size:13.5px}
.grid{display:grid;grid-template-columns:repeat(2,1fr);gap:20px;margin-top:24px}
.grid.reserve{grid-template-columns:repeat(2,1fr)}
.card{display:flex;flex-direction:column;background:var(--card);border:1px solid var(--line);
border-radius:18px;overflow:hidden;box-shadow:var(--shadow)}
.card.wide{grid-column:1/-1;flex-direction:row}
.card.wide .thumb-fig{flex:0 0 44%;align-self:flex-start}
.card.wide .thumb{flex:none}
.card.wide .lessons{display:grid;grid-template-columns:1fr 1fr;column-gap:20px}
.card.wide .body{min-width:0}
.nowrap{white-space:nowrap}
.thumb-fig{margin:0;display:flex;flex-direction:column;flex:none}
.cover-cap{display:flex;flex-wrap:wrap;gap:2px 12px;justify-content:space-between;
padding:8px 16px;font-size:12px;color:var(--muted);background:#fff;line-height:1.55;
border-bottom:1px solid var(--line)}
.cover-cap b{color:var(--ink);font-family:var(--serif);font-size:12.5px;font-weight:700}
.thumb{position:relative;flex:none;background:#EFE6D2}
.thumb svg{display:block;width:100%;height:auto}
.thumb img{display:block;width:100%;aspect-ratio:3/2;object-fit:cover}
/* 宽卡封面保持 3:2 全幅取景，不拉满卡高做竖裁（竖裁只剩局部、主体不可辨） */
.card.wide .thumb img{height:auto;aspect-ratio:3/2;object-position:50% 42%}
.lesson-photo{max-width:960px;margin:22px auto 0;border-radius:14px;overflow:hidden;border:1px solid var(--line);background:#EFE6D2}
.lesson-photo img{display:block;width:100%;aspect-ratio:3/2;max-height:52vh;object-fit:cover}
.lesson-photo figcaption{display:flex;flex-wrap:wrap;gap:4px 14px;justify-content:space-between;
padding:10px 16px;font-size:13px;color:var(--muted);background:#fff;line-height:1.6}
.lesson-photo figcaption b{color:var(--ink);font-family:var(--serif);font-size:14.5px}
.coverbox img{display:block;width:100%;aspect-ratio:3/2;max-height:min(52vh,560px);object-fit:cover;object-position:50% 42%}
.cover-credit{max-width:840px;margin:8px auto 0;font-size:12px;color:var(--muted);text-align:right}
.body{display:flex;flex-direction:column;flex:1;padding:20px 24px 22px}
.badge{display:inline-flex;align-self:flex-start;align-items:center;gap:7px;border-radius:999px;
padding:6px 14px;background:var(--c);color:#fff;font-size:12.5px;font-weight:700;letter-spacing:1px;margin-bottom:12px}
.badge b{font-family:Georgia,serif;font-size:15px}
.body h2{font-family:var(--serif);font-size:24px;line-height:1.35;margin:0 0 6px}
.body .desc{color:var(--muted);font-size:14px;line-height:1.75;margin:0}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.chip{font-size:12px;border-radius:999px;padding:5px 12px;color:var(--c);
background:rgba(178,58,46,.09);border:1px solid rgba(178,58,46,.22)}
.lessons{margin-top:16px;border-top:1px solid var(--line)}
.lessons a{display:flex;align-items:center;gap:12px;min-height:48px;padding:8px 4px;
border-bottom:1px solid var(--line);font-size:14.5px}
.lessons a:hover{color:var(--c)}
.lessons .code{font-family:Georgia,serif;font-weight:700;color:var(--c);flex:none;width:34px}
.lessons .arr{margin-left:auto;color:#C9BBA0}
.enter{margin-top:auto;padding-top:18px}
.btn{display:inline-flex;align-items:center;gap:8px;min-height:48px;border-radius:999px;
padding:11px 22px;font-size:14.5px;font-weight:700;background:var(--c);color:#fff;border:0;cursor:pointer}
.card.soon{border-style:dashed;border-color:#CBBFA5;background:rgba(255,253,248,.55);box-shadow:none;color:var(--muted)}
.card.soon .thumb-soon{height:120px;display:grid;place-items:center;
background:linear-gradient(135deg,rgba(178,58,46,.10),rgba(107,98,87,.14))}
.card.soon .glyph2{font-family:var(--serif);font-size:64px;font-weight:700;color:rgba(107,98,87,.28);line-height:1}
.card.soon .badge{background:#8A7E6B}
.btn.soon{background:transparent;color:var(--muted);border:1.5px dashed #B9AB93;cursor:default}
footer{max-width:1080px;margin:0 auto;padding:26px 22px 44px;color:var(--muted);font-size:12.5px;
line-height:1.9;text-wrap:pretty}
footer .fline{display:block;text-wrap:balance}
/* 标题/图注均衡折行，避免末行单字孤行 */
h1,h2,h3,.cover-cap b,.lesson-photo figcaption b,.nav .ttl b,.step b,.row b{text-wrap:balance}
/* ===== 课件壳 ===== */
.deck{max-width:1240px;margin:0 auto;padding:18px 22px 30px}
.nav{height:78px;display:flex;align-items:center;gap:14px;padding:0 26px;background:var(--card);
border:1px solid var(--line);border-radius:18px;box-shadow:var(--shadow);position:sticky;top:52px;z-index:20}
.nav .logo{width:42px;height:42px;flex:none;border-radius:50%;display:grid;place-items:center;color:#fff;
font-family:var(--serif);font-weight:700;font-size:19px;background:linear-gradient(135deg,var(--c),var(--c2))}
.nav .ttl{flex:none;line-height:1.25}
.nav .ttl b{font-family:var(--serif);font-size:17.3px;letter-spacing:1.6px;display:block}
.nav .ttl small{font-size:11.3px;color:var(--muted);letter-spacing:1px}
.tabs-shell{position:relative;flex:1;min-width:0;display:flex;align-items:center;gap:4px}
/* 章课件页签多：标题行 + 页签整行，避免右缘截字、箭头压字 */
.nav-unit{height:auto;min-height:78px;flex-wrap:wrap;padding:12px 26px;row-gap:6px}
.nav-unit .tabs-shell{order:3;flex-basis:100%}
.nav-unit .pager{margin-left:auto}
.nav-unit .tab{font-size:14.5px;padding:8px 11px}
.tabs{display:flex;gap:6px;overflow-x:auto;scrollbar-width:none;flex:1;min-width:0;padding:4px 2px;scroll-behavior:smooth;scroll-padding-inline:44px}
/* 溢出侧渐隐：截断处读作可滚动，不读作截字 */
.tabs-shell.can-r .tabs{-webkit-mask-image:linear-gradient(90deg,#000 calc(100% - 40px),transparent);mask-image:linear-gradient(90deg,#000 calc(100% - 40px),transparent)}
.tabs-shell.can-l .tabs{-webkit-mask-image:linear-gradient(90deg,transparent,#000 40px);mask-image:linear-gradient(90deg,transparent,#000 40px)}
.tabs-shell.can-l.can-r .tabs{-webkit-mask-image:linear-gradient(90deg,transparent,#000 40px,#000 calc(100% - 40px),transparent);mask-image:linear-gradient(90deg,transparent,#000 40px,#000 calc(100% - 40px),transparent)}
.tab-arrow{flex:none;width:36px;height:44px;border-radius:999px;border:1px solid var(--line);
background:#fff;cursor:pointer;font-size:16px;color:var(--c);font-weight:700;display:none;place-items:center}
.tab-arrow.show{display:grid}
/* 章课件箭头预留位：显隐不挤压页签、不压字 */
.nav-unit .tab-arrow{display:grid;visibility:hidden}
.nav-unit .tab-arrow.show{visibility:visible}
.tabs::-webkit-scrollbar{display:none}
.tab{flex:none;white-space:nowrap;min-height:44px;display:inline-flex;align-items:center;border:1px solid var(--line);
background:#fff;border-radius:999px;padding:9px 16px;font-size:16.2px;cursor:pointer;color:var(--ink);font-family:var(--sans)}
.tab.on{background:var(--c);color:#fff;border-color:var(--c);font-weight:700}
.pager{display:flex;gap:8px;flex:none;align-items:center;font-size:13px;color:var(--muted)}
.pager button{width:44px;height:44px;border-radius:999px;border:1px solid var(--line);background:#fff;
cursor:pointer;font-size:17px;color:var(--ink)}
.pager button:disabled{opacity:.35;cursor:default}
.screen{display:none;margin-top:18px}
.screen.on{display:block;animation:rise .45s ease both}
@keyframes rise{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
.panel{background:var(--card);border:1px solid var(--line);border-radius:18px;box-shadow:var(--shadow);padding:30px 34px}
.eyebrow2{font-size:12px;letter-spacing:3px;color:var(--c);font-weight:700}
.panel h2{font-family:var(--serif);font-size:34px;letter-spacing:1px;margin:8px 0 6px;line-height:1.3}
.panel .sub{color:var(--muted);font-size:15px;line-height:1.8;margin:0}
.coverbox{max-width:840px;margin:20px auto 0;border-radius:14px;overflow:hidden}
.coverbox svg{width:100%;height:min(44vh,420px);display:block}
.route{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-top:22px;
border-top:1px dashed var(--line);padding-top:18px;font-size:13.5px;color:var(--muted)}
.route b{color:var(--c);letter-spacing:2px}
.route .rstep{border:1px solid var(--line);background:#fff;border-radius:999px;padding:7px 14px;color:var(--ink)}
.route .rarr{color:#C9BBA0}
.kw{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px}
.qbox{margin-top:20px;border-left:4px solid var(--c);background:rgba(178,58,46,.06);
border-radius:0 14px 14px 0;padding:16px 20px;font-family:var(--serif);font-size:19px;line-height:1.8}
.axis{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:22px}
.axis .ev{background:#fff;border:1px solid var(--line);border-radius:14px;padding:16px}
.axis .yr{font-family:Georgia,serif;font-size:24px;font-weight:700;color:var(--c)}
.axis b{display:block;margin:6px 0 4px;font-size:15.5px}
.axis p{margin:0;color:var(--muted);font-size:13.5px;line-height:1.7}
/* 左舞台右讲解 */
.split{display:grid;grid-template-columns:minmax(0,1.65fr) minmax(300px,1fr);gap:18px;align-items:start}
.stagebox{background:var(--card);border:1px solid var(--line);border-radius:18px;box-shadow:var(--shadow);overflow:hidden}
.stage{padding:14px 14px 6px}
.stage svg{width:100%;height:auto;display:block}
.stage .hot{cursor:pointer}
.stage [data-step]{transition:opacity .3s}
.stage [data-step].dim{opacity:.16}
.stage .banner{opacity:0;pointer-events:none;transition:opacity .3s}
.stage.has-step [data-step]:not(.dim) .banner{opacity:1}
.paused *{animation-play-state:paused!important}
.controls{display:flex;flex-wrap:wrap;gap:8px;align-items:center;padding:12px 16px 16px;border-top:1px solid var(--line)}
.controls button{min-height:44px;border-radius:999px;border:1px solid var(--line);background:#fff;
padding:8px 18px;font-size:14px;cursor:pointer;font-family:var(--sans)}
.controls button.pri{background:var(--c);color:#fff;border-color:var(--c);font-weight:700}
.controls input[type=range]{flex:1;min-width:120px;height:44px;accent-color:var(--c)}
.note{padding:0 16px 14px;color:var(--muted);font-size:12.5px;line-height:1.7}
.guide{background:var(--card);border:1px solid var(--line);border-radius:18px;box-shadow:var(--shadow);padding:22px}
.guide h3{font-family:var(--serif);font-size:21px;margin:0 0 4px}
.guide .gsub{color:var(--muted);font-size:13.5px;margin:0 0 14px;line-height:1.7}
.step{display:flex;gap:12px;width:100%;text-align:left;background:#fff;border:1px solid var(--line);
border-radius:14px;padding:13px 15px;margin-top:10px;cursor:pointer;font-family:var(--sans);min-height:48px}
.step .no{flex:none;width:28px;height:28px;border-radius:50%;background:rgba(178,58,46,.1);color:var(--c);
display:grid;place-items:center;font-weight:700;font-size:14px}
.step b{display:block;font-size:15.5px;margin-bottom:3px}
.step p{margin:0;color:var(--muted);font-size:13.5px;line-height:1.7}
.step.on{border-color:var(--c);box-shadow:0 6px 18px rgba(150,45,30,.14)}
.step.on .no{background:var(--c);color:#fff}
.think{margin-top:16px;background:rgba(184,134,46,.1);border:1px solid rgba(184,134,46,.35);
border-radius:14px;padding:14px 16px;font-size:14px;line-height:1.8}
.think b{color:var(--gold);letter-spacing:2px}
.cards4{display:grid;grid-template-columns:repeat(2,1fr);gap:16px;margin-top:20px}
.kcard{position:relative;background:#fff;border:1px solid var(--line);border-radius:18px;padding:22px;overflow:hidden}
.kcard .wm{position:absolute;right:10px;top:2px;font-family:Georgia,serif;font-size:64px;font-weight:700;color:rgba(178,58,46,.09)}
.kcard h3{font-family:var(--serif);font-size:20px;margin:0 0 8px;position:relative}
.kcard p{margin:0;color:#4A4238;font-size:15px;line-height:1.9;position:relative}
.src{margin-top:18px;background:rgba(184,134,46,.08);border:1px dashed rgba(184,134,46,.5);
border-radius:14px;padding:18px 22px}
.src .quote{font-family:var(--serif);font-size:19px;line-height:1.9}
.src .from{color:var(--muted);font-size:13px;margin-top:8px}
.rows{margin-top:18px;display:grid;gap:12px}
.row{display:grid;grid-template-columns:170px 1fr;gap:16px;background:#fff;border:1px solid var(--line);
border-radius:14px;padding:16px 20px}
.row b{font-family:var(--serif);font-size:16.5px;color:var(--c)}
.row p{margin:0;font-size:14.5px;line-height:1.9;color:#4A4238}
.quiz{margin-top:18px;background:#fff;border:1px solid var(--line);border-radius:18px;padding:22px}
.quiz h3{font-size:17.5px;margin:0 0 14px;line-height:1.7}
.opt{display:block;width:100%;text-align:left;min-height:48px;margin-top:10px;padding:12px 18px;
border:1px solid var(--line);border-radius:12px;background:var(--card);cursor:pointer;font-size:15.5px;font-family:var(--sans)}
.opt.right{border-color:#2E7D5B;background:rgba(46,125,91,.1);font-weight:700}
.opt.wrong{border-color:var(--c);background:rgba(178,58,46,.08)}
.explain{display:none;margin-top:14px;color:var(--muted);font-size:14px;line-height:1.8;
border-top:1px dashed var(--line);padding-top:12px}
.explain.show{display:block}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
@media (max-width:768px){
.wrap{padding:20px 16px 8px}.topbar{padding:0 14px}
.hero{padding:30px 22px 28px}.hero .glyph{font-size:110px;right:8px}
.hero h1{font-size:36px;letter-spacing:2px}.hero p{font-size:14.5px}
.grid,.grid.reserve{grid-template-columns:1fr;gap:16px;margin-top:18px}
.card.wide{grid-column:auto;flex-direction:column}.card.wide .thumb-fig{flex:none;align-self:stretch}.card.wide .thumb{flex:none}
.card.wide .lessons{grid-template-columns:1fr}
.body{padding:18px 20px 20px}.btn{width:100%;justify-content:center;min-height:48px}
.deck{padding:12px 12px 24px}
.nav{height:auto;min-height:64px;padding:10px 14px;flex-wrap:wrap;top:44px}
.nav .ttl b{font-size:15px}.tab{font-size:14px;padding:8px 13px}
.tabs-shell{order:3;flex-basis:100%}.pager{margin-left:auto}
.nav-unit{padding:10px 14px}.nav-unit .tab{font-size:14px;padding:8px 11px}
.split{grid-template-columns:1fr}
.panel{padding:22px 20px}.panel h2{font-size:27px}
.axis{grid-template-columns:1fr 1fr}.cards4{grid-template-columns:1fr}
.row{grid-template-columns:1fr;gap:6px}
footer{padding:22px 16px 36px}
}
"""

JS = r"""
(function(){
var tabs=[].slice.call(document.querySelectorAll('.tab'));
var screens=[].slice.call(document.querySelectorAll('.screen'));
var cur=0,total=screens.length;
var pos=document.getElementById('pos');
function go(i){cur=Math.max(0,Math.min(total-1,i));
 screens.forEach(function(s,j){s.classList.toggle('on',j===cur)});
 tabs.forEach(function(t,j){t.classList.toggle('on',j===cur);
  if(j===cur)t.scrollIntoView({block:'nearest',inline:'center',behavior:'smooth'})});
 if(pos)pos.textContent=(cur+1)+' / '+total;
 document.getElementById('prev').disabled=cur===0;
 document.getElementById('next').disabled=cur===total-1;
 window.scrollTo({top:0,behavior:'smooth'});}
tabs.forEach(function(t,j){t.addEventListener('click',function(){go(j)})});
document.getElementById('prev').addEventListener('click',function(){go(cur-1)});
document.getElementById('next').addEventListener('click',function(){go(cur+1)});
document.addEventListener('keydown',function(e){
 if(e.key==='ArrowRight')go(cur+1);if(e.key==='ArrowLeft')go(cur-1);});
/* 互动模块：分步联动 + 播放/暂停/scrub */
document.querySelectorAll('[data-module]').forEach(function(box){
 var stage=box.querySelector('.stage');
 var steps=[].slice.call(box.querySelectorAll('.step'));
 function setStep(i){
  stage.classList.toggle('has-step',i>=0);
  steps.forEach(function(s,j){s.classList.toggle('on',j===i)});
  stage.querySelectorAll('[data-step]').forEach(function(g){
   g.classList.toggle('dim',i>=0&&+g.getAttribute('data-step')!==i);});
  if(stage.querySelector('.bz-wrap')&&window.__bridgeStep)window.__bridgeStep(i);
  var hz=stage.querySelector('.hz3d');
  if(hz){if(window.__huoziStep)window.__huoziStep(i);
   else{var hb=hz.querySelectorAll('[data-hz-step],.hz-btn,button');
    if(i>=0&&hb[i])hb[i].click();}}}
 steps.forEach(function(s,j){s.addEventListener('click',function(){
  setStep(s.classList.contains('on')?-1:j);});});
 setStep(0);
 stage.querySelectorAll('.hot').forEach(function(h){
  h.addEventListener('click',function(){setStep(+h.getAttribute('data-step'));});});
 var play=box.querySelector('[data-play]'),range=box.querySelector('[data-scrub]');
 function anims(){return stage.getAnimations?stage.getAnimations({subtree:true}):[]}
 if(play)play.addEventListener('click',function(){
  var paused=stage.classList.toggle('paused');
  play.textContent=paused?'▶ 播放':'⏸ 暂停';});
 if(range){var scrubbing=false;
  range.addEventListener('input',function(){scrubbing=true;
   stage.classList.add('paused');if(play)play.textContent='▶ 播放';
   anims().forEach(function(a){try{
    var d=a.effect.getComputedTiming().duration||6000;
    a.currentTime=(+range.value/1000)*d;}catch(e){}});});
  setInterval(function(){if(scrubbing||stage.classList.contains('paused'))return;
   var a=anims()[0];if(!a)return;
   try{var d=a.effect.getComputedTiming().duration||6000;
    range.value=Math.round((a.currentTime%d)/d*1000);}catch(e){}},200);
  range.addEventListener('change',function(){scrubbing=false;});}
 var reset=box.querySelector('[data-reset]');
 if(reset)reset.addEventListener('click',function(){setStep(-1);
  stage.classList.remove('paused');if(play)play.textContent='⏸ 暂停';
  anims().forEach(function(a){try{a.currentTime=0}catch(e){}});});
});
var tabsBox=document.querySelector('.tabs');
var arrL=document.getElementById('tabLeft'),arrR=document.getElementById('tabRight');
function updArrows(){if(!tabsBox)return;
 var max=tabsBox.scrollWidth-tabsBox.clientWidth;
 var canL=tabsBox.scrollLeft>4,canR=max>4&&tabsBox.scrollLeft<max-4;
 if(arrL)arrL.classList.toggle('show',canL);
 if(arrR)arrR.classList.toggle('show',canR);
 var shell=tabsBox.parentElement;
 if(shell){shell.classList.toggle('can-l',canL);shell.classList.toggle('can-r',canR);}}
if(tabsBox){tabsBox.addEventListener('scroll',updArrows);
 window.addEventListener('resize',updArrows);
 if(arrL)arrL.addEventListener('click',function(){tabsBox.scrollBy({left:-320,behavior:'smooth'})});
 if(arrR)arrR.addEventListener('click',function(){tabsBox.scrollBy({left:320,behavior:'smooth'})});
 setTimeout(updArrows,60);}
go(0);setTimeout(updArrows,400);
})();
"""

def topbar(cur, up="../"):
    return (f'<header class="topbar"><a class="brand" href="{up}"><i></i>初中三年</a>'
            f'<nav class="crumb" aria-label="面包屑"><a href="{up}">门户</a>'
            f'<span class="sep">›</span><a href="{up}history/">历史</a>'
            f'<span class="sep">›</span><span class="cur">{cur}</span></nav></header>')

def page(title, body, cur="七年级下册", up="../", deck=False):
    return f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} · 历史 · 初中三年</title><style>{CSS}</style></head>
<body>{topbar(cur, up)}{body}
{'<script>'+JS+'</script>' if deck else ''}
</body></html>"""
