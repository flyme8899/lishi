# -*- coding: utf-8 -*-
"""单课时课件通用装配。"""
import base64
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from common import (ROOT, build, lesson_cover, page_activity, page_quiz, page_section,
                    page_viewer, photo_panel)

PROJ = os.path.dirname(ROOT)
OUTROOT = os.path.join(PROJ, '单课时课件 七年级下册')


def b64(name, base=None):
    with open(os.path.join(base or os.path.join(ROOT, 'assets', 'covers'), name), 'rb') as f:
        return base64.b64encode(f.read()).decode()


def sec(kick, title, lead, cards, fig, caption, kps, tip=None, task=None):
    return page_section(kick, title, lead, cards, fig, caption, kps, fig_title='结构与图解', tip=tip, task=task)


def photo(kick, title, lead, cards, img, caption, kps, tip=None, task=None):
    return page_section(kick, title, lead, cards, photo_panel(img, caption), caption, kps,
                        fig_title='真实情境', tip=tip, task=task)


def act(kick, title, lead, steps, cards, kps, tip=None, task=None, widget=None):
    """探究活动页。widget 为虚拟实验 HTML（见下方 vx_* 函数）时注入右栏：
    page_activity 无 fig 参数，故在此对生成的页面做结构注入——左栏步骤收窄，
    右栏改为「虚拟实验 figbox + 原卡片横排」，不改 common.py。"""
    page = page_activity(kick, title, lead, steps, cards, kps, tip=tip, task=task)
    if not widget:
        return page
    page = page.replace('<div class="pbody">',
                        '<div class="pbody vx-page" style="grid-template-columns:500px 1fr;">', 1)
    page = page.replace(
        '<div class="cards">',
        '<div style="display:flex;flex-direction:column;gap:14px;min-height:0;">'
        '<div class="figbox" style="flex:1;min-height:0;">'
        '<div class="fig-title">虚拟实验 · 动手操作</div>' + widget + '</div>'
        '<div class="cards vx-cards">', 1)
    page = page.replace('</div>\n  </div>\n  <div class="kps">',
                        '</div></div>\n  </div>\n  <div class="kps">', 1)
    return page


def viewer(kick, title, lead, cards, model, legend, caption, kps, tip=None, task=None):
    return page_viewer(kick, title, lead, cards, model, legend, caption, kps, tip=tip, task=task)


def quiz(title, lead, qs, summary, mind):
    return page_quiz(title, lead, qs, summary=summary, fig=mind)


def adopt(page, kick='核心新知'):
    """把章课件的补充页移植进课时：保留版式，只换左上角的小标签。"""
    return re.sub(r'(<div class="kick"><i></i>)(.*?)(</div>)',
                  lambda m: m.group(1) + kick + m.group(3), page, count=1)


def build_lesson(code, chapter, title, sub, objectives, photo_name, tag, pages, models=None, extra=None):
    cover = lesson_cover(code, chapter, title, sub, objectives, b64(photo_name), tag)
    if extra:
        pages = pages[:-1] + [adopt(p, '核心新知') for p in extra] + pages[-1:]
    d = os.path.join(OUTROOT, f'{code} {title}')
    build(f'{code} {title}', d, f'{code} {title}.html', [cover] + pages,
          models or {})
    return d


# ---------------- 虚拟实验组件 ----------------
# 每个 vx_* 返回一段自包含 HTML（控件 + SVG + 读数/结论 + 内嵌脚本），
# 经 act(widget=...) 注入探究活动页右栏，或作为 sec() 的 fig 注入图解栏。
# id 全局唯一（vx-<名>），脚本只在自身根节点内查询；输入控件的按键不冒泡，
# 避免与全局翻页快捷键（方向键/空格）冲突。数值均为教学模型示意，读数区注明。
VX_CSS = """
<style>
.vx{display:flex;flex-direction:column;gap:8px;flex:1;min-height:0;font-size:15px;color:#22323B;}
.vx-ctl{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;}
.vx-ctl .grp{display:flex;align-items:center;gap:6px;}
.vx-ctl label{font-size:14px;color:#4B6472;white-space:nowrap;}
.vx-ctl label b{color:#0E6E7E;font-variant-numeric:tabular-nums;}
.vx button{border:1px solid #C8DCE4;background:#F4FAFC;color:#33586B;border-radius:16px;
  padding:5px 13px;font-size:14px;cursor:pointer;font-family:inherit;}
.vx button:hover{border-color:#16909F;color:#0E6E7E;}
.vx button.on{background:#0E6E7E;border-color:#0E6E7E;color:#fff;font-weight:600;}
.vx button.go{background:#B97213;border-color:#B97213;color:#fff;font-weight:700;}
.vx button:disabled{opacity:.45;cursor:default;}
.vx input[type=range]{accent-color:#0E6E7E;width:150px;}
.vx input[type=text]{border:1px solid #C8DCE4;border-radius:8px;padding:5px 10px;
  font-size:15px;width:110px;font-family:inherit;color:#22323B;}
.vx-stage{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;
  background:linear-gradient(180deg,#FCFEFE,#F2F8FA);border:1px solid #E1EDF1;border-radius:12px;overflow:hidden;}
.vx-stage svg{width:100%;height:100%;max-height:430px;display:block;}
.vx-read{display:flex;flex-wrap:wrap;gap:6px 18px;align-items:center;background:#F4FAFC;
  border:1px solid #DCE8EE;border-radius:10px;padding:8px 14px;font-size:14.5px;line-height:1.55;}
.vx-read b{color:#0E6E7E;font-variant-numeric:tabular-nums;}
.vx-read .concl{flex-basis:100%;color:#5A4630;}
.vx-read .concl b{color:#B97213;}
.vx-page .vx-cards{flex-direction:row;}
.vx-page .vx-cards>*{flex:1 1 0;margin-top:0;}
.vx-page .card{padding:12px 16px;}
.vx-page .card h3{font-size:17px;margin-bottom:4px;}
.vx-page .card p{font-size:14px;line-height:1.58;}
.vx-page .tip{font-size:13.5px;line-height:1.55;padding:11px 14px;}
.vx-page .steps li{padding:13px 16px;}
.vx-page .steps em{font-size:14px;line-height:1.6;}
</style>
"""


def _vx(uid, controls, svg, readout, script):
    return (VX_CSS + f'<div class="vx" id="vx-{uid}">'
            f'<div class="vx-ctl">{controls}</div>'
            f'<div class="vx-stage">{svg}</div>'
            f'<div class="vx-read">{readout}</div>'
            f'<script>(function(){{var root=document.getElementById("vx-{uid}");'
            'var $=function(s){return root.querySelector(s);};'
            'var $$=function(s){return [].slice.call(root.querySelectorAll(s));};'
            'root.addEventListener("keydown",function(e){'
            'if(/INPUT|TEXTAREA/.test(e.target.tagName))e.stopPropagation();});'
            'function anim(dur,fn,done){var t0=null;function fr(ts){'
            'if(t0===null)t0=ts;var p=Math.min(1,(ts-t0)/dur);fn(p);'
            'if(p<1)requestAnimationFrame(fr);else if(done)done();}'
            'requestAnimationFrame(fr);}'
            + script + '})();</script></div>')


def _seg(name, options, cur=0):
    """分段按钮组 options=[(值, 标签)]，JS 里用 [data-seg=name] button 读取。"""
    btns = ''.join(f'<button type="button" data-v="{v}"'
                   f'{" class=on" if i == cur else ""}>{t}</button>'
                   for i, (v, t) in enumerate(options))
    return f'<span class="grp" data-seg="{name}">{btns}</span>'


# ---- 1.3 传粉（2D）：传粉方式为唯一变量，花粉管生长→受精→结果 ----
def vx_pollen():
    controls = ('<label>传粉方式</label>'
                + _seg('mode', [('self', '自花传粉'), ('bee', '异花传粉（蜜蜂）'),
                                ('bag', '套袋隔离（对照）')], 1)
                + '<span class="grp"><label>蜜蜂访问 <b class="nbee">3</b> 次</label>'
                  '<input type="range" class="bee" min="0" max="5" step="1" value="3"></span>'
                  '<button type="button" class="go run">开始传粉</button>'
                  '<button type="button" class="reset">重置</button>')
    svg = '''<svg viewBox="0 0 960 400">
<rect x="0" y="0" width="960" height="400" fill="#FDF6F8"/>
<path d="M480 392 C470 330 474 300 480 262" stroke="#5C7A3C" stroke-width="9" fill="none" stroke-linecap="round"/>
<path d="M476 340 q-70-6-96-52 q62-8 96 30z" fill="#7FA45A"/>
<path d="M484 356 q66-16 84-62 q-58 2-84 40z" fill="#67914A"/>
<g class="petals" fill="#F2A7BC" stroke="#DE6E8E" stroke-width="2">
<path d="M480 268 C400 250 348 190 352 118 C420 128 468 182 480 240z"/>
<path d="M480 268 C560 250 612 190 608 118 C540 128 492 182 480 240z"/>
<path d="M480 262 C438 196 440 120 480 66 C520 120 522 196 480 262z" fill="#F7C3D2"/>
</g>
<g class="stamens" stroke="#E06A26" stroke-width="3.4" fill="#F5B921">
<path d="M480 262 C440 220 414 186 404 150" fill="none"/><ellipse cx="402" cy="142" rx="13" ry="19"/>
<path d="M480 262 C520 220 546 186 556 150" fill="none"/><ellipse cx="558" cy="142" rx="13" ry="19"/>
<path d="M480 262 C462 214 452 182 450 146" fill="none"/><ellipse cx="449" cy="138" rx="12" ry="18"/>
<path d="M480 262 C498 214 508 182 510 146" fill="none"/><ellipse cx="511" cy="138" rx="12" ry="18"/>
</g>
<path class="style" d="M480 268 C480 220 480 176 480 132" stroke="#7FA45A" stroke-width="7" fill="none" stroke-linecap="round"/>
<ellipse cx="480" cy="122" rx="17" ry="12" fill="#A8C686" stroke="#5C7A3C" stroke-width="2"/>
<path class="tube" d="M480 124 C480 180 480 224 480 256" stroke="#B97213" stroke-width="3.4" fill="none"
  stroke-dasharray="140" stroke-dashoffset="140"/>
<g class="ovary">
<path d="M480 300 C446 300 436 272 444 252 C452 234 468 228 480 228 C492 228 508 234 516 252 C524 272 514 300 480 300z"
  fill="#CFE3B8" stroke="#5C7A3C" stroke-width="2.4"/>
<ellipse class="ovule" cx="480" cy="262" rx="11" ry="15" fill="#FFF6E0" stroke="#B97213" stroke-width="2"/>
</g>
<g class="fruit" opacity="0">
<circle cx="480" cy="252" r="52" fill="#F2A0A0" stroke="#D96A6A" stroke-width="2.6"/>
<path d="M480 202 q4-18 22-24 q2 18-14 26z" fill="#67914A"/>
<ellipse cx="462" cy="232" rx="14" ry="9" fill="#fff" opacity=".5" transform="rotate(-28 462 232)"/>
</g>
<g class="bag" opacity="0">
<path d="M480 40 C392 40 330 120 330 208 C330 292 396 340 480 340 C564 340 630 292 630 208 C630 120 568 40 480 40z"
  fill="#E8E2D2" opacity=".82" stroke="#B9AC8C" stroke-width="2.4" stroke-dasharray="8 6"/>
<text x="480" y="76" text-anchor="middle" font-size="17" font-weight="700" fill="#8A7B52">纸袋隔离：花粉进不来</text>
</g>
<g class="bee-g" opacity="0">
<ellipse cx="0" cy="0" rx="26" ry="19" fill="#F5B921" stroke="#8A6D1B" stroke-width="2"/>
<path d="M-8-17 v34 M6-18 v36" stroke="#3A3428" stroke-width="7"/>
<ellipse cx="-4" cy="-24" rx="17" ry="9" fill="#DCEFF7" opacity=".85" transform="rotate(-24)"/>
<circle cx="24" cy="-4" r="8" fill="#3A3428"/>
</g>
<g class="grains"></g>
<g font-size="15.5" fill="#4B6472">
<text x="330" y="118">花药（花粉）</text><text x="512" y="112">柱头</text>
<text x="500" y="196">花柱</text><text x="528" y="266">子房（内有胚珠）</text>
</g></svg>'''
    readout = ('<span>落到柱头的花粉：<b class="r-grain">—</b></span>'
               '<span>受精：<b class="r-fert">—</b></span>'
               '<span>子房发育：<b class="r-fruit">—</b></span>'
               '<span class="concl">同一朵花、相同时间，只改变<b>传粉方式</b>。点「开始传粉」观察花粉的去向。</span>')
    script = r'''
var mode='bee',busy=false;
var NS='http://www.w3.org/2000/svg';
function segVal(n){var b=$('[data-seg="'+n+'"] button.on');return b?b.dataset.v:null;}
$$('[data-seg="mode"] button').forEach(function(b){b.onclick=function(){
  $$('[data-seg="mode"] button').forEach(function(x){x.classList.toggle('on',x===b);});
  mode=b.dataset.v;reset();};});
$('.bee').oninput=function(){$('.nbee').textContent=this.value;};
function reset(){
  $('.grains').innerHTML='';$('.tube').setAttribute('stroke-dashoffset',140);
  $('.fruit').setAttribute('opacity',0);$('.ovary').setAttribute('opacity',1);
  $('.bag').setAttribute('opacity',mode==='bag'?1:0);
  $('.bee-g').setAttribute('opacity',0);
  $('.r-grain').textContent='—';$('.r-fert').textContent='—';$('.r-fruit').textContent='—';
  $('.concl').innerHTML=mode==='bag'
    ?'对照组：套袋后没有花粉落到柱头，预测一下——还能结出果实吗？'
    :'同一朵花、相同时间，只改变<b>传粉方式</b>。点「开始传粉」观察花粉的去向。';
}
$('.reset').onclick=reset;
$('.run').onclick=function(){
  if(busy)return;busy=true;reset();
  var nbee=+$('.bee').value;
  var n=mode==='bag'?0:(mode==='self'?14:Math.min(26,nbee*7));
  var grains=[];
  for(var i=0;i<n;i++){
    var c=document.createElementNS(NS,'circle');
    var sx=mode==='self'?[402,449,511,558][i%4]:700+Math.random()*60;
    var sy=mode==='self'?140:60+Math.random()*40;
    c.setAttribute('r',4.6);c.setAttribute('fill','#E8A812');
    c.setAttribute('stroke','#B97E0A');c.setAttribute('cx',sx);c.setAttribute('cy',sy);
    $('.grains').appendChild(c);
    grains.push({el:c,x0:sx,y0:sy,x1:480+(Math.random()-0.5)*24,y1:116+Math.random()*10,
                 d:Math.random()*0.35});
  }
  if(mode==='bee'&&nbee>0){
    var bee=$('.bee-g');bee.setAttribute('opacity',1);
    anim(1500,function(p){
      var x=760-260*Math.min(1,p*1.4),y=70+40*Math.sin(p*9)+30*p;
      bee.setAttribute('transform','translate('+x+' '+y+')');
    },function(){bee.setAttribute('opacity',0);});
  }
  anim(1900,function(p){
    grains.forEach(function(g){
      var q=Math.max(0,Math.min(1,(p-g.d)/(1-g.d)));
      var x=g.x0+(g.x1-g.x0)*q,y=g.y0+(g.y1-g.y0)*q-46*Math.sin(q*Math.PI);
      g.el.setAttribute('cx',x);g.el.setAttribute('cy',y);
    });
  },function(){
    $('.r-grain').textContent=n+' 粒';
    if(n===0){
      $('.r-fert').textContent='不能受精';$('.r-fruit').textContent='子房萎缩，不结果';
      $('.concl').innerHTML='结论：没有传粉就没有受精，<b>子房不能发育成果实</b>——传粉是结果的前提。';
      busy=false;return;
    }
    $('.concl').innerHTML='花粉在柱头上萌发，长出<b>花粉管</b>，穿过花柱伸向胚珠……';
    anim(1600,function(p){
      $('.tube').setAttribute('stroke-dashoffset',140*(1-p));
    },function(){
      $('.r-fert').textContent='精子与卵细胞结合 ✓';
      anim(1400,function(p){
        $('.fruit').setAttribute('opacity',p);
        $('.fruit').setAttribute('transform','translate(480 252) scale('+(0.35+0.65*p)+') translate(-480 -252)');
        $('.ovary').setAttribute('opacity',1-p);
      },function(){
        $('.r-fruit').textContent='子房→果实，胚珠→种子';
        $('.concl').innerHTML='结论：'+(mode==='self'?'自花传粉':'异花传粉（蜜蜂访问 '+nbee+' 次）')
          +'使花粉落到柱头 → 花粉管 → 受精 → <b>子房发育成果实、胚珠发育成种子</b>。';
        busy=false;
      });
    });
  });
};
reset();
'''
    return _vx('pollen', controls, svg, readout, script)


