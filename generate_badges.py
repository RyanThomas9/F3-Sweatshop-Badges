"""Stamp the year onto the 100 / 200 / 300 Club annual badges.

Reads annual/{100,200,300}-club-template.png (artwork with a blank ribbon)
and writes annual/{threshold}-club-{year}.png for 2015 through 2040.
"""

import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent
ANNUAL = BASE / "annual"
FONT = str(BASE / "fonts" / "BarlowSemiCondensed-ExtraBold.ttf")

THRESHOLDS = (100, 200, 300)
YEARS = range(2015, 2041)

# Centre of the blank ribbon in each template, in template pixels.
RIBBON_CENTRES = {100: (259.5, 443.9), 200: (255.9, 443.0), 300: (253.3, 443.0)}
DIGIT_HEIGHT = 29
YEAR_WIDTH = 80
SCALE = 8


def year_mask(size, centre, year):
    """Draw the year with a slight arch that follows the ribbon."""
    big = Image.new("L", (size[0] * SCALE, size[1] * SCALE), 0)
    font = ImageFont.truetype(FONT, round(DIGIT_HEIGHT * SCALE / 0.7))
    cell = YEAR_WIDTH * SCALE / 4
    radius = 340 * SCALE
    cx, cy = centre[0] * SCALE, centre[1] * SCALE

    for index, digit in enumerate(str(year)):
        offset = (index - 1.5) * cell
        angle = offset / radius
        tile = Image.new("L", (round(cell * 3), round(cell * 3)), 0)
        draw = ImageDraw.Draw(tile)
        left, top, right, bottom = draw.textbbox((0, 0), digit, font=font)
        draw.text(
            (
                tile.width / 2 - (left + right) / 2,
                tile.height / 2 - (top + bottom) / 2,
            ),
            digit,
            font=font,
            fill=255,
        )
        tile = tile.rotate(-math.degrees(angle), Image.Resampling.BICUBIC)
        x = cx + radius * math.sin(angle) - tile.width / 2
        y = cy + radius * (1 - math.cos(angle)) - tile.height / 2
        big.paste(255, (round(x), round(y)), tile)

    return big.resize(size, Image.Resampling.LANCZOS)


def main():
    count = 0
    for threshold in THRESHOLDS:
        template = Image.open(
            ANNUAL / f"{threshold}-club-template.png"
        ).convert("L")
        for year in YEARS:
            image = template.copy()
            mask = year_mask(image.size, RIBBON_CENTRES[threshold], year)
            image.paste(0, (0, 0), mask)
            image.save(
                ANNUAL / f"{threshold}-club-{year}.png", optimize=True
            )
            count += 1
    print(f"{count} annual badges generated.")


if __name__ == "__main__":
    main()
