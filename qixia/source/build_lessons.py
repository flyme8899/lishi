# -*- coding: utf-8 -*-
import re,os,sys,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lessons_data import L,L2,L3
BASE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.dirname(BASE)
CSS=open(os.path.join(BASE,'theme.css'),encoding='utf-8').read()
EXTRA='''
.lesson-cover{flex:1;min-height:0;display:grid;grid-template-columns:1.05fr .95fr;gap:26px}
.lc-left{display:flex;flex-direction:column;min-width:0}
.lc-no{font-family:var(--num);font-size:15px;letter-spacing:3px;color:var(--red)}
.lc-left h1{margin:10px 0 0;font-family:var(--serif);font-size:62px;line-height:1.2;letter-spacing:1px}
.lc-unit{margin-top:10px;font-size:15px;color:var(--ink2);letter-spacing:1px}
.lc-kw{display:flex;gap:8px;margin-top:16px}
.lc-kw span{border:1px solid var(--line2);border-radius:20px;padding:6px 14px;font-size:14px;color:var(--red);background:rgba(255,250,240,.7)}
.lc-q{margin-top:20px;border-left:4px solid var(--gold);background:rgba(242,229,201,.45);padding:14px 18px}
.lc-q b{display:block;font-size:12.5px;letter-spacing:2px;color:var(--ink3);margin-bottom:6px}
.lc-q p{margin:0;font-family:var(--serif);font-size:20px;line-height:1.7;color:var(--ink)}
.lc-goals{margin-top:18px;border-top:1px dashed var(--line);padding-top:12px}
.lc-goals b{font-size:12.5px;letter-spacing:2px;color:var(--ink3)}
.lc-goals ol{margin:8px 0 0;padding-left:20px}
.lc-goals li{font-size:17.5px;line-height:1.9;color:var(--ink2)}
.lc-axis{margin-top:auto;border-top:1px solid var(--line);padding-top:20px}
.lc-axis>b{display:block;font-size:12.5px;letter-spacing:2px;color:var(--ink3);margin-bottom:14px}
.lc-axis .ax{display:grid;grid-template-columns:repeat(4,1fr);gap:0}
.lc-axis .ax div{position:relative;padding:14px 8px 0 0;border-top:2px solid rgba(198,161,91,.35)}
.lc-axis .ax div::before{content:"";position:absolute;top:-6px;left:0;width:9px;height:9px;border-radius:50%;background:var(--red)}
.lc-axis .ax b{display:block;font-family:var(--num);font-size:20px;color:var(--red);letter-spacing:1px}
.lc-axis .ax span{display:block;margin-top:5px;font-size:15.5px;color:var(--ink2);line-height:1.5}
.lc-right{display:flex;flex-direction:column;gap:12px;min-height:0}
#p1 .two.wide-right{grid-template-columns:38% 62%}
#p1 .card.pad{display:flex;flex-direction:column;padding:20px 26px}
#p1 .card.pad .tag{align-self:flex-start}
#p1 .ltl{flex:1;display:flex;flex-direction:column;padding:6px 4px}
#p1 .ltl .row{grid-template-columns:104px 1fr;flex:1;align-content:center;padding-bottom:0}
#p1 .ltl .row:before{left:114px;top:28px;bottom:0}
#p1 .ltl .dot{left:109px;top:9px}
#p1 .ltl .y{font-size:27px}
#p1 .ltl .txt b{font-size:23px}
#p1 .ltl .txt span{font-size:16px;margin-top:5px}
#p1 .col .card{flex:1;display:flex;flex-direction:column;justify-content:center;padding:24px 30px}
#p1 .col .card .tag{align-self:flex-start}
#p1 .col .card p{font-size:21px;line-height:1.9;margin:14px 0 0}

.lc-figure{flex:1;border-radius:14px;border:1px solid rgba(198,161,91,.45);background:linear-gradient(160deg,#241E16,#3A2F22 60%,#1B1610);position:relative;overflow:hidden}
.kws{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:22px}
.kws span{font-family:var(--serif);font-size:62px;color:#F2E4C8;letter-spacing:8px;opacity:.95}
.kws i{display:block;width:54px;height:1px;background:rgba(198,161,91,.45)}
.lc-figure .sub{position:absolute;left:0;right:0;bottom:26px;text-align:center;font-size:13px;color:#C9B591;letter-spacing:3px}
.lc-figure::after{content:"";position:absolute;inset:0;background:radial-gradient(circle at 50% 40%,rgba(198,161,91,.18),transparent 60%)}
.ltl{display:flex;flex-direction:column;gap:0;padding:6px 4px}
.ltl .row{display:grid;grid-template-columns:86px 1fr;gap:12px;position:relative;padding-bottom:18px}
.ltl .row:before{content:"";position:absolute;left:96px;top:22px;bottom:-2px;width:2px;background:var(--line)}
.ltl .row:last-child:before{display:none}
.ltl .y{font-family:var(--num);font-size:22px;color:var(--red);text-align:right;line-height:1.2}
.ltl .dot{position:absolute;left:91px;top:7px;width:12px;height:12px;border-radius:50%;background:var(--surface);border:3px solid var(--red)}
.ltl .txt{padding-left:14px}
.ltl .txt b{display:block;font-family:var(--serif);font-size:19px}
.ltl .txt span{display:block;font-size:14px;line-height:1.6;color:var(--ink2);margin-top:2px}
.pts{flex:1;min-height:0;display:grid;grid-template-columns:1fr 1fr;gap:12px}
.pt{justify-content:center}
.chain-v{display:flex;flex-direction:column;gap:7px;padding:4px 2px}
.chain-v span{font-family:var(--serif);font-size:18px;text-align:center;background:rgba(255,255,255,.6);border:1px solid var(--line);border-radius:9px;padding:9px 8px}
.chain-v i{color:var(--gold);font-style:normal;text-align:center;font-size:16px;line-height:1}
.chain-map span{font-family:var(--serif);font-size:19px;color:var(--ink);background:rgba(255,255,255,.6);border:1px solid var(--line);border-radius:9px;padding:8px 14px}
.chain-map i{color:var(--gold);font-style:normal;font-size:20px}
.lc-strip{margin-top:18px;border-top:1px dashed var(--line);padding-top:12px;display:grid;grid-template-columns:1fr 1fr;gap:6px}
.lc-strip span{font-size:13.5px;color:var(--ink2);border:1px solid var(--line);border-radius:7px;padding:7px 10px;background:rgba(255,250,240,.6)}
.lc-strip b{color:var(--red);font-family:var(--num);margin-right:5px}
.pt{display:flex;flex-direction:column;justify-content:center;padding:22px 26px}
.pt .idx{position:absolute;right:22px;top:14px;font-style:normal;font-family:var(--num);font-size:56px;color:rgba(168,64,45,.12);letter-spacing:1px}
.pt b{font-family:var(--serif);font-size:30px;color:var(--red);margin-bottom:12px;letter-spacing:.02em}
.pt p{margin:0;font-size:26px;line-height:1.95;color:var(--ink2)}
.quiz{flex:1;min-height:0;display:grid;grid-template-columns:1fr 1fr;gap:20px;align-items:center;align-content:center}
.q-card{display:flex;flex-direction:column;padding:24px 28px}
.q-card .stem{font-size:23px;line-height:1.7;font-weight:700;font-family:var(--serif)}
.q-card .opts{display:flex;flex-direction:column;gap:8px;margin-top:12px}
.q-card .opts button{text-align:left;border:1px solid var(--line);background:rgba(255,250,240,.7);border-radius:9px;padding:13px 16px;font-size:20px}
.q-card .opts button:hover{border-color:var(--red)}
.q-card .opts button.ok{background:var(--jadesoft);border-color:var(--jade);color:#244A3D;font-weight:700}
.q-card .opts button.no{background:var(--redsoft);border-color:var(--red)}
.q-card .ans{margin-top:16px;border-top:1px dashed var(--line);padding-top:10px;font-size:18px;line-height:1.75;color:var(--ink2);display:none}
.q-card .ans.show{display:block}
.q-card .ans b{color:var(--red)}
.dlist{flex:1;min-height:0;display:flex;flex-direction:column;justify-content:center;gap:22px;margin-top:4px}
.drow{display:grid;grid-template-columns:210px 1fr;gap:26px;align-items:center;min-height:172px;border:1px solid rgba(122,96,60,.22);
  border-left:4px solid var(--gold);border-radius:12px;padding:15px 20px;background:linear-gradient(180deg,rgba(255,251,242,.97),rgba(250,243,230,.93))}
.drow em{font-style:normal;font-family:var(--serif);font-size:24px;color:var(--red);line-height:1.4}
.drow span{font-size:22.5px;line-height:1.95;color:var(--ink2)}
.drow p{margin:0;font-size:22.5px;line-height:1.95;color:var(--ink2)}
.wrapup{flex:none;border-left:3px solid var(--gold);background:rgba(255,250,240,.7);padding:13px 18px;font-size:17.5px;line-height:1.75;color:var(--ink2)}
.wrapup b{color:var(--ink)}
@media (max-width:900px){
  .lesson-cover{grid-template-columns:1fr}.lc-left h1{font-size:38px}.lc-figure{height:220px}.lc-figure .big{font-size:52px}
  .pts,.quiz{grid-template-columns:1fr;grid-template-rows:none}
  .q-card .stem{font-size:17px}
  .q-card{padding:16px 16px}.q-card .opts button{font-size:16px;padding:11px 12px}.q-card .ans{font-size:15.5px}
  .drow{grid-template-columns:1fr;gap:6px;min-height:0;padding:16px 16px}
  .drow em{font-size:19px}.drow span,.drow p{font-size:16.5px;line-height:1.85}
  .dlist{gap:12px}
  .pt b{font-size:22px}.pt p{font-size:18px;line-height:1.85}
  #p1 .two.wide-right{grid-template-columns:1fr}
  #p1 .ltl .y{font-size:20px}#p1 .ltl .txt b{font-size:19px}#p1 .ltl .txt span{font-size:14.5px}
  #p1 .ltl .row{grid-template-columns:74px 1fr}#p1 .ltl .row:before{left:84px}#p1 .ltl .dot{left:79px}
  .lc-axis .ax{grid-template-columns:1fr 1fr;gap:14px 0}
  .lc-axis .ax b{font-size:17px}.lc-axis .ax span{font-size:13.5px}
  .wrapup{font-size:15px}
}
'''
def esc(s): return s
def page(d):
    n,title=d['n'],d['t']
    u=d.get('ui',{})
    no=d.get('no') or ('第 %02d 课'%n)
    t1,t2,t3,t4=u.get('t1','时空定位'),u.get('t2','核心考点'),u.get('t3','教材要点'),u.get('t4','当堂检测')
    d1,d2,d3,d4=u.get('d1','先看时间，再看因果'),u.get('d2','四点拎起一课'),u.get('d3','按子目逐条过，不漏细节'),u.get('d4','点选项判断对错，答案自动展开')
    l1=d.get('l1',['背景','经过','影响'])
    c1=d.get('c1',[d['p'][0][1],d['p'][1][1],d['p'][2][1]])
    tag1=d.get('tag1','本课大事')
    goals=''.join('<li>%s</li>'%p[0] for p in d['p'])
    tl=''.join('<div class="row"><div class="y">%s</div><div class="dot"></div><div class="txt"><b>%s</b><span>%s</span></div></div>'%(y,a,b) for y,a,b in d['y'])
    pts=''.join('<div class="card pt"><em class="idx">%02d</em><b>%s</b><p>%s</p></div>'%(i+1,a,b) for i,(a,b) in enumerate(d['p']))
    chain='<i>↓</i>'.join('<span>%s</span>'%p[0] for p in d['p'])
    strip=''.join('<span><b>%02d</b>%s</span>'%(i+1,p[0]) for i,p in enumerate(d['p']))
    detail=''.join('<div class="drow"><em>%s</em><span>%s</span></div>'%(a,b) for a,b in d['e'])
    quiz=''
    for i,(stem,opts,ans,exp) in enumerate(d['z']):
        os_=''.join('<button data-q="%d" data-i="%d">%s．%s</button>'%(i,j,chr(65+j),o) for j,o in enumerate(opts))
        quiz+='<div class="card q-card"><div class="stem">%d．%s</div><div class="opts">%s</div><div class="ans" id="ans%d"><b>答案：%s</b>　%s</div></div>'%(i+1,stem,os_,i,chr(65+ans),exp)
    axis=''.join('<div><b>%s</b><span>%s</span></div>'%(y_,e_) for y_,e_,_n in d['y'])
    body='''
<main id="pages">
<section class="page on" id="p0">
  <div class="lesson-cover">
    <div class="lc-left">
      <div class="lc-no">%s</div>
      <h1>%s</h1>
      <div class="lc-unit">%s</div>
      <div class="lc-kw">%s</div>
      <div class="lc-q"><b>导入问题</b><p>%s</p></div>
      <div class="lc-goals"><b>本课子目</b><ol>%s</ol></div>
      <div class="lc-axis"><b>本课脉络</b><div class="ax">%s</div></div>
    </div>
    <div class="lc-right">
      <div class="lc-figure"><div class="kws">%s</div><div class="sub">%s · 第 %d 课</div></div>
    </div>
  </div>
</section>
<section class="page" id="p1">
  <div class="bar"><span class="mark"></span><h2>%s</h2><span class="desc">%s</span></div>
  <div class="two wide-right">
    <div class="card pad"><span class="tag">%s</span><div class="ltl">%s</div></div>
    <div class="col">
      <div class="card pad"><span class="tag">%s</span><p>%s</p></div>
      <div class="card pad"><span class="tag">%s</span><p>%s</p></div>
      <div class="card pad"><span class="tag">%s</span><p>%s</p></div>
    </div>
  </div>
</section>
<section class="page" id="p2">
  <div class="bar"><span class="mark"></span><h2>%s</h2><span class="desc">%s</span></div>
  <div class="pts">%s</div>
  <div class="wrapup"><b>史料研读：</b>%s　<span style="color:var(--ink3)">——%s</span></div>
</section>
<section class="page" id="p3">
  <div class="bar"><span class="mark"></span><h2>%s</h2><span class="desc">%s</span></div>
  <div class="dlist">%s</div>
</section>
<section class="page" id="p4">
  <div class="bar"><span class="mark"></span><h2>%s</h2><span class="desc">%s</span></div>
  <div class="quiz">%s</div>
  <div class="wrapup"><b>本课小结：</b>%s　｜　关键词：%s</div>
</section>
</main>'''%(no,title,d['u'],''.join('<span>%s</span>'%k for k in d['k']),d['q'],goals,axis,''.join('<span>%s</span><i></i>'%k for k in d['k']),d['u'],n,t1,d1,tag1,tl,l1[0],c1[0],l1[1],c1[1],l1[2],c1[2],t2,d2,pts,d['s'][0],d['s'][1],t3,d3,detail,t4,d4,quiz,'本课按 '+' → '.join(x[0] for x in d['e'])+' 四条线索展开',' · '.join(d['k']))
    return body
