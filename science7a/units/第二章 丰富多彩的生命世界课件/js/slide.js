/* ===== Slide3D：制作临时装片 3D 场景（依赖 three.min.js） ===== */
window.Slide3D = (function(){
  'use strict';
  var PI=Math.PI;
  function clamp01(x){ return x<0?0:(x>1?1:x); }
  function smooth(a,b,x){ var t=clamp01((x-a)/(b-a)); return t*t*(3-2*t); }
  function lerp(a,b,t){ return a+(b-a)*t; }
  function roundRect(w,d,r){
    var s=new THREE.Shape();
    s.moveTo(-w/2+r,-d/2); s.lineTo(w/2-r,-d/2); s.quadraticCurveTo(w/2,-d/2,w/2,-d/2+r);
    s.lineTo(w/2,d/2-r); s.quadraticCurveTo(w/2,d/2,w/2-r,d/2);
    s.lineTo(-w/2+r,d/2); s.quadraticCurveTo(-w/2,d/2,-w/2,d/2-r);
    s.lineTo(-w/2,-d/2+r); s.quadraticCurveTo(-w/2,-d/2,-w/2+r,-d/2);
    return s;
  }
  function envMap(renderer){
    var c=document.createElement('canvas'); c.width=512; c.height=256;
    var g=c.getContext('2d');
    var lg=g.createLinearGradient(0,0,0,256);
    lg.addColorStop(0,'#ffffff'); lg.addColorStop(.45,'#f7fbfd'); lg.addColorStop(.62,'#dbe6ec'); lg.addColorStop(1,'#93a1ab');
    g.fillStyle=lg; g.fillRect(0,0,512,256);
    var rg=g.createRadialGradient(140,60,0,140,60,130);
    rg.addColorStop(0,'rgba(255,255,255,1)'); rg.addColorStop(1,'rgba(255,255,255,0)');
    g.fillStyle=rg; g.fillRect(0,0,512,256);
    var t=new THREE.CanvasTexture(c); t.mapping=THREE.EquirectangularReflectionMapping;
    var pm=new THREE.PMREMGenerator(renderer); pm.compileEquirectangularShader();
    var e=pm.fromEquirectangular(t).texture; pm.dispose(); t.dispose(); return e;
  }

  function boot(host){
    var renderer;
    try{ renderer=new THREE.WebGLRenderer({antialias:true, alpha:true}); }catch(e){ return null; }
    var W=host.clientWidth||600, H=host.clientHeight||460;
    renderer.setPixelRatio(Math.min(window.devicePixelRatio||1,2));
    renderer.setSize(W,H);
    renderer.shadowMap.enabled=true; renderer.shadowMap.type=THREE.PCFSoftShadowMap;
    renderer.toneMapping=THREE.ACESFilmicToneMapping; renderer.toneMappingExposure=.60;
    if('outputColorSpace' in renderer) renderer.outputColorSpace=THREE.SRGBColorSpace;
    renderer.domElement.style.cssText='display:block;width:100%;height:100%;touch-action:none;';
    host.appendChild(renderer.domElement);

    var scene=new THREE.Scene();
    scene.environment=envMap(renderer);
    var cam=new THREE.PerspectiveCamera(30, W/H, .1, 100);

    scene.add(new THREE.HemisphereLight(0xffffff,0xc3d3de,.16));
    var key=new THREE.DirectionalLight(0xfff8f0,.95);
    key.position.set(3.5,7,5); key.castShadow=true;
    key.shadow.mapSize.set(1024,1024);
    key.shadow.camera.left=-6; key.shadow.camera.right=6; key.shadow.camera.top=6; key.shadow.camera.bottom=-6;
    key.shadow.camera.near=.5; key.shadow.camera.far=30; key.shadow.bias=-.0012; key.shadow.radius=3;
    scene.add(key);
    var fill=new THREE.DirectionalLight(0xd8ecf8,.32); fill.position.set(-6,3.5,3); scene.add(fill);
    var rim=new THREE.DirectionalLight(0xffffff,.42); rim.position.set(-2,4,-6); scene.add(rim);

    var M={
      glass: new THREE.MeshPhysicalMaterial({color:0xeaf7ff, roughness:.03, metalness:0, transmission:.94, thickness:.04, ior:1.5, transparent:true, opacity:1, envMapIntensity:1.4, fog:false}),
      cover: new THREE.MeshPhysicalMaterial({color:0xffffff, roughness:.02, metalness:0, transmission:.92, thickness:.03, ior:1.52, transparent:true, opacity:.42, side:THREE.DoubleSide}),
      water: new THREE.MeshPhysicalMaterial({color:0xa8d6ec, roughness:.04, metalness:0, transmission:0, ior:1.33, transparent:true, opacity:.30}),
      tissue: new THREE.MeshStandardMaterial({color:0xbb74c4, roughness:.55, metalness:0}),
      cloth: new THREE.MeshStandardMaterial({color:0xf7f3ea, roughness:.95, metalness:0}),
      chrome: new THREE.MeshStandardMaterial({color:0xd2dbe1, roughness:.2, metalness:.9, envMapIntensity:.9}),
      rubber: new THREE.MeshStandardMaterial({color:0x2f3a42, roughness:.85, metalness:.05}),
      iodine: new THREE.MeshPhysicalMaterial({color:0x8a4a25, roughness:.15, metalness:0, transmission:.5, thickness:.2, ior:1.36, transparent:true}),
      paper: new THREE.MeshStandardMaterial({color:0xfbfaf6, roughness:.95, metalness:0})
    };

    var root=new THREE.Group(); root.rotation.y=-.34; scene.add(root);

    /* ---- 台面：深色实验台 ---- */
    (function(){
      var bench=new THREE.Mesh(new THREE.PlaneGeometry(220,220),
        new THREE.MeshStandardMaterial({color:0x7d93a3, roughness:.9, metalness:.02, envMapIntensity:.22}));
      bench.rotation.x=-PI/2; bench.position.y=-.02; bench.receiveShadow=true; scene.add(bench);
      var c=document.createElement('canvas'); c.width=c.height=256;
      var g=c.getContext('2d');
      var rg=g.createRadialGradient(128,118,8,128,128,142);
      rg.addColorStop(0,'rgba(255,255,255,.55)'); rg.addColorStop(.5,'rgba(255,255,255,.18)'); rg.addColorStop(1,'rgba(120,150,170,0)');
      g.fillStyle=rg; g.fillRect(0,0,256,256);
      var t=new THREE.CanvasTexture(c);
      var glow=new THREE.Mesh(new THREE.PlaneGeometry(22,22),
        new THREE.MeshBasicMaterial({map:t, transparent:true, depthWrite:false}));
      glow.rotation.x=-PI/2; glow.position.y=-.012; scene.add(glow);
      scene.background=new THREE.Color(0xc3d1db);
      scene.fog=new THREE.Fog(0xb7c7d2, 40, 110);
    })();

    /* ---- 载玻片 ---- */
    var slideG=new THREE.Group(); root.add(slideG);
    (function(){
      var sh=roundRect(8.0,2.8,.14);
      var geo=new THREE.ExtrudeGeometry(sh,{depth:.10,bevelEnabled:true,bevelThickness:.02,bevelSize:.02,bevelSegments:2,curveSegments:12});
      geo.rotateX(-PI/2);
      var m=new THREE.Mesh(geo, M.glass);
      m.position.y=.09; m.castShadow=true; m.receiveShadow=true; slideG.add(m);
      var eg=new THREE.EdgesGeometry(geo, 30);
      var el=new THREE.LineSegments(eg, new THREE.LineBasicMaterial({color:0x7d97a8, transparent:true, opacity:.55}));
      el.position.y=.09; slideG.add(el);
      // 接触阴影（让玻片从台面里“浮”出来）
      var sc=document.createElement('canvas'); sc.width=sc.height=256;
      var sg=sc.getContext('2d');
      var srg=sg.createRadialGradient(128,128,20,128,128,126);
      srg.addColorStop(0,'rgba(30,50,65,.42)'); srg.addColorStop(.55,'rgba(30,50,65,.20)'); srg.addColorStop(1,'rgba(30,50,65,0)');
      sg.fillStyle=srg; sg.fillRect(0,0,256,256);
      var stex=new THREE.CanvasTexture(sc);
      var sh=new THREE.Mesh(new THREE.PlaneGeometry(9.2,3.9),
        new THREE.MeshBasicMaterial({map:stex, transparent:true, depthWrite:false, opacity:.55}));
      sh.rotation.x=-PI/2; sh.position.y=.006; slideG.add(sh);
      // 磨砂标签区
      var lab=new THREE.Mesh(new THREE.BoxGeometry(1.0,0.012,.9), new THREE.MeshStandardMaterial({color:0xf0f4f6, roughness:.9}));
      lab.position.set(3.45,.178,0); slideG.add(lab);
    })();

    /* ---- 水滴 ---- */
    var water=new THREE.Mesh(new THREE.SphereGeometry(1,40,22,0,PI*2,0,PI/2), M.water);
    water.position.set(0,.175,0); root.add(water);

    /* ---- 洋葱表皮（分条染色） ---- */
    var tissue=new THREE.Group(); root.add(tissue);
    var strips=[];
    (function(){
      var N=12, w=1.62, d=1.5;
      for(var i=0;i<N;i++){
        var g=new THREE.Mesh(new THREE.BoxGeometry(w/N,.014,d), M.tissue.clone());
        g.position.x=-w/2+w/N*(i+.5);
        g.castShadow=true;
        tissue.add(g); strips.push(g);
      }
      tissue.position.set(0,.215,0);
      tissue.visible=false;
    })();

    /* ---- 盖玻片（以左边为铰链） ---- */
    var coverPivot=new THREE.Group(); root.add(coverPivot);
    (function(){
      var cg=new THREE.BoxGeometry(1.72,.045,1.62);
      var g=new THREE.Mesh(cg, M.cover);
      g.position.set(.86,0,0); g.castShadow=true;
      coverPivot.add(g);
      var ce=new THREE.LineSegments(new THREE.EdgesGeometry(cg),
        new THREE.LineBasicMaterial({color:0x5d8199, transparent:true, opacity:.9}));
      ce.position.set(.86,0,0); coverPivot.add(ce);
      coverPivot.position.set(-.86,.30,0);
      coverPivot.visible=false;
    })();

    /* ---- 气泡 ---- */
    var bubbles=[];
    (function(){
      var geo=new THREE.SphereGeometry(.09,16,12);
      [[-.5,.7],[.45,.55],[.1,-.6]].forEach(function(o){
        var m=new THREE.Mesh(geo, new THREE.MeshPhysicalMaterial({color:0xeaf7ff, roughness:.12, metalness:0, transmission:0, transparent:true, opacity:.55}));
        m.position.set(o[0],.235,o[1]); m.visible=false; root.add(m); bubbles.push(m);
      });
    })();

    /* ---- 滴管 ---- */
    var dropG=new THREE.Group(); root.add(dropG);
    (function(){
      var tube=new THREE.Mesh(new THREE.CylinderGeometry(.075,.055,2.4,24), M.glass);
      tube.position.y=1.2; dropG.add(tube);
      var tip=new THREE.Mesh(new THREE.CylinderGeometry(.055,.028,.34,20), M.glass);
      tip.position.y=-.15; dropG.add(tip);
      var ring=new THREE.Mesh(new THREE.TorusGeometry(.075,.014,10,24), M.glass);
      ring.rotation.x=PI/2; ring.position.y=.05; dropG.add(ring);
      var bulb=new THREE.Mesh(new THREE.SphereGeometry(.22,24,16), M.rubber);
      bulb.scale.y=1.35; bulb.position.y=2.62; dropG.add(bulb);
      dropG.userData.bulb=bulb;
      dropG.visible=false;
    })();
    var falling=new THREE.Mesh(new THREE.SphereGeometry(.13,20,14), M.water);
    falling.visible=false; root.add(falling);
    var dyeDrop=new THREE.Mesh(new THREE.SphereGeometry(.115,20,14), M.iodine);
    dyeDrop.visible=false; root.add(dyeDrop);

    /* ---- 镊子 ---- */
    var forceps=new THREE.Group(); root.add(forceps);
    (function(){
      forceps.userData.blades=[];
      [1,-1].forEach(function(s){
        var b=new THREE.Mesh(new THREE.BoxGeometry(.09,2.2,.045), M.chrome);
        b.position.set(s*.09,1.0,0); b.rotation.z=-s*.03; forceps.add(b);
        forceps.userData.blades.push({m:b,sgn:s});
      });
      var j=new THREE.Mesh(new THREE.CylinderGeometry(.09,.09,.16,18), M.chrome);
      j.rotation.z=PI/2; j.position.y=2.05; forceps.add(j);
      forceps.position.set(-.55,2.6,0);
      forceps.visible=false;
    })();

    /* ---- 纱布 ---- */
    var cloth=new THREE.Group(); root.add(cloth);
    (function(){
      var m=new THREE.Mesh(new THREE.BoxGeometry(2.6,1.5,.18), M.cloth);
      m.castShadow=true;
      // 圆角处理：用带倒角的挤出代替
      var sh=roundRect(2.6,1.5,.22);
      var geo=new THREE.ExtrudeGeometry(sh,{depth:.18,bevelEnabled:true,bevelThickness:.07,bevelSize:.07,bevelSegments:2,curveSegments:8});
      geo.rotateX(-PI/2);
      m.geometry.dispose(); m.geometry=geo;
      cloth.add(m);
      cloth.position.set(-3.4,.42,0);
      cloth.rotation.y=.18;
      m.material = m.material.clone(); m.material.transparent = true; m.material.opacity = 1; cloth.userData.mat=m.material;
    })();

    /* ---- 滤纸 ---- */
    var paper=new THREE.Mesh(new THREE.BoxGeometry(.92,.022,1.15), M.paper);
    paper.position.set(1.22,.30,0); paper.rotation.z=-.10; paper.visible=false; paper.castShadow=true; root.add(paper);

    /* ---- 待擦的盖玻片（第1步用，平放在台面上） ---- */
    var spareG=new THREE.Group(); root.add(spareG);
    (function(){
      var g=new THREE.BoxGeometry(1.72,.045,1.62);
      var m=new THREE.Mesh(g, new THREE.MeshPhysicalMaterial({color:0xd7ebf7, roughness:.06, metalness:0, transmission:0, transparent:true, opacity:.42, side:THREE.DoubleSide}));
      spareG.add(m);
      var e=new THREE.LineSegments(new THREE.EdgesGeometry(g),
        new THREE.LineBasicMaterial({color:0x5d8199, transparent:true, opacity:.9}));
      spareG.add(e);
      spareG.position.set(1.70,.215,.90); spareG.visible=true;
    })();

    /* ---- 水波扩散环 ---- */
    function mkRing(color, rIn, rOut){
      var m=new THREE.Mesh(new THREE.RingGeometry(rIn,rOut,72),
        new THREE.MeshBasicMaterial({color:color, transparent:true, opacity:0, side:THREE.DoubleSide, depthWrite:false}));
      m.rotation.x=-PI/2; m.position.y=.205; m.visible=false; root.add(m); return m;
    }
    var rpWater=mkRing(0xffffff,.86,.99), rpCover=mkRing(0xffffff,.80,.93), rpDye=mkRing(0xa9552a,.40,.50);
    rpDye.position.x=-.95;

    /* ---- 状态 ---- */
    var p=0, goal=0, hook=null;
    function setStep(n){ goal=n+1; }
    function apply(v){
      // 1) 擦：先擦载玻片，再擦盖玻片
      var a1 = clamp01(v/.55),        // 擦载玻片
          a2 = smooth(.55,.68,v),     // 抬起、移向盖玻片
          a3 = clamp01((v-.68)/.27),  // 擦盖玻片
          a4 = smooth(.96,1.15,v);    // 收走、淡出
      cloth.visible = v<1.2;
      spareG.visible = v<1.0;
      var cx, cy, cz;
      if(v<.68){
        cx = lerp(-3.55,3.45,a1);
        cz = .10*Math.sin(a1*PI*2);
        cy = .305 - .585*a2 + .12*Math.abs(Math.sin(a1*PI*3))*(1-a2);
      }else{
        cx = lerp(2.56,.90,a3);
        cz = .90;
        cy = .300;
      }
      cy += a2*1.15*(v<.68?1:0) + a4*1.6;
      cloth.position.set(cx, cy, cz);
      cloth.scale.setScalar(lerp(1,.94,a4));
      if(cloth.userData.mat) cloth.userData.mat.opacity = 1-a4*0.92;
      
      // 2) 滴
      var dw = smooth(1.35,2.05,v);
      water.visible = dw>.01;
      water.scale.set(lerp(.45,1.0,dw), lerp(.02,.16,dw), lerp(.45,1.0,dw));
      water.position.y = .175;
      dropG.visible = (v>1.02 && v<1.72);
      dropG.position.set(0, lerp(3.5,2.55,smooth(1.02,1.35,v)), 0);
      dropG.scale.setScalar(.2);
      falling.visible = (v>1.30 && v<1.62);
      falling.position.set(0, lerp(2.3,.30,smooth(1.30,1.60,v)), 0);
      // 胶头挤压：按→回弹
      if(dropG.userData.bulb){
        var sq = v<1.30 ? 1.35 : (v<1.52 ? lerp(1.35,1.02,smooth(1.30,1.48,v)) : lerp(1.02,1.35,smooth(1.52,1.80,v)));
        var bl=dropG.userData.bulb; bl.scale.set(1+(1.35-sq)*.55, sq, 1+(1.35-sq)*.55);
      }
      // 水滴滴落后的水波
      var w1=(v-1.52)/.40;
      rpWater.visible = w1>0 && w1<1;
      if(rpWater.visible){ rpWater.scale.setScalar(lerp(.18,1, w1)); rpWater.material.opacity=.55*(1-w1); }
      // 3) 取（放上表皮）
      var tp = smooth(2.0,2.95,v);
      tissue.visible = v>2.0;
      tissue.position.y = lerp(2.55,.20,tp);
      tissue.position.x = lerp(-.55,0,tp);
      tissue.scale.set(lerp(.9,1,tp),1,lerp(.9,1,tp));
      tissue.rotation.z = lerp(.12,0,tp);
      forceps.visible = (v>2.0 && v<3.25);
      forceps.position.set(tissue.position.x, tissue.position.y+.06, 0);
      forceps.position.y = tissue.position.y+.06;
      // 镊子夹持：两片先张开再合拢
      var op = v<2.45 ? lerp(.02,.30,smooth(2.0,2.42,v)) : lerp(.30,.02,smooth(2.45,2.80,v));
      forceps.userData.blades.forEach(function(b){ b.m.rotation.z = b.sgn*op; b.m.position.x = b.sgn*(.09+op*.34); });
      // 4) 展平（水铺开、气泡消失）
      var fl = smooth(3.0,3.95,v);
      tissue.scale.set(lerp(1,1.05,fl),1,lerp(1,1.05,fl));
      if(v>=3) tissue.position.y = lerp(.20,.198,fl);
      if(v>=3){
        water.scale.set(lerp(1.0,1.18,fl), .16*lerp(1,.55,fl), lerp(1.0,1.18,fl));
      }
      bubbles.forEach(function(b,i){ b.visible = v>3.0 && v<4.55; b.position.y=.235+ .01*i; });
      // 5) 盖
      coverPivot.visible = v>4.0;
      var up  = smooth(4.0,4.35,v),   // 夹起
          mv  = smooth(4.15,4.62,v),  // 移到水滴上方
          dn  = smooth(4.45,4.92,v);  // 下落
      var px = lerp(.84,-.86,mv);
      var pz = lerp(.90,0,up);
      var py = lerp(lerp(.26,.95,up), .26, dn);
      coverPivot.position.set(px, py, pz);
      coverPivot.rotation.z = lerp(.62,0,smooth(4.72,4.98,v));
      // 盖玻片落下的挤水波
      var w2=(v-4.62)/.42;
      rpCover.visible = w2>0 && w2<1;
      if(rpCover.visible){ rpCover.scale.setScalar(lerp(.55,1.12,w2)); rpCover.material.opacity=.50*(1-w2); }
      // 6) 染
      var dye = clamp01((v-5)/.95);
      dropG.visible = dropG.visible || (v>5.02 && v<5.55);
      if(v>5.02 && v<5.62){ dropG.position.set(-.95, lerp(3.0,2.30,(v-5.02)/.6), 0); dropG.scale.setScalar(.2); }
      dyeDrop.visible = (v>5.28 && v<5.6);
      dyeDrop.position.set(-.95, lerp(2.1,.34,smooth(5.28,5.56,v)), 0);
      paper.visible = v>5.15;
      paper.material.opacity = 1;
      // 滤纸吸液：由白转淡黄褐，并微微鼓起
      var abs=clamp01((v-5.5)/.55);
      paper.material.color.setHex(0xffffff).lerp(new THREE.Color(0xd9c39a), abs*.85);
      paper.scale.set(1, 1, 1);
      paper.position.y = lerp(.34,.28,abs);
      // 碘液落到切片右端的波
      var w3=(v-5.56)/.42;
      rpDye.visible = w3>0 && w3<1;
      if(rpDye.visible){ rpDye.scale.setScalar(lerp(.10,1.05,w3)); rpDye.material.opacity=.6*(1-w3); }
      // 滤纸贴近切片右端，随吸液向内靠
      paper.position.x = lerp(1.22,1.16,abs);
      // 分条染色：从左向右
      var base = new THREE.Color(0xd2a0d6), dyed = new THREE.Color(0x3d0f3c);
      strips.forEach(function(s,i){
        var t = clamp01((dye - i*0.055)/0.42);
        s.material.color.copy(base).lerp(dyed, t);
        s.material.opacity = .92;
      });
    }

    /* ---- 相机 ---- */
    var view={theta:0, phi:1.08, r:11.8, ty:.52};
    var tg={theta:0, phi:1.08, r:11.8, ty:.52};
    function applyCam(){
      var sp=Math.sin(view.phi);
      cam.position.set(sp*Math.sin(view.theta)*view.r, Math.cos(view.phi)*view.r, sp*Math.cos(view.theta)*view.r);
      cam.lookAt(0,view.ty,0);
    }
    function resize(){
      var w=host.clientWidth,h=host.clientHeight; if(!w||!h) return;
      renderer.setSize(w,h); cam.aspect=w/h; cam.updateProjectionMatrix();
    }
    window.addEventListener('resize',resize);

    var drag=false,lx=0,ly=0,el=renderer.domElement;
    el.addEventListener('mousedown',function(e){drag=true;lx=e.clientX;ly=e.clientY;});
    window.addEventListener('mousemove',function(e){
      if(!drag) return;
      tg.theta=Math.max(-.9,Math.min(.9,tg.theta-(e.clientX-lx)*.005));
      tg.phi=Math.max(.55,Math.min(1.42,tg.phi-(e.clientY-ly)*.003));
      lx=e.clientX; ly=e.clientY;
    });
    window.addEventListener('mouseup',function(){drag=false;});
    el.addEventListener('touchstart',function(e){drag=true;lx=e.touches[0].clientX;ly=e.touches[0].clientY;},{passive:true});
    el.addEventListener('touchmove',function(e){
      if(!drag) return;
      var t=e.touches[0];
      tg.theta=Math.max(-.9,Math.min(.9,tg.theta-(t.clientX-lx)*.005));
      tg.phi=Math.max(.55,Math.min(1.42,tg.phi-(t.clientY-ly)*.003));
      lx=t.clientX; ly=t.clientY; if(e.cancelable) e.preventDefault();
    },{passive:false});
    el.addEventListener('wheel',function(e){ tg.r=Math.max(7,Math.min(22,tg.r+(e.deltaY>0?1:-1)*.7)); if(e.cancelable)e.preventDefault(); },{passive:false});

    var t0=performance.now(), raf;
    function tick(now){
      raf=requestAnimationFrame(tick);
      if(!host.clientWidth||!host.clientHeight){ t0=now; return; }
      var dt=Math.min(.05,(now-t0)/1000); t0=now;
      var k=1-Math.pow(.0016,dt);
      p += (goal-p)*Math.min(1,k*.34);
      if(Math.abs(goal-p)<.002) p=goal;
      apply(p);
      view.theta+=(tg.theta-view.theta)*k;
      view.phi+=(tg.phi-view.phi)*k;
      view.r+=(tg.r-view.r)*k;
      view.ty+=(tg.ty-view.ty)*k;
      applyCam();
      if(hook) hook(now);
      renderer.render(scene,cam);
    }
    setStep(0); apply(0); applyCam(); resize();
    raf=requestAnimationFrame(tick);
    window.__S3D={cam:cam, scene:scene, view:view, tg:tg, root:root, slideG:slideG, THREE:THREE};
    return { setStep:setStep, resize:resize, onFrame:function(f){hook=f;}, renderer:renderer, camera:cam };
  }
  return {boot:boot};
})();