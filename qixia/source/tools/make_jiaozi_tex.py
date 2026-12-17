from PIL import Image, ImageDraw, ImageFont
import random, math
random.seed(12)
W,H=760,1020
SER="/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"
def F(s): return ImageFont.truetype(SER,s)
def paper():
    im=Image.new('RGB',(W,H),(232,216,178)); d=ImageDraw.Draw(im,'RGBA')
    for _ in range(9000):
        x,y=random.randrange(W),random.randrange(H); r=random.randrange(1,3)
        c=random.choice([(210,190,145,60),(245,232,200,60),(190,165,120,45)])
        d.ellipse([x,y,x+r,y+r],fill=c)
    for _ in range(260):  # fibers
        x,y=random.randrange(W),random.randrange(H); a=random.uniform(0,6.28); l=random.randrange(6,22)
        d.line([x,y,x+l*math.cos(a),y+l*math.sin(a)],fill=(200,175,130,70),width=1)
    # aged edges
    for i in range(26):
        d.rectangle([i,i,W-i,H-i],outline=(170,140,95,10))
    return im,d
INK=(52,42,32); RED=(158,44,32)
def border(d):
    d.rectangle([26,26,W-26,H-26],outline=INK,width=7)
    d.rectangle([44,44,W-44,H-44],outline=INK,width=3)
def vtext(d,x,y,s,size,fill=INK,gap=1.12):
    for i,ch in enumerate(s):
        d.text((x,y+i*size*gap),ch,font=F(size),fill=fill,anchor='ma')
def coin(d,cx,cy,r,ch):
    d.ellipse([cx-r,cy-r,cx+r,cy+r],outline=INK,width=5)
    d.ellipse([cx-r+7,cy-r+7,cx+r-7,cy+r-7],outline=INK,width=2)
    d.rectangle([cx-r*.34,cy-r*.34,cx+r*.34,cy+r*.34],outline=INK,width=4)
    for dx,dy in [(0,-r*.68),(0,r*.68),(-r*.68,0),(r*.68,0)]:
        d.text((cx+dx,cy+dy),ch,font=F(int(r*.52)),fill=INK,anchor='mm')
def seal(d,x,y,s,size=54):
    d.rounded_rectangle([x,y,x+size*1.25,y+size*1.25],radius=8,fill=(168,48,36,215))
    vtext(d,x+size*.62,y+8,s,int(size*.52),(245,230,205),1.05)
# FRONT based on plate layout: top 10 coins, middle text, bottom house+figures
im,d=paper(); border(d)
d.text((W/2,58),"交 子",font=F(64),fill=INK,anchor='ma')
chars="交子务印行用"
for row in range(2):
    for i in range(5):
        coin(d,118+i*132,196+row*118,52,chars[(row*5+i)%len(chars)])
d.line([60,442,W-60,442],fill=INK,width=4)
cols=["除四川外许于诸路州县公私从便","本务收换每贯收脚钱三十文","伪造交子者处斩赏钱一千贯","益州交子务监造行用"]
for i,s in enumerate(cols):
    vtext(d,W-118-i*92,462,s[:7],40)
vtext(d,96,462,"一贯",58,RED)
d.line([60,800,W-60,800],fill=INK,width=4)
# house: tiled roof, pillars, counter, robed figures
d.polygon([(140,862),(380,812),(620,862),(580,862),(380,826),(180,862)],fill=(90,70,50))
for i in range(9): d.line([185+i*49,858,380,820],fill=(60,45,32),width=2)
d.line([170,862,590,862],fill=INK,width=6)
for x in [200,315,445,560]: d.line([x,862,x,952],fill=INK,width=7)
d.rectangle([305,912,465,946],outline=INK,width=5)
d.line([305,929,465,929],fill=INK,width=3)
for cx in [252,512]:
    d.ellipse([cx-16,878,cx+16,910],fill=(222,196,160),outline=INK,width=4)
    d.polygon([(cx-26,952),(cx-14,910),(cx+14,910),(cx+26,952)],fill=(70,86,96),outline=INK)
    d.line([cx,922,cx+30,936],fill=INK,width=6)
seal(d,205,690,"交子务",52); seal(d,80,700,"监造",46)
im.save('qixia/source/assets/img/m12-jiaozi-front.jpg',quality=92)
# BACK
im,d=paper(); border(d)
d.text((W/2,120),"交 子 务",font=F(72),fill=INK,anchor='ma')
vtext(d,W/2-90,300,"天圣元年置务",46); vtext(d,W/2+90,300,"官府发行兑换",46)
for row in range(2):
    for i in range(5): coin(d,118+i*132,640+row*118,52,chars[(row*5+i)%len(chars)])
seal(d,W/2-40,330,"益州",64)
d.text((W/2,930),"复原示意 · 非原件",font=F(34),fill=RED,anchor='ma')
im.save('qixia/source/assets/img/m12-jiaozi-back.jpg',quality=92)
print('done')
