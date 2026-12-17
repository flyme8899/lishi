#!/usr/bin/env python3
"""geo7b subset A: real-data maps (Natural Earth + Terrarium DEM) + Wikimedia Commons photos."""
import json, math, os, re, sys, time, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager, patheffects as pe
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.path import Path as MplPath
from matplotlib.patches import Polygon as MplPoly, FancyArrowPatch, Circle

OUT='/tmp/geo7b-real/a'; DATA='/tmp/geo7b-real/data'; TILES=f'{DATA}/tiles'; PHOTOS=f'{DATA}/photos'
os.makedirs(OUT,exist_ok=True); os.makedirs(TILES,exist_ok=True); os.makedirs(PHOTOS,exist_ok=True)
W,H=2000,1333
FONT='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
FONTB='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
for f in (FONT,FONTB):
    try: font_manager.fontManager.addfont(f)
    except Exception as e: print('font',e)
plt.rcParams['font.family']='Noto Sans CJK JP'
plt.rcParams['axes.unicode_minus']=False
HALO=[pe.withStroke(linewidth=3.90,foreground='white',alpha=.85)]
HALOD=[pe.withStroke(linewidth=3.90,foreground='black',alpha=.55)]

# ---------- Natural Earth ----------
def load(name):
    with open(f'{DATA}/{name}.geojson',encoding='utf-8') as fh: return json.load(fh)['features']
COUNTRIES=load('ne_50m_admin_0_countries')
RIVERS=load('ne_50m_rivers_lake_centerlines')
LAKES=load('ne_50m_lakes')

def rings(geom):
    t,c=geom['type'],geom['coordinates']
    if t=='Polygon': return c
    if t=='MultiPolygon': return [r for poly in c for r in poly]
    return []
def lines(geom):
    t,c=geom['type'],geom['coordinates']
    if t=='LineString': return [c]
    if t=='MultiLineString': return c
    return []
def bbox_ok(coords,ext,pad=2):
    xs=[p[0] for p in coords]; ys=[p[1] for p in coords]
    return max(xs)>=ext[0]-pad and min(xs)<=ext[1]+pad and max(ys)>=ext[2]-pad and min(ys)<=ext[3]+pad

