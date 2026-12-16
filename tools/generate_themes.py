"""Build four independent cinematic watch faces. Runtime values are never baked into art."""
from pathlib import Path
import xml.etree.ElementTree as E
import copy, math
from PIL import Image, ImageDraw, ImageFont

SRC = Path("app/src")
BASE = SRC / "main/res/raw/watchface.xml"
ART = Path("assets/themes")
THEMES = {
    "imf": dict(color="c11", accent="#FF4444", time=(72,240,288,67,52), date=(106,300,220,26), brand=(116,214,200,22), slots=[(38,164),(308,164),(238,338),(106,338)], glow=(330,290,48), analog=True),
    "vendetta": dict(color="c11", accent="#FF5538", time=(66,237,300,75,61), date=(106,309,220,24), brand=(116,30,200,22), slots=[(43,188),(301,188),(238,337),(106,337)], glow=(252,118,116), analog=False),
    "horizon": dict(color="c2", accent="#F2CB86", time=(60,132,312,86,68), date=(106,211,220,25), brand=(116,66,200,22), slots=[(43,275),(301,275),(238,339),(106,339)], glow=(216,248,120), analog=False),
    "avengers": dict(color="c8", accent="#63E8FF", time=(66,239,300,68,58), date=(106,305,220,23), brand=(116,28,200,22), slots=[(36,172),(308,172),(238,335),(106,335)], glow=(216,182,66), analog=False),
}
W,H=86,48
def add(parent, tag, **attributes):
    return E.SubElement(parent, tag, {k:str(v) for k,v in attributes.items()})
def label(parent,x,y,w,h,size,value=None,color="#FFFFFF",expr=None,fmt="%s"):
    p=add(parent,"PartText",x=x,y=y,width=w,height=h)
    f=add(add(p,"Text",align="CENTER"),"Font",family="SYNC_TO_DEVICE",size=size,color=color)
    if expr:
        t=add(f,"Template");t.text=fmt
        for x in expr: add(t,"Parameter",expression=x)
    else: f.text=value
    return p
def photo(parent,resource,x=0,y=0,w=432,h=432,ambient=True,animate=False):
    p=add(parent,"PartImage",x=x,y=y,width=w,height=h)
    if ambient: add(p,"Variant",mode="AMBIENT",target="alpha",value=0)
    if animate:
        tr=add(p,"Transform",target="alpha",value="[SECOND] % 2 == 0 ? 210 : 55")
        add(tr,"Animation",duration="0.9",interpolation="EASE_IN_OUT")
    add(p,"Image",resource=resource)
    return p
def if_config(parent,key,val):
    c=add(parent,"Condition")
    e=add(add(c,"Expressions"),"Expression",name="show")
    e.text=f'[CONFIGURATION.{key}] == "{val}"'
    return add(c,"Compare",expression="show")
def digital(parent,name,x,y,w,h,size):
    cl=add(parent,"DigitalClock",x=x,y=y,width=w,height=h)
    family={"horizon":"serif","imf":"monospace"}.get(name,"sans-serif")
    color="[CONFIGURATION.theme.0]" if name in ("horizon","imf") else "#FFFFFF"
    t=add(cl,"TimeText",x=0,y=0,width=w,height=h,format="hh:mm",hourFormat="SYNC_TO_DEVICE",align="CENTER")
    add(t,"Font",family=family,size=size,color=color,weight="BOLD" if name!="horizon" else "NORMAL",slant="ITALIC" if name=="avengers" else "NORMAL")
def shape(parent,tag,geom,paint,**attrs):
    p=add(parent,tag,**geom);add(p,paint,**attrs);return p
