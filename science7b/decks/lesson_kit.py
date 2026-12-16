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
/* ===== 虚拟实验台：统一器材台面 / 变量控制台 / 读数仪表盘 =====
   所有可点控件在 1920 画布尺度下 >=44px（按钮、滑杆轨道高、输入框）。 */
.vx{display:flex;flex-direction:column;gap:9px;flex:1;min-height:0;font-size:15px;color:#1E2E38;
  --vx-teal:#0B6472;--vx-teal2:#128294;--vx-amber:#B97213;--vx-line:#C9DCE4;
  --vx-panel:linear-gradient(180deg,#FFFFFF,#F2F8FA);}
.vx-head{display:flex;align-items:center;gap:10px;flex-wrap:wrap;}
.vx-title{font-size:17px;font-weight:800;letter-spacing:.02em;color:#17333F;
  display:flex;align-items:center;gap:8px;}
.vx-title::before{content:"";width:11px;height:11px;border-radius:3px;
  background:linear-gradient(135deg,var(--vx-teal2),var(--vx-teal));
  box-shadow:0 2px 5px rgba(11,100,114,.35);}
.vx-var{font-size:13px;font-weight:700;color:#7A4A0E;background:#FDF3E0;
  border:1px solid #EAD3A3;border-radius:999px;padding:5px 12px;}
.vx-var::before{content:"变量 · ";color:var(--vx-amber);}
.vx-steps{display:flex;gap:6px;margin-left:auto;flex-wrap:wrap;}
.vx-step{display:flex;align-items:center;gap:6px;font-size:13px;color:#7A939F;
  background:#EDF4F6;border:1px solid #DCE8EE;border-radius:999px;padding:5px 12px 5px 6px;
  transition:background .2s ease,color .2s ease,border-color .2s ease;}
.vx-step i{width:20px;height:20px;border-radius:50%;background:#C9DCE4;color:#fff;
  font-style:normal;font-size:12px;font-weight:800;display:flex;align-items:center;justify-content:center;}
.vx-step.on{background:#E3F2F5;border-color:var(--vx-teal2);color:var(--vx-teal);font-weight:700;}
.vx-step.on i{background:var(--vx-teal2);box-shadow:0 2px 6px rgba(18,130,148,.4);}
.vx-step.done{color:#2C8355;border-color:#BFE0CC;background:#EDF7F0;}
.vx-step.done i{background:#2C8355;}
.vx-ctl{display:flex;flex-wrap:wrap;gap:8px;align-items:stretch;position:relative;
  background:var(--vx-panel);border:1px solid var(--vx-line);border-radius:14px;
  padding:10px 12px;box-shadow:inset 0 1px 0 #fff,0 2px 8px rgba(30,46,56,.05);}
.vx-ctl .grp{display:flex;align-items:center;gap:8px;background:#F7FBFC;
  border:1px solid #E1EDF1;border-radius:12px;padding:4px 10px 4px 12px;min-height:52px;}
.vx-ctl>label{display:flex;align-items:center;font-size:14px;font-weight:700;color:#33586B;padding:0 2px;}
.vx-ctl label{font-size:14px;color:#4B6472;white-space:nowrap;}
.vx-ctl label b{color:var(--vx-teal);font-variant-numeric:tabular-nums;background:#E3F2F5;
  border:1px solid #CBE6EC;border-radius:8px;padding:2px 8px;font-size:15px;}
.vx-ctl [data-seg]{background:#E4EFF3;border:1px solid #CFE2EA;border-radius:14px;padding:4px;gap:4px;}
.vx button{border:1px solid #B9D2DC;background:linear-gradient(180deg,#FFFFFF,#EFF7F9);
  color:#2C4E5E;border-radius:12px;min-height:44px;min-width:44px;padding:8px 16px;
  font-size:14.5px;cursor:pointer;font-family:inherit;
  box-shadow:0 1px 3px rgba(30,46,56,.10),inset 0 1px 0 #fff;
  transition:transform .13s ease,box-shadow .18s ease,background .18s ease,color .18s ease,border-color .18s ease;}
.vx-ctl>[type=button]{align-self:center;}
.vx button:hover{border-color:var(--vx-teal2);color:var(--vx-teal);
  box-shadow:0 4px 12px rgba(11,100,114,.18);transform:translateY(-1px);}
.vx button:active{transform:translateY(0) scale(.965);}
.vx button:focus-visible,.vx input:focus-visible{outline:3px solid rgba(18,130,148,.5);outline-offset:2px;}
.vx button.on{background:linear-gradient(180deg,#1490A4,var(--vx-teal));border-color:var(--vx-teal);
  color:#fff;font-weight:700;box-shadow:0 4px 12px rgba(11,100,114,.35),inset 0 1px 0 rgba(255,255,255,.4);}
.vx button.go{background:linear-gradient(180deg,#E0962A,#B97213);border-color:#9A5F0E;color:#fff;
  font-weight:800;font-size:15px;padding:8px 20px;
  box-shadow:0 4px 14px rgba(185,114,19,.38),inset 0 1px 0 rgba(255,255,255,.4);}
.vx button.go::before{content:"▶ ";}
.vx button.go:hover{color:#fff;}
.vx button.reset{background:#fff;border-style:dashed;color:#5A7482;font-weight:600;}
.vx button.reset::before{content:"↺ ";}
.vx button.vx-pause{min-width:78px;}
.vx button.vx-pause[aria-pressed="true"]{background:linear-gradient(180deg,#1490A4,var(--vx-teal));
  color:#fff;border-color:var(--vx-teal);}
.vx button:disabled{opacity:.42;cursor:default;transform:none;box-shadow:none;}
.vx input[type=range]{-webkit-appearance:none;appearance:none;accent-color:var(--vx-teal);
  width:172px;height:44px;background:transparent;cursor:pointer;touch-action:pan-y;}
.vx input[type=range]::-webkit-slider-runnable-track{height:10px;border-radius:99px;
  background:linear-gradient(90deg,var(--vx-teal2) var(--vx-fill,50%),#D5E5EC var(--vx-fill,50%));
  box-shadow:inset 0 1px 3px rgba(30,46,56,.22);}
.vx input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;width:30px;height:30px;margin-top:-10px;
  border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff,#D9EEF2 55%,#8FC3D0);
  border:2.5px solid var(--vx-teal);box-shadow:0 3px 8px rgba(11,100,114,.4);transition:transform .13s ease;}
.vx input[type=range]:active::-webkit-slider-thumb{transform:scale(1.16);}
.vx input[type=range]::-moz-range-track{height:10px;border-radius:99px;background:#D5E5EC;}
.vx input[type=range]::-moz-range-progress{height:10px;border-radius:99px;background:var(--vx-teal2);}
.vx input[type=range]::-moz-range-thumb{width:26px;height:26px;border-radius:50%;
  background:radial-gradient(circle at 35% 30%,#fff,#D9EEF2 55%,#8FC3D0);
  border:2.5px solid var(--vx-teal);box-shadow:0 3px 8px rgba(11,100,114,.4);}
.vx input[type=text]{border:1.5px solid #B9D2DC;border-radius:11px;padding:8px 12px;min-height:44px;
  font-size:16px;width:118px;font-family:inherit;color:#1E2E38;background:#fff;
  box-shadow:inset 0 1px 3px rgba(30,46,56,.10);}
.vx input[type=text]:focus{border-color:var(--vx-teal2);box-shadow:0 0 0 3px rgba(18,130,148,.2);}
.vx-stage{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;position:relative;
  background:
    radial-gradient(120% 90% at 50% 0%,#FFFFFF 0%,#F4FAFB 55%,#E7F1F4 100%);
  border:1.5px solid var(--vx-line);border-radius:16px;overflow:hidden;
  box-shadow:inset 0 1px 0 #fff,inset 0 -26px 44px rgba(11,100,114,.07),
    inset 0 0 0 6px rgba(255,255,255,.35),0 4px 16px rgba(30,46,56,.08);}
.vx-stage::after{content:"";position:absolute;inset:0;pointer-events:none;border-radius:16px;
  background:linear-gradient(180deg,rgba(255,255,255,.20),transparent 22%);}
.vx-stage svg{width:100%;height:100%;max-height:430px;display:block;}
.vx-stage svg text{text-rendering:optimizeLegibility;}
.vx-read{display:flex;flex-wrap:wrap;gap:8px;align-items:stretch;}
.vx-read>span:not(.concl){flex:1 1 150px;display:flex;flex-direction:column;justify-content:center;gap:1px;
  background:var(--vx-panel);border:1px solid var(--vx-line);border-radius:12px;
  padding:7px 14px;font-size:13.5px;color:#5A7482;line-height:1.45;
  box-shadow:inset 0 1px 0 #fff,0 1px 4px rgba(30,46,56,.05);}
.vx-read b{color:var(--vx-teal);font-size:16.5px;font-variant-numeric:tabular-nums;display:inline-block;}
.vx-read .concl{flex-basis:100%;display:block;background:linear-gradient(180deg,#FFFDF6,#FDF6E7);
  border:1px solid #EAD3A3;border-left:5px solid var(--vx-amber);border-radius:12px;
  padding:10px 16px;font-size:15px;line-height:1.6;color:#5A4630;}
.vx-read .concl b{color:var(--vx-amber);font-size:15px;}
@keyframes vx-pop{0%{transform:scale(1);}40%{transform:scale(1.13);}100%{transform:scale(1);}}
.vx-read b.vx-pop{animation:vx-pop .34s ease;}
.vx-page .vx-cards{flex-direction:row;}
.vx-page .vx-cards>*{flex:1 1 0;margin-top:0;}
.vx-page .card{padding:12px 16px;}
.vx-page .card h3{font-size:17px;margin-bottom:4px;}
.vx-page .card p{font-size:14px;line-height:1.58;}
.vx-page .tip{font-size:13.5px;line-height:1.55;padding:11px 14px;}
.vx-page .steps li{padding:13px 16px;}
.vx-page .steps em{font-size:14px;line-height:1.6;}
@media (prefers-reduced-motion:reduce){
  .vx button,.vx input,.vx-step{transition:none !important;}
  .vx button:hover,.vx button:active{transform:none;}
  .vx-read b.vx-pop{animation:none;}
}
</style>
"""


def _vx_defs(uid):
    """每实验一份带 uid 前缀的渐变/纹理/柔影定义，注入其 SVG 根节点，
    供底图场景（玻璃、水体、土壤、金属、叶片……）以 url(#<uid>-名) 引用，
    同页多实验不串色。"""
    u = uid
    grads = [
        ('sky', 'linearGradient', 'x1="0" y1="0" x2="0" y2="1"',
         [(0, '#FDFEFE'), (0.55, '#F2F8FA'), (1, '#E6F1F4')]),
        ('warmbg', 'linearGradient', 'x1="0" y1="0" x2="0" y2="1"',
         [(0, '#FFFDF7'), (0.6, '#FDF6EC'), (1, '#F7EBD8')]),
        ('glass', 'linearGradient', 'x1="0" y1="0" x2="1" y2="0"',
         [(0, '#FFFFFF', 0.92), (0.18, '#EAF4FA', 0.55), (0.5, '#DCEEF7', 0.28),
          (0.82, '#EFF8FC', 0.6), (1, '#FFFFFF', 0.9)]),
        ('water', 'linearGradient', 'x1="0" y1="0" x2="0" y2="1"',
         [(0, '#BFE3F2', 0.92), (0.35, '#7FB8D8', 0.88), (1, '#4E8FB5', 0.92)]),
        ('waterdeep', 'linearGradient', 'x1="0" y1="0" x2="0" y2="1"',
         [(0, '#9CCFE8'), (1, '#35779E')]),
        ('leaf', 'linearGradient', 'x1="0" y1="0" x2="1" y2="1"',
         [(0, '#A8C686'), (0.55, '#7FA45A'), (1, '#55763A')]),
        ('leafdark', 'linearGradient', 'x1="0" y1="0" x2="1" y2="1"',
         [(0, '#7FA45A'), (1, '#44632E')]),
        ('petal', 'radialGradient', 'cx="0.5" cy="0.85" r="0.95"',
         [(0, '#FDE9EF'), (0.55, '#F7C3D2'), (1, '#E98AA6')]),
        ('petal2', 'radialGradient', 'cx="0.5" cy="0.9" r="0.95"',
         [(0, '#FFF3F6'), (0.6, '#F9D3DE'), (1, '#F0A3B9')]),
        ('fruit', 'radialGradient', 'cx="0.36" cy="0.3" r="0.9"',
         [(0, '#FFD9CE'), (0.45, '#F6A48F'), (1, '#D96A5A')]),
        ('bee', 'radialGradient', 'cx="0.38" cy="0.32" r="0.9"',
         [(0, '#FFE58A'), (0.6, '#F5B921'), (1, '#D99A0E')]),
        ('agar', 'radialGradient', 'cx="0.42" cy="0.38" r="0.85"',
         [(0, '#FBF3DE'), (0.7, '#F4EAD2'), (1, '#E4D3AC')]),
        ('soil', 'linearGradient', 'x1="0" y1="0" x2="0" y2="1"',
         [(0, '#A98A68'), (0.5, '#8A6B52'), (1, '#6E5138')]),
        ('sand', 'linearGradient', 'x1="0" y1="0" x2="0" y2="1"',
         [(0, '#EAD9AE'), (1, '#C9AE72')]),
        ('clay', 'linearGradient', 'x1="0" y1="0" x2="0" y2="1"',
         [(0, '#9A7A5E'), (1, '#75573F')]),
        ('metal', 'linearGradient', 'x1="0" y1="0" x2="0" y2="1"',
         [(0, '#EDF1F4'), (0.45, '#C9D2D9'), (0.55, '#A9B6BF'), (1, '#7E8A92')]),
        ('darkmetal', 'linearGradient', 'x1="0" y1="0" x2="0" y2="1"',
         [(0, '#5A646E'), (0.5, '#3A4046'), (1, '#23272B')]),
        ('brass', 'linearGradient', 'x1="0" y1="0" x2="0" y2="1"',
         [(0, '#F0D58A'), (0.5, '#C9A24A'), (1, '#9A7A2E')]),
        ('wood', 'linearGradient', 'x1="0" y1="0" x2="0" y2="1"',
         [(0, '#B98A5E'), (0.5, '#9A6B42'), (1, '#7A5230')]),
        ('terra', 'linearGradient', 'x1="0" y1="0" x2="0" y2="1"',
         [(0, '#D98A68'), (0.55, '#C46A4A'), (1, '#9A4E33')]),
        ('flame', 'radialGradient', 'cx="0.5" cy="0.82" r="0.85"',
         [(0, '#FFF3C4'), (0.4, '#F5B921'), (0.75, '#E8762C'), (1, '#C24E1E')]),
        ('ice', 'linearGradient', 'x1="0" y1="0" x2="1" y2="1"',
         [(0, '#FFFFFF', 0.96), (0.55, '#EAF6FC', 0.9), (1, '#BFE0F0', 0.94)]),
        ('plate', 'linearGradient', 'x1="0" y1="0" x2="0" y2="1"',
         [(0, '#5FC3D8'), (0.5, '#2A9DB8'), (1, '#1E7A90')]),
        ('hill', 'linearGradient', 'x1="0" y1="0" x2="0" y2="1"',
         [(0, '#E8D9AE'), (0.55, '#D9BE8C'), (1, '#B08A62')]),
        ('grasshill', 'linearGradient', 'x1="0" y1="0" x2="0" y2="1"',
         [(0, '#A8C686'), (0.6, '#7A9A5E'), (1, '#55763A')]),
        ('sphereH', 'radialGradient', 'cx="0.35" cy="0.3" r="0.9"',
         [(0, '#FFFFFF'), (0.6, '#EDF3F6'), (1, '#B9CBD4')]),
        ('sphereO', 'radialGradient', 'cx="0.35" cy="0.3" r="0.9"',
         [(0, '#FFB4A2'), (0.55, '#E06A5A'), (1, '#B23A2C')]),
        ('sphereC', 'radialGradient', 'cx="0.35" cy="0.3" r="0.9"',
         [(0, '#9AA6B1'), (0.55, '#4A5560'), (1, '#232A31')]),
        ('proton', 'radialGradient', 'cx="0.35" cy="0.3" r="0.9"',
         [(0, '#FFC9B4'), (0.6, '#E08A72'), (1, '#B23A2C')]),
        ('neutron', 'radialGradient', 'cx="0.35" cy="0.3" r="0.9"',
         [(0, '#FFFFFF'), (0.6, '#C9D2D9'), (1, '#8A97A1')]),
        ('electron', 'radialGradient', 'cx="0.35" cy="0.3" r="0.9"',
         [(0, '#A9D2F2'), (0.6, '#2A6BA8'), (1, '#1C4A76')]),
        ('bench', 'linearGradient', 'x1="0" y1="0" x2="0" y2="1"',
         [(0, '#C8A87E'), (0.12, '#B98A5E'), (1, '#8A6238')]),
        ('steel', 'linearGradient', 'x1="0" y1="0" x2="1" y2="0"',
         [(0, '#F2F5F7'), (0.35, '#C9D2D9'), (0.55, '#8A97A1'), (0.8, '#D5DDE2'), (1, '#7E8A92')]),
        ('plastic', 'linearGradient', 'x1="0" y1="0" x2="0" y2="1"',
         [(0, '#FFFFFF'), (0.5, '#EAF1F4'), (1, '#C9D8DF')]),
        ('screen', 'linearGradient', 'x1="0" y1="0" x2="0" y2="1"',
         [(0, '#2E4250'), (1, '#16242E')]),
        ('copper', 'linearGradient', 'x1="0" y1="0" x2="0" y2="1"',
         [(0, '#F0B48A'), (0.5, '#C97A4A'), (1, '#96502A')]),
        ('rubber', 'linearGradient', 'x1="0" y1="0" x2="0" y2="1"',
         [(0, '#4A525A'), (1, '#22272C')]),
    ]
    out = ['<defs>']
    for name, tag, attrs, stops in grads:
        out.append(f'<{tag} id="{u}-{name}" {attrs}>')
        for st in stops:
            op = f' stop-opacity="{st[2]}"' if len(st) > 2 else ''
            out.append(f'<stop offset="{st[0]}" stop-color="{st[1]}"{op}/>')
        out.append(f'</{tag}>')
    out.append(
        f'<filter id="{u}-soft" x="-30%" y="-30%" width="160%" height="160%">'
        '<feDropShadow dx="0" dy="4" stdDeviation="5" flood-color="#22323B" flood-opacity="0.20"/></filter>'
        f'<filter id="{u}-soft2" x="-30%" y="-30%" width="160%" height="160%">'
        '<feDropShadow dx="0" dy="2" stdDeviation="2.4" flood-color="#22323B" flood-opacity="0.22"/></filter>'
        f'<pattern id="{u}-speck" width="17" height="17" patternUnits="userSpaceOnUse">'
        '<circle cx="3" cy="5" r="1.6" fill="#5A4630" opacity="0.20"/>'
        '<circle cx="11" cy="12" r="1.2" fill="#FFFFFF" opacity="0.24"/>'
        '<circle cx="14" cy="3" r="1" fill="#5A4630" opacity="0.14"/></pattern>'
        f'<pattern id="{u}-grid" width="26" height="26" patternUnits="userSpaceOnUse">'
        '<path d="M26 0H0V26" fill="none" stroke="#FFFFFF" stroke-width="1" opacity="0.35"/></pattern>'
        f'<pattern id="{u}-dots" width="22" height="22" patternUnits="userSpaceOnUse">'
        '<circle cx="4" cy="4" r="1.7" fill="#0E6E7E" opacity="0.16"/></pattern>'
        f'<pattern id="{u}-hatch" width="9" height="9" patternUnits="userSpaceOnUse" '
        'patternTransform="rotate(45)">'
        '<rect width="9" height="9" fill="none"/>'
        '<line x1="0" y1="0" x2="0" y2="9" stroke="#5A4630" stroke-width="2.2" opacity="0.20"/></pattern>'
        '</defs>')
    return ''.join(out)



# 每实验的台面题签：标题 / 唯一变量（或自变量）/ 三步引导。只做展示，
# 不参与任何科学判定；步骤高亮由 _vx 的通用脚本按操作进程推进。
_VX_META = {
    'pollen': ('传粉与结果', '传粉方式', ('选传粉方式', '开始传粉，追踪花粉', '读结果下结论')),
    'microbe': ('微生物培养观察', '接种来源', ('选接种来源', '调温度与天数培养', '对比两皿菌落')),
    'diffusion': ('扩散与温度', '水温', ('设热水温度', '同时滴入墨水', '比较变红快慢')),
    'molecule': ('搭分子模型', '原子种类与个数', ('选目标分子', '放入原子并拖动相连', '检查构成与键角')),
    'atom': ('原子结构推断', '质子 / 中子 / 电子数', ('调三种微粒数', '观察核与电子层', '推断元素与电性')),
    'density': ('测固体密度', '待测物体', ('加砝码调天平平衡', '排水测体积', '用 ρ=m/V 计算')),
    'icemelt': ('冰的熔化', '加热火力', ('选火力', '加热并记录温度', '看熔化平台')),
    'contour': ('等高线地形图', '等高距 / 东峰高度', ('调等高距与峰高', '逐层水平切开', '读线密与坡度')),
    'permeability': ('土壤渗水性', '土壤质地', ('定相同水量', '同时倒水计时', '比较渗出量')),
    'moisture': ('浇水量与植物生长', '每次浇水量', ('定浇水量', '观察一周', '看水—气平衡')),
    'erosion': ('雨水冲刷与植被', '雨强 / 坡度（对照：有无草皮）', ('定雨强与坡度', '下雨 30 秒', '比较泥沙量')),
    'nameplate': ('3D 打印姓名牌', '层高 / 填充率', ('设层高与填充率', '切片并打印', '权衡质量·时间·用料')),
}

# 有连续播放过程的实验：自动补「暂停/继续」按钮（其余为拖动即时反馈，不需要）
_VX_TIMED = {'pollen', 'diffusion', 'icemelt', 'contour', 'permeability',
             'moisture', 'erosion', 'nameplate'}


def _vx(uid, controls, svg, readout, script):
    if svg.startswith('<svg'):
        svg = svg.replace('>', '>' + _vx_defs(uid), 1)
    if uid in _VX_TIMED:
        controls += ('<button type="button" class="vx-pause" aria-pressed="false" '
                     'title="暂停/继续动画">暂停</button>')
    helpers = (
        'var VXUID="' + uid + '";'
        'var VXRM=!!(window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches);'
        'function paint(n){return "url(#"+VXUID+"-"+n+")";}'
        'function clamp(v,a,b){return Math.max(a,Math.min(b,v));}'
        'function lerp(a,b,p){return a+(b-a)*p;}'
        'function easeOut(p){return 1-Math.pow(1-p,3);}'
        'function easeInOut(p){return p<0.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2;}'
        'function easeBack(p){var c=1.70158;return 1+(c+1)*Math.pow(p-1,3)+c*Math.pow(p-1,2);}'
        'function smooth(p){return p*p*(3-2*p);}'
        # 暂停（按钮）或滚出视口时冻结时钟，恢复时不跳帧
        'var vxPaused=false,vxVisible=true;'
        'function vxHeld(){return vxPaused||!vxVisible;}'
        'function vxRate(base){return VXRM?base*7:base;}'  # 减动效：大幅缩短过程、直达结论态
        'if(window.IntersectionObserver){new IntersectionObserver(function(es){'
        'vxVisible=es[0].isIntersecting;},{threshold:0.02}).observe(root);}'
        'var vxPauseBtn=$(".vx-pause");'
        'function vxSetPaused(v){vxPaused=v;if(vxPauseBtn){'
        'vxPauseBtn.textContent=v?"继续":"暂停";'
        'vxPauseBtn.setAttribute("aria-pressed",v?"true":"false");}}'
        'if(vxPauseBtn)vxPauseBtn.onclick=function(){vxSetPaused(!vxPaused);};'
        'root.addEventListener("click",function(e){'
        'if(e.target.closest&&e.target.closest(".go,.slice,.reset"))vxSetPaused(false);},true);'
        # anim：默认 easeInOut 缓动；暂停/离屏冻结；减动效直接落到终态；返回可取消句柄
        'function anim(dur,fn,done,ease){var t0=null,last=null,elapsed=0,dead=false;'
        'ease=ease||easeInOut;if(VXRM)dur=Math.min(dur,50);'
        'function fr(ts){if(dead)return;'
        'if(last===null)last=ts;var dt=Math.min(64,ts-last);last=ts;'
        'if(!vxHeld())elapsed+=dt;'
        'var p=dur<=0?1:Math.min(1,elapsed/dur);fn(ease(p),p);'
        'if(p<1)requestAnimationFrame(fr);else if(done)done();}'
        'requestAnimationFrame(fr);'
        'return{cancel:function(){dead=true;}};}'
        # 数值补间（滑杆目标值平滑追随，避免跳变）
        'function tweenVal(from,to,dur,fn,done){return anim(dur,function(p){'
        'fn(lerp(from,to,p));},done,easeOut);}'
        # rAF 合并：拖动滑杆时每帧至多重绘一次，避免布局抖动
        'function rafThrottle(fn){var queued=false,args=null;'
        'return function(){args=arguments;if(queued)return;queued=true;'
        'requestAnimationFrame(function(){queued=false;fn.apply(null,args);});};}'
        # 滑杆填充比例 + 分段按钮 aria-pressed 同步（值/标签同步的视觉反馈）
        'function vxPaintSlider(el){var mn=+el.min||0,mx=+el.max||100;'
        'var pc=mx>mn?((+el.value-mn)/(mx-mn)*100):0;'
        'el.style.setProperty("--vx-fill",pc.toFixed(1)+"%");}'
        '$$("input[type=range]").forEach(function(el){vxPaintSlider(el);'
        'el.addEventListener("input",function(){vxPaintSlider(el);});});'
        'function vxSyncSeg(){$$("[data-seg] button").forEach(function(b){'
        'b.setAttribute("aria-pressed",b.classList.contains("on")?"true":"false");});}'
        'vxSyncSeg();root.addEventListener("click",function(){setTimeout(vxSyncSeg,0);});'
        # 读数变化时轻微弹跳提示（减动效时关闭）
        'if(!VXRM&&window.MutationObserver){var vxPopT={};'
        'new MutationObserver(function(ms){ms.forEach(function(m){'
        'var el=m.target.nodeType===3?m.target.parentElement:m.target;'
        'if(!el||el.tagName!=="B"||el.closest(".concl"))return;'
        'var k=el.className;clearTimeout(vxPopT[k]);'
        'el.classList.remove("vx-pop");void el.offsetWidth;el.classList.add("vx-pop");'
        'vxPopT[k]=setTimeout(function(){el.classList.remove("vx-pop");},380);});'
        '}).observe($(".vx-read"),{subtree:true,characterData:true,childList:true});}'
        # 步骤引导：调变量(1) -> 运行/操作(2) -> 出现结论(3)；重置回到 1
        'function vxStep(n){$$(".vx-step").forEach(function(s,i){'
        's.classList.toggle("on",i===n-1);s.classList.toggle("done",i<n-1);});}'
        'root.addEventListener("click",function(e){'
        'var b=e.target.closest?e.target.closest("button"):null;if(!b)return;'
        'if(b.classList.contains("reset"))vxStep(1);'
        'else if(b.classList.contains("go")||b.classList.contains("slice"))vxStep(2);});'
        'root.addEventListener("input",function(e){'
        'if(e.target.type==="range"&&!e.target.classList.contains("scrub"))vxStep(1);});'
        'if(window.MutationObserver){new MutationObserver(function(){'
        'var c=$(".concl");if(c&&/结论|搭对了/.test(c.textContent))vxStep(3);'
        '}).observe($(".vx-read"),{subtree:true,characterData:true,childList:true});}'
    )
    title, var, steps = _VX_META.get(uid, (uid, '', ('调变量', '运行观察', '读数结论')))
    step_html = ''.join(
        f'<span class="vx-step{" on" if i == 0 else ""}" data-step="{i + 1}">'
        f'<i>{i + 1}</i>{s}</span>' for i, s in enumerate(steps))
    head = (f'<div class="vx-head"><span class="vx-title">{title}</span>'
            f'<span class="vx-var">{var}</span>'
            f'<span class="vx-steps" aria-label="实验步骤">{step_html}</span></div>')
    return (VX_CSS + f'<div class="vx" id="vx-{uid}">' + head
            + f'<div class="vx-ctl" role="group" aria-label="变量控制">{controls}</div>'
            f'<div class="vx-stage">{svg}</div>'
            f'<div class="vx-read">{readout}</div>'
            f'<script>(function(){{var root=document.getElementById("vx-{uid}");'
            'var $=function(s){return root.querySelector(s);};'
            'var $$=function(s){return [].slice.call(root.querySelectorAll(s));};'
            'root.addEventListener("keydown",function(e){'
            'if(/INPUT|TEXTAREA/.test(e.target.tagName))e.stopPropagation();});'
            + helpers + script + '})();</script></div>')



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
<rect x="0" y="0" width="960" height="400" fill="url(#pollen-warmbg)"/>
<circle cx="858" cy="58" r="30" fill="#FBE3A1" opacity=".85"/><circle cx="858" cy="58" r="44" fill="#FBE3A1" opacity=".28"/>
<path d="M0 300 Q150 240 320 286 T700 272 T960 292 V400 H0Z" fill="#C9DDB2" opacity=".45"/>
<path d="M0 330 Q220 288 460 320 T960 316 V400 H0Z" fill="#B9D29A" opacity=".4"/>
<g stroke="#7FA45A" stroke-width="2.6" fill="none" stroke-linecap="round" opacity=".8">
<path d="M120 392 q-4-26-14-38 M138 392 q2-28 12-42 M820 392 q-4-24-13-36 M840 392 q3-26 13-40 M238 394 q-3-20-11-30 M716 394 q3-20 11-31"/></g>
<g fill="#F7C3D2" opacity=".85"><circle cx="180" cy="366" r="5"/><circle cx="196" cy="374" r="4"/><circle cx="770" cy="368" r="5"/><circle cx="752" cy="376" r="4"/></g>
<path d="M0 356 Q180 318 380 348 T960 340 V400 H0Z" fill="#DCE8C8" opacity=".8"/>
<path d="M0 374 Q260 344 520 368 T960 364 V400 H0Z" fill="#B9D29A" opacity=".75"/>
<ellipse cx="480" cy="388" rx="150" ry="10" fill="#55763A" opacity=".18"/>
<path d="M480 392 C470 330 474 300 480 262" stroke="url(#pollen-leafdark)" stroke-width="10" fill="none" stroke-linecap="round"/>
<path d="M476 340 q-70-6-96-52 q62-8 96 30z" fill="url(#pollen-leaf)" filter="url(#pollen-soft2)"/><path d="M474 336 Q428 322 388 292" stroke="#55763A" stroke-width="2.4" fill="none" opacity=".65"/>
<path d="M484 356 q66-16 84-62 q-58 2-84 40z" fill="url(#pollen-leafdark)" filter="url(#pollen-soft2)"/><path d="M486 352 Q526 336 560 300" stroke="#3E5C2A" stroke-width="2.4" fill="none" opacity=".6"/>
<g class="petals" fill="url(#pollen-petal)" stroke="#DE6E8E" stroke-width="2" filter="url(#pollen-soft)">
<path d="M480 268 C400 250 348 190 352 118 C420 128 468 182 480 240z"/>
<path d="M480 268 C560 250 612 190 608 118 C540 128 492 182 480 240z"/>
<path d="M480 262 C438 196 440 120 480 66 C520 120 522 196 480 262z" fill="url(#pollen-petal2)"/>
<path d="M480 250 C476 190 476 130 480 84 M452 238 C420 200 398 162 388 130 M508 238 C540 200 562 162 572 130" stroke="#DE6E8E" stroke-width="1.8" fill="none" opacity=".45"/>
</g>
<g class="stamens" stroke="#E06A26" stroke-width="3.4" fill="url(#pollen-bee)">
<path d="M480 262 C440 220 414 186 404 150" fill="none"/><ellipse cx="402" cy="142" rx="13" ry="19"/>
<path d="M480 262 C520 220 546 186 556 150" fill="none"/><ellipse cx="558" cy="142" rx="13" ry="19"/>
<path d="M480 262 C462 214 452 182 450 146" fill="none"/><ellipse cx="449" cy="138" rx="12" ry="18"/>
<path d="M480 262 C498 214 508 182 510 146" fill="none"/><ellipse cx="511" cy="138" rx="12" ry="18"/>
</g>
<path class="style" d="M480 268 C480 220 480 176 480 132" stroke="#7FA45A" stroke-width="7" fill="none" stroke-linecap="round"/>
<ellipse cx="480" cy="122" rx="17" ry="12" fill="url(#pollen-leaf)" stroke="#5C7A3C" stroke-width="2"/>
<g fill="#EAF3D8" stroke="#7FA45A" stroke-width="1"><circle cx="468" cy="118" r="3"/><circle cx="476" cy="113" r="3"/><circle cx="485" cy="112" r="3"/><circle cx="492" cy="118" r="3"/><circle cx="472" cy="124" r="2.6"/><circle cx="488" cy="125" r="2.6"/></g>
<g fill="#E8A812"><circle cx="398" cy="134" r="2.6"/><circle cx="406" cy="148" r="2.4"/><circle cx="445" cy="130" r="2.6"/><circle cx="507" cy="130" r="2.6"/><circle cx="554" cy="134" r="2.6"/><circle cx="562" cy="148" r="2.4"/><circle cx="449" cy="146" r="2.2"/><circle cx="511" cy="146" r="2.2"/></g>
<path class="tube" d="M480 124 C480 180 480 224 480 256" stroke="#B97213" stroke-width="3.6" fill="none"
  stroke-linecap="round" stroke-dasharray="140" stroke-dashoffset="140"/>
<circle class="tube-tip" cx="480" cy="124" r="6" fill="#F5B921" stroke="#B97213" stroke-width="2" opacity="0"/>
<g class="ovary">
<path d="M480 300 C446 300 436 272 444 252 C452 234 468 228 480 228 C492 228 508 234 516 252 C524 272 514 300 480 300z"
  fill="url(#pollen-leaf)" fill-opacity=".55" stroke="#5C7A3C" stroke-width="2.4"/>
<path d="M480 292 C456 292 448 270 454 254 C459 240 469 236 480 236 C491 236 501 240 506 254 C512 270 504 292 480 292z"
  fill="none" stroke="#5C7A3C" stroke-width="1.4" stroke-dasharray="4 3" opacity=".65"/>
<path d="M480 236 L480 292" stroke="#5C7A3C" stroke-width="1.2" opacity=".4"/>
<ellipse class="ovule" cx="480" cy="262" rx="11" ry="15" fill="url(#pollen-agar)" stroke="#B97213" stroke-width="2"/><ellipse cx="476" cy="256" rx="4" ry="6" fill="#fff" opacity=".7"/>
</g>
<g class="fruit" opacity="0">
<circle cx="480" cy="252" r="52" fill="url(#pollen-fruit)" stroke="#D96A6A" stroke-width="2.6" filter="url(#pollen-soft)"/><circle cx="452" cy="272" r="2.4" fill="#B23A2C" opacity=".35"/><circle cx="500" cy="282" r="2.4" fill="#B23A2C" opacity=".35"/><circle cx="512" cy="244" r="2.4" fill="#B23A2C" opacity=".3"/>
<path d="M480 202 q4-18 22-24 q2 18-14 26z" fill="url(#pollen-leafdark)"/>
<ellipse cx="462" cy="232" rx="14" ry="9" fill="#fff" opacity=".5" transform="rotate(-28 462 232)"/>
</g>
<g class="bag" opacity="0">
<path d="M480 40 C392 40 330 120 330 208 C330 292 396 340 480 340 C564 340 630 292 630 208 C630 120 568 40 480 40z"
  fill="url(#pollen-glass)" stroke="#B9AC8C" stroke-width="2.4" stroke-dasharray="8 6"/><path d="M392 96 Q356 150 360 224" stroke="#fff" stroke-width="10" fill="none" opacity=".4" stroke-linecap="round"/>
<text x="480" y="76" text-anchor="middle" font-size="17" font-weight="700" fill="#8A7B52">纸袋隔离：花粉进不来</text>
</g>
<g class="bee-g" opacity="0">
<ellipse cx="0" cy="0" rx="26" ry="19" fill="url(#pollen-bee)" stroke="#8A6D1B" stroke-width="2" filter="url(#pollen-soft2)"/>
<path d="M-8-17 v34 M6-18 v36" stroke="#3A3428" stroke-width="7"/>
<ellipse class="wing" cx="-4" cy="-24" rx="17" ry="9" fill="#DCEFF7" opacity=".85" transform="rotate(-24 -4 -24)"/><path d="M-14 16 l-6 10 M2 18 l-2 11 M16 12 l4 10" stroke="#3A3428" stroke-width="2.6" stroke-linecap="round" fill="none"/><circle cx="-16" cy="12" r="2.6" fill="#E8A812"/><circle cx="0" cy="16" r="2.6" fill="#E8A812"/>
<circle cx="24" cy="-4" r="8" fill="#3A3428"/><circle cx="27" cy="-7" r="2.4" fill="#fff"/>
</g>
<g class="grains"></g>
<g font-size="15" font-weight="600" fill="#33586B">
<g fill="#FFFFFF" opacity=".88" stroke="#DCE8EE"><rect x="272" y="96" width="104" height="28" rx="9"/><rect x="506" y="90" width="58" height="28" rx="9"/><rect x="494" y="182" width="58" height="28" rx="9"/><rect x="524" y="248" width="148" height="28" rx="9"/></g>
<path d="M392 128 L376 116 M498 118 L510 108 M488 196 L496 196 M518 262 L526 262" stroke="#93A5AE" stroke-width="1.8" fill="none"/>
<circle cx="392" cy="128" r="3" fill="#B97213"/><circle cx="498" cy="118" r="3" fill="#B97213"/><circle cx="488" cy="196" r="3" fill="#B97213"/><circle cx="518" cy="262" r="3" fill="#B97213"/>
<text x="324" y="115" text-anchor="middle">花药（花粉）</text><text x="535" y="109" text-anchor="middle">柱头</text>
<text x="523" y="201" text-anchor="middle">花柱</text><text x="598" y="267" text-anchor="middle">子房（内有胚珠）</text>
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
  $('.tube-tip').setAttribute('opacity',0);
  $('.bee').disabled=(mode!=='bee');
  $('.bee').style.opacity=(mode!=='bee'?0.4:1);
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
    c.setAttribute('r',3.8+Math.random()*1.8);c.setAttribute('fill',paint('bee'));
    c.setAttribute('stroke','#B97E0A');c.setAttribute('cx',sx);c.setAttribute('cy',sy);
    $('.grains').appendChild(c);
    grains.push({el:c,x0:sx,y0:sy,x1:480+(Math.random()-0.5)*24,y1:116+Math.random()*10,
                 d:Math.random()*0.35,arc:34+Math.random()*30,r0:3.8+Math.random()*1.8});
  }
  if(mode==='bee'&&nbee>0){
    var bee=$('.bee-g');bee.setAttribute('opacity',1);
    var wing=bee.querySelector('.wing'),bt0=performance.now();
    anim(1700,function(p){
      var q=Math.min(1,p*1.35);
      var x=780-282*q,y=58+52*Math.sin(q*Math.PI*0.85)+16*Math.sin(p*22);
      var tilt=-14+26*q+6*Math.sin(p*22);
      bee.setAttribute('transform','translate('+x+' '+y+') rotate('+tilt+')');
      if(wing&&!VXRM)wing.setAttribute('transform','rotate('+(-24-26*Math.abs(Math.sin((performance.now()-bt0)/46)))+' -4 -24)');
    },function(){bee.setAttribute('opacity',0);});
  }
  anim(1900,function(p){
    var landed=0;
    grains.forEach(function(g){
      var q=smooth(Math.max(0,Math.min(1,(p-g.d)/(1-g.d))));
      if(q>0.96)landed++;
      var x=g.x0+(g.x1-g.x0)*q,y=g.y0+(g.y1-g.y0)*q-g.arc*Math.sin(q*Math.PI);
      g.el.setAttribute('cx',x);g.el.setAttribute('cy',y);
      g.el.setAttribute('r',g.r0*(1+0.3*Math.sin(q*Math.PI)));
      g.el.setAttribute('opacity',0.35+0.65*q);
    });
    if(n>0)$('.r-grain').textContent=landed+' / '+n+' 粒落到柱头…';
  },function(){
    $('.r-grain').textContent=n+' 粒';
    if(n===0){
      $('.r-fert').textContent='不能受精';$('.r-fruit').textContent='子房萎缩，不结果';
      $('.concl').innerHTML='结论：没有传粉就没有受精，<b>子房不能发育成果实</b>——传粉是结果的前提。';
      busy=false;return;
    }
    $('.concl').innerHTML='花粉在柱头上萌发，长出<b>花粉管</b>，穿过花柱伸向胚珠……';
    $('.tube-tip').setAttribute('opacity',1);
    anim(1600,function(p){
      $('.tube').setAttribute('stroke-dashoffset',140*(1-p));
      $('.tube-tip').setAttribute('cy',124+132*p);
      $('.tube-tip').setAttribute('r',5+2.2*Math.sin(p*Math.PI));
      $('.ovule').setAttribute('transform','translate(480 262) scale('+(1+0.16*Math.sin(p*Math.PI*3))+') translate(-480 -262)');
    },function(){
      $('.tube-tip').setAttribute('opacity',0);
      $('.ovule').removeAttribute('transform');
      $('.r-fert').textContent='精子与卵细胞结合 ✓';
      anim(1500,function(p){
        var q=clamp(p,0,1);
        $('.fruit').setAttribute('opacity',q);
        $('.fruit').setAttribute('transform','translate(480 252) scale('+(0.3+0.7*p)+') translate(-480 -252)');
        $('.ovary').setAttribute('opacity',1-q);
      },function(){
        $('.r-fruit').textContent='子房→果实，胚珠→种子';
        $('.concl').innerHTML='结论：'+(mode==='self'?'自花传粉':'异花传粉（蜜蜂访问 '+nbee+' 次）')
          +'使花粉落到柱头 → 花粉管 → 受精 → <b>子房发育成果实、胚珠发育成种子</b>。';
        busy=false;
      },easeBack);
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
                  '<input type="range" class="days" min="0" max="4" step="0.5" value="3"></span>'
                  '<button type="button" class="reset">重置</button>')
    svg = '''<svg viewBox="0 0 960 400">
<rect width="960" height="400" fill="url(#microbe-sky)"/>
<rect x="52" y="30" width="856" height="330" rx="22" fill="url(#microbe-plastic)" stroke="#B9CBD4" stroke-width="2.4"/>
<rect x="70" y="48" width="820" height="294" rx="16" fill="#FDFBF2" stroke="#DCE8EE"/>
<g stroke="#E4DCC4" stroke-width="2"><path d="M70 120 H890 M70 196 H890 M70 272 H890"/></g>
<circle cx="884" cy="44" r="5" fill="#2C8355"/><circle cx="864" cy="44" r="5" fill="#C9DCE4"/>
<rect x="0" y="352" width="960" height="48" fill="url(#microbe-bench)"/>
<ellipse cx="250" cy="356" rx="150" ry="9" fill="#22323B" opacity=".13"/><ellipse cx="710" cy="356" rx="150" ry="9" fill="#22323B" opacity=".13"/>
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
/* 菌落节点只建一次（换取样才重建），滑杆变化时以补间平滑长大/缩小，
   不再整皿 innerHTML 重绘。 */
function el(g,t,at){var e=document.createElementNS(NS,t);
  for(var k in at)e.setAttribute(k,at[k]);g.appendChild(e);return e;}
function buildDish(g,cx,seed,nMax,moldRatio){
  g.innerHTML='';
  el(g,'circle',{cx:cx,cy:216,r:142,fill:'none',stroke:'#9FBCCB','stroke-width':5,opacity:0.55});
  el(g,'circle',{cx:cx,cy:212,r:140,fill:paint('glass'),stroke:'#B9CBD4','stroke-width':3,
    filter:'url(#'+VXUID+'-soft)'});
  el(g,'circle',{cx:cx,cy:212,r:133,fill:'none',stroke:'#FFFFFF','stroke-width':2.4,opacity:0.8});
  el(g,'rect',{x:cx-52,y:330,width:104,height:20,rx:5,fill:'#FFF6D8',stroke:'#D9C9A3',
    transform:'rotate(-3 '+cx+' 340)'});
  el(g,'circle',{cx:cx,cy:212,r:126,fill:paint('agar'),stroke:'#D9C9A3','stroke-width':1.6});
  el(g,'circle',{cx:cx,cy:212,r:126,fill:'url(#'+VXUID+'-speck)',opacity:0.5});
  var cols=document.createElementNS(NS,'g');g.appendChild(cols);
  var rnd=seeded(seed),items=[];
  for(var i=0;i<nMax;i++){
    var a=rnd()*Math.PI*2,rr=Math.sqrt(rnd())*104;
    var x=cx+rr*Math.cos(a),y=212+rr*Math.sin(a)*0.94;
    var mold=rnd()<moldRatio;
    var halo=el(cols,'circle',{cx:x,cy:y,r:0,fill:mold?'#8FA97E':'#E8D9AE',opacity:0});
    var core=el(cols,'circle',{cx:x,cy:y,r:0,opacity:0,
      fill:mold?'#6E8A58':'#D9BE8C',stroke:mold?'#5E7C36':'#C9AE72','stroke-width':1.2});
    var dot=el(cols,'circle',{cx:x-rnd()*4,cy:y-rnd()*4,r:0,fill:'#fff',opacity:0});
    items.push({born:rnd(),mold:mold,halo:halo,core:core,dot:dot});
  }
  /* 盖内侧冷凝水珠 + 玻璃高光，提示「盖着盖子观察」 */
  var rnd2=seeded(seed+9);
  for(var k=0;k<22;k++){
    var a2=rnd2()*Math.PI*2,rr2=58+rnd2()*66;
    el(g,'circle',{cx:cx+rr2*Math.cos(a2),cy:212+rr2*Math.sin(a2)*0.94,
      r:1.4+rnd2()*2.2,fill:'#fff',opacity:0.5});
  }
  el(g,'ellipse',{cx:cx-54,cy:138,rx:58,ry:19,fill:'#fff',opacity:0.30,
    transform:'rotate(-24 '+(cx-54)+' 138)'});
  el(g,'path',{d:'M'+(cx-118)+' 150 A126 126 0 0 1 '+(cx-40)+' 96',fill:'none',
    stroke:'#fff','stroke-width':5,opacity:0.55,'stroke-linecap':'round'});
  return items;
}
var ctlItems=buildDish($$('.dish')[0],250,12345,3,0.3);
var expItems=null,expSrc=null;
function applyGrowth(items,growth){
  var shown=0,maxD=0;
  items.forEach(function(c){
    if(c.born>growth){c.halo.setAttribute('opacity',0);
      c.core.setAttribute('opacity',0);c.dot.setAttribute('opacity',0);return;}
    var age=(growth-c.born)/Math.max(0.05,1-c.born);
    var fade=clamp(age*6,0,1);
    var r=(c.mold?7:4)+age*(c.mold?17:9);
    maxD=Math.max(maxD,r*2/9);shown++;
    c.halo.setAttribute('r',r*1.35);c.halo.setAttribute('opacity',0.30*fade);
    c.core.setAttribute('r',r);c.core.setAttribute('opacity',0.94*fade);
    c.dot.setAttribute('r',r*0.34);c.dot.setAttribute('opacity',(c.mold?0.28:0.5)*fade);
  });
  return {n:shown,max:maxD};
}
var dispGrowth=0,growthTween=null,lastRead='';
function update(){
  var src=$('[data-seg="src"] button.on').dataset.v;
  var T=+$('.temp').value,d=+$('.days').value;
  $('.tval').textContent=T+' ℃';$('.dval').textContent=d+' 天';
  $('.srcname').textContent=src==='finger'?'手指轻按':'硬币接触';
  if(src!==expSrc){expSrc=src;
    expItems=buildDish($$('.dish')[1],710,src==='finger'?6789:24680,
                       src==='finger'?64:42,0.32);}
  /* 温度适宜度：约 30℃ 最快，低温抑制繁殖（冰箱保鲜的道理） */
  var suit=Math.exp(-Math.pow(T-30,2)/(2*13*13));
  var growth=1-Math.exp(-d*suit*1.15);
  if(growthTween)growthTween.cancel();
  growthTween=tweenVal(dispGrowth,growth,520,function(gv){
    dispGrowth=gv;
    var ctl=applyGrowth(ctlItems,gv*0.5);
    var exp=applyGrowth(expItems,gv);
    var key=ctl.n+'|'+exp.n+'|'+exp.max.toFixed(1);
    if(key!==lastRead){lastRead=key;
      $('.r-ctl').textContent=ctl.n+' 个';
      $('.r-exp').textContent=exp.n+' 个（小而光滑多为细菌，大而绒毛状多为霉菌）';
      $('.r-max').textContent=exp.n?('约 '+exp.max.toFixed(1)+' mm'):'—';}
  });
  var why=T<=12?'低温抑制了微生物繁殖——这正是冰箱能延缓食物腐败的原因（不是杀死它们）。'
    :(T>=34?'温度偏高，繁殖反而变慢。':'温暖、营养充足，微生物繁殖很快，菌落一天天长大。');
  $('.concl').innerHTML='结论：对照组几乎无菌落，说明菌落来自<b>手指/硬币带来的微生物</b>，'
    +'不是培养基本身；'+why+' 两组除取样外，温度、天数都相同。';
}
var queueUpdate=rafThrottle(update);
$$('[data-seg="src"] button').forEach(function(b){b.onclick=function(){
  $$('[data-seg="src"] button').forEach(function(x){x.classList.toggle('on',x===b);});update();};});
$('.reset').onclick=function(){
  $$('[data-seg="src"] button').forEach(function(x,i){x.classList.toggle('on',i===0);});
  $('.temp').value=28;$('.days').value=3;
  $$('input[type=range]').forEach(vxPaintSlider);update();};
$('.temp').oninput=function(){$('.tval').textContent=this.value+' ℃';queueUpdate();};
$('.days').oninput=function(){$('.dval').textContent=this.value+' 天';queueUpdate();};
update();
'''
    return _vx('microbe', controls, svg, readout, script)


# ---- 2.1 扩散与温度（2D）：等量水、等量墨水，只改变水温 ----
def vx_diffusion():
    controls = ('<span class="grp"><label>热水温度 <b class="tval">40 ℃</b>（冷水固定 10 ℃）</label>'
                '<input type="range" class="temp" min="15" max="50" step="5" value="40"></span>'
                '<button type="button" class="go run">同时滴入 1 滴红墨水</button>'
                '<button type="button" class="reset">重置</button>'
                '<span class="grp"><label>模拟进度</label>'
                '<input type="range" class="scrub" min="0" max="90" step="0.5" value="0"></span>')
    svg = '''<svg viewBox="0 0 960 400">
<rect width="960" height="400" fill="url(#diffusion-sky)"/>
<rect x="0" y="350" width="960" height="50" fill="url(#diffusion-wood)" opacity=".5"/>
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
  el('ellipse',{cx:cx,cy:354,rx:124,ry:9,fill:'#22323B',opacity:0.14});
  /* 胶头滴管悬在杯口上方（两杯同一支、同一滴） */
  el('rect',{x:cx-7,y:14,width:14,height:38,rx:4,fill:paint('glass'),stroke:'#9FBCCB','stroke-width':2});
  el('ellipse',{cx:cx,cy:12,rx:13,ry:10,fill:paint('rubber')});
  el('path',{d:'M'+(cx-7)+' 52 L'+cx+' 70 L'+(cx+7)+' 52 Z',fill:paint('glass'),stroke:'#9FBCCB','stroke-width':2});
  el('rect',{x:cx-4.5,y:34,width:9,height:20,fill:paint('sphereO'),opacity:0.85});
  el('path',{d:'M'+(cx-118)+' 84 L'+(cx-104)+' 330 Q'+(cx-102)+' 348 '+(cx-84)+' 348 L'+(cx+84)
    +' 348 Q'+(cx+102)+' 348 '+(cx+104)+' 330 L'+(cx+118)+' 84',fill:paint('glass'),
    stroke:'#9FBCCB','stroke-width':3});
  for(var tk=0;tk<5;tk++){el('line',{x1:cx+82,y1:160+tk*42,x2:cx+100,y2:160+tk*42,
    stroke:'#9FBCCB','stroke-width':2,opacity:0.8});
    var gt=el('text',{x:cx+76,y:165+tk*42,'text-anchor':'end','font-size':12,fill:'#7A9BA8'});
    gt.textContent=(200-tk*50);}
  var ml2=el('text',{x:cx+88,y:146,'font-size':12,fill:'#7A9BA8'});ml2.textContent='mL';
  el('path',{d:'M'+(cx-118)+' 84 q-12-4-14-14 q16-2 26 6',fill:paint('glass'),
    stroke:'#9FBCCB','stroke-width':2.6});
  var water=el('path',{d:'M'+(cx-110)+' 128 L'+(cx-100)+' 328 Q'+(cx-98)+' 342 '+(cx-84)
    +' 342 L'+(cx+84)+' 342 Q'+(cx+98)+' 342 '+(cx+100)+' 328 L'+(cx+110)+' 128 Z',
    fill:'#DCEEF7',opacity:0.9});
  water.setAttribute('class','water');
  el('ellipse',{cx:cx,cy:128,rx:110,ry:7,fill:'#fff',opacity:0.45});
  el('line',{x1:cx-110,y1:128,x2:cx+110,y2:128,stroke:'#9FC6DC','stroke-width':3});
  el('path',{d:'M'+(cx-92)+' 104 L'+(cx-84)+' 322',stroke:'#fff','stroke-width':11,
    opacity:0.38,'stroke-linecap':'round'});
  if(bi===1){var steam=document.createElementNS(NS,'g');
    steam.setAttribute('class','steam');steam.setAttribute('opacity',0);g.appendChild(steam);
    [-52,0,52].forEach(function(off,i){
      var sp=document.createElementNS(NS,'path');
      sp.setAttribute('d','M'+(cx+off)+' 112 q-12-18 0-34 q12-16 0-32');
      sp.setAttribute('fill','none');sp.setAttribute('stroke','#B9CBD4');
      sp.setAttribute('stroke-width',5);sp.setAttribute('stroke-linecap','round');
      sp.setAttribute('opacity',0.75-i*0.16);steam.appendChild(sp);});}
  var rnd=seeded(999+bi*77);
  for(var i=0;i<46;i++){
    var c=el('circle',{r:3.6+rnd()*2.8,fill:paint('sphereO'),opacity:0});
    parts[bi].push({el:c,ang:rnd()*Math.PI*2,rad:Math.sqrt(rnd()),
                    ph:rnd()*6.28,sp:0.8+rnd()*0.7});
  }
  var drop=el('path',{d:'M'+cx+' 66 q11 16 11 24 a11 10 0 1 1 -22 0 q0-8 11-24z',
                      fill:paint('sphereO'),opacity:0});
  drop.setAttribute('class','drop');
});
var running=false,simT=0;
function times(){var Th=+$('.temp').value;
  return {tCold:90,tHot:90*Math.exp(-(Th-10)*0.028)};}
function applyAt(t){
  var tm=times(),fc=Math.min(1,t/tm.tCold),fh=Math.min(1,t/tm.tHot);
  spread(0,Math.sqrt(fc),t);spread(1,Math.sqrt(fh),t);
  $('.r-t').textContent=t.toFixed(0)+' s';
  $('.r-cold').textContent=Math.round(fc*100)+'%';
  $('.r-hot').textContent=Math.round(fh*100)+'%';
  $('.scrub').value=t;vxPaintSlider($('.scrub'));
  return {fc:fc,fh:fh,tm:tm};
}
$('.temp').oninput=function(){$('.tval').textContent=this.value+' ℃';
  $('.hotlab').textContent=this.value;if(!running&&simT>0)applyAt(simT);};
function mixHex(a,b,p){
  function ch(h,i){return parseInt(h.substr(i,2),16);}
  var r=Math.round(lerp(ch(a,1),ch(b,1),p)),g=Math.round(lerp(ch(a,3),ch(b,3),p)),
      bl=Math.round(lerp(ch(a,5),ch(b,5),p));
  return 'rgb('+r+','+g+','+bl+')';
}
function spread(bi,frac,t){
  /* frac: 扩散完成度 0..1；微粒从滴入点向外散开并持续做无规则运动，
     抖动幅度/频率随水温升高而增大（温度越高微粒运动越剧烈）。 */
  var cx=centers[bi];
  var tempC=bi===0?10:+$('.temp').value;
  var jit=1.5+tempC*0.075,freq=1.7+tempC*0.045;
  parts[bi].forEach(function(p){
    var r=p.rad*frac;
    var x=cx+Math.cos(p.ang)*r*92+jit*Math.sin(t*freq*p.sp+p.ph);
    var y=150+Math.abs(Math.sin(p.ang))*r*178*(0.35+0.65*p.rad)
      +jit*Math.cos(t*freq*0.9*p.sp+p.ph);
    if(y>334)y=334;
    p.el.setAttribute('cx',x);p.el.setAttribute('cy',y);
    p.el.setAttribute('opacity',frac<=0?0:0.26+0.64*Math.min(1,frac*1.6));
  });
  var w=$$('.beaker')[bi].querySelector('.water');
  w.setAttribute('fill',mixHex('#DCEEF7','#F0B4AA',Math.pow(frac,1.6)));
  w.setAttribute('opacity',0.72+0.26*frac);
  if(bi===1){var st=$('.steam');
    if(st){st.setAttribute('opacity',clamp((tempC-18)/32,0,1)*0.85);
      st.setAttribute('transform','translate(0 '+(-4+4*Math.sin(t*1.8))+')');}}
}
function reset(){
  running=false;simT=0;
  $$('.drop').forEach(function(d){d.setAttribute('opacity',0);d.removeAttribute('transform');});
  applyAt(0);
  $('.concl').innerHTML='先预测：哪一杯先整体变红？点「滴入」验证，也可拖动「模拟进度」回看。';
}
$('.scrub').oninput=function(){
  running=false;simT=+this.value;
  var st=applyAt(simT);
  $('.concl').innerHTML=simT<=0?'先预测：哪一杯先整体变红？点「滴入」验证。'
    :(st.fc>=1?'结论：热水约 <b>'+st.tm.tHot.toFixed(0)+' s</b> 变红，冷水约 <b>'
        +st.tm.tCold+' s</b>。温度越高，微粒运动越剧烈，<b>扩散越快</b>（时间为模型示意）。'
      :(st.fh>=1?'热水已整体变红（约 <b>'+st.tm.tHot.toFixed(0)+' s</b>），冷水还在慢慢扩散……'
        :'拖动进度对比两杯：同一时刻热水扩散得更远。'));
};
$('.reset').onclick=reset;
$('.run').onclick=function(){
  if(running)return;reset();running=true;
  /* 模型：整体变红所需时间随温度升高而缩短（10℃ 约 90s，50℃ 约 22s） */
  var tm=times(),doneHot=false;
  $$('.drop').forEach(function(d){d.setAttribute('opacity',1);});
  /* 墨滴先受重力加速下落、触水面溅开，再开始扩散计时 */
  anim(430,function(p){
    $$('.drop').forEach(function(d){
      d.setAttribute('transform','translate(0 '+(46*p)+') scale(1 '+(1+0.25*p)+')');});
  },function(){
    $$('.drop').forEach(function(d){d.setAttribute('opacity',0);});
    var last=null;
    function fr(ts){
      if(!running)return;
      if(last===null)last=ts;
      if(!vxHeld())simT+=Math.min(64,ts-last)/1000*vxRate(14);  /* 14 倍速播放 */
      last=ts;
      var st=applyAt(simT);
      if(st.fh>=1&&!doneHot){doneHot=true;
        $('.concl').innerHTML='热水已整体变红（约 <b>'+tm.tHot.toFixed(0)+' s</b>），冷水还在慢慢扩散……';}
      if(st.fc<1){requestAnimationFrame(fr);}
      else{
        $('.concl').innerHTML='结论：热水约 <b>'+tm.tHot.toFixed(0)+' s</b> 变红，冷水约 <b>'
          +tm.tCold+' s</b>。温度越高，微粒运动越剧烈，<b>扩散越快</b>（时间为模型示意）。';
        running=false;
      }
    }
    requestAnimationFrame(fr);
  },function(p){return p*p;});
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
<rect width="960" height="400" fill="url(#molecule-sky)"/>
<rect x="58" y="42" width="844" height="312" rx="22" fill="url(#molecule-plastic)" stroke="#B9CBD4" stroke-width="2.4"/>
<rect x="70" y="52" width="820" height="292" rx="18" fill="#FFFFFF" opacity=".72" stroke="#DCE8EE"/>
<rect x="70" y="52" width="820" height="292" rx="18" fill="url(#molecule-grid)"/>
<rect x="70" y="52" width="820" height="292" rx="18" fill="url(#molecule-dots)"/>
<g><circle cx="92" cy="74" r="6" fill="url(#molecule-steel)" stroke="#7E8A92"/><circle cx="868" cy="74" r="6" fill="url(#molecule-steel)" stroke="#7E8A92"/><circle cx="92" cy="322" r="6" fill="url(#molecule-steel)" stroke="#7E8A92"/><circle cx="868" cy="322" r="6" fill="url(#molecule-steel)" stroke="#7E8A92"/></g>
<g font-size="13.5" fill="#4B6472" font-weight="600">
<rect x="96" y="296" width="252" height="36" rx="10" fill="#FFFFFF" opacity=".9" stroke="#DCE8EE"/>
<circle cx="118" cy="314" r="10" fill="url(#molecule-sphereH)" stroke="#8FA9B5"/><text x="134" y="319">氢 H</text>
<circle cx="188" cy="314" r="12" fill="url(#molecule-sphereO)"/><text x="206" y="319">氧 O</text>
<circle cx="260" cy="314" r="12" fill="url(#molecule-sphereC)"/><text x="278" y="319">碳 C</text></g>
<g class="angle-g"></g><g class="bonds"></g><g class="atoms"></g>
<text x="480" y="378" text-anchor="middle" font-size="14.5" fill="#93A5AE">点「添加原子」放入，拖动原子让它们靠拢相连；双击原子可移除。球的大小只区分种类，不代表真实比例。</text>
</svg>'''
    readout = ('<span>已放入：<b class="r-comp">—</b></span>'
               '<span>连接：<b class="r-bond">—</b></span>'
               '<span class="concl">先想一想：1 个水分子由几个什么原子构成？把它们搭出来。</span>')
    script = r'''
var NS='http://www.w3.org/2000/svg';
var SPEC={H:{r:23,fill:'sphereH',stroke:'#8FA9B5',txt:'#4B6472'},
          O:{r:35,fill:'sphereO',stroke:'#B23A2C',txt:'#fff'},
          C:{r:33,fill:'sphereC',stroke:'#2B333B',txt:'#fff'}};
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
var atomNodes=new Map(),bondPool=[];
function draw(){
  /* 节点持久化：拖动时只改 transform/线端点，不整层重建（无布局抖动） */
  var bg=$('.bonds'),ag=$('.atoms');
  var bs=bonds();
  while(bondPool.length<bs.length){
    var l=document.createElementNS(NS,'line');
    l.setAttribute('stroke','url(#'+VXUID+'-metal)');
    l.setAttribute('stroke-width',11);l.setAttribute('stroke-linecap','round');
    bg.appendChild(l);bondPool.push(l);
  }
  bondPool.forEach(function(l,idx){
    if(idx>=bs.length){l.setAttribute('opacity',0);return;}
    var a=atoms[bs[idx][0]],b=atoms[bs[idx][1]];
    l.setAttribute('opacity',0.95);
    l.setAttribute('x1',a.x);l.setAttribute('y1',a.y);
    l.setAttribute('x2',b.x);l.setAttribute('y2',b.y);
  });
  var alive=new Set(atoms);
  atomNodes.forEach(function(node,a){
    if(!alive.has(a)){node.g.remove();atomNodes.delete(a);}});
  atoms.forEach(function(a){
    var node=atomNodes.get(a);
    if(!node){
      var g=document.createElementNS(NS,'g');
      g.setAttribute('style','cursor:grab;touch-action:none;');
      var hit=document.createElementNS(NS,'circle');   /* 放大触控热区 */
      hit.setAttribute('r',SPEC[a.k].r+15);hit.setAttribute('fill','transparent');
      g.appendChild(hit);
      var sh=document.createElementNS(NS,'ellipse');
      sh.setAttribute('cy',SPEC[a.k].r*0.86);sh.setAttribute('rx',SPEC[a.k].r*0.8);
      sh.setAttribute('ry',7);sh.setAttribute('fill','#22323B');sh.setAttribute('opacity',0.16);
      g.appendChild(sh);
      var c=document.createElementNS(NS,'circle');
      c.setAttribute('r',SPEC[a.k].r);c.setAttribute('fill',paint(SPEC[a.k].fill));
      c.setAttribute('stroke',SPEC[a.k].stroke);c.setAttribute('stroke-width',2.4);
      g.appendChild(c);
      var hl=document.createElementNS(NS,'ellipse');
      hl.setAttribute('cx',-SPEC[a.k].r*0.36);hl.setAttribute('cy',-SPEC[a.k].r*0.42);
      hl.setAttribute('rx',SPEC[a.k].r*0.34);hl.setAttribute('ry',SPEC[a.k].r*0.2);
      hl.setAttribute('fill','#fff');hl.setAttribute('opacity',0.75);
      hl.setAttribute('transform','rotate(-28)');g.appendChild(hl);
      var t=document.createElementNS(NS,'text');
      t.setAttribute('y',8);t.setAttribute('text-anchor','middle');
      t.setAttribute('font-size',24);t.setAttribute('font-weight',800);
      t.setAttribute('fill',SPEC[a.k].txt);t.textContent=a.k;g.appendChild(t);
      g.addEventListener('pointerdown',function(e){
        e.preventDefault();
        try{g.setPointerCapture(e.pointerId);}catch(err){}
        var p=toSVG(e),dx=a.x-p.x,dy=a.y-p.y;
        a.dragging=true;draw();
        function mv(ev){var q=toSVG(ev);
          a.x=clamp(q.x+dx,44,916);a.y=clamp(q.y+dy,48,332);draw();report();}
        function up(){removeEventListener('pointermove',mv);
          removeEventListener('pointerup',up);a.dragging=false;snap(a);draw();report();}
        addEventListener('pointermove',mv);addEventListener('pointerup',up);
      });
      g.addEventListener('dblclick',function(){
        var idx=atoms.indexOf(a);if(idx>=0)atoms.splice(idx,1);draw();report();});
      ag.appendChild(g);
      node={g:g};atomNodes.set(a,node);
      if(!VXRM){var born=performance.now();
        (function pop(){var p=clamp((performance.now()-born)/300,0,1);
          a.pop=easeBack(p);draw();
          if(p<1&&atoms.indexOf(a)>=0)requestAnimationFrame(pop);})();}
    }
    var sc=(a.pop===undefined?1:a.pop)*(a.dragging?1.09:1);
    node.g.setAttribute('transform','translate('+a.x+' '+a.y+') scale('+sc+')');
  });
  drawAngle(bs);
}
function snap(a){
  /* 松手时若已进入成键范围，弹性吸附到理想键距（只改位置，不改判定规则） */
  atoms.forEach(function(b){
    if(b===a)return;
    var d=Math.hypot(a.x-b.x,a.y-b.y),ideal=SPEC[a.k].r+SPEC[b.k].r+4;
    if(d>ideal&&d<ideal+24){
      var ux=(a.x-b.x)/d,uy=(a.y-b.y)/d;
      var x0=a.x,y0=a.y,x1=b.x+ux*ideal,y1=b.y+uy*ideal;
      anim(260,function(p){a.x=lerp(x0,x1,p);a.y=lerp(y0,y1,p);draw();},
           function(){report();},easeBack);
    }
  });
}
function drawAngle(bs){
  /* 三原子且中心原子连两键时，实时画夹角弧 + 度数（与检查结论同源） */
  var g=$('.angle-g');g.innerHTML='';
  if(atoms.length!==3||bs.length<2)return;
  var deg=[0,0,0];bs.forEach(function(pr){deg[pr[0]]++;deg[pr[1]]++;});
  var ci=deg.indexOf(2);if(ci<0)return;
  var c=atoms[ci],o=atoms.filter(function(_,i){return i!==ci;});
  var a1=Math.atan2(o[0].y-c.y,o[0].x-c.x),a2=Math.atan2(o[1].y-c.y,o[1].x-c.x);
  var R=54,x1=c.x+R*Math.cos(a1),y1=c.y+R*Math.sin(a1),
      x2=c.x+R*Math.cos(a2),y2=c.y+R*Math.sin(a2);
  var diff=a2-a1;while(diff>Math.PI)diff-=2*Math.PI;while(diff<-Math.PI)diff+=2*Math.PI;
  var arc=document.createElementNS(NS,'path');
  arc.setAttribute('d','M'+x1+' '+y1+' A'+R+' '+R+' 0 0 '+(diff>0?1:0)+' '+x2+' '+y2);
  arc.setAttribute('fill','none');arc.setAttribute('stroke','#B97213');
  arc.setAttribute('stroke-width',3);arc.setAttribute('stroke-linecap','round');
  g.appendChild(arc);
  var mid=a1+diff/2,lab=document.createElementNS(NS,'text');
  lab.setAttribute('x',c.x+(R+26)*Math.cos(mid));
  lab.setAttribute('y',c.y+(R+26)*Math.sin(mid)+6);
  lab.setAttribute('text-anchor','middle');lab.setAttribute('font-size',16);
  lab.setAttribute('font-weight',800);lab.setAttribute('fill','#B97213');
  lab.setAttribute('paint-order','stroke');lab.setAttribute('stroke','#F7FAFB');
  lab.setAttribute('stroke-width',4);
  lab.textContent=Math.round(Math.abs(diff)*180/Math.PI)+'°';
  g.appendChild(lab);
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
                '<button type="button" data-preset="11,12,11">钠</button></span>'
                '<button type="button" class="reset">重置</button>')
    svg = '''<svg viewBox="0 0 960 400">
<rect width="960" height="400" fill="url(#atom-sky)"/>
<circle cx="360" cy="196" r="196" fill="#FFFFFF" opacity=".5"/>
<circle cx="360" cy="196" r="196" fill="url(#atom-dots)"/>
<circle cx="360" cy="196" r="196" fill="none" stroke="#DCE8EE" stroke-width="1.6"/>
<circle cx="360" cy="196" r="58" fill="#FDE9E2" opacity=".65"/>
<circle cx="360" cy="196" r="58" fill="none" stroke="#F0C4B4" stroke-width="1.6" stroke-dasharray="5 5"/>
<rect x="668" y="62" width="248" height="142" rx="16" fill="#FFFFFF" opacity=".92" stroke="#DCE8EE" stroke-width="1.8"/>
<text x="692" y="90" font-size="14" font-weight="800" fill="#33586B">微粒图例</text>
<g class="model"></g>
<g font-size="15.5" fill="#4B6472">
<circle cx="700" cy="118" r="11" fill="url(#atom-proton)" stroke="#B23A2C"/><text x="720" y="124">质子（带正电）</text>
<circle cx="700" cy="150" r="11" fill="url(#atom-neutron)" stroke="#7E8A92"/><text x="720" y="156">中子（不带电）</text>
<circle cx="700" cy="182" r="11" fill="url(#atom-electron)"/><text x="720" y="188" fill="#4B6472">核外电子（带负电）</text>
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
  shellGroups=[];
  for(var s=0;s<3&&left>0;s++){
    el('circle',{cx:cx,cy:cy,r:radii[s],fill:'none',stroke:'#16909F',
      'stroke-width':1.6,'stroke-dasharray':'6 7',opacity:0.75});
    var lt=el('text',{x:cx+radii[s]*0.72,y:cy-radii[s]*0.72-6,'font-size':12.5,
      fill:'#93A5AE'});lt.textContent='第'+(s+1)+'层';
    var cnt=Math.min(shells[s],left);left-=cnt;
    var sg=document.createElementNS(NS,'g');g.appendChild(sg);
    shellGroups.push({g:sg,speed:(s%2?-1:1)*(14-s*3.5)});
    for(var i=0;i<cnt;i++){
      var a=-Math.PI/2+i*2*Math.PI/cnt+s*0.5;
      var x=cx+radii[s]*Math.cos(a),y=cy+radii[s]*Math.sin(a);
      var ec=document.createElementNS(NS,'circle');
      ec.setAttribute('cx',x);ec.setAttribute('cy',y);ec.setAttribute('r',11);
      ec.setAttribute('fill',paint('electron'));ec.setAttribute('stroke','#fff');
      ec.setAttribute('stroke-width',1.6);sg.appendChild(ec);
      var t=document.createElementNS(NS,'text');
      t.setAttribute('x',x);t.setAttribute('y',y+5);t.setAttribute('text-anchor','middle');
      t.setAttribute('font-size',13);t.setAttribute('font-weight',800);
      t.setAttribute('fill','#fff');t.textContent='−';sg.appendChild(t);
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
    el('circle',{cx:x,cy:y,r:12.5,fill:paint(isP?'proton':'neutron'),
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
var shellGroups=[],orbitAng=0,orbitLast=null;
function orbit(ts){
  if(orbitLast===null)orbitLast=ts;
  var dt=Math.min(64,ts-orbitLast)/1000;orbitLast=ts;
  if(!VXRM&&!vxHeld()){
    orbitAng+=dt;
    shellGroups.forEach(function(sg){
      sg.g.setAttribute('transform','rotate('+(orbitAng*sg.speed)+' 360 196)');});
  }
  requestAnimationFrame(orbit);
}
requestAnimationFrame(orbit);
var queueAtom=rafThrottle(update);
['.p','.n','.e'].forEach(function(s){$(s).oninput=function(){
  $(s+'v').textContent=this.value;queueAtom();};});
$('.reset').onclick=function(){
  $('.p').value=8;$('.n').value=8;$('.e').value=8;
  $$('input[type=range]').forEach(vxPaintSlider);update();};
$$('[data-preset]').forEach(function(b){b.onclick=function(){
  var v=b.dataset.preset.split(',');
  $('.p').value=v[0];$('.n').value=v[1];$('.e').value=v[2];
  $$('input[type=range]').forEach(vxPaintSlider);update();};});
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
<rect width="960" height="400" fill="url(#density-sky)"/>
<rect x="0" y="348" width="960" height="52" fill="url(#density-bench)"/>
<g><rect x="18" y="286" width="104" height="58" rx="8" fill="url(#density-wood)" stroke="#7A5230" stroke-width="2"/>
<rect x="18" y="286" width="104" height="14" rx="7" fill="#8A6238"/>
<g fill="url(#density-brass)" stroke="#9A7A2E"><circle cx="42" cy="322" r="11"/><circle cx="70" cy="322" r="9"/><circle cx="94" cy="322" r="7"/></g>
<text x="70" y="362" text-anchor="middle" font-size="12.5" fill="#5A4630">砝码盒 · 用镊子夹取</text></g>
<ellipse cx="300" cy="352" rx="190" ry="9" fill="#22323B" opacity=".13"/><ellipse cx="760" cy="352" rx="90" ry="8" fill="#22323B" opacity=".13"/>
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
var tiltCur=0,tiltVel=0,targetTilt=0,beamEl=null,springOn=false,dipFrac=0;
function spring(ts){
  /* 横梁弹簧-阻尼：加砝码后摆动几下才停稳（只改 transform，不重绘） */
  var k=VXRM?0.5:0.045,damp=VXRM?0.4:0.86;
  tiltVel=(tiltVel+(targetTilt-tiltCur)*k)*damp;tiltCur+=tiltVel;
  if(beamEl)beamEl.setAttribute('transform','rotate('+tiltCur.toFixed(3)+' 300 168)');
  if(Math.abs(targetTilt-tiltCur)>0.015||Math.abs(tiltVel)>0.015){
    requestAnimationFrame(spring);}
  else{springOn=false;tiltCur=targetTilt;
    if(beamEl)beamEl.setAttribute('transform','rotate('+tiltCur+' 300 168)');}
}
function kickSpring(){if(!springOn){springOn=true;requestAnimationFrame(spring);}}
function obj(){return OBJ[$('[data-seg="obj"] button.on').dataset.v];}
function el(g,t,at){var x=document.createElementNS(NS,t);
  for(var k in at)x.setAttribute(k,at[k]);g.appendChild(x);return x;}
function draw(){
  var o=obj(),sum=weights.reduce(function(a,b){return a+b;},0)+(+$('.rider').value);
  var mEff=o.m+(wet?0.8:0);
  targetTilt=Math.max(-9,Math.min(9,(sum-mEff)*1.1));   /* 右重则右沉 */
  var tilt=tiltCur;kickSpring();
  var g=$('.balance');g.innerHTML='';
  el(g,'rect',{x:150,y:330,width:300,height:16,rx:6,fill:paint('wood'),stroke:'#7A5230'});
  [168,432].forEach(function(sx){
    el(g,'rect',{x:sx-5,y:344,width:10,height:10,fill:paint('steel'),stroke:'#7E8A92'});
    el(g,'ellipse',{cx:sx,cy:356,rx:14,ry:4,fill:paint('rubber')});});
  el(g,'rect',{x:272,y:196,width:56,height:34,rx:6,fill:'#FFFDF4',stroke:'#D9C9A3'});
  for(var pt=-2;pt<=2;pt++)el(g,'line',{x1:300+pt*11,y1:200,x2:300+pt*11,
    y2:pt===0?214:208,stroke:'#8A7B52','stroke-width':1.6});
  el(g,'rect',{x:292,y:170,width:16,height:162,fill:paint('metal'),stroke:'#7E8A92'});
  el(g,'circle',{cx:300,cy:168,r:9,fill:paint('brass'),stroke:'#9A7A2E','stroke-width':1.6});
  var beam=el(g,'g',{transform:'rotate('+tilt+' 300 168)'});beamEl=beam;
  el(beam,'rect',{x:130,y:160,width:340,height:11,rx:5,fill:paint('metal'),stroke:'#7E8A92'});
  el(beam,'path',{d:'M300 171 L300 206',stroke:'#B23A2C','stroke-width':3,'stroke-linecap':'round'});
  el(beam,'path',{d:'M300 138 L286 162 L314 162 Z',fill:'#B97213'});
  [[168,'obj'],[432,'wts']].forEach(function(pr){
    var x=pr[0];
    el(beam,'path',{d:'M'+x+' 168 L'+(x-44)+' 238 M'+x+' 168 L'+(x+44)+' 238',
      stroke:'#8FA3AD','stroke-width':2.4,fill:'none'});
    el(beam,'path',{d:'M'+(x-56)+' 238 Q'+x+' 262 '+(x+56)+' 238 L'+(x+48)+' 230 '
      +'Q'+x+' 250 '+(x-48)+' 230 Z',fill:paint('brass'),'fill-opacity':0.85,stroke:'#9A7A2E','stroke-width':1.6});
  });
  if(!dipped){
    el(beam,'rect',{x:138,y:196,width:60,height:36,rx:7,
      fill:o.name==='铁块'?paint('darkmetal'):(o.name==='石块'?paint('soil'):paint('petal')),
      stroke:'#6E7A82','stroke-width':1.8});
    var t=el(beam,'text',{x:168,y:219,'text-anchor':'middle','font-size':15,
      'font-weight':700,fill:'#fff'});t.textContent=o.name+(wet?'（湿）':'');
  }
  weights.forEach(function(w,i){
    var x=404+(i%3)*28,y=214-Math.floor(i/3)*26;
    el(beam,'rect',{x:x,y:y,width:24,height:20,rx:3,fill:paint('brass'),stroke:'#9A7A2E',
      filter:'url(#'+VXUID+'-soft2)'});
    el(beam,'rect',{x:x+7,y:y-5,width:10,height:6,rx:3,fill:paint('brass'),stroke:'#9A7A2E'});
    var t2=el(beam,'text',{x:x+12,y:y+15,'text-anchor':'middle','font-size':11.5,
      'font-weight':700,fill:'#5A4630'});t2.textContent=w;
  });
  /* 标尺与游码 */
  el(g,'rect',{x:196,y:288,width:208,height:13,rx:4,fill:'#E4EDF1',stroke:'#B9CBD4'});
  for(var i2=0;i2<=10;i2++)
    el(g,'line',{x1:202+i2*19.6,y1:288,x2:202+i2*19.6,y2:i2%5===0?300:295,
      stroke:'#7A8C95','stroke-width':1.4});
  var rx=202+(+$('.rider').value)/5*196;
  el(g,'rect',{x:rx-6,y:282,width:12,height:25,rx:3,fill:paint('sphereO'),stroke:'#B23A2C'});
  var st=el(g,'text',{x:300,y:322,'text-anchor':'middle','font-size':13.5,fill:'#93A5AE'});
  st.textContent='游码标尺 0–5 g';
  /* 量筒 */
  var c=$('.cyl');c.innerHTML='';
  var v0=50,v1=v0+(dipped?o.v*dipFrac:0);
  function yOf(v){return 340-v*2.45;}
  el(c,'ellipse',{cx:760,cy:350,rx:66,ry:8,fill:paint('plastic'),stroke:'#B9CBD4','stroke-width':1.8});
  el(c,'path',{d:'M706 84 L706 330 Q706 346 722 346 L798 346 Q814 346 814 330 L814 84',
    fill:paint('glass'),stroke:'#9FBCCB','stroke-width':3});
  el(c,'path',{d:'M700 84 q-10-3-12-12 q14-2 24 5',fill:paint('glass'),stroke:'#9FBCCB','stroke-width':2.4});
  el(c,'rect',{x:710,y:yOf(v1),width:100,height:340-yOf(v1),fill:paint('water'),opacity:0.88});
  el(c,'ellipse',{cx:760,cy:yOf(v1),rx:50,ry:5,fill:'#fff',opacity:0.5});
  el(c,'path',{d:'M722 104 L722 322',stroke:'#fff','stroke-width':9,opacity:0.4,'stroke-linecap':'round'});
  if(dipped&&dipFrac<1){for(var spI=0;spI<7;spI++){
    var spA=spI/6*Math.PI,spR=18+26*dipFrac;
    el(c,'circle',{cx:760+Math.cos(spA)*spR,cy:yOf(v1)-Math.sin(spA)*(16*(1-dipFrac)+4),
      r:2.6,fill:'#4E8FB5',opacity:0.85*(1-dipFrac)});}}
  if(dipped)el(c,'rect',{x:736,y:yOf(v1)+8+(1-dipFrac)*-46,width:48,height:34,rx:7,
    fill:o.name==='铁块'?paint('darkmetal'):(o.name==='石块'?paint('soil'):paint('petal')),
    stroke:'#6E7A82','stroke-width':1.8});
  for(var v=0;v<=100;v+=10){
    el(c,'line',{x1:706,y1:yOf(v),x2:v%20===0?730:720,y2:yOf(v),
      stroke:'#5A7A8C','stroke-width':1.6});
    if(v%20===0){var lt=el(c,'text',{x:696,y:yOf(v)+5,'text-anchor':'end',
      'font-size':13,fill:'#5A7A8C'});lt.textContent=v;}
  }
  var vt=el(c,'text',{x:760,y:372,'text-anchor':'middle','font-size':14.5,fill:'#4B6472'});
  vt.textContent=dipped?('液面 '+Math.round(v1)+' mL（初读数 50 mL）'):'水面 50 mL';
  var ml=el(c,'text',{x:826,y:104,'font-size':13.5,fill:'#5A7A8C'});ml.textContent='mL';
  /* 读数与判定 */
  $('.rval').textContent=(+$('.rider').value).toFixed(1)+' g';
  $('.r-read').textContent=sum.toFixed(1)+' g'
    +(weights.length?'（砝码 '+weights.join('+')+' + 游码）':'');
  var balanced=Math.abs(sum-mEff)<0.11&&!dipped;
  if(mDone!==null&&!dipped&&!balanced){mDone=null;$('.r-m').textContent='未测';}
  if(balanced){var bg2=el(g,'circle',{cx:300,cy:196,r:15,fill:'#2C8355',opacity:0.16});
    var bt2=el(g,'text',{x:300,y:202,'text-anchor':'middle','font-size':15,
      'font-weight':800,fill:'#2C8355'});bt2.textContent='平';}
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
var queueDraw=rafThrottle(draw);
$('.rider').oninput=function(){
  $('.rval').textContent=(+this.value).toFixed(1)+' g';queueDraw();};
$('.dip').onclick=function(){
  if(dipped)return;dipped=true;
  if(mDone===null)wet=true;
  dipFrac=0;
  anim(780,function(p){dipFrac=p;draw();},function(){dipFrac=1;draw();},easeOut);
};
function reset(){weights=[];wet=false;dipped=false;mDone=null;dipFrac=0;tiltVel=0;
  $('.rider').value=0;vxPaintSlider($('.rider'));$('.r-m').textContent='未测';$('.r-v').textContent='未测';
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
<rect width="960" height="400" fill="url(#icemelt-sky)"/>
<rect x="0" y="346" width="960" height="54" fill="url(#icemelt-bench)"/>
<rect x="402" y="56" width="508" height="302" rx="14" fill="#FFFDF6" stroke="#E8DCC2" stroke-width="2"/>
<rect x="402" y="56" width="508" height="302" rx="14" fill="url(#icemelt-dots)"/>
<g fill="url(#icemelt-steel)" stroke="#7E8A92"><circle cx="422" cy="76" r="5"/><circle cx="890" cy="76" r="5"/><circle cx="422" cy="338" r="5"/><circle cx="890" cy="338" r="5"/></g>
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
  el(g,'ellipse',{cx:180,cy:350,rx:104,ry:8,fill:'#22323B',opacity:0.13});
  /* 铁架台立杆 + 铁圈 + 石棉网（酒精灯在网下） */
  el(g,'rect',{x:64,y:340,width:56,height:10,rx:4,fill:paint('darkmetal')});
  el(g,'rect',{x:88,y:104,width:7,height:240,fill:paint('steel'),stroke:'#7E8A92'});
  el(g,'rect',{x:88,y:128,width:86,height:8,rx:4,fill:paint('darkmetal')});
  el(g,'rect',{x:166,y:118,width:20,height:26,rx:5,fill:paint('darkmetal')});
  el(g,'ellipse',{cx:180,cy:296,rx:86,ry:10,fill:'none',stroke:'#5A646E','stroke-width':5});
  el(g,'rect',{x:104,y:288,width:152,height:9,rx:4,fill:'url(#'+VXUID+'-hatch)',
    stroke:'#B9A888','stroke-width':1.4});
  el(g,'path',{d:'M96 300 L264 300 L252 344 L108 344 Z',fill:paint('terra'),
    stroke:'#9A4E33','stroke-width':2.4});
  el(g,'rect',{x:166,y:322,width:28,height:14,rx:4,fill:paint('brass'),stroke:'#9A7A2E'});
  el(g,'ellipse',{cx:180,cy:302,rx:66,ry:10,fill:'#F5B921',
    opacity:0.16+0.14*P+0.05*Math.sin(performance.now()/90)});
  var flick=VXRM?0:0.07*Math.sin(performance.now()/83)+0.04*Math.sin(performance.now()/37);
  var fl=el(g,'path',{d:'M180 300 q-17-28 0-48 q17 20 0 48z',fill:paint('flame'),opacity:0.95});
  fl.setAttribute('transform','translate(180 300) scale('+((0.6+P*0.55)*(1+flick))
    +' '+((0.6+P*0.55)*(1-flick*1.4))+') translate(-180 -300)');
  var fl2=el(g,'path',{d:'M180 300 q-8-15 0-26 q8 11 0 26z',fill:'#FFF3C4',opacity:0.9});
  fl2.setAttribute('transform','translate(180 300) scale('+(0.6+P*0.55)+') translate(-180 -300)');
  el(g,'path',{d:'M104 118 L112 292 Q114 306 128 306 L232 306 Q246 306 248 292 L256 118',
    fill:paint('glass'),stroke:'#9FBCCB','stroke-width':3});
  var waterY=306-(306-168)*(0.25+0.75*melt);
  el(g,'rect',{x:116,y:waterY,width:128,height:302-waterY,fill:paint('water'),opacity:0.62});
  el(g,'ellipse',{cx:180,cy:waterY,rx:64,ry:5,fill:'#fff',opacity:0.45});
  if(T>3){for(var bi2=0;bi2<9;bi2++){   /* 水温升高后杯底冒小气泡 */
    var bx2=128+(bi2*37)%104,by2=298-((t*26+bi2*29)%Math.max(24,292-waterY));
    el(g,'circle',{cx:bx2,cy:by2,r:2+(bi2%3),fill:'#fff',opacity:0.55});}}
  var iceH=(1-melt)*86;
  if(iceH>3){
    el(g,'path',{d:'M122 '+(waterY-iceH)+' l26-12 l24 8 l26-10 l24 12 l16 6 l-4 '
      +(iceH+8)+' l-108 0z',fill:paint('ice'),stroke:'#A9C6D8','stroke-width':2});
    [[142,-0.62,34,24,-12],[188,-0.8,38,27,9],[216,-0.45,28,20,-6]].forEach(function(cu){
      var cw=cu[2]*(1-melt*0.55),chh=cu[3]*(1-melt*0.55);
      var cube=el(g,'rect',{x:-cw/2,y:-chh/2,width:cw,height:chh,rx:6,
        fill:paint('ice'),stroke:'#A9C6D8','stroke-width':1.8,opacity:0.95});
      cube.setAttribute('transform','translate('+cu[0]+' '+(waterY+cu[1]*iceH)+') rotate('+cu[4]+')');
    });
    el(g,'path',{d:'M138 '+(waterY-iceH+16)+' l18 14 l-8 16 M204 '+(waterY-iceH+10)
      +' l-12 18 l14 12',stroke:'#A9C6D8','stroke-width':1.6,fill:'none',opacity:0.8});
  }
  el(g,'path',{d:'M122 138 L128 288',stroke:'#fff','stroke-width':9,opacity:0.4,'stroke-linecap':'round'});
  el(g,'rect',{x:172,y:96,width:9,height:150,rx:4,fill:paint('glass'),stroke:'#9FBCCB'});
  for(var tk2=0;tk2<=6;tk2++)el(g,'line',{x1:181,y1:246-tk2*23,x2:tk2%3===0?192:188,
    y2:246-tk2*23,stroke:'#7A8C95','stroke-width':1.4});
  var zLab=el(g,'text',{x:196,y:250,'font-size':12,fill:'#7A8C95'});zLab.textContent='0℃';
  var colY=246-(T+8)/34*138;
  el(g,'rect',{x:174.5,y:colY,width:4,height:246-colY,fill:'#D93A2E'});
  el(g,'circle',{cx:176.5,cy:252,r:10,fill:paint('sphereO'),stroke:'#B23A2C'});
  var tt=el(g,'text',{x:180,y:382,'text-anchor':'middle','font-size':15,fill:'#4B6472'});
  tt.textContent='温度计玻璃泡埋入冰中，不碰杯底';
  var c=$('.chart');c.innerHTML='';
  el(c,'line',{x1:CH.x,y1:CH.y+CH.h,x2:CH.x+CH.w+14,y2:CH.y+CH.h,stroke:'#7A8C95','stroke-width':2});
  el(c,'line',{x1:CH.x,y1:CH.y+CH.h,x2:CH.x,y2:CH.y-8,stroke:'#7A8C95','stroke-width':2});
  [-5,0,5,10,15,20].forEach(function(Tv){
    el(c,'line',{x1:CH.x,y1:yOf(Tv),x2:CH.x+CH.w,y2:yOf(Tv),stroke:'#E1EDF1','stroke-width':1.2});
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
  if(t>0){
    el(c,'path',{d:d+'L'+xOf(t)+' '+(CH.y+CH.h)+' L'+CH.x+' '+(CH.y+CH.h)+' Z',
      fill:paint('water'),opacity:0.30});
    el(c,'path',{d:d,fill:'none',stroke:'#0E6E7E','stroke-width':3.4,
      'stroke-linejoin':'round','stroke-linecap':'round'});
  }
  el(c,'circle',{cx:xOf(t),cy:yOf(T),r:6.5,fill:'#B23A2C',stroke:'#fff','stroke-width':2});
  $('.r-t').textContent=t.toFixed(1)+' min';
  $('.r-temp').textContent=T.toFixed(1).replace('-','−')+' ℃';
  $('.r-state').textContent=melt<=0?'固态（冰）':(melt>=1?'液态（水）':'固液共存（冰水混合物）');
  $('.r-melt').textContent=Math.round(melt*100)+'%';
  $('.scrub').value=t/CH.tmax*100;vxPaintSlider($('.scrub'));
  if(t>=ph.t2&&t<ph.t3)
    $('.concl').innerHTML='冰已全部熔化，继续吸热，水温开始上升。回看图像：<b>水平段</b>就是冰的熔化过程。';
  else if(melt>0&&melt<1)
    $('.concl').innerHTML='正在熔化：持续吸热，温度却保持 <b>0 ℃</b> 不变——热量用来破坏冰的内部结构。';
}
var playing=false,curT=0;
function setRunLabel(){
  $('.run').textContent=playing?'暂停加热':(curT>0&&curT<CH.tmax?'继续加热':'开始加热');
}
$('.run').onclick=function(){
  if(playing){playing=false;setRunLabel();return;}
  if(curT>=CH.tmax)curT=0;
  playing=true;setRunLabel();
  var last=null;
  function fr(ts){
    if(!playing)return;
    if(last===null)last=ts;
    if(!vxHeld())curT+=Math.min(64,ts-last)/1000*vxRate(1.6);
    last=ts;
    if(curT>=CH.tmax){curT=CH.tmax;draw(curT);playing=false;setRunLabel();
      var P=power(),ph=phases(P);
      $('.concl').innerHTML='结论：冰是晶体，有固定熔点 <b>0 ℃</b>；熔化时吸热但温度不变。'
        +'火力越大，平台越<b>短</b>（本次约 '+(ph.t2-ph.t1).toFixed(1)+' min），但平台温度始终是 0 ℃。';
      return;}
    draw(curT);requestAnimationFrame(fr);
  }
  requestAnimationFrame(fr);
};
$('.scrub').oninput=function(){playing=false;curT=+this.value/100*CH.tmax;
  draw(curT);setRunLabel();
  var ph=phases(power());
  if(curT>=ph.t3)$('.concl').innerHTML='结论：冰是晶体，有固定熔点 <b>0 ℃</b>；熔化时吸热但温度不变。'
    +'火力越大，平台越<b>短</b>（本次约 '+(ph.t2-ph.t1).toFixed(1)+' min），但平台温度始终是 0 ℃。';};
$('.reset').onclick=function(){playing=false;curT=0;draw(0);setRunLabel();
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
                '<button type="button" class="go slice">逐层水平切开看</button>'
                '<button type="button" class="reset">重置</button>')
    svg = '''<svg viewBox="0 0 960 400">
<rect width="960" height="400" fill="url(#contour-warmbg)"/>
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
/* marching squares 提取一条等高线（结果缓存：拖动/逐层切时不重复计算） */
var contourCache={};
function contourPath(level,eastH){
  var key=level+'|'+eastH;
  if(contourCache[key])return contourCache[key];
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
  contourCache[key]=d;
  return d;
}
var sliceLevel=null;
function draw(){
  var iv=+$('.interval').value,eastH=+$('.peak').value;
  $('.ival').textContent=iv+' m';$('.hval').textContent=eastH+' m';
  var g=$('.topo');g.innerHTML='';
  el(g,'rect',{x:50,y:54,width:520,height:312,rx:14,fill:'#FFFFFF',stroke:'#C9D8BE','stroke-width':2});
  for(var tk3=0;tk3<=10;tk3++){
    el(g,'line',{x1:56+tk3*50.8,y1:54,x2:56+tk3*50.8,y2:62,stroke:'#8FA97E','stroke-width':2});
    el(g,'line',{x1:50,y1:60+tk3*30,x2:58,y2:60+tk3*30,stroke:'#8FA97E','stroke-width':2});}
  el(g,'rect',{x:56,y:60,width:508,height:300,rx:12,fill:'#F3F7EC',stroke:'#D5E2C8'});
  el(g,'rect',{x:56,y:60,width:508,height:300,rx:12,fill:paint('grasshill'),opacity:0.20});
  el(g,'ellipse',{cx:196,cy:188,rx:96,ry:82,fill:'#fff',opacity:0.30});
  el(g,'ellipse',{cx:438,cy:222,rx:104,ry:86,fill:'#55763A',opacity:0.13});
  el(g,'rect',{x:56,y:60,width:508,height:300,rx:12,fill:'url(#'+VXUID+'-speck)',opacity:0.35});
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
  el(g,'path',{d:'M318 214 q-8 34 6 58 q12 24 2 52 q-6 18 4 30',fill:'none',
    stroke:'#4E8FB5','stroke-width':3.4,'stroke-dasharray':'8 5','stroke-linecap':'round',opacity:0.9});
  var rv=el(g,'text',{x:338,y:300,'font-size':13.5,fill:'#2A6BA8','font-weight':700,
    'paint-order':'stroke',stroke:'#F3F7EC','stroke-width':3});
  rv.textContent='河流（沿山谷）';
  el(g,'path',{d:'M532 118 L540 88 L548 118 L540 110 Z',fill:'#4B6472'});
  var na=el(g,'text',{x:540,y:82,'text-anchor':'middle','font-size':14,
    'font-weight':800,fill:'#4B6472'});na.textContent='N';
  el(g,'rect',{x:76,y:332,width:50,height:6,fill:'#4B6472'});
  el(g,'rect',{x:126,y:332,width:50,height:6,fill:'#fff',stroke:'#4B6472'});
  var sb=el(g,'text',{x:126,y:326,'text-anchor':'middle','font-size':12,fill:'#4B6472'});
  sb.textContent='0 —— 1 km';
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
  el(p,'path',{d:d+'L'+px(560)+' 348 L'+px(60)+' 348 Z',fill:paint('hill'),opacity:0.85});
  el(p,'path',{d:d+'L'+px(560)+' 348 L'+px(60)+' 348 Z',fill:'url(#'+VXUID+'-speck)'});
  el(p,'path',{d:d+'L'+px(560)+' 348 L'+px(60)+' 348 Z',fill:'url(#'+VXUID+'-hatch)',opacity:0.5});
  [0.42,0.68].forEach(function(fr){
    var dd='';
    for(var x2=60;x2<=560;x2+=10)dd+=(x2===60?'M':'L')+px(x2).toFixed(1)+' '
      +py(heightAt(x2,205,eastH)*fr).toFixed(1)+' ';
    el(p,'path',{d:dd,fill:'none',stroke:'#B08A62','stroke-width':1.6,opacity:0.65});});
  el(p,'path',{d:d,fill:'none',stroke:'#8A6B42','stroke-width':2.8});
  var pt=el(p,'text',{x:761,y:382,'text-anchor':'middle','font-size':13.5,fill:'#93A5AE'});
  pt.textContent='虚线 = 每隔一个等高距的水平切面';
  $('.r-lines').textContent=count+' 条（等高距 '+iv+' m）';
  $('.r-steep').textContent='密';
  $('.r-gentle').textContent='疏';
}
var queueContour=rafThrottle(draw);
$('.interval').oninput=function(){sliceLevel=null;
  $('.ival').textContent=this.value+' m';queueContour();};
$('.peak').oninput=function(){sliceLevel=null;
  $('.hval').textContent=this.value+' m';queueContour();};
var sliceTimer=null;
$('.reset').onclick=function(){
  if(sliceTimer)clearInterval(sliceTimer);sliceTimer=null;sliceLevel=null;
  $('.interval').value=100;$('.peak').value=620;
  $$('input[type=range]').forEach(vxPaintSlider);draw();
  $('.concl').innerHTML='西峰 760 m、东峰可调，两峰之间是鞍部。等高距越小，线越密、细节越多。';};
$('.slice').onclick=function(){
  var iv=+$('.interval').value,levels=[];
  for(var lv=iv;lv<760;lv+=iv)levels.push(lv);
  var i=0;
  if(sliceTimer)clearInterval(sliceTimer);
  $('.concl').innerHTML='用细线<b>水平</b>切开橡皮泥山：每一层的轮廓，就是一条等高线……';
  sliceTimer=setInterval(function(){
    if(vxHeld())return;               /* 暂停/离屏时冻结逐层切 */
    if(i>=levels.length){clearInterval(sliceTimer);sliceTimer=null;sliceLevel=null;draw();
      $('.concl').innerHTML='结论：同一条等高线上各点<b>海拔相同</b>；等高距相同（'+iv
        +' m）时，线越密坡越陡。把所有轮廓描到同一张纸上，就是等高线地形图。';
      return;}
    sliceLevel=levels[i];draw();
    $('.concl').innerHTML='第 '+(i+1)+' / '+levels.length+' 层：海拔 <b>'+levels[i]
      +' m</b> 的水平切面轮廓（红色），俯视与剖面同步高亮。';
    i++;
  },VXRM?130:650);
};
draw();
'''
    return _vx('contour', controls, svg, readout, script)


# ---- 4.2 土壤渗水性（2D）：等量土、等量水，只改变土壤质地 ----
def vx_permeability():
    controls = ('<span class="grp"><label>每组倒入水量 <b class="wval">50 mL</b>（三组相同）</label>'
                '<input type="range" class="water" min="20" max="80" step="10" value="50"></span>'
                '<button type="button" class="go run">同时倒水并计时</button>'
                '<button type="button" class="reset">重置</button>'
                '<span class="grp"><label>计时进度</label>'
                '<input type="range" class="scrub" min="0" max="60" step="0.5" value="0"></span>')
    svg = '''<svg viewBox="0 0 960 400">
<rect width="960" height="400" fill="url(#permeability-sky)"/>
<rect x="0" y="358" width="960" height="42" fill="url(#permeability-bench)"/>
<g><circle cx="906" cy="86" r="30" fill="#FFFFFF" stroke="#9FBCCB" stroke-width="3"/>
<rect x="896" y="44" width="20" height="12" rx="4" fill="url(#permeability-steel)" stroke="#7E8A92"/>
<path d="M906 86 L906 66 M906 86 L920 94" stroke="#B23A2C" stroke-width="3.4" stroke-linecap="round"/>
<g stroke="#93A5AE" stroke-width="2"><path d="M906 60 v6 M906 106 v6 M880 86 h6 M926 86 h6"/></g>
<text x="906" y="134" text-anchor="middle" font-size="12.5" fill="#5A7482">计时 60 s</text></g>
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
var SOILS=[{name:'砂土',col:'sand',grain:5.5,frac:0.86,tau:7},
           {name:'壤土',col:'soil',grain:3.6,frac:0.62,tau:18},
           {name:'黏土',col:'clay',grain:2.0,frac:0.34,tau:42}];
var XS=[200,480,760];
function seeded(s){return function(){s=(s*1103515245+12345)%2147483648;return s/2147483648;};}
/* 装置只建一次（铁架台、漏斗、土壤颗粒、量筒刻度），计时中只更新
   积水/水滴/量筒水位等动态节点，不再每帧整图重绘。 */
var dyn=[];
(function build(){
  var g=$('.setups');
  SOILS.forEach(function(s,i){
    var cx=XS[i];
    el(g,'ellipse',{cx:cx,cy:362,rx:118,ry:8,fill:'#22323B',opacity:0.12});
    var title=el(g,'text',{x:cx,y:44,'text-anchor':'middle','font-size':18,
      'font-weight':700,fill:'#4B6472'});
    title.textContent=s.name+'（50 g）';
    /* 铁架台：底座 + 立杆 + 夹持环 */
    el(g,'rect',{x:cx-118,y:350,width:52,height:10,rx:4,fill:paint('darkmetal')});
    el(g,'rect',{x:cx-96,y:64,width:7,height:290,fill:paint('metal'),stroke:'#7E8A92'});
    el(g,'rect',{x:cx-96,y:96,width:44,height:8,rx:4,fill:paint('darkmetal')});
    el(g,'ellipse',{cx:cx,cy:100,rx:72,ry:9,fill:'none',stroke:'#5A646E','stroke-width':4});
    /* 漏斗（玻璃） */
    el(g,'path',{d:'M'+(cx-96)+' 66 L'+(cx+96)+' 66 L'+(cx+16)+' 168 L'+(cx+16)
      +' 216 L'+(cx-16)+' 216 L'+(cx-16)+' 168 Z',fill:paint('glass'),
      stroke:'#9FBCCB','stroke-width':2.6});
    el(g,'ellipse',{cx:cx,cy:66,rx:96,ry:7,fill:'none',stroke:'#B9D2DC','stroke-width':3});
    el(g,'rect',{x:cx-19,y:196,width:38,height:9,rx:4,fill:paint('plastic'),stroke:'#B9CBD4'});
    /* 土壤层（颗粒大小示意质地）+ 纹理 */
    el(g,'path',{d:'M'+(cx-78)+' 88 L'+(cx+78)+' 88 L'+(cx+22)+' 160 L'+(cx-22)+' 160 Z',
      fill:paint(s.col),opacity:0.95});
    el(g,'path',{d:'M'+(cx-78)+' 88 L'+(cx+78)+' 88 L'+(cx+22)+' 160 L'+(cx-22)+' 160 Z',
      fill:'url(#'+VXUID+'-speck)'});
    var rnd=seeded(400+i*31);
    for(var k=0;k<30;k++){
      var gy=94+rnd()*58,half=74-(gy-88)*0.72;
      el(g,'circle',{cx:cx+(rnd()*2-1)*half,cy:gy,r:s.grain*(0.6+rnd()*0.7),
        fill:'#fff',opacity:0.26});
    }
    /* 滤纸/纱布层 */
    el(g,'path',{d:'M'+(cx-26)+' 152 L'+(cx+26)+' 152 L'+(cx+17)+' 170 L'+(cx-17)+' 170 Z',
      fill:'#FFFDF4',stroke:'#D9C9A3','stroke-width':1.4,opacity:0.95});
    el(g,'path',{d:'M'+(cx-84)+' 80 L'+(cx-30)+' 158',stroke:'#fff','stroke-width':9,
      opacity:0.35,'stroke-linecap':'round'});
    var pond=el(g,'rect',{x:cx-84,y:88,width:168,height:0,fill:paint('water'),opacity:0.85});
    var ripple=el(g,'ellipse',{cx:cx,cy:88,rx:0,ry:3,fill:'none',
      stroke:'#fff','stroke-width':2,opacity:0});
    var drops=[];
    for(var dI=0;dI<3;dI++){
      var dr=el(g,'path',{d:'M0 0 q6 9 6 13 a6 6 0 1 1 -12 0 q0-4 6-13z',
        fill:paint('waterdeep'),opacity:0});
      drops.push(dr);
    }
    /* 量筒 + 刻度 */
    el(g,'path',{d:'M'+(cx-44)+' 262 L'+(cx-44)+' 344 Q'+(cx-44)+' 356 '+(cx-32)
      +' 356 L'+(cx+32)+' 356 Q'+(cx+44)+' 356 '+(cx+44)+' 344 L'+(cx+44)+' 262',
      fill:paint('glass'),stroke:'#9FBCCB','stroke-width':2.6});
    for(var tk=0;tk<5;tk++){el(g,'line',{x1:cx+26,y1:282+tk*16,x2:cx+42,y2:282+tk*16,
      stroke:'#9FBCCB','stroke-width':1.8});
      if(tk%2===0){var ct=el(g,'text',{x:cx+22,y:286+tk*16,'text-anchor':'end',
        'font-size':11,fill:'#7A9BA8'});ct.textContent=(60-tk*20);}}
    var cml=el(g,'text',{x:cx+50,y:276,'font-size':11.5,fill:'#7A9BA8'});cml.textContent='mL';
    var water=el(g,'rect',{x:cx-40,y:352,width:80,height:0,fill:paint('water'),opacity:0.9});
    var men=el(g,'ellipse',{cx:cx,cy:352,rx:40,ry:4,fill:'#fff',opacity:0});
    el(g,'path',{d:'M'+(cx-34)+' 272 L'+(cx-34)+' 340',stroke:'#fff','stroke-width':7,
      opacity:0.4,'stroke-linecap':'round'});
    var vt=el(g,'text',{x:cx,y:378,'text-anchor':'middle','font-size':14.5,
      'font-weight':700,fill:'#0E6E7E'});
    vt.textContent='0.0 mL';
    dyn.push({pond:pond,ripple:ripple,drops:drops,water:water,men:men,vt:vt,cx:cx});
  });
})();
function outAt(s,t,poured){return poured*s.frac*(1-Math.exp(-t/s.tau));}
function draw(t,poured){
  SOILS.forEach(function(s,i){
    var d=dyn[i],out=outAt(s,t,poured);
    var remain=Math.max(0,poured-out);
    var pondH=poured>0?Math.min(20,remain/poured*20)*(t>0?1:0):0;
    d.pond.setAttribute('y',88-pondH);d.pond.setAttribute('height',pondH);
    d.ripple.setAttribute('cy',88-pondH);
    d.ripple.setAttribute('rx',pondH>1?30+22*Math.abs(Math.sin(t*2.2+i)):0);
    d.ripple.setAttribute('opacity',pondH>1?0.55:0);
    d.drops.forEach(function(dr,dI){
      var active=t>0&&out<poured*s.frac*0.985;
      if(!active){dr.setAttribute('opacity',0);return;}
      var ph=((t/(s.tau*0.32))+dI/3)%1;      /* 重力加速下落 + 拉长 */
      var y=218+Math.pow(ph,1.55)*42;
      dr.setAttribute('transform','translate('+d.cx+' '+y+') scale(1 '+(1+0.45*ph)+')');
      dr.setAttribute('opacity',0.9*(1-ph*0.35));
    });
    var h=out/80*82;
    d.water.setAttribute('y',352-h);d.water.setAttribute('height',h);
    d.men.setAttribute('cy',352-h);d.men.setAttribute('opacity',h>2?0.5:0);
    d.vt.textContent=out.toFixed(1)+' mL';
    $('.r-'+i).textContent=out.toFixed(1)+' mL';
  });
  $('.r-t').textContent=t.toFixed(0)+' s';
  $('.scrub').value=t;vxPaintSlider($('.scrub'));
}
function conclude(poured){
  var o=SOILS.map(function(s){return outAt(s,60,poured);});
  $('.concl').innerHTML='结论：1 分钟渗出砂土 <b>'+o[0].toFixed(1)+' mL</b> ＞ 壤土 <b>'
    +o[1].toFixed(1)+' mL</b> ＞ 黏土 <b>'+o[2].toFixed(1)+' mL</b>。'
    +'砂粒大、空隙大，渗水快但保水差；黏粒细，保水强但通气透水差；壤土居中，最宜种植。';
}
var running=false;
$('.water').oninput=function(){$('.wval').textContent=this.value+' mL';
  if(!running){draw(0,0);
    $('.concl').innerHTML='预测：同样倒 '+this.value+' mL 水，1 分钟后哪组渗出的水最多？';}};
function reset(){running=false;draw(0,0);
  $('.concl').innerHTML='预测：同样倒水，1 分钟后哪组渗出的水最多？';}
$('.reset').onclick=reset;
$('.scrub').oninput=function(){
  running=false;var t=+this.value,poured=+$('.water').value;
  draw(t,poured);
  if(t>=60)conclude(poured);
  else $('.concl').innerHTML=t<=0?'预测：同样倒水，1 分钟后哪组渗出的水最多？'
    :'第 '+t.toFixed(0)+' s：对比三组量筒水位与漏斗上方积水——谁渗得快、谁积得久？';
};
$('.run').onclick=function(){
  if(running)return;running=true;
  var poured=+$('.water').value,last=null,t=0;
  function fr(ts){
    if(!running)return;
    if(last===null)last=ts;
    if(!vxHeld())t+=Math.min(64,ts-last)/1000*vxRate(6);  /* 6 倍速，60 s 约 10 s 播完 */
    last=ts;
    if(t>=60){draw(60,poured);running=false;conclude(poured);return;}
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
                '<button type="button" class="go run">观察一周</button>'
                '<button type="button" class="reset">重置</button>')
    svg = '''<svg viewBox="0 0 960 400">
<rect width="960" height="400" fill="url(#moisture-warmbg)"/>
<circle cx="96" cy="66" r="26" fill="#FBE3A1"/><circle cx="96" cy="66" r="40" fill="#FBE3A1" opacity=".3"/>
<path d="M130 92 L560 300 L430 344 L96 120Z" fill="#FBE3A1" opacity=".16"/>
<rect x="0" y="356" width="960" height="44" fill="url(#moisture-bench)"/>
<g><path d="M118 356 L126 306 L178 306 L186 356 Z" fill="url(#moisture-steel)" stroke="#7E8A92" stroke-width="2"/>
<path d="M178 318 L226 292 L234 302 L188 332 Z" fill="url(#moisture-steel)" stroke="#7E8A92" stroke-width="2"/>
<ellipse cx="232" cy="297" rx="10" ry="6" fill="#5A646E" transform="rotate(28 232 297)"/>
<path d="M126 314 q-26 6-24 26" fill="none" stroke="#7E8A92" stroke-width="5"/>
<text x="152" y="378" text-anchor="middle" font-size="12.5" fill="#5A4630">量杯定量浇水</text></g>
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
var day=7,dispW=50,wTween=null,dayAnim=null;
function setWater(target){
  /* 浇水量目标值平滑追随：株高/叶色/仪表连续变化，不跳变 */
  if(wTween)wTween.cancel();
  wTween=tweenVal(dispW,target,480,function(v){dispW=v;draw();});
}
function growth(w){ /* 适量约 50 mL 最佳，过少缺水、过多缺氧 */
  return Math.exp(-Math.pow(w-52,2)/(2*34*34));
}
function draw(){
  var w=dispW;
  var g0=growth(w),g=g0*Math.min(1,day/7);
  var h=34+118*g;                       /* 株高像素 */
  var wilt=w<28?(28-w)/28:0;            /* 缺水萎蔫 */
  var soggy=w>82?(w-82)/38:0;           /* 过量积水 */
  var leafCol=wilt>0.4||soggy>0.5?'#B9A24A':(wilt>0.1||soggy>0.15?'#8FA94E':'#4E9A51');
  var soilCol=w<25?'#C9B18C':(w>85?'#5E4A36':'#8A6B52');
  var p=$('.pots');p.innerHTML='';
  var cx=400,soilY=252;
  /* 盆与土：陶盆渐变 + 盆沿 + 托盘 + 土面纹理/干裂/水光 */
  el(p,'ellipse',{cx:cx,cy:362,rx:132,ry:10,fill:'#22323B',opacity:0.14});
  el(p,'ellipse',{cx:cx,cy:356,rx:118,ry:13,fill:paint('terra'),stroke:'#9A4E33','stroke-width':2});
  el(p,'path',{d:'M'+(cx-118)+' '+soilY+' L'+(cx+118)+' '+soilY+' L'+(cx+92)
    +' 356 L'+(cx-92)+' 356 Z',fill:paint('terra'),stroke:'#9A4E33','stroke-width':2.4});
  el(p,'path',{d:'M'+(cx-118)+' '+soilY+' L'+(cx+118)+' '+soilY+' L'+(cx+92)
    +' 356 L'+(cx-92)+' 356 Z',fill:'url(#'+VXUID+'-speck)'});
  el(p,'path',{d:'M'+(cx-104)+' '+(soilY+34)+' L'+(cx+104)+' '+(soilY+34),
    stroke:'#9A4E33','stroke-width':3,opacity:0.5});
  el(p,'rect',{x:cx-126,y:soilY-16,width:252,height:22,rx:6,fill:paint('terra'),
    stroke:'#9A4E33','stroke-width':1.8});
  el(p,'ellipse',{cx:cx,cy:soilY-14,rx:112,ry:13,fill:soilCol});
  el(p,'ellipse',{cx:cx,cy:soilY-14,rx:112,ry:13,fill:'url(#'+VXUID+'-speck)'});
  if(wilt>0.15)el(p,'path',{d:'M'+(cx-78)+' '+(soilY-16)+' l22 5 l18-6 M'+(cx+18)
    +' '+(soilY-20)+' l24 6 l20-4 M'+(cx-30)+' '+(soilY-10)+' l26 4',
    stroke:'#7A5A3E','stroke-width':2,fill:'none',opacity:wilt*0.9});
  if(soggy>0)el(p,'ellipse',{cx:cx,cy:soilY-17,rx:96,ry:10,fill:'#7FB8D8',
    opacity:0.35+0.55*soggy});
  /* 根系（剖面示意，画在盆前半透明区） */
  var rootCol=soggy>0.45?'#6E5138':'#E8DCC2';
  for(var i=-2;i<=2;i++){
    el(p,'path',{d:'M'+cx+' '+(soilY-8)+' q '+(i*22)+' 34 '+(i*34)+' '+(62-Math.abs(i)*8),
      fill:'none',stroke:rootCol,'stroke-width':3.4,'stroke-linecap':'round',opacity:0.9});
    el(p,'path',{d:'M'+(cx+i*24)+' '+(soilY+30)+' q '+(i*10+8)+' 12 '+(i*14+14)+' 26',
      fill:'none',stroke:rootCol,'stroke-width':2,'stroke-linecap':'round',opacity:0.75});
  }
  /* 茎与叶 */
  var topY=soilY-14-h;
  var lean=wilt*26;
  el(p,'path',{d:'M'+cx+' '+(soilY-14)+' Q '+(cx+lean*0.4)+' '+(soilY-14-h*0.55)
    +' '+(cx+lean)+' '+topY,fill:'none',stroke:leafCol,'stroke-width':7,
    'stroke-linecap':'round'});
  el(p,'path',{d:'M'+(cx-2)+' '+(soilY-14)+' Q '+(cx+lean*0.4-2)+' '+(soilY-14-h*0.55)
    +' '+(cx+lean-2)+' '+topY,fill:'none',stroke:'#fff','stroke-width':2,
    opacity:0.35,'stroke-linecap':'round'});
  var droop=wilt*46+soggy*22;
  [[-1,0.92],[1,0.78],[-1,0.55],[1,0.38]].forEach(function(pr){
    var ly=soilY-14-h*pr[1],lx=cx+lean*pr[1];
    var ang=pr[0]*(38-droop);
    var lg=document.createElementNS(NS,'g');p.appendChild(lg);
    var leaf=el(lg,'path',{d:'M0 0 Q 34 -20 66 -6 Q 36 14 0 0 Z',fill:leafCol,opacity:0.94});
    el(lg,'path',{d:'M2 -1 Q 34 -8 62 -6',fill:'none',stroke:'#2C5A2E',
      'stroke-width':1.8,opacity:0.55});
    el(lg,'path',{d:'M18 -4 l8 -7 M34 -6 l8 -6 M18 -2 l9 6 M36 -4 l9 5',
      stroke:'#2C5A2E','stroke-width':1.2,opacity:0.4,fill:'none'});
    if(soggy>0.1||(w>=35&&w<=75))
      el(lg,'circle',{cx:44,cy:-9,r:3.2,fill:'#BFE3F2',opacity:0.9});
    lg.setAttribute('transform','translate('+lx+' '+ly+') rotate('
      +(pr[0]<0?180-ang:-ang)+') scale('+(0.75+0.45*g)+')');
  });
  el(p,'circle',{cx:cx+lean,cy:topY-4,r:9,fill:leafCol});
  /* 株高标尺（盆边直尺） */
  el(p,'rect',{x:cx+148,y:soilY-176,width:16,height:190,rx:3,fill:'#FFF6D8',stroke:'#D9C9A3'});
  for(var rk=0;rk<=9;rk++){
    el(p,'line',{x1:cx+148,y1:soilY-14-rk*18,x2:cx+(rk%5===0?162:157),
      y2:soilY-14-rk*18,stroke:'#8A7B52','stroke-width':1.5});
    if(rk%5===0){var rt=el(p,'text',{x:cx+170,y:soilY-10-rk*18,'font-size':11.5,fill:'#8A7B52'});
      rt.textContent=(rk*2)+' cm';}}
  /* 右侧仪表：水—气平衡 */
  var bx=640;
  el(p,'rect',{x:bx-22,y:66,width:356,height:258,rx:16,fill:'#FFFFFF',opacity:0.92,
    stroke:'#DCE8EE','stroke-width':1.8});
  var bt=el(p,'text',{x:bx+110,y:96,'text-anchor':'middle','font-size':16,
    'font-weight':700,fill:'#4B6472'});
  bt.textContent='土壤空隙里：水与空气';
  [['水分',Math.min(1,w/110),'#2A6BA8'],['空气（氧气）',Math.max(0.06,1-w/125),'#A9C6D8'],
   ['生长势',g0,'#2C8355']].forEach(function(row,i){
    var y=122+i*52;
    var lt=el(p,'text',{x:bx,y:y+6,'font-size':14.5,fill:'#4B6472'});
    lt.textContent=row[0];
    el(p,'rect',{x:bx+104,y:y-12,width:170,height:18,rx:9,fill:'#EEF5F8',
      stroke:'#DCE8EE'});
    el(p,'rect',{x:bx+104,y:y-12,width:170*clamp(row[1],0,1),height:18,rx:9,fill:row[2]});
    var pct=el(p,'text',{x:bx+284,y:y+6,'font-size':13.5,fill:'#4B6472',
      'font-variant-numeric':'tabular-nums'});
    pct.textContent=Math.round(clamp(row[1],0,1)*100)+'%';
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
$('.water').oninput=function(){day=7;
  $('.wval').textContent=this.value+' mL';setWater(+this.value);};
$$('[data-w]').forEach(function(b){b.onclick=function(){
  $('.water').value=b.dataset.w;vxPaintSlider($('.water'));
  $('.wval').textContent=b.dataset.w+' mL';day=7;setWater(+b.dataset.w);};});
$('.reset').onclick=function(){
  if(dayAnim)dayAnim.cancel();
  $('.water').value=50;vxPaintSlider($('.water'));
  $('.wval').textContent='50 mL';day=7;setWater(50);
  $('.concl').innerHTML='水越多长得越好吗？拖动浇水量，再点「观察一周」。';};
$('.run').onclick=function(){
  if(dayAnim)dayAnim.cancel();
  dispW=+$('.water').value;day=0;draw();
  dayAnim=anim(2400,function(p){
    day=p*7;draw();
    if(day<7)$('.concl').innerHTML='第 '+Math.max(1,Math.ceil(day))
      +' 天……每天同一时间观察叶片与株高（株高约 '+(6+9.5*growth(dispW)*day/7).toFixed(1)+' cm）。';
  },function(){day=7;draw();},function(p){return p;});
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
                '<button type="button" class="reset">重置</button>'
                '<span class="grp"><label>降雨进度</label>'
                '<input type="range" class="scrub" min="0" max="30" step="0.5" value="0"></span>')
    svg = '''<svg viewBox="0 0 960 400">
<rect width="960" height="400" fill="url(#erosion-sky)"/>
<ellipse cx="150" cy="52" rx="86" ry="24" fill="#DCE8EE"/><ellipse cx="480" cy="40" rx="110" ry="27" fill="#DCE8EE"/><ellipse cx="810" cy="52" rx="86" ry="24" fill="#DCE8EE"/>
<rect x="0" y="358" width="960" height="42" fill="url(#erosion-bench)"/>
<g><rect x="86" y="86" width="788" height="12" rx="6" fill="url(#erosion-steel)" stroke="#7E8A92"/>
<g fill="#5A646E"><circle cx="150" cy="104" r="4"/><circle cx="250" cy="104" r="4"/><circle cx="350" cy="104" r="4"/><circle cx="480" cy="104" r="4"/><circle cx="610" cy="104" r="4"/><circle cx="710" cy="104" r="4"/><circle cx="810" cy="104" r="4"/></g>
<text x="480" y="80" text-anchor="middle" font-size="13" fill="#5A7482">洒水横杆（两盘同高、同量）</text></g>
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
var sedRects=[],cupWaters=[],runoffs=[];
function totals(){
  var inten=+$('.rain').value,slope=+$('.slope').value;
  /* 模型：泥沙量 ∝ 雨强^1.6 × 坡度因子；草皮只剩约 18% */
  var bare=4.2*Math.pow(inten,1.6)*(0.45+slope/22);
  return [bare,bare*0.18];
}
function draw(){
  /* 静态坡面只在坡度/重置时重建；降雨中只更新泥沙/浑水/径流节点 */
  var slope=+$('.slope').value;
  $('.sval').textContent=slope+'°';
  $('.ival').textContent=['','小雨','中雨','暴雨'][+$('.rain').value];
  var g=$('.trays');g.innerHTML='';sedRects=[];cupWaters=[];runoffs=[];
  var drop=slope*2.1;
  [[250,false,'裸露坡面'],[710,true,'草皮覆盖']].forEach(function(cfg,idx){
    var cx=cfg[0],grass=cfg[1];
    var title=el(g,'text',{x:cx,y:118,'text-anchor':'middle','font-size':17,
      'font-weight':700,fill:grass?'#2C8355':'#B23A2C'});
    title.textContent=cfg[2];
    var x0=cx-150,x1=cx+150,y0=150,y1=150+drop;
    el(g,'ellipse',{cx:cx,cy:362,rx:168,ry:8,fill:'#22323B',opacity:0.12});
    /* 土层剖面：表土 + 心土 + 纹理，托盘金属边框 */
    el(g,'path',{d:'M'+x0+' '+y0+' L'+x1+' '+y1+' L'+x1+' '+(y1+44)+' L'+x0+' '+(y0+44)+' Z',
      fill:grass?paint('grasshill'):paint('soil'),stroke:'#8A6B42','stroke-width':2.2});
    el(g,'path',{d:'M'+x0+' '+(y0+16)+' L'+x1+' '+(y1+16)+' L'+x1+' '+(y1+44)
      +' L'+x0+' '+(y0+44)+' Z',fill:paint('clay'),opacity:0.85});
    el(g,'path',{d:'M'+x0+' '+y0+' L'+x1+' '+y1+' L'+x1+' '+(y1+44)+' L'+x0+' '+(y0+44)+' Z',
      fill:'url(#'+VXUID+'-speck)'});
    el(g,'path',{d:'M'+(x0-6)+' '+(y0-4)+' L'+x0+' '+(y0+48)+' L'+x1+' '+(y1+48)
      +' L'+(x1+6)+' '+(y1-4),fill:'none',stroke:paint('metal'),'stroke-width':5,
      'stroke-linejoin':'round'});
    if(grass){
      var rnd=seeded(777);
      for(var i=0;i<40;i++){
        var fx=x0+8+rnd()*284,fy=y0+(fx-x0)/300*drop;
        var hh=18+rnd()*14;
        el(g,'path',{d:'M'+fx+' '+fy+' q '+(rnd()*8-4)+' '+(-hh*0.6)+' '+(rnd()*12-6)+' '+(-hh),
          fill:'none',stroke:i%3?'#4E8A3E':'#7FA45A','stroke-width':3,'stroke-linecap':'round'});
        el(g,'path',{d:'M'+fx+' '+(fy+3)+' q '+(rnd()*6-3)+' 10 '+(rnd()*10-5)+' 20',
          fill:'none',stroke:'#E8DCC2','stroke-width':1.6,opacity:0.8});
      }
    }else{
      var rnd2=seeded(555);
      for(var j=0;j<8;j++){   /* 冲沟 */
        var gx=x0+24+rnd2()*250,gy=y0+(gx-x0)/300*drop;
        el(g,'path',{d:'M'+gx+' '+gy+' q 12 '+(drop*0.3)+' 26 '+(drop*0.62),
          fill:'none',stroke:'#7A5A3E','stroke-width':3.4,opacity:0.65,
          'stroke-linecap':'round'});
      }
      for(var st2=0;st2<10;st2++){
        var sx=x0+16+rnd2()*272,sy=y0+(sx-x0)/300*drop+4;
        el(g,'ellipse',{cx:sx,cy:sy,rx:4+rnd2()*5,ry:3+rnd2()*3,
          fill:paint('metal'),opacity:0.8});
      }
    }
    /* 坡脚径流（泥水）→ 收集杯 */
    var runoff=el(g,'path',{d:'M'+x1+' '+(y1+6)+' Q '+(x1+26)+' '+(y1+16)+' '+(x1+42)
      +' '+(y1+34),fill:'none',stroke:'#8A6B52','stroke-width':0,
      'stroke-linecap':'round',opacity:0});
    runoffs.push(runoff);
    el(g,'path',{d:'M'+(x1+8)+' '+(y1+18)+' L'+(x1+8)+' 344 Q'+(x1+8)+' 356 '
      +(x1+20)+' 356 L'+(x1+64)+' 356 Q'+(x1+76)+' 356 '+(x1+76)+' 344 L'+(x1+76)
      +' '+(y1+18),fill:paint('glass'),stroke:'#9FBCCB','stroke-width':2.6});
    var cupWater=el(g,'rect',{x:x1+12,y:352,width:60,height:0,fill:'#B9A888',opacity:0.55});
    cupWaters.push(cupWater);
    var sed=el(g,'rect',{x:x1+12,y:352,width:60,height:0,fill:paint('soil'),opacity:0.95});
    sedRects.push(sed);
    for(var ck=0;ck<4;ck++)el(g,'line',{x1:x1+58,y1:300+ck*16,x2:x1+74,y2:300+ck*16,
      stroke:'#9FBCCB','stroke-width':1.7});
    /* 坡度量角器 */
    el(g,'path',{d:'M'+(x0-2)+' '+(y0+44)+' A44 44 0 0 1 '+(x0+30)+' '+(y0+12),
      fill:'none',stroke:'#B97213','stroke-width':2.2,'stroke-dasharray':'4 3'});
    var angT=el(g,'text',{x:x0+16,y:y0+40,'font-size':13,'font-weight':700,fill:'#B97213'});
    angT.textContent=slope+'°';
    var wt=el(g,'text',{x:x1+42,y:376,'text-anchor':'middle','font-size':13.5,fill:'#93A5AE'});
    wt.textContent='收集杯';
  });
  updateSediment(0);
}
function updateSediment(p){
  sediment.forEach(function(v,idx){
    var sedH=Math.min(58,v*1.15);
    if(sedRects[idx]){
      sedRects[idx].setAttribute('y',352-sedH);
      sedRects[idx].setAttribute('height',sedH);
      var wh=sedH>0?Math.min(66,14+sedH*0.9):0;
      cupWaters[idx].setAttribute('y',352-wh);
      cupWaters[idx].setAttribute('height',wh);
      cupWaters[idx].setAttribute('opacity',idx===0?0.62:0.30);
      runoffs[idx].setAttribute('stroke-width',p>0?(idx===0?7:3.4)*Math.min(1,p*3):0);
      runoffs[idx].setAttribute('opacity',p>0&&p<1?0.85:0);
    }
  });
  $('.r-bare').textContent=sediment[0].toFixed(1)+' g';
  $('.r-grass').textContent=sediment[1].toFixed(1)+' g';
}
function conclude(){
  var tt=totals();
  $('.concl').innerHTML='结论：裸露坡面冲走泥沙 <b>'+tt[0].toFixed(1)+' g</b>，草皮坡面只有 <b>'
    +tt[1].toFixed(1)+' g</b>。植被截留雨水、减缓流速、根系固土，显著减少水土流失；'
    +'雨越大、坡越陡，流失越严重（泥沙量为模型示意）。';
}
var raining=false;
function reset(){sediment=[0,0];raining=false;$('.rain-g').innerHTML='';
  $('.scrub').value=0;vxPaintSlider($('.scrub'));
  $('.concl').innerHTML='预测：同样的雨，哪一盘流出的水更浑、泥沙更多？';draw();
  $('.r-bare').textContent='—';$('.r-grass').textContent='—';}
$('.reset').onclick=reset;
var queueEro=rafThrottle(draw);
$('.slope').oninput=function(){$('.sval').textContent=this.value+'°';
  if(!raining)queueEro();};
$('.rain').oninput=function(){
  $('.ival').textContent=['','小雨','中雨','暴雨'][+this.value];};
$('.scrub').oninput=function(){
  raining=false;$('.rain-g').innerHTML='';
  var t=+this.value,tt=totals(),p=t/30;
  sediment=[tt[0]*p,tt[1]*p];updateSediment(p>=1?1:p);
  if(t>=30)conclude();
  else $('.concl').innerHTML=t<=0?'预测：同样的雨，哪一盘流出的水更浑、泥沙更多？'
    :'降雨第 '+t.toFixed(0)+' s：裸露坡面径流更浑、泥沙沉积更快。';
};
$('.run').onclick=function(){
  if(raining)return;raining=true;sediment=[0,0];draw();
  var inten=+$('.rain').value,tt=totals();
  var rg=$('.rain-g');rg.innerHTML='';
  var drops=[],rnd=seeded(31);
  for(var i=0;i<inten*26;i++){
    var l=el(rg,'line',{stroke:'#4E8FB5','stroke-width':2.2,opacity:0.75,
      'stroke-linecap':'round'});
    drops.push({el:l,x:70+rnd()*820,y:rnd()*130,v:230+rnd()*140});
  }
  var p=0,last=null,dur=VXRM?420:2600;
  function fr(ts){
    if(!raining)return;
    if(last===null)last=ts;
    var dt=Math.min(64,ts-last);last=ts;
    if(!vxHeld()){
      p=Math.min(1,p+dt/dur);
      drops.forEach(function(d){
        d.y+=d.v*dt/1000;if(d.y>196){d.y=18+rnd()*30;d.x=70+rnd()*820;}
        d.el.setAttribute('x1',d.x);d.el.setAttribute('y1',d.y);
        d.el.setAttribute('x2',d.x-4-inten);d.el.setAttribute('y2',d.y+13+inten*3);
      });
      sediment=[tt[0]*p,tt[1]*p];updateSediment(p);
      $('.scrub').value=p*30;vxPaintSlider($('.scrub'));
    }
    if(p<1)requestAnimationFrame(fr);
    else{rg.innerHTML='';raining=false;updateSediment(1);conclude();}
  }
  requestAnimationFrame(fr);
};
draw();
$('.r-bare').textContent='—';$('.r-grass').textContent='—';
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
                  '<button type="button" class="go run">切片并打印</button>'
                  '<span class="grp"><label>打印进度</label>'
                  '<input type="range" class="scrub" min="0" max="100" step="0.5" value="0"></span>'
                  '<button type="button" class="reset">重置</button>')
    svg = '''<svg viewBox="0 0 960 400">
<rect width="960" height="400" fill="url(#nameplate-sky)"/>
<rect x="0" y="348" width="960" height="52" fill="url(#nameplate-bench)"/>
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
var builtKey='',dyn={};
function buildScene(est,name){
  /* 机架/料盘/姓名牌只在层高或文字变化时重建；打印中只更新
     裁剪高度、龙门/喷头 transform、进度条（无逐帧整图重绘）。 */
  var g=$('.printer');g.innerHTML='';
  el(g,'ellipse',{cx:480,cy:354,rx:360,ry:9,fill:'#22323B',opacity:0.12});
  /* 料盘 + PLA 耗材丝 */
  el(g,'circle',{cx:84,cy:104,r:44,fill:paint('darkmetal'),filter:'url(#'+VXUID+'-soft2)'});
  [36,29,22].forEach(function(r){
    el(g,'circle',{cx:84,cy:104,r:r,fill:'none',stroke:'#2A9DB8','stroke-width':4,opacity:0.85});});
  el(g,'circle',{cx:84,cy:104,r:9,fill:paint('metal'),stroke:'#7E8A92'});
  var spoolLab=el(g,'text',{x:84,y:166,'text-anchor':'middle','font-size':13,fill:'#4B6472'});
  spoolLab.textContent='PLA 料盘';
  dyn.filament=el(g,'path',{d:'',fill:'none',stroke:'#2A9DB8','stroke-width':3,opacity:0.85});
  /* 机身围框 + 热床网格 */
  el(g,'rect',{x:138,y:44,width:684,height:302,rx:16,fill:'none',
    stroke:paint('darkmetal'),'stroke-width':7,opacity:0.9});
  el(g,'rect',{x:190,y:318,width:580,height:14,rx:4,fill:paint('screen')});
  for(var bg3=0;bg3<12;bg3++)el(g,'line',{x1:214+bg3*48,y1:318,x2:214+bg3*48,y2:332,
    stroke:'#3E5A6B','stroke-width':2});
  /* 机架：立柱、横梁、丝杆、底座 */
  el(g,'rect',{x:150,y:70,width:16,height:262,fill:paint('darkmetal')});
  el(g,'rect',{x:794,y:70,width:16,height:262,fill:paint('darkmetal')});
  el(g,'rect',{x:150,y:56,width:660,height:16,fill:paint('darkmetal')});
  el(g,'line',{x1:186,y1:76,x2:186,y2:326,stroke:'#9AA0A6','stroke-width':4,
    'stroke-dasharray':'5 4'});
  el(g,'line',{x1:774,y1:76,x2:774,y2:326,stroke:'#9AA0A6','stroke-width':4,
    'stroke-dasharray':'5 4'});
  [[158,64],[802,64],[158,322],[802,322]].forEach(function(bp){
    el(g,'circle',{cx:bp[0],cy:bp[1],r:4,fill:paint('metal'),stroke:'#7E8A92'});});
  el(g,'rect',{x:120,y:330,width:720,height:16,rx:5,fill:paint('darkmetal')});
  el(g,'rect',{x:120,y:330,width:720,height:16,fill:'url(#'+VXUID+'-grid)'});
  /* 控制屏 */
  el(g,'rect',{x:822,y:234,width:112,height:74,rx:11,fill:paint('rubber')});
  el(g,'rect',{x:826,y:238,width:104,height:66,rx:9,fill:paint('screen')});
  el(g,'circle',{cx:878,cy:318,r:9,fill:paint('steel'),stroke:'#7E8A92'});
  dyn.screen=el(g,'text',{x:878,y:268,'text-anchor':'middle','font-size':19,
    'font-weight':800,fill:'#7FE3F2','font-variant-numeric':'tabular-nums'});
  dyn.screen.textContent='0%';
  var scrLab=el(g,'text',{x:878,y:292,'text-anchor':'middle','font-size':12,fill:'#B9CBD4'});
  scrLab.textContent='打印进度';
  /* 姓名牌：整块绘制 + clip 按进度逐层露出，侧面层纹间距随层高 */
  var plateW=430,plateH=92,px=480-plateW/2,baseY=330;
  dyn.plate={w:plateW,h:plateH,x:px,baseY:baseY};
  var clip=document.createElementNS(NS,'clipPath');
  clip.setAttribute('id',VXUID+'-plateclip');
  dyn.clipRect=document.createElementNS(NS,'rect');
  dyn.clipRect.setAttribute('x',px-4);dyn.clipRect.setAttribute('width',plateW+8);
  dyn.clipRect.setAttribute('y',baseY);dyn.clipRect.setAttribute('height',0);
  clip.appendChild(dyn.clipRect);g.appendChild(clip);
  var plateG=document.createElementNS(NS,'g');
  plateG.setAttribute('clip-path','url(#'+VXUID+'-plateclip)');g.appendChild(plateG);
  el(plateG,'rect',{x:px,y:baseY-plateH,width:plateW,height:plateH,rx:10,
    fill:paint('plate'),stroke:'#1E7A90','stroke-width':2.4});
  var step=plateH/est.layers;
  for(var y=baseY-step;y>baseY-plateH+2;y-=step)
    el(plateG,'line',{x1:px+4,y1:y,x2:px+plateW-4,y2:y,stroke:'#1E7A90',
      'stroke-width':1.1,opacity:0.55});
  el(plateG,'rect',{x:px,y:baseY-plateH,width:plateW,height:16,rx:8,fill:'#fff',opacity:0.22});
  dyn.plateText=el(plateG,'text',{x:482,y:baseY-plateH/2+19,'text-anchor':'middle',
    'font-size':46,'font-weight':800,fill:'#155E70',opacity:0,'letter-spacing':8});
  dyn.plateText.textContent=name;
  var plateText2=el(plateG,'text',{x:480,y:baseY-plateH/2+17,'text-anchor':'middle',
    'font-size':46,'font-weight':800,fill:'#fff',opacity:0,'letter-spacing':8});
  plateText2.textContent=name;dyn.plateText2=plateText2;
  /* 龙门 + 喷头（transform 驱动） */
  dyn.gantry=document.createElementNS(NS,'g');g.appendChild(dyn.gantry);
  el(dyn.gantry,'rect',{x:166,y:-8,width:628,height:14,fill:paint('darkmetal')});
  dyn.head=document.createElementNS(NS,'g');dyn.gantry.appendChild(dyn.head);
  el(dyn.head,'rect',{x:-24,y:-22,width:48,height:44,rx:8,fill:paint('sphereO'),
    stroke:'#B5521A','stroke-width':2,filter:'url(#'+VXUID+'-soft2)'});
  el(dyn.head,'circle',{cx:0,cy:-8,r:9,fill:'#22323B'});
  el(dyn.head,'path',{d:'M-9 22 L9 22 L0 38 Z',fill:paint('brass'),stroke:'#9A7A2E'});
  dyn.glow=el(dyn.head,'circle',{cx:0,cy:40,r:7,fill:'#F5B921',opacity:0});
  dyn.strand=el(g,'line',{stroke:'#2A9DB8','stroke-width':3.4,'stroke-linecap':'round',opacity:0});
  dyn.status=el(g,'text',{x:480,y:104,'text-anchor':'middle','font-size':15.5,fill:'#4B6472'});
  /* 进度条 */
  el(g,'rect',{x:330,y:362,width:300,height:10,rx:5,fill:'#DCE8EE'});
  dyn.progBar=el(g,'rect',{x:330,y:362,width:0,height:10,rx:5,fill:paint('plate')});
}
function draw(progress){
  var est=estimate(),name=$('.name').value||'姓名';
  var key=est.layers+'|'+name;
  if(key!==builtKey){builtKey=key;buildScene(est,name);}
  var pl=dyn.plate,doneH=pl.h*progress;
  dyn.clipRect.setAttribute('y',pl.baseY-doneH);
  dyn.clipRect.setAttribute('height',doneH);
  var textOp=clamp((progress-0.55)/0.4,0,1);
  dyn.plateText.setAttribute('opacity',textOp*0.85);
  dyn.plateText2.setAttribute('opacity',textOp);
  var nozzleY=pl.baseY-doneH-34;
  var sweep=progress>=1?0.5:(0.5+0.46*Math.sin(progress*est.layers*Math.PI*2));
  var nx=pl.x+pl.w*sweep;
  dyn.gantry.setAttribute('transform','translate(0 '+(nozzleY-8)+')');
  dyn.head.setAttribute('transform','translate('+nx+' 0)');
  dyn.filament.setAttribute('d','M118 82 Q '+(240+nx*0.35)+' 40 '+nx+' '+(nozzleY-32));
  var printingNow=progress>0&&progress<1;
  dyn.glow.setAttribute('opacity',printingNow?0.55+0.3*Math.sin(performance.now()/120):0);
  dyn.strand.setAttribute('opacity',printingNow?1:0);
  dyn.strand.setAttribute('x1',nx);dyn.strand.setAttribute('x2',nx);
  dyn.strand.setAttribute('y1',nozzleY+30);dyn.strand.setAttribute('y2',pl.baseY-doneH);
  dyn.status.textContent=progress<=0?'切片预览：逐层堆积成型'
    :(progress>=1?'打印完成，取下后去除毛边、测量尺寸'
      :'正在打印第 '+Math.max(1,Math.ceil(progress*est.layers))+' / '+est.layers+' 层');
  dyn.progBar.setAttribute('width',300*progress);
  dyn.screen.textContent=Math.round(progress*100)+'%';
  $('.scrub').value=progress*100;vxPaintSlider($('.scrub'));
}
var printing=false,printAnim=null;
$('.run').onclick=function(){
  if(printing)return;printing=true;
  var est=estimate();
  printAnim=anim(3400,function(p){draw(p);},function(){
    printing=false;draw(1);
    $('.concl').innerHTML='结论：层高 '+est.lh+' mm → '+est.layers+' 层，约 '
      +est.minutes.toFixed(0)+' 分钟、耗材 '+est.grams.toFixed(1)+' g。'
      +'层高越小表面越细腻但耗时越长；填充率越高越结实但更费料费时——工程要在'
      +'<b>质量、时间、成本</b>之间权衡（估算为模型示意）。';
  },function(p){return p;});
};
$('.scrub').oninput=function(){
  if(printAnim)printAnim.cancel();printing=false;
  draw(+this.value/100);
  if(+this.value>=100){var est=estimate();
    $('.concl').innerHTML='结论：层高 '+est.lh+' mm → '+est.layers+' 层，约 '
      +est.minutes.toFixed(0)+' 分钟、耗材 '+est.grams.toFixed(1)+' g。'
      +'层高越小表面越细腻但耗时越长；填充率越高越结实但更费料费时——工程要在'
      +'<b>质量、时间、成本</b>之间权衡（估算为模型示意）。';}
};
$('.reset').onclick=function(){
  if(printAnim)printAnim.cancel();printing=false;
  $('.name').value='小明';$('.fill').value=15;
  $$('[data-seg="layer"] button').forEach(function(x,i){x.classList.toggle('on',i===1);});
  $$('input[type=range]').forEach(vxPaintSlider);draw(0);
  $('.concl').innerHTML='改一改层高和填充率，看看「质量—时间—用料」怎样互相牵制。';};
var queuePlate=rafThrottle(function(){draw(0);});
$('.fill').oninput=function(){$('.fval').textContent=this.value+'%';queuePlate();};
$('.name').oninput=queuePlate;
$$('[data-seg="layer"] button').forEach(function(b){b.onclick=function(){
  $$('[data-seg="layer"] button').forEach(function(x){x.classList.toggle('on',x===b);});
  draw(0);};});
draw(0);
'''
    return _vx('nameplate', controls, svg, readout, script)
