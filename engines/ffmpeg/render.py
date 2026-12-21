import argparse
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

def hexrgb(value):
    value = value.lstrip("#")
    return tuple(int(value[i:i+2], 16) for i in (0, 2, 4))

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--job")
    p.add_argument("--output", required=True)
    p.add_argument("--width", type=int, default=1080)
    p.add_argument("--height", type=int, default=1920)
    p.add_argument("--fps", type=int, default=30)
    p.add_argument("--duration", type=float, default=5)
    p.add_argument("--background", default="#10131f")
    p.add_argument("--accent", default="#d8bd83")
    p.add_argument("--headline", default="MAKE IT MOVE")
    p.add_argument("--subtitle", default="")
    a = p.parse_args()

    w, h = a.width, a.height
    im = Image.new("RGB", (w, h), hexrgb(a.background))
    px = im.load()
    base = hexrgb(a.background)
    for y in range(h):
        t = y / max(1, h - 1)
        shade = int(18 * t)
        for x in range(w):
            px[x, y] = tuple(max(0, c - shade) for c in base)

    draw = ImageDraw.Draw(im)
    font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    regular_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    headline_size = max(30, int(w * 0.085))
    title_font = ImageFont.truetype(font_path, headline_size)
    sub_font = ImageFont.truetype(regular_path, max(20, int(w * 0.027)))
    accent = hexrgb(a.accent)

    margin = int(w * 0.09)
    draw.rounded_rectangle((margin, margin, w-margin, h-margin), radius=max(12, int(w*.025)),
                           outline=accent, width=max(2, int(w*.003)))
    draw.line((margin, int(h*.34), w-margin, int(h*.34)), fill=accent, width=max(2, int(w*.002)))
    headline = a.headline.upper()
    max_width = w - 2 * margin - 30
    # Fit title to the available width.
    while title_font.getlength(headline) > max_width and headline_size > 18:
        headline_size -= 2
        title_font = ImageFont.truetype(font_path, headline_size)
    bbox = draw.textbbox((0, 0), headline, font=title_font)
    tw = bbox[2] - bbox[0]
    draw.text(((w-tw)/2, h*.43), headline, font=title_font, fill=(245, 242, 235))
    subtitle = a.subtitle
    if subtitle:
        bbox = draw.textbbox((0, 0), subtitle, font=sub_font)
        sw = bbox[2] - bbox[0]
        draw.text(((w-sw)/2, h*.53), subtitle, font=sub_font, fill=accent)
    label = "CHATGPT VIDEO STUDIO  /  CLOUD RENDER"
    label_font = ImageFont.truetype(regular_path, max(14, int(w*.018)))
    draw.text((margin+20, h-margin-int(w*.055)), label, font=label_font, fill=accent)

    output = Path(a.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    still = output.with_suffix(".png")
    im.save(still)
    cmd = ["ffmpeg", "-y", "-loop", "1", "-i", str(still), "-t", str(a.duration),
           "-r", str(a.fps), "-vf", f"scale={w}:{h},format=yuv420p",
           "-c:v", "libx264", "-preset", "medium", "-crf", "20",
           "-movflags", "+faststart", str(output)]
    subprocess.run(cmd, check=True)
    still.unlink(missing_ok=True)

if __name__ == "__main__":
    main()
