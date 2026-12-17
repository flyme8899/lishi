#!/usr/bin/env python3
"""geo7b subset B: real photos (Wikimedia PD/CC) + DEM 3D terrain + real-data maps.
Data: Natural Earth 50m GeoJSON, Terrarium elevation tiles, Wikimedia Commons."""
import json, math, os, re, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.collections import PolyCollection, LineCollection
from matplotlib.patches import Polygon as MplPolygon, FancyBboxPatch, Patch, Circle
from matplotlib.path import Path
from matplotlib.patches import PathPatch
import matplotlib.patheffects as pe
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

OUT = '/tmp/geo7b-real/b'
CACHE = os.path.join(OUT, 'cache')
os.makedirs(CACHE, exist_ok=True)
W, H = 2000, 1333
UA = {'User-Agent': 'lishi-courseware/1.0 (educational use)'}

for f in ['/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',
          '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc']:
    try: font_manager.fontManager.addfont(f)
    except Exception as e: print('font', f, e)
plt.rcParams['font.family'] = 'Noto Sans CJK JP'
plt.rcParams['axes.unicode_minus'] = False
HALO = [pe.withStroke(linewidth=3.90, foreground='white', alpha=0.85)]
HALO_D = [pe.withStroke(linewidth=3.90, foreground='black', alpha=0.45)]

# ---------------- Natural Earth ----------------
def load_geo(name):
    with open(os.path.join(CACHE, name + '.geojson'), encoding='utf-8') as fh:
        return json.load(fh)['features']

COUNTRIES = load_geo('ne_50m_admin_0_countries')
RIVERS = load_geo('ne_50m_rivers_lake_centerlines')
LAKES = load_geo('ne_50m_lakes')
COAST = load_geo('ne_50m_coastline')

def geom_polys(geom):
    """yield list of rings (each Nx2) for Polygon/MultiPolygon"""
    if not geom: return
    t, c = geom['type'], geom['coordinates']
    if t == 'Polygon':
        yield [np.asarray(r, float) for r in c]
    elif t == 'MultiPolygon':
        for poly in c:
            yield [np.asarray(r, float) for r in poly]

def geom_lines(geom):
    if not geom: return
    t, c = geom['type'], geom['coordinates']
    if t == 'LineString':
        yield np.asarray(c, float)
    elif t == 'MultiLineString':
        for line in c:
            yield np.asarray(line, float)

def ring_bbox(r):
    return r[:, 0].min(), r[:, 1].min(), r[:, 0].max(), r[:, 1].max()

def overlaps(bb, bbox):
    return not (bb[2] < bbox[0] or bb[0] > bbox[2] or bb[3] < bbox[1] or bb[1] > bbox[3])

# ---------------- DEM (Terrarium) ----------------
def fetch_tile(z, x, y):
    p = os.path.join(CACHE, 'terrarium', str(z), str(x), f'{y}.png')
    if os.path.exists(p) and os.path.getsize(p) > 0:
        return p
    os.makedirs(os.path.dirname(p), exist_ok=True)
    url = f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png'
    data = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()
    with open(p, 'wb') as fh: fh.write(data)
    return p

def dem_grid(bbox, nx, ny, zoom=None):
    """Sample elevation (m) on lon/lat-linear grid. Returns elev[ny,nx] (row0=north), lons, lats."""
    lon0, lat0, lon1, lat1 = bbox
    span = max(lon1 - lon0, 0.1)
    z = int(round(math.log2(nx * 360.0 / (256.0 * span))))
    z = zoom if zoom else max(3, min(11, z))
    n = 2 ** z
    def tile_x(lon): return (lon + 180.0) / 360.0 * n
    def tile_y(lat):
        lat = np.clip(lat, -85.0, 85.0)
        return (1.0 - np.arcsinh(np.tan(np.radians(lat))) / math.pi) / 2.0 * n
    x0, x1 = int(math.floor(tile_x(lon0))), int(math.floor(tile_x(lon1)))
    y0, y1 = int(math.floor(tile_y(lat1))), int(math.floor(tile_y(lat0)))
    x0 = max(0, x0); x1 = min(n - 1, x1); y0 = max(0, y0); y1 = min(n - 1, y1)
    jobs = [(z, x, y) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1)]
    print(f'  DEM z={z} tiles={len(jobs)} bbox={bbox}')
    with ThreadPoolExecutor(max_workers=10) as ex:
        list(ex.map(lambda j: fetch_tile(*j), jobs))
    tw, th = (x1 - x0 + 1) * 256, (y1 - y0 + 1) * 256
    img = np.zeros((th, tw, 3), dtype=np.float64)
    for (zz, x, y) in jobs:
        a = np.asarray(Image.open(fetch_tile(zz, x, y)).convert('RGB'), dtype=np.float64)
        img[(y - y0) * 256:(y - y0 + 1) * 256, (x - x0) * 256:(x - x0 + 1) * 256] = a
    elev_img = (img[:, :, 0] * 256 + img[:, :, 1] + img[:, :, 2] / 256.0) - 32768.0
    lons = np.linspace(lon0, lon1, nx)
    lats = np.linspace(lat1, lat0, ny)  # north first
    px = (tile_x(lons) - x0) * 256.0
    py = (tile_y(lats) - y0) * 256.0
    # bilinear sample
    x_lo = np.clip(np.floor(px).astype(int), 0, tw - 2); fx = np.clip(px - x_lo, 0, 1)
    y_lo = np.clip(np.floor(py).astype(int), 0, th - 2); fy = np.clip(py - y_lo, 0, 1)
    X, Y = np.meshgrid(x_lo, y_lo)
    FX, FY = np.meshgrid(fx, fy)
    elev = (elev_img[Y, X] * (1 - FX) * (1 - FY) + elev_img[Y, X + 1] * FX * (1 - FY)
            + elev_img[Y + 1, X] * (1 - FX) * FY + elev_img[Y + 1, X + 1] * FX * FY)
    return elev, lons, lats