NAV='''<header class="nav">
  <div class="brand"><span class="logo">%s</span><div><b>%s %s</b><small>%s</small></div></div>
  <nav class="tabs" id="tabs">%s</nav>
  <div class="pager"><button id="prev">‹</button><span id="pager">00 / 04</span><button id="next">›</button></div>
</header>'''
JS='''(function(){var t=document.querySelectorAll('#tabs button'),p=document.querySelectorAll('.page'),c=0;
function go(i){c=Math.max(0,Math.min(p.length-1,i));for(var k=0;k<p.length;k++)p[k].classList.toggle('on',k===c);for(var k=0;k<t.length;k++)t[k].classList.toggle('on',k===c);
document.getElementById('pager').textContent=(c<10?'0':'')+c+' / '+(p.length-1<10?'0':'')+(p.length-1);window.dispatchEvent(new Event('resize'));}
t.forEach(function(b){b.onclick=function(){go(+b.dataset.i)}});
document.getElementById('prev').onclick=function(){go(c-1)};document.getElementById('next').onclick=function(){go(c+1)};
document.addEventListener('keydown',function(e){if(e.key==='ArrowRight')go(c+1);if(e.key==='ArrowLeft')go(c-1)});
var ANS=__ANS__;var cards=document.querySelectorAll('.q-card');
for(var ci=0;ci<cards.length;ci++){(function(card){
 var btns=card.querySelectorAll('.opts button');
 for(var bi=0;bi<btns.length;bi++){(function(btn){
  btn.onclick=function(){
   var qi=parseInt(btn.dataset.q,10),ok=parseInt(btn.dataset.i,10)===ANS[qi];
   var all=card.querySelectorAll('.opts button');
   for(var k=0;k<all.length;k++){all[k].className='';}
   btn.className=ok?'ok':'no';
   card.querySelector('.ans').className='ans show';
  };
 })(btns[bi]);}
})(cards[ci]);}
})();'''
outdir=os.path.join(BASE,'out');os.makedirs(outdir,exist_ok=True)
files=[]
for d in L+L2+L3:
    ans=[z[2] for z in d['z']]
    labels=d.get('ui',{}).get('tabs',['导入','时空定位','核心考点','教材要点','当堂检测'])
    tabs=''.join('<button data-i="%d"%s>%s</button>'%(i,' class="on"' if i==0 else '',x) for i,x in enumerate(labels))
    html='''<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s %s · 互动课件</title><style>%s%s</style></head><body>
<div id="viewport"><div id="canvas">
%s
%s
</div></div>
<script>%s</script><script>/* 画布缩放 */(function(){var cv=document.getElementById('canvas');function fit(){if(window.innerWidth<=900){cv.style.transform='none';return;}var s=Math.min(window.innerWidth/1920,window.innerHeight/1080);cv.style.transform='translate('+((window.innerWidth-1920*s)/2)+'px,'+((window.innerHeight-1080*s)/2)+'px) scale('+s+')';}window.addEventListener('resize',fit);fit();})();</script></body></html>'''%(d.get('no') or ('第%d课'%d['n']),d['t'],CSS,EXTRA,NAV%(d['k'][0][0],d.get('no') or ('第 %02d 课'%d['n']),d['t'],d['u'],tabs),page(d),JS.replace('__ANS__',json.dumps(ans)))
    fn='七下第%02d课_%s.html'%(d['n'],d['t'].replace('“','').replace('”','').replace('、','').replace('（','').replace('）',''))
    open(os.path.join(outdir,fn),'w').write(html)
    files.append(fn)
print(len(files));print('\n'.join(files))
