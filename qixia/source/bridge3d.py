# -*- coding: utf-8 -*-
"""赵州桥真 3D 舞台：stage_html() 返回自包含 HTML fragment（无外部 CDN）。

用法（整合方）：
    from bridge3d import stage_html
    html = stage_html()                       # 默认加载 assets/models/zhaozhou.glb
    html = stage_html("assets/models/zhaozhou.glb")
模型文件须随站点发布到页面相对路径 assets/models/zhaozhou.glb
（生成器：tools/make_zhaozhou.py）。注意 fetch 在 file:// 下可能被浏览器拦截，
请经 http(s) 打开；加载失败时 fragment 显示兜底说明与关键尺寸。

交互：拖动旋转、滚轮/双指缩放、点击部件高亮；fragment 内置部件按钮
（全览/主拱/敞肩小拱/桥台/栏板望柱/尺寸），尺寸步在画面上叠加标注线。
对外钩子：window.__bridgeStep(i)，i=-1 全览，0 主拱，1 敞肩小拱，
2 桥台，3 栏板望柱，4 尺寸；切换时 document 派发 CustomEvent('bridge-step',
{detail:{step:i}})，供页面分步讲解（.step）联动。单页放一个实例为宜
（__bridgeStep 指向最后初始化的实例）。
GLB 解析思路借鉴科学七下 _tpl/b3d.js（parseGLB/accessorData），
渲染器为本文件自写的极简 WebGL1 实现，不依赖 three.js。
"""

_CSS = r"""
.bz-wrap{max-width:960px;margin:0 auto;background:#FFFDF8;border:1px solid #E3D9C8;
border-radius:18px;overflow:hidden;box-shadow:0 10px 30px rgba(60,45,20,.10);
font-family:"Noto Sans SC","Noto Sans CJK SC","PingFang SC","Microsoft YaHei",sans-serif;color:#2B2620}
.bz-head{display:flex;flex-wrap:wrap;gap:6px 14px;align-items:baseline;justify-content:space-between;
padding:14px 18px 10px}
.bz-head b{font-family:"Noto Serif SC","Noto Serif CJK SC","Songti SC",serif;font-size:19px;letter-spacing:1px}
.bz-head b i{font-style:normal;color:#B23A2E}
.bz-hint{font-size:12.5px;color:#6B6257}
.bz-stage{position:relative;width:100%;aspect-ratio:8/5;max-height:600px;
background:linear-gradient(180deg,#DCEBF2 0%,#EDF0E4 55%,#F3EAD8 100%)}
.bz-stage canvas{position:absolute;inset:0;width:100%;height:100%;display:block}
.bz-gl{touch-action:none;cursor:grab}
.bz-gl:active{cursor:grabbing}
.bz-dim{pointer-events:none}
.bz-msg{position:absolute;inset:0;display:none;align-items:center;justify-content:center;
text-align:center;padding:24px;font-size:14.5px;line-height:1.9;color:#6B6257}
.bz-msg.on{display:flex}
.bz-msg b{color:#B23A2E}
.bz-bar{display:flex;flex-wrap:wrap;gap:8px;padding:12px 16px 4px}
.bz-bar button{min-height:44px;border-radius:999px;border:1px solid #E3D9C8;background:#fff;
padding:8px 18px;font-size:14px;cursor:pointer;font-family:inherit;color:#2B2620}
.bz-bar button.on{background:#B23A2E;border-color:#B23A2E;color:#fff;font-weight:700}
.bz-cap{padding:8px 18px 4px;font-size:14.5px;line-height:1.8;min-height:52px}
.bz-cap b{color:#B23A2E}
.bz-note{padding:0 18px 14px;font-size:12.5px;line-height:1.7;color:#6B6257}
@media (max-width:640px){.bz-stage{aspect-ratio:4/3}.bz-head b{font-size:17px}}
"""