def sample_elev(elev, lons, lats, lon, lat):
    """bilinear; lats descending"""
    fx = (lon - lons[0]) / (lons[-1] - lons[0]) * (len(lons) - 1)
    fy = (lats[0] - lat) / (lats[0] - lats[-1]) * (len(lats) - 1)
    x = int(np.clip(math.floor(fx), 0, len(lons) - 2)); y = int(np.clip(math.floor(fy), 0, len(lats) - 2))
    tx, ty = np.clip(fx - x, 0, 1), np.clip(fy - y, 0, 1)
    return float(elev[y, x] * (1 - tx) * (1 - ty) + elev[y, x + 1] * tx * (1 - ty)
                 + elev[y + 1, x] * (1 - tx) * ty + elev[y + 1, x + 1] * tx * ty)

# ---------------- relief colouring ----------------
def ramp(stops, vals):
    """stops: list of (elev, (r,g,b) 0-255); vals array -> rgb float array [...,3] 0-1"""
    xs = np.array([s[0] for s in stops], float)
    cols = np.array([s[1] for s in stops], float) / 255.0
    out = np.stack([np.interp(vals, xs, cols[:, i]) for i in range(3)], axis=-1)
    return out

GREEN = [(-10, (102, 156, 88)), (150, (126, 172, 100)), (400, (152, 182, 106)),
         (800, (191, 196, 130)), (1400, (203, 178, 122)), (2200, (176, 138, 94)),
         (3200, (138, 106, 82)), (4500, (226, 222, 212))]
ARID = [(-10, (226, 196, 138)), (200, (218, 182, 120)), (600, (208, 164, 102)),
        (1200, (201, 154, 99)), (2000, (176, 127, 82)), (3000, (140, 108, 84)),
        (4500, (226, 222, 212))]
OCEAN = [(-7000, (52, 96, 140)), (-3500, (74, 122, 164)), (-1200, (110, 156, 194)),
         (-200, (148, 188, 218)), (0, (168, 204, 228))]

DESERTS = [  # lon0,lat0,lon1,lat1,strength
    (-18, 15, 36, 33, 1.0), (33, 11, 60, 33, 1.0), (11, -31, 31, -17, 0.9),
    (112, -33, 142, -17, 0.95), (39, 4, 52, 17, 0.55), (44, 36, 90, 48, 0.8),
    (-118, 24, -102, 40, 0.8), (17, -34, 21, -26, 0.7)]

def smoothstep(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)

def aridity(lons, lats):
    LON, LAT = np.meshgrid(lons, lats)
    m = np.zeros_like(LON)
    for (a, b, c, d, s) in DESERTS:
        f = 3.0
        w = (smoothstep(a - f, a + f, LON) * (1 - smoothstep(c - f, c + f, LON))
             * smoothstep(b - f, b + f, LAT) * (1 - smoothstep(d - f, d + f, LAT)))
        m = np.maximum(m, w * s)
    return m

def relief_rgb(elev, lons, lats, shade_exagg=6.0):
    latc = float(np.mean(lats))
    dx_m = abs(lons[1] - lons[0]) * 111320.0 * max(math.cos(math.radians(latc)), 0.15)
    dy_m = abs(lats[1] - lats[0]) * 110570.0
    # smooth a touch for shading
    e = elev.copy()
    gy, gx = np.gradient(e, dy_m, dx_m)  # gy: row direction = southward
    gx = gx * shade_exagg; gy = gy * shade_exagg
    # light from NW, altitude 45deg: normal dot light
    nx_, ny_, nz_ = -gx, gy, np.ones_like(gx)  # y north = -row dir
    norm = np.sqrt(nx_ ** 2 + ny_ ** 2 + nz_ ** 2)
    lx, ly, lz = -0.5, 0.5, math.sqrt(0.5)
    hs = np.clip((nx_ * lx + ny_ * ly + nz_ * lz) / norm, 0, 1)
    shade = 0.54 + 0.70 * hs
    ar = aridity(lons, lats)
    land = ramp(GREEN, np.maximum(elev, 0)) * (1 - ar[..., None]) + ramp(ARID, np.maximum(elev, 0)) * ar[..., None]
    # cold north pale tint
    LAT = np.meshgrid(lons, lats)[1]
    cold = smoothstep(63, 72, LAT)[..., None]
    land = land * (1 - 0.45 * cold) + np.array([0.82, 0.84, 0.78]) * 0.45 * cold
    ocean = ramp(OCEAN, np.minimum(elev, 0))
    rgb = np.where((elev >= 0)[..., None], land, ocean)
    shade_all = np.where(elev >= 0, shade, 0.88 + 0.20 * hs)
    rgb = np.clip(rgb * shade_all[..., None], 0, 1)
    rgb = np.clip((rgb - 0.5) * 1.14 + 0.5, 0, 1)  # saturation/contrast lift
    return rgb