# ---- 1.4 微生物培养观察（混合）：接种来源 × 温度 × 天数，含未接触对照 ----
def vx_microbe():
    controls = ('<label>实验组取样</label>'
                + _seg('src', [('finger', '手指轻按'), ('coin', '硬币接触')], 0)
                + '<span class="grp"><label>培养温度 <b class="tval">28 ℃</b></label>'
                  '<input type="range" class="temp" min="5" max="35" step="1" value="28"></span>'
                  '<span class="grp"><label>培养天数 <b class="dval">3 天</b></label>'
                  '<input type="range" class="days" min="0" max="4" step="0.5" value="3"></span>')
    svg = '''<svg viewBox="0 0 960 400">
<rect width="960" height="400" fill="#F7FAFB"/>
<g class="dish" data-x="250"></g><g class="dish" data-x="710"></g>
<text x="250" y="52" text-anchor="middle" font-size="18" font-weight="700" fill="#4B6472">对照组 · 未接触（盖好盖子）</text>
<text x="710" y="52" text-anchor="middle" font-size="18" font-weight="700" fill="#0E6E7E">实验组 · <tspan class="srcname">手指轻按</tspan></text>
<text x="480" y="382" text-anchor="middle" font-size="14.5" fill="#93A5AE">培养皿不打开、不嗅闻；观察后密封丢弃并洗手（菌落为示意）</text>
</svg>'''
    readout = ('<span>对照组菌落：<b class="r-ctl">—</b></span>'
               '<span>实验组菌落：<b class="r-exp">—</b></span>'
               '<span>最大菌落直径：<b class="r-max">—</b></span>'
               '<span class="concl"></span>')
    script = r'''
var NS='http://www.w3.org/2000/svg';
function seeded(s){return function(){s=(s*1103515245+12345)%2147483648;return s/2147483648;};}
function drawDish(g,cx,seed,nMax,growth,moldRatio){
  g.innerHTML='';
  function el(t,at){var e=document.createElementNS(NS,t);
    for(var k in at)e.setAttribute(k,at[k]);g.appendChild(e);return e;}
  el('circle',{cx:cx,cy:212,r:138,fill:'#E9DFC8',stroke:'#B9AC8C','stroke-width':3});
  el('circle',{cx:cx,cy:212,r:124,fill:'#F4EAD2'});
  var rnd=seeded(seed),shown=0,maxD=0;
  for(var i=0;i<nMax;i++){
    var a=rnd()*Math.PI*2,rr=Math.sqrt(rnd())*104;
    var x=cx+rr*Math.cos(a),y=212+rr*Math.sin(a)*0.94;
    var born=rnd();                       /* 每个菌落出现的先后 */
    if(born>growth)continue;
    var age=(growth-born)/Math.max(0.05,1-born);
    var mold=rnd()<moldRatio;
    var r=(mold?7:4)+age*(mold?17:9);
    maxD=Math.max(maxD,r*2/9);
    el('circle',{cx:x,cy:y,r:r,fill:mold?'#8FA97E':'#E8D9AE',
      stroke:mold?'#5E7C36':'#C9AE72','stroke-width':1.4,opacity:0.92});
    if(mold)el('circle',{cx:x,cy:y,r:r*0.45,fill:'#6E8A58',opacity:0.8});
    shown++;
  }
  el('ellipse',{cx:cx-52,cy:140,rx:56,ry:20,fill:'#fff',opacity:0.28,transform:'rotate(-24 '+(cx-52)+' 140)'});
  return {n:shown,max:maxD};
}
function update(){
  var src=$('[data-seg="src"] button.on').dataset.v;
  var T=+$('.temp').value,d=+$('.days').value;
  $('.tval').textContent=T+' ℃';$('.dval').textContent=d+' 天';
  $('.srcname').textContent=src==='finger'?'手指轻按':'硬币接触';
  /* 温度适宜度：约 30℃ 最快，低温抑制繁殖（冰箱保鲜的道理） */
  var suit=Math.exp(-Math.pow(T-30,2)/(2*13*13));
  var growth=1-Math.exp(-d*suit*1.15);
  var dishes=$$('.dish');
  var ctl=drawDish(dishes[0],250,12345,3,growth*0.5,0.3);
  var exp=drawDish(dishes[1],710,src==='finger'?6789:24680,
                   src==='finger'?64:42,growth,0.32);
  $('.r-ctl').textContent=ctl.n+' 个';
  $('.r-exp').textContent=exp.n+' 个（小而光滑多为细菌，大而绒毛状多为霉菌）';
  $('.r-max').textContent=exp.n?('约 '+exp.max.toFixed(1)+' mm'):'—';
  var why=T<=12?'低温抑制了微生物繁殖——这正是冰箱能延缓食物腐败的原因（不是杀死它们）。'
    :(T>=34?'温度偏高，繁殖反而变慢。':'温暖、营养充足，微生物繁殖很快，菌落一天天长大。');
  $('.concl').innerHTML='结论：对照组几乎无菌落，说明菌落来自<b>手指/硬币带来的微生物</b>，'
    +'不是培养基本身；'+why+' 两组除取样外，温度、天数都相同。';
}
$$('[data-seg="src"] button').forEach(function(b){b.onclick=function(){
  $$('[data-seg="src"] button').forEach(function(x){x.classList.toggle('on',x===b);});update();};});
$('.temp').oninput=update;$('.days').oninput=update;
update();
'''
    return _vx('microbe', controls, svg, readout, script)


