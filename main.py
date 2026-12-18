"""Write the entry picture to /output/entry.png (1024x768) and print entry.txt."""
import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

def font(sz,bold=True):
    paths=["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
    for p in paths:
        if os.path.exists(p): return ImageFont.truetype(p,sz)
    return ImageFont.load_default()

def cat_image(path):
    W,H=1200,900
    img=Image.new("RGB",(W,H),(250,240,220)); d=ImageDraw.Draw(img)
    # terminal bg
    d.rounded_rectangle([760,60,1140,260],20,fill=(30,35,45))
    d.text((790,90),"delete prod?",font=font(34),fill=(120,255,170))
    d.text((790,150),"> paw_print_detected",font=font(24,False),fill=(200,210,220))
    d.text((790,195),"asdf;;;; qwertyuiop",font=font(26),fill=(255,210,90))
    d.text((790,228),"zzzzzz 1111111111",font=font(24,False),fill=(200,210,220))
    # keyboard
    d.rounded_rectangle([120,520,1080,820],30,fill=(25,25,30))
    for r in range(3):
        for c in range(12):
            x=155+c*74; y=555+r*62
            d.rounded_rectangle([x,y,x+58,y+44],8,fill=(55,58,68))
    d.rounded_rectangle([330,745,870,795],10,fill=(90,95,110)) # spacebar
    # cat body sprawled
    d.ellipse([300,330,900,650],fill=(242,145,55),outline=(60,35,20),width=6)
    for x in range(380,860,80):
        d.line([x,360,x-20,470],fill=(200,100,30),width=14)
    # head
    d.ellipse([430,150,770,470],fill=(248,160,70),outline=(60,35,20),width=6)
    d.polygon([(460,200),(500,70),(580,165)],fill=(248,160,70),outline=(60,35,20))
    d.polygon([(740,200),(700,70),(620,165)],fill=(248,160,70),outline=(60,35,20))
    d.polygon([(485,180),(505,110),(550,160)],fill=(255,190,190))
    d.polygon([(715,180),(695,110),(650,160)],fill=(255,190,190))
    # eyes huge innocent
    for cx in (530,670):
        d.ellipse([cx-55,240,cx+55,350],fill=(255,255,255),outline=(60,35,20),width=5)
        d.ellipse([cx-22,275,cx+22,335],fill=(20,20,20))
        d.ellipse([cx-8,282,cx+8,298],fill=(255,255,255))
    d.polygon([(585,365),(615,365),(600,385)],fill=(220,90,110))
    d.arc([545,370,600,420],0,180,fill=(60,35,20),width=5)
    d.arc([600,370,655,420],0,180,fill=(60,35,20),width=5)
    for s in (-1,1):
        for i in range(3):
            y=350+i*22; d.line([600+s*90,y,600+s*230,y-15+i*15],fill=(90,70,50),width=4)
    # paw on spacebar
    d.ellipse([520,690,680,800],fill=(248,160,70),outline=(60,35,20),width=6)
    for x in (555,600,645): d.line([x,730,x,775],fill=(60,35,20),width=5)
    # raised paw stop
    d.ellipse([820,300,960,470],fill=(248,160,70),outline=(60,35,20),width=6)
    for x in (855,890,925): d.line([x,330,x,390],fill=(60,35,20),width=5)
    d.ellipse([865,405,915,450],fill=(255,190,190))
    # speech bubble
    d.rounded_rectangle([40,40,560,170],28,fill=(255,255,255),outline=(30,30,30),width=5)
    d.polygon([(430,170),(500,170),(470,230)],fill=(255,255,255),outline=(30,30,30))
    d.text((65,60),"I HAVE NEVER SEEN",font=font(36),fill=(20,20,20))
    d.text((65,105),"THIS KEYBOARD BEFORE.",font=font(36),fill=(20,20,20))
    img = img.resize((1024, 768), Image.LANCZOS)
    path.parent.mkdir(parents=True, exist_ok=True)
    img.save(path, optimize=True)


if __name__=="__main__":
    out = Path("/output/entry.png")
    try:
        cat_image(out)
    except OSError:
        cat_image(Path("entry.png"))
    print(Path("entry.txt").read_text())