# ---------------- shared map furniture ----------------
def new_fig():
    fig = plt.figure(figsize=(20, 13.333), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_axis_off()
    return fig, ax

def title_box(ax, title, sub=None):
    txt = title + (('\n' + sub) if sub else '')
    ax.text(0.045, 0.95, txt, transform=ax.transAxes, fontsize=33, fontweight='bold',
            color='#1d2b33', va='top', ha='left', linespacing=1.35, zorder=60,
            bbox=dict(boxstyle='round,pad=0.45', fc='white', ec='#9db3bd', alpha=0.88))

def credit(ax, text='底图: Natural Earth / 高程: Terrarium'):
    ax.text(0.955, 0.035, text, transform=ax.transAxes, fontsize=19.6, color='#1d3542',
            va='bottom', ha='right', zorder=60,
            bbox=dict(boxstyle='round,pad=0.35', fc='white', ec='none', alpha=0.78))

def north_arrow(ax, x=0.94, y=0.87):
    ax.annotate('', xy=(x, y + 0.045), xytext=(x, y), xycoords='axes fraction',
                arrowprops=dict(arrowstyle='-|>', color='#1d2b33', lw=2.86), zorder=60)
    ax.text(x, y + 0.052, '北', transform=ax.transAxes, fontsize=24, fontweight='bold',
            ha='center', va='bottom', color='#1d2b33', zorder=60, path_effects=HALO)

def label(ax, x, y, s, size=24.1, color='#1d2b33', ha='center', va='center', bold=False, rot=0, z=55):
    ax.text(x, y, s, fontsize=size, color=color, ha=ha, va=va, rotation=rot, zorder=z,
            fontweight='bold' if bold else 'normal', path_effects=HALO)

def legend_box(ax, items, loc=(0.018, 0.03), title=None, fontsize=22.5):
    handles = [Patch(fc=c, ec='#5a6b72', label=t) for t, c in items]
    leg = ax.legend(handles=handles, loc='lower left', bbox_to_anchor=loc, fontsize=fontsize,
                    framealpha=0.92, title=title, title_fontsize=fontsize + 1, borderpad=0.7,
                    labelspacing=0.45, handlelength=1.4, handleheight=1.1)
    leg.set_zorder(60)
    return leg

def save(fig, name):
    path = os.path.join(OUT, name)
    fig.savefig(path, dpi=100)
    if name.endswith('.png'):
        Image.open(path).convert('RGB').quantize(colors=256, method=Image.MEDIANCUT).save(path, optimize=True)
    plt.close(fig)
    print('saved', name, os.path.getsize(path))
    return path

def fit_bbox(center_lon, center_lat, span_lat):
    span_lon = 1.5 * span_lat / max(math.cos(math.radians(center_lat)), 0.2)
    return (center_lon - span_lon / 2, center_lat - span_lat / 2,
            center_lon + span_lon / 2, center_lat + span_lat / 2)

# ---------------- flat map ----------------
def flat_base(bbox, shade_exagg=6.0, lighten=0.0, borders=True, rivers=True, zoom=6):
    fig, ax = new_fig()
    elev, lons, lats = dem_grid(bbox, W, H, zoom=zoom)
    rgb = relief_rgb(elev, lons, lats, shade_exagg)
    if lighten > 0:
        rgb = rgb * (1 - lighten) + lighten
    ax.imshow(rgb, extent=[bbox[0], bbox[2], bbox[1], bbox[3]], origin='upper',
              aspect='auto', interpolation='bilinear', zorder=1)
    ax.set_xlim(bbox[0], bbox[2]); ax.set_ylim(bbox[1], bbox[3])
    # lakes
    for f in LAKES:
        for rings in geom_polys(f['geometry']):
            if overlaps(ring_bbox(rings[0]), bbox):
                ax.add_patch(MplPolygon(rings[0], closed=True, fc='#8fbfdf', ec='#4a7fa5',
                                        lw=0.91, alpha=0.95, zorder=3))
    if rivers:
        for f in RIVERS:
            for line in geom_lines(f['geometry']):
                if overlaps(ring_bbox(line), bbox):
                    ax.plot(line[:, 0], line[:, 1], color='#3a7ca5', lw=1.04, alpha=0.75, zorder=4)
    if borders:
        for f in COUNTRIES:
            for rings in geom_polys(f['geometry']):
                if overlaps(ring_bbox(rings[0]), bbox):
                    ax.add_patch(MplPolygon(rings[0], closed=True, fill=False,
                                            ec='#4c4c44', lw=0.72, alpha=0.55, zorder=5))
    for f in COAST:
        for line in geom_lines(f['geometry']):
            if overlaps(ring_bbox(line), bbox):
                ax.plot(line[:, 0], line[:, 1], color='#2f4f5f', lw=1.30, alpha=0.9, zorder=6)
    # graticule
    span = bbox[2] - bbox[0]
    step = 20 if span > 90 else 10 if span > 35 else 5
    for lon in np.arange(math.ceil(bbox[0] / step) * step, bbox[2], step):
        ax.axvline(lon, color='white', lw=0.78, alpha=0.35, zorder=2)
        ax.text(lon, bbox[1] + (bbox[3] - bbox[1]) * 0.008,
                f'{abs(lon):.0f}°{"E" if lon >= 0 else "W"}', fontsize=18.7, ha='center',
                va='bottom', color='#33505e', zorder=50, path_effects=HALO)
    for lat in np.arange(math.ceil(bbox[1] / step) * step, bbox[3], step):
        ax.axhline(lat, color='white', lw=0.78, alpha=0.35, zorder=2)
        ax.text(bbox[0] + span * 0.006, lat, f'{abs(lat):.0f}°{"N" if lat >= 0 else "S"}',
                fontsize=18.7, ha='left', va='center', color='#33505e', zorder=50, path_effects=HALO)
    # scale bar
    latc = (bbox[1] + bbox[3]) / 2
    km_per_deg = 111.32 * math.cos(math.radians(latc))
    target_km = span * km_per_deg * 0.16
    nice = min([100, 200, 250, 500, 1000, 2000], key=lambda v: abs(v - target_km))
    deg = nice / km_per_deg
    x0 = bbox[0] + span * 0.44; y0 = bbox[1] + (bbox[3] - bbox[1]) * 0.045
    ax.plot([x0, x0 + deg], [y0, y0], color='#1d2b33', lw=3.90, solid_capstyle='butt', zorder=60)
    ax.plot([x0, x0 + deg / 2], [y0, y0], color='white', lw=3.90, solid_capstyle='butt', zorder=61)
    label(ax, x0 + deg / 2, y0 + (bbox[3] - bbox[1]) * 0.016, f'{nice} 千米', size=18.8)
    north_arrow(ax)
    credit(ax)
    return fig, ax, elev, lons, lats

def land_clip(ax, continent=None, name=None):
    """compound path of selected countries for clipping thematic overlays"""
    verts, codes = [], []
    for f in COUNTRIES:
        p = f['properties']
        if continent and p.get('CONTINENT') != continent: continue
        if name and p.get('NAME') != name: continue
        for rings in geom_polys(f['geometry']):
            r = rings[0]
            if len(r) < 3: continue
            verts.extend(r.tolist())
            codes.extend([Path.MOVETO] + [Path.LINETO] * (len(r) - 2) + [Path.CLOSEPOLY])
    patch = PathPatch(Path(verts, codes), transform=ax.transData)
    return patch

def zone_rect(ax, lon0, lat0, lon1, lat1, color, alpha, clip):
    p = MplPolygon([(lon0, lat0), (lon1, lat0), (lon1, lat1), (lon0, lat1)], closed=True,
                   fc=color, ec='none', alpha=alpha, zorder=7)
    p.set_clip_path(clip)
    ax.add_patch(p)
    return p

def zone_poly(ax, pts, color, alpha, clip):
    p = MplPolygon(pts, closed=True, fc=color, ec='none', alpha=alpha, zorder=7)
    p.set_clip_path(clip)
    ax.add_patch(p)
    return p

# ---------------- oblique DEM 3D ----------------
def oblique(bbox, exagg, tilt_deg=42, shade_exagg=5.0, nx=760, contours=None, smooth=1, zoom=None, show_credit=True):
    lon0, lat0, lon1, lat1 = bbox
    latc = (lat0 + lat1) / 2; lonc = (lon0 + lon1) / 2
    w_km = (lon1 - lon0) * 111.32 * math.cos(math.radians(latc))
    h_km = (lat1 - lat0) * 110.57
    ny = int(np.clip(nx * h_km / w_km, 180, 640))
    elev, lons, lats = dem_grid(bbox, nx, ny, zoom=zoom)
    e = elev.copy()
    for _ in range(smooth):
        e = (e + np.roll(e, 1, 0) + np.roll(e, -1, 0) + np.roll(e, 1, 1) + np.roll(e, -1, 1)) / 5.0
    rgb = relief_rgb(e, lons, lats, shade_exagg)
    a = math.radians(tilt_deg)
    U = (lons - lonc) * 111.32 * math.cos(math.radians(latc))       # east km
    V = (lats - latc) * 110.57                                       # north km (desc)
    UU, VV = np.meshgrid(U, V)
    Z = np.maximum(e, 0) / 1000.0 * exagg
    SX = UU
    SY = VV * math.sin(a) + Z * math.cos(a)
    fig, ax = new_fig()
    # sky/ocean gradient background
    grad = np.linspace(0, 1, 256).reshape(-1, 1)
    bg = np.zeros((256, 2, 3))
    top = np.array([0.78, 0.87, 0.94]); bot = np.array([0.62, 0.76, 0.88])
    bg[:] = bot[None, None, :] * (1 - grad[..., None]) + top[None, None, :] * grad[..., None]
    # quads (cells), far (north, row 0) first
    verts = np.stack([
        np.stack([SX[:-1, :-1], SY[:-1, :-1]], -1),
        np.stack([SX[:-1, 1:], SY[:-1, 1:]], -1),
        np.stack([SX[1:, 1:], SY[1:, 1:]], -1),
        np.stack([SX[1:, :-1], SY[1:, :-1]], -1)], axis=2).reshape(-1, 4, 2)
    face = rgb[:-1, :-1].reshape(-1, 3)
    pc = PolyCollection(verts, facecolors=face, edgecolors='none', linewidths=0.00, zorder=2)
    ax.add_collection(pc)
    xmin, xmax = SX.min(), SX.max(); ymin, ymax = SY.min(), SY.max()
    pad_x = (xmax - xmin) * 0.01; pad_y = (ymax - ymin) * 0.02
    # expand to fig aspect 1.5
    cur_w, cur_h = (xmax - xmin) + 2 * pad_x, (ymax - ymin) + 2 * pad_y
    if cur_w / cur_h < 1.5:
        need = 1.5 * cur_h - cur_w; xmin -= need / 2; xmax += need / 2
    else:
        need = cur_w / 1.5 - cur_h; ymin -= need * 0.35; ymax += need * 0.65
    ax.set_xlim(xmin - pad_x, xmax + pad_x); ax.set_ylim(ymin - pad_y, ymax + pad_y)
    ax.imshow(bg, extent=[ax.get_xlim()[0], ax.get_xlim()[1], ax.get_ylim()[0], ax.get_ylim()[1]],
              origin='lower', aspect='auto', zorder=0, interpolation='bilinear')
    ax.set_aspect('auto')

    def project(lon, lat, zoff=0.0):
        u = (lon - lonc) * 111.32 * math.cos(math.radians(latc))
        v = (lat - latc) * 110.57
        z = max(sample_elev(e, lons, lats, lon, lat), 0) / 1000.0 * exagg + zoff
        return u, v * math.sin(a) + z * math.cos(a)

    def drape(lines, **kw):
        segs = []
        for line in lines:
            pts = [project(float(p[0]), float(p[1])) for p in line
                   if lon0 - 1 <= p[0] <= lon1 + 1 and lat0 - 1 <= p[1] <= lat1 + 1]
            if len(pts) > 1: segs.append(np.array(pts))
        if segs:
            ax.add_collection(LineCollection(segs, **kw))

    # draped vectors
    coast_lines = [ln for f in COAST for ln in geom_lines(f['geometry']) if overlaps(ring_bbox(ln), bbox)]
    drape(coast_lines, colors='#2f4f5f', linewidths=1.43, alpha=0.85, zorder=10)
    border_lines = [rings[0] for f in COUNTRIES for rings in geom_polys(f['geometry'])
                    if overlaps(ring_bbox(rings[0]), bbox)]
    drape(border_lines, colors='#4c4c44', linewidths=0.65, alpha=0.4, zorder=9)
    river_lines = [ln for f in RIVERS for ln in geom_lines(f['geometry']) if overlaps(ring_bbox(ln), bbox)]
    drape(river_lines, colors='#2e6f9e', linewidths=1.17, alpha=0.8, zorder=11)
    for f in LAKES:
        for rings in geom_polys(f['geometry']):
            if overlaps(ring_bbox(rings[0]), bbox):
                pts = np.array([project(float(p[0]), float(p[1])) for p in rings[0]])
                ax.add_patch(MplPolygon(pts, closed=True, fc='#7fb2d9', ec='#4a7fa5',
                                        lw=1.04, alpha=0.95, zorder=12))
    if contours:
        ax.contour(SX, SY, e, levels=contours, colors='#7a5a35', linewidths=0.95,
                   alpha=0.75, zorder=13)
    north_arrow(ax)
    if show_credit:  # 首页封面不带参数条（owner 2026-12-17）
        credit(ax, f'高程: Terrarium DEM · 斜透视 · 垂直夸张 ×{exagg:g}')
    return fig, ax, project, (elev, lons, lats)

def plabel(ax, project, lon, lat, s, dx=0, dy=0, size=25.6, bold=False, dot=False, color='#1d2b33', ha='center'):
    x, y = project(lon, lat)
    if dot:
        ax.plot([x], [y], 'o', ms=5, color='#b03a2e', mec='white', mew=1.2, zorder=56)
    # offset in points via annotate
    ax.annotate(s, xy=(x, y), xytext=(dx, dy), textcoords='offset points',
                fontsize=size, color=color, ha=ha, va='center', zorder=57,
                fontweight='bold' if bold else 'normal', path_effects=HALO)

# ---------------- photos ----------------
PHOTOS = {
    'ru_rail.jpg': ('File:Trans-Siberian train. Moscow-Vladivostok.jpg',
                    '西伯利亚大铁路 · 莫斯科—符拉迪沃斯托克列车', 0.5),
    'me_city.jpg': ('File:Dubai Skyline mit Burj Khalifa (18241030269).jpg',
                    '迪拜城市天际线 · 阿拉伯半岛', 0.42),
    'eu_pasture.jpg': ('File:20131022 Groot Cellemuiden met zicht op Zwartsluis.jpg',
                       '荷兰低地牧场 · 奶牛养殖', 0.55),
    'eu_field.jpg': ('File:Wheat field in Arbigny.jpg', '法国小麦田', 0.5),
    'eu_table.jpg': ('File:Varieties of Cheese.jpg', '奶酪摊位 · 荷兰奶酪', 0.5),
    'af_baobab.jpg': ('File:Baobab Avenue Morondava Madagascar - panoramio.jpg',
                      '马达加斯加猴面包树大道', 0.45),
    'af_village.jpg': ('File:Tiebele village in Burkina Faso 02.jpg',
                       '布基纳法索村落 · 土坯墙与茅草屋顶', 0.5),
    'au_desert.jpg': ('File:Aerial view of Uluru.jpg', '澳大利亚内陆荒漠 · 乌鲁鲁', 0.5),
    'au_mine.jpg': ('File:FMG-Solomon2016-157.jpg', '皮尔巴拉铁矿 · 西澳大利亚', 0.5),
}
sources = []

def fetch_photo(out_name, title, caption, focal_y):
    p = dict(action='query', format='json', titles=title, prop='imageinfo',
             iiprop='url|size|extmetadata', iiurlwidth=3000)
    url = 'https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(p)
    d = json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60))
    pg = list(d['query']['pages'].values())[0]
    ii = pg['imageinfo'][0]; em = ii.get('extmetadata') or {}
    lic = (em.get('LicenseShortName') or {}).get('value', '?')
    artist = re.sub('<[^>]+>', '', (em.get('Artist') or {}).get('value', '')).strip()
    artist = re.sub(r'\s+', ' ', artist).split(' - User')[0].strip()[:80] or 'Wikimedia Commons'
    src_url = ii.get('thumburl') or ii['url']
    tmp = os.path.join(CACHE, 'photo_' + out_name)
    if not (os.path.exists(tmp) and os.path.getsize(tmp) > 10000):
        data = urllib.request.urlopen(urllib.request.Request(src_url, headers=UA), timeout=120).read()
        open(tmp, 'wb').write(data)
    im = Image.open(tmp).convert('RGB')
    # centre crop to 1600x1067 aspect with focal_y
    target = W / H
    w, h = im.size
    if w / h > target:
        nw = int(h * target); x0 = (w - nw) // 2; box = (x0, 0, x0 + nw, h)
    else:
        nh = int(w / target); y0 = int((h - nh) * focal_y); box = (0, y0, w, y0 + nh)
    im = im.crop(box).resize((W, H), Image.LANCZOS)
    im = ImageEnhance.Contrast(im).enhance(1.05)
    im = ImageEnhance.Color(im).enhance(1.07)
    im = im.filter(ImageFilter.UnsharpMask(radius=2.2, percent=85, threshold=2))
    # caption pill + credit
    dr = ImageDraw.Draw(im, 'RGBA')
    f_cap = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc', 48)
    f_cred = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc', 28)
    tw = dr.textlength(caption, font=f_cap)
    dr.rounded_rectangle([56, H - 142, 56 + tw + 52, H - 58], radius=18, fill=(18, 32, 40, 190))
    dr.text((82, H - 128), caption, font=f_cap, fill=(255, 255, 255, 255))
    cred = f'照片: {artist} · {lic} · Wikimedia Commons'
    cw = dr.textlength(cred, font=f_cred)
    dr.rounded_rectangle([W - cw - 88, H - 104, W - 52, H - 52], radius=12, fill=(18, 32, 40, 165))
    dr.text((W - cw - 70, H - 94), cred, font=f_cred, fill=(235, 242, 246, 255))
    im.save(os.path.join(OUT, out_name), quality=86)
    print('photo', out_name, im.size, lic, artist, os.path.getsize(os.path.join(OUT, out_name)))
    page = 'https://commons.wikimedia.org/wiki/' + urllib.parse.quote(title.replace(' ', '_'))
    sources.append(f'| {out_name} | 实物照片 | [{title[5:]}]({page}) | {artist} | {lic} |')

