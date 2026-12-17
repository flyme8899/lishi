#!/usr/bin/env python3
"""Geo7b subset C: real Commons/NASA photos + Natural Earth/Terrarium real-data maps."""
import json, math, os, re, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
import matplotlib.patheffects as pe
from matplotlib.patches import Polygon as MplPolygon, Circle

OUT = "/tmp/geo7b-real/c"
os.makedirs(OUT + "/tiles", exist_ok=True)
os.makedirs(OUT + "/photos", exist_ok=True)
FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
FONTB = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
def _extract_sc(src, dst):
    if not os.path.exists(dst):
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        from fontTools.ttLib import TTCollection
        TTCollection(src).fonts[2].save(dst)  # SC face of the TTC
    return dst
FONT = _extract_sc(FONT, OUT + "/fonts/NotoSansCJKsc-Regular.otf")
FONTB = _extract_sc(FONTB, OUT + "/fonts/NotoSansCJKsc-Bold.otf")
for f in (FONT, FONTB):
    font_manager.fontManager.addfont(f)
plt.rcParams["font.family"] = "Noto Sans CJK SC"
plt.rcParams["axes.unicode_minus"] = False
W, H = 2000, 1333
CREDIT_MAP = "底图: Natural Earth / 高程: Terrarium"

# ---------- GeoJSON ----------
def load(name):
    with open(f"{OUT}/{name}.geojson") as fh:
        return json.load(fh)["features"]
COUNTRIES = load("ne_50m_admin_0_countries")
STATES = load("ne_50m_admin_1_states_provinces")
RIVERS = load("ne_50m_rivers_lake_centerlines")
LAKES = load("ne_50m_lakes")

def rings(geom):
    """Yield (outer_ring, [holes]) for Polygon/MultiPolygon."""
    if not geom: return
    if geom["type"] == "Polygon":
        yield geom["coordinates"][0], geom["coordinates"][1:]
    elif geom["type"] == "MultiPolygon":
        for poly in geom["coordinates"]:
            yield poly[0], poly[1:]

def lines(geom):
    if not geom: return
    if geom["type"] == "LineString":
        yield geom["coordinates"]
    elif geom["type"] == "MultiLineString":
        yield from geom["coordinates"]

def bbox_of_coords(coords):
    xs = [c[0] for c in coords]; ys = [c[1] for c in coords]
    return min(xs), min(ys), max(xs), max(ys)

def feat_bbox(feat):
    bb = [1e9, 1e9, -1e9, -1e9]
    g = feat["geometry"]
    polys = list(rings(g))
    if polys:
        for outer, _ in polys:
            b = bbox_of_coords(outer)
            bb = [min(bb[0], b[0]), min(bb[1], b[1]), max(bb[2], b[2]), max(bb[3], b[3])]
    else:
        for ln in lines(g):
            b = bbox_of_coords(ln)
            bb = [min(bb[0], b[0]), min(bb[1], b[1]), max(bb[2], b[2]), max(bb[3], b[3])]
    return bb

for coll in (COUNTRIES, STATES, RIVERS, LAKES):
    for f in coll:
        f["_bb"] = feat_bbox(f)

def overlaps(bb, box):
    return not (bb[2] < box[0] or bb[0] > box[2] or bb[3] < box[1] or bb[1] > box[3])

# ---------- Terrarium DEM ----------
def tile_xy(lon, lat, z):
    n = 2 ** z
    x = (lon + 180.0) / 360.0 * n
    lat = max(-85.05, min(85.05, lat))
    r = math.radians(lat)
    y = (1.0 - math.log(math.tan(r) + 1.0 / math.cos(r)) / math.pi) / 2.0 * n
    return x, y

def fetch_tile(args):
    z, x, y = args
    path = f"{OUT}/tiles/{z}_{x}_{y}.png"
    if os.path.exists(path) and os.path.getsize(path) > 100:
        return path
    url = f"https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png"
    req = urllib.request.Request(url, headers={"User-Agent": "MuseCourseware/1.0"})
    data = urllib.request.urlopen(req, timeout=60).read()
    with open(path, "wb") as fh:
        fh.write(data)
    return path

_mosaic_cache = {}
def mosaic(box, z):
    """box=(lon0,lat0,lon1,lat1). Returns (elev array, z, tx0, ty0)."""
    key = (tuple(round(v, 2) for v in box), z)
    if key in _mosaic_cache:
        return _mosaic_cache[key]
    n = 2 ** z
    x0f, y1f = tile_xy(box[0], box[0+1], z)  # lat0 -> larger y
    x1f, y0f = tile_xy(box[2], box[3], z)
    tx0, tx1 = max(0, int(math.floor(x0f))), min(n - 1, int(math.floor(x1f)))
    ty0, ty1 = max(0, int(math.floor(y0f))), min(n - 1, int(math.floor(y1f)))
    jobs = [(z, x, y) for y in range(ty0, ty1 + 1) for x in range(tx0, tx1 + 1)]
    with ThreadPoolExecutor(max_workers=16) as ex:
        list(ex.map(fetch_tile, jobs))
    cols, rows = tx1 - tx0 + 1, ty1 - ty0 + 1
    arr = np.zeros((rows * 256, cols * 256), dtype=np.float32)
    for y in range(ty0, ty1 + 1):
        for x in range(tx0, tx1 + 1):
            im = np.asarray(Image.open(f"{OUT}/tiles/{z}_{x}_{y}.png").convert("RGB")).astype(np.float32)
            elev = (im[:, :, 0] * 256.0 + im[:, :, 1] + im[:, :, 2] / 256.0) - 32768.0
            arr[(y - ty0) * 256:(y - ty0 + 1) * 256, (x - tx0) * 256:(x - tx0 + 1) * 256] = elev
    res = (arr, z, tx0, ty0)
    _mosaic_cache[key] = res
    print(f"mosaic {box} z{z}: {cols}x{rows} tiles, elev {arr.min():.0f}..{arr.max():.0f}")
    return res

def sample_dem(lons, lats, mos):
    arr, z, tx0, ty0 = mos
    n = 2 ** z
    px = (lons + 180.0) / 360.0 * n * 256.0 - tx0 * 256.0 - 0.5
    latc = np.clip(lats, -85.05, 85.05)
    r = np.radians(latc)
    py = (1.0 - np.log(np.tan(r) + 1.0 / np.cos(r)) / np.pi) / 2.0 * n * 256.0 - ty0 * 256.0 - 0.5
    x0 = np.clip(np.floor(px).astype(int), 0, arr.shape[1] - 2)
    y0 = np.clip(np.floor(py).astype(int), 0, arr.shape[0] - 2)
    fx = np.clip(px - x0, 0, 1); fy = np.clip(py - y0, 0, 1)
    top = arr[y0, x0] * (1 - fx) + arr[y0, x0 + 1] * fx
    bot = arr[y0 + 1, x0] * (1 - fx) + arr[y0 + 1, x0 + 1] * fx
    return top * (1 - fy) + bot * fy