# ---- 2.1 扩散与温度（2D）：等量水、等量墨水，只改变水温 ----
def vx_diffusion():
    controls = ('<span class="grp"><label>热水温度 <b class="tval">40 ℃</b>（冷水固定 10 ℃）</label>'
                '<input type="range" class="temp" min="15" max="50" step="5" value="40"></span>'
                '<button type="button" class="go run">同时滴入 1 滴红墨水</button>'
                '<button type="button" class="reset">重置</button>')
    svg = '''<svg viewBox="0 0 960 400">
<rect width="960" height="400" fill="#F7FAFB"/>
<g class="beaker" data-x="260"></g><g class="beaker" data-x="700"></g>
<text x="260" y="48" text-anchor="middle" font-size="18" font-weight="700" fill="#2A6BA8">冷水 10 ℃</text>
<text x="700" y="48" text-anchor="middle" font-size="18" font-weight="700" fill="#B23A2C">热水 <tspan class="hotlab">40</tspan> ℃</text>
<text x="480" y="382" text-anchor="middle" font-size="14.5" fill="#93A5AE">两杯水量相同、墨水同为 1 滴、都不搅拌——唯一不同的是温度</text>
</svg>'''
    readout = ('<span>模拟时间：<b class="r-t">0 s</b></span>'
               '<span>冷水变红程度：<b class="r-cold">0%</b></span>'
               '<span>热水变红程度：<b class="r-hot">0%</b></span>'
               '<span class="concl">先预测：哪一杯先整体变红？点「滴入」验证。</span>')
    script = r'''
var NS='http://www.w3.org/2000/svg';
function seeded(s){return function(){s=(s*1103515245+12345)%2147483648;return s/2147483648;};}
var parts=[[],[]],centers=[260,700];
$$('.beaker').forEach(function(g,bi){
  var cx=centers[bi];
  function el(t,at){var e=document.createElementNS(NS,t);
    for(var k in at)e.setAttribute(k,at[k]);g.appendChild(e);return e;}
  el('path',{d:'M'+(cx-118)+' 84 L'+(cx-104)+' 330 Q'+(cx-102)+' 348 '+(cx-84)+' 348 L'+(cx+84)
    +' 348 Q'+(cx+102)+' 348 '+(cx+104)+' 330 L'+(cx+118)+' 84',fill:'#EAF4FA',
    stroke:'#9FBCCB','stroke-width':3});
  var water=el('path',{d:'M'+(cx-110)+' 128 L'+(cx-100)+' 328 Q'+(cx-98)+' 342 '+(cx-84)
    +' 342 L'+(cx+84)+' 342 Q'+(cx+98)+' 342 '+(cx+100)+' 328 L'+(cx+110)+' 128 Z',
    fill:'#DCEEF7',opacity:0.85});
  water.setAttribute('class','water');
  el('line',{x1:cx-110,y1:128,x2:cx+110,y2:128,stroke:'#9FC6DC','stroke-width':3});
  var rnd=seeded(999+bi*77);
  for(var i=0;i<46;i++){
    var c=el('circle',{r:5.2,fill:'#D93A2E',opacity:0});
    parts[bi].push({el:c,ang:rnd()*Math.PI*2,rad:Math.sqrt(rnd()),
                    ph:rnd()*6.28});
  }
  var drop=el('path',{d:'M'+cx+' 66 q11 16 11 24 a11 10 0 1 1 -22 0 q0-8 11-24z',
                      fill:'#D93A2E',opacity:0});
  drop.setAttribute('class','drop');
});
var running=false;
$('.temp').oninput=function(){$('.tval').textContent=this.value+' ℃';
  $('.hotlab').textContent=this.value;};
function spread(bi,frac,t){
  /* frac: 扩散完成度 0..1；微粒从滴入点向外散开并持续抖动 */
  var cx=centers[bi];
  parts[bi].forEach(function(p){
    var r=p.rad*frac;
    var x=cx+Math.cos(p.ang)*r*92+3.2*Math.sin(t*2.4+p.ph);
    var y=140+ (0.5+0.5*Math.sin(p.ang))*0 + p.rad*0; /* 占位，下行覆盖 */
    y=150+Math.abs(Math.sin(p.ang))*r*178*(0.35+0.65*p.rad)
      +3.2*Math.cos(t*2.1+p.ph);
    if(y>334)y=334;
    p.el.setAttribute('cx',x);p.el.setAttribute('cy',y);
    p.el.setAttribute('opacity',frac<=0?0:0.28+0.62*Math.min(1,frac*1.6));
  });
  var w=$$('.beaker')[bi].querySelector('.water');
  w.setAttribute('fill',frac>0.97?'#F6C9C4':'#DCEEF7');
  w.setAttribute('opacity',0.55+0.4*frac);
}
function reset(){
  running=false;
  $$('.drop').forEach(function(d){d.setAttribute('opacity',0);});
  spread(0,0,0);spread(1,0,0);
  $('.r-t').textContent='0 s';$('.r-cold').textContent='0%';$('.r-hot').textContent='0%';
  $('.concl').innerHTML='先预测：哪一杯先整体变红？点「滴入」验证。';
}
$('.reset').onclick=reset;
$('.run').onclick=function(){
  if(running)return;running=true;reset();running=true;
  var Th=+$('.temp').value;
  /* 模型：整体变红所需时间随温度升高而缩短（10℃ 约 90s，50℃ 约 22s） */
  var tCold=90,tHot=90*Math.exp(-(Th-10)*0.028);
  $$('.drop').forEach(function(d){d.setAttribute('opacity',1);});
  var simT=0,last=null;
  function fr(ts){
    if(!running)return;
    if(last===null)last=ts;
    simT+=(ts-last)/1000*14;last=ts;      /* 14 倍速播放 */
    var fc=Math.min(1,simT/tCold),fh=Math.min(1,simT/tHot);
    spread(0,Math.sqrt(fc),simT);spread(1,Math.sqrt(fh),simT);
    $('.r-t').textContent=simT.toFixed(0)+' s';
    $('.r-cold').textContent=Math.round(fc*100)+'%';
    $('.r-hot').textContent=Math.round(fh*100)+'%';
    if(fh>=1&&!fr.doneHot){fr.doneHot=simT;
      $('.concl').innerHTML='热水已整体变红（约 <b>'+simT.toFixed(0)+' s</b>），冷水还在慢慢扩散……';}
    if(fc<1){requestAnimationFrame(fr);}
    else{
      $('.concl').innerHTML='结论：热水约 <b>'+tHot.toFixed(0)+' s</b> 变红，冷水约 <b>'
        +tCold+' s</b>。温度越高，微粒运动越剧烈，<b>扩散越快</b>（时间为模型示意）。';
      running=false;
    }
  }
  requestAnimationFrame(fr);
};
reset();
'''
    return _vx('diffusion', controls, svg, readout, script)


# ---- 2.2 搭分子（混合）：点选原子放入、拖动连接，检查构成与键角 ----
def vx_molecule():
    controls = ('<label>目标分子</label>'
                + _seg('target', [('H2O', '水 H₂O'), ('CO2', '二氧化碳 CO₂')], 0)
                + '<span class="grp"><label>添加原子</label>'
                  '<button type="button" data-add="H">＋ 氢 H</button>'
                  '<button type="button" data-add="O">＋ 氧 O</button>'
                  '<button type="button" data-add="C">＋ 碳 C</button></span>'
                  '<button type="button" class="go check">检查模型</button>'
                  '<button type="button" class="reset">清空</button>')
    svg = '''<svg viewBox="0 0 960 400" class="stage-svg" style="touch-action:none;">
<rect width="960" height="400" fill="#F7FAFB"/>
<g class="bonds"></g><g class="atoms"></g>
<text x="480" y="378" text-anchor="middle" font-size="14.5" fill="#93A5AE">点「添加原子」放入，拖动原子让它们靠拢相连；双击原子可移除。球的大小只区分种类，不代表真实比例。</text>
</svg>'''
    readout = ('<span>已放入：<b class="r-comp">—</b></span>'
               '<span>连接：<b class="r-bond">—</b></span>'
               '<span class="concl">先想一想：1 个水分子由几个什么原子构成？把它们搭出来。</span>')
    script = r'''
var NS='http://www.w3.org/2000/svg';
var SPEC={H:{r:23,fill:'#F4F7F9',stroke:'#8FA9B5',txt:'#4B6472'},
          O:{r:35,fill:'#E06A5A',stroke:'#B23A2C',txt:'#fff'},
          C:{r:33,fill:'#4A5560',stroke:'#2B333B',txt:'#fff'}};
var atoms=[],svg=$('.stage-svg');
function target(){return $('[data-seg="target"] button.on').dataset.v;}
function toSVG(e){var r=svg.getBoundingClientRect();
  return {x:(e.clientX-r.left)*960/r.width,y:(e.clientY-r.top)*400/r.height};}
function bonds(){
  var bs=[];
  for(var i=0;i<atoms.length;i++)for(var j=i+1;j<atoms.length;j++){
    var a=atoms[i],b=atoms[j];
    var d=Math.hypot(a.x-b.x,a.y-b.y);
    if(d<SPEC[a.k].r+SPEC[b.k].r+26)bs.push([i,j]);
  }
  return bs;
}
function draw(){
  var bg=$('.bonds'),ag=$('.atoms');bg.innerHTML='';ag.innerHTML='';
  bonds().forEach(function(pr){
    var a=atoms[pr[0]],b=atoms[pr[1]];
    var l=document.createElementNS(NS,'line');
    l.setAttribute('x1',a.x);l.setAttribute('y1',a.y);
    l.setAttribute('x2',b.x);l.setAttribute('y2',b.y);
    l.setAttribute('stroke','#8FA9B5');l.setAttribute('stroke-width',11);
    l.setAttribute('stroke-linecap','round');bg.appendChild(l);
  });
  atoms.forEach(function(a,idx){
    var g=document.createElementNS(NS,'g');
    g.setAttribute('style','cursor:grab;');
    var c=document.createElementNS(NS,'circle');
    c.setAttribute('cx',a.x);c.setAttribute('cy',a.y);c.setAttribute('r',SPEC[a.k].r);
    c.setAttribute('fill',SPEC[a.k].fill);c.setAttribute('stroke',SPEC[a.k].stroke);
    c.setAttribute('stroke-width',2.4);g.appendChild(c);
    var t=document.createElementNS(NS,'text');
    t.setAttribute('x',a.x);t.setAttribute('y',a.y+8);t.setAttribute('text-anchor','middle');
    t.setAttribute('font-size',24);t.setAttribute('font-weight',800);
    t.setAttribute('fill',SPEC[a.k].txt);t.textContent=a.k;g.appendChild(t);
    g.addEventListener('pointerdown',function(e){
      e.preventDefault();var p=toSVG(e),dx=a.x-p.x,dy=a.y-p.y;
      function mv(ev){var q=toSVG(ev);
        a.x=Math.max(40,Math.min(920,q.x+dx));
        a.y=Math.max(44,Math.min(336,q.y+dy));draw();}
      function up(){removeEventListener('pointermove',mv);
        removeEventListener('pointerup',up);}
      addEventListener('pointermove',mv);addEventListener('pointerup',up);
    });
    g.addEventListener('dblclick',function(){atoms.splice(idx,1);draw();report();});
    ag.appendChild(g);
  });
}
function counts(){var c={H:0,O:0,C:0};atoms.forEach(function(a){c[a.k]++;});return c;}
function report(){
  var c=counts(),parts=[];
  ['H','C','O'].forEach(function(k){if(c[k])parts.push(k+' × '+c[k]);});
  $('.r-comp').textContent=parts.length?parts.join('，'):'—';
  $('.r-bond').textContent=atoms.length?bonds().length+' 处相连':'—';
}
$$('[data-add]').forEach(function(b){b.onclick=function(){
  if(atoms.length>=7){$('.concl').innerHTML='原子够多了，先检查或清空再搭。';return;}
  var n=atoms.length;
  atoms.push({k:b.dataset.add,x:300+(n%4)*120,y:150+Math.floor(n/4)*130});
  draw();report();
};});
$$('[data-seg="target"] button').forEach(function(b){b.onclick=function(){
  $$('[data-seg="target"] button').forEach(function(x){x.classList.toggle('on',x===b);});
  atoms=[];draw();report();
  $('.concl').innerHTML=target()==='H2O'
    ?'目标：水分子。想一想它由几个什么原子构成，把它们搭出来。'
    :'目标：二氧化碳分子。碳原子在中间，两个氧原子在两侧——是什么形状？';
};});
$('.reset').onclick=function(){atoms=[];draw();report();
  $('.concl').innerHTML='已清空，重新搭一个。';};
function angle(a,b,c){ /* ∠abc，b 为顶点 */
  var v1=[a.x-b.x,a.y-b.y],v2=[c.x-b.x,c.y-b.y];
  var cos=(v1[0]*v2[0]+v1[1]*v2[1])/(Math.hypot(v1[0],v1[1])*Math.hypot(v2[0],v2[1]));
  return Math.acos(Math.max(-1,Math.min(1,cos)))*180/Math.PI;
}
$('.check').onclick=function(){
  var c=counts(),t=target(),bs=bonds();
  function say(m){$('.concl').innerHTML=m;}
  if(t==='H2O'){
    if(!(c.H===2&&c.O===1&&c.C===0))
      return say('构成不对：1 个水分子由 <b>2 个氢原子和 1 个氧原子</b>构成（H₂O 的下标 2 就是氢的个数）。');
    if(bs.length<2)return say('个数对了，但还没连上：把两个氢原子拖到氧原子旁边相连。');
    var o=atoms.filter(function(a){return a.k==='O';})[0];
    var hs=atoms.filter(function(a){return a.k==='H';});
    var ang=angle(hs[0],o,hs[1]);
    if(ang>150)return say('连上了，但水分子不是直线形：两个氢原子应在氧原子<b>同侧</b>，夹角约 104.5°（你现在约 '+ang.toFixed(0)+'°）。');
    if(ang<70)return say('夹角太小了（约 '+ang.toFixed(0)+'°），把两个氢原子分开一些，目标约 104.5°。');
    return say('搭对了！H₂O：2 个氢 + 1 个氧，夹角约 '+ang.toFixed(0)+'°（真实约 104.5°，弯曲形）。'
      +'记住模型只表示<b>连接关系</b>，不表示真实大小比例。');
  }else{
    if(!(c.C===1&&c.O===2&&c.H===0))
      return say('构成不对：1 个二氧化碳分子由 <b>1 个碳原子和 2 个氧原子</b>构成（CO₂）。');
    if(bs.length<2)return say('个数对了，但还没连上：碳原子放中间，两个氧原子拖到它两侧相连。');
    var cc=atoms.filter(function(a){return a.k==='C';})[0];
    var os=atoms.filter(function(a){return a.k==='O';});
    var ang2=angle(os[0],cc,os[1]);
    if(ang2<150)return say('二氧化碳分子是<b>直线形</b>（O—C—O，夹角约 180°），你现在约 '+ang2.toFixed(0)+'°，把氧原子移到碳的两侧。');
    return say('搭对了！CO₂：O—C—O 直线形，夹角约 '+ang2.toFixed(0)+'°。'
      +'和水分子对比：原子个数、排列不同，分子就不同，物质的性质也不同。');
  }
};
draw();report();
'''
    return _vx('molecule', controls, svg, readout, script)