# ---------------- build: photos ----------------
for name, (title, caption, fy) in PHOTOS.items():
    fetch_photo(name, title, caption, fy)

# ---------------- hero9: Africa DEM oblique ----------------
print('hero9')
fig, ax, proj, _ = oblique((-21, -36, 53, 37.5), exagg=90, tilt_deg=40, shade_exagg=13, nx=840, zoom=6, show_credit=False)
title_box(ax, '非洲地形', '撒哈拉沙漠 · 刚果盆地 · 东非高原')
plabel(ax, proj, 8, 24, '撒哈拉沙漠', size=38, bold=True)
plabel(ax, proj, 23, 0.5, '刚果盆地', size=36, bold=True)
plabel(ax, proj, 38, 3.5, '东非高原', dy=30, size=36, bold=True)
plabel(ax, proj, 39, 9.5, '埃塞俄比亚高原', dy=34, size=29)
plabel(ax, proj, 46.5, -19.5, '马达加斯加岛', size=29)
plabel(ax, proj, 37.35, -3.07, '乞力马扎罗山', dx=96, dy=-6, size=29, dot=True)
plabel(ax, proj, 18, 35.2, '地中海', size=29, color='#24506e')
plabel(ax, proj, -11, -8, '大西洋', size=31, color='#24506e')
plabel(ax, proj, 48.8, -12.5, '印度洋', size=31, color='#24506e')
plabel(ax, proj, 22, -24, '卡拉哈里沙漠', size=29)
save(fig, 'hero9.jpg')
sources.append('| hero9.jpg | DEM 三维地形（斜透视，垂直夸张 ×90） | Terrarium 高程 + Natural Earth 海岸/国界/河流 | — | 公共数据 |')

