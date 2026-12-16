# -*- coding: utf-8 -*-
"""五章封面 assets/covers/ch1-5.jpg：实物照片（Wikimedia Commons 自由授权）统一加工。

每张封面 = 一张实拍照片，经裁切（3:2 焦点构图）、调色（饱和/对比/锐化）、
科学蓝-纸面风格叠层（底部青蓝渐变、暗角、内框线、章色标）后，
以 2400x1600 超采样渲染再降采样到 1200x800，JPEG quality=92 输出。
封面本身无文字；出处与授权见下表（CC BY / CC BY-SA 要求署名并注明改动，
改动即上述裁切/调色/叠层；BY-SA 封面再分发须沿用相同或兼容许可）。

来源（2026-12-16 经 Commons API 核对授权后下载至 tools/cover_src/ 缓存，
输出图为本地文件，不热链）：
  ch1 生物生殖  “Peach flowers 21 March 2022.jpg”  Terragio67          CC BY-SA 4.0
      https://commons.wikimedia.org/wiki/File:Peach_flowers_21_March_2022.jpg
  ch2 微观结构  “Common-salt.jpg”（食盐晶体微距）  Edal Anton Lefterov  CC BY-SA 3.0
      https://commons.wikimedia.org/wiki/File:Common-salt.jpg
  ch3 物质特性  “Simple balance scales-02.jpg”（双盘天平全景，左右秤盘与横梁完整入画） Lilly M  CC BY-SA 3.0
      https://commons.wikimedia.org/wiki/File:Simple_balance_scales-02.jpg
  ch4 大地      “Grand Canyon 20060612.jpg”（地层） Rigel              CC BY-SA 3.0
      https://commons.wikimedia.org/wiki/File:Grand_Canyon_20060612.jpg
  ch5 制造工程  “ITMO 3D Print.jpg”（3D 打印机）    ITMO University     CC BY-SA 4.0
      https://commons.wikimedia.org/wiki/File:ITMO_3D_Print.jpg

用法：python3 tools/make_covers.py [--force]   # --force 重新下载原图
缓存命中时不联网；首次运行经 Commons API 校验授权与预期一致才下载，
授权不符直接报错停下，避免误用未授权图片。
"""
import json
import os
import sys
import urllib.parse
import urllib.request

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), 'assets', 'covers')
CACHE = os.path.join(HERE, 'cover_src')
W, H = 1200, 800          # 输出尺寸
SS = 2                    # 超采样倍率（2400x1600 渲染后降采样，边缘更干净）
API = 'https://commons.wikimedia.org/w/api.php'
UA = {'User-Agent': 'lishi-science7b-cover-tool/1.0 (educational courseware)'}

# 章色与 decks/figbase.py 配色一致：RED / BLUE / AMBER / AMBER / PURPLE
CHAPTERS = [
    # key, Commons 文件名, 作者, 预期授权, 焦点(fx, fy), 缩放, 章色, 调色(color, contrast, bright, sharp)
    ('ch1', 'Peach flowers 21 March 2022.jpg', 'Terragio67', 'CC BY-SA 4.0',
     (0.50, 0.42), 1.00, (178, 58, 44), (1.12, 1.05, 1.02, 1.25)),
    ('ch2', 'Common-salt.jpg', 'Edal Anton Lefterov', 'CC BY-SA 3.0',
     (0.50, 0.50), 1.04, (42, 107, 168), (1.05, 1.10, 1.04, 1.35)),
    ('ch3', 'Simple balance scales-02.jpg', 'Lilly M', 'CC BY-SA 3.0',
     (0.50, 0.48), 1.00, (185, 114, 19), (1.06, 1.07, 1.01, 1.30)),
    ('ch4', 'Grand Canyon 20060612.jpg', 'Rigel', 'CC BY-SA 3.0',
     (0.50, 0.60), 1.24, (185, 114, 19), (1.14, 1.06, 1.02, 1.25)),
    ('ch5', 'ITMO 3D Print.jpg', 'ITMO University', 'CC BY-SA 4.0',
     (0.37, 0.54), 1.28, (91, 79, 158), (1.10, 1.06, 1.01, 1.30)),
]

TEAL = (14, 110, 126)     # figbase TEAL #0E6E7E
PAPER = (255, 253, 248)   # figbase PAPER #FFFDF8
INK = (34, 50, 59)        # figbase INK #22323B


def _get(req, tries=3):
    """带重试的 GET（Commons 偶发断连）。"""
    import time
    for i in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read()
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(2 * (i + 1))


