"""The social share card (og-image.png, 1200 x 630). Run from the repo root:

    python3 -I tools/make_og.py <fonts folder>

Picture: img/earth.jpg under an ink veil. Words are placed by their measured
size in the brand fonts; the run stops if any line would cross the margin.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H, M = 1200, 630, 72
INK = (11, 21, 38)


def main(fonts):
    f = Path(fonts)
    serif = ImageFont.truetype(str(f / "SourceSerif4-Semibold.otf"), 76)
    word = ImageFont.truetype(str(f / "Inter-Medium.ttf"), 34)
    small = ImageFont.truetype(str(f / "Inter-Regular.ttf"), 28)

    bg = Image.open("img/earth.jpg").convert("RGB")
    scale = max(W / bg.width, H / bg.height)
    bg = bg.resize((round(bg.width * scale), round(bg.height * scale)))
    left = bg.width - W  # keep the sunrise on the right
    bg = bg.crop((left, (bg.height - H) // 2, left + W, (bg.height - H) // 2 + H))

    veil = Image.new("L", (W, H))
    for x in range(W):
        a = max(0.0, 0.9 - 0.9 * max(0, x - 300) / 600)
        veil.paste(int(255 * a), (x, 0, x + 1, H))
    bg = Image.composite(Image.new("RGB", (W, H), INK), bg, veil)

    d = ImageDraw.Draw(bg)
    icon = Image.open("icon-192.png").convert("RGBA").resize((64, 64))
    bg.paste(icon, (M, M), icon)
    d.text((M + 84, M + 32), "Timothy", font=word, fill=(243, 239, 228), anchor="lm")

    lines = [("A helper for", serif), ("every missionary.", serif)]
    y = 250
    for text, font in lines:
        right = M + d.textlength(text, font=font)
        if right > W - M:
            sys.exit(f"overflow: {text!r} reaches {right:.0f} px")
        d.text((M, y), text, font=font, fill=(255, 255, 255))
        y += 92
    d.rectangle((M, y + 18, M + 56, y + 21), fill=(211, 162, 75))
    d.text((M, y + 44), "More days in the field.  asktimothy.org", font=small, fill=(201, 207, 222))
    bg.save("og-image.png", optimize=True)
    print("og-image.png", bg.size)


if __name__ == "__main__":
    main(sys.argv[1])