# ---------------- me_dune: Rub al Khali DEM oblique + contours ----------------
print('me_dune')
fig, ax, proj, _ = oblique((49.3, 18.3, 55.7, 24.3), exagg=14, tilt_deg=46, shade_exagg=17,
                           nx=1000, contours=list(range(50, 1000, 50)), smooth=0, zoom=10)
title_box(ax, '鲁卜哈利沙漠（空 Quarter）'.replace('空 Quarter', '“空地”'), '阿拉伯半岛东南部 · 沙丘地貌（等高线间隔 50 米）')
plabel(ax, proj, 52.3, 21.6, '鲁卜哈利沙漠', size=33, bold=True)
plabel(ax, proj, 54.9, 23.9, '阿联酋', size=24)
plabel(ax, proj, 50.7, 22.9, '沙特阿拉伯', size=24.1)
plabel(ax, proj, 54.6, 19.3, '阿曼', size=24)
plabel(ax, proj, 51.2, 19.0, '连绵沙丘 · 几乎无常住人口', size=24)
save(fig, 'me_dune.jpg')
sources.append('| me_dune.jpg | DEM 三维地形（斜透视，垂直夸张 ×14）+ 等高线 | Terrarium 高程 + Natural Earth | — | 公共数据 |')

# ---------------- scene_rift: East African Rift DEM oblique ----------------
print('scene_rift')
fig, ax, proj, _ = oblique((24, -17.5, 47.5, 6.5), exagg=26, tilt_deg=42, shade_exagg=8, nx=840, zoom=7)
title_box(ax, '东非大裂谷', '板块张裂 · 断层湖与火山')
# rift lines (schematic along real rift axes)
west = [(30.2, 3.5), (29.8, 0.5), (29.2, -3), (29.5, -6.5), (30.5, -9.5), (34, -11), (34.8, -14.5), (35.2, -16.5)]
east = [(40.5, 6), (38.5, 3), (36.8, 0), (36.2, -2.5), (35.8, -5)]
for line, lab, lx, ly in [(west, '西支裂谷', 27.2, -8.5), (east, '东支裂谷', 39.8, 0.5)]:
    pts = np.array([proj(lon, lat) for lon, lat in line])
    ax.plot(pts[:, 0], pts[:, 1], color='#c0392b', lw=3.38, ls=(0, (6, 3)), zorder=40)
    plabel(ax, proj, lx, ly, lab, size=24.1, bold=True, color='#922b21')