def compact_slot(scene,original,x,y,stress=False):
    s=add(scene,"ComplicationSlot",slotId=original.get("slotId"),displayName=original.get("displayName"),isCustomizable="TRUE",x=x,y=y,width=W,height=H,supportedTypes=original.get("supportedTypes"))
    add(s,"BoundingBox",x=0,y=0,width=W,height=H)
    s.append(copy.deepcopy(original.find("DefaultProviderPolicy")))
    for typ in original.get("supportedTypes").split():
        c=add(s,"Complication",type=typ)
        if typ=="SHORT_TEXT":
            photo(c,"[COMPLICATION.MONOCHROMATIC_IMAGE]",33,0,20,20,ambient=True)
            label(c,0,20,W,27,16,expr=["[COMPLICATION.TEXT]"])
        elif typ=="LONG_TEXT":
            label(c,0,0,W,H,12,expr=["[COMPLICATION.TEXT]"])
        elif typ in ("SMALL_IMAGE","MONOCHROMATIC_IMAGE"):
            photo(c,"[COMPLICATION."+typ+"]",22,2,42,42,ambient=True)
        elif typ=="RANGED_VALUE":
            norm="clamp(([COMPLICATION.RANGED_VALUE_VALUE]-[COMPLICATION.RANGED_VALUE_MIN])/max(0.001,[COMPLICATION.RANGED_VALUE_MAX]-[COMPLICATION.RANGED_VALUE_MIN]),0,1)"
            if stress:
                # Normalized, genuine provider reading. No marker is invented for text/image providers.
                label(c,0,0,W,25,17,expr=["100*"+norm],fmt="%.0f%%")
                d=add(c,"PartDraw",x=0,y=27,width=W,height=21)
                for i,col in enumerate(("#459C94","#68A85C","#EBC329","#E78142")):
                    shape(d,"Line",dict(startX=5+19*i,startY=9,endX=20+19*i,endY=9),"Stroke",color=col,thickness=5,cap="ROUND")
                mark=add(d,"Ellipse",x=3,y=4,width=10,height=10)
                add(mark,"Transform",target="x",value="3+70*"+norm)
                add(mark,"Fill",color="#FFFFFF")
            else:
                photo(c,"[COMPLICATION.MONOCHROMATIC_IMAGE]",33,0,20,20)
                label(c,0,20,W,28,16,expr=["[COMPLICATION.RANGED_VALUE_VALUE]"],fmt="%.0f")
        elif typ=="GOAL_PROGRESS":
            photo(c,"[COMPLICATION.MONOCHROMATIC_IMAGE]",33,0,20,20)
            label(c,0,20,W,28,16,expr=["[COMPLICATION.GOAL_PROGRESS_VALUE]"],fmt="%.0f")
        elif typ=="WEIGHTED_ELEMENTS":
            d=add(c,"PartDraw",x=30,y=0,width=26,height=26)
            a=add(d,"Arc",centerX=13,centerY=13,width=20,height=20,startAngle=0,endAngle=360)
            add(a,"WeightedStroke",colors="[COMPLICATION.WEIGHTED_ELEMENTS_COLORS]",weights="[COMPLICATION.WEIGHTED_ELEMENTS_WEIGHTS]",thickness=3)
            label(c,0,26,W,22,14,expr=["[COMPLICATION.TEXT]"])
    return s
def font(size):
    try:return ImageFont.truetype("DejaVuSans-Bold.ttf",size)
    except OSError:return ImageFont.load_default()
