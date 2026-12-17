#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""两极对比底图（北/南极等距方位投影并排）+ 南极冰盖沙盘立体渲染。
真实海岸线 Natural Earth 50m + Terrarium DEM。
compare: 1600x1000，左北极中心 SVG(200,235) 右南极中心 SVG(600,235)，
  r=(90-|lat|)*170/30 SVG px，0°经线向上、90°E 向右（南极同）。
sandbox: 1600x1000，南极方位网格斜透视沙盘，垂直夸大，站址投影坐标打印。"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw
import make_bases_a as A

STATIONS = [("changcheng", -58.96, -62.22), ("zhongshan", 76.37, -69.37),
            ("kunlun", 77.12, -80.42), ("taishan", 76.97, -73.85),
            ("qinling", 163.70, -74.93)]


def sample(elev, lons, lats, lon, lat):
    xi = np.clip((lon - lons[0]) / (lons[-1] - lons[0]) * (len(lons) - 1),
                 0, len(lons) - 1.001)
    yi = np.clip((lats[0] - lat) / (lats[0] - lats[-1]) * (len(lats) - 1),
                 0, len(lats) - 1.001)
    x0, y0 = xi.astype(int), yi.astype(int)
    fx, fy = xi - x0, yi - y0
    return (elev[y0, x0] * (1 - fx) * (1 - fy) + elev[y0, x0 + 1] * fx * (1 - fy)
            + elev[y0 + 1, x0] * (1 - fx) * fy + elev[y0 + 1, x0 + 1] * fx * fy)


def polar_half(elev, lons, lats, south, W=800, H=1000):
    """方位投影半幅（像素），中心 (400,470)，170 SVG px=340px /30deg。"""
    yy, xx = np.mgrid[0:H, 0:W]
    dx, dy = xx - 400, yy - 470
    scale = 340 / 30
    r = np.hypot(dx, dy) / scale
    lat = (r - 90) if south else (90 - r)
    lon = np.degrees(np.arctan2(dx, -dy))
    e = sample(elev, lons, lats, lon, np.clip(lat, -90, 90))
    rgb = np.zeros((H, W, 3), np.float32)
    ocean = e <= 0
    t = np.clip((e + 6000) / 6000, 0, 1) ** 1.3
    rgb[ocean] = A.cmap(A.OCEAN_STOPS, t[ocean])
    if south:
        ti = np.clip(e / 4000, 0, 1)
        ice = np.array([210, 230, 243]) * (1 - ti[..., None]) + \
            np.array([252, 253, 254]) * ti[..., None]
        rgb[~ocean] = ice[~ocean] / 255.0
    else:
        tl = np.sqrt(np.clip(e, 0, 6500) / 6500)
        rgb[~ocean] = A.cmap(A.LAND_STOPS, tl[~ocean])
        # 北冰洋海冰：极点附近海洋覆白
        icecap = ocean & (lat > 84)
        rgb[icecap] = np.array([238, 246, 250]) / 255.0
    far = r > 31
    grad = np.clip((r - 31) / 14, 0, 1)
    deep = np.array([10, 45, 78]) / 255.0
    rgb[far] = rgb[far] * (1 - grad[far][:, None]) + deep * grad[far][:, None]
    img = Image.fromarray((np.clip(rgb, 0, 1) * 255).astype(np.uint8))
    d = ImageDraw.Draw(img, "RGBA")
    for la in (60, 70, 80):
        rr = (90 - la) * scale
        d.ellipse([400 - rr, 470 - rr, 400 + rr, 470 + rr],
                  outline=(255, 255, 255, 100), width=2)
    for lo in range(-180, 180, 30):
        a = math.radians(lo)
        d.line([(400, 470), (400 + 374 * math.sin(a), 470 - 374 * math.cos(a))],
               fill=(255, 255, 255, 60), width=2)
    for f in A.load_ne("ne_50m_admin_0_countries"):
        for ring in A.rings(f["geometry"]):
            pts = []
            for lo, la in ring:
                if (south and la > -50) or (not south and la < 50):
                    pts.append(None)
                    continue
                rr = (90 - abs(la)) * scale
                pts.append((400 + rr * math.sin(math.radians(lo)),
                            470 - rr * math.cos(math.radians(lo))))
            seg = []
            for p in pts + [None]:
                if p is None:
                    if len(seg) > 2:
                        d.line(seg, fill=(60, 85, 105, 210), width=3,
                               joint="curve")
                    seg = []
                else:
                    seg.append(p)
    return img


