"""Generate independent WFF layouts from the maintained Depth face."""
from pathlib import Path
import xml.etree.ElementTree as E
import copy, math
from PIL import Image, ImageDraw
base=Path("app/src/main/res/raw/watchface.xml")
def part(parent,tag,**attrs):
    return E.SubElement(parent,tag,{k:str(v) for k,v in attrs.items()})
def text(parent,x,y,w,h,size,value,color="#FFFFFF"):
    p=part(parent,"PartText",x=x,y=y,width=w,height=h)
    f=part(part(p,"Text",align="CENTER"),"Font",family="SYNC_TO_DEVICE",size=size,color=color)
    f.text=value
def clock(parent,x,y,w,h,size):
    c=part(parent,"DigitalClock",x=x,y=y,width=w,height=h)
    t=part(c,"TimeText",x=0,y=0,width=w,height=h,format="hh:mm",hourFormat="SYNC_TO_DEVICE",align="CENTER")
    part(t,"Font",family="SYNC_TO_DEVICE",size=size,color="#FFFFFF")
def ring(parent,r,stroke,thickness):
    d=part(parent,"PartDraw",x=0,y=0,width=432,height=432)
    part(d,"Variant",mode="AMBIENT",target="alpha",value=0)
    a=part(d,"Ellipse",x=216-r,y=216-r,width=2*r,height=2*r)
    part(a,"Stroke",color=stroke,thickness=thickness)
def disc(parent,r,color):
    d=part(parent,"PartDraw",x=0,y=0,width=432,height=432)
    part(d,"Variant",mode="AMBIENT",target="alpha",value=0)
    part(part(d,"Ellipse",x=216-r,y=216-r,width=2*r,height=2*r),"Fill",color=color)