plabel(ax, proj, 33, -0.8, '维多利亚湖', dy=-30, size=25.6, bold=True, color='#1a5276')
plabel(ax, proj, 29.5, -6.2, '坦噶尼喀湖', dx=-78, size=24.1, bold=True, color='#1a5276')
plabel(ax, proj, 34.6, -12.3, '马拉维湖', dx=74, size=24.1, bold=True, color='#1a5276')
for lon, lat, nm, dx in [(37.35, -3.07, '乞力马扎罗山', 92), (37.3, -0.15, '肯尼亚山', 76),
                          (29.55, -1.5, '维龙加火山群', -96)]:
    x, y = proj(lon, lat)
    ax.plot([x], [y], '^', ms=13, color='#7d3c0a', mec='white', mew=1.4, zorder=56)
    plabel(ax, proj, lon, lat, nm, dx=dx, dy=4, size=24)
plabel(ax, proj, 36, 4.8, '埃塞俄比亚高原', size=24)
plabel(ax, proj, 45.5, -9, '印度洋', size=24.1, color='#24506e')
save(fig, 'scene_rift.png')
sources.append('| scene_rift.png | DEM 三维地形（斜透视，垂直夸张 ×26） | Terrarium 高程 + Natural Earth；裂谷线为沿真实裂谷轴的示意 | — | 公共数据 |')

