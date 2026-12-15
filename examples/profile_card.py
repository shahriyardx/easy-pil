"""A trail club profile with an illustrated cover and a data-driven XP bar."""

from pathlib import Path

from easy_pil import Canvas, Column, Editor, Font, Grid, LinearGradient, Row, Text

ROOT = Path(__file__).parent
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

NAME = "Nova Sterling"
LEVEL = 47
XP, GOAL = 7400, 10000
INK, MUTED, PAPER = "#103638", "#536d6b", "#fcf8ed"

card = Editor(Canvas((1120, 630), color=PAPER))
cover = Editor(ROOT / "assets" / "lookout.jpg").resize((1120, 374))
card.paste(cover.crop((0, 30, 1120, 280)), (0, 0))

# Each quadrant of the portrait sheet is a separate square avatar.
sheet = Editor(ROOT / "assets" / "avatars.jpg")
side = sheet.image.width // 2
avatar = sheet.crop((0, 0, side, side)).resize((188, 188)).circle_image()
card.ellipse((52, 144), 206, 206, fill=PAPER)
card.paste(avatar, (61, 153))

name = Text(
    NAME,
    Font.montserrat("bold", 48),
    INK,
    max_width=540,
    overflow="shrink",
    min_size=26,
)
handle = Text("@novasterling", Font.poppins(size=24), MUTED)
card.paste(Column(name, handle, gap=12), (284, 278))

# The level badge grows with the number of digits.
badge = Row(
    Text(f"LEVEL  {LEVEL}", Font.poppins("bold", 21), PAPER), padding=17, color=INK
)
card.paste(Editor(badge).rounded_corners(22, offset=0), (1060 - badge.size[0], 287))

stats = [
    ("Club rank", "#4"),
    ("Hikes", "32"),
    ("Distance", "418 km"),
    ("Summits", "14"),
]
# Give each stat the same width so long values don't move the next column.
cells = []
for label, value in stats:
    cell = Editor(Canvas((250, 84)))
    cell.text((0, 10), label, Font.poppins(size=22), MUTED)
    cell.text((0, 44), value, Font.montserrat("bold", 36), INK)
    cells.append(cell)
card.line((60, 388), (1060, 388), fill="#dadfd3", width=2)
card.paste(Grid(*cells, columns=4), (60, 412))

card.text((60, 523), f"{XP:,} / {GOAL:,} XP", Font.poppins("bold", 22), INK)
card.text(
    (1060, 523),
    f"{GOAL - XP:,} XP to level {LEVEL + 1}",
    Font.poppins(size=22),
    MUTED,
    align="right",
)
card.rounded_bar((60, 565), 1000, 16, percentage=100, fill="#e5e6d9")
card.rounded_bar(
    (60, 565),
    1000,
    16,
    percentage=100 * XP / GOAL,
    fill=LinearGradient(["#0e8075", "#52b98e"]),
)

card.save(OUT / "profile_card.png")
print("saved", OUT / "profile_card.png", card.image.size)
