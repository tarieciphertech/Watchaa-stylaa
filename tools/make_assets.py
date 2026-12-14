#!/usr/bin/env python3
"""Generate Watchaa Styla social/share assets from the approved WA0037 photo.

Run from the repository root:
    python3 -m pip install Pillow
    python3 tools/make_assets.py

The source JPG is read only. The script writes PNG/JPEG derivatives into assets/.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "IMG-20261214-WA0037.jpg"
OUT = ROOT / "assets"
PAPER = "#f2efe7"
RED = "#e8302f"
GOLD = "#f6c315"
GREEN = "#17a34a"
BLACK = "#000000"


def font(size, bold=True):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/Library/Fonts/Arial Bold.ttf" if bold else "/Library/Fonts/Arial.ttf",
    ]
    for candidate in candidates:
        if Path(candidate).exists():
            return ImageFont.truetype(candidate, size)
    return ImageFont.load_default()


def square_crop(image):
    side = min(image.size)
    left = (image.width - side) // 2
    top = (image.height - side) // 2
    return image.crop((left, top, left + side, top + side))


def main():
    if not SOURCE.exists():
        raise SystemExit(f"Missing approved source image: {SOURCE}")
    OUT.mkdir(exist_ok=True)
    with Image.open(SOURCE) as source:
        badge = source.convert("RGB")
        icon = square_crop(badge)
        for size, filename in [(32, "favicon-32.png"), (180, "apple-touch-icon.png"), (512, "icon-512.png")]:
            icon.resize((size, size), Image.Resampling.LANCZOS).save(OUT / filename, optimize=True)

        canvas = Image.new("RGB", (1200, 630), BLACK)
        draw = ImageDraw.Draw(canvas)
        # Editorial headline, with generous margins and no invented product claims.
        draw.text((70, 110), "NOT FAST", fill=PAPER, font=font(104))
        draw.text((70, 218), "FASHION.", fill=PAPER, font=font(104))
        draw.text((70, 340), "FOREVER DRIP.", fill=RED, font=font(82))
        draw.text((74, 480), "WATCHAA STYLA · BTWBC / BTWBG", fill=PAPER, font=font(22))
        draw.text((74, 516), "HARARE, ZIMBABWE", fill="#a19d94", font=font(18))
        # Fit the approved badge image on the right without stretching or cropping.
        target = (420, 500)
        badge.thumbnail(target, Image.Resampling.LANCZOS)
        canvas.paste(badge, (1140 - badge.width, (520 - badge.height) // 2))
        draw.rectangle((0, 625, 400, 630), fill=GREEN)
        draw.rectangle((400, 625, 800, 630), fill=GOLD)
        draw.rectangle((800, 625, 1200, 630), fill=RED)
        canvas.save(OUT / "og.jpg", quality=91, optimize=True, progressive=True)


if __name__ == "__main__":
    main()
