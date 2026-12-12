from pathlib import Path
import math
from PIL import Image, ImageDraw, ImageFilter

width, height = 3840, 2400
image = Image.new("RGB", (width, height))
draw = ImageDraw.Draw(image)
for y in range(height):
    shade = round(18 + 4 * y / height)
    draw.line((0, y, width, y), fill=(shade, shade, shade + 1))

glow = Image.new("RGBA", image.size)
gd = ImageDraw.Draw(glow)
gd.ellipse((width * .5, height * .42, width * 1.2, height * 1.2), fill=(110, 148, 178, 20))
glow = glow.filter(ImageFilter.GaussianBlur(280))
image = Image.alpha_composite(image.convert("RGBA"), glow)
draw = ImageDraw.Draw(image)
for baseline, amplitude, phase, color in [
    (.80, .13, .3, "#1c1c24"),
    (.90, .15, .7, "#252530"),
    (1.01, .19, 1.0, "#1c1c24"),
]:
    curve = []
    for x in range(-20, width + 21, 8):
        t = x / width
        y = height * (baseline + amplitude * math.sin(t * math.pi * 1.05 + phase))
        curve.append((x, y))
    draw.polygon(curve + [(width + 20, height + 20), (-20, height + 20)], fill=color)
path = Path(__file__).resolve().parents[2] / "Pictures/Wallpapers/vague.jpg"
path.parent.mkdir(parents=True, exist_ok=True)
image.convert("RGB").save(path, quality=95, subsampling=0)
print(path)
