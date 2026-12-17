#!/usr/bin/env python3
"""2026-12-17 owner: 首页封面图不带技术参数显示。

hero7/hero8/hero9/hero10 右下角原有「真实高程 DEM 立体渲染 · 垂直夸大
×N · 底图: Natural Earth / 高程: Terrarium」参数条，封面只留标题与
地名标注，参数与数据来源保留在 assets/SOURCES.md。hero11 为 CC 实拍，
署名按许可保留，不处理。

本脚本对现图做克隆修补（取邻近海面纹理翻转贴回、边缘羽化）；
生成器侧已同步关闭封面参数条（make_real_a/b/c + fix_review2），
重生成后无需再跑。幂等：JPEG comment 带 geo7b-noparams 标记则跳过。
"""
import pathlib

from PIL import Image

ASSETS = pathlib.Path(__file__).resolve().parent.parent / "assets"
MARK = "geo7b-noparams"

# name -> (box, source)  box=参数条范围, source=('above'|'left',) 克隆来源
# box 已在参数条四周外扩羽化带，羽化区落在正常地形上、条体被全覆盖
JOBS = {
    "hero7.jpg": ((766, 1213, 1968, 1301), "above"),
    "hero8.jpg": ((766, 1213, 1968, 1301), "above"),
    "hero9.jpg": ((1266, 1241, 1951, 1311), "above"),
    "hero10.jpg": ((1052, 1249, 1941, 1325), "left"),
}


# 克隆后仍有标注残影的局部清理：name -> (目标框, 来源框)
CLEAN = {"hero8.jpg": ((1296, 1232, 1536, 1298), (1600, 1232, 1840, 1298))}


def strip(name, box, source):
    path = ASSETS / name
    im = Image.open(path).convert("RGB")
    if MARK in (Image.open(path).info.get("comment", b"") or b"").decode(
            "utf-8", "ignore"):
        print("skip", name)
        return
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    if source == "above":
        patch = im.crop((x0, y0 - h, x1, y0)).transpose(Image.FLIP_TOP_BOTTOM)
    else:
        patch = im.crop((x0 - w - 40, y0, x0 - 40, y1)).transpose(
            Image.FLIP_LEFT_RIGHT)
    # 克隆源若含白色标注光晕（如 hero8「太平洋」字脚），以模糊版替换亮像素
    import numpy as np
    from PIL import ImageFilter
    arr = np.asarray(patch).astype(int)
    bright = arr.min(axis=2) > 195
    if bright.any():
        blur = np.asarray(patch.filter(ImageFilter.GaussianBlur(8))).astype(int)
        # 膨胀亮区一圈，避免光晕残边
        b = bright.copy()
        b[1:] |= bright[:-1]; b[:-1] |= bright[1:]
        b[:, 1:] |= bright[:, :-1]; b[:, :-1] |= bright[:, 1:]
        arr[b] = blur[b]
        patch = Image.fromarray(arr.astype("uint8"))
    # 羽化边缘（按到边距离渐变），避免克隆接缝
    feather = 16
    yy, xx = np.mgrid[0:h, 0:w]
    dist = np.minimum(np.minimum(xx, w - 1 - xx), np.minimum(yy, h - 1 - yy))
    mask = Image.fromarray(
        (np.clip(dist / feather, 0, 1) * 255).astype("uint8"))
    im.paste(patch, (x0, y0), mask)
    if name in CLEAN:
        (cx0, cy0, cx1, cy1), (sx0, sy0, sx1, sy1) = CLEAN[name]
        clean = im.crop((sx0, sy0, sx1, sy1)).transpose(Image.FLIP_LEFT_RIGHT)
        cw, ch = cx1 - cx0, cy1 - cy0
        yy, xx = np.mgrid[0:ch, 0:cw]
        dist = np.minimum(np.minimum(xx, cw - 1 - xx),
                          np.minimum(yy, ch - 1 - yy))
        cmask = Image.fromarray(
            (np.clip(dist / 12, 0, 1) * 255).astype("uint8"))
        im.paste(clean, (cx0, cy0), cmask)
    im.save(path, quality=90, comment=MARK.encode())
    print("stripped", name)


if __name__ == "__main__":
    for name, (box, source) in JOBS.items():
        strip(name, box, source)
