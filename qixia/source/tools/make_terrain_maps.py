#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历史七下真实地形沙盘底图生成器。

数据：
  - Natural Earth 50m geojson（countries / rivers_lake_centerlines / lakes /
    coastline），默认读 /tmp/histmaps/data，可用环境变量 HISTMAP_DATA 覆盖。
  - Terrarium DEM 瓦片 https://s3.amazonaws.com/elevation-tiles-prod/terrarium
    缓存于 /tmp/histmaps/tiles（HISTMAP_TILES 覆盖）。

方法沿用 geo7b tools/make_real_a.py 的 dem_grid / terrain_rgb 思路
（Web-Mercator 瓦片拼图后双线性重采样到等经纬网格 + 315° 方位晕渲），
配色改为暖纸面分层设色，海洋为柔和蓝。图内不烘焙任何文字/标注，
现代国界仅极淡描绘；河流（蓝）、湖泊、海岸线描边。
范围与投影的唯一数据源是 ../maps_real.py 的 EXTENTS（960x600 等经纬），
输出 ../assets/maps/{key}.jpg，1440x900，quality 82。

用法：python3 tools/make_terrain_maps.py [key ...]   # 缺省全部 13 幅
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
SRC = os.path.dirname(HERE)
sys.path.insert(0, SRC)
from maps_real import EXTENTS  # noqa: E402

DATA = os.environ.get("HISTMAP_DATA", "/tmp/histmaps/data")
TILES = os.environ.get("HISTMAP_TILES", "/tmp/histmaps/tiles")
OUT = os.path.join(SRC, "assets", "maps")
OW, OH = 1440, 900  # 输出像素 = 960x600 的 1.5 倍


# ---------- Natural Earth ----------
def load(name):
    path = os.path.join(DATA, f"ne_50m_{name}.geojson")
    if not os.path.exists(path):
        raise SystemExit(f"missing {path} (set HISTMAP_DATA to the NE geojson dir)")
    with open(path, encoding="utf-8") as fh:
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


def bbox_ok(coords, ext, pad=1.0):
    xs = [p[0] for p in coords]
    ys = [p[1] for p in coords]
    return (max(xs) >= ext[0] - pad and min(xs) <= ext[1] + pad
            and max(ys) >= ext[2] - pad and min(ys) <= ext[3] + pad)


# ---------- Terrarium DEM ----------
def merc_x(lon, z):
    return (lon + 180) / 360 * 2 ** z


def merc_y(lat, z):
    lat = max(min(lat, 85), -85)
    return (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * 2 ** z


def fetch_tile(z, x, y):
    p = os.path.join(TILES, f"{z}_{x}_{y}.png")
    if os.path.exists(p) and os.path.getsize(p) > 100:
        return p
    url = f"https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png"
    err = None
    for _ in range(3):
        try:
            req = urllib.request.Request(
                url, headers={"User-Agent": "Mozilla/5.0 lishi-courseware"})
            with urllib.request.urlopen(req, timeout=40) as r:
                data = r.read()
            with open(p, "wb") as fh:
                fh.write(data)
            return p
        except Exception as e:  # noqa: BLE001
            err = e
    print("tile fail", z, x, y, err)
    return None


def pick_z(ext):
    s = ext[1] - ext[0]
    return 5 if s > 105 else 6 if s > 42 else 7 if s > 16 else 8


def dem_grid(ext, z, nx=OW, ny=OH):
    """在覆盖 ext=(lon0,lon1,lat0,lat1) 的等经纬网格上采样高程（米）。"""
    lon0, lon1, lat0, lat1 = ext
    x0 = int(math.floor(merc_x(lon0, z)))
    x1 = int(math.floor(merc_x(min(lon1, 179.99), z)))
    y0 = int(math.floor(merc_y(lat1, z)))
    y1 = int(math.floor(merc_y(lat0, z)))
    jobs = [(z, x, y) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1)]
    with ThreadPoolExecutor(16) as ex:
        list(ex.map(lambda j: fetch_tile(*j), jobs))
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
    lats = np.linspace(lat1, lat0, ny)  # 上 -> 下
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
    return elev


def blur(a, k=2):
    for _ in range(k):
        a = (a + np.roll(a, 1, 0) + np.roll(a, -1, 0)
             + np.roll(a, 1, 1) + np.roll(a, -1, 1)) / 5
    return a


# ---------- 暖纸面分层设色 + 晕渲 ----------
def _hex(c):
    return tuple(int(c[i:i + 2], 16) / 255 for i in (1, 3, 5))