def sandbox(elev, lons, lats):
    """南极冰盖斜透视沙盘 1600x1000。网格方位坐标 X/Y（度），
    旋转方位 -28°、倾角 sin=0.52，垂直夸大：4000m -> 190px。"""
    N = 340
    g = np.linspace(-34, 34, N)
    X, Y = np.meshgrid(g, g)          # X east, Y north (deg from pole)
    r = np.hypot(X, Y)
    lat = r - 90
    lon = np.degrees(np.arctan2(X, Y))
    e = sample(elev, lons, lats, lon, np.clip(lat, -90, -55))
    e = np.where(r > 34, -4000, e)
    e = A.blur(np.clip(e, 0, 4500), 6) * np.where(e > 0, 1, 0) + np.where(e > 0, 0, e)
    az, tilt = math.radians(-28), 0.52
    u = X * math.cos(az) - Y * math.sin(az)
    depth = X * math.sin(az) + Y * math.cos(az)
    # SVG 800x500 -> px x2；中心 (800,560)，水平 21px/deg
    sx = 800 + u * 21
    sy = 560 + depth * 21 * tilt - np.clip(e, 0, 4500) / 4000 * 115
    img = Image.new("RGB", (1600, 1000), (16, 52, 84))
    # 天空渐变
    arr = np.asarray(img).astype(np.float32)
    tt = np.linspace(0, 1, 1000)[:, None, None]
    arr[:] = np.array([176, 214, 235]) * (1 - tt) + np.array([16, 52, 84]) * tt
    img = Image.fromarray(arr.astype(np.uint8))
    d = ImageDraw.Draw(img)
    # 面片颜色：海洋深蓝，冰面按高程+坡向明暗
    gy, gx = np.gradient(np.clip(e, 0, 4500))
    shade = np.clip(0.94 - gx * 0.002 + gy * 0.0015, 0.78, 1.03)
    ti = np.clip(e / 4000, 0, 1)
    base = np.array([205, 228, 242]) * (1 - ti[..., None]) + \
        np.array([253, 254, 255]) * ti[..., None]
    col = base * shade[..., None]
    col[e <= 0] = np.array([24, 84, 128])
    order = np.argsort(depth[:-1, :-1], axis=None)  # far (small depth) first
    idx = np.dstack(np.unravel_index(order, depth[:-1, :-1].shape))[0]
    for i, j in idx:
        if r[i, j] > 34.5:
            continue
        pts = [(sx[i, j], sy[i, j]), (sx[i, j + 1], sy[i, j + 1]),
               (sx[i + 1, j + 1], sy[i + 1, j + 1]), (sx[i + 1, j], sy[i + 1, j])]
        c = tuple(int(v) for v in col[i, j])
        d.polygon(pts, fill=c)
    # 站址投影（SVG 坐标）
    print("sandbox stations SVG:")
    for name, lo, la in STATIONS:
        rr = 90 + la
        Xp, Yp = rr * math.sin(math.radians(lo)), rr * math.cos(math.radians(lo))
        ee = float(sample(elev, lons, lats, np.array([lo]), np.array([la]))[0])
        uu = Xp * math.cos(az) - Yp * math.sin(az)
        dd = Xp * math.sin(az) + Yp * math.cos(az)
        print(name, round((800 + uu * 21) / 2), round((560 + dd * 21 * tilt
              - max(ee, 0) / 4000 * 115) / 2), "elev", round(ee))
    # 南极点
    print("pole", 400, round(560 / 2 - 2800 / 4000 * 95))
    return img


def main():
    A.ensure_ne()
    es, los, las = A.dem_grid((-180, 180, -90, -55), 4, nx=1440, ny=280)
    en, lon_, lan = A.dem_grid((-180, 180, 55, 90), 4, nx=1440, ny=280)
    left = polar_half(en, lon_, lan, south=False)
    right = polar_half(es, los, las, south=True)
    comp = Image.new("RGB", (1600, 1000))
    comp.paste(left, (0, 0)); comp.paste(right, (800, 0))
    out = os.path.join(A.ASSETS, "base_c_polar_compare.jpg")
    comp.save(out, quality=84)
    print("saved", out, os.path.getsize(out) // 1024, "KB")
    sb = sandbox(es, los, las)
    out = os.path.join(A.ASSETS, "base_c_antarctic_ice.jpg")
    sb.save(out, quality=84)
    print("saved", out, os.path.getsize(out) // 1024, "KB")


if __name__ == "__main__":
    main()