_JS = r"""
(function(){
'use strict';
var wrap=(document.currentScript&&document.currentScript.previousElementSibling)||
         document.querySelector('.bz-wrap');
if(!wrap)return;
var glCanvas=wrap.querySelector('.bz-gl'),dimCanvas=wrap.querySelector('.bz-dim'),
    msg=wrap.querySelector('.bz-msg'),cap=wrap.querySelector('.bz-cap'),
    btns=[].slice.call(wrap.querySelectorAll('[data-bz-step]'));
var STEP_NODE=['main_arch','small_arches','abutments','deck_railing',null];
var STEP_CAP=[
 '<b>主拱</b>：单孔石拱，净跨 37.02 米、矢高 7.23 米，跨度大而弧形平缓；'+
 '拱券由 <b>28 道</b>拱券并列砌筑（放大可数券缝），一道损坏不致全桥垮塌。',
 '<b>敞肩小拱</b>：主拱两肩各开 2 个小拱、共 <b>4 个</b>，既减轻桥身自重、节省石料，'+
 '涨水时又能分流泄洪。这是世界桥梁史上的首创，赵州桥是现存最古老的敞肩石拱桥。',
 '<b>桥台</b>：两端桥台承托主拱传来的推力，翼墙与两岸相接；桥全长 64.40 米。'+
 '主拱弧形平缓，推力大，桥台与地基的稳固正是它屹立千四百年的关键。',
 '<b>栏板望柱</b>：桥面随拱势微隆，宽约 9 米，两侧设栏板与望柱，行人车马通行其上。'+
 '（栏杆形制为示意复原）',
 '<b>尺寸</b>：净跨 37.02 米 · 矢高 7.23 米 · 全长 64.40 米 · 桥宽约 9 米。'+
 '模型按真实尺寸（米）建模，标注线贴在桥身正前方平面上。'];
var CAP0='<b>赵州桥</b>：隋朝工匠李春设计建造，约 605 年建成，横跨洨河。'+
 '点上方按钮或直接点模型部件，逐个看它的结构。';
var step=-1,items=[],ready=false;
function fail(why){
  msg.innerHTML='<div><b>3D 模型未能加载</b>（'+why+'）。<br>'+
   '赵州桥：隋李春约 605 年建，净跨 37.02 米、矢高 7.23 米、全长 64.40 米、'+
   '桥宽约 9 米，敞肩小拱 4 个，主拱 28 道拱券并列。<br>'+
   '请经 http(s) 打开页面，并确认 assets/models/zhaozhou.glb 已随站点发布。</div>';
  msg.classList.add('on');
}
function setStep(i){
  step=(i===undefined||i===null)?-1:Math.max(-1,Math.min(4,i|0));
  btns.forEach(function(b){b.classList.toggle('on',+b.getAttribute('data-bz-step')===step);});
  cap.innerHTML=step<0?CAP0:STEP_CAP[step];
  dimCanvas.style.display=step===4?'block':'none';
  if(step===4){resize(false);theta=0.16;phi=1.22;
    dist=Math.max(fitDist()*1.14,74);
    /* 直接落位，不靠逐帧逼近，避免截图/首帧仍是旧近景、标注挤成一团 */
    cur.theta=theta;cur.phi=phi;cur.dist=dist;}
  document.dispatchEvent(new CustomEvent('bridge-step',{detail:{step:step}}));
}
window.__bridgeStep=setStep;
btns.forEach(function(b){b.addEventListener('click',function(){
  var i=+b.getAttribute('data-bz-step');setStep(i===step?-1:i);stopAuto();});});

/* ---------- GLB 解析（借鉴科学七下 b3d.js 的 parseGLB/accessorData） ---------- */
function parseGLB(buf){
  var dv=new DataView(buf);
  if(dv.getUint32(0,true)!==0x46546C67)throw new Error('not glb');
  var len=dv.getUint32(8,true),off=12,json=null,bin=null;
  while(off<len){
    var cl=dv.getUint32(off,true),ct=dv.getUint32(off+4,true);
    var data=buf.slice(off+8,off+8+cl);
    if(ct===0x4E4F534A)json=JSON.parse(new TextDecoder().decode(data));
    else if(ct===0x004E4942)bin=data;
    off+=8+cl+((cl%4)?4-cl%4:0);
  }
  return{json:json,bin:bin};
}
function accessorData(g,idx){
  var acc=g.json.accessors[idx],bv=g.json.bufferViews[acc.bufferView];
  var comp={5121:Uint8Array,5123:Uint16Array,5125:Uint32Array,5126:Float32Array}[acc.componentType];
  var n={SCALAR:1,VEC2:2,VEC3:3,VEC4:4}[acc.type];
  var start=(bv.byteOffset||0)+(acc.byteOffset||0);
  return{data:new comp(g.bin,start,acc.count*n),n:n,count:acc.count,
         type:acc.componentType,normalized:!!acc.normalized};
}

/* ---------- 极简 WebGL1 渲染 ---------- */
var gl=glCanvas.getContext('webgl',{alpha:true,antialias:true})||
       glCanvas.getContext('experimental-webgl');
if(!gl){fail('浏览器不支持 WebGL');return;}
var VS='attribute vec3 aPos;attribute vec3 aNor;attribute vec2 aUv;attribute vec4 aCol;'+
 'uniform mat4 uMvp;varying vec3 vN;varying vec2 vUv;varying vec4 vC;varying vec3 vW;'+
 'void main(){vN=aNor;vUv=aUv;vC=aCol;vW=aPos;gl_Position=uMvp*vec4(aPos,1.0);}';
var FS='precision highp float;varying vec3 vN;varying vec2 vUv;varying vec4 vC;varying vec3 vW;'+
 'uniform sampler2D uTex;uniform float uTexOn;uniform vec4 uBase;uniform float uDim;'+
 'uniform float uBoost;uniform float uShine;uniform vec3 uCam;'+
 'void main(){vec3 base=uBase.rgb*vC.rgb;'+
 'if(uTexOn>0.5)base*=texture2D(uTex,vUv).rgb;'+
 'vec3 N=normalize(vN);vec3 L=normalize(vec3(0.55,0.8,0.45));'+
 'float dif=max(dot(N,L),0.0);float hemi=0.55+0.45*N.y;'+
 'vec3 col=base*(0.34*hemi+1.02*dif+0.18);'+
 'vec3 V=normalize(uCam-vW);vec3 H=normalize(L+V);'+
 'col+=pow(max(dot(N,H),0.0),42.0)*uShine;'+
 'float lum=dot(col,vec3(0.35,0.45,0.20));'+
 'col=mix(col,vec3(lum)*0.55,uDim);'+
 'col=mix(col,col*vec3(1.28,0.94,0.64)+vec3(0.07,0.02,0.0),uBoost);'+
 'gl_FragColor=vec4(col,uBase.a*vC.a);}';
function shader(type,src){var s=gl.createShader(type);gl.shaderSource(s,src);
  gl.compileShader(s);if(!gl.getShaderParameter(s,gl.COMPILE_STATUS))
  throw new Error(gl.getShaderInfoLog(s));return s;}
var prog=gl.createProgram();
gl.attachShader(prog,shader(gl.VERTEX_SHADER,VS));
gl.attachShader(prog,shader(gl.FRAGMENT_SHADER,FS));
gl.linkProgram(prog);gl.useProgram(prog);
var A={},U={};
['aPos','aNor','aUv','aCol'].forEach(function(k){A[k]=gl.getAttribLocation(prog,k);});
['uMvp','uTex','uTexOn','uBase','uDim','uBoost','uShine','uCam'].forEach(
  function(k){U[k]=gl.getUniformLocation(prog,k);});
gl.enable(gl.DEPTH_TEST);gl.enable(gl.BLEND);
gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA);

function buffer(data){var b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);
  gl.bufferData(gl.ARRAY_BUFFER,data,gl.STATIC_DRAW);return b;}
function buildItems(g){
  var textures={};
  (g.json.images||[]).forEach(function(img,i){
    var bv=g.json.bufferViews[img.bufferView];
    var bytes=new Uint8Array(g.bin,bv.byteOffset||0,bv.byteLength);
    var tex=gl.createTexture();
    gl.bindTexture(gl.TEXTURE_2D,tex);
    gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,1,1,0,gl.RGBA,gl.UNSIGNED_BYTE,
                  new Uint8Array([200,190,170,255]));
    var im=new Image();
    im.onload=function(){gl.bindTexture(gl.TEXTURE_2D,tex);
      gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,false);
      gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,im);
      gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.REPEAT);
      gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.REPEAT);
      gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);
      gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);
      var aniso=gl.getExtension('EXT_texture_filter_anisotropic');
      if(aniso)gl.texParameterf(gl.TEXTURE_2D,aniso.TEXTURE_MAX_ANISOTROPY_EXT,
        Math.min(16,gl.getParameter(aniso.MAX_TEXTURE_MAX_ANISOTROPY_EXT)));
      gl.generateMipmap(gl.TEXTURE_2D);};
    im.src=URL.createObjectURL(new Blob([bytes],{type:img.mimeType||'image/png'}));
    textures[i]=tex;
  });
  g.json.nodes.forEach(function(node){
    if(node.mesh===undefined)return;
    g.json.meshes[node.mesh].primitives.forEach(function(p){
      var pos=accessorData(g,p.attributes.POSITION),
          nor=accessorData(g,p.attributes.NORMAL),
          uv=accessorData(g,p.attributes.TEXCOORD_0),
          col=accessorData(g,p.attributes.COLOR_0),
          idx=accessorData(g,p.indices);
      var md=g.json.materials[p.material]||{},pbr=md.pbrMetallicRoughness||{};
      var ib=gl.createBuffer();gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,ib);
      gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,idx.data,gl.STATIC_DRAW);
      items.push({node:node.name,posBuf:buffer(pos.data),norBuf:buffer(nor.data),
        uvBuf:buffer(uv.data),colBuf:buffer(col.data),idxBuf:ib,
        count:idx.count,idxType:idx.type===5125?gl.UNSIGNED_INT:gl.UNSIGNED_SHORT,
        base:pbr.baseColorFactor||[1,1,1,1],
        tex:pbr.baseColorTexture?textures[g.json.textures[pbr.baseColorTexture.index].source]:null,
        shine:md.name==='water'?0.55:0.05,alpha:md.alphaMode==='BLEND',
        cpuPos:pos.data,cpuIdx:idx.data});
    });
  });
}

/* ---------- 相机与矩阵 ---------- */
var target=[0,5.2,0],theta=0.62,phi=1.16,dist=84,
    cur={theta:theta,phi:phi,dist:dist},auto=true,interacted=false;
if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)auto=false;
function stopAuto(){auto=false;}
function fitDist(){
  var w=glCanvas.clientWidth||960,h=glCanvas.clientHeight||600,asp=w/h;
  var hfov=2*Math.atan(Math.tan(19*Math.PI/180)*asp);
  return Math.max(58,Math.min(150,40.5/Math.tan(hfov/2)));
}
function perspective(fovy,asp,near,far){
  var f=1/Math.tan(fovy/2),m=new Float32Array(16);
  m[0]=f/asp;m[5]=f;m[10]=(far+near)/(near-far);m[11]=-1;
  m[14]=2*far*near/(near-far);return m;}
function lookAt(eye,c,up){
  var z=norm(sub(eye,c)),x=norm(cross(up,z)),y=cross(z,x),m=new Float32Array(16);
  m[0]=x[0];m[4]=x[1];m[8]=x[2];m[1]=y[0];m[5]=y[1];m[9]=y[2];
  m[2]=z[0];m[6]=z[1];m[10]=z[2];
  m[12]=-dot(x,eye);m[13]=-dot(y,eye);m[14]=-dot(z,eye);m[15]=1;return m;}
function mul(a,b){var m=new Float32Array(16);
  for(var c=0;c<4;c++)for(var r=0;r<4;r++){var s=0;
    for(var k=0;k<4;k++)s+=a[k*4+r]*b[c*4+k];m[c*4+r]=s;}return m;}
function sub(a,b){return[a[0]-b[0],a[1]-b[1],a[2]-b[2]];}
function cross(a,b){return[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];}
function dot(a,b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
function norm(a){var l=Math.sqrt(dot(a,a))||1;return[a[0]/l,a[1]/l,a[2]/l];}
function eyePos(){return[target[0]+cur.dist*Math.sin(cur.phi)*Math.sin(cur.theta),
  target[1]+cur.dist*Math.cos(cur.phi),
  target[2]+cur.dist*Math.sin(cur.phi)*Math.cos(cur.theta)];}
var mvp=null;
/* 关键修复：章课件里本模块初始化时所在 .screen 是 display:none，
   clientWidth=0，旧版 resize 直接 return，画布停在默认 300x150，
   显示时被 CSS 拉满舞台——模型发糊、尺寸标注被放大近 3 倍且裁切，
   改字号/相机距离都无效。必须在舞台真正可见（尺寸非零）时重设画布，
   并在每帧自检 backing 尺寸与 CSS 尺寸是否一致。 */
var sized=false;
function resize(keepDist){
  var dpr=Math.min(window.devicePixelRatio||1,3);
  var w=glCanvas.clientWidth,h=glCanvas.clientHeight;
  if(!w||!h)return false;
  var bw=Math.round(w*dpr),bh=Math.round(h*dpr);
  if(glCanvas.width!==bw||glCanvas.height!==bh){
    glCanvas.width=bw;glCanvas.height=bh;
    dimCanvas.width=bw;dimCanvas.height=bh;
    gl.viewport(0,0,bw,bh);
  }
  if(!sized){sized=true;
    if(!interacted&&step!==4){dist=fitDist();cur.dist=dist;}}
  else if(!keepDist&&!interacted&&step!==4){dist=fitDist();cur.dist=dist;}
  return true;
}
window.addEventListener('resize',function(){resize(false);});
if(window.ResizeObserver){
  new ResizeObserver(function(){resize(true);})
    .observe(wrap.querySelector('.bz-stage'));
}

/* ---------- 尺寸标注叠加 ---------- */
var DIMS=[
 {a:[-18.51,2.2,5.4],b:[18.51,2.2,5.4],t:'净跨 37.02 m',dy:18},
 {a:[0,2.2,5.4],b:[0,9.43,5.4],t:'矢高 7.23 m',dx:44},
 {a:[-32.2,6.3,5.4],b:[32.2,6.3,5.4],t:'全长 64.40 m',dy:-14},
 {a:[32.2,8.4,-4.65],b:[32.2,8.4,4.65],t:'桥宽约 9 m',dy:-14}];
function project(p){
  var v=[p[0],p[1],p[2],1],o=[0,0,0,0];
  for(var r=0;r<4;r++){var s=0;for(var c=0;c<4;c++)s+=mvp[c*4+r]*v[c];o[r]=s;}
  if(o[3]<=0)return null;
  return[(o[0]/o[3]*0.5+0.5)*dimCanvas.width,(0.5-o[1]/o[3]*0.5)*dimCanvas.height];
}
function drawDims(){
  var ctx=dimCanvas.getContext('2d');ctx.clearRect(0,0,dimCanvas.width,dimCanvas.height);
  if(step!==4||!mvp)return;
  var dpr=Math.min(window.devicePixelRatio||1,3);
  ctx.strokeStyle='#B23A2E';ctx.fillStyle='#B23A2E';ctx.lineWidth=1.6*dpr;
  ctx.font='700 '+(13*dpr)+'px sans-serif';ctx.textAlign='center';
  DIMS.forEach(function(d){
    var a=project(d.a),b=project(d.b);if(!a||!b)return;
    ctx.beginPath();ctx.moveTo(a[0],a[1]);ctx.lineTo(b[0],b[1]);ctx.stroke();
    [a,b].forEach(function(p){ctx.beginPath();
      ctx.arc(p[0],p[1],3*dpr,0,7);ctx.fill();});
    var mx=(a[0]+b[0])/2+(d.dx||0)*dpr,my=(a[1]+b[1])/2+(d.dy||0)*dpr;
    var w=ctx.measureText(d.t).width+14*dpr;
    mx=Math.max(w/2+6*dpr,Math.min(dimCanvas.width-w/2-6*dpr,mx));
    my=Math.max(17*dpr,Math.min(dimCanvas.height-17*dpr,my));
    ctx.fillStyle='rgba(255,253,248,0.92)';
    ctx.beginPath();
    if(ctx.roundRect)ctx.roundRect(mx-w/2,my-12*dpr,w,24*dpr,12*dpr);
    else ctx.rect(mx-w/2,my-12*dpr,w,24*dpr);
    ctx.fill();
    ctx.strokeStyle='rgba(178,58,46,0.5)';ctx.stroke();
    ctx.fillStyle='#B23A2E';ctx.fillText(d.t,mx,my+4.8*dpr);
    ctx.strokeStyle='#B23A2E';
  });
}

/* ---------- 渲染循环 ---------- */
function draw(){
  requestAnimationFrame(draw);
  if(!ready||document.hidden)return;
  /* 舞台由隐藏变可见时 clientWidth 才非零；backing 不一致就当帧重设 */
  var dprNow=Math.min(window.devicePixelRatio||1,3);
  if(glCanvas.clientWidth&&
     Math.abs(glCanvas.width-glCanvas.clientWidth*dprNow)>2)resize(true);
  if(auto)theta+=0.0009;
  cur.theta+=(theta-cur.theta)*0.14;cur.phi+=(phi-cur.phi)*0.14;
  cur.dist+=(dist-cur.dist)*0.14;
  var eye=eyePos(),asp=glCanvas.width/Math.max(glCanvas.height,1);
  mvp=mul(perspective(38*Math.PI/180,asp,0.5,420),lookAt(eye,target,[0,1,0]));
  gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
  gl.uniformMatrix4fv(U.uMvp,false,mvp);
  gl.uniform3fv(U.uCam,eye);gl.uniform1i(U.uTex,0);
  var sel=step>=0?STEP_NODE[step]:null;
  var ordered=items.slice().sort(function(a,b){return(a.alpha?1:0)-(b.alpha?1:0);});
  ordered.forEach(function(it){
    var isSel=sel&&it.node===sel;
    var dim=0,boost=0;
    if(step===4)dim=it.node==='river_banks'?0.35:0.08;
    else if(sel){if(isSel)boost=0.85;else dim=it.node==='river_banks'?0.55:0.72;}
    gl.uniform1f(U.uDim,dim);gl.uniform1f(U.uBoost,boost);
    gl.uniform1f(U.uShine,it.shine);
    gl.uniform4fv(U.uBase,it.base);
    gl.uniform1f(U.uTexOn,it.tex?1:0);
    if(it.tex){gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,it.tex);}
    gl.depthMask(!it.alpha);
    function attr(loc,buf,size,type,normd){
      gl.bindBuffer(gl.ARRAY_BUFFER,buf);gl.enableVertexAttribArray(loc);
      gl.vertexAttribPointer(loc,size,type,!!normd,0,0);}
    attr(A.aPos,it.posBuf,3,gl.FLOAT);attr(A.aNor,it.norBuf,3,gl.FLOAT);
    attr(A.aUv,it.uvBuf,2,gl.FLOAT);attr(A.aCol,it.colBuf,4,gl.UNSIGNED_BYTE,true);
    gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,it.idxBuf);
    gl.drawElements(gl.TRIANGLES,it.count,it.idxType,0);
  });
  gl.depthMask(true);
  drawDims();
}

/* ---------- 交互：拖动 / 缩放 / 点选 ---------- */
var pointers={},downAt=0,downXY=null,moved=0,pinchD=0;
glCanvas.addEventListener('pointerdown',function(e){
  pointers[e.pointerId]=[e.clientX,e.clientY];
  glCanvas.setPointerCapture(e.pointerId);
  downAt=Date.now();downXY=[e.clientX,e.clientY];moved=0;stopAuto();interacted=true;
  var ids=Object.keys(pointers);
  if(ids.length===2){var p=pointers[ids[0]],q=pointers[ids[1]];
    pinchD=Math.hypot(p[0]-q[0],p[1]-q[1]);}
});
glCanvas.addEventListener('pointermove',function(e){
  if(!pointers[e.pointerId])return;
  var prev=pointers[e.pointerId];
  pointers[e.pointerId]=[e.clientX,e.clientY];
  var ids=Object.keys(pointers);
  if(ids.length===2){
    var p=pointers[ids[0]],q=pointers[ids[1]];
    var d=Math.hypot(p[0]-q[0],p[1]-q[1]);
    if(pinchD>0)dist=Math.max(26,Math.min(170,dist*pinchD/Math.max(d,1)));
    pinchD=d;moved+=10;return;
  }
  var dx=e.clientX-prev[0],dy=e.clientY-prev[1];
  moved+=Math.abs(dx)+Math.abs(dy);
  theta-=dx*0.0055;
  phi=Math.max(0.22,Math.min(1.52,phi-dy*0.0045));
});
function pointerUp(e){
  var was=pointers[e.pointerId];delete pointers[e.pointerId];
  if(was&&moved<6&&Date.now()-downAt<450)pick(e.clientX,e.clientY);
}
glCanvas.addEventListener('pointerup',pointerUp);
glCanvas.addEventListener('pointercancel',function(e){delete pointers[e.pointerId];});
glCanvas.addEventListener('wheel',function(e){
  e.preventDefault();stopAuto();interacted=true;
  dist=Math.max(26,Math.min(170,dist*(1+Math.sign(e.deltaY)*0.09)));
},{passive:false});

function pick(cx,cy){
  if(!ready)return;
  var r=glCanvas.getBoundingClientRect();
  var nx=((cx-r.left)/r.width)*2-1,ny=1-((cy-r.top)/r.height)*2;
  var eye=eyePos(),fwd=norm(sub(target,eye)),
      right=norm(cross(fwd,[0,1,0])),up=cross(right,fwd);
  var t=Math.tan(19*Math.PI/180),asp=r.width/r.height;
  var dir=norm([fwd[0]+right[0]*nx*t*asp+up[0]*ny*t,
                fwd[1]+right[1]*nx*t*asp+up[1]*ny*t,
                fwd[2]+right[2]*nx*t*asp+up[2]*ny*t]);
  var best=1e18,bestNode=null;
  items.forEach(function(it){
    if(it.node==='river_banks')return;
    var P=it.cpuPos,I=it.cpuIdx;
    for(var i=0;i<I.length;i+=3){
      var a=[P[I[i]*3],P[I[i]*3+1],P[I[i]*3+2]],
          b=[P[I[i+1]*3],P[I[i+1]*3+1],P[I[i+1]*3+2]],
          c=[P[I[i+2]*3],P[I[i+2]*3+1],P[I[i+2]*3+2]];
      var e1=sub(b,a),e2=sub(c,a),pv=cross(dir,e2),det=dot(e1,pv);
      if(Math.abs(det)<1e-10)continue;
      var inv=1/det,tv=sub(eye,a),u=dot(tv,pv)*inv;
      if(u<0||u>1)continue;
      var qv=cross(tv,e1),v=dot(dir,qv)*inv;
      if(v<0||u+v>1)continue;
      var tt=dot(e2,qv)*inv;
      if(tt>0&&tt<best){best=tt;bestNode=it.node;}
    }
  });
  if(bestNode){var i=STEP_NODE.indexOf(bestNode);if(i>=0)setStep(i);}
}

/* ---------- 加载 ---------- */
msg.innerHTML='<div>正在加载赵州桥 3D 模型…</div>';msg.classList.add('on');
setStep(-1);resize();draw();
fetch(wrap.getAttribute('data-glb'))
  .then(function(r){if(!r.ok)throw new Error('HTTP '+r.status);return r.arrayBuffer();})
  .then(function(buf){buildItems(parseGLB(buf));ready=true;
    msg.classList.remove('on');resize();})
  .catch(function(err){fail(err.message||'网络错误');});
})();
"""