# ---- 2.3 原子推断（2D）：调质子/中子/电子数，推元素、电性与相对原子质量 ----
def vx_atom():
    controls = ('<span class="grp"><label>质子数 <b class="pv">8</b></label>'
                '<input type="range" class="p" min="1" max="12" step="1" value="8"></span>'
                '<span class="grp"><label>中子数 <b class="nv">8</b></label>'
                '<input type="range" class="n" min="0" max="14" step="1" value="8"></span>'
                '<span class="grp"><label>核外电子数 <b class="ev">8</b></label>'
                '<input type="range" class="e" min="0" max="14" step="1" value="8"></span>'
                '<span class="grp"><label>快捷</label>'
                '<button type="button" data-preset="1,0,1">氢</button>'
                '<button type="button" data-preset="6,6,6">碳</button>'
                '<button type="button" data-preset="8,8,8">氧</button>'
                '<button type="button" data-preset="11,12,11">钠</button></span>')
    svg = '''<svg viewBox="0 0 960 400">
<rect width="960" height="400" fill="#F7FAFB"/>
<g class="model"></g>
<g font-size="15.5" fill="#4B6472">
<circle cx="700" cy="96" r="11" fill="#E08A72" stroke="#B23A2C"/><text x="720" y="102">质子（带正电）</text>
<circle cx="700" cy="132" r="11" fill="#C9D2D9" stroke="#7E8A92"/><text x="720" y="138">中子（不带电）</text>
<circle cx="700" cy="168" r="11" fill="#2A6BA8"/><text x="720" y="174" fill="#4B6472">核外电子（带负电）</text>
</g>
<text x="480" y="382" text-anchor="middle" font-size="14.5" fill="#93A5AE">结构示意，未按真实比例（原子核实际极小）</text>
</svg>'''
    readout = ('<span>元素：<b class="r-el">—</b></span>'
               '<span>电性：<b class="r-charge">—</b></span>'
               '<span>相对原子质量 ≈ <b class="r-mass">—</b></span>'
               '<span class="concl"></span>')
    script = r'''
var NS='http://www.w3.org/2000/svg';
var EL=['','氢 H','氦 He','锂 Li','铍 Be','硼 B','碳 C','氮 N','氧 O','氟 F','氖 Ne','钠 Na','镁 Mg'];
function update(){
  var p=+$('.p').value,n=+$('.n').value,e=+$('.e').value;
  $('.pv').textContent=p;$('.nv').textContent=n;$('.ev').textContent=e;
  var g=$('.model');g.innerHTML='';
  var cx=360,cy=196;
  function el(t,at){var x=document.createElementNS(NS,t);
    for(var k in at)x.setAttribute(k,at[k]);g.appendChild(x);return x;}
  var shells=[2,8,8],left=e,radii=[86,138,182];
  for(var s=0;s<3&&left>0;s++){
    el('circle',{cx:cx,cy:cy,r:radii[s],fill:'none',stroke:'#16909F',
      'stroke-width':1.6,'stroke-dasharray':'6 7',opacity:0.75});
    var cnt=Math.min(shells[s],left);left-=cnt;
    for(var i=0;i<cnt;i++){
      var a=-Math.PI/2+i*2*Math.PI/cnt+s*0.5;
      var x=cx+radii[s]*Math.cos(a),y=cy+radii[s]*Math.sin(a);
      el('circle',{cx:x,cy:y,r:11,fill:'#2A6BA8',stroke:'#fff','stroke-width':1.6});
      var t=el('text',{x:x,y:y+5,'text-anchor':'middle','font-size':13,
        'font-weight':800,fill:'#fff'});t.textContent='−';
    }
  }
  /* 原子核：质子与中子交错堆积 */
  var tot=p+n,cols=Math.ceil(Math.sqrt(tot*1.5)),k=0;
  var items=[];
  for(var i2=0;i2<tot;i2++)items.push(i2%2===0&&items.filter(function(v){return v;}).length<p);
  var pc=items.filter(function(v){return v;}).length;
  for(var j=0;j<items.length&&pc<p;j++)if(!items[j]){items[j]=true;pc++;}
  items.forEach(function(isP,idx){
    var row=Math.floor(idx/cols),col=idx%cols;
    var rows=Math.ceil(tot/cols);
    var x=cx+(col-(cols-1)/2)*25,y=cy+(row-(rows-1)/2)*23;
    el('circle',{cx:x,cy:y,r:12.5,fill:isP?'#E08A72':'#C9D2D9',
      stroke:isP?'#B23A2C':'#7E8A92','stroke-width':1.3});
    if(isP){var t2=el('text',{x:x,y:y+5,'text-anchor':'middle','font-size':12,
      'font-weight':800,fill:'#fff'});t2.textContent='+';}
  });
  $('.r-el').textContent=EL[p]+'（质子数 '+p+' 决定）';
  var q=p-e;
  $('.r-charge').textContent=q===0?'不显电性（质子数 = 电子数）'
    :(q>0?'带 '+q+' 个单位正电荷（阳离子）':'带 '+(-q)+' 个单位负电荷（阴离子）');
  $('.r-mass').textContent=(p+n)+'（质子数 + 中子数）';
  $('.concl').innerHTML='推断：<b>质子数决定元素种类</b>；中子数只影响质量'
    +(p===1&&n===0?'（氢原子核内没有中子）':'')
    +'；电子数与质子数相等时原子不显电性，不等时形成离子。试试只改中子数——元素变了吗？';
}
['.p','.n','.e'].forEach(function(s){$(s).oninput=update;});
$$('[data-preset]').forEach(function(b){b.onclick=function(){
  var v=b.dataset.preset.split(',');
  $('.p').value=v[0];$('.n').value=v[1];$('.e').value=v[2];update();};});
update();
'''
    return _vx('atom', controls, svg, readout, script)


# ---- 3.1 测密度（混合）：天平加砝码/游码调平 → 量筒排水 → ρ=m/V ----
def vx_density():
    controls = ('<label>待测物体</label>'
                + _seg('obj', [('eraser', '橡皮'), ('stone', '石块'), ('iron', '铁块')], 1)
                + '<span class="grp"><label>砝码</label>'
                  '<button type="button" data-w="50">50 g</button>'
                  '<button type="button" data-w="20">20 g</button>'
                  '<button type="button" data-w="10">10 g</button>'
                  '<button type="button" data-w="5">5 g</button>'
                  '<button type="button" class="clearw">取下砝码</button></span>'
                  '<span class="grp"><label>游码 <b class="rval">0.0 g</b></label>'
                  '<input type="range" class="rider" min="0" max="5" step="0.2" value="0"></span>'
                  '<button type="button" class="go dip">把物体放入量筒</button>'
                  '<button type="button" class="reset">换一个重测</button>')
    svg = '''<svg viewBox="0 0 960 400">
<rect width="960" height="400" fill="#F7FAFB"/>
<g class="balance"></g><g class="cyl"></g>
<text x="300" y="46" text-anchor="middle" font-size="17" font-weight="700" fill="#4B6472">① 托盘天平测质量 m（左物右码）</text>
<text x="760" y="46" text-anchor="middle" font-size="17" font-weight="700" fill="#4B6472">② 量筒排水测体积 V</text>
</svg>'''
    readout = ('<span>砝码+游码：<b class="r-read">0.0 g</b></span>'
               '<span>质量 m：<b class="r-m">未测</b></span>'
               '<span>体积 V：<b class="r-v">未测</b></span>'
               '<span>密度 ρ=m/V：<b class="r-rho">—</b></span>'
               '<span class="concl">先测质量还是先测体积？想一想顺序为什么重要，再动手。</span>')
    script = r'''
var NS='http://www.w3.org/2000/svg';
var OBJ={eraser:{name:'橡皮',m:24.6,v:18,rho:'约 1.37 g/cm³'},
         stone:{name:'石块',m:54.0,v:20,rho:'2.70 g/cm³'},
         iron:{name:'铁块',m:79.0,v:10,rho:'7.90 g/cm³'}};
var weights=[],wet=false,dipped=false,mDone=null;
function obj(){return OBJ[$('[data-seg="obj"] button.on').dataset.v];}
function el(g,t,at){var x=document.createElementNS(NS,t);
  for(var k in at)x.setAttribute(k,at[k]);g.appendChild(x);return x;}
function draw(){
  var o=obj(),sum=weights.reduce(function(a,b){return a+b;},0)+(+$('.rider').value);
  var mEff=o.m+(wet?0.8:0);
  var tilt=Math.max(-9,Math.min(9,(sum-mEff)*1.1));   /* 右重则右沉 */
  var g=$('.balance');g.innerHTML='';
  el(g,'rect',{x:150,y:330,width:300,height:16,rx:6,fill:'#2E4A44'});
  el(g,'rect',{x:292,y:170,width:16,height:162,fill:'#9AA0A6'});
  var beam=el(g,'g',{transform:'rotate('+tilt+' 300 168)'});
  el(beam,'rect',{x:130,y:160,width:340,height:11,rx:5,fill:'#6E7A82'});
  el(beam,'path',{d:'M300 138 L286 162 L314 162 Z',fill:'#B97213'});
  [[168,'obj'],[432,'wts']].forEach(function(pr){
    var x=pr[0];
    el(beam,'path',{d:'M'+x+' 168 L'+(x-44)+' 238 M'+x+' 168 L'+(x+44)+' 238',
      stroke:'#8FA3AD','stroke-width':2.4,fill:'none'});
    el(beam,'path',{d:'M'+(x-56)+' 238 Q'+x+' 262 '+(x+56)+' 238 L'+(x+48)+' 230 '
      +'Q'+x+' 250 '+(x-48)+' 230 Z',fill:'#C9CBCE',stroke:'#9AA0A6','stroke-width':1.6});
  });
  if(!dipped){
    el(beam,'rect',{x:138,y:196,width:60,height:36,rx:7,
      fill:o.name==='铁块'?'#5A646E':(o.name==='石块'?'#9A8F7E':'#E8A0B4'),
      stroke:'#6E7A82','stroke-width':1.8});
    var t=el(beam,'text',{x:168,y:219,'text-anchor':'middle','font-size':15,
      'font-weight':700,fill:'#fff'});t.textContent=o.name+(wet?'（湿）':'');
  }
  weights.forEach(function(w,i){
    var x=404+(i%3)*28,y=214-Math.floor(i/3)*26;
    el(beam,'rect',{x:x,y:y,width:24,height:20,rx:3,fill:'#C9A24A',stroke:'#9A7A2E'});
    var t2=el(beam,'text',{x:x+12,y:y+15,'text-anchor':'middle','font-size':11.5,
      'font-weight':700,fill:'#5A4630'});t2.textContent=w;
  });
  /* 标尺与游码 */
  el(g,'rect',{x:196,y:288,width:208,height:13,rx:4,fill:'#E4EDF1',stroke:'#B9CBD4'});
  for(var i2=0;i2<=10;i2++)
    el(g,'line',{x1:202+i2*19.6,y1:288,x2:202+i2*19.6,y2:i2%5===0?300:295,
      stroke:'#7A8C95','stroke-width':1.4});
  var rx=202+(+$('.rider').value)/5*196;
  el(g,'rect',{x:rx-6,y:282,width:12,height:25,rx:3,fill:'#B23A2C'});
  var st=el(g,'text',{x:300,y:322,'text-anchor':'middle','font-size':13.5,fill:'#93A5AE'});
  st.textContent='游码标尺 0–5 g';
  /* 量筒 */
  var c=$('.cyl');c.innerHTML='';
  var v0=50,v1=dipped?v0+o.v:v0;
  function yOf(v){return 340-v*2.45;}
  el(c,'path',{d:'M706 84 L706 330 Q706 346 722 346 L798 346 Q814 346 814 330 L814 84',
    fill:'#EFF6FA',stroke:'#9FBCCB','stroke-width':3});
  el(c,'rect',{x:710,y:yOf(v1),width:100,height:340-yOf(v1),fill:'#7FB8D8',opacity:0.75});
  if(dipped)el(c,'rect',{x:736,y:yOf(v1)+8,width:48,height:34,rx:7,
    fill:o.name==='铁块'?'#5A646E':(o.name==='石块'?'#9A8F7E':'#E8A0B4'),
    stroke:'#6E7A82','stroke-width':1.8});
  for(var v=0;v<=100;v+=10){
    el(c,'line',{x1:706,y1:yOf(v),x2:v%20===0?730:720,y2:yOf(v),
      stroke:'#5A7A8C','stroke-width':1.6});
    if(v%20===0){var lt=el(c,'text',{x:696,y:yOf(v)+5,'text-anchor':'end',
      'font-size':13,fill:'#5A7A8C'});lt.textContent=v;}
  }
  var vt=el(c,'text',{x:760,y:372,'text-anchor':'middle','font-size':14.5,fill:'#4B6472'});
  vt.textContent=dipped?('液面 '+v1+' mL（初读数 50 mL）'):'水面 50 mL';
  /* 读数与判定 */
  $('.rval').textContent=(+$('.rider').value).toFixed(1)+' g';
  $('.r-read').textContent=sum.toFixed(1)+' g'
    +(weights.length?'（砝码 '+weights.join('+')+' + 游码）':'');
  var balanced=Math.abs(sum-mEff)<0.11&&!dipped;
  if(mDone!==null&&!dipped&&!balanced){mDone=null;$('.r-m').textContent='未测';}
  if(balanced&&mDone===null){
    mDone=sum;
    $('.r-m').textContent=mDone.toFixed(1)+' g ✓ 横梁平衡';
    $('.concl').innerHTML='天平平衡！m = 砝码总质量 + 游码 = <b>'+mDone.toFixed(1)
      +' g</b>。接着把物体放入量筒测体积。';
  }else if(!dipped&&mDone===null){
    $('.concl').innerHTML=sum<mEff?'右盘偏轻，横梁向左倾——再加砝码或右移游码。'
      :'右盘偏重——取下砝码或左移游码。加减砝码要用镊子（这里点按钮代替）。';
  }
  if(dipped){
    $('.r-v').textContent=o.v+' cm³（'+v1+' − 50 = '+o.v+' mL）';
    if(mDone!==null){
      var rho=mDone/o.v;
      $('.r-rho').textContent=rho.toFixed(2)+' g/cm³ = '+(rho*1000).toFixed(0)+' kg/m³';
      $('.concl').innerHTML='结论：ρ = m/V = '+mDone.toFixed(1)+' ÷ '+o.v+' = <b>'
        +rho.toFixed(2)+' g/cm³</b>（'+o.name+'参考值 '+o.rho+'）。'
        +(wet?'注意：你先沾水后称量，质量偏大，密度也偏大——应<b>先测质量、再测体积</b>。'
             :'顺序正确：先测质量、再测体积，避免沾水使质量偏大。');
    }else{
      $('.concl').innerHTML='体积测好了，但质量还没测——物体已沾水，再称质量会<b>偏大</b>。'
        +'点「换一个重测」，这次先称质量。';
    }
  }
}
$$('[data-w]').forEach(function(b){b.onclick=function(){
  if(weights.length>=6)return;weights.push(+b.dataset.w);
  weights.sort(function(a,b2){return b2-a;});draw();};});
$('.clearw').onclick=function(){weights=[];draw();};
$('.rider').oninput=draw;
$('.dip').onclick=function(){
  if(dipped)return;dipped=true;
  if(mDone===null)wet=true;
  draw();
};
function reset(){weights=[];wet=false;dipped=false;mDone=null;
  $('.rider').value=0;$('.r-m').textContent='未测';$('.r-v').textContent='未测';
  $('.r-rho').textContent='—';
  $('.concl').innerHTML='先测质量还是先测体积？想一想顺序为什么重要，再动手。';
  draw();}
$('.reset').onclick=reset;
$$('[data-seg="obj"] button').forEach(function(b){b.onclick=function(){
  $$('[data-seg="obj"] button').forEach(function(x){x.classList.toggle('on',x===b);});
  reset();};});
draw();
'''
    return _vx('density', controls, svg, readout, script)


