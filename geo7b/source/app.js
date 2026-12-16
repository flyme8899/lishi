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

document.querySelectorAll('.anim-pause').forEach(b=>b.addEventListener('click',()=>{document.body.classList.toggle('anim-paused');b.textContent=document.body.classList.contains('anim-paused')?'继续动画':'暂停动画';}));
