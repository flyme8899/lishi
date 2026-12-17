#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""geo7b 动画模块 A 真实地形底图生成器（asia_profile / monsoon /
japan_subduction / malacca）。

方法沿用 tools/make_real_a.py 的流水线：Natural Earth 50m 国界/河流/湖泊
（公有领域）+ Terrarium 高程瓦片（AWS Open Data，s3.amazonaws.com/
elevation-tiles-prod）做山体阴影 + 分层设色，真实海岸线/水系。
与 make_real_a.py 的区别：底图不烘焙任何文字/标注，标注全部在
anims_a.py 的 SVG 覆盖层里；底图按 plain lon/lat 等距圆柱
（equirectangular）渲染，覆盖层用同一线性投影定位。

画布 1600x1000（SVG viewBox 800x500 的 2 倍），输出
assets/base_a_<module>.jpg（quality 82）。

各模块地图范围与地图矩形（SVG 坐标，x/y/w/h）——与 anims_a.py 中
注释的投影公式必须一致：
  asia_profile    extent lon 40..150, lat 7..70
                  map rect (158, 0, 484, 352)；下方 352..500 为
                  30N 剖面纸面背景（剖面折线在 SVG 中由本脚本
                  --coords 打印的 DEM 采样点绘制）
  monsoon         extent lon 58..150, lat -6..54
                  map rect (0, 0, 800, 500) 全幅
  japan_subduction extent lon 126..149, lat 29.5..46.5
                  map rect (238, 0, 324, 322)；下方 322..500 为
                  俯冲剖面的地层色背景（剖面几何在 SVG 中绘制）
  malacca         extent lon 92..112, lat -4..9
                  map rect (0, 0, 800, 500) 全幅

投影（线性）：x = rect_x + (lon-lon0)/(lon1-lon0)*rect_w
              y = rect_y + (lat1-lat)/(lat1-lat0)*rect_h

缓存：/tmp/geo7b-bases-a（NE geojson + DEM 瓦片），缺失时自动下载。
用法：python3 tools/make_bases_a.py [--coords]
  --coords 只打印覆盖层关键点坐标与 30N 剖面采样点，不重绘底图。
