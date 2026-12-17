# -*- coding: utf-8 -*-
"""历史七下真实地形底图 helper（纯标准库）。

底图由 tools/make_terrain_maps.py 生成：Natural Earth 50m 河流/湖泊/海岸线
+ Terrarium DEM 分层设色晕渲，1440x900 jpg，图内无文字，标注由 SVG 叠加。

投影：等经纬（equirectangular），画布 960x600。
每幅图给定中心 (lon, lat) 与纬度跨度 lat_span，经度跨度取
lon_span = lat_span * 1.6 / cos(中心纬度)，使 960x600 画布上
经纬方向地面比例一致（不拉伸变形）。
"""
import math

# key -> (中心经度, 中心纬度, 纬度跨度)
_CENTERS = {
    "canal":      (114.5, 35, 14),   # 大运河
    "anshi":      (112,   36, 17),   # 王安石变法
    "wencheng":   (96,    34, 16),   # 文成公主入藏
    "exchange":   (105,   33, 26),   # 民族交往
    "liaoxiasong": (111,  38, 20),   # 辽西夏宋
    "jinsong":    (114,   35, 14),   # 金宋
    "yuan":       (105,   36, 37),   # 元朝疆域
    "economy":    (114,   33, 14),   # 宋代经济
    "maritime":   (84,    18, 44),   # 海上丝绸之路
    "zhenghe":    (78.5,  12, 54),   # 郑和下西洋
    "mingqing":   (116,   40, 16),   # 明清
    "frontier":   (105,   36, 37),   # 边疆（与 yuan 同范围，独立文件）
    "merchants":  (112,   32, 20),   # 商帮
}

W, H = 960, 600


def _extent(clon, clat, lat_span):
    lon_span = lat_span * (W / H) / math.cos(math.radians(clat))
    return (clon - lon_span / 2, clon + lon_span / 2,
            clat - lat_span / 2, clat + lat_span / 2)


# key -> (lon0, lon1, lat0, lat1)，lat0 为南界、lat1 为北界
EXTENTS = {k: _extent(*v) for k, v in _CENTERS.items()}

ATTRIBUTION = "底图：Natural Earth + Terrarium DEM 地形"


def P(key, lon, lat):
    """经纬度 -> 960x600 SVG 坐标 (x, y)，y 向下。"""
    lon0, lon1, lat0, lat1 = EXTENTS[key]
    x = (lon - lon0) / (lon1 - lon0) * W
    y = (lat1 - lat) / (lat1 - lat0) * H
    return (round(x, 1), round(y, 1))


def base(key, uid=None):
    """底图 SVG 片段：圆角裁剪的 <image> + 边框 + 右下角小字署名。

    uid 用于同一页多次嵌入同一 key 时避免 clipPath id 重复，缺省用 key。
    """
    if key not in EXTENTS:
        raise KeyError(f"unknown map key: {key!r} (have {sorted(EXTENTS)})")
    cid = f"mapclip-{uid or key}"
    return (
        f'<defs><clipPath id="{cid}">'
        f'<rect x="0" y="0" width="{W}" height="{H}" rx="18"/></clipPath></defs>'
        f'<image href="assets/maps/{key}.jpg" x="0" y="0" width="{W}" height="{H}" '
        f'preserveAspectRatio="none" clip-path="url(#{cid})"/>'
        f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="17" fill="none" '
        f'stroke="#b99b6b" stroke-width="2"/>'
        f'<text x="{W - 14}" y="{H - 12}" font-size="13" text-anchor="end" '
        f'fill="#5a4a33" stroke="#fff6df" stroke-width="3" '
        f'style="paint-order:stroke">{ATTRIBUTION}</text>'
    )