def fetch(title, expect_license, cache_path, force=False):
    """经 Commons API 核授权后下载 2400px 宽版本到缓存；缓存命中直接用。"""
    if os.path.exists(cache_path) and not force:
        return cache_path
    q = urllib.parse.urlencode({
        'action': 'query', 'format': 'json', 'prop': 'imageinfo',
        'iiprop': 'url|extmetadata', 'iiurlwidth': '2400',
        'titles': 'File:' + title})
    req = urllib.request.Request(API + '?' + q, headers=UA)
    data = json.loads(_get(req))
    page = next(iter(data['query']['pages'].values()))
    info = page['imageinfo'][0]
    lic = info['extmetadata']['LicenseShortName']['value']
    if lic != expect_license:
        raise SystemExit(f'授权不符，停下：{title} 预期 {expect_license}，实际 {lic}')
    url = info.get('thumburl') or info['url']
    blob = _get(urllib.request.Request(url, headers=UA))
    os.makedirs(CACHE, exist_ok=True)
    with open(cache_path, 'wb') as f:
        f.write(blob)
    print(f'  下载 {title} [{lic}] {len(blob)} bytes')
    return cache_path


def cover_crop(img, fx, fy, zoom):
    """按焦点 (fx, fy) 与缩放裁出 3:2 画面并放大到超采样尺寸。"""
    tw, th = W * SS, H * SS
    scale = max(tw / img.width, th / img.height) * zoom
    cw, ch = tw / scale, th / scale
    x0 = min(max(img.width * fx - cw / 2, 0), img.width - cw)
    y0 = min(max(img.height * fy - ch / 2, 0), img.height - ch)
    box = (round(x0), round(y0), round(x0 + cw), round(y0 + ch))
    return img.crop(box).resize((tw, th), Image.LANCZOS)


def _alpha_gradient(size, top_alpha, bottom_alpha):
    """竖直 alpha 渐变蒙版（top_alpha -> bottom_alpha）。"""
    g = Image.linear_gradient('L').resize(size)
    if bottom_alpha < top_alpha:  # 反向：上浓下淡
        g = ImageOps.invert(g)
        lo, hi = bottom_alpha, top_alpha
    else:
        lo, hi = top_alpha, bottom_alpha
    return g.point(lambda v: round(lo + (hi - lo) * v / 255))


def style(img, accent):
    """统一风格叠层：科学蓝染色、底部青蓝渐变、顶部纸光、暗角、内框、章色标。"""
    img = Image.blend(img, Image.new('RGB', img.size, TEAL), 0.03)
    # 底部青蓝渐变（压暗下沿，托住卡片标题区）+ 顶部纸面微光
    for color, a_top, a_bot in ((TEAL, 0, 82), (PAPER, 30, 0)):
        layer = Image.new('RGB', img.size, color)
        img = Image.composite(layer, img, _alpha_gradient(img.size, a_top, a_bot))
    # 暗角：椭圆蒙版模糊后反相，边缘压向 INK
    mask = Image.new('L', img.size, 0)
    ImageDraw.Draw(mask).ellipse(
        [-img.width * 0.18, -img.height * 0.28, img.width * 1.18, img.height * 1.28],
        fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(180 * SS // 2))
    img = Image.composite(img, Image.new('RGB', img.size, INK),
                          mask.point(lambda v: round(105 + 150 * v / 255)))
    # 内框细线 + 左下章色标（无文字，五章一致）
    # 章色标须避开 object-fit:cover 的侧裁区：封面框最窄约 640x620，
    # 1200x800 图左右各裁约 187px，故胶囊左缘内移到 204px（原 96px 被裁）。
    d = ImageDraw.Draw(img, 'RGBA')
    m = 26 * SS
    d.rectangle([m, m, img.width - m, img.height - m],
                outline=PAPER + (110,), width=3 * SS // 2)
    bx, by = 204 * SS, img.height - 118 * SS
    d.rounded_rectangle([bx, by, bx + 118 * SS, by + 13 * SS], 6 * SS,
                        fill=accent + (235,))
    d.ellipse([bx + 132 * SS, by, bx + 145 * SS, by + 13 * SS],
              fill=PAPER + (235,))
    return img


def make(ch, force=False):
    key, title, author, lic, (fx, fy), zoom, accent, grade = ch
    src = fetch(title, lic, os.path.join(CACHE, key + '.jpg'), force)
    img = ImageOps.exif_transpose(Image.open(src)).convert('RGB')
    img = cover_crop(img, fx, fy, zoom)
    for enhancer, factor in zip(
            (ImageEnhance.Color, ImageEnhance.Contrast,
             ImageEnhance.Brightness, ImageEnhance.Sharpness), grade):
        img = enhancer(img).enhance(factor)
    img = style(img, accent).resize((W, H), Image.LANCZOS)
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, key + '.jpg')
    img.save(path, quality=92, subsampling=1, optimize=True, progressive=True)
    print(f'OK {path} {img.width}x{img.height} {os.path.getsize(path)} bytes'
          f'  <- {title} / {author} / {lic}（裁切+调色+叠层）')
    return path


if __name__ == '__main__':
    force = '--force' in sys.argv
    for chapter in CHAPTERS:
        make(chapter, force)
