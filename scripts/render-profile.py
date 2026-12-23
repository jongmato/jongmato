# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow==13.0.0"]
# ///
"""Regenerate on macOS: uv run scripts/render-profile.py (uses system fonts)."""
import json
from datetime import date, timedelta
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
FONTS = Path("/System/Library/Fonts/Supplemental")
CREAM = "#fff5e5"
INK = "#263b31"
GREEN = "#65794e"

def font(size, face="Arial Bold.ttf"):
    return ImageFont.truetype(str(FONTS / face), size)

def illustration(size):
    # Trim only the surrounding white margins, keeping the original drawing and signature.
    original = Image.open(ASSETS / "profile-illustration.jpg").convert("RGB")
    artwork = original.crop((65, 95, 380, 355))
    return ImageOps.contain(artwork, size, Image.Resampling.LANCZOS)

header = Image.new("RGB", (1120, 340), CREAM)
d = ImageDraw.Draw(header)
d.rounded_rectangle((16,16,1104,324), radius=30, fill="#fffaf2", outline="#eadac5", width=2)
d.text((66,54), "LIFECARELOG / LITTLE SOFTWARE WORKSHOP", font=font(19), fill=GREEN)
d.text((62,93), "jongmato", font=font(90,"Arial Black.ttf"), fill=INK)
d.text((68,211), "Small things, better days.", font=font(36,"Georgia.ttf"), fill=INK)
d.text((69,269), "DESIGN  ·  BUILD  ·  GROW", font=font(17), fill="#66786b")
d.rounded_rectangle((777,42,1075,298),radius=28,fill="#ffffff")
art = illustration((282,236))
header.paste(art,(926-art.width//2,170-art.height//2))
header.save(ASSETS / "profile-card.png", optimize=True)

data=json.loads((ASSETS / "contribution-snapshot.json").read_text())["days"]
first,last=map(date.fromisoformat,(min(data),max(data)))
sunday=first-timedelta(days=(first.weekday()+1)%7)
weeks=((last-sunday).days//7)+1
count=sum(level>0 for level in data.values())
garden=Image.new("RGB",(1120,330),CREAM)
d=ImageDraw.Draw(garden)
d.rounded_rectangle((16,16,1104,314),radius=30,fill="#fffaf2",outline="#eadac5",width=2)
d.text((58,41),"A LITTLE GARDEN OF CODE",font=font(18),fill=GREEN)
d.text((58,74),str(count)+" active days",font=font(39),fill=INK)
d.text((59,127),f"{first:%b %d, %Y} – {last:%b %d, %Y}",font=font(17,"Arial.ttf"), fill="#66786b")
d.rounded_rectangle((959,30,1072,117),radius=16,fill="#ffffff")
art = illustration((93,77))
garden.paste(art,(1015-art.width//2,73-art.height//2))
colors=["#eee5d6","#c8ddaa","#83b779","#438d59","#27563e"]
x0,y0,step=59,177,18
labels=set()
for day,level in data.items():
    day=date.fromisoformat(day)
    offset=(day-sunday).days
    week,row=divmod(offset,7)
    x,y=x0+week*step,y0+row*step
    d.rounded_rectangle((x,y,x+13,y+13),radius=3,fill=colors[level])
    if day.day==1 and day.month not in labels:
        d.text((x,155),day.strftime("%b"),font=font(12,"Arial.ttf"),fill="#66786b")
        labels.add(day.month)
d.text((740,112),"Public GitHub activity",font=font(17,"Arial.ttf"),fill="#66786b")
garden.save(ASSETS / "contribution-garden.png",optimize=True)