# ---- 3.2 冰的熔化（2D）：火力为变量，温度—时间曲线与熔化平台 ----
def vx_icemelt():
    controls = ('<label>加热火力</label>'
                + _seg('fire', [('0.6', '小火'), ('1', '中火'), ('1.7', '大火')], 1)
                + '<button type="button" class="go run">开始加热</button>'
                  '<button type="button" class="reset">重置</button>'
                  '<span class="grp"><label>进度</label>'
                  '<input type="range" class="scrub" min="0" max="100" step="0.5" value="0"></span>')
    svg = '''<svg viewBox="0 0 960 400">
<rect width="960" height="400" fill="#F7FAFB"/>
<g class="beaker"></g><g class="chart"></g>
<text x="180" y="46" text-anchor="middle" font-size="17" font-weight="700" fill="#4B6472">碎冰 · 水浴加热</text>
<text x="640" y="46" text-anchor="middle" font-size="17" font-weight="700" fill="#4B6472">温度—时间图像</text>
</svg>'''
    readout = ('<span>时间：<b class="r-t">0 min</b></span>'
               '<span>温度：<b class="r-temp">−6 ℃</b></span>'
               '<span>状态：<b class="r-state">固态（冰）</b></span>'
               '<span>已熔化：<b class="r-melt">0%</b></span>'
               '<span class="concl">预测：加热时温度会一直上升吗？换不同火力，熔化平台会怎样变？</span>')
    script = r'''
var NS='http://www.w3.org/2000/svg';
function el(g,t,at){var x=document.createElementNS(NS,t);
  for(var k in at)x.setAttribute(k,at[k]);g.appendChild(x);return x;}
function power(){return +$('[data-seg="fire"] button.on').dataset.v;}
/* 分段模型：-6℃ 升到 0℃ → 0℃ 平台熔化 → 水升温（比热容大，升温较慢） */
function phases(P){return {t1:3/P,t2:3/P+7/P,t3:3/P+7/P+5/P};}
function tempAt(t,P){
  var ph=phases(P);
  if(t<ph.t1)return -6+6*t/ph.t1;
  if(t<ph.t2)return 0;
  return Math.min(24,(t-ph.t2)*24/(ph.t3-ph.t2));
}
function meltAt(t,P){var ph=phases(P);
  return Math.max(0,Math.min(1,(t-ph.t1)/(ph.t2-ph.t1)));}
var CH={x:430,y:76,w:440,h:262,tmax:18};
function xOf(t){return CH.x+t/CH.tmax*CH.w;}
function yOf(T){return CH.y+CH.h-(T+8)/34*CH.h;}
function draw(t){
  var P=power(),T=tempAt(t,P),melt=meltAt(t,P);
  var g=$('.beaker');g.innerHTML='';
  el(g,'path',{d:'M96 300 L264 300 L252 344 L108 344 Z',fill:'#F6C9A0',
    stroke:'#D99A5B','stroke-width':2.4});
  var fl=el(g,'path',{d:'M180 300 q-16-26 0-44 q16 18 0 44z',fill:'#E8762C',opacity:0.9});
  fl.setAttribute('transform','translate(180 300) scale('+(0.6+P*0.55)+') translate(-180 -300)');
  el(g,'path',{d:'M104 118 L112 292 Q114 306 128 306 L232 306 Q246 306 248 292 L256 118',
    fill:'#EFF6FA',stroke:'#9FBCCB','stroke-width':3});
  var waterY=306-(306-168)*(0.25+0.75*melt);
  el(g,'rect',{x:116,y:waterY,width:128,height:302-waterY,fill:'#7FB8D8',opacity:0.55});
  var iceH=(1-melt)*86;
  if(iceH>3)el(g,'path',{d:'M122 '+(waterY-iceH)+' l26-12 l24 8 l26-10 l24 12 l16 6 l-4 '
    +(iceH+8)+' l-108 0z',fill:'#EAF6FC',stroke:'#A9C6D8','stroke-width':2});
  el(g,'rect',{x:172,y:96,width:9,height:150,rx:4,fill:'#DCE8EE',stroke:'#9FBCCB'});
  var colY=246-(T+8)/34*138;
  el(g,'rect',{x:174.5,y:colY,width:4,height:246-colY,fill:'#D93A2E'});
  el(g,'circle',{cx:176.5,cy:252,r:10,fill:'#D93A2E'});
  var tt=el(g,'text',{x:180,y:382,'text-anchor':'middle','font-size':15,fill:'#4B6472'});
  tt.textContent='温度计玻璃泡埋入冰中，不碰杯底';
  var c=$('.chart');c.innerHTML='';
  el(c,'line',{x1:CH.x,y1:CH.y+CH.h,x2:CH.x+CH.w+14,y2:CH.y+CH.h,stroke:'#7A8C95','stroke-width':2});
  el(c,'line',{x1:CH.x,y1:CH.y+CH.h,x2:CH.x,y2:CH.y-8,stroke:'#7A8C95','stroke-width':2});
  [-5,0,5,10,15,20].forEach(function(Tv){
    el(c,'line',{x1:CH.x-6,y1:yOf(Tv),x2:CH.x,y2:yOf(Tv),stroke:'#7A8C95','stroke-width':1.6});
    var lt=el(c,'text',{x:CH.x-12,y:yOf(Tv)+5,'text-anchor':'end','font-size':13.5,fill:'#5A7A8C'});
    lt.textContent=Tv;
  });
  for(var tm=0;tm<=18;tm+=3){
    var lt2=el(c,'text',{x:xOf(tm),y:CH.y+CH.h+22,'text-anchor':'middle','font-size':13.5,fill:'#5A7A8C'});
    lt2.textContent=tm;
  }
  var ax=el(c,'text',{x:CH.x+CH.w+8,y:CH.y+CH.h+22,'font-size':14,fill:'#5A7A8C'});
  ax.textContent='min';
  var ay=el(c,'text',{x:CH.x-16,y:CH.y-16,'font-size':14,fill:'#5A7A8C'});
  ay.textContent='℃';
  el(c,'line',{x1:CH.x,y1:yOf(0),x2:CH.x+CH.w,y2:yOf(0),stroke:'#B97213',
    'stroke-width':1.6,'stroke-dasharray':'6 5',opacity:0.8});
  var ph=phases(P);
  el(c,'rect',{x:xOf(ph.t1),y:CH.y,width:xOf(ph.t2)-xOf(ph.t1),height:CH.h,
    fill:'#FDF3E0',opacity:0.75});
  var pl=el(c,'text',{x:(xOf(ph.t1)+xOf(ph.t2))/2,y:CH.y+24,'text-anchor':'middle',
    'font-size':14.5,'font-weight':700,fill:'#B97213'});
  pl.textContent='熔化中 · 0 ℃ 不变';
  var d='';
  for(var s=0;s<=t;s+=0.12)d+=(s===0?'M':'L')+xOf(s).toFixed(1)+' '+yOf(tempAt(s,P)).toFixed(1)+' ';
  if(t>0)el(c,'path',{d:d,fill:'none',stroke:'#0E6E7E','stroke-width':3.4,
    'stroke-linejoin':'round'});
  el(c,'circle',{cx:xOf(t),cy:yOf(T),r:6.5,fill:'#B23A2C',stroke:'#fff','stroke-width':2});
  $('.r-t').textContent=t.toFixed(1)+' min';
  $('.r-temp').textContent=T.toFixed(1).replace('-','−')+' ℃';
  $('.r-state').textContent=melt<=0?'固态（冰）':(melt>=1?'液态（水）':'固液共存（冰水混合物）');
  $('.r-melt').textContent=Math.round(melt*100)+'%';
  $('.scrub').value=t/CH.tmax*100;
  if(t>=ph.t2&&t<ph.t3)
    $('.concl').innerHTML='冰已全部熔化，继续吸热，水温开始上升。回看图像：<b>水平段</b>就是冰的熔化过程。';
  else if(melt>0&&melt<1)
    $('.concl').innerHTML='正在熔化：持续吸热，温度却保持 <b>0 ℃</b> 不变——热量用来破坏冰的内部结构。';
}
var playing=false,curT=0;
$('.run').onclick=function(){
  if(playing)return;playing=true;curT=0;
  var last=null;
  function fr(ts){
    if(last===null)last=ts;
    curT+=(ts-last)/1000*1.6;last=ts;
    if(curT>=CH.tmax){curT=CH.tmax;draw(curT);playing=false;
      var P=power(),ph=phases(P);
      $('.concl').innerHTML='结论：冰是晶体，有固定熔点 <b>0 ℃</b>；熔化时吸热但温度不变。'
        +'火力越大，平台越<b>短</b>（本次约 '+(ph.t2-ph.t1).toFixed(1)+' min），但平台温度始终是 0 ℃。';
      return;}
    draw(curT);requestAnimationFrame(fr);
  }
  requestAnimationFrame(fr);
};
$('.scrub').oninput=function(){curT=+this.value/100*CH.tmax;draw(curT);};
$('.reset').onclick=function(){curT=0;draw(0);
  $('.concl').innerHTML='预测：加热时温度会一直上升吗？换不同火力，熔化平台会怎样变？';};
$$('[data-seg="fire"] button').forEach(function(b){b.onclick=function(){
  $$('[data-seg="fire"] button').forEach(function(x){x.classList.toggle('on',x===b);});
  draw(curT);};});
draw(0);
'''
    return _vx('icemelt', controls, svg, readout, script)