# ---------- Relief rendering ----------
LAND_STOPS = [(-50, (0.54, 0.68, 0.47)), (0, (0.58, 0.73, 0.48)), (200, (0.70, 0.78, 0.50)),
              (500, (0.85, 0.82, 0.60)), (1000, (0.82, 0.70, 0.48)), (1800, (0.72, 0.55, 0.38)),
              (2800, (0.62, 0.48, 0.40)), (3800, (0.78, 0.74, 0.72)), (5000, (0.97, 0.97, 0.98))]
OCEAN_STOPS = [(-7000, (0.10, 0.26, 0.45)), (-3000, (0.16, 0.38, 0.58)),
               (-500, (0.35, 0.58, 0.74)), (0, (0.62, 0.78, 0.88))]
ICE_STOPS = [(0, (0.78, 0.86, 0.93)), (800, (0.87, 0.92, 0.97)), (2000, (0.93, 0.96, 0.99)),
             (3500, (0.99, 0.99, 1.0))]

def ramp(elev, stops):
    xs = np.array([s[0] for s in stops], dtype=np.float32)
    out = np.empty(elev.shape + (3,), dtype=np.float32)
    for c in range(3):
        ys = np.array([s[1][c] for s in stops], dtype=np.float32)
        out[:, :, c] = np.interp(elev, xs, ys)
    return out

def smooth(a, passes=2):
    for _ in range(passes):
        p = np.pad(a, 1, mode="edge")
        a = (p[:-2, :-2] + p[:-2, 1:-1] + p[:-2, 2:] + p[1:-1, :-2] + p[1:-1, 1:-1] +
             p[1:-1, 2:] + p[2:, :-2] + p[2:, 1:-1] + p[2:, 2:]) / 9.0
    return a

def relief_rgb(elev, land, dx_m, dy_m, exag=1.0, ice_mask=None):
    e = smooth(np.where(land, np.maximum(elev, 0), elev), 2)
    gy, gx = np.gradient(e, dy_m, dx_m)
    # NW light hillshade
    slope = np.arctan(exag * np.hypot(gx, gy))
    aspect = np.arctan2(-gy, gx)
    hs = (np.cos(np.radians(45)) * np.cos(slope) +
          np.sin(np.radians(45)) * np.sin(slope) * np.cos(np.radians(315) - aspect))
    hs = np.clip(hs, 0, 1.15)
    rgb = np.where(land[:, :, None], ramp(np.maximum(e, 0), LAND_STOPS), ramp(np.minimum(e, 0), OCEAN_STOPS))
    if ice_mask is not None and ice_mask.any():
        ice_rgb = ramp(np.maximum(e, 0), ICE_STOPS)
        rgb = np.where(ice_mask[:, :, None], ice_rgb, rgb)
    shade = 0.50 + 0.66 * hs
    shade = np.where(land, shade, 0.88 + 0.16 * hs)
    return np.clip(rgb * shade[:, :, None], 0, 1)

def land_mask(shape, transform, box):
    """transform(lon_array, lat_array)->(px,py) in grid pixel coords. box filters features."""
    img = Image.new("L", (shape[1], shape[0]), 0)
    dr = ImageDraw.Draw(img)
    for feat in COUNTRIES:
        if not overlaps(feat["_bb"], box):
            continue
        for outer, holes in rings(feat["geometry"]):
            pts = [transform(c[0], c[1]) for c in outer]
            if len(pts) >= 3:
                dr.polygon(pts, fill=255)
            for hole in holes:
                pts = [transform(c[0], c[1]) for c in hole]
                if len(pts) >= 3:
                    dr.polygon(pts, fill=0)
    for feat in LAKES:
        if not overlaps(feat["_bb"], box):
            continue
        for outer, _ in rings(feat["geometry"]):
            pts = [transform(c[0], c[1]) for c in outer]
            if len(pts) >= 3:
                dr.polygon(pts, fill=0)
    return np.asarray(img) > 0

