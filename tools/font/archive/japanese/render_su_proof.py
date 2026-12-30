#!/usr/bin/env python3
"""Render the Version 1.024 scoped す pressure repair and derived ず proof."""

from __future__ import annotations

from PIL import Image, ImageDraw, ImageFont
from fontTools.pens.boundsPen import BoundsPen
from fontTools.ttLib import TTFont

from _proof import run


PAPER = "#fffdf9"
INK = "#17131a"
MUTED = "#716477"
ACCENT = "#8e3f70"
GRID = "#ddcfdf"


def face(source, size: int):
    return ImageFont.truetype(source, size)


def bounds(font: TTFont, character: str) -> tuple[int, int, int, int]:
    name = font.getBestCmap()[ord(character)]
    pen = BoundsPen(font.getGlyphSet())
    font.getGlyphSet()[name].draw(pen)
    if pen.bounds is None:
        raise RuntimeError(f"No bounds for {character}")
    return tuple(round(value) for value in pen.bounds)


def main(args) -> int:
    before = face(str(args.before_font), 245)
    after = face(str(args.after_font), 245)
    ttf = TTFont(args.after_font, recalcTimestamp=False)
    try:
        su_bounds, zu_bounds = bounds(ttf, "す"), bounds(ttf, "ず")
    finally:
        ttf.close()

    image = Image.new("RGB", (1900, 1660), PAPER)
    draw = ImageDraw.Draw(image)
    title = face(str(args.after_font), 42)
    label = face(str(args.after_font), 25)
    sample = face(str(args.after_font), 76)
    draw.text((50, 38), "QuanFangwei 1.024 — scoped す stroke-pressure repair / derived ず", font=title, fill=ACCENT)
    draw.text((50, 95), f"す bounds={su_bounds}, ず bounds={zu_bounds}; topology and optical placement retained", font=label, fill=MUTED)

    panels = ((50, 150, 920, 620), (980, 150, 1850, 620))
    for panel in panels:
        draw.rounded_rectangle(panel, radius=18, outline=GRID, width=2, fill="white")
    draw.text((90, 190), "OLD — Version 1.023", font=label, fill=MUTED)
    draw.line((100, 535, 870, 535), fill=GRID, width=2)
    draw.text((220, 535), "す ず", font=before, fill=INK, anchor="ls")
    draw.text((1020, 190), "NEW 1.024 — harmonized pressure", font=label, fill=ACCENT)
    draw.line((1030, 535, 1800, 535), fill=GRID, width=2)
    draw.text((1150, 535), "す ず", font=after, fill=INK, anchor="ls")

    draw.text((55, 690), "HIRAGANA FAMILY WEIGHT", font=label, fill=ACCENT)
    draw.line((55, 830, 1845, 830), fill=GRID, width=1)
    draw.text((130, 830), "あ  お  き  す  ず  や  え  か", font=face(str(args.after_font), 105), fill=INK, anchor="ls")

    rows = (
        ("isolated", "す   ず"),
        ("natural 1", "すごい   おすすめ"),
        ("natural 2", "すずしい   すこし"),
    )
    y = 980
    for heading, text in rows:
        draw.text((55, y), heading, font=label, fill=MUTED)
        draw.line((300, y + 70, 1845, y + 70), fill=GRID, width=1)
        draw.text((330, y + 70), text, font=sample, fill=INK, anchor="ls")
        y += 190

    image.save(args.output)
    print(f"す bounds={su_bounds}, ず bounds={zu_bounds}, advances=960")
    return 0


if __name__ == "__main__":
    raise SystemExit(run(
        main, before="1.023", after="1.024",
        filename="quanfangwei-hiragana-su-proof.png",
    ))