def make_assets(name,cfg,out):
    # Artwork is stored separately so it never contains frozen clock or sensor data.
    source=ART/(name+".jpg")
    im=Image.open(source).convert("RGB")
    im=im.resize((864,864),Image.Resampling.LANCZOS)
    im.save(out/"theme_background.jpg",quality=92)
    # New decorative halo, composited by WFF at runtime, not a modified source image.
    n=256; glow=Image.new("RGBA",(n,n)); color=tuple(bytes.fromhex(cfg["accent"][1:]))
    pixels=[]
    for y in range(n):
        for x in range(n):
            r=math.hypot((x-n/2)/(n/2),(y-n/2)/(n/2))
            a=round(245*math.exp(-3*r*r)*max(0,1-r))
            pixels.append((*color,a))
    glow.putdata(pixels); glow.save(out/"theme_glow.png")
    # Transparent moving foreground, distinct from the static artwork.
    fx=Image.new("RGBA",(432,432)); d=ImageDraw.Draw(fx)
    if name=="avengers":
        for i in range(12):
            angle=i*30
            d.arc((159,125,273,239),angle,angle+15,fill=(70,225,255,245),width=5)
            d.arc((170,136,262,228),angle+10,angle+22,fill=(200,250,255,220),width=3)
    elif name=="imf":
        for i in range(16):
            a=i*math.pi/8
            d.line((216+9*math.cos(a),216+9*math.sin(a),216+25*math.cos(a),216+25*math.sin(a)),fill=(255,130+i*7,35,240),width=2)
        d.ellipse((210,210,222,222),fill=(255,255,200,255))
    elif name=="vendetta":
        for i in range(32):
            a=i*2.39996;r=8+i*1.2
            x=216+r*math.cos(a);y=216+r*math.sin(a)
            d.line((x,y,x+8*math.cos(a),y+8*math.sin(a)),fill=(255,90+i*4,25,245),width=2)
    else:
        for i in range(8):
            a=i*math.pi/4
            d.line((216+5*math.cos(a),216+5*math.sin(a),216+35*math.cos(a),216+35*math.sin(a)),fill=(255,220,130,200),width=2)
        d.ellipse((210,210,222,222),fill=(255,250,210,255))
    fx.save(out/"theme_motion.png")
    # Translucent black feathered shading beneath dynamic fields; no static digits.
    shade=Image.new("RGBA",(432,432)); mask=Image.new("L",shade.size); d=ImageDraw.Draw(mask)
    from PIL import ImageFilter
    x,y,w,h,_=cfg["time"];d.rounded_rectangle((x+10,y+4,x+w-10,y+h-3),radius=20,fill=142)
    for x,y in cfg["slots"]:d.rounded_rectangle((x,y,x+W,y+H),radius=12,fill=165)
    mask=mask.filter(ImageFilter.GaussianBlur(7));shade.putalpha(mask);shade.save(out/"theme_shade.png")
    # Individual carousel preview. Illustrative values only.
    p=im.resize((432,432),Image.Resampling.LANCZOS).convert("RGBA")
    p.alpha_composite(shade);d=ImageDraw.Draw(p)
    def txt(x,y,s,size,col="white"): d.text((x,y),s,font=font(size),fill=col,anchor="mm",stroke_width=1,stroke_fill="#141414")
    x,y,w,h,sz=cfg["time"]
    fpath={"horizon":"DejaVuSerif.ttf","imf":"DejaVuSansMono-Bold.ttf","avengers":"DejaVuSans-BoldOblique.ttf"}.get(name,"DejaVuSans-Bold.ttf")
    try:timefont=ImageFont.truetype(fpath,sz)
    except OSError:timefont=font(sz)
    d.text((x+w/2,y+h/2),"10:08",font=timefont,fill=cfg["accent"] if name in ("horizon","imf") else "white",anchor="mm",stroke_width=1,stroke_fill="#141414")
    x,y,w,h=cfg["date"];txt(x+w/2,y+h/2,"SEX 16/12",16,cfg["accent"])
    for (x,y),(symbol,value) in zip(cfg["slots"],[("◆","8.420"),("◉","—"),("♥","72"),("▰","83%")]):
        txt(x+W/2,y+10,symbol,18,cfg["accent"]);txt(x+W/2,y+34,value,16)
    if cfg["analog"]:
        for ex,ey,th in [(145,125,5),(275,105,4)]:d.line((216,165,ex,ey),fill="white",width=th)
        d.ellipse((210,159,222,171),fill=cfg["accent"])
    p.save(out/"preview.png")

