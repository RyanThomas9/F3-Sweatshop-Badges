from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

BASE = Path(__file__).resolve().parent
OUTPUT = BASE / "annual"
TEMPLATE = OUTPUT / "100-club-template.png"

original = Image.open(TEMPLATE).convert("RGB")
w, h = original.size

font = ImageFont.truetype(
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    round(h * 0.105)
)

for year in range(2020, 2041):

    image = original.copy()

    if year != 2026:
        draw = ImageDraw.Draw(image)

        # Remove the original year only.
        draw.rectangle(
            (
                round(w * 0.29),
                round(h * 0.795),
                round(w * 0.71),
                round(h * 0.905)
            ),
            fill="black"
        )

        draw.text(
            (w / 2, h * 0.85),
            str(year),
            font=font,
            fill="white",
            anchor="mm"
        )

    filename = OUTPUT / f"100-club-{year}.png"

    image.save(filename)

    print(f"Created: {filename.name}")

print("All 21 annual badges generated.")