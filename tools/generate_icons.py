"""Generate high-resolution shaded icon assets at build time."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageOps
import math
OUT=Path("app/src/main/res/drawable-nodpi")
OUT.mkdir(parents=True,exist_ok=True)
S=384
def render(kind):
    im=Image.new("RGBA",(S,S)); d=ImageDraw.Draw(im)
    def shape(box, top, bottom, radius=0, ellipse=False):
        mask=Image.new("L",(S,S)); m=ImageDraw.Draw(mask)
        if ellipse:m.ellipse(box,fill=255)
        else:m.rounded_rectangle(box,radius,fill=255)
        layer=Image.new("RGBA",(S,S)); ld=ImageDraw.Draw(layer)
        for y in range(box[1],box[3]+1):
            t=(y-box[1])/max(1,box[3]-box[1])
            c=tuple(round(a+(b-a)*t) for a,b in zip(top,bottom))
            ld.line((box[0],y,box[2],y),fill=c+(255,))
        im.paste(layer,(0,0),mask)
    if kind=="heart":
        mask=Image.new("L",(S,S)); m=ImageDraw.Draw(mask)
        m.ellipse((32,40,212,222),fill=255); m.ellipse((172,40,352,222),fill=255)
        m.polygon([(40,145),(344,145),(192,345)],fill=255)
        layer=Image.new("RGBA",(S,S)); ld=ImageDraw.Draw(layer)
        for y in range(S):
            t=y/(S-1); ld.line((0,y,S,y),fill=(int(255-100*t),int(100-85*t),int(120-85*t),255))
        im.paste(layer,(0,0),mask)
        d.line([(85,174),(142,174),(161,135),(189,228),(215,161),(233,174),(299,174)],fill=(255,232,234),width=12,joint="curve")
    elif kind=="battery":
        shape((35,100,325,285),(235,240,248),(60,69,79),35)
        shape((325,151,355,234),(200,210,220),(70,80,90),10)
        shape((48,113,312,272),(20,28,35),(7,12,17),24)
        # Neutral lightning emblem, not a fabricated charge level.
        d.polygon([(200,122),(145,205),(187,205),(170,263),(240,178),(198,178)],fill=(105,245,141))
    elif kind=="sun":
        for n in range(12):
            a=n*math.pi/6; x=192+145*math.cos(a);y=192+145*math.sin(a)
            shape((int(x-15),int(y-15),int(x+15),int(y+15)),(255,239,154),(222,116,14),ellipse=True)
        shape((78,78,306,306),(255,245,153),(232,112,12),ellipse=True)
        shape((108,91,245,154),(255,251,211),(255,201,78),ellipse=True)
    elif kind=="calendar":
        shape((48,61,336,333),(252,254,255),(157,175,194),32)
        shape((48,61,336,142),(105,186,255),(25,81,170),24)
        for x in (110,246):shape((x,38,x+25,100),(235,239,245),(72,83,95),12)
        for y in (171,230,289):
            for x in (95,160,225):shape((x,y,x+32,y+27),(91,117,148),(36,59,91),5)
    else:
        # Two modeled shoe soles, with tread and highlights.
        for x,y in ((64,26),(205,126)):
            shape((x,y,x+106,y+222),(182,255,210),(23,114,75),48)
            shape((x+12,y+15,x+94,y+207),(67,189,128),(15,75,55),36)
            for k in range(5):
                shape((x+23,y+30+k*31,x+83,y+44+k*31),(181,246,207),(51,142,98),6)
    return im
for kind in ("steps","sun","calendar","battery","heart"):
    im=render(kind)
    im.save(OUT/f"depth_{kind}.png",optimize=True)
    gray=ImageOps.grayscale(im.convert("RGB")).convert("RGBA")
    gray.putalpha(im.getchannel("A"))
    gray.save(OUT/f"depth_{kind}_mono.png",optimize=True)

# High-resolution rounded analog hands for the recessed Classic dial.
for name,w,h in (("classic_hour",96,792),("classic_minute",88,740)):
    im=Image.new("RGBA",(w,h)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((2,2,w-3, (150 if name=="classic_hour" else h-3)),radius=w//2-2,fill=(255,255,255,255))
    im.save(OUT/(name+".png"),optimize=True)