# (归一化位置, 颜色)：陆地按 sqrt(海拔/6500)，海洋按 ((海拔+8000)/8000)^1.35
LAND_STOPS = [(0.00, "#a9bd7f"), (0.10, "#c3cc8b"), (0.20, "#ddd49c"),
              (0.34, "#e6c98d"), (0.45, "#d9a95e"), (0.62, "#c98f52"),
              (0.78, "#a97a4c"), (0.90, "#8a6a4e"), (1.00, "#f2ead8")]
OCEAN_STOPS = [(0.00, "#1d4e6b"), (0.45, "#2e6a8e"), (0.75, "#4d8cae"),
               (0.92, "#7cabbf"), (1.00, "#a3c6cf")]


def _ramp(stops, t):
    pos = np.array([s[0] for s in stops])
    cols = np.array([_hex(s[1]) for s in stops])
    return np.stack([np.interp(t, pos, cols[:, i]) for i in range(3)], axis=-1)


def terrain_rgb(elev, ext):
    lon_span = ext[1] - ext[0]
    exag = 6500 if lon_span > 100 else 4200 if lon_span > 40 else \
        2200 if lon_span > 12 else 1100
    sm = blur(elev, 4 if lon_span > 10 else 6)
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
    ocean = elev <= 0
    rgb = np.empty(elev.shape + (3,), dtype=np.float32)
    t_o = np.clip((elev + 8000) / 8000, 0, 1) ** 1.35
    t_l = np.sqrt(np.clip(elev, 0, 6500) / 6500)
    rgb[ocean] = _ramp(OCEAN_STOPS, t_o[ocean])
    rgb[~ocean] = _ramp(LAND_STOPS, t_l[~ocean])
    hs = np.where(ocean, 0.94 + 0.12 * shade, 0.68 + 0.50 * shade)
    rgb *= hs[:, :, None]
    return np.clip(rgb, 0, 1)


# ---------- 矢量叠加（河流/湖泊/海岸线/极淡国界） ----------
def draw_vectors(img, ext, countries, rivers, lakes, coastline):
    lon0, lon1, lat0, lat1 = ext
    span = lon1 - lon0

    def xy(p):
        return ((p[0] - lon0) / span * OW, (lat1 - p[1]) / (lat1 - lat0) * OH)

    ov = Image.new("RGBA", (OW, OH), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    # 现代国界：极淡，仅作方位参照
    for f in countries:
        for r in rings(f["geometry"]):
            if bbox_ok(r, ext):
                d.line([xy(p) for p in r], fill=(74, 58, 40, 52), width=1)
    # 湖泊
    for f in lakes:
        for r in rings(f["geometry"]):
            if bbox_ok(r, ext):
                d.polygon([xy(p) for p in r], fill=(127, 176, 196, 235),
                          outline=(84, 130, 155, 220))
    # 河流：大范围图只画主干（scalerank 越小越大）
    max_rank = 4 if span > 55 else 5 if span > 35 else 6
    for f in rivers:
        rank = f["properties"].get("scalerank", 6)
        if rank > max_rank:
            continue
        w = max(1, round(3.4 - 0.45 * rank)) if span <= 35 else \
            max(1, round(2.8 - 0.4 * rank))
        for ln in lines(f["geometry"]):
            if bbox_ok(ln, ext):
                d.line([xy(p) for p in ln], fill=(45, 105, 145, 215),
                       width=w, joint="curve")
    # 海岸线描边
    for f in coastline:
        for ln in lines(f["geometry"]):
            if bbox_ok(ln, ext):
                d.line([xy(p) for p in ln], fill=(70, 60, 44, 190),
                       width=2, joint="curve")
    return Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")


def make(key, countries, rivers, lakes, coastline):
    ext = EXTENTS[key]
    elev = dem_grid(ext, pick_z(ext))
    rgb = terrain_rgb(elev, ext)
    img = Image.fromarray((rgb * 255).astype(np.uint8), "RGB")
    img = draw_vectors(img, ext, countries, rivers, lakes, coastline)
    path = os.path.join(OUT, f"{key}.jpg")
    img.save(path, quality=82, optimize=True)
    print(f"{key:12s} ext=({ext[0]:.3f},{ext[1]:.3f},{ext[2]:.3f},{ext[3]:.3f}) "
          f"z={pick_z(ext)} {os.path.getsize(path) // 1024} KB")
    return path


def main():
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(TILES, exist_ok=True)
    keys = sys.argv[1:] or list(EXTENTS)
    unknown = [k for k in keys if k not in EXTENTS]
    if unknown:
        raise SystemExit(f"unknown keys: {unknown} (have {list(EXTENTS)})")
    countries = load("admin_0_countries")
    rivers = load("rivers_lake_centerlines")
    lakes = load("lakes")
    coastline = load("coastline")
    for k in keys:
        make(k, countries, rivers, lakes, coastline)
    print("DONE", len(keys), "maps ->", OUT)


if __name__ == "__main__":
    main()