# ---------------- au_map: Australia DEM oblique labeled ----------------
print('au_map')
fig, ax, proj, _ = oblique((111, -44.5, 154.5, -11), exagg=85, tilt_deg=47, shade_exagg=17, nx=860, zoom=6)
title_box(ax, '澳大利亚地形', '东部山地 · 中部平原 · 西部高原')
plabel(ax, proj, 149.5, -27, '大分水岭', dx=52, size=28.4, bold=True)
plabel(ax, proj, 139, -25.5, '中部平原', size=28.4, bold=True)
plabel(ax, proj, 123, -25, '西部高原', size=28.4, bold=True)
# Great Artesian Basin dashed ellipse (approx extent)
th = np.linspace(0, 2 * np.pi, 90)
pts = np.array([proj(141.5 + 6.2 * math.cos(t), -26 + 4.6 * math.sin(t)) for t in th])
ax.plot(pts[:, 0], pts[:, 1], color='#1a6f8e', lw=2.86, ls=(0, (6, 3)), zorder=40)
plabel(ax, proj, 141.5, -29.8, '大自流盆地', size=24.1, bold=True, color='#155a75')
plabel(ax, proj, 133, -12.5, '北部热带草原', size=22.5)
plabel(ax, proj, 129, -31.5, '大维多利亚沙漠', size=24)
plabel(ax, proj, 151.2, -33.9, '悉尼', dx=34, dy=-4, size=22.5, dot=True)
plabel(ax, proj, 115.9, -31.9, '珀斯', dx=-34, size=22.5, dot=True)
plabel(ax, proj, 146.8, -42, '塔斯马尼亚岛', dx=64, dy=-6, size=21)
save(fig, 'au_map.jpg')
sources.append('| au_map.jpg | DEM 三维地形（斜透视，垂直夸张 ×85） | Terrarium 高程 + Natural Earth；大自流盆地范围为近似示意 | — | 公共数据 |')

# ---------------- ru_climate: Russia climate zones flat ----------------
print('ru_climate')
bbox = fit_bbox(100, 60, 44)  # lon ~34..166, Chukotka tip cropped
fig, ax, *_ = flat_base(bbox, shade_exagg=10, lighten=0.34)
clip = land_clip(ax, name='Russia')
zone_rect(ax, bbox[0], 66.5, bbox[2], bbox[3], '#7fb3d5', 0.55, clip)          # 寒带
zone_rect(ax, bbox[0], 57, bbox[2], 66.5, '#5b8c7b', 0.5, clip)                # 亚寒带
zone_poly(ax, [(bbox[0], 42), (128, 42), (128, 57), (bbox[0], 57)], '#e8c96a', 0.5, clip)  # 温带大陆性
zone_poly(ax, [(128, 42), (143, 42), (143, 57), (128, 57)], '#7fbf6a', 0.55, clip)          # 温带季风(远东)
zone_poly(ax, [(85, 49), (116, 49), (116, 54), (96, 51.5), (85, 52.5)], '#a98a68', 0.55, clip)  # 高原山地(南西伯利亚)
title_box(ax, '俄罗斯气候类型分布', '纬度高 · 大陆性强 · 远东受季风影响')
label(ax, 100, 70.5, '寒带气候', size=28.4, bold=True, color='#1a5276')
label(ax, 95, 61.5, '亚寒带针叶林气候', size=28.4, bold=True, color='#145a3c')
label(ax, 62, 51.5, '温带大陆性气候', size=28.4, bold=True, color='#7a5c00')
label(ax, 136, 48.5, '温带季风气候', size=25.6, bold=True, color='#1e6b1e')
label(ax, 103, 50.2, '高原山地气候', size=22.5, color='#5d4037')
label(ax, 37.6, 55.75, '莫斯科', size=22.5, ha='left')
ax.plot([37.6], [55.75], 'o', ms=6, color='#b03a2e', mec='white', mew=1.2, zorder=56)
label(ax, 110, 75.5, '北冰洋', size=24.1, color='#24506e')
label(ax, 157, 52, '太平洋', size=24.1, color='#24506e')
legend_box(ax, [('寒带', '#7fb3d5'), ('亚寒带针叶林', '#5b8c7b'), ('温带大陆性', '#e8c96a'),
                ('温带季风（远东）', '#7fbf6a'), ('高原山地', '#a98a68')], loc=(0.018, 0.075),
           title='气候类型（示意界线）')
save(fig, 'ru_climate.jpg')
sources.append('| ru_climate.jpg | 真实地形底图 + 气候区示意 | Natural Earth + Terrarium；气候界线为教材示意 | — | 公共数据 |')

# ---------------- ru_rig: West Siberia oil/gas thematic (photo fallback) ----------------
print('ru_rig')
bbox = fit_bbox(75, 61.5, 16.5)
fig, ax, *_ = flat_base(bbox, shade_exagg=15, lighten=0.08, zoom=7)
title_box(ax, '西西伯利亚油气田', '俄罗斯最重要的石油、天然气产区')
label(ax, 76, 64.8, '西西伯利亚平原', size=31.2, bold=True)
label(ax, 58.3, 60, '乌拉尔山脉', size=24, rot=78)
label(ax, 70.5, 66.8, '鄂毕河', size=24, color='#1a5276', rot=-38)
label(ax, 88, 66, '叶尼塞河', size=24, color='#1a5276', rot=72)
label(ax, 76, 71.2, '北冰洋', size=24.1, color='#24506e')
oil = [(65.53, 57.15, '秋明油田'), (73.42, 61.25, '苏尔古特油田'), (76.55, 60.93, '萨莫特洛尔油田')]
gas = [(76.68, 66.08, '乌连戈伊气田'), (74.85, 67.9, '亚姆堡气田')]
for lon, lat, nm in oil:
    ax.plot([lon], [lat], 's', ms=11, color='#1d2b33', mec='white', mew=1.4, zorder=56)
    label(ax, lon, lat - 0.85, nm, size=24, bold=True)
for lon, lat, nm in gas:
    ax.plot([lon], [lat], 'o', ms=11, color='#c0392b', mec='white', mew=1.4, zorder=56)
    label(ax, lon + 0.4, lat + 0.75, nm, size=24, bold=True, color='#922b21')
