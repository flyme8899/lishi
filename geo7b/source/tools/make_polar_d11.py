#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""D11 南极科考站底图：南极等距方位投影（azimuthal equidistant，
中心南极点，0°经线向上、90°E 向右），真实海岸线（Natural Earth 50m）
+ Terrarium DEM 冰盖高程明暗。画布 1800x1080 = SVG 900x540 的 2 倍。
投影：r=(90+lat)*250/30 (SVG px)，x=450+r*sin(lon)，y=270-r*cos(lon)。
站址真实坐标见 figs.py D11 注释。"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw
import make_bases_a as A

W, H, S = 1800, 1080, 2.0
CX, CY, SCALE = 450 * S, 270 * S, 250 / 30 * S  # px per degree colatitude


def main():
    A.ensure_ne()
    # DEM 网格 lon -180..180, lat -90..-55
    elev, lons, lats = A.dem_grid((-180, 180, -90, -55), 4, nx=1440, ny=280)
    yy, xx = np.mgrid[0:H, 0:W]
    dx, dy = xx - CX, yy - CY
    r_deg = np.hypot(dx, dy) / SCALE          # colatitude degrees
    lat = r_deg - 90
    lon = np.degrees(np.arctan2(dx, -dy))
    # sample elev
    xi = np.clip((lon + 180) / 360 * (len(lons) - 1), 0, len(lons) - 1.001)
    yi = np.clip((-55 - lat) / 35 * (len(lats) - 1), 0, len(lats) - 1.001)
    x0, y0 = xi.astype(int), yi.astype(int)
    fx, fy = xi - x0, yi - y0
    e = (elev[y0, x0] * (1 - fx) * (1 - fy) + elev[y0, x0 + 1] * fx * (1 - fy)
         + elev[y0 + 1, x0] * (1 - fx) * fy + elev[y0 + 1, x0 + 1] * fx * fy)
    rgb = np.zeros((H, W, 3), np.float32)
    ocean = e <= 0
    t = np.clip((e + 6000) / 6000, 0, 1) ** 1.3
    rgb[ocean] = A.cmap(A.OCEAN_STOPS, t[ocean])
    # 冰盖：低处淡蓝白 -> 高处纯白，带高程明暗
    ti = np.clip(e / 4000, 0, 1)
    ice = np.array([214, 232, 244]) * (1 - ti[..., None]) + \
        np.array([252, 253, 254]) * ti[..., None]
    rgb[~ocean] = ice[~ocean] / 255.0
    rgb = np.clip(rgb * 0.96 + 0.04, 0, 1)
    # 纬度 -57 以北（图幅外）压成深海，避免南美洲等陆地拉伸条纹
    far = r_deg > 33
    grad = np.clip((r_deg - 33) / 30, 0, 1)
    deep = np.array([8, 42, 74]) / 255.0
    rgb[far] = rgb[far] * (1 - grad[far][:, None]) + deep * grad[far][:, None]
    img = Image.fromarray((rgb * 255).astype(np.uint8))
    d = ImageDraw.Draw(img, "RGBA")

    def xy(lo, la):
        r = (90 + la) * SCALE
        return (CX + r * math.sin(math.radians(lo)),
                CY - r * math.cos(math.radians(lo)))

    # 经纬网：纬线圈 + 经线辐条
    for la in (-60, -70, -80):
        r = (90 + la) * SCALE
        d.ellipse([CX - r, CY - r, CX + r, CY + r],
                  outline=(255, 255, 255, 110), width=2)
    for lo in range(-180, 180, 30):
        d.line([(CX, CY), xy(lo, -57)], fill=(255, 255, 255, 70), width=2)
    # 真实海岸线（NE 国家多边形，南极洲及周边岛屿）
    for f in A.load_ne("ne_50m_admin_0_countries"):
        for ring in A.rings(f["geometry"]):
            if max(p[1] for p in ring) > -55 and \
               f["properties"].get("NAME") != "Antarctica":
                # 只保留南纬55以南的环（半岛/岛屿）
                if min(p[1] for p in ring) > -58:
                    continue
            pts = [xy(p[0], max(p[1], -90)) for p in ring if p[1] <= -50]
            if len(pts) > 2:
                d.line(pts, fill=(70, 100, 125, 220), width=3, joint="curve")
    out = os.path.join(A.ASSETS, "base_d_d11.jpg")
    img.save(out, quality=84)
    print("saved", out, os.path.getsize(out) // 1024, "KB")


if __name__ == "__main__":
    main()
