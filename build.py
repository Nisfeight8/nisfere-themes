#!/usr/bin/env python3
"""
Writes catalog.json and previews/ from the files in themes/. Run it after
adding, changing or removing a theme. Needs Pillow.

A theme can have a video as its wallpaper: the preview is made from its
picture, a frame of the video.
"""

import hashlib
import io
import json
import re
import sys
import zipfile
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent
PREVIEW_SIZE = (640, 360)
# What the shell needs to draw a theme before it is installed.
LOOK_KEYS = ("mode", "source_type", "source_name", "colors", "settings")


def build(path: Path, authors: dict) -> dict:
    theme_id = path.stem
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,59}", theme_id):
        raise ValueError("the file name can only have a-z, 0-9 and -")
    if theme_id not in authors:
        raise ValueError("add who made it to authors.json")

    with zipfile.ZipFile(path) as archive:
        look = json.loads(archive.read("look.json"))
        with Image.open(io.BytesIO(archive.read(look["wallpaper"]))) as image:
            image.thumbnail((PREVIEW_SIZE[0] * 2, PREVIEW_SIZE[1] * 2))
            preview = image.convert("RGB")
    preview.thumbnail(PREVIEW_SIZE)
    buffer = io.BytesIO()
    preview.save(buffer, "JPEG", quality=82)
    (ROOT / "previews" / f"{theme_id}.jpg").write_bytes(buffer.getvalue())

    content = path.read_bytes()
    entry = {
        "id": theme_id,
        "name": look["name"],
        "author": authors[theme_id],
        "size": len(content),
        "sha256": hashlib.sha256(content).hexdigest(),
        "preview_sha256": hashlib.sha256(buffer.getvalue()).hexdigest(),
        "look": {key: look[key] for key in LOOK_KEYS},
    }
    # Its wallpaper is a video: the preview is a frame of it.
    if look.get("video"):
        entry["video"] = True
    return entry


def main() -> int:
    authors = json.loads((ROOT / "authors.json").read_text())
    (ROOT / "previews").mkdir(exist_ok=True)
    themes, failed = [], False
    for path in sorted((ROOT / "themes").glob("*.nisfere")):
        try:
            themes.append(build(path, authors))
        except Exception as e:
            print(f"{path.name}: {e}", file=sys.stderr)
            failed = True
    if failed:
        print("catalog.json was not changed", file=sys.stderr)
        return 1

    for old in (ROOT / "previews").glob("*.jpg"):
        if old.stem not in {theme["id"] for theme in themes}:
            old.unlink()
    (ROOT / "catalog.json").write_text(
        json.dumps({"format": 1, "themes": themes}, indent=1, ensure_ascii=False) + "\n"
    )
    print(f"{len(themes)} themes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