def generate(name,cfg):
    root=E.parse(BASE).getroot()
    scene=root.find("Scene")
    slots=[copy.deepcopy(x) for x in scene.findall("ComplicationSlot")]
    analog=next(copy.deepcopy(c) for c in scene.findall("Condition") if any("[CONFIGURATION.analog]" in (e.text or "") for e in c.iter("Expression")))
    seconds=next(copy.deepcopy(c) for c in scene.findall("Condition") if any("[CONFIGURATION.seconds]" in (e.text or "") for e in c.iter("Expression")))
    for child in list(scene):scene.remove(child)
    configs=root.find("UserConfigurations")
    for c in list(configs):
        if c.get("id") in ("icons",) or (not cfg["analog"] and c.get("id") in ("analog","seconds")):configs.remove(c)
    configs.find("ColorConfiguration").set("defaultValue",cfg["color"])
    add(configs,"BooleanConfiguration",id="artwork",displayName="theme_artwork",defaultValue="TRUE")
    add(configs,"BooleanConfiguration",id="effects",displayName="theme_effects",defaultValue="TRUE")
    art=add(if_config(scene,"artwork","TRUE"),"Group",name="Artwork",x=0,y=0,width=432,height=432)
    add(art,"Variant",mode="AMBIENT",target="alpha",value=0)
    photo(art,"theme_background")
    gx,gy,gr=cfg["glow"]
    fx=add(if_config(art,"effects","TRUE"),"Group",name="Lighting",x=0,y=0,width=432,height=432)
    photo(fx,"theme_glow",gx-gr,gy-gr,2*gr,2*gr,animate=True)
    # Use second-driven transforms with conspicuous displacement, not just a faint halo.
    motion=photo(fx,"theme_motion")
    if name=="avengers":
        # Rotate about the reactor center (216,182), not the watch center.
        motion.set("pivotX","0.5"); motion.set("pivotY",str(182/432))
        tr=E.Element("Transform",target="angle",value="[SECOND]*6")
        motion.insert(1,tr)
        add(tr,"Animation",duration="0.9",interpolation="LINEAR")
    else:
        expressions={
            "imf":("114-([SECOND] % 10)*8","74"),
            "vendetta":("([SECOND] % 12)*9-35","-65+abs(([SECOND] % 12)-6)*13"),
            "horizon":("([SECOND] % 12)*8-44","32")
        }
        for target,value in zip(("x","y"),expressions[name]):
            tr=E.Element("Transform",target=target,value=value)
            motion.insert(1,tr)
            add(tr,"Animation",duration="0.9",interpolation="LINEAR")
    if name=="vendetta":
        sparks=add(fx,"PartDraw",x=0,y=0,width=432,height=432)
        add(sparks,"Variant",mode="AMBIENT",target="alpha",value=0)
        for i,(px,py) in enumerate(((236,70),(285,77),(310,55),(264,125),(290,110),(220,45),(321,86),(245,94))):
            e=add(sparks,"Ellipse",x=px,y=py,width=2+i%3,height=2+i%3)
            t=add(e,"Transform",target="y",value=f"{py}+(([SECOND]+{i}) % 2)*12")
            add(t,"Animation",duration="0.8",interpolation="EASE_IN_OUT")
            add(e,"Fill",color="#FFAA54" if i%2 else "#FFF1B4")
    photo(art,"theme_shade")
    digital(if_config(scene,"digital","TRUE"),name,*cfg["time"])
    label(if_config(scene,"date","TRUE"),*cfg["date"],16,color="[CONFIGURATION.theme.0]",expr=["[DAY_OF_WEEK_S]","[DAY]","[MONTH]"],fmt="%s %s/%s")
    for key,value in (("delphi","DELPHI"),("galaxy","GALAXY"),("mario","MARIO")):
        label(if_config(scene,"brand",key),*cfg["brand"],13,value,color="[CONFIGURATION.theme.0]")
    for i,(slot,(x,y)) in enumerate(zip(slots,cfg["slots"])):
        compact_slot(scene,slot,x,y,stress=i==1)
    if cfg["analog"]:
        for node in (analog,seconds):
            for clock in node.iter("AnalogClock"):
                clock.attrib.update(x="96",y="45",width="240",height="240")
            for hand in list(node.iter("HourHand"))+list(node.iter("MinuteHand"))+list(node.iter("SecondHand")):
                for k in ("x","y","width","height"):hand.set(k,str(max(1,round(int(hand.get(k))*240/432))))
            scene.append(node)
    dst=SRC/name/"res"
    drawable=dst/"drawable-nodpi";drawable.mkdir(parents=True,exist_ok=True)
    (dst/"raw").mkdir(exist_ok=True);(dst/"values").mkdir(exist_ok=True)
    (dst/"values"/"theme_strings.xml").write_text('<resources><string name="theme_artwork">Arte temática</string><string name="theme_effects">Efeitos luminosos</string></resources>',encoding="utf-8")
    E.indent(root); E.ElementTree(root).write(dst/"raw/watchface.xml",encoding="utf-8",xml_declaration=True)
    make_assets(name,cfg,drawable)
    print("Generated",name)
if __name__=="__main__":
    for name,cfg in THEMES.items():generate(name,cfg)