# pipelines westward (schematic routes)
for pts in [[(76.5, 60.9), (65.5, 57.2), (55, 55.5), (46, 54.5)],
            [(76.7, 66.1), (66, 62), (56, 58.5), (47, 57.5)]]:
    ax.plot([p[0] for p in pts], [p[1] for p in pts], color='#7d3c0a', lw=3.12,
            ls=(0, (7, 3)), zorder=40)
label(ax, 59, 54.6, '油气管道 → 欧洲', size=22.5, bold=True, color='#7d3c0a')
legend_box(ax, [('油田', '#1d2b33'), ('天然气田', '#c0392b')], loc=(0.018, 0.075), title='图例')
save(fig, 'ru_rig.jpg')
sources.append('| ru_rig.jpg | 真实地形专题图（回退：未找到合格的俄罗斯油田实物照片，拒绝用他国油田照片冒充） | Natural Earth + Terrarium；油气田位置为真实坐标，管道为示意走向 | — | 公共数据 |')

# ---------------- map_africa_climate ----------------
print('map_africa_climate')
bbox = fit_bbox(17, 1, 71)
fig, ax, *_ = flat_base(bbox, shade_exagg=9, lighten=0.36)
clip = land_clip(ax, continent='Africa')
zone_rect(ax, bbox[0], 30, bbox[2], bbox[3], '#e8a13a', 0.5, clip)      # 地中海 N
zone_rect(ax, bbox[0], -37, bbox[2], -30, '#e8a13a', 0.5, clip)         # 地中海 S tip
zone_rect(ax, bbox[0], 15, bbox[2], 30, '#e8d44d', 0.55, clip)          # 热带沙漠 N
zone_rect(ax, bbox[0], -30, bbox[2], -20, '#e8d44d', 0.55, clip)        # 热带沙漠 S
zone_rect(ax, bbox[0], 5, bbox[2], 15, '#a8d46a', 0.55, clip)           # 热带草原 N
zone_rect(ax, bbox[0], -20, bbox[2], -5, '#a8d46a', 0.55, clip)         # 热带草原 S
zone_rect(ax, bbox[0], -5, bbox[2], 5, '#2e8b57', 0.6, clip)            # 热带雨林
# highland ellipse Ethiopia/East Africa
th = np.linspace(0, 2 * np.pi, 60)
zone_poly(ax, [(37.5 + 5.0 * math.cos(t), 5 + 7.0 * math.sin(t)) for t in th],
          '#a98a68', 0.6, clip)
ax.axhline(0, color='#c0392b', lw=2.34, ls=(0, (8, 4)), zorder=30)
label(ax, bbox[2] - 1.5, 1.6, '赤道', size=24.1, bold=True, color='#922b21', ha='right')
title_box(ax, '非洲气候类型分布', '以赤道为轴南北对称分布')
label(ax, 8, 24, '热带沙漠气候', size=29.8, bold=True, color='#7a5c00')
label(ax, 20, -25.5, '热带沙漠气候', size=25.6, bold=True, color='#7a5c00')
label(ax, 2, 10.5, '热带草原气候', size=27, bold=True, color='#3d6b1e')
label(ax, 24, -13.5, '热带草原气候', size=27, bold=True, color='#3d6b1e')
label(ax, 16, 0, '热带雨林气候', size=27, bold=True, color='#0e4d2e')
label(ax, 12, 33, '地中海气候', size=24.1, bold=True, color='#935116')
label(ax, 37, 6.5, '高原山地气候', size=24, bold=True, color='#5d4037')
label(ax, -12, -12, '大西洋', size=24.1, color='#24506e')
label(ax, 52, -16, '印度洋', size=24.1, color='#24506e')
legend_box(ax, [('热带雨林', '#2e8b57'), ('热带草原', '#a8d46a'), ('热带沙漠', '#e8d44d'),
                ('地中海', '#e8a13a'), ('高原山地', '#a98a68')], loc=(0.018, 0.075),
           title='气候类型（示意界线）')
save(fig, 'map_africa_climate.jpg')
# same image as png
Image.open(os.path.join(OUT, 'map_africa_climate.jpg')).convert('RGB').quantize(colors=256, method=Image.MEDIANCUT).save(os.path.join(OUT, 'map_africa_climate.png'), optimize=True)
print('saved map_africa_climate.png', os.path.getsize(os.path.join(OUT, 'map_africa_climate.png')))
sources.append('| map_africa_climate.jpg / .png | 真实地形底图 + 气候区示意（两文件同图） | Natural Earth + Terrarium；气候界线为教材示意 | — | 公共数据 |')

# ---------------- SOURCES.md ----------------
order = ['hero9.jpg', 'ru_rail.jpg', 'ru_climate.jpg', 'ru_rig.jpg', 'me_city.jpg', 'me_dune.jpg',
         'eu_pasture.jpg', 'eu_field.jpg', 'eu_table.jpg', 'map_africa_climate', 'af_baobab.jpg',
         'af_village.jpg', 'scene_rift.png', 'au_desert.jpg', 'au_map.jpg', 'au_mine.jpg']
def sortkey(s):
    for i, o in enumerate(order):
        if o in s: return i
    return 99
sources.sort(key=sortkey)
with open(os.path.join(OUT, 'SOURCES.md'), 'w', encoding='utf-8') as fh:
    fh.write('# geo7b 子集 B 图片来源\n\n')
    fh.write('照片均为 Wikimedia Commons 公共领域 / CC 授权实物照片（2000×1333 裁切，图上标注作者与许可）；'
             '地形图基于 Natural Earth 50m 矢量与 Terrarium DEM 高程真实数据渲染，斜透视图注垂直夸张倍数；'
             '气候界线、裂谷线、管道、大自流盆地范围为教材示意，已在图上/下表注明。\n\n')
    fh.write('| 文件 | 类型 | 来源 | 作者 | 许可 |\n|---|---|---|---|---|\n')
    fh.write('\n'.join(sources) + '\n')
print('SOURCES.md written')
