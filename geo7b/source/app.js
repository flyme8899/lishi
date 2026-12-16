(function(){
  const stage = document.querySelector('.stage');
  const pages = [...document.querySelectorAll('.page')];
  const tabs  = [...document.querySelectorAll('#tabs button')];
  const pn    = document.getElementById('pn');
  let cur = 0;

  function fit(){
    if(window.innerWidth<=768){stage.style.transform='none';return;}
    const s = Math.min(window.innerWidth/1600, window.innerHeight/900);
    const dx = (window.innerWidth - 1600*s)/2, dy = (window.innerHeight - 900*s)/2;
    stage.style.transform = 'translate(' + dx + 'px,' + dy + 'px) scale(' + s + ')';
  }
  window.addEventListener('resize', fit); fit();
  window.__go = go;

  function go(i){
    i = Math.max(0, Math.min(pages.length-1, i));
    pages.forEach((p,k)=>p.classList.toggle('on', k===i));
    tabs.forEach((t,k)=>t.setAttribute('aria-selected', k===i ? 'true':'false'));
    if(tabs[i]) tabs[i].scrollIntoView({block:'nearest',inline:'center',behavior:'smooth'});
    if(pn) pn.textContent = (i+1) + ' / ' + pages.length;
    cur = i;
    animate(i);
  }
  tabs.forEach((t,k)=>t.addEventListener('click',()=>go(k)));
  document.getElementById('prev').addEventListener('click',()=>go(cur-1));
  document.getElementById('next').addEventListener('click',()=>go(cur+1));
  document.addEventListener('keydown',e=>{
    // 焦点在动画控件/进度条内时，方向键归动画外壳（分步/拖动），不翻页
    if(e.target && e.target.closest && e.target.closest('.animctl,.animsteps,.animstage')) return;
    if(e.key==='ArrowRight'||e.key==='PageDown') go(cur+1);
    if(e.key==='ArrowLeft'||e.key==='PageUp') go(cur-1);
  });
  document.querySelectorAll('[data-go]').forEach(b=>b.addEventListener('click',()=>go(+b.dataset.go)));

  function animate(i){
    const page = pages[i];
    page.querySelectorAll('.bar-row .fill').forEach((f,idx)=>{
      f.style.width = '0%';
      setTimeout(()=>{ f.style.width = (f.dataset.w||'50') + '%'; }, 60 + idx*90);
    });
  }

  // 读图任务展开
  document.querySelectorAll('.q > button').forEach(btn=>{
    btn.addEventListener('click',()=>btn.parentElement.classList.toggle('open'));
  });

  // 检测判分
  document.querySelectorAll('.qz').forEach(qz=>{
    qz.querySelectorAll('.opts button').forEach(b=>{
      b.addEventListener('click',()=>{
        if(qz.classList.contains('done')) return;
        qz.classList.add('done');
        const right = b.dataset.k === '1';
        b.classList.add(right ? 'ok' : 'no');
        if(!right){
          const ok = qz.querySelector('.opts button[data-k="1"]');
          if(ok) ok.classList.add('ok');
        }
        const box = document.getElementById('score');
        if(box){
          box.dataset.got = (+box.dataset.got||0) + (right?1:0);
          box.dataset.all = (+box.dataset.all||0) + 1;
          box.innerHTML = '本题得分 <b>' + box.dataset.got + '</b> / ' + box.dataset.all;
        }
      });
    });
  });

  // 图示热点：点编号展开知识点
  document.querySelectorAll('.hotwrap').forEach(w=>{
    const spots=[...w.querySelectorAll('.spot')], panels=[...w.querySelectorAll('.spt')];
    spots.forEach((s,i)=>s.addEventListener('click',()=>{
      spots.forEach(x=>x.classList.remove('on'));
      s.classList.add('on');
      panels.forEach((p,k)=>p.classList.toggle('show', k===i));
    }));
  });

  // 配对互动：先点左项，再点右项
  document.querySelectorAll('.matchwrap').forEach(w=>{
    const cols=w.querySelectorAll('.mcol');
    const lefts=[...cols[0].querySelectorAll('.mitem')];
    const rights=[...cols[1].querySelectorAll('.mitem')];
    const total=+w.dataset.n;
    const stat=w.parentElement.querySelector('.mstat');
    let sel=null, done=0;
    lefts.forEach(l=>l.addEventListener('click',()=>{
      if(l.classList.contains('done')) return;
      lefts.forEach(x=>x.classList.remove('sel'));
      l.classList.add('sel'); sel=l;
    }));
    rights.forEach(r=>r.addEventListener('click',()=>{
      if(r.classList.contains('done')||!sel) return;
      if(r.dataset.k===sel.dataset.k){
        sel.classList.remove('sel'); sel.classList.add('done');
        r.classList.add('done'); sel=null; done++;
        if(stat){
          stat.querySelector('b').textContent=done;
          if(done===total) stat.querySelector('i').innerHTML='<em>全部配对完成 ✓</em>';
        }
      }else{
        const s=sel; r.classList.add('bad'); s.classList.add('bad');
        setTimeout(()=>{r.classList.remove('bad'); s.classList.remove('bad');},420);
      }
    }));
  });

  // 页签溢出箭头：可横滚时显示，点击滚动一屏
  const tabsEl = document.getElementById('tabs');
  if(tabsEl){
    const wrap = document.createElement('div'); wrap.className = 'tabwrap';
    tabsEl.parentNode.insertBefore(wrap, tabsEl); wrap.appendChild(tabsEl);
    const mk = (cls, txt, label) => { const b=document.createElement('button');
      b.type='button'; b.className='tabarrow '+cls; b.textContent=txt; b.setAttribute('aria-label',label);
      b.addEventListener('click',()=>tabsEl.scrollBy({left:(cls==='left'?-1:1)*tabsEl.clientWidth*.7,behavior:'smooth'}));
      return b; };
    wrap.insertBefore(mk('left','\u2039','页签向左滚动'), tabsEl);
    wrap.appendChild(mk('right','\u203a','页签向右滚动'));
    const upd = () => { wrap.classList.toggle('can-left', tabsEl.scrollLeft > 4);
      wrap.classList.toggle('can-right', tabsEl.scrollLeft + tabsEl.clientWidth < tabsEl.scrollWidth - 4); };
    tabsEl.addEventListener('scroll', upd, {passive:true});
    window.addEventListener('resize', upd); setTimeout(upd, 60); upd();
  }

  const q = new URLSearchParams(location.search);
  go(q.has('p') ? +q.get('p') : 0);
})();