# ---------- Lon/lat map ----------
class LLMap:
    def __init__(self, box, zoom, title, subtitle=None, exag=1.4):
        self.box = box; self.lon0, self.lat0, self.lon1, self.lat1 = box
        self.cos0 = math.cos(math.radians((self.lat0 + self.lat1) / 2))
        self.fig = plt.figure(figsize=(20, 13.333), dpi=100)
        self.ax = self.fig.add_axes([0, 0, 1, 1])
        nx = 1900
        ny = int(nx * (self.lat1 - self.lat0) / ((self.lon1 - self.lon0) * self.cos0))
        ny = max(400, min(1200, ny))
        lons = np.linspace(self.lon0, self.lon1, nx)
        lats = np.linspace(self.lat1, self.lat0, ny)
        LON, LAT = np.meshgrid(lons, lats)
        mos = mosaic(box, zoom)
        elev = sample_dem(LON, LAT, mos)
        def tf(lon, lat):
            return ((lon - self.lon0) / (self.lon1 - self.lon0) * (nx - 1),
                    (self.lat1 - lat) / (self.lat1 - self.lat0) * (ny - 1))
        land = land_mask((ny, nx), tf, box)
        dx = (self.lon1 - self.lon0) * 111320 * self.cos0 / nx
        dy = (self.lat1 - self.lat0) * 110540 / ny
        rgb = relief_rgb(elev, land, dx, dy, exag)
        self.rgb = rgb
        self.ax.imshow(rgb, extent=[self.X(self.lon0), self.X(self.lon1), self.lat0, self.lat1],
                       origin="upper", interpolation="bilinear", zorder=1)
        self.ax.set_xlim(self.X(self.lon0), self.X(self.lon1))
        self.ax.set_ylim(self.lat0, self.lat1)
        self.ax.set_aspect("equal"); self.ax.axis("off")
        self._graticule(); self._borders(); self._rivers()
        self.title(title, subtitle)

    def X(self, lon): return lon * self.cos0
    def pt(self, lon, lat): return (self.X(lon), lat)

    def _graticule(self):
        step = 10 if (self.lon1 - self.lon0) > 45 else 5
        for lon in range(int(math.ceil(self.lon0 / step)) * step, int(self.lon1) + 1, step):
            self.ax.plot([self.X(lon)] * 2, [self.lat0, self.lat1], color="white", lw=0.78, alpha=0.35, zorder=2)
            lab = f"{abs(lon)}°{'W' if lon < 0 else 'E'}"
            self.ax.text(self.X(lon), self.lat0 + 0.25, lab, fontsize=15.3, color="#23405c", ha="center", zorder=9,
                         path_effects=[pe.withStroke(linewidth=3.25, foreground="white", alpha=0.8)])
        for lat in range(int(math.ceil(self.lat0 / step)) * step, int(self.lat1) + 1, step):
            self.ax.plot([self.X(self.lon0), self.X(self.lon1)], [lat] * 2, color="white", lw=0.78, alpha=0.35, zorder=2)
            lab = f"{abs(lat)}°{'N' if lat > 0 else 'S'}"
            self.ax.text(self.X(self.lon0) + 0.3, lat, lab, fontsize=15.3, color="#23405c", va="center", zorder=9,
                         path_effects=[pe.withStroke(linewidth=3.25, foreground="white", alpha=0.8)])

    def _borders(self):
        for feat in COUNTRIES:
            if not overlaps(feat["_bb"], self.box): continue
            for outer, _ in rings(feat["geometry"]):
                xs = [self.X(c[0]) for c in outer]; ys = [c[1] for c in outer]
                self.ax.plot(xs, ys, color="#4a3f30", lw=1.17, alpha=0.75, zorder=4)
        for feat in STATES:
            if feat["properties"].get("iso_a2") != "US": continue
            if not overlaps(feat["_bb"], self.box): continue
            for outer, _ in rings(feat["geometry"]):
                xs = [self.X(c[0]) for c in outer]; ys = [c[1] for c in outer]
                self.ax.plot(xs, ys, color="#6b5d4f", lw=0.59, alpha=0.55, zorder=4)

    def _rivers(self):
        for feat in RIVERS:
            if feat["properties"].get("featurecla") != "River": continue
            if feat["properties"].get("scalerank", 9) > 6: continue
            if not overlaps(feat["_bb"], self.box): continue
            for ln in lines(feat["geometry"]):
                xs = [self.X(c[0]) for c in ln]; ys = [c[1] for c in ln]
                self.ax.plot(xs, ys, color="#2e6da4", lw=1.30, alpha=0.8, zorder=3)

    def label(self, lon, lat, text, size=24.1, color="#1d2b1a", rot=0, ha="center", weight="bold", style="normal"):
        self.ax.text(self.X(lon), lat, text, fontsize=size, color=color, ha=ha, va="center",
                     rotation=rot, fontweight=weight, style=style, zorder=10,
                     path_effects=[pe.withStroke(linewidth=4.55, foreground="white", alpha=0.85)])

    def title(self, title, subtitle=None):
        txt = title if not subtitle else f"{title}\n{subtitle}"
        self.ax.text(0.018, 0.975, txt, transform=self.ax.transAxes, fontsize=33, fontweight="bold",
                     color="#17301f", va="top", ha="left", zorder=20, linespacing=1.35,
                     bbox=dict(boxstyle="round,pad=0.45", fc="white", ec="none", alpha=0.88))
        self.ax.text(0.988, 0.012, CREDIT_MAP, transform=self.ax.transAxes, fontsize=17.8,
                     color="#33424f", ha="right", va="bottom", zorder=20,
                     bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="none", alpha=0.75))
        # north arrow
        self.ax.annotate("", xy=(0.965, 0.955), xytext=(0.965, 0.895), xycoords="axes fraction",
                         arrowprops=dict(arrowstyle="-|>", color="#17301f", lw=2.86), zorder=20)
        self.ax.text(0.965, 0.962, "北", transform=self.ax.transAxes, fontsize=22.5, fontweight="bold",
                     ha="center", va="bottom", color="#17301f", zorder=20,
                     path_effects=[pe.withStroke(linewidth=3.90, foreground="white", alpha=0.9)])

    def poly(self, pts, fc, alpha=0.45, ec=None, hatch=None, lw=1.56, zorder=5):
        p = MplPolygon([(self.X(x), y) for x, y in pts], closed=True, facecolor=fc, alpha=alpha,
                       edgecolor=ec or fc, linewidth=lw, hatch=hatch, zorder=zorder)
        self.ax.add_patch(p); return p

    def save(self, name):
        path = f"{OUT}/{name}"
        self.fig.savefig(path, dpi=100)
        plt.close(self.fig)
        im = Image.open(path)
        if im.size != (W, H):
            im.resize((W, H), Image.LANCZOS).save(path, quality=86)
        print(name, os.path.getsize(path))

US_BOX = (-126, 21.7, -65, 53.9)

# ---------- DEM 3D oblique terrain ----------
def _style_3d(fig, ax, title, subtitle, exag_note):
    fig.patch.set_facecolor("#dfeaf2")
    ax.set_axis_off()
    for pane in (ax.xaxis.pane, ax.yaxis.pane, ax.zaxis.pane):
        pane.set_facecolor((0, 0, 0, 0)); pane.set_edgecolor((0, 0, 0, 0))
    ax.grid(False)
    try:
        ax.set_proj_type("persp", focal_length=0.55)
    except Exception:
        pass
    fig.text(0.04, 0.968, title, fontsize=35.6, fontweight="bold", color="#17301f", va="top", zorder=30,
             bbox=dict(boxstyle="round,pad=0.42", fc="white", ec="none", alpha=0.9))
    fig.text(0.04, 0.895, subtitle, fontsize=23.2, color="#2c4634", va="top", zorder=30,
             bbox=dict(boxstyle="round,pad=0.35", fc="white", ec="none", alpha=0.85))
    if exag_note:  # 首页封面不带参数条（owner 2026-12-17），来源见 SOURCES.md
        fig.text(0.96, 0.03, f"{CREDIT_MAP} · {exag_note}", fontsize=18.7, ha="right",
                 color="#33424f", zorder=30,
                 bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="none", alpha=0.8))
    # north arrow (approx for oblique view: up = north)
    _na = fig.add_axes([0.925, 0.865, 0.04, 0.07]); _na.axis("off"); _na.set_xlim(0, 1); _na.set_ylim(0, 1)
    _na.annotate("", xy=(0.5, 0.95), xytext=(0.5, 0.05),
                 arrowprops=dict(arrowstyle="-|>", color="#17301f", lw=2.86))
    fig.text(0.945, 0.94, "北", fontsize=22.5, fontweight="bold", ha="center", color="#17301f", zorder=30)

