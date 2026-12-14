/* ===== Micro3D v2：单目显微镜 3D 场景（依赖 three.min.js） ===== */
window.Micro3D = (function(){
  'use strict';

  function envMap(renderer){
    var c = document.createElement('canvas'); c.width = 1024; c.height = 512;
    var g = c.getContext('2d');
    var lg = g.createLinearGradient(0,0,0,512);
    lg.addColorStop(0,'#ffffff'); lg.addColorStop(.40,'#f6fafc');
    lg.addColorStop(.56,'#dbe4ea'); lg.addColorStop(.80,'#aab6be'); lg.addColorStop(1,'#6f7c86');
    g.fillStyle = lg; g.fillRect(0,0,1024,512);
    function blob(x,y,r,a){
      var rg = g.createRadialGradient(x,y,0,x,y,r);
      rg.addColorStop(0,'rgba(255,255,255,'+a+')'); rg.addColorStop(1,'rgba(255,255,255,0)');
      g.fillStyle = rg; g.fillRect(x-r,y-r,r*2,r*2);
    }
    blob(240,110,230,1); blob(780,70,140,.6); blob(520,320,430,.25);
    var tex = new THREE.CanvasTexture(c);
    tex.mapping = THREE.EquirectangularReflectionMapping;
    var pm = new THREE.PMREMGenerator(renderer); pm.compileEquirectangularShader();
    var env = pm.fromEquirectangular(tex).texture; pm.dispose(); tex.dispose();
    return env;
  }

  function roundPoly(pts, r){
    var s = new THREE.Shape(), n = pts.length;
    for(var i=0;i<n;i++){
      var p0=pts[(i+n-1)%n], p1=pts[i], p2=pts[(i+1)%n];
      var v1x=p0[0]-p1[0], v1y=p0[1]-p1[1], v2x=p2[0]-p1[0], v2y=p2[1]-p1[1];
      var l1=Math.hypot(v1x,v1y), l2=Math.hypot(v2x,v2y);
      var rr = Math.min(r, l1*.45, l2*.45);
      var ax=p1[0]+v1x/l1*rr, ay=p1[1]+v1y/l1*rr;
      var bx=p1[0]+v2x/l2*rr, by=p1[1]+v2y/l2*rr;
      if(i===0) s.moveTo(ax,ay);
      s.lineTo(ax,ay);
      s.quadraticCurveTo(p1[0],p1[1],bx,by);
    }
    s.closePath();
    return s;
  }
  function roundedRect(w,d,rr){
    var s = new THREE.Shape();
    s.moveTo(-w/2+rr,-d/2); s.lineTo(w/2-rr,-d/2); s.quadraticCurveTo(w/2,-d/2,w/2,-d/2+rr);
    s.lineTo(w/2,d/2-rr); s.quadraticCurveTo(w/2,d/2,w/2-rr,d/2);
    s.lineTo(-w/2+rr,d/2); s.quadraticCurveTo(-w/2,d/2,-w/2,d/2-rr);
    s.lineTo(-w/2,-d/2+rr); s.quadraticCurveTo(-w/2,-d/2,-w/2+rr,-d/2);
    return s;
  }

  function boot(host, opt){
    var renderer;
    try{ renderer = new THREE.WebGLRenderer({antialias:true, alpha:true}); }
    catch(e){ return null; }
    var W0 = host.clientWidth||900, H0 = host.clientHeight||620;
    renderer.setPixelRatio(Math.min(window.devicePixelRatio||1, 2));
    renderer.setSize(W0,H0);
    renderer.shadowMap.enabled = true;
    renderer.shadowMap.type = THREE.PCFSoftShadowMap;
    renderer.toneMapping = THREE.ACESFilmicToneMapping;
    renderer.toneMappingExposure = .96;
    if('outputColorSpace' in renderer) renderer.outputColorSpace = THREE.SRGBColorSpace;
    renderer.domElement.style.cssText = 'display:block;width:100%;height:100%;touch-action:none;';
    host.appendChild(renderer.domElement);

    var scene = new THREE.Scene();
    scene.environment = envMap(renderer);
    var cam = new THREE.PerspectiveCamera(30, W0/H0, .1, 100);

    /* ---------- 灯光 ---------- */
    scene.add(new THREE.HemisphereLight(0xffffff, 0xd2dee6, .16));
    var key = new THREE.DirectionalLight(0xfff6ea, 1.95);
    key.position.set(3.4, 6.0, 4.6); key.castShadow = true;
    key.shadow.mapSize.set(1024,1024);
    key.shadow.camera.left=-2.2; key.shadow.camera.right=2.2;
    key.shadow.camera.top=4.2; key.shadow.camera.bottom=-.6;
    key.shadow.camera.near=.5; key.shadow.camera.far=16;
    key.shadow.bias=-.0010; key.shadow.radius=2.6;
    scene.add(key);
    var fill = new THREE.DirectionalLight(0xcfe6f5, .42); fill.position.set(-5, 2.0, 2.2); scene.add(fill);
    var rim  = new THREE.DirectionalLight(0xffffff, .95); rim.position.set(-2.2, 3.6, -5.2); scene.add(rim);

    /* ---------- 材质 ---------- */
    var M = {
      body: new THREE.MeshPhysicalMaterial({color:0xdae1e6, roughness:.44, metalness:.12, clearcoat:.28, clearcoatRoughness:.5, envMapIntensity:.5}),
      body2: new THREE.MeshPhysicalMaterial({color:0xc4ccd3, roughness:.5, metalness:.16, envMapIntensity:.5}),
      dark: new THREE.MeshStandardMaterial({color:0x30363c, roughness:.5, metalness:.3, envMapIntensity:.85}),
      chrome: new THREE.MeshStandardMaterial({color:0xbfcad2, roughness:.24, metalness:.85, envMapIntensity:.95}),
      stage: new THREE.MeshPhysicalMaterial({color:0x39424a, roughness:.5, metalness:.42, clearcoat:.35, envMapIntensity:.8}),
      band10: new THREE.MeshStandardMaterial({color:0xd8ae3c, roughness:.34, metalness:.35}),
      band40: new THREE.MeshStandardMaterial({color:0x3f83c4, roughness:.34, metalness:.35}),
      band100: new THREE.MeshStandardMaterial({color:0xe9eff3, roughness:.34, metalness:.35}),
      lens: new THREE.MeshPhysicalMaterial({color:0x0a2432, roughness:.05, metalness:.1, clearcoat:1, ior:1.62}),
      slide: new THREE.MeshPhysicalMaterial({color:0xeaf7fc, roughness:.06, metalness:0, transmission:.88, thickness:.14, ior:1.5, transparent:true}),
      water: new THREE.MeshPhysicalMaterial({color:0xcfeaf6, roughness:.05, metalness:0, transmission:.7, thickness:.05, ior:1.33, transparent:true}),
      light: new THREE.MeshBasicMaterial({color:0xffe9a8, transparent:true, opacity:.30, blending:THREE.AdditiveBlending, depthWrite:false})
    };

    var root = new THREE.Group(); scene.add(root);
    var G = {objs:[]};
    ['base','arm','tube','eyepiece','nosepiece','stage','mirror','coarse','fine','dia'].forEach(function(k){
      G[k] = new THREE.Group(); root.add(G[k]);
    });

    function mg(mesh, part, parent){
      if(part) mesh.userData.part = part;
      mesh.castShadow = true; mesh.receiveShadow = true;
      (parent||root).add(mesh); return mesh;
    }
    function cyl(rt, rb, h, seg, mat){ return new THREE.Mesh(new THREE.CylinderGeometry(rt, rb, h, seg||48), mat); }
    function bx(w,h,d,mat){ return new THREE.Mesh(new THREE.BoxGeometry(w,h,d), mat); }
    function tor(r, tube, mat, seg){ return new THREE.Mesh(new THREE.TorusGeometry(r, tube, 16, seg||52), mat); }
    function extrude(shape, depth, bevel, mat){
      var g = new THREE.ExtrudeGeometry(shape, {depth:depth, bevelEnabled:true, bevelThickness:bevel, bevelSize:bevel, bevelSegments:2, curveSegments:20});
      g.translate(0,0,-depth/2);
      return new THREE.Mesh(g, mat);
    }

    /* ---------- 台面 ---------- */
    (function(){
      var c = document.createElement('canvas'); c.width=c.height=256;
      var g = c.getContext('2d');
      var rg = g.createRadialGradient(128,128,20,128,128,128);
      rg.addColorStop(0,'#fff'); rg.addColorStop(.62,'rgba(255,255,255,.9)'); rg.addColorStop(1,'rgba(255,255,255,0)');
      g.fillStyle=rg; g.fillRect(0,0,256,256);
      var t = new THREE.CanvasTexture(c);
      var gmat = new THREE.MeshStandardMaterial({color:0xffffff, roughness:1, metalness:0, transparent:true, alphaMap:t, depthWrite:false});
      gmat.toneMapped = false;
      var ground = new THREE.Mesh(new THREE.CircleGeometry(2.4, 64), gmat);
      ground.rotation.x = -Math.PI/2; ground.position.y = 0; ground.receiveShadow = true;
      scene.add(ground);
    })();

    /* ---------- 镜座：马蹄形 ---------- */
    (function(){
      var pts = [[.91,.97],[.93,.49],[.90,.10],[.82,-.33],[.64,-.68],[.36,-.87],[0,-.92],
                 [-.36,-.87],[-.64,-.68],[-.82,-.33],[-.90,.10],[-.93,.49],[-.91,.97],
                 [-.30,.95],[-.30,.06],[.30,.06],[.30,.95]];
      var m = extrude(roundPoly(pts,.12), .26, .05, M.body);
      m.rotation.x = -Math.PI/2; m.position.y = .26;
      mg(m,'base',G.base);
      var pad = extrude(roundPoly(pts.map(function(p){return [p[0]*.97,p[1]*.97];}),.12), .028, .008,
        new THREE.MeshStandardMaterial({color:0x22272b, roughness:.92, metalness:.05}));
      pad.rotation.x = -Math.PI/2; pad.position.y = .016; mg(pad,'base',G.base);
      var seat = cyl(.36,.42,.07, 44, M.body2); seat.position.set(0,.29,-.42); mg(seat,'base',G.base);
    })();

    /* ---------- 镜臂 ---------- */
    (function(){
      var pts = [[-.58,.26],[-.60,2.18],[-.52,2.72],[-.30,3.02],[-.02,3.14],[.285,3.14],
                 [.285,2.82],[.12,2.72],[-.045,2.55],[-.165,2.18],[-.215,.26]];
      var sh = roundPoly(pts, .20);
      var m = extrude(sh, .28, .03, M.body);
      m.rotation.y = -Math.PI/2; m.position.set(.14, 0, -.40);
      mg(m,'arm',G.arm);
      var clamp = bx(.30,.16,.30, M.body2); clamp.position.set(0,3.02,.14); mg(clamp,'arm',G.arm);
      var plate = bx(.005,.26,.16, M.chrome); plate.position.set(.142,1.86,-.56); mg(plate,'arm',G.arm);
      var s1 = cyl(.038,.038,.03, 18, M.chrome); s1.rotation.z = Math.PI/2; s1.position.set(.155,1.62,-.50); mg(s1,'arm',G.arm);
      var s2 = cyl(.030,.030,.03, 18, M.chrome); s2.rotation.z = Math.PI/2; s2.position.set(.155,1.34,-.50); mg(s2,'arm',G.arm);
    })();

    /* ---------- 镜筒 / 目镜 ---------- */
    (function(){
      var tube = cyl(.205,.19,.70, 48, M.body2); tube.position.set(0,2.80,.30); mg(tube,'tube',G.tube);
      var c1 = tor(.207,.026, M.chrome); c1.rotation.x = Math.PI/2; c1.position.set(0,3.06,.30); mg(c1,'tube',G.tube);
      var c2 = tor(.196,.022, M.chrome); c2.rotation.x = Math.PI/2; c2.position.set(0,2.52,.30); mg(c2,'tube',G.tube);
      var ep = cyl(.238,.215,.30, 44, M.body); ep.position.set(0,3.30,.30); mg(ep,'eyepiece',G.eyepiece);
      var kn = cyl(.252,.252,.062, 60, M.dark); kn.position.set(0,3.47,.30); mg(kn,'eyepiece',G.eyepiece);
      for(var i=0;i<44;i++){
        var a = i/44*Math.PI*2;
        var rib = bx(.012,.062,.016, M.dark);
        rib.position.set(Math.cos(a)*.248, 3.47, .30+Math.sin(a)*.248); rib.rotation.y = -a;
        mg(rib,null,G.eyepiece);
      }
      var ring = tor(.238,.013, M.chrome); ring.rotation.x = Math.PI/2; ring.position.set(0,3.502,.30); mg(ring,'eyepiece',G.eyepiece);
      var cup = cyl(.258,.238,.075, 48, M.dark); cup.position.set(0,3.545,.30); mg(cup,'eyepiece',G.eyepiece);
      var lens = new THREE.Mesh(new THREE.CircleGeometry(.182, 40), M.lens);
      lens.rotation.x = -Math.PI/2; lens.position.set(0,3.582,.30); mg(lens,'eyepiece',G.eyepiece);
    })();

    /* ---------- 转换器与物镜 ---------- */
    var OBJ = [{len:.28, band:M.band10},{len:.42, band:M.band40},{len:.58, band:M.band100}];
    (function(){
      var np = new THREE.Group(); np.position.set(.145, 2.36, .30); G.nosepiece.add(np); G.np = np;
      var cone = cyl(.315,.185,.16, 48, M.body2); cone.position.y = -.01; mg(cone,'nosepiece',np);
      var rim = tor(.315,.026, M.chrome); rim.rotation.x = Math.PI/2; rim.position.y = -.088; mg(rim,'nosepiece',np);
      var top = cyl(.15,.165,.07, 32, M.body2); top.position.y = .085; mg(top,'nosepiece',np);
      for(var k=0;k<3;k++){
        var ang = Math.PI + k*Math.PI*2/3;
        var og = new THREE.Group();
        og.position.set(Math.cos(ang)*.145, 0, Math.sin(ang)*.145);
        var o = OBJ[k];
        var body = cyl(.084,.072,o.len, 30, M.body); body.position.y = -.09-o.len/2; mg(body,'obj',og);
        var b1 = tor(.086,.012, o.band); b1.rotation.x = Math.PI/2; b1.position.y = -.09-o.len*.28; mg(b1,'obj',og);
        var b2 = tor(.081,.009, o.band); b2.rotation.x = Math.PI/2; b2.position.y = -.09-o.len*.48; mg(b2,'obj',og);
        var tip = cyl(.058,.046,.055, 26, M.chrome); tip.position.y = -.09-o.len-.012; mg(tip,'obj',og);
        var tl = new THREE.Mesh(new THREE.CircleGeometry(.038, 22), M.lens);
        tl.rotation.x = Math.PI/2; tl.position.y = -.09-o.len-.042; mg(tl,'obj',og);
        np.add(og); G.objs.push(og);
      }
    })();

    /* ---------- 粗细准焦螺旋 ---------- */
    G.spinC = []; G.spinF = [];
    (function(){
      [1,-1].forEach(function(sgn){
        var shaft = cyl(.072,.072,.28, 24, M.chrome); shaft.rotation.z = Math.PI/2; shaft.position.set(sgn*.26,2.10,-.44); mg(shaft,'coarse',G.coarse);
        // 粗准焦：以自身轴心为支点旋转
        var sc = new THREE.Group(); sc.position.set(sgn*.44,2.10,-.44); G.coarse.add(sc); G.spinC.push(sc);
        var ck = cyl(.225,.225,.145, 56, M.body); ck.rotation.z = Math.PI/2; mg(ck,'coarse',sc);
        var cr = tor(.225,.017, M.chrome); cr.rotation.y = Math.PI/2; cr.position.x = sgn*.075; mg(cr,'coarse',sc);
        for(var i2=0;i2<40;i2++){
          var a2 = i2/40*Math.PI*2;
          var rb = bx(.140,.014,.018, M.body2);
          rb.position.set(0, Math.cos(a2)*.226, Math.sin(a2)*.226);
          rb.rotation.x = -a2; mg(rb,'coarse',sc);
        }
        var fs = cyl(.052,.052,.12, 20, M.chrome); fs.rotation.z = Math.PI/2; fs.position.set(sgn*.575,2.10,-.44); mg(fs,'fine',G.fine);
        // 细准焦
        var sf = new THREE.Group(); sf.position.set(sgn*.68,2.10,-.44); G.fine.add(sf); G.spinF.push(sf);
        var fk = cyl(.142,.142,.10, 44, M.body); fk.rotation.z = Math.PI/2; mg(fk,'fine',sf);
        var fr = tor(.142,.014, M.chrome); fr.rotation.y = Math.PI/2; fr.position.x = sgn*.052; mg(fr,'fine',sf);
      });
    })();

    /* ---------- 载物台 / 遮光器 ---------- */
    (function(){
      var sh = roundedRect(1.16,.84,.09);
      var hole = new THREE.Path(); hole.absarc(0,.08,.148,0,Math.PI*2,true); sh.holes.push(hole);
      var m = extrude(sh, .07, .011, M.stage);
      m.rotation.x = -Math.PI/2; m.position.set(0,1.79,.26);
      mg(m,'stage',G.stage);
      var hr = tor(.158,.011, M.chrome); hr.rotation.x = Math.PI/2; hr.position.set(0,1.866,.34); mg(hr,'stage',G.stage);
      [1,-1].forEach(function(sgn){
        var a1 = bx(.085,.030,.28, M.chrome); a1.position.set(sgn*.30,1.892,.58); mg(a1,'stage',G.stage);
        var lip = bx(.085,.026,.09, M.chrome); lip.position.set(sgn*.30,1.876,.73); mg(lip,'stage',G.stage);
        var spr = cyl(.024,.024,.08, 14, M.chrome); spr.rotation.x = Math.PI/2; spr.position.set(sgn*.30,1.884,.46); mg(spr,'stage',G.stage);
      });
      var brk = bx(.30,.20,.24, M.body2); brk.position.set(0,1.71,-.19); mg(brk,'stage',G.stage);
      var dd = cyl(.195,.205,.095, 44, M.dark); dd.position.set(0,1.63,.30); mg(dd,'diaphragm',G.dia);
      var dh = cyl(.072,.072,.018, 24, M.body2); dh.position.set(0,1.682,.30); mg(dh,'diaphragm',G.dia);
      [[.050,.085],[.036,.0],[.019,-.085]].forEach(function(o){
        var h = new THREE.Mesh(new THREE.CircleGeometry(o[0],18), new THREE.MeshBasicMaterial({color:0x080f13}));
        h.rotation.x = -Math.PI/2; h.position.set(o[1],1.684,.30+o[1]*.4); G.dia.add(h);
      });
      var lever = bx(.19,.042,.05, M.chrome); lever.position.set(.285,1.615,.30); mg(lever,'diaphragm',G.dia);
      var lk = new THREE.Mesh(new THREE.SphereGeometry(.033,16,12), M.chrome); lk.position.set(.38,1.615,.30); mg(lk,'diaphragm',G.dia);
    })();

    /* ---------- 反光镜 ---------- */
    (function(){
      var mount = cyl(.09,.10,.05, 24, M.body2); mount.position.set(0,.31,.06); mg(mount,'mirror',G.mirror);
      [1,-1].forEach(function(sgn){
        var a = cyl(.022,.022,.46, 14, M.chrome);
        a.position.set(sgn*.13,.52,.19); a.rotation.x = -.30; a.rotation.z = sgn*.06; mg(a,'mirror',G.mirror);
      });
      var bar = cyl(.022,.022,.28, 14, M.chrome); bar.rotation.z = Math.PI/2; bar.position.set(0,.665,.32); mg(bar,'mirror',G.mirror);
      var mgrp = new THREE.Group(); mgrp.position.set(0,.76,.30); mgrp.rotation.x = -.80; G.mirror.add(mgrp);
      var disc = cyl(.255,.255,.030, 56, M.chrome); disc.rotation.x = Math.PI/2; mg(disc,'mirror',mgrp);
      var back = cyl(.258,.258,.026, 56, M.body2); back.rotation.x = Math.PI/2; back.position.y = -.028; mg(back,'mirror',mgrp);
      var ring = tor(.258,.016, M.dark); ring.position.y = -.008; mg(ring,'mirror',mgrp);
      var hd = bx(.09,.026,.14, M.chrome); hd.position.set(0,-.05,-.20); mg(hd,'mirror',mgrp);
    })();

    /* ---------- 对光光路 ---------- */
    var beam = new THREE.Group(); root.add(beam);
    (function(){
      var b1 = new THREE.Mesh(new THREE.CylinderGeometry(.085,.16,1.02,24,1,true), M.light);
      b1.position.set(0,1.18,.31); beam.add(b1);
      var b2 = new THREE.Mesh(new THREE.CylinderGeometry(.135,.175,.56,24,1,true), M.light);
      b2.position.set(0,2.22,.30); beam.add(b2);
      var spot = new THREE.Mesh(new THREE.CircleGeometry(.142,32), new THREE.MeshBasicMaterial({color:0xfff8e2, transparent:true, opacity:.9}));
      spot.rotation.x = -Math.PI/2; spot.position.set(0,1.868,.34); beam.add(spot);
      beam.visible = false;
    })();

    /* ---------- 装片 ---------- */
    var slideG = new THREE.Group(); root.add(slideG);
    var coverG = new THREE.Group();
    (function(){
      var g1 = new THREE.Mesh(new THREE.BoxGeometry(.58,.016,.24), M.slide);
      g1.position.set(0,1.876,.44); g1.castShadow = true; slideG.add(g1);
      var w = new THREE.Mesh(new THREE.CylinderGeometry(.042,.046,.014,24), M.water);
      w.position.set(-.02,1.888,.48); slideG.add(w);
      var cv = new THREE.Mesh(new THREE.BoxGeometry(.115,.010,.115), M.slide);
      cv.position.set(0,0,0); coverG.add(cv);
      coverG.position.set(-.02,1.898,.48);
      slideG.add(coverG);
      slideG.visible = false;
    })();

    /* ---------- 高亮框 ---------- */
    var hiMat = new THREE.MeshBasicMaterial({color:0xf2b544, transparent:true, opacity:.045, depthWrite:false});
    var hiLine = new THREE.LineBasicMaterial({color:0xE4A32B, transparent:true, opacity:.85});
    var hiList = [];
    function clearHi(){ hiList.forEach(function(o){ o.parent && o.parent.remove(o); }); hiList = []; }
    function highlight(parts){
      clearHi();
      (parts||[]).forEach(function(p){
        var g = G[p]; if(!g) return;
        var bb = new THREE.Box3().setFromObject(g);
        if(!isFinite(bb.min.x)) return;
        var sz = bb.getSize(new THREE.Vector3()), c = bb.getCenter(new THREE.Vector3());
        var geo = new THREE.BoxGeometry(sz.x+.06, sz.y+.06, sz.z+.06);
        var l = new THREE.LineSegments(new THREE.EdgesGeometry(geo), hiLine);
        l.position.copy(c); root.add(l); hiList.push(l);
      });
    }

    /* ---------- 相机 ---------- */
    var view = {theta:.52, phi:1.27, r:8.15, ty:1.96};
    var goal = {theta:.46, phi:1.27, r:8.15, ty:1.96};
    function applyCam(){
      var sp = Math.sin(view.phi);
      cam.position.set(sp*Math.sin(view.theta)*view.r, Math.cos(view.phi)*view.r+view.ty, sp*Math.cos(view.theta)*view.r);
      cam.lookAt(0, view.ty, .10);
    }
    function resize(){
      var w = host.clientWidth, h = host.clientHeight;
      if(!w||!h) return;
      renderer.setSize(w,h); cam.aspect=w/h; cam.updateProjectionMatrix();
    }
    window.addEventListener('resize', resize);

    var drag=false, lx=0, ly=0, moved=0, el = renderer.domElement;
    el.style.cursor='grab';
    function down(e){ drag=true; moved=0; var p=e.touches?e.touches[0]:e; lx=p.clientX; ly=p.clientY; el.style.cursor='grabbing'; }
    function move(e){
      if(!drag) return;
      var p=e.touches?e.touches[0]:e;
      var dx=p.clientX-lx, dy=p.clientY-ly; lx=p.clientX; ly=p.clientY;
      moved += Math.abs(dx)+Math.abs(dy);
      goal.theta = Math.max(-1.05, Math.min(1.05, goal.theta - dx*.0055));
      goal.phi   = Math.max(.50, Math.min(1.62, goal.phi - dy*.0035));
      if(e.cancelable) e.preventDefault();
    }
    function up(){ drag=false; el.style.cursor='grab'; }
    el.addEventListener('mousedown',down); window.addEventListener('mousemove',move); window.addEventListener('mouseup',up);
    el.addEventListener('touchstart',down,{passive:true}); el.addEventListener('touchmove',move,{passive:false}); el.addEventListener('touchend',up);
    el.addEventListener('wheel',function(e){
      goal.r = Math.max(2.0, Math.min(9.4, goal.r + (e.deltaY>0?1:-1)*.38));
      if(e.cancelable) e.preventDefault();
    },{passive:false});

    var ray = new THREE.Raycaster(), ndc = new THREE.Vector2(), pickCb = null;
    el.addEventListener('click', function(e){
      if(moved>7) return;
      var r = el.getBoundingClientRect();
      ndc.x = ((e.clientX-r.left)/r.width)*2-1;
      ndc.y = -((e.clientY-r.top)/r.height)*2+1;
      ray.setFromCamera(ndc, cam);
      var hits = ray.intersectObjects(root.children, true);
      for(var i=0;i<hits.length;i++){
        var o = hits[i].object;
        while(o && !o.userData.part) o = o.parent;
        if(o && o.userData.part && pickCb){ pickCb(o.userData.part, e); break; }
      }
    });

    /* ---------- 状态 ---------- */
    var st = {step:0, mag:10, npRot:0, tgtNp:0, tubeY:0, t0:0, cA:0, fA:0};
    var NPY = 2.36;
    function setStep(n){
      if(n!==st.step){ st.t0 = performance.now(); }
      st.step = n;
      st.tgtNp = {10:0,40:1,100:2}[st.mag]*(Math.PI*2/3);
      if(n===0){ goal.theta=.52; goal.phi=1.27; goal.r=8.15; goal.ty=1.96; }
      if(n===1){ goal.theta=.30; goal.phi=1.36; goal.r=7.4; goal.ty=1.74; }
      if(n===2){ goal.theta=.52; goal.phi=1.10; goal.r=4.6; goal.ty=1.88; }
      if(n===3){ goal.theta=.74; goal.phi=1.18; goal.r=4.6; goal.ty=2.04; }
      if(n===4){ goal.theta=.22; goal.phi=1.14; goal.r=4.9; goal.ty=2.06; }
      beam.visible = n>=1;
      slideG.visible = n>=2;
    }
    function setMag(m){ st.mag = m; st.tgtNp = {10:0,40:1,100:2}[m]*(Math.PI*2/3); }

    var t0 = performance.now(), raf, hook = null;
    function tick(now){
      raf = requestAnimationFrame(tick);
      if(!host.clientWidth||!host.clientHeight){ t0=now; return; }
      var dt = Math.min(.05,(now-t0)/1000); t0 = now;
      var k = 1-Math.pow(.0016, dt);
      view.theta += (goal.theta-view.theta)*k;
      view.phi   += (goal.phi-view.phi)*k;
      view.r     += (goal.r-view.r)*k;
      view.ty    += (goal.ty-view.ty)*k;
      applyCam();
      st.npRot += (st.tgtNp-st.npRot)*k*.75;
      if(G.np) G.np.rotation.y = st.npRot;
      var want = 0, cSpd = 0, fSpd = 0;
      if(st.step===3){
        var ft = (now - st.t0)/1000 * .58;
        if(ft < 1.25){                       // 粗准焦：镜筒下降
          var q = ft/1.25;
          want = -.058 * (1-Math.pow(1-q,2));
          cSpd = 1.5;
        }else if(ft < 2.25){                 // 粗准焦：反向上升
          var q2 = (ft-1.25)/1.0;
          want = -.058 + .034 * (q2*q2*(3-2*q2));
          cSpd = 1.1;
        }else{                               // 细准焦：微动后稳定
          var q3 = ft-2.25;
          want = -.024 + .009 * Math.exp(-q3*1.9) * Math.sin(q3*10.5);
          fSpd = q3<1.4 ? .92 : 0;
        }
      }
      st.tubeY += (want-st.tubeY)*Math.min(1, dt*14);
      G.tube.position.y = st.tubeY; G.eyepiece.position.y = st.tubeY;
      if(G.np) G.np.position.y = NPY + st.tubeY;
      st.cA += dt*cSpd; st.fA += dt*fSpd;
      G.spinC.forEach(function(g){ g.rotation.x = st.cA; });
      G.spinF.forEach(function(g){ g.rotation.x = st.fA; });
      if(hiList.length) hiMat.opacity = .16 + .14*(0.5+0.5*Math.sin(now/380));
      renderer.render(scene, cam);
      if(hook) hook();
    }

    var ANCHORS = {
      eyepiece:[0,3.40,.30], tube:[0,2.86,.30], nosepiece:[.145,2.36,.30], obj:[0,2.10,.30],
      stage:[.52,1.83,.50], diaphragm:[.40,1.61,.30], mirror:[0,.70,.32],
      coarse:[.52,2.10,-.44], fine:[.74,2.10,-.44], arm:[0,1.55,-.52], base:[0,.13,.62]
    };
    function project(name){
      var a = ANCHORS[name]; if(!a) return null;
      var v = new THREE.Vector3(a[0],a[1],a[2]).project(cam);
      return {x:(v.x*.5+.5), y:(-v.y*.5+.5), z:v.z};
    }

    setStep(0); applyCam(); resize();
    raf = requestAnimationFrame(tick);

    return {
      setStep:setStep, setMag:setMag, highlight:highlight, project:project,
      onPick:function(f){ pickCb=f; },
      onFrame:function(f){ hook=f; },
      resize:resize, renderer:renderer, camera:cam
    };
  }
  return {boot:boot};
})();