"""Structural regression checks before the official WFF validator runs."""
from pathlib import Path
import math
import xml.etree.ElementTree as ET
from PIL import Image
from generate_themes import THEMES,W,H

for name,cfg in THEMES.items():
    res=Path("app/src")/name/"res"
    root=ET.parse(res/"raw/watchface.xml").getroot()
    assert root.tag=="WatchFace"
    scene=root.find("Scene")
    assert len(scene.findall("ComplicationSlot"))==4
    for slot in scene.findall("ComplicationSlot"):
        x,y=int(slot.get("x")),int(slot.get("y"))
        assert all(math.hypot(xx-216,yy-216)<=216 for xx in (x,x+W) for yy in (y,y+H)),(name,x,y)
        assert set(slot.get("supportedTypes").split())=={c.get("type") for c in slot.findall("Complication")}
    for compare in root.iter("Compare"): assert len(compare)==1
    assert any("StressComplicationProviderService" in p.get("primaryProvider","") for p in scene.iter("DefaultProviderPolicy"))
    assert root.find(".//DigitalClock") is not None
    for filename in ("theme_background.jpg","theme_glow.png","theme_shade.png","preview.png"):
        with Image.open(res/"drawable-nodpi"/filename) as image: image.verify()
    assert Image.open(res/"drawable-nodpi/preview.png").size==(432,432)
    print("OK",name)
