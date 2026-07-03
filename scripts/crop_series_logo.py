#!/usr/bin/env python3
"""Crop SmartFit Series logo assets from series-logo-source.png."""

from __future__ import annotations

from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "assets" / "series-logo-source.png"
OUT = ROOT / "assets"


def white_to_transparent(im: Image.Image, threshold: int = 248) -> Image.Image:
    rgba = im.convert("RGBA")
    px = rgba.load()
    w, h = rgba.size
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if r >= threshold and g >= threshold and b >= threshold:
                px[x, y] = (255, 255, 255, 0)
    return rgba


def trim_and_square(im: Image.Image, pad: int = 8) -> Image.Image:
    rgba = im.convert("RGBA")
    px = rgba.load()
    w, h = rgba.size
    min_x, min_y, max_x, max_y = w, h, 0, 0
    for y in range(h):
        for x in range(w):
            if px[x, y][3] >= 20:
                min_x = min(min_x, x)
                min_y = min(min_y, y)
                max_x = max(max_x, x)
                max_y = max(max_y, y)
    min_x = max(0, min_x - pad)
    min_y = max(0, min_y - pad)
    max_x = min(w - 1, max_x + pad)
    max_y = min(h - 1, max_y + pad)
    cropped = rgba.crop((min_x, min_y, max_x + 1, max_y + 1))
    rw, rh = cropped.size
    side = max(rw, rh)
    canvas = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    canvas.paste(cropped, ((side - rw) // 2, (side - rh) // 2), cropped)
    return canvas


def main() -> None:
    if not SOURCE.exists():
        raise SystemExit(f"Missing source image: {SOURCE}")

    icon = trim_and_square(white_to_transparent(Image.open(SOURCE)))
    icon.resize((512, 512), Image.Resampling.LANCZOS).save(OUT / "logo-series-icon.png", "PNG")
    icon.resize((1024, 1024), Image.Resampling.LANCZOS).save(OUT / "logo-series-hero.png", "PNG")

    print("Updated logo-series-icon.png and logo-series-hero.png")


if __name__ == "__main__":
    main()
