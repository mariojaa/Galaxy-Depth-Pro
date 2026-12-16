"""Generate independent WFF layouts from the maintained Depth face."""
from pathlib import Path
import xml.etree.ElementTree as E
import copy, math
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
    part(t,"Font",family="sans-serif-thin",size=size,color="#FFFFFF")
def ring(parent,r,stroke,thickness):
    d=part(parent,"PartDraw",x=0,y=0,width=432,height=432)
    part(d,"Variant",mode="AMBIENT",target="alpha",value=0)
    a=part(d,"Ellipse",x=216-r,y=216-r,width=2*r,height=2*r)
    part(a,"Stroke",color=stroke,thickness=thickness)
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
        if c.get("id") in ("bezel","icons","digital") or (name!="elegant" and c.get("id") in ("analog","seconds")):
            configs.remove(c)
    if name=="classic":
        ring(scene,210,"#26313B",8);ticks(scene,60,"[CONFIGURATION.theme.0]")
        text(scene,106,131,220,25,14,"CLASSIC")
        clock(scene,86,164,260,82,60)
        scene.append(date)
        for i,x,y in [("1",156,57),("2",278,272),("3",156,330),("4",34,272)]:scene.append(move(slots[i],x,y))
    elif name=="minimal":
        ring(scene,210,"[CONFIGURATION.theme.0]",3)
        text(scene,106,83,220,32,18,"MINIMAL EDGE")
        clock(scene,36,125,360,122,84)
        scene.append(date)
        for i,x,y in [("1",40,292),("2",272,292),("3",156,344),("4",156,42)]:scene.append(move(slots[i],x,y))
    elif name=="fitness":
        ring(scene,210,"#1B3034",10);ring(scene,195,"#365C62",4)
        text(scene,106,56,220,28,17,"FITNESS RING")
        clock(scene,96,164,240,78,54)
        scene.append(date)
        for i,x,y in [("1",156,89),("2",279,174),("3",156,303),("4",33,174)]:scene.append(move(slots[i],x,y))
    else:
        ring(scene,210,"#AE8753",8);ticks(scene,60,"[CONFIGURATION.theme.0]")
        for v,x,y in [("12",176,26),("3",359,191),("6",176,365),("9",0,191)]:
            text(scene,x,y,80,46,29,v,"[CONFIGURATION.theme.0]")
        text(scene,106,108,220,26,16,"ELEGANT")
        for i,x,y in [("1",156,65),("2",275,165),("3",156,286),("4",37,165)]:scene.append(move(slots[i],x,y))
        scene.append(date);scene.append(analog);scene.append(seconds)
    out=Path("app/src")/name/"res/raw/watchface.xml"
    out.parent.mkdir(parents=True,exist_ok=True)
    E.indent(root)
    E.ElementTree(root).write(out,encoding="utf-8",xml_declaration=True)
    print("Generated",out)