"""
import json
import math
import os
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "..", "assets")
CACHE = "/tmp/geo7b-bases-a"
DATA = os.path.join(CACHE, "data")
TILES = os.path.join(DATA, "tiles")
os.makedirs(TILES, exist_ok=True)

W, H = 1600, 1000  # 底图像素 = SVG 800x500 的 2 倍
S = 2.0            # SVG -> 底图像素倍率

# module -> (extent(lon0,lon1,lat0,lat1), map rect in SVG coords, DEM zoom)
MODULES = {
    "asia_profile":     ((40.0, 150.0, 7.0, 70.0),   (158, 0, 484, 352), 5),
    "monsoon":          ((58.0, 150.0, -6.0, 54.0),  (0, 0, 800, 500),   6),
    "japan_subduction": ((126.0, 149.0, 29.5, 46.5), (238, 0, 324, 322), 7),
    "malacca":          ((92.0, 112.0, -4.0, 9.0),   (0, 0, 800, 500),   7),
}


def project(module, lon, lat):
    """lon/lat -> SVG 坐标（与 anims_a.py 覆盖层共用同一公式）。"""
    (lon0, lon1, lat0, lat1), (rx, ry, rw, rh), _ = MODULES[module]
    return (rx + (lon - lon0) / (lon1 - lon0) * rw,
            ry + (lat1 - lat) / (lat1 - lat0) * rh)


# ------------------------------------------------------------------ 数据下载
NE_FILES = ["ne_50m_admin_0_countries", "ne_50m_rivers_lake_centerlines",
            "ne_50m_lakes"]
NE_URL = ("https://raw.githubusercontent.com/nvkelso/natural-earth-vector/"
          "master/geojson/{}.geojson")


def ensure_ne():
    for name in NE_FILES:
        p = os.path.join(DATA, name + ".geojson")
        if os.path.exists(p) and os.path.getsize(p) > 10000:
            continue
        print("download", name)
        req = urllib.request.Request(
            NE_URL.format(name), headers={"User-Agent": "geo7b-courseware"})
        with urllib.request.urlopen(req, timeout=120) as r:
            open(p, "wb").write(r.read())


def load_ne(name):
    with open(os.path.join(DATA, name + ".geojson"), encoding="utf-8") as fh:
        return json.load(fh)["features"]


def rings(geom):
    t, c = geom["type"], geom["coordinates"]
    if t == "Polygon":
        return c
    if t == "MultiPolygon":
        return [r for poly in c for r in poly]
    return []


def lines(geom):
    t, c = geom["type"], geom["coordinates"]
    if t == "LineString":
        return [c]
    if t == "MultiLineString":
        return c
    return []


def bbox_ok(coords, ext, pad=2.0):
    xs = [p[0] for p in coords]
    ys = [p[1] for p in coords]
    return (max(xs) >= ext[0] - pad and min(xs) <= ext[1] + pad
            and max(ys) >= ext[2] - pad and min(ys) <= ext[3] + pad)


# ------------------------------------------------------------------ DEM
def merc_x(lon, z):
    return (lon + 180) / 360 * 2 ** z


def merc_y(lat, z):
    lat = max(min(lat, 85), -85)
    return (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * 2 ** z


def fetch_tile(job):
    z, x, y = job
    p = os.path.join(TILES, f"{z}_{x}_{y}.png")
    if os.path.exists(p) and os.path.getsize(p) > 100:
        return p
    url = (f"https://s3.amazonaws.com/elevation-tiles-prod/terrarium/"
           f"{z}/{x}/{y}.png")
    err = None
    for _ in range(3):
        try:
            req = urllib.request.Request(
                url, headers={"User-Agent": "Mozilla/5.0 geo7b-courseware"})
            with urllib.request.urlopen(req, timeout=40) as r:
                data = r.read()
            open(p, "wb").write(data)
            return p
        except Exception as e:  # noqa: BLE001
            err = e
    print("tile fail", z, x, y, err)
    return None


def dem_grid(ext, z, nx, ny):
    """在规则 lon/lat 网格上采样 DEM（等距圆柱），返回 elev, lons, lats。

    lats 自北向南（与图像行序一致）。Terrarium 编码：
    elev = R*256 + G + B/256 - 32768。
    """
    lon0, lon1, lat0, lat1 = ext
    x0 = int(math.floor(merc_x(lon0, z)))
    x1 = int(math.floor(merc_x(min(lon1, 179.99), z)))
    y0 = int(math.floor(merc_y(lat1, z)))
    y1 = int(math.floor(merc_y(lat0, z)))
    jobs = [(z, x, y) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1)]
    with ThreadPoolExecutor(16) as ex:
        list(ex.map(fetch_tile, jobs))
    mw, mh = (x1 - x0 + 1) * 256, (y1 - y0 + 1) * 256
    mos = np.zeros((mh, mw), dtype=np.float32)
    for x in range(x0, x1 + 1):
        for y in range(y0, y1 + 1):
            p = os.path.join(TILES, f"{z}_{x}_{y}.png")
            if not os.path.exists(p):
                continue
            a = np.asarray(Image.open(p).convert("RGB")).astype(np.float32)
            mos[(y - y0) * 256:(y - y0 + 1) * 256,
                (x - x0) * 256:(x - x0 + 1) * 256] = \
                (a[:, :, 0] * 256 + a[:, :, 1] + a[:, :, 2] / 256) - 32768
    lons = np.linspace(lon0, lon1, nx)
    lats = np.linspace(lat1, lat0, ny)
    px = (lons + 180) / 360 * 2 ** z * 256 - x0 * 256
    latr = np.radians(np.clip(lats, -85, 85))
    py = (1 - np.arcsinh(np.tan(latr)) / np.pi) / 2 * 2 ** z * 256 - y0 * 256
    xi = np.clip(px, 0, mw - 1.001)
    yi = np.clip(py, 0, mh - 1.001)
    x_lo, y_lo = xi.astype(int), yi.astype(int)
    fx, fy = xi - x_lo, yi - y_lo
    X, Y = np.meshgrid(x_lo, y_lo)
    FX, FY = np.meshgrid(fx, fy)
    elev = (mos[Y, X] * (1 - FX) * (1 - FY) + mos[Y, X + 1] * FX * (1 - FY)
            + mos[Y + 1, X] * (1 - FX) * FY + mos[Y + 1, X + 1] * FX * FY)
    return elev, lons, lats


def blur(a, k=2):
    for _ in range(k):
        p = np.pad(a, 1, mode="edge")
        a = (p[1:-1, 1:-1] + p[:-2, 1:-1] + p[2:, 1:-1]
             + p[1:-1, :-2] + p[1:-1, 2:]) / 5
    return a


# 分层设色（沿用 make_real_a.py 色带）
LAND_STOPS = [(0.00, (143, 196, 126)), (0.10, (174, 212, 147)),
              (0.20, (216, 220, 143)), (0.34, (230, 205, 133)),
              (0.45, (217, 169, 94)), (0.62, (191, 127, 69)),
              (0.78, (148, 94, 56)), (0.90, (111, 78, 62)),
              (1.00, (244, 241, 234))]
OCEAN_STOPS = [(0.00, (10, 47, 82)), (0.45, (20, 80, 126)),
               (0.75, (46, 116, 166)), (0.92, (93, 151, 189)),
               (1.00, (134, 180, 210))]


def cmap(stops, t):
    t = np.clip(t, 0, 1)
    out = np.zeros(t.shape + (3,), dtype=np.float32)
    for (t0, c0), (t1, c1) in zip(stops, stops[1:]):
        m = (t >= t0) & (t <= t1)
        if not m.any():
            continue
        f = ((t[m] - t0) / max(t1 - t0, 1e-9))[:, None]
        out[m] = np.array(c0) * (1 - f) + np.array(c1) * f
    out[t <= stops[0][0]] = stops[0][1]
    out[t >= stops[-1][0]] = stops[-1][1]
    return out / 255.0


def terrain_rgb(elev, ext):
    """山体阴影 + 分层设色，返回 0..1 float RGB。"""
    lon_span = ext[1] - ext[0]
    exag = (9000 if lon_span > 100 else 6000 if lon_span > 40 else
            3500 if lon_span > 12 else 1600)
    sm = blur(elev, 2 if lon_span > 10 else 4)
    gy, gx = np.gradient(sm)
    midlat = (ext[2] + ext[3]) / 2
    dxm = lon_span * 111320 * math.cos(math.radians(midlat)) / elev.shape[1]
    dym = (ext[3] - ext[2]) * 110540 / elev.shape[0]
    slope_x = gx / max(dxm, 1) * exag
    slope_y = -gy / max(dym, 1) * exag
    az, alt = math.radians(315), math.radians(45)
    denom = np.sqrt(slope_x ** 2 + slope_y ** 2 + 1)
    shade = np.clip((math.sin(alt)
                     - slope_x * math.cos(alt) * math.sin(az)
                     - slope_y * math.cos(alt) * math.cos(az)) / denom, 0, 1)
    rgb = np.zeros(elev.shape + (3,), dtype=np.float32)
    ocean = elev <= 0
    t_o = np.clip((elev + 8000) / 8000, 0, 1) ** 1.35
    rgb[ocean] = cmap(OCEAN_STOPS, t_o[ocean])
    t_l = np.sqrt(np.clip(elev, 0, 6500) / 6500)
    rgb[~ocean] = cmap(LAND_STOPS, t_l[~ocean])
    hs = np.where(ocean, 0.84 + 0.32 * shade, 0.54 + 0.76 * shade)
    rgb *= hs[:, :, None]
    return np.clip(rgb, 0, 1)


# ------------------------------------------------------------------ 底图绘制
def gradient_bg(top, bottom, mid=None):
    """整幅竖向渐变背景（纸面/地层色），返回 PIL Image。"""
    t = np.linspace(0, 1, H)[:, None]
    if mid is None:
        rgb = np.array(top) * (1 - t) + np.array(bottom) * t
    else:
        rgb = np.where(t < 0.62,
                       np.array(top) * (1 - t / 0.62)
                       + np.array(mid) * (t / 0.62),
                       np.array(mid) * (1 - (t - 0.62) / 0.38)
                       + np.array(bottom) * ((t - 0.62) / 0.38))
    img = np.repeat(rgb[:, None, :], W, axis=1)
    return Image.fromarray(img.astype(np.uint8))


def render_map(module, lighten=0.10):
    """渲染某模块的真实地形地图块（PIL Image，尺寸 = map rect * 2）。"""
    ext, (rx, ry, rw, rh), z = MODULES[module]
    pw, ph = int(rw * S), int(rh * S)
    elev, _, _ = dem_grid(ext, z, nx=pw, ny=ph)
    rgb = terrain_rgb(elev, ext)
    rgb = rgb * (1 - lighten) + lighten  # 略提亮，保证覆盖层标注可读
    img = Image.fromarray((rgb * 255).astype(np.uint8))
    draw = ImageDraw.Draw(img, "RGBA")

    def xy(lon, lat):
        x, y = project(module, lon, lat)
        return ((x - rx) * S, (y - ry) * S)

    # 经纬网（无文字）
    span = ext[1] - ext[0]
    step = 10 if span > 60 else 5 if span > 25 else 2
    lon = math.ceil(ext[0] / step) * step
    while lon < ext[1]:
        x, _ = xy(lon, ext[2])
        draw.line([(x, 0), (x, ph)], fill=(255, 255, 255, 70), width=2)
        lon += step
    lat = math.ceil(ext[2] / step) * step
    while lat < ext[3]:
        _, y = xy(ext[0], lat)
        draw.line([(0, y), (pw, y)], fill=(255, 255, 255, 60), width=2)
        lat += step
    # 湖泊
    for f in load_ne("ne_50m_lakes"):
        for r in rings(f["geometry"]):
            if bbox_ok(r, ext):
                draw.polygon([xy(p[0], p[1]) for p in r],
                             fill=(158, 199, 222, 235),
                             outline=(91, 141, 176, 200))
    # 河流（真实水系；大范围图只画主干）
    for f in load_ne("ne_50m_rivers_lake_centerlines"):
        if span > 30 and f["properties"].get("scalerank", 9) > 7:
            continue
        for ln in lines(f["geometry"]):
            if bbox_ok(ln, ext):
                draw.line([xy(p[0], p[1]) for p in ln],
                          fill=(30, 95, 140, 215), width=3, joint="curve")
    # 国界/海岸线
    for f in load_ne("ne_50m_admin_0_countries"):
        for r in rings(f["geometry"]):
            if bbox_ok(r, ext):
                draw.line([xy(p[0], p[1]) for p in r],
                          fill=(64, 48, 31, 165), width=2, joint="curve")
    return img


def strata_bands(img, y0_svg):
    """在剖面背景区叠加淡淡的地层波纹（无文字）。"""
    draw = ImageDraw.Draw(img, "RGBA")
    for i, y_svg in enumerate(range(y0_svg + 26, 500, 24)):
        pts = [(x * S, (y_svg + 5 * math.sin(x / 130 + i * 1.7)) * S)
               for x in range(0, 801, 16)]
        draw.line(pts, fill=(255, 214, 170, 42), width=3)


def build(module):
    ext, (rx, ry, rw, rh), _ = MODULES[module]
    if module == "asia_profile":
        img = gradient_bg((223, 238, 245), (247, 236, 210),
                          mid=(238, 243, 228))
    elif module == "japan_subduction":
        img = gradient_bg((226, 240, 247), (74, 42, 26), mid=(240, 238, 222))
        # 下方剖面区改为地层深色（322..500 SVG）
        dark = gradient_bg((122, 82, 52), (58, 34, 20))
        img.paste(dark.crop((0, int(322 * S), W, H)), (0, int(322 * S)))
        strata_bands(img, 322)
    else:
        img = Image.new("RGB", (W, H), (200, 225, 240))
    lighten = 0.12 if module in ("asia_profile", "monsoon") else 0.07
    img.paste(render_map(module, lighten=lighten),
              (int(rx * S), int(ry * S)))
    out = os.path.join(ASSETS, f"base_a_{module}.jpg")
    img.save(out, quality=82)
    if os.path.getsize(out) > 440 * 1024:
        # 全幅细碎地形（如季风图）JPEG 体积超限：轻微柔化后仍以 q82 存，
        # 仍超限再降到 q76，保证每张 <450KB。
        from PIL import ImageFilter
        img.filter(ImageFilter.GaussianBlur(0.7)).save(out, quality=82)
        if os.path.getsize(out) > 440 * 1024:
            img.filter(ImageFilter.GaussianBlur(0.7)).save(out, quality=76)
    print("saved", out, os.path.getsize(out) // 1024, "KB",
          img.size, "extent", ext, "rect", (rx, ry, rw, rh))
    return out


# ------------------------------------------------------------------ 剖面采样
def profile_30n():
    """沿 30N 采样 DEM（纬度 29.5..30.5 平均 + 平滑），返回
    [(lon, elev_m), ...]，lon 42..124 每 1 度。"""
    ext = (42.0, 124.0, 28.5, 31.5)
    elev, lons, lats = dem_grid(ext, 6, nx=1640, ny=60)
    rows = (lats >= 29.5) & (lats <= 30.5)
    prof = elev[rows].mean(axis=0)
    prof = blur(prof[None, :], 60)[0]  # 沿经度平滑
    out = []
    for lon in range(42, 125):
        i = int(np.argmin(np.abs(lons - lon)))
        out.append((lon, float(max(prof[i], 0.0))))
    return out


def profile_svg_points():
    """剖面折线 SVG 坐标：x=34+(lon-42)/82*732，y=470-elev/6500*84。"""
    pts = []
    for lon, e in profile_30n():
        x = 34 + (lon - 42) / 82 * 732
        y = 470 - min(e, 6500) / 6500 * 84
        pts.append((lon, round(e), round(x, 1), round(y, 1)))
    return pts


# 覆盖层关键点（供 anims_a.py 对照，--coords 打印）
KEY_POINTS = {
    "asia_profile": [
        ("帕米尔", 73.5, 38.5), ("青藏高原中心", 85, 33.5),
        ("鄂毕河源-阿尔泰", 86, 49), ("鄂毕河中游", 73, 61),
        ("鄂毕河口", 69, 66.5), ("叶尼塞河源", 95, 51.5),
        ("叶尼塞河中游", 90, 60), ("叶尼塞河口", 83, 69),
        ("黄河源", 96, 35), ("黄河兰州", 103.8, 36.1),
        ("黄河河套", 111.7, 40.8), ("黄河郑州", 113.6, 34.8),
        ("黄河口", 119, 37.8), ("长江源", 91.5, 33.5),
        ("长江宜宾", 104.6, 28.8), ("长江武汉", 114.3, 30.6),
        ("长江口", 121.5, 31.2), ("湄公河源", 94, 33.5),
        ("湄公河万象", 102.6, 18), ("湄公河三角洲", 105, 9.8),
        ("恒河源", 79, 30.8), ("恒河巴特那", 85.1, 25.6),
        ("恒河三角洲", 89.5, 22), ("印度河源", 81, 32),
        ("印度河中游", 70, 29), ("印度河三角洲", 68, 23.8),
    ],
    "monsoon": [
        ("气压中心-蒙古", 100, 42), ("东亚", 118, 36),
        ("印度半岛", 78, 21), ("亚洲大陆-西伯利亚", 115, 50),
        ("西北风起点", 108, 42), ("西北风终点-太平洋", 132, 30),
        ("西北风2起点", 104, 36), ("西北风2终点", 124, 24),
        ("东北风起点", 90, 27), ("东北风终点-阿拉伯海", 72, 14),
        ("东南风起点-太平洋", 138, 20), ("东南风终点-华北", 117, 34),
        ("东南风2起点", 130, 15), ("东南风2终点-华南", 112, 27),
        ("西南风起点-印度洋", 66, 4), ("西南风中段", 76, 15),
        ("西南风终点-恒河", 88, 26), ("印度洋", 70, 2),
        ("太平洋", 142, 25), ("南海", 114, 14),
    ],
    "japan_subduction": [
        ("北海道", 142.6, 43.6), ("本州中部", 138.5, 37.5),
        ("富士山", 138.73, 35.36), ("九州", 130.7, 32.8),
        ("日本海", 134, 40), ("海沟北", 144.5, 44),
        ("海沟中", 142.8, 38.5), ("海沟南", 140.5, 32.5),
        ("太平洋", 146.5, 36),
    ],
    "malacca": [
        ("新加坡", 103.85, 1.29), ("吉隆坡", 101.7, 3.1),
        ("马来半岛", 102, 7), ("苏门答腊岛", 100, -1.5),
        ("海峡中段", 100.3, 3.9), ("印度洋", 95, 1),
        ("南海", 108.5, 6), ("航线西入口", 94, 6.2),
        ("航线东出口", 110, 6.5),
    ],
}


def print_coords():
    for module, pts in KEY_POINTS.items():
        print(f"== {module} extent={MODULES[module][0]} "
              f"rect={MODULES[module][1]}")
        for name, lon, lat in pts:
            x, y = project(module, lon, lat)
            print(f"  {name} ({lon},{lat}) -> ({x:.0f},{y:.0f})")
    print("== 30N profile (lon, elev_m, svg_x, svg_y)")
    pts = profile_svg_points()
    for lon, e, x, y in pts:
        print(f"  {lon} {e} {x} {y}")
    print("polyline:", " ".join(f"{x},{y}" for _, _, x, y in pts))


def main():
    ensure_ne()
    if "--coords" in sys.argv:
        print_coords()
        return
    only = [a for a in sys.argv[1:] if a in MODULES]
    for module in (only or list(MODULES)):
        build(module)
    print_coords()


if __name__ == "__main__":
    main()