def stage_html(glb_url="assets/models/zhaozhou.glb"):
    """返回赵州桥 3D 舞台 fragment（960x600-ish 响应式）。"""
    import html as _html
    url = _html.escape(glb_url, quote=True)
    return (
        '<style>' + _CSS + '</style>\n'
        '<div class="bz-wrap" data-glb="' + url + '">\n'
        '  <div class="bz-head"><b>赵州桥 · <i>真 3D</i></b>'
        '<span class="bz-hint">隋 · 李春 · 约 605 年 ｜ 拖动旋转 · 滚轮/双指缩放 · 点击部件查看</span></div>\n'
        '  <div class="bz-stage">'
        '<canvas class="bz-gl" aria-label="赵州桥三维模型，可拖动旋转"></canvas>'
        '<canvas class="bz-dim"></canvas>'
        '<div class="bz-msg" role="status"></div></div>\n'
        '  <div class="bz-bar" role="group" aria-label="赵州桥部件">'
        '<button type="button" data-bz-step="-1">全览</button>'
        '<button type="button" data-bz-step="0">主拱</button>'
        '<button type="button" data-bz-step="1">敞肩小拱</button>'
        '<button type="button" data-bz-step="2">桥台</button>'
        '<button type="button" data-bz-step="3">栏板望柱</button>'
        '<button type="button" data-bz-step="4">尺寸</button></div>\n'
        '  <p class="bz-cap"></p>\n'
        '  <p class="bz-note">还原边界：净跨 37.02m、矢高 7.23m、全长 64.40m、桥宽约 9m、'
        '4 个敞肩小拱、28 道拱券并列按史实尺寸建模；拱券厚度、小拱跨径、桥台轮廓与'
        '栏板望柱形制为近似示意，石纹为程序化丁顺砌纹理。</p>\n'
        '</div>\n'
        '<script>' + _JS + '</script>\n'
    )

if __name__ == "__main__":
    print(stage_html())
