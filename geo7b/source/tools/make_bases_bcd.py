#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""geo7b B/C/章图解真实地形底图：复用 make_bases_a 管线（NE+Terrarium DEM）。
全幅 1600x1000 等距圆柱，SVG 800x500 线性投影：
x=(lon-lon0)/(lon1-lon0)*800, y=(lat1-lat)/(lat1-lat0)*500。无烘焙文字。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_bases_a as A
from PIL import Image, ImageFilter

EXT = {
 # B
 "b_africa_climate": ((-20,52,-37,38),6),
 "b_rift": ((27,52,-13,17),7),
 "b_europe_westerlies": ((-13,33,34,63),6),
 "b_oil_routes": ((-14,114,-38,54),5),
 "b_russia_rail": ((26,182,39,73),5),
 # C
 "c_usa_profile": ((-127,-65,23,51),6),
 "c_australia_rain": ((111,155,-40,-9),6),
 "c_brazil_carbon": ((-80,-40,-23,7),6),
 "c_antarctic_ice": ((-180,180,-90,-58),4),
 "c_polar_arctic": ((-180,180,58,90),4),
 # D figs (900x540, base 1800x1080 via resize)
 "d_d07": ((38,152,4,73),5),
 "d_d08": ((90,144,-12,29),6),
 "d_d09a": ((-20,52,-37,38),6),
 "d_d09b": ((110,156,-41,-9),6),
 "d_d10": ((-127,-65,23,51),6),
 "d_d11": ((-180,180,-90,-58),4),
}
for k,(ext,z) in EXT.items():
    A.MODULES[k]=(tuple(map(float,ext)),(0,0,800,500),z)

def main():
    A.ensure_ne()
    for k in EXT:
        img=A.render_map(k, lighten=0.10)
        if k.startswith("d_"):
            img=img.resize((1800,1080), Image.LANCZOS)
        out=os.path.join(A.ASSETS,f"base_{k}.jpg")
        img.save(out,quality=82)
        if os.path.getsize(out)>440*1024:
            img.filter(ImageFilter.GaussianBlur(0.7)).save(out,quality=78)
        print("saved",out,os.path.getsize(out)//1024,"KB",EXT[k][0])
if __name__=="__main__":
    main()