/* ===== 动画互动外壳（14 模块共用）=====
   每页 .animpage 内嵌 JSON 元数据（dur/steps/readouts，layout.py 生成）。
   进度 p∈[0,1] 经 Web Animations API 同步 scrub 舞台内全部 CSS 动画的
   currentTime，播放/暂停/拖拽/分步/重播共用同一时间轴；当前步高亮舞台
   [data-part] 部件与右侧分步讲解（悬停/点选/键盘双向联动），读数在各步
   锚点间线性插值。仅当前可见页推进；减少动态时停在终帧静态呈现。 */
(function(){
  const reduceMQ = window.matchMedia('(prefers-reduced-motion: reduce)');
  const easeInOut = t => t<.5 ? 4*t*t*t : 1-Math.pow(-2*t+2,3)/2;
  const clamp01 = v => Math.max(0, Math.min(1, v));

  document.querySelectorAll('.animpage').forEach(page=>{
    const metaEl = page.querySelector('.anim-meta');
    const stage  = page.querySelector('.animstage');
    if(!metaEl || !stage) return;
    let meta; try{ meta = JSON.parse(metaEl.textContent); }catch(e){ return; }
    const dur = (meta.dur || 10) * 1000;
    const steps = meta.steps || [];
    const readouts = meta.readouts || [];
    const playBtn = page.querySelector('.ac-play');
    const scrub   = page.querySelector('.ac-scrub');
    const posEl   = page.querySelector('.ac-pos');
    const descEl  = page.querySelector('.as-desc');
    const chips   = [...page.querySelectorAll('.ac-step')];
    const roVals  = [...page.querySelectorAll('.ac-ro b')];
    const parts   = [...stage.querySelectorAll('[data-part]')];

    let p = 0, playing = !reduceMQ.matches, tween = null, lastTs = null, curStep = -1;
    let hoverIdx = null, scrubbing = false, dir = 1;
    const pingpong = meta.loop === 'pingpong';
    if(reduceMQ.matches) p = 1;               // 减少动态：终帧静态呈现

    // 舞台部件可键盘聚焦（Enter/空格定位到该步）
    parts.forEach(el=>{
      el.setAttribute('tabindex','0');
      const st = steps.find(s=>s.part===el.dataset.part);
      if(st) el.setAttribute('aria-label', st.label);
    });

    function collectAnims(){
      const svg = stage.querySelector('svg');
      if(!svg) return [];
      if(svg.getAnimations) return svg.getAnimations({subtree:true})
        .filter(a=>!window.CSSAnimation || a instanceof CSSAnimation);
      const out = [];
      svg.querySelectorAll('*').forEach(el=>{ if(el.getAnimations) out.push(...el.getAnimations()); });
      return out;
    }
    let anims = collectAnims();

    function fmt(v, dec){
      const s = Math.abs(v).toFixed(dec);
      const parts2 = s.split('.');
      parts2[0] = parts2[0].replace(/\B(?=(\d{3})+(?!\d))/g, ',');
      return (v<0?'−':'') + parts2.join('.');
    }
    function readoutAt(idx, prog){
      // 在步锚点（at, vals[idx]）之间插值；锚点外取端值
      if(!steps.length) return null;
      const pts = steps.map(s=>[s.at||0, (s.vals||[])[idx]]);
      if(pts.some(pt=>pt[1]==null)) return null;
      if(prog<=pts[0][0]) return pts[0][1];
      for(let i=1;i<pts.length;i++){
        if(prog<=pts[i][0]){
          const [a,va]=pts[i-1], [b,vb]=pts[i];
          return va + (vb-va) * (b>a ? (prog-a)/(b-a) : 1);
        }
      }
      return pts[pts.length-1][1];
    }
    function stepAt(prog){
      let idx = 0;
      steps.forEach((s,i)=>{ if(prog >= (s.at||0)) idx = i; });
      return steps.length ? idx : -1;
    }
    function highlight(idx){
      if(idx===curStep) return;
      curStep = idx;
      const part = idx>=0 && steps[idx] ? steps[idx].part : null;
      stage.classList.toggle('has-active', !!part);
      parts.forEach(el=>el.classList.toggle('part-on', el.dataset.part===part));
      chips.forEach((c,i)=>{
        c.classList.toggle('on', i===idx);
        if(i===idx) c.setAttribute('aria-current','step'); else c.removeAttribute('aria-current');
      });
      if(descEl && idx>=0 && steps[idx])
        descEl.innerHTML = '<b>'+steps[idx].label+'：</b>'+steps[idx].desc;
      if(posEl) posEl.textContent = steps.length
        ? '第 '+(idx+1)+' / '+steps.length+' 步' : Math.round(p*100)+'%';
    }
    function apply(){
      // p=1 取终帧前 1ms，避免无限循环动画跳回首帧
      const t = p>=1 ? dur-1 : p*dur;
      anims.forEach(a=>{ try{ a.pause(); a.currentTime = t; }catch(e){} });
      if(scrub){
        scrub.value = Math.round(p*1000);
        scrub.style.setProperty('--fill', (p*100)+'%');
        scrub.setAttribute('aria-valuetext',
          steps.length ? '第 '+(stepAt(p)+1)+' 步，共 '+steps.length+' 步'
                       : Math.round(p*100)+'%');
      }
      readouts.forEach((r,i)=>{
        const v = readoutAt(i,p);
        if(roVals[i] && v!=null) roVals[i].textContent = fmt(v, r[2]||0);
      });
      highlight(hoverIdx!=null ? hoverIdx : stepAt(p));
    }
    function setPlaying(on){
      playing = on;
      page.classList.toggle('is-paused', !on);
      if(playBtn) playBtn.setAttribute('aria-label', on ? '暂停动画' : '播放动画');
    }
    function seekTo(target, animate){
      dir = 1;
      target = clamp01(target);
      if(!animate || reduceMQ.matches){ tween=null; p=target; apply(); return; }
      tween = {from:p, to:target, t0:performance.now(), ms:650};
    }
    function goStep(i){
      if(!steps.length) return;
      i = Math.max(0, Math.min(steps.length-1, i));
      seekTo(steps[i].at||0, true);
    }

    if(playBtn) playBtn.addEventListener('click',()=>{
      if(!playing && p>=1){ if(pingpong) dir = -1; else p = 0; }  // 终帧处播放：往返型倒播，其余从头
      setPlaying(!playing); apply();
    });
    const prevBtn = page.querySelector('.ac-prev');
    const nextBtn = page.querySelector('.ac-next');
    const replayBtn = page.querySelector('.ac-replay');
    if(prevBtn) prevBtn.addEventListener('click',()=>goStep(stepAt(p)-1));
    if(nextBtn) nextBtn.addEventListener('click',()=>goStep(stepAt(p)+1));
    if(replayBtn) replayBtn.addEventListener('click',()=>{ seekTo(0,false); setPlaying(true); });

    if(scrub){
      scrub.addEventListener('input',()=>{ tween=null; dir=1; p = scrub.value/1000; apply(); });
      scrub.addEventListener('pointerdown',()=>{ scrubbing = true; });
      window.addEventListener('pointerup',()=>{ scrubbing = false; });
    }
    // 双向联动：点/悬停步骤芯片 ↔ 舞台部件；点选即定位到该步
    chips.forEach((c,i)=>{
      c.addEventListener('click',()=>goStep(i));
      c.addEventListener('mouseenter',()=>{ hoverIdx=i; highlight(i); });
      c.addEventListener('mouseleave',()=>{ hoverIdx=null; curStep=-2; apply(); });
      c.addEventListener('focus',()=>{ hoverIdx=i; highlight(i); });
      c.addEventListener('blur',()=>{ hoverIdx=null; curStep=-2; apply(); });
    });
    parts.forEach(el=>{
      const idx = steps.findIndex(s=>s.part===el.dataset.part);
      if(idx<0) return;
      el.addEventListener('click',()=>goStep(idx));
      el.addEventListener('mouseenter',()=>{ hoverIdx=idx; highlight(idx); });
      el.addEventListener('mouseleave',()=>{ hoverIdx=null; curStep=-2; apply(); });
      el.addEventListener('focus',()=>{ hoverIdx=idx; highlight(idx); });
      el.addEventListener('blur',()=>{ hoverIdx=null; curStep=-2; apply(); });
      el.addEventListener('keydown',e=>{
        if(e.key==='Enter' || e.key===' '){ e.preventDefault(); goStep(idx); }
      });
    });
    // 控件区键盘：←/→ 分步（进度条自身方向键保留原生拖动），空格播放/暂停
    page.addEventListener('keydown',e=>{
      const inCtl = e.target.closest && e.target.closest('.animctl,.animsteps,.animstage');
      if(!inCtl) return;
      if(e.key==='ArrowLeft' || e.key==='ArrowRight'){
        e.stopPropagation();
        if(e.target!==scrub){
          e.preventDefault();
          goStep(stepAt(p) + (e.key==='ArrowRight' ? 1 : -1));
        }
      }
    });

    reduceMQ.addEventListener && reduceMQ.addEventListener('change',e=>{
      if(e.matches){ setPlaying(false); p=1; apply(); }
    });

    setPlaying(playing);
    apply();
    // display:none 时 CSS 动画被销毁、再显示时重建，须在变为可见时重新收集，
    // 并周期性刷新，避免对已失效的动画对象设置 currentTime。
    let wasVisible = false, lastCollect = 0;
    function frame(ts){
      requestAnimationFrame(frame);
      const visible = page.classList.contains('on');
      if(!visible){ lastTs = null; wasVisible = false; return; }
      if(!wasVisible || ts-lastCollect > 500){
        wasVisible = true; lastCollect = ts;
        const fresh = collectAnims();
        if(fresh.length) anims = fresh;
        apply();
      }
      if(lastTs==null){ lastTs = ts; return; }
      const dt = Math.min(ts-lastTs, 100); lastTs = ts;
      if(tween){
        const k = Math.min(1, (ts-tween.t0)/tween.ms);
        p = tween.from + (tween.to-tween.from)*easeInOut(k);
        if(k>=1) tween = null;
        apply();
      }else if(playing && !scrubbing){
        p += dir*dt/dur;
        if(pingpong){                          // 往返型（裂谷张裂/列车运行）到端点反向，不跳变
          if(p>=1){ p = 1; dir = -1; }
          if(p<=0){ p = 0; dir = 1; }
        }else if(p>=1) p -= 1;                 // 其余循环播放（与原 CSS infinite 一致）
        apply();
      }
    }
    requestAnimationFrame(frame);
  });
})();
