"""北京中轴线 2025 卫星图: EOX Sentinel-2 cloudless 2025 瓦片拼接裁切.
License: CC BY 4.0 (EOX), contains modified Copernicus Sentinel data 2025.
Crop lon 116.368-116.414, lat 39.892-39.944 (axis lon ~116.391 centered)."""
import requests, math, io
from PIL import Image, ImageEnhance
z = 15
def tx(lon): return (lon + 180) / 360 * 2 ** z
def ty(lat):
    r = math.radians(lat)
    return (1 - math.log(math.tan(r) + 1 / math.cos(r)) / math.pi) / 2 * 2 ** z
lon0, lon1, lat1, lat0 = 116.368, 116.414, 39.944, 39.892
x0, x1, y0, y1 = tx(lon0), tx(lon1), ty(lat1), ty(lat0)
W, H = int((x1 - x0) * 256), int((y1 - y0) * 256)
canvas = Image.new('RGB', (W, H)); s = requests.Session()
for ix in range(math.floor(x0), math.floor(x1) + 1):
    for iy in range(math.floor(y0), math.floor(y1) + 1):
        u = f"https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless-2025_3857/default/GoogleMapsCompatible/{z}/{iy}/{ix}.jpg"
        r = s.get(u, timeout=30); r.raise_for_status()
        canvas.paste(Image.open(io.BytesIO(r.content)), (int((ix - x0) * 256), int((iy - y0) * 256)))
canvas = ImageEnhance.Sharpness(ImageEnhance.Contrast(ImageEnhance.Color(canvas).enhance(1.15)).enhance(1.08)).enhance(1.4)
th = int(W / (220 / 296)); top = (H - th) // 2
canvas = canvas.crop((0, top, W, top + th))
canvas.save('qixia/source/assets/img/m21-aerial.jpg', quality=90)
print(canvas.size)