def ticks(parent,count,color):
    d=part(parent,"PartDraw",x=0,y=0,width=432,height=432)
    for i in range(count):
        a=2*math.pi*i/count
        r=185 if i%(count//12)==0 else 201
        l=part(d,"Line",startX=round(216+r*math.sin(a)),startY=round(216-r*math.cos(a)),endX=round(216+211*math.sin(a)),endY=round(216-211*math.cos(a)))
        part(l,"Stroke",color=color,thickness=3 if r==185 else 1)
def move(slot,x,y):
    slot.set("x",str(x));slot.set("y",str(y))
    return slot
def optional(parent, key, children):
    c=part(parent,"Condition")
    e=part(part(c,"Expressions"),"Expression",name="show")
    e.text='[CONFIGURATION.'+key+'] == "TRUE"'
    b=part(c,"Compare",expression="show")
    for child in children:b.append(child)

def toggle(configs,key,label,default="TRUE"):
    if not any(c.get("id")==key for c in configs):part(configs,"BooleanConfiguration",id=key,displayName=label,defaultValue=default)

for name in ("classic","minimal","fitness","elegant"):
    root=E.parse(base).getroot()
    scene=root.find("Scene")
    slots={s.get("slotId"):copy.deepcopy(s) for s in scene.findall("ComplicationSlot")}
    date=next(copy.deepcopy(c) for c in scene.findall("Condition") if any("[CONFIGURATION.date]" in (e.text or "") for e in c.iter("Expression")))
    analog=next(copy.deepcopy(c) for c in scene.findall("Condition") if any("[CONFIGURATION.analog]" in (e.text or "") for e in c.iter("Expression")))
    seconds=next(copy.deepcopy(c) for c in scene.findall("Condition") if any("[CONFIGURATION.seconds]" in (e.text or "") for e in c.iter("Expression")))
    for child in list(scene):scene.remove(child)
    configs=root.find("UserConfigurations")
    for c in list(configs):
        if c.get("id") in ("bezel","icons","digital","brand") or (name in ("classic","minimal","fitness") and c.get("id")=="date") or (name not in ("classic","elegant") and c.get("id") in ("analog","seconds")):
            configs.remove(c)
    if name=="classic":
        # Reference: broad recessed graphite dial, no minute ticks or digital clock.
        # Independent high resolution background, scaled to the WFF canvas.
        size=1024
        im=Image.new("RGBA",(size,size),(0,0,0,0)); d=ImageDraw.Draw(im)
        for rad in range(size//2,0,-1):
            q=rad/(size/2)
            v=round(12+40*math.sin(math.pi*(1-q)/0.76)) if q>0.62 else round(17+12*q/0.62)
            v=max(8,min(55,v)); d.ellipse((size//2-rad,size//2-rad,size//2+rad-1,size//2+rad-1),fill=(v,v,v+2,255))
        assets=Path("app/src/classic/res/drawable-nodpi");assets.mkdir(parents=True,exist_ok=True);im.save(assets/"classic_relief.png")
        bg=part(scene,"PartImage",x=0,y=0,width=432,height=432);part(bg,"Variant",mode="AMBIENT",target="alpha",value=0);part(bg,"Image",resource="classic_relief")
        for r in []:
            v=round(11+43*(216-r)/82)
            disc(scene,r,"#%02x%02x%02x"%(v,v,v))
        for r in []:
            v=round(24+9*(136-r)/17)
            disc(scene,r,"#%02x%02x%02x"%(v,v,v))
        toggle(configs,"digital","digital_label","FALSE")
        tmp=E.Element("tmp");clock(tmp,106,82,220,58,44)
        optional(scene,"digital",list(tmp))
        scene.append(move(slots["3"],91,215))
        scene.append(move(slots["1"],156,286))
        p=part(scene,"PartText",x=252,y=206,width=92,height=24)
        f=part(part(p,"Text",align="CENTER"),"Font",family="SYNC_TO_DEVICE",size=16,color="#F47B50")
        t=part(f,"Template");t.text="%s";part(t,"Parameter",expression="[DAY_OF_WEEK_S]")
        p=part(scene,"PartText",x=252,y=230,width=92,height=32)
        f=part(part(p,"Text",align="CENTER"),"Font",family="SYNC_TO_DEVICE",size=27,color="#FFFFFF")
        t=part(f,"Template");t.text="%s";part(t,"Parameter",expression="[DAY]")
        for h in analog.iter("HourHand"):
            h.attrib.update(resource="classic_hour",x="204",y="18",width="24",height="198",pivotX="0.5",pivotY="1",tintColor="[CONFIGURATION.theme.0]")
        for h in analog.iter("MinuteHand"):
            h.attrib.update(resource="classic_minute",x="205",y="31",width="22",height="185",pivotX="0.5",pivotY="1",tintColor="[CONFIGURATION.theme.0]")
        for h in seconds.iter("SecondHand"):
            h.attrib.update(resource="second_hand",x="214",y="24",width="4",height="192",pivotX="0.5",pivotY="1",tintColor="#F47B50")
        scene.append(analog);scene.append(seconds)
    elif name=="minimal":
        text(scene,86,60,260,32,20,"MINIMAL EDGE","[CONFIGURATION.theme.0]")
        # Stacked digital hours and minutes, no analog bezel.
        for y,fmt in [(99,"hh"),(203,"mm")]:
            c=part(scene,"DigitalClock",x=56,y=y,width=320,height=110)
            t=part(c,"TimeText",x=0,y=0,width=320,height=110,format=fmt,hourFormat="SYNC_TO_DEVICE",align="CENTER")
            part(t,"Font",family="SYNC_TO_DEVICE",size=100,color="#FFFFFF" if fmt=="hh" else "[CONFIGURATION.theme.0]")
        scene.append(move(slots["4"],156,330))
    elif name=="fitness":
        ring(scene,209,"#163B35",12);ring(scene,190,"#253849",8)
        text(scene,106,54,220,26,16,"FITNESS RING","#61E6AD")
        clock(scene,96,87,240,72,56)
        for i,x,y in [("1",156,160),("2",257,236),("3",156,302),("4",55,236)]:scene.append(move(slots[i],x,y))
    else:
        ring(scene,210,"#AE8753",8);ticks(scene,60,"[CONFIGURATION.theme.0]")
        for v,x,y in [("12",176,26),("3",359,191),("6",176,365),("9",0,191)]:
            text(scene,x,y,80,46,29,v,"[CONFIGURATION.theme.0]")
        text(scene,106,108,220,26,16,"ELEGANT")
        for i,x,y in [("1",156,65),("2",275,165),("3",156,286),("4",37,165)]:scene.append(move(slots[i],x,y))
        scene.append(date);scene.append(analog);scene.append(seconds)
    brand=part(configs,"ListConfiguration",id="brand",displayName="brand_label",defaultValue="none")
    for key,label in [("none","brand_none"),("delphi","brand_delphi"),("galaxy","brand_galaxy"),("mario","brand_mario")]:
        part(brand,"ListOption",id=key,displayName=label)
    for key,value in [("delphi","DELPHI"),("galaxy","GALAXY"),("mario","MARIO")]:
        c=part(scene,"Condition");e=part(part(c,"Expressions"),"Expression",name="show");e.text='[CONFIGURATION.brand] == "'+key+'"'
        text(part(c,"Compare",expression="show"),106,42 if name=="classic" else 18,220,24,14,value)
    out=Path("app/src")/name/"res/raw/watchface.xml"
    out.parent.mkdir(parents=True,exist_ok=True)
    E.indent(root)
    E.ElementTree(root).write(out,encoding="utf-8",xml_declaration=True)
    print("Generated",out)