# ---------- Terrarium DEM ----------
def merc_x(lon,z): return (lon+180)/360*2**z
def merc_y(lat,z):
    lat=max(min(lat,85),-85); return (1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*2**z
def fetch_tile(z,x,y):
    p=f'{TILES}/{z}_{x}_{y}.png'
    if os.path.exists(p) and os.path.getsize(p)>100: return p
    url=f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png'
    for _ in range(3):
        try:
            req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 geo7b-courseware'})
            with urllib.request.urlopen(req,timeout=40) as r: data=r.read()
            open(p,'wb').write(data); return p
        except Exception as e: err=e
    print('tile fail',z,x,y,err); return None

def dem_grid(ext,z,nx=1900,ny=1267):
    """Sample DEM on regular lon/lat grid covering ext=(lon0,lon1,lat0,lat1)."""
    lon0,lon1,lat0,lat1=ext
    x0,x1=int(math.floor(merc_x(lon0,z))),int(math.floor(merc_x(min(lon1,179.99),z)))
    y0,y1=int(math.floor(merc_y(lat1,z))),int(math.floor(merc_y(lat0,z)))
    jobs=[(z,x,y) for x in range(x0,x1+1) for y in range(y0,y1+1)]
    with ThreadPoolExecutor(16) as ex: list(ex.map(lambda j:fetch_tile(*j),jobs))
    mw,mh=(x1-x0+1)*256,(y1-y0+1)*256
    mos=np.zeros((mh,mw),dtype=np.float32)
    for x in range(x0,x1+1):
        for y in range(y0,y1+1):
            p=f'{TILES}/{z}_{x}_{y}.png'
            if not os.path.exists(p): continue
            a=np.asarray(Image.open(p).convert('RGB')).astype(np.float32)
            mos[(y-y0)*256:(y-y0+1)*256,(x-x0)*256:(x-x0+1)*256]=(a[:,:,0]*256+a[:,:,1]+a[:,:,2]/256)-32768
    lons=np.linspace(lon0,lon1,nx); lats=np.linspace(lat1,lat0,ny)  # top->bottom
    px=(lons+180)/360*2**z*256-x0*256
    latr=np.radians(np.clip(lats,-85,85))
    py=(1-np.arcsinh(np.tan(latr))/np.pi)/2*2**z*256-y0*256
    xi=np.clip(px,0,mw-1.001); yi=np.clip(py,0,mh-1.001)
    x_lo=xi.astype(int); y_lo=yi.astype(int); fx=xi-x_lo; fy=yi-y_lo
    X,Y=np.meshgrid(x_lo,y_lo); FX,FY=np.meshgrid(fx,fy)
    elev=(mos[Y,X]*(1-FX)*(1-FY)+mos[Y,X+1]*FX*(1-FY)+mos[Y+1,X]*(1-FX)*FY+mos[Y+1,X+1]*FX*FY)
    return elev,lons,lats

def blur(a,k=2):
    for _ in range(k):
        a=(a+np.roll(a,1,0)+np.roll(a,-1,0)+np.roll(a,1,1)+np.roll(a,-1,1))/5
    return a

LAND_CMAP=LinearSegmentedColormap.from_list('land',[
 (0.00,'#8fc47e'),(0.10,'#aed493'),(0.20,'#d8dc8f'),(0.34,'#e6cd85'),
 (0.45,'#d9a95e'),(0.62,'#bf7f45'),(0.78,'#945e38'),(0.90,'#6f4e3e'),(1.00,'#f4f1ea')])
OCEAN_CMAP=LinearSegmentedColormap.from_list('ocean',[
 (0.00,'#0a2f52'),(0.45,'#14507e'),(0.75,'#2e74a6'),(0.92,'#5d97bd'),(1.00,'#86b4d2')])

def terrain_rgb(elev,ext,exag=None):
    lon_span=ext[1]-ext[0]
    if exag is None: exag= 9000 if lon_span>100 else 6000 if lon_span>40 else 3500 if lon_span>12 else 1600 if lon_span>4 else 700
    sm=blur(elev,2 if lon_span>10 else 4)
    gy,gx=np.gradient(sm)
    # pixel ground size approx (m) in x
    midlat=(ext[2]+ext[3])/2
    dxm=lon_span*111320*math.cos(math.radians(midlat))/elev.shape[1]
    dym=(ext[3]-ext[2])*110540/elev.shape[0]
    slope_x=gx/max(dxm,1)*exag; slope_y=-gy/max(dym,1)*exag
    az,alt=math.radians(315),math.radians(45)
    denom=np.sqrt(slope_x**2+slope_y**2+1)
    shade=((math.sin(alt)-slope_x*math.cos(alt)*math.sin(az)-slope_y*math.cos(alt)*math.cos(az))/denom)
    shade=np.clip(shade,0,1)
    hs=0.54+0.76*shade  # multiplier
    rgb=np.zeros(elev.shape+(3,),dtype=np.float32)
    ocean=elev<=0
    t_o=np.clip((elev+8000)/8000,0,1)**1.35
    rgb[ocean]=OCEAN_CMAP(t_o[ocean])[:,:3]
    # sqrt scale land so lowlands get colour range
    t_l=np.sqrt(np.clip(elev,0,6500)/6500)
    rgb[~ocean]=LAND_CMAP(t_l[~ocean])[:,:3]
    hs=np.where(ocean,0.84+0.32*shade,hs)
    rgb*=hs[:,:,None]
    # gentle coastal highlight
    return np.clip(rgb,0,1)

def view(clon,clat,lon_span):
    lat_span=lon_span*math.cos(math.radians(clat))/1.5
    return (clon-lon_span/2,clon+lon_span/2,clat-lat_span/2,clat+lat_span/2)
def pick_z(ext):
    s=ext[1]-ext[0]
    return 5 if s>105 else 6 if s>42 else 7 if s>16 else 8 if s>6 else 9 if s>2.6 else 10 if s>1.2 else 11

def base_map(ext,title=None,z=None,credit=True,graticule=True,scale=True,borders=True,rivers=True,dark=False):
    z=z or pick_z(ext)
    elev,lons,lats=dem_grid(ext,z)
    fig=plt.figure(figsize=(20,13.333),dpi=100)
    ax=fig.add_axes([0,0,1,1]); ax.set_xlim(ext[0],ext[1]); ax.set_ylim(ext[2],ext[3])
    ax.imshow(terrain_rgb(elev,ext),extent=[ext[0],ext[1],ext[2],ext[3]],origin='upper',aspect='auto',interpolation='bilinear',zorder=1)
    if graticule:
        step=10 if ext[1]-ext[0]>60 else 5 if ext[1]-ext[0]>25 else 2 if ext[1]-ext[0]>8 else 1 if ext[1]-ext[0]>3 else 0.5
        gx=np.arange(math.ceil(ext[0]/step)*step,ext[1],step)
        gy=np.arange(math.ceil(ext[2]/step)*step,ext[3],step)
        for v in gx: ax.axvline(v,color='white',lw=0.9,alpha=.42,zorder=2)
        for v in gy: ax.axhline(v,color='white',lw=0.78,alpha=.35,zorder=2)
        for v in gx: ax.text(v,ext[2]+(ext[3]-ext[2])*.014,f'{v:g}°E',fontsize=18,color='#234',ha='center',va='bottom',alpha=.75,zorder=9,path_effects=HALO)
        for v in gy: ax.text(ext[0]+(ext[1]-ext[0])*.026,v,f'{v:g}°N',fontsize=21,color='#234',ha='left',va='center',alpha=.9,zorder=25,path_effects=HALO)
    # lakes
    for f in LAKES:
        for r in rings(f['geometry']):
            if bbox_ok(r,ext):
                ax.add_patch(MplPoly(r,closed=True,facecolor='#9ec7de',edgecolor='#5b8db0',lw=0.65,zorder=3))
    if rivers:
        for f in RIVERS:
            if f['properties'].get('scalerank',9)>7 and ext[1]-ext[0]>30: continue
            for ln in lines(f['geometry']):
                if bbox_ok(ln,ext):
                    xs,ys=zip(*ln); ax.plot(xs,ys,color='#25618c',lw=1.3,alpha=.85,zorder=4,solid_capstyle='round')
    if borders:
        for f in COUNTRIES:
            for r in rings(f['geometry']):
                if bbox_ok(r,ext):
                    xs,ys=zip(*r); ax.plot(xs,ys,color='#40301f',lw=1.15,alpha=.75,zorder=5)
    ax.set_axis_off()
    if title:
        ax.text(ext[0]+(ext[1]-ext[0])*.085,ext[3]-(ext[3]-ext[2])*.04,title,fontsize=33,weight='bold',
                color='#17324a',va='top',ha='left',zorder=20,
                bbox=dict(boxstyle='round,pad=0.45',facecolor='white',alpha=.82,edgecolor='none'))
    if scale:
        midlat=(ext[2]+ext[3])/2; km_per_deg=111.32*math.cos(math.radians(midlat))
        target=(ext[1]-ext[0])*km_per_deg*0.16
        nice=min([10,20,50,100,200,500,1000,2000],key=lambda v:abs(v-target))
        dlon=nice/km_per_deg; x0=ext[0]+(ext[1]-ext[0])*.03; y0=ext[2]+(ext[3]-ext[2])*.07
        for i in range(2):
            ax.add_patch(plt.Rectangle((x0+i*dlon/2,y0),dlon/2,(ext[3]-ext[2])*.008,
                         facecolor='#17324a' if i==0 else 'white',edgecolor='#17324a',lw=1.30,zorder=20))
        ax.text(x0,y0-(ext[3]-ext[2])*.012,'0',fontsize=17,ha='center',va='top',zorder=20,path_effects=HALO)
        ax.text(x0+dlon,y0-(ext[3]-ext[2])*.012,f'{nice} km',fontsize=17,ha='center',va='top',zorder=20,path_effects=HALO)
        # north arrow
        nx=ext[1]-(ext[1]-ext[0])*.045; ny=ext[3]-(ext[3]-ext[2])*.11
        ax.annotate('',xy=(nx,ny+(ext[3]-ext[2])*.045),xytext=(nx,ny),
                    arrowprops=dict(facecolor='#17324a',edgecolor='white',width=3,headwidth=14,headlength=16),zorder=20)
        ax.text(nx,ny+(ext[3]-ext[2])*.052,'北',fontsize=22.5,weight='bold',ha='center',va='bottom',color='#17324a',zorder=20,path_effects=HALO)
    if credit:
        ax.text(ext[1]-(ext[1]-ext[0])*.04,ext[2]+(ext[3]-ext[2])*.075,'底图: Natural Earth / 高程: Terrarium · 晕渲垂直夸大',
                fontsize=21,color='white',ha='right',va='bottom',zorder=20,bbox=dict(boxstyle='round,pad=0.35',facecolor='black',alpha=.38,edgecolor='none'))
    return fig,ax,elev,lons,lats

def save(fig,name):
    p=f'{OUT}/{name}'
    if name.endswith('.jpg'): fig.savefig(p,dpi=100,pil_kwargs={'quality':86})
    else:
        fig.savefig(p,dpi=100)
        _im=Image.open(p).convert('RGB')
        _im.quantize(colors=256,method=Image.MEDIANCUT).save(p,optimize=True)
    plt.close(fig); print('saved',name,os.path.getsize(p)//1024,'KB')

def label(ax,x,y,s,fs=24,color='#17324a',weight='bold',ha='center',va='center',rot=0,halo=HALO,z=15):
    ax.text(x,y,s,fontsize=fs,color=color,weight=weight,ha=ha,va=va,rotation=rot,zorder=z,path_effects=halo)
def city(ax,lon,lat,name,fs=21,dx=0,dy=0.6,size=72.6,color='#c0392b'):
    ax.scatter([lon],[lat],s=size,c=color,edgecolors='white',linewidths=1.56,zorder=16)
    label(ax,lon+dx,lat+dy,name,fs=fs)
def legend(ax,ext,items,title=None):
    from matplotlib.patches import Patch
    handles=[Patch(facecolor=c,edgecolor='#666',label=t) for t,c in items]
    leg=ax.legend(handles=handles,loc='lower left',bbox_to_anchor=(0.015,0.095),fontsize=20.2,
                  framealpha=.88,title=title,title_fontsize=21)
    leg.set_zorder(20)
def land_mask_overlay(ax,ext,elev,rgba_grid):
    ax.imshow(rgba_grid,extent=[ext[0],ext[1],ext[2],ext[3]],origin='upper',aspect='auto',
              interpolation='bilinear',zorder=6)
def country_mask(name,lons,lats):
    pts=np.column_stack([np.repeat(lons,len(lats)),np.tile(lats,len(lons))]) if False else None
    LON,LAT=np.meshgrid(lons,lats)
    pts=np.column_stack([LON.ravel(),LAT.ravel()])
    mask=np.zeros(len(pts),bool)
    for f in COUNTRIES:
        if f['properties'].get('NAME')==name:
            for r in rings(f['geometry']):
                if len(r)>3: mask|=MplPath(r).contains_points(pts)
    return mask.reshape(LON.shape)

# ---------- individual maps ----------
def hero7():
    ext=view(97,33,148); fig,ax,*_=base_map(ext,scale=False)
    label(ax,88,36,'亚洲地形',fs=44.9,color='white',halo=HALOD)
    label(ax,88,31.5,'高原山地居中 · 平原分布四周',fs=24.1,color='white',halo=HALOD,weight='normal')
    save(fig,'hero7.jpg')
def hero8():
    ext=view(126,47,98); fig,ax,*_=base_map(ext,scale=False)
    label(ax,112,60,'东亚—北亚',fs=42.2,color='white',halo=HALOD)
    label(ax,112,55.5,'俄罗斯远东 · 日本群岛 · 太平洋西岸',fs=24,color='white',halo=HALOD,weight='normal')
    save(fig,'hero8.jpg')
def map_asia_terrain():
    ext=view(94,33,146); fig,ax,*_=base_map(ext,'亚洲地形图')
    for x,y,s,fs,rot in [(85,34.5,'青藏高原',29.8,0),(73.5,38.5,'帕米尔高原',22.5,0),(72,61,'西西伯利亚平原',24.1,0),
        (86,26.5,'恒河平原',22.5,0),(116,31.5,'长江中下游平原',21,0),(105,47,'蒙古高原',22.5,0),
        (47,20.6,'阿拉伯高原',22.5,0),(78,41.5,'天山',21,0),(97,43,'阿尔泰山',19.5,0),(127,62,'中西伯利亚高原',21,0),
        (140,66,'东西伯利亚山地',21,0),(102,24,'云贵高原',19.5,0),(112,37,'黄土高原',19.5,0),(122,44,'东北平原',19.5,0),
        (58,33,'伊朗高原',21,0),(77,20,'德干高原',22.5,0)]:
        label(ax,x,y,s,fs=fs,rot=rot)
    for lat,s,dx in [(0,'赤道 0°',21),(23.5,'北回归线 23.5°N',13),(66.5,'北极圈 66.5°N',52)]:
        ax.axhline(lat,color='#c0392b',lw=1.82,ls=(0,(7,4)),alpha=.85,zorder=8)
        label(ax,ext[0]+dx,lat+1.7,s,fs=21,color='#a93226')
    # Asia-Europe boundary approx: Ural - Caucasus - Turkey straits - Suez
    bnd=[(66,69),(60,60),(58,51),(51,47),(47,43),(41,41.5),(36,38),(30,36.5),(34,31.5),(32.5,29)]
    xs,ys=zip(*bnd); ax.plot(xs,ys,color='#7d3c98',lw=3.38,ls=(0,(6,3)),zorder=9)
    label(ax,52,55,'亚欧分界线',fs=22.5,color='#6c3483',rot=-52)
    label(ax,143,18,'太平洋',fs=27,color='white',halo=HALOD)
    label(ax,76,8,'印度洋',fs=27,color='white',halo=HALOD)
    label(ax,95,71.3,'北冰洋',fs=24.1,color='white',halo=HALOD)
    save(fig,'map_asia_terrain.png')

CLIMATE=[('热带雨林气候','#1e8449'),('热带季风气候','#58b368'),('亚热带季风气候','#a9d97c'),
 ('温带季风气候','#f2d16b'),('温带大陆性气候','#e8a558'),('热带沙漠气候','#e67e22'),
 ('亚寒带针叶林气候','#2e6f5e'),('高原山地气候','#9b8ec4')]
def climate_class(lon,lat,elev):
    if elev>2800 or (elev>2200 and 68<lon<105 and 26<lat<42): return 7
    if lat>59: return 6
    if 14<lat<33 and 34<lon<62: return 5
    if 23<lat<31 and 68<lon<73.5: return 5
    if -9<lat<7.5 and 94<lon<148: return 0
    if 7.5<=lat<10 and 76<lon<80: return 0
    if 5<lat<20 and 117<lon<127: return 1
    if 8<lat<26 and 70<lon<108.5: return 1
    if 21<lat<31 and 100<lon<123: return 2
    if 25<lat<46 and 104<lon<143: return 3
    if lat>44 and lon>122: return 6
    if 30<lat<46 and 26<lon<46: return 2
    return 4
def map_asia_climate():
    ext=view(94,33,146); fig,ax,elev,lons,lats=base_map(ext,'亚洲气候类型分布（示意）')
    ny,nx=elev.shape; sy,sx=6,6
    e2=elev[::sy,::sx]; lo2,la2=lons[::sx],lats[::sy]
    LON,LAT=np.meshgrid(lo2,la2)
    cls=np.vectorize(climate_class)(LON,LAT,e2)
    rgba=np.zeros(cls.shape+(4,),dtype=np.float32)
    import matplotlib.colors as mc
    for i,(n,c) in enumerate(CLIMATE):
        m=(cls==i)&(e2>0); rgba[m]=mc.to_rgba(c,0.62)
    rgba=np.stack([blur(rgba[:,:,i],7) for i in range(4)],axis=2)
    land_mask_overlay(ax,ext,elev,rgba)
    for x,y,s,fs in [(112,1,'热带雨林',22.5),(84,19,'热带季风',22.5),(112,27,'亚热带季风',19.5),(118,38,'温带季风',22.5),
                  (82,49,'温带大陆性',24),(56,23.5,'热带沙漠',22.5),(105,64,'亚寒带针叶林',24),(85,34.5,'高原山地',22.5)]:
        label(ax,x,y,s,fs=fs)
    legend(ax,ext,CLIMATE,'气候类型（示意）')
    save(fig,'map_asia_climate.png')

def asia_profile():
    ext=(40,122,23.5,36.5)
    elev,lons,lats=dem_grid(ext,6,nx=1600,ny=260)
    row=int(np.argmin(np.abs(lats-30)))
    prof=blur(elev[max(0,row-2):row+3].mean(axis=0,keepdims=True),30)[0]
    fig=plt.figure(figsize=(20,13.333),dpi=100)
    ax=fig.add_axes([.055,.30,.90,.62])
    ax.fill_between(lons,0,prof,color='#d9a45b',alpha=.9,zorder=2)
    ax.fill_between(lons,prof,6500,color='#eaf2f8',zorder=1)
    ax.plot(lons,prof,color='#7a4a21',lw=3.6,zorder=3)
    ax.set_xlim(40,122); ax.set_ylim(0,6500); ax.set_ylabel('海拔（米）',fontsize=22.5)
    ax.set_xlabel('经度（沿 30°N 自西向东）',fontsize=22.5)
    ax.set_title('亚洲沿 30°N 地形剖面图（真实高程采样）',fontsize=33,weight='bold',color='#17324a',loc='left',pad=14)
    ax.grid(alpha=.3); ax.tick_params(labelsize=19.5)
    for x,y,s in [(52,2600,'伊朗高原'),(72,4200,'帕米尔—喀喇昆仑'),(88,5400,'青藏高原\n（世界屋脊）'),
                  (105.5,1800,'四川盆地'),(116,1500,'长江中下游平原'),(63,900,'印度河平原西缘')]:
        ax.annotate(s,xy=(x,float(prof[np.argmin(np.abs(lons-x))])),xytext=(x,y),fontsize=24,weight='bold',
                    color='#17324a',ha='center',arrowprops=dict(arrowstyle='-',color='#17324a',lw=1.56),
                    path_effects=HALO)
    # strip map inset
    ax2=fig.add_axes([.055,.045,.90,.20]); ax2.set_xlim(40,122); ax2.set_ylim(23.5,36.5)
    e2,lo2,la2=dem_grid(ext,6,nx=1900,ny=300)
    ax2.imshow(terrain_rgb(e2,ext),extent=[40,122,23.5,36.5],origin='upper',aspect='auto',interpolation='bilinear')
    for f in COUNTRIES:
        for r in rings(f['geometry']):
            if bbox_ok(r,ext):
                xs,ys=zip(*r); ax2.plot(xs,ys,color='#4a3b2c',lw=0.78,alpha=.6)
    ax2.axhline(30,color='#c0392b',lw=3.12)
    ax2.text(41,30.7,'剖面线 30°N',fontsize=21,weight='bold',color='#c0392b',path_effects=HALO)
    ax2.set_yticks([25,30,35]); ax2.tick_params(labelsize=18.7)
    fig.text(.965,.028,'底图: Natural Earth / 高程: Terrarium · 剖面纵轴为真实海拔',fontsize=17.8,ha='right',color='#456')
    save(fig,'asia_profile.png')

def asia_city_map():
    ext=view(107,23,88); fig,ax,*_=base_map(ext,'亚洲人口集聚（主要城市）')
    # darken ocean feel via translucent overlay is skipped; dots sized by metro pop approx
    cities=[(139.7,35.7,'东京',380),(121.5,31.2,'上海',300),(116.4,39.9,'北京',280),(127.0,37.5,'首尔',260),
            (72.9,19.1,'孟买',240),(77.2,28.6,'德里',320),(106.8,-6.2,'雅加达',300),(100.5,13.8,'曼谷',200),
            (90.4,23.8,'达卡',220),(67.0,24.9,'卡拉奇',200),(113.3,23.1,'广州',260),(120.9,14.6,'马尼拉',240),
            (96.2,16.8,'仰光',120),(88.4,22.6,'加尔各答',220),(55.3,25.3,'迪拜',110),(51.4,35.7,'德黑兰',150)]
    for lon,lat,n,pop in cities:
        ax.scatter([lon],[lat],s=pop*2.2,c='#f39c12',alpha=.55,edgecolors='#c0392b',linewidths=1.82,zorder=15)
        label(ax,lon,lat+2.0,n,fs=21)
    label(ax,80,44,'人口多集聚于东部、南部沿海与大河平原',fs=25.6)
    save(fig,'asia_city.jpg')

def jp_map():
    ext=view(137.5,38,28); fig,ax,*_=base_map(ext,'日本群岛地形')
    for x,y,s,fs,rot in [(142.6,43.6,'北海道',25.6,0),(140.8,39.5,'本州',28.4,-38),(133.5,34.6,'四国',24,0),
                          (130.7,32.8,'九州',24,0),(146,41.5,'太平洋',25.6,0),(133,40.5,'日本海',24.1,0)]:
        c='white' if s in('太平洋','日本海') else '#17324a'
        label(ax,x,y,s,fs=fs,rot=rot,color=c,halo=HALOD if c=='white' else HALO)
    # Pacific coast industrial belt
    belt=[(139.7,35.7,'东京'),(139.6,35.4,'横滨'),(136.9,35.2,'名古屋'),(135.5,34.7,'大阪'),(135.2,34.7,'神户'),(130.4,33.9,'北九州')]
    xs,ys=zip(*[(a,b) for a,b,_ in belt])
    ax.plot(xs,ys,color='#c0392b',lw=3.90,alpha=.75,zorder=14)
    for lon,lat,n in belt:
        dy=0.62 if n in ('神户','横滨') else -0.75
        dx=-0.9 if n=='神户' else 0.9 if n=='大阪' else 0
        city(ax,lon,lat,n,fs=19.5,dx=dx,dy=dy,size=59.4)
    label(ax,139.5,33.6,'太平洋沿岸工业带',fs=24,color='#a93226')
    city(ax,141.35,43.06,'札幌',fs=19.5,dy=.55,size=52.8)
    save(fig,'jp_map.jpg')

def jp_fuji_map():
    ext=view(138.73,35.36,1.7); fig,ax,elev,lons,lats=base_map(ext,'富士山地区地形',z=11,graticule=False)
    LON,LAT=np.meshgrid(lons,lats)
    cs=ax.contour(LON,LAT,blur(elev,2),levels=[500,1000,1500,2000,2500,3000,3500],
                  colors='#6b4a2f',linewidths=0.91,alpha=.65,zorder=7)
    ax.clabel(cs,fontsize=15.3,fmt='%d m')
    ax.scatter([138.727],[35.361],s=190,marker='^',c='#c0392b',edgecolors='white',linewidths=1.82,zorder=16)
    label(ax,138.727,35.415,'富士山 3776 米',fs=27,color='#a93226')
    label(ax,138.60,35.50,'河口湖',fs=21,color='#1a5276')
    label(ax,138.95,35.28,'駿河湾',fs=21,color='white',halo=HALOD)
    save(fig,'jp_fuji.jpg')

def jp_port_map():
    ext=view(139.78,35.45,2.3); fig,ax,*_=base_map(ext,'东京湾与横滨港',z=10,graticule=False)
    city(ax,139.77,35.68,'东京',fs=24,dy=.07)
    city(ax,139.64,35.44,'横滨港',fs=24,dy=-.09)
    city(ax,140.32,35.61,'千叶港',fs=21,dy=.06)
    label(ax,139.85,35.38,'东京湾',fs=25.6,color='white',halo=HALOD)
    label(ax,139.55,35.15,'相模湾',fs=22.5,color='white',halo=HALOD)
    ax.annotate('',xy=(139.66,35.42),xytext=(140.15,34.95),
        arrowprops=dict(arrowstyle='->',color='#c0392b',lw=4.16,connectionstyle='arc3,rad=0.25'),zorder=15)
    label(ax,140.12,35.12,'远洋航线',fs=22.5,color='#a93226',rot=52)
    ax.annotate('',xy=(139.80,35.62),xytext=(139.68,35.47),
        arrowprops=dict(arrowstyle='->',color='#7d3c98',lw=3.38),zorder=15)
    label(ax,139.90,35.55,'港区—工业区',fs=21,color='#6c3483')
    save(fig,'jp_port.jpg')

def map_plates():
    ext=view(131,36,64); fig,ax,*_=base_map(ext,'东亚板块边界与火山地震带')
    trench=[(156,52),(150,47),(145.5,43),(143,40.5),(141.8,37.5),(141.5,34.5),(140.5,31),(139.5,28),(140,24),(142,20),(144,16)]
    xs,ys=zip(*trench); ax.plot(xs,ys,color='#1a5276',lw=4.16,ls=(0,(8,3)),zorder=12)
    label(ax,148.5,38.5,'日本海沟',fs=24,color='#154360',rot=-68)
    label(ax,145,23,'伊豆—小笠原海沟',fs=21,color='#154360',rot=-72)
    # Ryukyu / Nankai trough
    tr2=[(122,25),(126,27.5),(130,30),(133,32.5),(136,33.8),(139,34.8)]
    xs,ys=zip(*tr2); ax.plot(xs,ys,color='#1a5276',lw=3.38,ls=(0,(8,3)),zorder=12)
    label(ax,128,26.2,'琉球海沟',fs=21,color='#154360',rot=24)
    # volcano arc dots
    volc=[(140.9,42.6),(140.7,40.6),(140.5,39.1),(139.8,37.4),(138.73,35.36),(137.6,35.9),(136.8,36.2),
          (135.0,34.9),(133.6,34.4),(131.1,33.3),(130.3,31.6),(129.3,32.75),(141.7,44.4),(142.9,43.4)]
    ax.scatter([v[0] for v in volc],[v[1] for v in volc],s=85,marker='^',c='#e74c3c',edgecolors='white',linewidths=1.17,zorder=15)
    label(ax,136.2,38.6,'火山带',fs=24,color='#a93226')
    for x0,y0 in [(154,44),(152,35),(150,26)]:
        ax.annotate('',xy=(x0-5.5,y0+1.2),xytext=(x0,y0),
            arrowprops=dict(arrowstyle='->',color='#c0392b',lw=5.20,mutation_scale=30),zorder=14)
    label(ax,152,40.5,'太平洋板块',fs=28.4,color='#a93226')
    label(ax,152,37.8,'向西俯冲',fs=22.5,color='#a93226')
    label(ax,114,45,'欧亚板块',fs=28.4)
    label(ax,138,42,'日本群岛',fs=24,rot=-45)
    label(ax,133,20.5,'菲律宾海板块',fs=24,color='#7d3c98')
    ax.annotate('',xy=(130,24.5),xytext=(134,21.5),arrowprops=dict(arrowstyle='->',color='#7d3c98',lw=4.42,mutation_scale=26),zorder=14)
    label(ax,116,28,'中国',fs=24.1); label(ax,127.5,37,'朝鲜半岛',fs=21)
    fig.savefig(f'{OUT}/map_plates.jpg',dpi=100,pil_kwargs={'quality':86})
    print('saved map_plates.jpg',os.path.getsize(f'{OUT}/map_plates.jpg')//1024,'KB')
    return fig

def sea_map():
    ext=view(107.5,12.5,54); fig,ax,*_=base_map(ext,'东南亚地形与国家')
    for x,y,s in [(95.5,21,'缅甸'),(101,15.5,'泰国'),(103,12.5,'柬埔寨'),(107.5,15,'越南'),(103.8,18.5,'老挝'),
                  (102,4.2,'马来西亚'),(113,1.5,'印度尼西亚'),(121,14,'菲律宾'),(103.85,1.3,'新加坡')]:
        label(ax,x,y,s,fs=22.5 if s!='新加坡' else 12)
    # mountain/river alternation arrows in Indochina
    for lon in (97.5,100,103,106):
        ax.annotate('',xy=(lon,13.5),xytext=(lon,20.5),
            arrowprops=dict(arrowstyle='->',color='#7a4a21',lw=2.86,ls='--'),zorder=12)
    label(ax,101.5,23.5,'山河相间 · 纵列分布',fs=25.6,color='#6e3b12')
    label(ax,99,9,'马六甲海峡',fs=21,color='white',halo=HALOD,rot=-48)
    label(ax,116,16,'南海',fs=24.1,color='white',halo=HALOD)
    label(ax,95.5,6,'印度洋',fs=22.5,color='white',halo=HALOD)
    label(ax,103.9,21.5,'湄公河',fs=19.5,color='#1a5276',rot=-70)
    save(fig,'sea_map.jpg')

def sea_route():
    ext=view(102,3.8,15); fig,ax,*_=base_map(ext,'马六甲海峡与新加坡',z=8)
    city(ax,103.85,1.29,'新加坡',fs=24,dy=-.55)
    city(ax,101.4,3.0,'吉隆坡',fs=21,dy=.5)
    label(ax,102,5.6,'马来半岛',fs=27)
    label(ax,99.3,2.2,'苏门答腊岛',fs=26,rot=-48)
    label(ax,100.2,4.6,'马六甲海峡',fs=24.1,color='white',halo=HALOD,rot=-48)
    route=[(94.8,6.6),(97.6,5.4),(99.8,3.6),(101.6,2.3),(103.4,1.25),(105.0,1.55),(106.5,2.4)]
    xs,ys=zip(*route); ax.plot(xs,ys,color='#c0392b',lw=4.42,ls=(0,(7,3)),zorder=14)
    ax.annotate('',xy=(106.5,2.4),xytext=(105.2,1.7),arrowprops=dict(arrowstyle='->',color='#c0392b',lw=4.42),zorder=15)
    label(ax,105.6,3.1,'国际航线（印度洋 ↔ 太平洋）',fs=22.5,color='#a93226')
    label(ax,103.85,2.6,'“十字路口”',fs=22.5,color='#a93226')
    save(fig,'sea_route.jpg')

def sea_palm_map():
    ext=view(107,3,38); fig,ax,elev,lons,lats=base_map(ext,'油棕种植区（示意）')
    LON,LAT=np.meshgrid(lons,lats)
    m=(elev>0)&(elev<350)&(LAT>-5)&(LAT<7.5)&(LON>95)&(LON<120)
    rgba=np.zeros(elev.shape+(4,),dtype=np.float32); rgba[m]=[0.13,0.55,0.25,0.55]
    land_mask_overlay(ax,ext,elev,rgba)
    label(ax,102,4.5,'马来半岛',fs=24); label(ax,101.5,0.5,'苏门答腊',fs=22.5,rot=-45)
    label(ax,114,1,'加里曼丹岛',fs=24)
    legend(ax,ext,[('油棕主产区（低地热带，示意）','#218c40')])
    save(fig,'sea_palm.jpg')

def sea_terrace_map():
    ext=view(121.05,16.92,3.4); fig,ax,elev,lons,lats=base_map(ext,'吕宋岛北部山地（巴纳韦）',z=10,graticule=False)
    LON,LAT=np.meshgrid(lons,lats)
    cs=ax.contour(LON,LAT,blur(elev,2),levels=[500,1000,1500,2000,2500],colors='#6b4a2f',linewidths=0.91,alpha=.6,zorder=7)
    ax.clabel(cs,fontsize=15.3,fmt='%d m')
    city(ax,121.06,16.93,'巴纳韦梯田',fs=24,dy=.14)
    label(ax,120.35,16.55,'南中国海',fs=22.5,color='white',halo=HALOD)
    label(ax,121.6,17.35,'科迪勒拉山脉',fs=22.5,rot=-35)
    save(fig,'sea_terrace.jpg')

def india_ext(): return view(78.5,21.3,40)
def in_rain():
    ext=india_ext(); fig,ax,elev,lons,lats=base_map(ext,'印度年降水量分布（示意）')
    mask=country_mask('India',lons,lats)
    LON,LAT=np.meshgrid(lons,lats)
    zone=np.ones(elev.shape,dtype=int)  # 1:1000-2000 default
    zone[(LON<76)&(LAT>21)]=2
    zone[(LON<73.5)&(LAT>23.5)]=3
    zone[((LON>72)&(LON<77.5)&(LAT<21)&(LAT>8))|((LON>87)&(LAT>21.5))]=0
    zone[(LAT<17)&(LON>77.5)&(LON<80.5)]=2
    cols=['#145a8c','#4a9ec4','#bcd9a8','#ecd9a0']
    import matplotlib.colors as mc
    rgba=np.zeros(elev.shape+(4,),dtype=np.float32)
    for i,c in enumerate(cols): rgba[mask&(zone==i)]=mc.to_rgba(c,0.66)
    rgba=np.stack([blur(rgba[:,:,i],9) for i in range(4)],axis=2)
    land_mask_overlay(ax,ext,elev,rgba)
    label(ax,74.5,15,'西海岸\n多雨',fs=22.5,color='#0b3d66')
    label(ax,92.5,25.5,'东北部\n多雨',fs=22.5,color='#0b3d66')
    label(ax,70.8,27.5,'西北部\n干旱',fs=22.5,color='#7a4a21')
    label(ax,82,21,'中部',fs=21)
    # SW monsoon arrows
    for x0,y0 in [(66,10),(70,7),(88,9)]:
        ax.annotate('',xy=(x0+4,y0+3.4),xytext=(x0,y0),arrowprops=dict(arrowstyle='->',color='#1a5276',lw=3.90),zorder=14)
    label(ax,66,15.5,'西南季风',fs=22.5,color='#154360',rot=42)
    legend(ax,ext,[('>2000 mm',cols[0]),('1000–2000 mm',cols[1]),('500–1000 mm',cols[2]),('<500 mm',cols[3])],'年降水量（示意）')
    save(fig,'in_rain.jpg')

def in_rice_map():
    ext=view(86,24.5,31); fig,ax,elev,lons,lats=base_map(ext,'恒河平原与水稻种植区（示意）')
    LON,LAT=np.meshgrid(lons,lats)
    m=(elev>0)&(elev<300)&(LAT>20.5)&(LAT<29)&(LON>76)&(LON<97)
    rgba=np.zeros(elev.shape+(4,),dtype=np.float32); rgba[m]=[0.25,0.68,0.30,0.50]
    land_mask_overlay(ax,ext,elev,rgba)
    label(ax,84,26.8,'恒河平原',fs=25.6)
    label(ax,90.5,23.8,'恒河三角洲',fs=22.5)
    label(ax,82,23.2,'水稻主产区',fs=24,color='#145a32')
    city(ax,88.4,22.6,'加尔各答',fs=21,dy=-.8)
    city(ax,85.1,25.6,'巴特那',fs=19.5,dy=.7)
    label(ax,84,29.8,'喜马拉雅山脉',fs=22.5,rot=6)
    save(fig,'in_rice.jpg')

def in_it_map():
    ext=india_ext(); fig,ax,*_=base_map(ext,'印度信息技术产业中心')
    city(ax,77.59,12.97,'班加罗尔',fs=24.1,dy=-1.15,size=198,color='#7d3c98')
    city(ax,78.49,17.39,'海得拉巴',fs=24,dy=.95,size=145.2,color='#7d3c98')
    city(ax,72.88,19.08,'孟买',fs=21,dy=.8,size=79.2)
    city(ax,77.21,28.61,'新德里',fs=21,dy=.8,size=79.2)
    city(ax,80.27,13.08,'金奈',fs=21,dx=1.6,dy=-.4,size=79.2)
    label(ax,77.6,10.6,'“印度硅谷”',fs=22.5,color='#6c3483')
    label(ax,84,24,'印度',fs=27)
    save(fig,'in_it.jpg')

# ---------- DEM 3D oblique terrain renders ----------
PHOTO_CREDITS=[]
def oblique(ext,z,title,subtitle,labels3d,exag,azim=-58,elev_view=40,photo_file=None,photo_caption=None,grid=(330,220),water=(),show_credit=True):
    """labels3d: (lon,lat,text,fontsize,color). Real DEM surface, vertical exaggeration noted."""
    elev,lons,lats=dem_grid(ext,z,nx=grid[0]*3,ny=grid[1]*3)
    for wlon,wlat,rx,ry in water:  # 湖面按真实位置绘为水体（DEM 中湖面高程为正）
        LONg,LATg=np.meshgrid(lons,lats)
        elev=np.where(((LONg-wlon)/rx)**2+((LATg-wlat)/ry)**2<1,-30.0,elev)
    rgb=terrain_rgb(elev,ext)
    step=3
    # 小范围少平滑，保峰顶（富士山 3776m 不被抹平）
    e2=blur(elev,3 if ext[1]-ext[0]<6 else 4)[::step,::step]; rgb2=rgb[::step,::step]
    lo2,la2=lons[::step],lats[::step]
    midlat=(ext[2]+ext[3])/2; kx=math.cos(math.radians(midlat))
    LON,LAT=np.meshgrid(lo2*kx,la2)
    zsurf=np.where(e2>0,e2,e2*0.12)/111000.0*exag
    fig=plt.figure(figsize=(20,13.333),dpi=100); fig.patch.set_facecolor('#e9f2f8')
    ax=fig.add_axes([0,0,1,1],projection='3d')
    ax.plot_surface(LON,LAT,zsurf,facecolors=rgb2,rstride=1,cstride=1,shade=False,
                    antialiased=True,linewidth=0.00)
    ax.set_xlim(ext[0]*kx,ext[1]*kx); ax.set_ylim(ext[2],ext[3])
    zmax=max(zsurf.max()*1.25,0.05); ax.set_zlim(min(zsurf.min(),0),zmax)
    ax.set_box_aspect(((ext[1]-ext[0])*kx,ext[3]-ext[2],zmax*2.2),zoom=1.66)
    ax.patch.set_alpha(0)
    for pane in (ax.xaxis.pane,ax.yaxis.pane,ax.zaxis.pane):
        pane.set_facecolor((1,1,1,0)); pane.set_edgecolor((1,1,1,0))
    ax.view_init(elev=elev_view,azim=azim); ax.set_axis_off()
    try: ax.set_proj_type('persp',focal_length=0.6)
    except Exception: pass
    for lon,lat,txt,fs,col in labels3d:
        zi=float(np.interp(lat,la2[::-1],e2[::-1,int(np.argmin(np.abs(lo2-lon)))])) if False else 0
        # sample nearest elev
        iy=int(np.argmin(np.abs(la2-lat))); ix=int(np.argmin(np.abs(lo2-lon)))
        zz=max(float(zsurf[iy,ix]),0)+zmax*0.06
        ax.text(lon*kx,lat,zz,txt,fontsize=fs,weight='bold',color=col,ha='center',zorder=30,path_effects=HALO)
    fig.text(.04,.94,title,fontsize=39.6,weight='bold',color='#17324a',va='top',ha='left',
             bbox=dict(boxstyle='round,pad=0.45',facecolor='white',alpha=.85,edgecolor='none'))
    if subtitle:
        fig.text(.04,.87,subtitle,fontsize=23.4,color='#23455f',va='top',ha='left',
                 bbox=dict(boxstyle='round,pad=0.4',facecolor='white',alpha=.75,edgecolor='none'))
    if show_credit:  # 首页封面不带参数条（owner 2026-12-17），来源见 SOURCES.md
        fig.text(.965,.03,f'真实高程 DEM 立体渲染 · 垂直夸大 ×{exag} · 底图: Natural Earth / 高程: Terrarium',
                 fontsize=18.7,ha='right',color='#17324a',path_effects=HALO)
    if photo_file:
        for c in [commons_info(photo_file)]:
            try:
                p=download_photo(c['title']); im=Image.open(p).convert('RGB')
                tw,th=im.width,int(im.width*0.66)
                if th>im.height: th=im.height; tw=int(th/0.66)
                x0=(im.width-tw)//2; y0=max(0,int((im.height-th)*0.35))
                im=im.crop((x0,y0,x0+tw,y0+th))
                im=ImageEnhance.Contrast(im).enhance(1.05); im=ImageEnhance.Color(im).enhance(1.07)
                iax=fig.add_axes([.016,.045,.36,.325]); iax.imshow(im); iax.set_axis_off()
                for sp in iax.spines.values(): sp.set_visible(True); sp.set_color('white'); sp.set_linewidth(3)
                iax.set_title(f"{photo_caption}（实拍）",fontsize=21,weight='bold',color='#17324a',
                              bbox=dict(boxstyle='round,pad=0.3',facecolor='white',alpha=.85,edgecolor='none'))
                fig.text(.016,.014,f"照片: Wikimedia Commons / {c['author'] or '佚名'} / {c['license']}",
                         fontsize=16.1,color='#17324a',path_effects=HALO)
                PHOTO_CREDITS.append((photo_caption,c))
                break
            except Exception as e: print('inset photo fail',e)
    return fig

def hero7():
    ext=view(97,33,134)
    fig=oblique(ext,5,'亚洲地形','高原山地居中 · 平原分布四周 · 地势中部高、四周低',
        [(85,34.5,'青藏高原',36,'#5b2c0e'),(74,60,'西西伯利亚平原',30,'#1e5631'),(116,32,'长江中下游平原',27,'#1e5631'),
         (86,26.5,'恒河平原',27,'#1e5631'),(57,24,'阿拉伯高原',27,'#5b2c0e'),(136,20,'太平洋',32,'#0b3d66'),
         (74,11,'印度洋',30,'#0b3d66')],exag=55,azim=-62,elev_view=42,show_credit=False)
    save(fig,'hero7.jpg')
def hero8():
    ext=view(126,47,88)
    fig=oblique(ext,6,'东亚—北亚地形','俄罗斯远东 · 日本群岛 · 太平洋西岸岛弧',
        [(112,54,'西西伯利亚平原',29,'#1e5631'),(129,63,'中西伯利亚高原',29,'#5b2c0e'),
         (140,44,'日本群岛',30,'#17324a'),(118,37.5,'华北平原',27,'#1e5631'),(148,38,'太平洋',32,'#0b3d66'),
         (107,36,'青藏高原',30,'#5b2c0e')],exag=45,azim=-60,elev_view=42,show_credit=False)
    save(fig,'hero8.jpg')
def jp_fuji_map():
    ext=view(138.80,35.29,1.0)
    fig=oblique(ext,11,'富士山','活火山 · 海拔 3776 米 · 圆锥形山体',
        [(138.68,35.40,'富士山 3776 米',32,'#a93226'),(138.75,35.535,'河口湖',26,'#1a5276')],
        exag=3.6,azim=-55,elev_view=48,
        water=[(138.76,35.52,0.055,0.022)],
        photo_file='File:Lake Kawaguchiko Sakura Mount Fuji 4.JPG',photo_caption='富士山与河口湖',grid=(310,207))
    # 骏河湾标注压在右下海水上（3D 坐标投影会落到实拍小图后）
    fig.text(.80,.085,'骏河湾',fontsize=26,weight='bold',color='#0b3d66',ha='center',zorder=30,path_effects=HALO)
    save(fig,'jp_fuji.jpg')
def sea_terrace_map():
    ext=view(121.05,16.92,3.0)
    fig=oblique(ext,10,'巴纳韦梯田','菲律宾吕宋岛北部山地 · 依山开垦的梯田',
        [(121.06,17.02,'巴纳韦',25.6,'#145a32'),(121.55,17.4,'科迪勒拉山脉',22.5,'#5b2c0e'),
         (120.35,16.5,'南中国海',21,'#0b3d66')],exag=6,azim=-58,elev_view=40,
        photo_file='File:Banaue Philippines Banaue-Rice-Terraces-01.jpg',photo_caption='巴纳韦梯田',grid=(310,207))
    save(fig,'sea_terrace.jpg')

# ---------- Wikimedia Commons photos ----------
PHOTO_JOBS={  # pinned exact Commons files (author/license fetched live, recorded in SOURCES)
 'asia_city.jpg':('File:Pudong Shanghai November 2017 HDR panorama.jpg','上海夜景 · 亚洲城市人口集聚'),
 'jp_port.jpg':('File:Tokyo Bay Gantry Crane.jpg','东京湾集装箱船（横滨港航线）'),
 'sea_palm.jpg':('File:Oil palm plantation in Mersing District.jpg','油棕种植园（马来西亚）'),
 'in_rice.jpg':('File:Flooded paddy field Raichur Karnataka India monsoon irrigation July 2025.jpg','印度水稻田'),
 'in_it.jpg':('File:IBM Bangalore Manyata 2.jpg','班加罗尔科技园区（印度信息技术中心）'),
}
def commons_info(title):
    params={'action':'query','format':'json','titles':title,'prop':'imageinfo','iiprop':'url|size|extmetadata'}
    url='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(params)
    for attempt in range(4):
        try:
            req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 geo7b-courseware'})
            with urllib.request.urlopen(req,timeout=40) as r: data=json.load(r)
            break
        except Exception:
            if attempt==3: raise
            time.sleep(6*(attempt+1))
    pg=list(data['query']['pages'].values())[0]; ii=pg['imageinfo'][0]; em=ii.get('extmetadata',{})
    return {'title':pg['title'],'width':ii['width'],'height':ii['height'],
            'license':strip_html(em.get('LicenseShortName',{}).get('value','')),
            'author':strip_html(em.get('Artist',{}).get('value',''))[:80],
            'descurl':ii['descriptionurl']}
def strip_html(s): return re.sub('<[^>]+>','',s or '').strip()
def commons_search(query):
    params={'action':'query','format':'json','generator':'search','gsrsearch':query+' filetype:bitmap',
            'gsrnamespace':6,'gsrlimit':20,'prop':'imageinfo','iiprop':'url|size|extmetadata'}
    url='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(params)
    for attempt in range(3):
        try:
            req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 geo7b-courseware'})
            with urllib.request.urlopen(req,timeout=40) as r: data=json.load(r)
            break
        except Exception:
            if attempt==2: raise
            time.sleep(6*(attempt+1))
    pages=list(data.get('query',{}).get('pages',{}).values())
    pages.sort(key=lambda p:p.get('index',99))
    out=[]
    for p in pages:
        ii=p['imageinfo'][0]; em=ii.get('extmetadata',{})
        lic=strip_html(em.get('LicenseShortName',{}).get('value',''))
        if not re.search(r'^(CC0|Public domain|PD|CC BY)',lic,re.I): continue
        if ii['width']<1600 or ii['height']<900: continue
        if ii['width']/ii['height']<1.25: continue
        out.append({'title':p['title'],'width':ii['width'],'height':ii['height'],'license':lic,
                    'author':strip_html(em.get('Artist',{}).get('value',''))[:80],
                    'descurl':ii['descriptionurl']})
    return out
def download_photo(title):
    fn=title.replace('File:','')
    p=f'{PHOTOS}/{re.sub(r"[^A-Za-z0-9._-]","_",fn)}'
    if os.path.exists(p) and os.path.getsize(p)>50000: return p
    url='https://commons.wikimedia.org/wiki/Special:FilePath/'+urllib.parse.quote(fn)+'?width=3000'
    req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 geo7b-courseware'})
    with urllib.request.urlopen(req,timeout=90) as r: data=r.read()
    open(p,'wb').write(data); return p
PHOTO_PREF={'jp_port.jpg':(['Gantry Crane','Tokyo Bay (961'],['Hamburg']),
 'sea_palm.jpg':(['Mersing','Melaka'],['Paloh']),
 'in_rice.jpg':(['Flooded paddy','paddy field'],['Sunrise','Stubble']),
 'in_it.jpg':(['IBM'],['Embassy'])}
def rank_cands(cands,pref=None,exclude=None):
    pref=pref or []; exclude=exclude or ['Tribesman','portrait','Portrait']
    def score(c):
        sc=0
        for p in pref:
            if p.lower() in c['title'].lower(): sc-=10
        for e in exclude:
            if e.lower() in c['title'].lower(): sc+=10
        return sc
    return sorted(cands,key=score)
def make_photo(name,title,caption):
    for c in [commons_info(title)]:
        try:
            p=download_photo(c['title']); im=Image.open(p).convert('RGB')
            if im.width<1400: continue
            # center crop 3:2 (bias slightly up)
            tw,th=im.width,int(im.width*1333/2000)
            if th>im.height: th=im.height; tw=int(th*2000/1333)
            x0=(im.width-tw)//2; y0=max(0,int((im.height-th)*0.38))
            im=im.crop((x0,y0,x0+tw,y0+th)).resize((2000,1333),Image.LANCZOS)
            im=ImageEnhance.Contrast(im).enhance(1.05); im=ImageEnhance.Color(im).enhance(1.07)
            im=im.filter(ImageFilter.UnsharpMask(radius=2.2,percent=85,threshold=2))
            d=ImageDraw.Draw(im,'RGBA')
            fcap=ImageFont.truetype(FONTB,48); fcr=ImageFont.truetype(FONT,28)
            d.rounded_rectangle([32,32,32+d.textlength(caption,font=fcap)+56,32+86],radius=18,fill=(255,255,255,215))
            d.text((60,50),caption,font=fcap,fill=(23,50,74))
            credit=f"照片: Wikimedia Commons / {c['author'] or '佚名'} / {c['license']}"
            cw=d.textlength(credit,font=fcr)
            d.rounded_rectangle([2000-cw-72,1333-76,1976,1313],radius=12,fill=(0,0,0,145))
            d.text((2000-cw-48,1333-66),credit,font=fcr,fill=(255,255,255))
            im.save(f'{OUT}/{name}',quality=86)
            print('photo saved',name,c['title'],c['license'])
            return c
        except Exception as e:
            print('photo fail',name,c['title'],e)
    return None

def main():
    only=sys.argv[1:] or None
    jobs=[('hero7.jpg',hero7),('hero8.jpg',hero8),('map_asia_terrain.png',map_asia_terrain),
          ('map_asia_climate.png',map_asia_climate),('asia_profile.png',asia_profile),
          ('asia_city.jpg',asia_city_map),('jp_map.jpg',jp_map),('jp_fuji.jpg',jp_fuji_map),
          ('jp_port.jpg',jp_port_map),('sea_map.jpg',sea_map),('sea_route.jpg',sea_route),
          ('sea_palm.jpg',sea_palm_map),('sea_terrace.jpg',sea_terrace_map),
          ('in_rain.jpg',in_rain),('in_rice.jpg',in_rice_map),('in_it.jpg',in_it_map)]
    for name,fn in jobs:
        if only and name not in only: continue
        fn()
    if not only or 'map_plates.jpg' in only:
        fig=map_plates()
        fig.savefig(f'{OUT}/map_plates.png',dpi=100); plt.close(fig)
        Image.open(f'{OUT}/map_plates.png').convert('RGB').quantize(colors=256,method=Image.MEDIANCUT).save(f'{OUT}/map_plates.png',optimize=True)
        print('saved map_plates.png',os.path.getsize(f'{OUT}/map_plates.png')//1024,'KB')
    # photos replace fallback maps where licensed photo found
    sources=['# geo7b subset A — 图片来源\n',
             '地图/示意图（2000×1333）：Natural Earth 50m（公有领域）国界/河流/湖泊 + Terrarium 高程瓦片（AWS Open Data）真实地形晕渲；hero7/hero8/jp_fuji/sea_terrace 为真实 DEM 立体渲染（图内注明垂直夸大倍数）。',
             '气候/降水/种植区为教材示意分级（图内已标注“示意”），剖面为沿 30°N 真实高程采样。\n',
             '## 实物照片（Wikimedia Commons）\n']
    for name,(q,cap) in PHOTO_JOBS.items():
        c=make_photo(name,q,cap) if (not only or name in only) else commons_info(q)
        sources.append(f"- `{name}` — {c['title']}，作者：{c['author'] or '佚名'}，许可：{c['license']}，"
                       f"原始尺寸 {c['width']}×{c['height']}，来源：{c['descurl']}")
    for cap,fn in [('富士山与河口湖','File:Lake Kawaguchiko Sakura Mount Fuji 4.JPG'),
                   ('巴纳韦梯田','File:Banaue Philippines Banaue-Rice-Terraces-01.jpg')]:
        c=commons_info(fn)
        sources.append(f"- 实拍小图（{cap}）— {c['title']}，作者：{c['author'] or '佚名'}，许可：{c['license']}，来源：{c['descurl']}")
    open(f'{OUT}/SOURCES.md','w',encoding='utf-8').write('\n'.join(sources)+'\n')
    print('DONE')
if __name__=='__main__': main()