# ---- 4.1 橡皮泥等高线（混合）：等高距/峰高为变量，俯视等高线 + 剖面 ----
def vx_contour():
    controls = ('<span class="grp"><label>等高距 <b class="ival">100 m</b></label>'
                '<input type="range" class="interval" min="50" max="200" step="50" value="100"></span>'
                '<span class="grp"><label>东峰高度 <b class="hval">620 m</b></label>'
                '<input type="range" class="peak" min="420" max="780" step="20" value="620"></span>'
                '<button type="button" class="go slice">逐层水平切开看</button>')
    svg = '''<svg viewBox="0 0 960 400">
<rect width="960" height="400" fill="#F7FAFB"/>
<g class="topo"></g><g class="profile"></g>
<text x="300" y="44" text-anchor="middle" font-size="17" font-weight="700" fill="#4B6472">俯视：等高线地形图</text>
<text x="760" y="44" text-anchor="middle" font-size="17" font-weight="700" fill="#4B6472">侧面：山体剖面</text>
</svg>'''
    readout = ('<span>等高线：<b class="r-lines">—</b></span>'
               '<span>西坡（陡）线距：<b class="r-steep">—</b></span>'
               '<span>东坡（缓）线距：<b class="r-gentle">—</b></span>'
               '<span class="concl">西峰 760 m、东峰可调，两峰之间是鞍部。等高距越小，线越密、细节越多。</span>')
    script = r'''
var NS='http://www.w3.org/2000/svg';
function el(g,t,at){var x=document.createElementNS(NS,t);
  for(var k in at)x.setAttribute(k,at[k]);g.appendChild(x);return x;}
/* 高度场：西峰陡、东峰缓，叠加成双峰 + 鞍部（单位 m，x/y 为图面坐标） */
function heightAt(x,y,eastH){
  var dx1=(x-215)/88,dy1=(y-205)/104;
  var dx2=(x-420)/118,dy2=(y-205)/118;
  return 730*Math.exp(-(dx1*dx1+dy1*dy1))+eastH*Math.exp(-(dx2*dx2+dy2*dy2));
}
/* marching squares 提取一条等高线 */
function contourPath(level,eastH){
  var x0=60,x1=560,y0=64,y1=356,step=7,d='';
  function H(x,y){return heightAt(x,y,eastH);}
  for(var y=y0;y<y1;y+=step)for(var x=x0;x<x1;x+=step){
    var v=[H(x,y),H(x+step,y),H(x+step,y+step),H(x,y+step)];
    var idx=(v[0]>level?8:0)|(v[1]>level?4:0)|(v[2]>level?2:0)|(v[3]>level?1:0);
    if(idx===0||idx===15)continue;
    function ip(ax,ay,bx,by,va,vb){var f=(level-va)/(vb-va);
      return [ax+(bx-ax)*f,ay+(by-ay)*f];}
    var T=ip(x,y,x+step,y,v[0],v[1]),R=ip(x+step,y,x+step,y+step,v[1],v[2]),
        B=ip(x,y+step,x+step,y+step,v[3],v[2]),L=ip(x,y,x,y+step,v[0],v[3]);
    var seg={1:[L,B],2:[B,R],3:[L,R],4:[T,R],6:[T,B],7:[T,L],8:[T,L],9:[T,B],
             11:[T,R],12:[L,R],13:[B,R],14:[L,B]}[idx];
    var segs=seg?[seg]:(idx===5?[[T,L],[B,R]]:[[T,R],[L,B]]);
    segs.forEach(function(s){d+='M'+s[0][0].toFixed(1)+' '+s[0][1].toFixed(1)
      +'L'+s[1][0].toFixed(1)+' '+s[1][1].toFixed(1);});
  }
  return d;
}
var sliceLevel=null;
function draw(){
  var iv=+$('.interval').value,eastH=+$('.peak').value;
  $('.ival').textContent=iv+' m';$('.hval').textContent=eastH+' m';
  var g=$('.topo');g.innerHTML='';
  el(g,'rect',{x:56,y:60,width:508,height:300,rx:12,fill:'#F3F7EC',stroke:'#D5E2C8'});
  var count=0;
  for(var lv=iv;lv<760;lv+=iv){
    var hot=sliceLevel!==null&&Math.abs(lv-sliceLevel)<1;
    el(g,'path',{d:contourPath(lv,eastH),fill:'none',
      stroke:hot?'#B23A2C':'#8A6B42','stroke-width':hot?3.4:1.7,opacity:hot?1:0.85});
    count++;
    if(lv%(iv*2)===0||iv>=200){
      var lt=el(g,'text',{x:215,y:205-(Math.sqrt(Math.max(0,Math.log(760/lv)))*104)-4,
        'text-anchor':'middle','font-size':12.5,fill:'#8A6B42',
        'paint-order':'stroke',stroke:'#F3F7EC','stroke-width':3});
      lt.textContent=lv;
    }
  }
  [[215,205,'西峰 760'],[420,205,'东峰 '+eastH]].forEach(function(pk){
    el(g,'path',{d:'M'+pk[0]+' '+(pk[1]-9)+' l8 14 l-16 0z',fill:'#B23A2C'});
    var t=el(g,'text',{x:pk[0],y:pk[1]+26,'text-anchor':'middle','font-size':14,
      'font-weight':700,fill:'#7A4A21','paint-order':'stroke',stroke:'#F3F7EC','stroke-width':3});
    t.textContent=pk[2];
  });
  var sad=el(g,'text',{x:318,y:196,'text-anchor':'middle','font-size':14,fill:'#5A7A4E',
    'paint-order':'stroke',stroke:'#F3F7EC','stroke-width':3});
  sad.textContent='鞍部';
  var wl=el(g,'text',{x:104,y:346,'font-size':13.5,fill:'#B23A2C','font-weight':700});
  wl.textContent='西坡陡 · 线密';
  var el2=el(g,'text',{x:452,y:346,'font-size':13.5,fill:'#2C8355','font-weight':700});
  el2.textContent='东坡缓 · 线疏';
  /* 剖面：沿 y=205 的高度曲线 + 等高距水平切线 */
  var p=$('.profile');p.innerHTML='';
  el(p,'rect',{x:596,y:60,width:330,height:300,rx:12,fill:'#FBF7EE',stroke:'#E8DCC2'});
  function px(x){return 606+(x-60)/500*310;}
  function py(h){return 348-h/820*268;}
  for(var lv2=iv;lv2<760;lv2+=iv)
    el(p,'line',{x1:606,y1:py(lv2),x2:916,y2:py(lv2),
      stroke:sliceLevel!==null&&Math.abs(lv2-sliceLevel)<1?'#B23A2C':'#D9C9A3',
      'stroke-width':sliceLevel!==null&&Math.abs(lv2-sliceLevel)<1?2.6:1.2,
      'stroke-dasharray':'5 4'});
  var d='';
  for(var x=60;x<=560;x+=5)d+=(x===60?'M':'L')+px(x).toFixed(1)+' '
    +py(heightAt(x,205,eastH)).toFixed(1)+' ';
  el(p,'path',{d:d+'L'+px(560)+' 348 L'+px(60)+' 348 Z',fill:'#D9BE8C',opacity:0.55});
  el(p,'path',{d:d,fill:'none',stroke:'#8A6B42','stroke-width':2.8});
  var pt=el(p,'text',{x:761,y:382,'text-anchor':'middle','font-size':13.5,fill:'#93A5AE'});
  pt.textContent='虚线 = 每隔一个等高距的水平切面';
  $('.r-lines').textContent=count+' 条（等高距 '+iv+' m）';
  $('.r-steep').textContent='密';
  $('.r-gentle').textContent='疏';
}
$('.interval').oninput=function(){sliceLevel=null;draw();};
$('.peak').oninput=function(){sliceLevel=null;draw();};
$('.slice').onclick=function(){
  var iv=+$('.interval').value,levels=[];
  for(var lv=iv;lv<760;lv+=iv)levels.push(lv);
  var i=0;
  $('.concl').innerHTML='用细线<b>水平</b>切开橡皮泥山：每一层的轮廓，就是一条等高线……';
  var timer=setInterval(function(){
    if(i>=levels.length){clearInterval(timer);sliceLevel=null;draw();
      $('.concl').innerHTML='结论：同一条等高线上各点<b>海拔相同</b>；等高距相同（'+iv
        +' m）时，线越密坡越陡。把所有轮廓描到同一张纸上，就是等高线地形图。';
      return;}
    sliceLevel=levels[i++];draw();
  },650);
};
draw();
'''
    return _vx('contour', controls, svg, readout, script)


