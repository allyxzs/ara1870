#!/usr/bin/env python3
"""Generate assets/print.png and assets/demo.gif (PIL, offline, deterministic)."""
import os
from PIL import Image, ImageDraw, ImageFont
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..")
ACCENT="#f87171"; ACCENT2="#fbbf24"; BG="#140b10"
NAMES=['Rio Azul Bridge', 'Sierra Pass Post', 'Coastal Gate', 'Desert Line Post', 'Forest Checkpoint', 'Twin Cities Gate']; SCORES=[99.38, 69.17, 100.0, 13.75, 59.79, 97.5]
def font(sz,bold=True):
    p="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p,sz)
def hexrgb(h): return tuple(int(h[i:i+2],16) for i in (1,3,5))
def frame(progress=1.0):
    img=Image.new("RGB",(1200,750),hexrgb(BG)); d=ImageDraw.Draw(img,"RGBA")
    for i in range(9): d.ellipse([880-i*36,-160-i*10,1420-i*36,300-i*10],outline=hexrgb(ACCENT)+(26,))
    d.text((56,44),"ARA 1870",font=font(24),fill=hexrgb(ACCENT))
    d.text((56,78),"Border Crossing Planner",font=font(46),fill=(241,245,249))
    d.text((56,140),"border barrier line",font=font(24,False),fill=(148,163,184))
    for i,(nm,sc) in enumerate(zip(NAMES,SCORES)):
        y=210+i*76
        d.rounded_rectangle([56,y,1144,y+58],18,fill=(255,255,255,14),outline=(255,255,255,36))
        d.text((80,y+15),nm,font=font(24),fill=(226,232,240))
        d.rounded_rectangle([430,y+20,980,y+38],9,fill=(255,255,255,26))
        w=int(550*sc/100*progress)
        if w>18: d.rounded_rectangle([430,y+20,430+w,y+38],9,fill=hexrgb(ACCENT))
        d.text((1000,y+13),f"{sc:.1f}",font=font(26),fill=hexrgb(ACCENT2))
    d.text((56,692),"127.0.0.1:18700 - EN / PT / ES - local-first",font=font(22,False),fill=(148,163,184))
    return img
def main():
    os.makedirs(os.path.join(ROOT,"assets"),exist_ok=True)
    frame(1.0).save(os.path.join(ROOT,"assets","print.png"))
    frames=[frame(p/10) for p in range(2,11)]+[frame(1.0)]*4
    frames[0].save(os.path.join(ROOT,"assets","demo.gif"),save_all=True,append_images=frames[1:],duration=140,loop=0)
    print("assets written")
if __name__=="__main__": main()