def terrain3d_ll(box, zoom, out, title, subtitle, labels, coeff=0.85,
                 view=(34, -58), nx=620, states=False, borders=True, rivers=True, show_credit=True):
    """labels: (lon, lat, text, size, color). coeff = z-degrees per km elevation."""
    lon0, lat0, lon1, lat1 = box
    cos0 = math.cos(math.radians((lat0 + lat1) / 2))
    ny = int(nx * (lat1 - lat0) / ((lon1 - lon0) * cos0))
    lons = np.linspace(lon0, lon1, nx); lats = np.linspace(lat1, lat0, ny)
    LON, LAT = np.meshgrid(lons, lats)
    mos = mosaic(box, zoom)
    elev = sample_dem(LON, LAT, mos)
    def tf(lon, lat):
        return ((lon - lon0) / (lon1 - lon0) * (nx - 1), (lat1 - lat) / (lat1 - lat0) * (ny - 1))
    land = land_mask((ny, nx), tf, box)
    dx = (lon1 - lon0) * 111320 * cos0 / nx; dy = (lat1 - lat0) * 110540 / ny
    rgb = relief_rgb(elev, land, dx, dy, exag=2.3)
    z = np.where(land, np.maximum(smooth(elev, 1), 0), np.maximum(elev, -400) * 0.15) / 1000.0 * coeff
    X = LON * cos0; Y = LAT
    fig = plt.figure(figsize=(20, 13.333), dpi=100)
    ax = fig.add_axes([-0.32, -0.52, 1.64, 1.92], projection="3d")  # 填满画幅，消除下方白带
    ax.plot_surface(X, Y, z, facecolors=rgb, rstride=1, cstride=1, linewidth=0.00,
                    antialiased=False, shade=False)
    zmax = float(z.max()) * 1.25 + 0.4
    ax.set_xlim(lon0 * cos0, lon1 * cos0); ax.set_ylim(lat0, lat1); ax.set_zlim(0, zmax)
    ax.set_box_aspect(((lon1 - lon0) * cos0, lat1 - lat0, zmax))
    ax.view_init(elev=view[0], azim=view[1])
    def z_at(lon, lat):
        e = float(sample_dem(np.array([lon]), np.array([lat]), mos)[0])
        return max(e, 0) / 1000.0 * coeff
    if borders or states:
        colls = []
        if borders: colls.append((COUNTRIES, "#4a3f30", 0.8, 0.8, None))
        if states: colls.append((STATES, "#6b5d4f", 0.4, 0.5, "US"))
        for coll, col, lw, alpha, iso in colls:
            for feat in coll:
                if iso and feat["properties"].get("iso_a2") != iso: continue
                if not overlaps(feat["_bb"], box): continue
                for outer, _ in rings(feat["geometry"]):
                    pts = [(c[0], c[1]) for c in outer if lon0 <= c[0] <= lon1 and lat0 <= c[1] <= lat1]
                    if len(pts) < 3: continue
                    xs = np.array([p[0] for p in pts]); ys = np.array([p[1] for p in pts])
                    es = sample_dem(xs, ys, mos)
                    zs = np.maximum(es, 0) / 1000.0 * coeff + 0.04
                    ax.plot(xs * cos0, ys, zs, color=col, lw=lw, alpha=alpha)
    if rivers:
        for feat in RIVERS:
            if feat["properties"].get("featurecla") != "River": continue
            if feat["properties"].get("scalerank", 9) > 5: continue
            if not overlaps(feat["_bb"], box): continue
            for ln in lines(feat["geometry"]):
                pts = [(c[0], c[1]) for c in ln if lon0 <= c[0] <= lon1 and lat0 <= c[1] <= lat1]
                if len(pts) < 3: continue
                xs = np.array([p[0] for p in pts]); ys = np.array([p[1] for p in pts])
                zs = np.maximum(sample_dem(xs, ys, mos), 0) / 1000.0 * coeff + 0.05
                ax.plot(xs * cos0, ys, zs, color="#2e6da4", lw=1.43, alpha=0.85)
    for lon, lat, text, size, color in labels:
        ax.text(lon * cos0, lat, z_at(lon, lat) + 0.9, text, fontsize=size, fontweight="bold",
                color=color, ha="center", va="center", zorder=20,
                path_effects=[pe.withStroke(linewidth=4.55, foreground="white", alpha=0.9)])
    exag = int(round(coeff * 111 / 10.0)) * 10
    _style_3d(fig, ax, title, subtitle,
              f"立体地势图，垂直夸大约{exag}倍" if show_credit else None)
    fig.savefig(f"{OUT}/{out}", dpi=100)
    plt.close(fig)
    print(out, os.path.getsize(f"{OUT}/{out}"), f"grid {nx}x{ny} zmax {z.max():.2f}")

def hero10():
    terrain3d_ll((-166, 17, -51, 71), 5, "hero10.jpg",
                 "北美洲地形", "西部高山 · 中部平原 · 东部低山（立体地势）",
                 [(-149, 63.5, "阿拉斯加山脉", 29, "#1d2b1a"),
                  (-114, 50, "落基山脉", 34, "#1d2b1a"),
                  (-100, 42, "中央大平原", 34, "#1d2b1a"),
                  (-79, 37.5, "阿巴拉契亚山脉", 29, "#1d2b1a"),
                  (-102, 25, "墨西哥高原", 29, "#1d2b1a"),
                  (-84, 46.8, "五大湖", 27, "#1c4e79"),
                  (-138, 32, "太平洋", 31, "#1c4e79"),
                  (-67, 30, "大西洋", 31, "#1c4e79"),
                  (-136, 67.5, "北冰洋", 29, "#1c4e79"),
                  (-88, 26.5, "墨西哥湾", 27, "#1c4e79")],
                 coeff=1.0, view=(50, -90), nx=540, show_credit=False)

def us_terrain3d():
    terrain3d_ll((-126, 23, -65, 51.5), 6, "us_terrain.jpg",
                 "美国地形", "西部高山 · 中部平原 · 东部低山（立体地势）",
                 [(-113.5, 43.5, "落基山脉", 28.4, "#1d2b1a"),
                  (-121.5, 38.5, "海岸山脉", 19.5, "#1d2b1a"),
                  (-99, 41.5, "中央大平原", 28.4, "#1d2b1a"),
                  (-90.5, 34.5, "密西西比河", 22.5, "#1c4e79"),
                  (-79.5, 36.8, "阿巴拉契亚山脉", 24, "#1d2b1a"),
                  (-84, 46.8, "五大湖", 21, "#1c4e79"),
                  (-104, 50.5, "加拿大", 21, "#44503e"),
                  (-102, 25.8, "墨西哥", 21, "#44503e"),
                  (-95, 26.8, "墨西哥湾", 21, "#1c4e79"),
                  (-120.5, 29, "太平洋", 24, "#1c4e79"),
                  (-69, 32, "大西洋", 24, "#1c4e79")],
                 coeff=1.3, view=(50, -90), nx=540, states=True)

