"""Turn the raw art into the site's JPGs (img/). Run from the repo root:

    python3 -I tools/web_images.py <deck art folder> <site art folder>

Every picture is scaled so its long side is at most 1600 px and saved as a
progressive JPG at quality 76 (about 150 to 300 KB). The list below is the
whole set; a name missing from both folders stops the run.
"""
import sys
from pathlib import Path

from PIL import Image

PICTURES = [  # site name, raw name
    ("earth", "cover-earth"), ("desk", "desk"), ("andes", "road-andes"),
    ("just-ask", "just-ask"), ("table", "micah-table"), ("walk", "ask-walk"),
    ("church", "sender-church"), ("revival", "sender-org"), ("house-church", "sender-solo"),
    ("train", "train"), ("door", "door"), ("track", "track"), ("feet", "feet"),
    ("harvest", "harvest"), ("junction", "junction"), ("rooms", "rooms"), ("givers", "givers"),
    ("hq-finance", "hq-finance"), ("board", "board"), ("developer", "developer"),
    ("receipt", "receipt"),
]


def main(folders):
    out = Path("img")
    out.mkdir(exist_ok=True)
    for name, raw in PICTURES:
        src = next((Path(f) / f"{raw}.png" for f in folders if (Path(f) / f"{raw}.png").exists()), None)
        if src is None:
            sys.exit(f"missing {raw}.png")
        im = Image.open(src).convert("RGB")
        im.thumbnail((1600, 1600), Image.LANCZOS)
        im.save(out / f"{name}.jpg", "JPEG", quality=76, progressive=True, optimize=True)
        print(name, im.size, (out / f"{name}.jpg").stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main(sys.argv[1:])
