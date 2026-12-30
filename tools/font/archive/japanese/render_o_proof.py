#!/usr/bin/env python3
"""Render the Version 1.024 repaired handwritten お / derived ぉ proof."""

from __future__ import annotations

from PIL import Image, ImageDraw, ImageFont
from fontTools.pens.boundsPen import BoundsPen
from fontTools.ttLib import TTFont

from _proof import TOOLS_DIR, run


REFERENCE_PATH = TOOLS_DIR / "references/U+304A-o-maintainer-handwritten.png"
PAPER = "#fffdf9"
INK = "#17131a"
MUTED = "#716477"
ACCENT = "#8e3f70"
GRID = "#ddcfdf"


def face(source, size: int):
    return ImageFont.truetype(source, size)


def bounds(font: TTFont, character: str) -> tuple[int, int, int, int]:
    pen = BoundsPen(font.getGlyphSet())
    font.getGlyphSet()[f"uni{ord(character):04X}"].draw(pen)
    if pen.bounds is None:
        raise RuntimeError(f"No bounds for {character}")
    return tuple(round(value) for value in pen.bounds)


def draw_cell(draw, x: int, y: int, character: str, font, label: str, label_font) -> None:
    size = 250
    cell = round(960 / 1024 * size)
    baseline = y + 290
    draw.rectangle((x, baseline - size, x + cell, baseline), outline=GRID, width=2)
    draw.line((x, baseline, x + cell, baseline), fill="#d77a7a", width=2)
    draw.text((x, baseline), character, font=font, fill=INK, anchor="ls")
    draw.text((x, baseline + 20), label, font=label_font, fill=MUTED)


def main(args) -> int:
    before = face(str(args.before_font), 230)
    after = face(str(args.after_font), 230)
    reference = Image.open(REFERENCE_PATH).convert("RGB")
    reference.thumbnail((360, 340))
    font = TTFont(args.after_font, recalcTimestamp=False)
    try:
        o_bounds, small_bounds = bounds(font, "お"), bounds(font, "ぉ")
    finally:
        font.close()

    image = Image.new("RGB", (1900, 1780), PAPER)
    draw = ImageDraw.Draw(image)
    title = face(str(args.after_font), 42)
    label = face(str(args.after_font), 25)
    text = face(str(args.after_font), 68)
    draw.text((50, 38), "QuanFangwei 1.024 — repaired maintainer-handwritten お / derived ぉ", font=title, fill=ACCENT)
    draw.text((50, 95), f"お bounds={o_bounds}, ぉ bounds={small_bounds}, advances=960; ぉ uses normal small-kana positioning", font=label, fill=MUTED)

    panels = ((50, 150, 520, 620), (555, 150, 1175, 620), (1210, 150, 1850, 620))
    for panel in panels:
        draw.rounded_rectangle(panel, radius=18, outline=GRID, width=2, fill="white")
    image.paste(reference, (105, 215))
    draw.text((85, 565), "authoritative maintainer reference", font=label, fill=MUTED)
    draw.text((600, 195), "OLD お — Version 1.023", font=label, fill=MUTED)
    draw.line((610, 520, 1120, 520), fill=GRID, width=2)
    draw.text((730, 520), "お", font=before, fill=INK, anchor="ls")
    draw.text((1250, 195), "NEW 1.024 お / derived ぉ", font=label, fill=ACCENT)
    draw.line((1260, 520, 1810, 520), fill=GRID, width=2)
    draw.text((1315, 520), "お ぉ", font=after, fill=INK, anchor="ls")

    draw.text((55, 680), "INDIVIDUAL CELLS", font=label, fill=ACCENT)
    label_font = face(str(args.after_font), 21)
    draw_cell(draw, 310, 655, "お", face(str(args.after_font), 250), "new お — 960-unit cell", label_font)
    draw_cell(draw, 810, 655, "ぉ", face(str(args.after_font), 250), "derived ぉ — normal small-kana path", label_font)
    draw.text((55, 1050), "NORMAL SMALL-VOWEL COMPARISON", font=label, fill=ACCENT)
    draw.line((55, 1170, 1845, 1170), fill=GRID, width=1)
    draw.text((120, 1170), "あぁ   いぃ   うぅ   えぇ   おぉ", font=face(str(args.after_font), 100), fill=INK, anchor="ls")

    samples = (("孤立／反復", "お   ぉ   おお   おぉ"),
               ("自然文字 1", "おはよう   おねがい"),
               ("自然文字 2", "おおきい   おやすみ"))
    y = 1285
    for heading, sample in samples:
        draw.text((55, y), heading, font=label, fill=MUTED)
        draw.text((315, y + 58), sample, font=text, fill=INK, anchor="ls")
        draw.line((300, y + 70, 1845, y + 70), fill=GRID, width=1)
        y += 150

    image.save(args.output)
    print(f"お bounds={o_bounds}, ぉ bounds={small_bounds}, advances=960")
    return 0


if __name__ == "__main__":
    raise SystemExit(run(
        main, before="1.023", after="1.024",
        filename="quanfangwei-hiragana-o-proof.png",
    ))