def scene_ant3d():
    xlim, ylim = 47, 47
    nx = ny = 460
    xs = np.linspace(-xlim, xlim, nx); ys = np.linspace(ylim, -ylim, ny)
    X, Y = np.meshgrid(xs, ys)
    r = np.hypot(X, Y); lat = r - 90.0; lon = np.degrees(np.arctan2(X, Y))
    mos = mosaic((-180, -85, 180, -45), 4)
    elev = sample_dem(lon, np.clip(lat, -85, -45), mos)
    elev = np.where(lat < -82, np.maximum(elev, 2600 + 400 * np.cos(np.radians(lon * 2))), elev)
    def tf(lo, la):
        rr = 90 + la
        return ((rr * math.sin(math.radians(lo)) + xlim) / (2 * xlim) * (nx - 1),
                (ylim - rr * math.cos(math.radians(lo))) / (2 * ylim) * (ny - 1))
    land = land_mask((ny, nx), tf, (-180, -90, 180, -40)) | (r < 24)
    ice = land & (lat < -58)
    rgb = relief_rgb(elev, land, 15000, 15000, exag=3.2, ice_mask=ice)
    coeff = 2.2  # z-degrees per km; x/y units are latitude-degrees
    z = np.where(land, np.maximum(smooth(elev, 1), 0), 0) / 1000.0 * coeff
    z = np.where(r > 46, 0, z)
    fig = plt.figure(figsize=(20, 13.333), dpi=100)
    ax = fig.add_axes([-0.26, -0.38, 1.52, 1.66], projection="3d")
    surf = ax.plot_surface(X, Y, z, facecolors=rgb, rstride=1, cstride=1, linewidth=0.00,
                    antialiased=False, shade=False)
    surf.set_zorder(1); ax.computed_zorder = False; ax.dist = 8
    for feat in COUNTRIES:
        if feat["_bb"][1] > -40: continue
        for outer, _ in rings(feat["geometry"]):
            pts = []
            for c in outer:
                rr = 90 + c[1]
                if rr > 46: continue
                pts.append((rr * math.sin(math.radians(c[0])), rr * math.cos(math.radians(c[0]))))
            if len(pts) > 2:
                ax.plot([q[0] for q in pts], [q[1] for q in pts],
                        [0.35] * len(pts), color="#4a6a86", lw=1.30, alpha=0.85)
    # graticule circles + sea-ice schematic ring on the surface plane
    th = np.linspace(0, 2 * np.pi, 200)
    for rr, col, lw, alpha in [(10, "white", 0.8, 0.6), (20, "white", 0.8, 0.6),
                               (30, "white", 0.8, 0.6), (41, "#9fc6e0", 5, 0.5)]:
        ax.plot(rr * np.sin(th), rr * np.cos(th), np.full_like(th, 0.06), color=col, lw=lw, alpha=alpha)
    for la in (-60, -70, -80):
        ax.text(1.5, 90 + la, 0.3, f"{abs(la)}°S", fontsize=17, color="#23405c",
                path_effects=[pe.withStroke(linewidth=3.25, foreground="white", alpha=0.85)])
    ax.set_xlim(-xlim, xlim); ax.set_ylim(-ylim, ylim); ax.set_zlim(0, 11)
    ax.set_box_aspect((94, 94, 11))
    ax.view_init(elev=55, azim=-90)
    def P(lo, la, dz=1.2):
        rr = 90 + la
        e = float(sample_dem(np.array([lo]), np.array([max(la, -85)]), mos)[0])
        if la < -82: e = max(e, 2800)
        return (rr * math.sin(math.radians(lo)), rr * math.cos(math.radians(lo)),
                max(e, 0) / 1000.0 * coeff + dz)
    for lo, la, text, size, color in [
            (-62, -66, "南极半岛", 27, "#17301f"), (160, -79, "横贯南极山脉", 28.4, "#17301f"),
            (128, -73, "东南极冰盖", 29.8, "#2c5878"), (-105, -78, "西南极冰盖", 25.6, "#2c5878"),
            (0, -53, "南大洋", 27, "#1c4e79"), (-58, -51, "南美洲", 19.5, "#44503e")]:
        x, y, zz = P(lo, la)
        ax.text(x, y, zz, text, fontsize=size, fontweight="bold", color=color, ha="center", zorder=20,
                path_effects=[pe.withStroke(linewidth=4.55, foreground="white", alpha=0.9)])
    ax.scatter([0], [0], [P(0, -90)[2]], marker="*", s=260, color="#c0392b",
               edgecolors="white", linewidths=1.56, depthshade=False, zorder=20)
    x, y, zz = 0, 4.5, P(0, -90)[2]
    ax.text(x, y, zz, "南极点", fontsize=24, fontweight="bold", color="#8e2418", ha="center", zorder=20,
            path_effects=[pe.withStroke(linewidth=4.55, foreground="white", alpha=0.9)])
    for name, lo, la in [("长城站", -58.96, -62.22), ("中山站", 76.38, -69.37), ("昆仑站", 77.12, -80.42)]:
        x, y, zz = P(lo, la, dz=0.5)
        ax.scatter([x], [y], [zz], marker="s", s=70, color="#c0392b", edgecolors="white",
                   linewidths=1.43, depthshade=False, zorder=20)
        ax.text(x, y, zz + 1.5, name, fontsize=22.5, fontweight="bold", color="#8e2418", ha="center", zorder=20,
                path_effects=[pe.withStroke(linewidth=3.90, foreground="white", alpha=0.9)])
    _style_3d(fig, ax, "南极洲（南极点俯视 · 立体地势）",
              "冰盖覆盖大陆，海冰范围为示意；科考站位置近似",
              f"垂直夸大约{int(round(coeff * 111 / 10.0)) * 10}倍")
    fig.savefig(f"{OUT}/scene_ant.png", dpi=100)
    plt.close(fig)
    Image.open(f"{OUT}/scene_ant.png").convert("RGB").quantize(colors=256, method=Image.MEDIANCUT).save(f"{OUT}/scene_ant.png", optimize=True)
    print("scene_ant.png", os.path.getsize(f"{OUT}/scene_ant.png"))


def us_terrain():
    m = LLMap(US_BOX, 6, "美国地形", "西部高山 · 中部平原 · 东部低山", exag=1.6)
    m.label(-113.5, 43.5, "落基山脉", 29.8, rot=62)
    m.label(-121.5, 37.5, "海岸山脉", 19.5, rot=68)
    m.label(-99, 41.5, "中央大平原", 29.8)
    m.label(-90.2, 33.5, "密西西比河", 22.5, color="#1c4e79", rot=78)
    m.label(-79.5, 36.8, "阿巴拉契亚山脉", 24.1, rot=-52)
    m.label(-84, 46.8, "五大湖", 21, color="#1c4e79")
    m.label(-104, 49.8, "加拿大", 22.5, color="#44503e")
    m.label(-102, 24.8, "墨西哥", 22.5, color="#44503e")
    m.label(-95, 27.2, "墨西哥湾", 21, color="#1c4e79", style="italic")
    m.label(-122, 30.5, "太平洋", 24, color="#1c4e79", style="italic")
    m.label(-70, 31.5, "大西洋", 24, color="#1c4e79", style="italic")
    m.save("us_terrain.jpg")

def map_usa():
    m = LLMap(US_BOX, 6, "美国农业带分布", "农业带为示意范围", exag=1.1)
    # dairy belt (Great Lakes / Northeast)
    m.poly([(-93, 47.5), (-87, 48), (-82, 46.5), (-76, 45.5), (-68, 46.5), (-68, 43.5),
            (-74, 41.5), (-80, 42), (-86, 43.5), (-91, 44.5), (-93, 45.5)], "#7fb3d5", 0.5, "#2e6da4")
    # corn belt
    m.poly([(-98, 43.5), (-91, 43.8), (-84, 42.5), (-80.5, 41), (-81, 38.5), (-86, 37.8),
            (-92, 38.2), (-97, 39.5), (-98.5, 41.5)], "#f2c94c", 0.55, "#b8860b")
    # wheat: spring (north) + winter (central)
    m.poly([(-112, 49), (-97, 49), (-96.5, 45.5), (-104, 45), (-111, 46.5)], "#d9a05b", 0.55, "#9c6b30")
    m.poly([(-104, 39.5), (-96, 39.8), (-95.5, 35), (-99, 33.5), (-103.5, 34.5), (-104.5, 37)],
           "#d9a05b", 0.55, "#9c6b30")
    # cotton belt
    m.poly([(-102, 34), (-94, 35.5), (-86, 35.2), (-79, 35.5), (-76.5, 34), (-79, 32),
            (-85, 30.8), (-92, 30.5), (-98, 29.5), (-101.5, 31.5)], "#e8e3d8", 0.65, "#8a7f6a", hatch="..")
    m.label(-79, 44.8, "乳畜带", 35.6)
    m.label(-89.5, 40.8, "玉米带", 28.4)
    m.label(-104, 47.2, "小麦区", 25.6)
    m.label(-100, 36.8, "小麦区", 22.5)
    m.label(-88, 32.6, "棉花带", 35.6)
    m.label(-90.2, 30.0, "密西西比河", 18, color="#1c4e79", rot=70)
    m.label(-84, 46.8, "五大湖", 19.5, color="#1c4e79")
    m.label(-114, 40, "西部高原山地\n（畜牧和灌溉农业）", 19.5, color="#4a3a22")
    m.save("map_usa.jpg")

