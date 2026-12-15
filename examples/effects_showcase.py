"""Compare six versions of the same photograph without mutating the source."""

from pathlib import Path

from easy_pil import (
    Column,
    Duotone,
    Editor,
    Font,
    Glitch,
    Grid,
    Sketch,
    Pixelate,
    Text,
    Thermal,
)

ROOT = Path(__file__).parent
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

source = Editor(ROOT / "assets" / "night-drive.jpg").resize((342, 342))
effects = [
    ("Original", None),
    ("Duotone", Duotone((21, 25, 82), (255, 190, 78))),
    ("Glitch", Glitch(amount=0.68, seed=24)),
    ("Pixelate", Pixelate(pixel_size=7)),
    ("Sketch", Sketch(blur=16)),
    ("Thermal", Thermal()),
]

tiles = []
for label, effect in effects:
    photo = source.copy()
    if effect is not None:
        photo.effect(effect)
    caption = Text(label.upper(), Font.montserrat("bold", 23), "#24232d")
    tiles.append(Column(photo, caption, gap=15))

sheet = Grid(*tiles, columns=3, gap=28, padding=38, color="#f7f4ed")
Editor(sheet).save(OUT / "effects_showcase.png")
print("saved", OUT / "effects_showcase.png", sheet.size)
