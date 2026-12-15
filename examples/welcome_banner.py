"""A welcome banner with a transparent gradient over the landscape."""

from pathlib import Path

from easy_pil import Canvas, Column, Editor, Font, LinearGradient, Text

ROOT = Path(__file__).parent
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

NAME = "Kai Rivera"
CLUB = "Summit Club"
MEMBER = 1024
SIZE = (1200, 450)
banner = Editor(ROOT / "assets" / "lookout.jpg").resize(SIZE, crop=True)

# Fade the left edge to deep blue while keeping the canoe and lookout bright.
shade = LinearGradient([(4, 32, 42, 246), (4, 32, 42, 215), (4, 32, 42, 0)])
banner.paste(Canvas((840, SIZE[1]), color=shade), (0, 0))

# The cat is the top-right portrait in the 2 x 2 sheet.
sheet = Editor(ROOT / "assets" / "avatars.jpg")
side = sheet.image.width // 2
avatar = sheet.crop((side, 0, 2 * side, side)).resize((114, 114)).circle_image()
banner.ellipse((64, 51), 124, 124, fill="#fff5dc")
banner.paste(avatar, (69, 56))

greeting = Column(
    Text("Welcome,", Font.montserrat("bold", 64), "#fff5dc"),
    Text(
        f"{NAME}!",
        Font.montserrat("bold", 76),
        "#ffca69",
        max_width=540,
        overflow="shrink",
        min_size=34,
    ),
    gap=9,
)
banner.paste(greeting, (62, 205))
banner.text(
    (66, 370), f"{CLUB}   /   Member #{MEMBER:,}", Font.poppins(size=25), "#fff5dc"
)

banner.save(OUT / "welcome_banner.png")
print("saved", OUT / "welcome_banner.png", banner.image.size)