def scene_usa():
    lat_t = 39.0
    lons = np.linspace(-124.5, -66, 1600)
    mos = mosaic(US_BOX, 6)
    elev = sample_dem(lons, np.full_like(lons, lat_t), mos)
    # smooth ~0.35 deg window, keep ocean at 0 for fill baseline
    k = 15
    elev_s = np.convolve(np.pad(elev, k // 2, mode="edge"), np.ones(k) / k, mode="valid")[:len(elev)]
    land_elev = np.maximum(elev_s, 0)
    fig = plt.figure(figsize=(20, 13.333), dpi=100)
    ax = fig.add_axes([0.065, 0.125, 0.905, 0.555])
    # hypsometric fill by segments
    stops = LAND_STOPS
    for i in range(len(lons) - 1):
        e = land_elev[i]
        col = tuple(np.interp(e, [s[0] for s in stops], [s[1][c] for s in stops]) for c in range(3))
        ax.fill_between(lons[i:i+2], 0, land_elev[i:i+2], color=col, lw=0.00)
    ax.plot(lons, land_elev, color="#5a4230", lw=3.0)
    ax.set_xlim(-124.5, -66); ax.set_ylim(0, 4300)
    ax.set_xlabel("经度（沿北纬39°自西向东）", fontsize=22.5)
    ax.set_ylabel("海拔（米）", fontsize=22.5)
    ax.tick_params(labelsize=18)
    ax.grid(axis="y", alpha=0.3); ax.set_axisbelow(True)
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    notes = [(-122.5, 900, "太平洋沿岸"), (-119.5, 3600, "内华达山脉"), (-112, 3300, "西部高原山地"),
             (-106, 3950, "落基山脉"), (-96, 1500, "中央大平原"), (-79, 1900, "阿巴拉契亚山脉\n（东部低山）"),
             (-70, 900, "大西洋沿岸")]
    for lon, y, txt in notes:
        ax.annotate(txt, xy=(lon, np.interp(lon, lons, land_elev)), xytext=(lon, y),
                    fontsize=22.5, fontweight="bold", ha="center", color="#17301f",
                    arrowprops=dict(arrowstyle="-", color="#666", lw=1.30),
                    path_effects=[pe.withStroke(linewidth=3.90, foreground="white", alpha=0.9)])
    ax.text(-97, 4080, "山地 — 平原 — 低山：地势中部低、东西两侧高", fontsize=24.1, ha="center",
            color="#7a4a21", fontweight="bold")
    fig.text(0.03, 0.955, "美国地形剖面（沿北纬39°）", fontsize=34.3, fontweight="bold", color="#17301f", va="top")
    fig.text(0.03, 0.905, "真实高程采样绘制，剖面经平滑；纵轴放大，坡度不按真实比例", fontsize=21, color="#44503e", va="top")
    fig.text(0.985, 0.015, CREDIT_MAP, fontsize=17.8, ha="right", color="#33424f")
    # oblique 3D terrain band with transect line
    box = US_BOX; cos0 = math.cos(math.radians(37.75))
    nx, ny = 420, 238
    LON, LAT = np.meshgrid(np.linspace(box[0], box[2], nx), np.linspace(box[3], box[1], ny))
    e2 = sample_dem(LON, LAT, mos)
    def tf(lon, lat):
        return ((lon - box[0]) / (box[2] - box[0]) * (nx - 1), (box[3] - lat) / (box[3] - box[1]) * (ny - 1))
    land = land_mask((ny, nx), tf, box)
    rgb = relief_rgb(e2, land, 16000, 21000, 1.4)
    coeff = 1.3
    z2 = np.where(land, np.maximum(smooth(e2, 1), 0), 0) / 1000.0 * coeff
    inset = fig.add_axes([0.50, 0.665, 0.47, 0.28], projection="3d")
    _surf = inset.plot_surface(LON * cos0, LAT, z2, facecolors=rgb, rstride=1, cstride=1,
                       linewidth=0.00, antialiased=False, shade=False)
    _surf.set_zorder(1); inset.computed_zorder = False
    tlons = np.linspace(-124.5, -66, 200)
    tz = np.maximum(sample_dem(tlons, np.full_like(tlons, lat_t), mos), 0) / 1000.0 * coeff + 0.12
    inset.plot(tlons * cos0, np.full_like(tlons, lat_t), tz, color="#c0392b", lw=3.38, zorder=10)
    inset.set_xlim(box[0] * cos0, box[2] * cos0); inset.set_ylim(box[1], box[3]); inset.set_zlim(0, 6.2)
    inset.set_box_aspect(((box[2] - box[0]) * cos0, box[3] - box[1], 4.6))
    inset.view_init(elev=50, azim=-90); inset.dist = 7.0
    inset.set_axis_off()
    for pane in (inset.xaxis.pane, inset.yaxis.pane, inset.zaxis.pane):
        pane.set_facecolor((0, 0, 0, 0)); pane.set_edgecolor((0, 0, 0, 0))
    fig.text(0.965, 0.645, "剖面线位置（39°N，红线）· 立体地势垂直夸大约140倍", ha="right", fontsize=18,
             color="#8e2418", fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="none", alpha=0.85))
    fig.savefig(f"{OUT}/scene_usa.png", dpi=100)
    plt.close(fig)
    Image.open(f"{OUT}/scene_usa.png").convert("RGB").quantize(colors=256, method=Image.MEDIANCUT).save(f"{OUT}/scene_usa.png", optimize=True)
    print("scene_usa.png", os.path.getsize(f"{OUT}/scene_usa.png"),
          "elev range", float(land_elev.min()), float(land_elev.max()))

def scene_ant():
    # South polar azimuthal: x=r*sin(lon), y=r*cos(lon), r=90+lat (deg)
    xlim, ylim = 64, 42.67
    nx, ny = 1900, 1267
    xs = np.linspace(-xlim, xlim, nx); ys = np.linspace(ylim, -ylim, ny)
    X, Y = np.meshgrid(xs, ys)
    r = np.hypot(X, Y)
    lat = r - 90.0
    lon = np.degrees(np.arctan2(X, Y))
    box = (-180, -90, 180, -45)
    mos = mosaic((-180, -85, 180, -45), 4)
    elev = sample_dem(lon, np.clip(lat, -85, -45), mos)
    # interior ice plateau: beyond DEM latitude limit use plateau heights (approx, labelled)
    interior = lat < -82
    elev = np.where(interior, np.maximum(elev, 2600 + 400 * np.cos(np.radians(lon * 2))), elev)
    def tf(lo, la):
        rr = 90 + la
        px = (rr * math.sin(math.radians(lo)) + xlim) / (2 * xlim) * (nx - 1)
        py = (ylim - rr * math.cos(math.radians(lo))) / (2 * ylim) * (ny - 1)
        return (px, py)
    land = land_mask((ny, nx), tf, (-180, -90, 180, -40))
    land = land | (r < 24)  # ensure continent interior filled (polygon ring encloses pole)
    ice = land & (lat < -58)
    rgb = relief_rgb(elev, land, 9000, 9000, exag=2.2, ice_mask=ice)
    # fade outside 45S circle to pale ocean
    outside = r > 45
    rgb[outside] = rgb[outside] * 0.35 + np.array([0.82, 0.88, 0.93]) * 0.65
    fig = plt.figure(figsize=(20, 13.333), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.imshow(rgb, extent=[-xlim, xlim, -ylim, ylim], origin="upper", interpolation="bilinear", zorder=1)
    ax.set_xlim(-xlim, xlim); ax.set_ylim(-ylim, ylim); ax.set_aspect("equal"); ax.axis("off")
    # sea-ice schematic ring
    ax.add_patch(Circle((0, 0), 41, fill=False, ec="#bcd6e8", lw=13.00, alpha=0.45, zorder=2))
    # graticule
    for la in (-60, -70, -80):
        ax.add_patch(Circle((0, 0), 90 + la, fill=False, ec="white", lw=1.04, alpha=0.55, zorder=3))
        ax.text(1.2, 90 + la, f"{abs(la)}°S", fontsize=17, color="#23405c", zorder=9,
                path_effects=[pe.withStroke(linewidth=3.25, foreground="white", alpha=0.85)])
    for lo in range(0, 360, 30):
        a = math.radians(lo if lo <= 180 else lo - 360)
        ax.plot([0, 45 * math.sin(a)], [0, 45 * math.cos(a)], color="white", lw=0.78, alpha=0.4, zorder=3)
    # coastlines
    for feat in COUNTRIES:
        if feat["_bb"][1] > -40: continue
        for outer, _ in rings(feat["geometry"]):
            pts = []
            for c in outer:
                rr = 90 + c[1]
                if rr > 46: continue
                pts.append((rr * math.sin(math.radians(c[0])), rr * math.cos(math.radians(c[0]))))
            ax.plot([p[0] for p in pts], [p[1] for p in pts], color="#4a6a86", lw=1.43, alpha=0.9, zorder=4)
    def lab(lo, la, text, size=24, color="#17301f", rot=0, ha="center"):
        rr = 90 + la
        ax.text(rr * math.sin(math.radians(lo)), rr * math.cos(math.radians(lo)), text, fontsize=size,
                color=color, ha=ha, va="center", rotation=rot, fontweight="bold", zorder=10,
                path_effects=[pe.withStroke(linewidth=4.55, foreground="white", alpha=0.9)])
    lab(-62, -66, "南极半岛", 27, rot=55)
    lab(160, -79, "横贯南极山脉", 28.4, rot=-38)
    lab(128, -73, "东南极冰盖", 29.8, color="#2c5878")
    lab(-105, -78, "西南极冰盖", 25.6, color="#2c5878")
    lab(0, -52, "南大洋", 24, color="#1c4e79")
    lab(-58, -50.5, "南美洲", 19.5, color="#44503e")
    lab(140, -49, "澳大利亚", 18, color="#44503e")
    # pole + stations
    ax.plot([0], [0], marker="*", ms=17, color="#c0392b", mec="white", mew=1.2, zorder=11)
    ax.text(1.6, -1.8, "南极点", fontsize=24, fontweight="bold", color="#8e2418", zorder=11,
            path_effects=[pe.withStroke(linewidth=4.55, foreground="white", alpha=0.9)])
    stations = [("长城站", -58.96, -62.22, -8, 3), ("中山站", 76.38, -69.37, 7, 2.5),
                ("昆仑站", 77.12, -80.42, 8, -1)]
    for name, lo, la, dx, dy in stations:
        rr = 90 + la
        x, y = rr * math.sin(math.radians(lo)), rr * math.cos(math.radians(lo))
        ax.plot([x], [y], marker="s", ms=8, color="#c0392b", mec="white", mew=1.2, zorder=11)
        ax.annotate(name, xy=(x, y), xytext=(x + dx, y + dy), fontsize=22.5, fontweight="bold",
                    color="#8e2418", ha="center", zorder=11,
                    arrowprops=dict(arrowstyle="-", color="#8e2418", lw=1.30),
                    path_effects=[pe.withStroke(linewidth=3.90, foreground="white", alpha=0.9)])
    ax.text(0.018, 0.975, "南极洲（南极点俯视）\n冰盖覆盖大陆，海冰范围为示意", transform=ax.transAxes,
            fontsize=33, fontweight="bold", color="#17301f", va="top", ha="left", zorder=20, linespacing=1.35,
            bbox=dict(boxstyle="round,pad=0.45", fc="white", ec="none", alpha=0.88))
    ax.text(0.988, 0.012, CREDIT_MAP + " · 科考站位置近似", transform=ax.transAxes, fontsize=17.8,
            color="#33424f", ha="right", va="bottom", zorder=20,
            bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="none", alpha=0.75))
    fig.savefig(f"{OUT}/scene_ant.png", dpi=100)
    plt.close(fig)
    print("scene_ant.png", os.path.getsize(f"{OUT}/scene_ant.png"))

# ---------- Real photos (Wikimedia Commons / NASA) ----------
PHOTOS = [
    # out, commons title, caption title, caption sub, focal (fx, fy)
    ("hero11.jpg", "File:Antarctica landscape - Flickr - szeke (2).jpg",
     "极地地区 · 南极冰原", "冰盖与海冰覆盖的白色大陆", (0.5, 0.5)),
    ("us_chinatown.jpg", "File:2017 Dragon Gate San Francisco.jpg",
     "旧金山唐人街龙门", "美国华人聚居区——唐人街是华人移民文化的重要地标", (0.5, 0.45)),
    ("amazon.jpg", "File:Aerial view of the Amazon Rainforest.jpg",
     "亚马孙雨林与河流", "蜿蜒的河流穿行于茂密的热带雨林", (0.5, 0.5)),
    ("br_amazon.jpg", "File:Brazil-00288 - Meeting of Waters (48962057606).jpg",
     "玛瑙斯附近的“黑白河汇流”", "内格罗河（黑水）与索利蒙伊斯河（白水）并流而不相混", (0.5, 0.5)),
    ("coffee.jpg", "File:Carmo de Minas MG Brasil - Cafezal - panoramio.jpg",
     "米纳斯吉拉斯州的咖啡园", "巴西是世界最大的咖啡生产国和出口国", (0.5, 0.30)),
    ("br_coffee.jpg", "File:Cafezal em Flor.jpg",
     "盛花期的咖啡园", "咖啡主要产于东南部高原，经桑托斯等港口出口", (0.5, 0.5)),
    ("forest_loss.jpg", "File:Fires and Deforestation on the Amazon Frontier, Rondonia, Brazil - August 12, 2007.jpg",
     "朗多尼亚州的森林砍伐（NASA卫星影像）", "沿公路呈“鱼骨状”展开的开垦地与火点", (0.5, 0.5)),
    ("polar_bear.jpg", "File:Female polar bear (Ursus maritimus) with cub, Svalbard.jpg",
     "北极熊母子（斯瓦尔巴群岛）", "北极熊依赖海冰捕食海豹，是北极地区的代表动物", (0.5, 0.5)),
    ("polar_penguin.jpg", "File:Baily's Head chinstrap penguin colony - Deception Island, Antarctica.jpg",
     "南极帽带企鹅群落（迪塞普申岛）", "企鹅是南极地区的代表动物", (0.5, 0.5)),
]

def clean_html(s):
    return re.sub(r"\s+", " ", re.sub("<[^>]+>", "", s or "")).strip()

def commons_info(title):
    cache = f"{OUT}/photos/info_cache.json"
    cached = {}
    if os.path.exists(cache):
        cached = json.load(open(cache))
    if title in cached:
        return cached[title]
    p = {"action": "query", "format": "json", "titles": title, "prop": "imageinfo",
         "iiprop": "url|size|extmetadata", "iiurlwidth": 3000}
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(p)
    req = urllib.request.Request(url, headers={"User-Agent": "MuseCourseware/1.0"})
    d = json.load(urllib.request.urlopen(req, timeout=60))
    page = list(d["query"]["pages"].values())[0]
    ii = page["imageinfo"][0]
    em = ii.get("extmetadata", {})
    info = {
        "title": page["title"], "thumburl": ii.get("thumburl") or ii["url"],
        "descurl": ii.get("descriptionurl", ""),
        "width": ii.get("width"), "height": ii.get("height"),
        "license": clean_html(em.get("LicenseShortName", {}).get("value", "?")),
        "artist": clean_html(em.get("Artist", {}).get("value", "?")),
        "credit": clean_html(em.get("Credit", {}).get("value", "")),
    }
    cached[title] = info
    json.dump(cached, open(cache, "w"), ensure_ascii=False)
    return info

def make_photo(out, title, cap_t, cap_s, focal):
    info = commons_info(title)
    import hashlib
    raw = f"{OUT}/photos/{out}.{hashlib.md5(title.encode()).hexdigest()[:8]}.src.jpg"
    if not os.path.exists(raw):
        req = urllib.request.Request(info["thumburl"], headers={"User-Agent": "MuseCourseware/1.0"})
        data = urllib.request.urlopen(req, timeout=120).read()
        with open(raw, "wb") as fh:
            fh.write(data)
    im = Image.open(raw).convert("RGB")
    # center/focal crop to 3:2
    tw, th = W, H
    scale = max(tw / im.width, th / im.height)
    nw, nh = int(im.width * scale + 0.5), int(im.height * scale + 0.5)
    im = im.resize((nw, nh), Image.LANCZOS)
    x0 = int(min(max(focal[0] * nw - tw / 2, 0), nw - tw))
    y0 = int(min(max(focal[1] * nh - th / 2, 0), nh - th))
    im = im.crop((x0, y0, x0 + tw, y0 + th))
    im = ImageEnhance.Contrast(im).enhance(1.05)
    im = ImageEnhance.Color(im).enhance(1.07)
    im = ImageEnhance.Sharpness(im).enhance(1.15)
    # caption bar
    bar = Image.new("RGBA", (W, 142), (12, 26, 20, 182))
    im.paste(Image.alpha_composite(im.crop((0, H - 142, W, H)).convert("RGBA"), bar).convert("RGB"), (0, H - 142))
    dr = ImageDraw.Draw(im)
    dr.text((48, H - 128), cap_t, font=ImageFont.truetype(FONTB, 54), fill=(255, 255, 255))
    dr.text((48, H - 60), cap_s, font=ImageFont.truetype(FONT, 36), fill=(225, 238, 228))
    credit = f"照片: {info['artist'][:30]} / Wikimedia Commons · {info['license']}"
    fnt = ImageFont.truetype(FONT, 30)
    twd = dr.textlength(credit, font=fnt)
    dr.text((W - 56 - twd, H - 54), credit, font=fnt, fill=(205, 220, 210))
    im.save(f"{OUT}/{out}", quality=86)
    print(out, im.size, os.path.getsize(f"{OUT}/{out}"), "|", info["license"], "|", info["artist"][:50])
    return info

def main():
    sources = []
    for out, title, cap_t, cap_s, focal in PHOTOS:
        info = make_photo(out, title, cap_t, cap_s, focal)
        sources.append((out, info))
    hero10(); us_terrain3d(); map_usa(); scene_usa(); scene_ant3d()
    with open(f"{OUT}/SOURCES.md", "w") as fh:
        fh.write("# Geo7b subset C — sources\n\n")
        fh.write("## Real photos (Wikimedia Commons / NASA), cropped to 2000x1333, caption bar added\n\n")
        fh.write("| Output | Commons filename | Author | License | Source page |\n|---|---|---|---|---|\n")
        for out, i in sources:
            fh.write(f"| {out} | {i['title']} | {i['artist']} | {i['license']} | {i['descurl']} |\n")
        fh.write("\n## Real-data maps / profile\n\n")
        fh.write("- hero10.jpg, us_terrain.jpg, scene_ant.png (DEM 3D oblique terrain, vertical exaggeration noted on image), map_usa.jpg, scene_usa.png (profile + oblique inset): "
                 "coastlines/borders/rivers/lakes from Natural Earth 50m GeoJSON "
                 "(nvkelso/natural-earth-vector, public domain); elevation/bathymetry from "
                 "Terrarium tiles (s3.amazonaws.com/elevation-tiles-prod, "
                 "elev=(R*256+G+B/256)-32768), hillshade + hypsometric tint rendered locally.\n")
        fh.write("- Schematic overlays (labelled 示意 on the image): US agriculture belts (map_usa), "
                 "Antarctic sea-ice ring (scene_ant). Research-station positions approximate. "
                 "Antarctic interior (>82S) plateau heights approximated where Mercator DEM ends.\n")
        fh.write("- scene_usa.png: elevation sampled along 39N from Terrarium DEM, smoothed; "
                 "vertical exaggeration noted on image.\n")
    print("SOURCES.md written")

if __name__ == "__main__":
    main()
