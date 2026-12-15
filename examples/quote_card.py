"""Place a fitted quote and a handwritten credit above the tree line."""

from pathlib import Path

from easy_pil import Editor, Font

ROOT = Path(__file__).parent
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

QUOTE = "I came for the view\nand stayed for\nthe quiet."
AUTHOR = "Nova Sterling"
INK = "#14332f"
RUST = "#b83e23"

card = Editor(ROOT / "assets" / "ridge.jpg").resize((960, 1200), crop=True)


# Center the quote in the sky, then anchor the signature below the text.
font = Font.montserrat("bold", 65)
options = dict(
    max_width=792, max_lines=3, align="center", overflow="shrink", min_size=42
)
_, height = card.measure_text_box(QUOTE, font, **options)
top = (630 - height) // 2
card.text((480, top - 78), "“", Font.montserrat("bold", 154), RUST, align="center")
card.text_box((84, top), QUOTE, font, color=INK, **options)
bottom = card.last_text_bbox[3]
card.text((480, bottom + 48), AUTHOR, Font.caveat(size=61), RUST, align="center")

card.save(OUT / "quote_card.png")
print("saved", OUT / "quote_card.png", card.image.size)