# ---- 4.2 土壤渗水性（2D）：等量土、等量水，只改变土壤质地 ----
def vx_permeability():
    controls = ('<span class="grp"><label>每组倒入水量 <b class="wval">50 mL</b>（三组相同）</label>'
                '<input type="range" class="water" min="20" max="80" step="10" value="50"></span>'
                '<button type="button" class="go run">同时倒水并计时</button>'
                '<button type="button" class="reset">重置</button>')
    svg = '''<svg viewBox="0 0 960 400">
<rect width="960" height="400" fill="#F7FAFB"/>
<g class="setups"></g>
<text x="480" y="384" text-anchor="middle" font-size="14.5" fill="#93A5AE">三组土壤质量、压实程度、漏斗规格、水量都相同——唯一不同的是土壤质地</text>
</svg>'''
    readout = ('<span>计时：<b class="r-t">0 s</b></span>'
               '<span>砂土渗出：<b class="r-0">0 mL</b></span>'
               '<span>壤土渗出：<b class="r-1">0 mL</b></span>'
               '<span>黏土渗出：<b class="r-2">0 mL</b></span>'
               '<span class="concl">预测：同样倒 50 mL 水，1 分钟后哪组渗出的水最多？</span>')
    script = r'''
var NS='http://www.w3.org/2000/svg';
function el(g,t,at){var x=document.createElementNS(NS,t);
  for(var k in at)x.setAttribute(k,at[k]);g.appendChild(x);return x;}
/* frac: 最终渗出比例（其余被土壤保住），tau: 快慢 */
var SOILS=[{name:'砂土',col:'#D9BE8C',grain:5.5,frac:0.86,tau:7},
           {name:'壤土',col:'#A98A68',grain:3.6,frac:0.62,tau:18},
           {name:'黏土',col:'#8A6B52',grain:2.0,frac:0.34,tau:42}];
var XS=[200,480,760];
function seeded(s){return function(){s=(s*1103515245+12345)%2147483648;return s/2147483648;};}
function draw(t,poured){
  var g=$('.setups');g.innerHTML='';
  SOILS.forEach(function(s,i){
    var cx=XS[i];
    var out=poured*s.frac*(1-Math.exp(-t/s.tau));
    var remain=Math.max(0,poured-out);
    var title=el(g,'text',{x:cx,y:44,'text-anchor':'middle','font-size':18,
      'font-weight':700,fill:'#4B6472'});
    title.textContent=s.name+'（50 g）';
    /* 漏斗 */
    el(g,'path',{d:'M'+(cx-96)+' 66 L'+(cx+96)+' 66 L'+(cx+16)+' 168 L'+(cx+16)
      +' 216 L'+(cx-16)+' 216 L'+(cx-16)+' 168 Z',fill:'#EFF6FA',
      stroke:'#9FBCCB','stroke-width':2.6});
    /* 土壤层（颗粒大小示意质地） */
    el(g,'path',{d:'M'+(cx-78)+' 88 L'+(cx+78)+' 88 L'+(cx+22)+' 160 L'+(cx-22)+' 160 Z',
      fill:s.col,opacity:0.9});
    var rnd=seeded(400+i*31);
    for(var k=0;k<26;k++){
      var gy=94+rnd()*58,half=74-(gy-88)*0.72;
      el(g,'circle',{cx:cx+(rnd()*2-1)*half,cy:gy,r:s.grain*(0.6+rnd()*0.7),
        fill:'#fff',opacity:0.28});
    }
    /* 土壤上方积水：渗得慢的积得久 */
    var pondH=Math.min(20,remain/poured*20)*(t>0?1:0);
    if(pondH>1)el(g,'rect',{x:cx-84,y:88-pondH,width:168,height:pondH,
      fill:'#7FB8D8',opacity:0.8});
    /* 滴水 */
    if(t>0&&out<poured*s.frac*0.98){
      var speed=1/s.tau;
      for(var dI=0;dI<3;dI++){
        var dy=224+((t*90*speed*8+dI*26)%52);
        el(g,'path',{d:'M'+cx+' '+dy+' q6 9 6 13 a6 6 0 1 1 -12 0 q0-4 6-13z',
          fill:'#4E8FB5',opacity:0.85});
      }
    }
    /* 量筒接水 */
    el(g,'path',{d:'M'+(cx-44)+' 262 L'+(cx-44)+' 344 Q'+(cx-44)+' 356 '+(cx-32)
      +' 356 L'+(cx+32)+' 356 Q'+(cx+44)+' 356 '+(cx+44)+' 344 L'+(cx+44)+' 262',
      fill:'#EFF6FA',stroke:'#9FBCCB','stroke-width':2.6});
    var h=out/80*82;
    el(g,'rect',{x:cx-40,y:352-h,width:80,height:h,fill:'#7FB8D8',opacity:0.85});
    var vt=el(g,'text',{x:cx,y:376,'text-anchor':'middle','font-size':14.5,
      'font-weight':700,fill:'#0E6E7E'});
    vt.textContent=out.toFixed(1)+' mL';
    $('.r-'+i).textContent=out.toFixed(1)+' mL';
  });
  $('.r-t').textContent=t.toFixed(0)+' s';
}
var running=false;
$('.water').oninput=function(){$('.wval').textContent=this.value+' mL';draw(0,0);};
function reset(){running=false;draw(0,0);
  $('.concl').innerHTML='预测：同样倒水，1 分钟后哪组渗出的水最多？';}
$('.reset').onclick=reset;
$('.run').onclick=function(){
  if(running)return;running=true;
  var poured=+$('.water').value,last=null,t=0;
  function fr(ts){
    if(!running)return;
    if(last===null)last=ts;
    t+=(ts-last)/1000*6;last=ts;          /* 6 倍速，60 s 约 10 s 播完 */
    if(t>=60){draw(60,poured);running=false;
      var o=SOILS.map(function(s){return poured*s.frac*(1-Math.exp(-60/s.tau));});
      $('.concl').innerHTML='结论：1 分钟渗出砂土 <b>'+o[0].toFixed(1)+' mL</b> ＞ 壤土 <b>'
        +o[1].toFixed(1)+' mL</b> ＞ 黏土 <b>'+o[2].toFixed(1)+' mL</b>。'
        +'砂粒大、空隙大，渗水快但保水差；黏粒细，保水强但通气透水差；壤土居中，最宜种植。';
      return;}
    draw(t,poured);requestAnimationFrame(fr);
  }
  requestAnimationFrame(fr);
};
draw(0,0);
'''
    return _vx('permeability', controls, svg, readout, script)


# ---- 4.3 土壤含水量与植物生长（2D）：浇水量为唯一变量 ----
def vx_moisture():
    controls = ('<span class="grp"><label>每次浇水量 <b class="wval">50 mL</b></label>'
                '<input type="range" class="water" min="0" max="120" step="10" value="50"></span>'
                '<span class="grp"><label>快捷</label>'
                '<button type="button" data-w="10">少量</button>'
                '<button type="button" data-w="50">适量</button>'
                '<button type="button" data-w="110">过量</button></span>'
                '<button type="button" class="go run">观察一周</button>')
    svg = '''<svg viewBox="0 0 960 400">
<rect width="960" height="400" fill="#F7FAFB"/>
<g class="pots"></g>
<text x="480" y="384" text-anchor="middle" font-size="14.5" fill="#93A5AE">同种同龄幼苗、土壤光照温度相同——唯一不同的是浇水量（图中为一周后）</text>
</svg>'''
    readout = ('<span>土壤状态：<b class="r-soil">—</b></span>'
               '<span>一周后株高：<b class="r-h">—</b></span>'
               '<span>根系：<b class="r-root">—</b></span>'
               '<span class="concl">水越多长得越好吗？拖动浇水量，再点「观察一周」。</span>')
    script = r'''
var NS='http://www.w3.org/2000/svg';
function el(g,t,at){var x=document.createElementNS(NS,t);
  for(var k in at)x.setAttribute(k,at[k]);g.appendChild(x);return x;}
var day=7;
function growth(w){ /* 适量约 50 mL 最佳，过少缺水、过多缺氧 */
  return Math.exp(-Math.pow(w-52,2)/(2*34*34));
}
function draw(){
  var w=+$('.water').value;
  $('.wval').textContent=w+' mL';
  var g0=growth(w),g=g0*Math.min(1,day/7);
  var h=34+118*g;                       /* 株高像素 */
  var wilt=w<28?(28-w)/28:0;            /* 缺水萎蔫 */
  var soggy=w>82?(w-82)/38:0;           /* 过量积水 */
  var leafCol=wilt>0.4||soggy>0.5?'#B9A24A':(wilt>0.1||soggy>0.15?'#8FA94E':'#4E9A51');
  var soilCol=w<25?'#C9B18C':(w>85?'#5E4A36':'#8A6B52');
  var p=$('.pots');p.innerHTML='';
  var cx=400,soilY=252;
  /* 盆与土 */
  el(p,'path',{d:'M'+(cx-118)+' '+soilY+' L'+(cx+118)+' '+soilY+' L'+(cx+92)
    +' 356 L'+(cx-92)+' 356 Z',fill:'#C46A4A',stroke:'#9A4E33','stroke-width':2.4});
  el(p,'rect',{x:cx-126,y:soilY-16,width:252,height:22,rx:6,fill:'#A8563A'});
  el(p,'ellipse',{cx:cx,cy:soilY-14,rx:112,ry:13,fill:soilCol});
  if(soggy>0)el(p,'ellipse',{cx:cx,cy:soilY-17,rx:96,ry:10,fill:'#7FB8D8',
    opacity:0.35+0.55*soggy});
  /* 根系（剖面示意，画在盆前半透明区） */
  var rootCol=soggy>0.45?'#6E5138':'#E8DCC2';
  for(var i=-2;i<=2;i++){
    el(p,'path',{d:'M'+cx+' '+(soilY-8)+' q '+(i*22)+' 34 '+(i*34)+' '+(62-Math.abs(i)*8),
      fill:'none',stroke:rootCol,'stroke-width':3.4,'stroke-linecap':'round',opacity:0.9});
  }
  /* 茎与叶 */
  var topY=soilY-14-h;
  var lean=wilt*26;
  el(p,'path',{d:'M'+cx+' '+(soilY-14)+' Q '+(cx+lean*0.4)+' '+(soilY-14-h*0.55)
    +' '+(cx+lean)+' '+topY,fill:'none',stroke:leafCol,'stroke-width':7,
    'stroke-linecap':'round'});
  var droop=wilt*46+soggy*22;
  [[-1,0.92],[1,0.78],[-1,0.55],[1,0.38]].forEach(function(pr){
    var ly=soilY-14-h*pr[1],lx=cx+lean*pr[1];
    var ang=pr[0]*(38-droop);
    var leaf=el(p,'path',{d:'M0 0 Q 34 -20 66 -6 Q 36 14 0 0 Z',fill:leafCol,opacity:0.92});
    leaf.setAttribute('transform','translate('+lx+' '+ly+') rotate('
      +(pr[0]<0?180-ang:-ang)+') scale('+(0.75+0.45*g)+')');
  });
  el(p,'circle',{cx:cx+lean,cy:topY-4,r:9,fill:leafCol});
  /* 右侧仪表：水—气平衡 */
  var bx=640;
  var bt=el(p,'text',{x:bx+110,y:96,'text-anchor':'middle','font-size':16,
    'font-weight':700,fill:'#4B6472'});
  bt.textContent='土壤空隙里：水与空气';
  [['水分',Math.min(1,w/110),'#2A6BA8'],['空气（氧气）',Math.max(0.06,1-w/125),'#A9C6D8'],
   ['生长势',g0,'#2C8355']].forEach(function(row,i){
    var y=122+i*52;
    var lt=el(p,'text',{x:bx,y:y+6,'font-size':14.5,fill:'#4B6472'});
    lt.textContent=row[0];
    el(p,'rect',{x:bx+104,y:y-12,width:170,height:18,rx:9,fill:'#EEF5F8'});
    el(p,'rect',{x:bx+104,y:y-12,width:170*row[1],height:18,rx:9,fill:row[2]});
  });
  var nt=el(p,'text',{x:bx+110,y:300,'text-anchor':'middle','font-size':14.5,fill:'#93A5AE'});
  nt.textContent='根既要喝水，也要呼吸';
  $('.r-soil').textContent=w<25?'干燥':(w>85?'积水、空隙被水占满':'湿润疏松');
  $('.r-h').textContent=(6+9.5*g0).toFixed(1)+' cm';
  $('.r-root').textContent=soggy>0.45?'缺氧发黑（烂根）':(wilt>0.4?'吸不到水':'白色健壮，根毛多');
  if(day>=7){
    $('.concl').innerHTML=w<28
      ?'结论：浇水太少，土壤干燥，根吸不到水，叶片萎蔫——植物生长需要<b>适量水分</b>。'
      :(w>85?'结论：浇水过量，空隙被水占满，根系<b>缺氧烂根</b>，长势反而差。水多 ≠ 长得好。'
            :'结论：适量浇水时水、气平衡，根能吸水吸肥又能呼吸，长势最好。松土、排水都是为了保住这份平衡。');
  }
}
$('.water').oninput=function(){day=7;draw();};
$$('[data-w]').forEach(function(b){b.onclick=function(){
  $('.water').value=b.dataset.w;day=7;draw();};});
$('.run').onclick=function(){
  day=0;
  var timer=setInterval(function(){
    day+=0.5;draw();
    $('.concl').innerHTML='第 '+Math.ceil(day)+' 天……每天同一时间观察叶片与株高。';
    if(day>=7){clearInterval(timer);draw();}
  },320);
};
draw();
'''
    return _vx('moisture', controls, svg, readout, script)


