#!/usr/bin/env python3
"""Build and render the review gate for the first kana style masters."""

from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont

from _proof import TOOLS_DIR, run

sys.path.insert(0, str(TOOLS_DIR))

from japanese.stroke_engine import build_stroke_glyph  # noqa: E402
from kana_sources.master_data import MASTER_GLYPHS, MASTER_ORDER  # noqa: E402


MASTER_FONT = "quanfangwei-kana-master.ttf"
MASTER_PROOF = "quanfangwei-kana-master-proof.png"
ADVANCE = 960


def add_mapping(font: TTFont, codepoint: int, glyph_name: str) -> None:
    for table in font["cmap"].tables:
        if table.isUnicode() and table.format != 14:
            table.cmap[codepoint] = glyph_name


def install(font: TTFont, character: str) -> None:
    glyph_name = f"uni{ord(character):04X}"
    glyph = build_stroke_glyph(MASTER_GLYPHS[character])
    order = font.getGlyphOrder()
    if glyph_name not in order:
        order.append(glyph_name)
        font.setGlyphOrder(order)
    font["glyf"][glyph_name] = glyph
    glyph.recalcBounds(font["glyf"])
    font["hmtx"].metrics[glyph_name] = (ADVANCE, glyph.xMin)
    if "vmtx" in font:
        vertical_source = font.getBestCmap().get(0x4E00)
        font["vmtx"].metrics[glyph_name] = font["vmtx"].metrics[vertical_source]
    add_mapping(font, ord(character), glyph_name)
    font["maxp"].numGlyphs = len(font.getGlyphOrder())


def render(master_font: Path, proof_path: Path) -> None:
    sizes = [16, 24, 32, 48, 72, 120]
    rows = [
        "あ い う え お   か さ た な は ま や ら わ ん",
        "ゃ ゅ ょ っ",
        "ア イ ウ エ オ   カ サ タ ナ ハ マ ヤ ラ ワ ン",
        "ャ ュ ョ ッ",
    ]
    width = 2900
    heights = [max(260, 115 + len(rows) * max(42, round(size * 1.45))) for size in sizes]
    image = Image.new("RGB", (width, 120 + sum(heights)), "#fffdf9")
    draw = ImageDraw.Draw(image)
    title = ImageFont.truetype(str(master_font), 40)
    label = ImageFont.truetype(str(master_font), 21)
    draw.text((60, 42), "QuanFangwei kana master proof — original outlines", font=title, fill="#4f276c")
    y = 110
    for size, block_height in zip(sizes, heights):
        face = ImageFont.truetype(str(master_font), size)
        draw.text((60, y + 8), f"{size} px", font=label, fill="#6d35c5")
        baseline = y + 65 + size
        for row in rows:
            draw.line((170, baseline + 3, width - 60, baseline + 3), fill="#e8a5b2", width=1)
            draw.text((180, baseline), row, font=face, fill="#17121f", anchor="ls")
            baseline += max(42, round(size * 1.45))
        y += block_height
    image.save(proof_path, "PNG", optimize=True)


def main(args) -> int:
    master_font = args.output_dir / MASTER_FONT
    font = TTFont(args.after_font, recalcTimestamp=False)
    try:
        existing = font.getBestCmap()
        for character in MASTER_ORDER:
            if ord(character) not in existing:
                install(font, character)
        font.save(master_font, reorderTables=False)
    finally:
        font.close()
    render(master_font, args.output_dir / MASTER_PROOF)
    return 0


if __name__ == "__main__":
    raise SystemExit(run(main, after="1.008"))