# ---- 4.4 雨水冲刷（2D）：坡度/雨强为变量，裸露 vs 草皮对照 ----
def vx_erosion():
    controls = ('<span class="grp"><label>降雨强度 <b class="ival">中雨</b></label>'
                '<input type="range" class="rain" min="1" max="3" step="1" value="2"></span>'
                '<span class="grp"><label>坡度 <b class="sval">15°</b></label>'
                '<input type="range" class="slope" min="5" max="30" step="5" value="15"></span>'
                '<button type="button" class="go run">下雨 30 秒</button>'
                '<button type="button" class="reset">重置</button>')
    svg = '''<svg viewBox="0 0 960 400">
<rect width="960" height="400" fill="#F7FAFB"/>
<g class="trays"></g><g class="rain-g"></g>
<text x="480" y="384" text-anchor="middle" font-size="14.5" fill="#93A5AE">两盘坡度、土量、雨量、洒水高度都相同——唯一不同的是有没有植被覆盖</text>
</svg>'''
    readout = ('<span>裸露坡面泥沙：<b class="r-bare">—</b></span>'
               '<span>草皮坡面泥沙：<b class="r-grass">—</b></span>'
               '<span class="concl">预测：同样的雨，哪一盘流出的水更浑、泥沙更多？</span>')
    script = r'''
var NS='http://www.w3.org/2000/svg';
function el(g,t,at){var x=document.createElementNS(NS,t);
  for(var k in at)x.setAttribute(k,at[k]);g.appendChild(x);return x;}
function seeded(s){return function(){s=(s*1103515245+12345)%2147483648;return s/2147483648;};}
var sediment=[0,0];   /* [裸露, 草皮] 克 */
function draw(){
  var slope=+$('.slope').value;
  $('.sval').textContent=slope+'°';
  $('.ival').textContent=['','小雨','中雨','暴雨'][+$('.rain').value];
  var g=$('.trays');g.innerHTML='';
  var drop=slope*2.1;
  [[250,false,'裸露坡面'],[710,true,'草皮覆盖']].forEach(function(cfg,idx){
    var cx=cfg[0],grass=cfg[1];
    var title=el(g,'text',{x:cx,y:118,'text-anchor':'middle','font-size':17,
      'font-weight':700,fill:grass?'#2C8355':'#B23A2C'});
    title.textContent=cfg[2];
    var x0=cx-150,x1=cx+150,y0=150,y1=150+drop;
    el(g,'path',{d:'M'+x0+' '+y0+' L'+x1+' '+y1+' L'+x1+' '+(y1+44)+' L'+x0+' '+(y0+44)+' Z',
      fill:grass?'#7A9A5E':'#B08A62',stroke:'#8A6B42','stroke-width':2.2});
    el(g,'path',{d:'M'+x0+' '+(y0+16)+' L'+x1+' '+(y1+16)+' L'+x1+' '+(y1+44)
      +' L'+x0+' '+(y0+44)+' Z',fill:'#8A6B52',opacity:0.75});
    if(grass){
      var rnd=seeded(777);
      for(var i=0;i<34;i++){
        var fx=x0+8+rnd()*284,fy=y0+(fx-x0)/300*drop;
        el(g,'path',{d:'M'+fx+' '+fy+' q '+(rnd()*8-4)+' -16 '+(rnd()*12-6)+' -26',
          fill:'none',stroke:'#4E8A3E','stroke-width':3,'stroke-linecap':'round'});
      }
    }else{
      var rnd2=seeded(555);
      for(var j=0;j<7;j++){   /* 冲沟 */
        var gx=x0+24+rnd2()*250,gy=y0+(gx-x0)/300*drop;
        el(g,'path',{d:'M'+gx+' '+gy+' q 12 '+(drop*0.3)+' 26 '+(drop*0.62),
          fill:'none',stroke:'#7A5A3E','stroke-width':3.4,opacity:0.65,
          'stroke-linecap':'round'});
      }
    }
    /* 收集杯与沉积泥沙 */
    el(g,'path',{d:'M'+(x1+8)+' '+(y1+18)+' L'+(x1+8)+' 344 Q'+(x1+8)+' 356 '
      +(x1+20)+' 356 L'+(x1+64)+' 356 Q'+(x1+76)+' 356 '+(x1+76)+' 344 L'+(x1+76)
      +' '+(y1+18),fill:'#EFF6FA',stroke:'#9FBCCB','stroke-width':2.6});
    var sedH=Math.min(58,sediment[idx]*1.15);
    if(sedH>0.5)el(g,'rect',{x:x1+12,y:352-sedH,width:60,height:sedH,
      fill:'#8A6B52',opacity:0.9});
    var wt=el(g,'text',{x:x1+42,y:376,'text-anchor':'middle','font-size':13.5,fill:'#93A5AE'});
    wt.textContent='收集杯';
  });
}
var raining=false;
function reset(){sediment=[0,0];raining=false;$('.rain-g').innerHTML='';
  $('.r-bare').textContent='—';$('.r-grass').textContent='—';
  $('.concl').innerHTML='预测：同样的雨，哪一盘流出的水更浑、泥沙更多？';draw();}
$('.reset').onclick=reset;
$('.slope').oninput=draw;$('.rain').oninput=draw;
$('.run').onclick=function(){
  if(raining)return;raining=true;sediment=[0,0];
  var inten=+$('.rain').value,slope=+$('.slope').value;
  /* 模型：泥沙量 ∝ 雨强^1.6 × 坡度因子；草皮只剩约 18% */
  var bare=4.2*Math.pow(inten,1.6)*(0.45+slope/22);
  var grass=bare*0.18;
  var rg=$('.rain-g');rg.innerHTML='';
  var drops=[],rnd=seeded(31);
  for(var i=0;i<inten*26;i++){
    var l=el(rg,'line',{stroke:'#4E8FB5','stroke-width':2.2,opacity:0.75,
      'stroke-linecap':'round'});
    drops.push({el:l,x:70+rnd()*820,y:rnd()*130,v:230+rnd()*140});
  }
  var t0=null;
  function fr(ts){
    if(t0===null)t0=ts;
    var p=Math.min(1,(ts-t0)/2600);
    drops.forEach(function(d){
      d.y+=d.v/60;if(d.y>196)d.y=18+rnd()*30;
      d.el.setAttribute('x1',d.x);d.el.setAttribute('y1',d.y);
      d.el.setAttribute('x2',d.x-4);d.el.setAttribute('y2',d.y+15);
    });
    sediment=[bare*p,grass*p];draw();
    $('.r-bare').textContent=sediment[0].toFixed(1)+' g';
    $('.r-grass').textContent=sediment[1].toFixed(1)+' g';
    if(p<1)requestAnimationFrame(fr);
    else{
      rg.innerHTML='';raining=false;
      $('.concl').innerHTML='结论：裸露坡面冲走泥沙 <b>'+bare.toFixed(1)+' g</b>，草皮坡面只有 <b>'
        +grass.toFixed(1)+' g</b>。植被截留雨水、减缓流速、根系固土，显著减少水土流失；'
        +'雨越大、坡越陡，流失越严重（泥沙量为模型示意）。';
    }
  }
  requestAnimationFrame(fr);
};
draw();
'''
    return _vx('erosion', controls, svg, readout, script)


# ---- 5.1 打印姓名牌（混合）：层高/填充率为变量，估算层数·耗时·耗材 ----
def vx_nameplate():
    controls = ('<span class="grp"><label>姓名牌文字</label>'
                '<input type="text" class="name" value="小明" maxlength="6"></span>'
                '<label>层高</label>'
                + _seg('layer', [('0.1', '0.1 mm 精细'), ('0.2', '0.2 mm 标准'),
                                 ('0.3', '0.3 mm 快速')], 1)
                + '<span class="grp"><label>填充率 <b class="fval">15%</b></label>'
                  '<input type="range" class="fill" min="0" max="50" step="5" value="15"></span>'
                  '<button type="button" class="go run">切片并打印</button>')
    svg = '''<svg viewBox="0 0 960 400">
<rect width="960" height="400" fill="#F7FAFB"/>
<g class="printer"></g>
<text x="480" y="384" text-anchor="middle" font-size="14.5" fill="#93A5AE">姓名牌 60 mm × 20 mm × 4 mm · PLA 耗材 · 浮雕文字壁厚不小于 1.2 mm</text>
</svg>'''
    readout = ('<span>总层数：<b class="r-layers">—</b></span>'
               '<span>预计耗时：<b class="r-time">—</b></span>'
               '<span>耗材：<b class="r-fil">—</b></span>'
               '<span>表面质量：<b class="r-qual">—</b></span>'
               '<span class="concl">改一改层高和填充率，看看「质量—时间—用料」怎样互相牵制。</span>')
    script = r'''
var NS='http://www.w3.org/2000/svg';
function el(g,t,at){var x=document.createElementNS(NS,t);
  for(var k in at)x.setAttribute(k,at[k]);g.appendChild(x);return x;}
function estimate(){
  var lh=+$('[data-seg="layer"] button.on').dataset.v;
  var fill=+$('.fill').value;
  $('.fval').textContent=fill+'%';
  var layers=Math.round(4/lh);
  /* 模型：每层路径时间随填充率增加；耗材=外壳+顶底实心层+内部填充 */
  var minutes=layers*(0.62+fill*0.016);
  var volCm3=4.8*(0.42+0.58*fill/100);       /* 60×20×4 mm = 4.8 cm³ */
  var grams=volCm3*1.24;                     /* PLA 密度约 1.24 g/cm³ */
  $('.r-layers').textContent=layers+' 层（4 mm ÷ '+lh+' mm）';
  $('.r-time').textContent='约 '+minutes.toFixed(0)+' 分钟';
  $('.r-fil').textContent='约 '+grams.toFixed(1)+' g PLA';
  $('.r-qual').textContent=lh<=0.1?'细腻，层纹几乎看不见'
    :(lh<=0.2?'较平整，能看到细微层纹':'粗糙，层纹明显');
  return {lh:lh,fill:fill,layers:layers,minutes:minutes,grams:grams};
}
function draw(progress){
  var est=estimate(),name=$('.name').value||'姓名';
  var g=$('.printer');g.innerHTML='';
  /* 机架与龙门 */
  el(g,'rect',{x:150,y:70,width:16,height:262,fill:'#2B2F33'});
  el(g,'rect',{x:794,y:70,width:16,height:262,fill:'#2B2F33'});
  el(g,'rect',{x:150,y:56,width:660,height:16,fill:'#2B2F33'});
  el(g,'rect',{x:120,y:330,width:720,height:16,rx:5,fill:'#454B47'});
  for(var gx=140;gx<830;gx+=34)
    el(g,'line',{x1:gx,y1:330,x2:gx,y2:346,stroke:'#5A6460','stroke-width':2});
  /* 姓名牌：按进度逐层长高，侧面层纹间距随层高变化 */
  var plateW=430,plateH=92,px=480-plateW/2,baseY=330;
  var doneH=plateH*progress;
  if(doneH>1){
    el(g,'rect',{x:px,y:baseY-doneH,width:plateW,height:doneH,rx:10,
      fill:'#2A9DB8',stroke:'#1E7A90','stroke-width':2.4});
    var step=plateH/est.layers;
    for(var y=baseY-step;y>baseY-doneH+2;y-=step)
      el(g,'line',{x1:px+4,y1:y,x2:px+plateW-4,y2:y,stroke:'#1E7A90',
        'stroke-width':1.1,opacity:0.55});
    if(progress>0.55){
      var t=el(g,'text',{x:480,y:baseY-doneH/2+17,'text-anchor':'middle',
        'font-size':46,'font-weight':800,fill:'#fff',
        opacity:Math.min(1,(progress-0.55)/0.4),
        'letter-spacing':8});
      t.textContent=name;
    }
  }
  /* 喷头随当前层移动 */
  var nozzleY=baseY-doneH-34;
  var sweep=progress>=1?0.5:(0.5+0.46*Math.sin(progress*est.layers*Math.PI*2));
  var nx=px+plateW*sweep;
  el(g,'rect',{x:166,y:nozzleY-16,width:628,height:14,fill:'#3A4046'});
  el(g,'rect',{x:nx-24,y:nozzleY-30,width:48,height:44,rx:8,fill:'#E06A26',
    stroke:'#B5521A','stroke-width':2});
  el(g,'path',{d:'M'+(nx-9)+' '+(nozzleY+14)+' L'+(nx+9)+' '+(nozzleY+14)
    +' L'+nx+' '+(nozzleY+30)+' Z',fill:'#8A8F94'});
  if(progress>0&&progress<1)
    el(g,'line',{x1:nx,y1:nozzleY+30,x2:nx,y2:baseY-doneH,stroke:'#2A9DB8',
      'stroke-width':3.4,'stroke-linecap':'round'});
  var pt=el(g,'text',{x:480,y:104,'text-anchor':'middle','font-size':15.5,fill:'#4B6472'});
  pt.textContent=progress<=0?'切片预览：逐层堆积成型'
    :(progress>=1?'打印完成，取下后去除毛边、测量尺寸'
      :'正在打印第 '+Math.max(1,Math.ceil(progress*est.layers))+' / '+est.layers+' 层');
}
var printing=false;
$('.run').onclick=function(){
  if(printing)return;printing=true;
  var est=estimate();
  anim(3400,function(p){draw(p);},function(){
    printing=false;draw(1);
    $('.concl').innerHTML='结论：层高 '+est.lh+' mm → '+est.layers+' 层，约 '
      +est.minutes.toFixed(0)+' 分钟、耗材 '+est.grams.toFixed(1)+' g。'
      +'层高越小表面越细腻但耗时越长；填充率越高越结实但更费料费时——工程要在'
      +'<b>质量、时间、成本</b>之间权衡（估算为模型示意）。';
  });
};
$('.fill').oninput=function(){draw(0);};
$('.name').oninput=function(){draw(0);};
$$('[data-seg="layer"] button').forEach(function(b){b.onclick=function(){
  $$('[data-seg="layer"] button').forEach(function(x){x.classList.toggle('on',x===b);});
  draw(0);};});
draw(0);
'''
    return _vx('nameplate', controls, svg, readout, script)
