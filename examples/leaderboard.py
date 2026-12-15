"""A monthly hiking leaderboard, sorted by distance."""

from pathlib import Path

from easy_pil import Canvas, Column, Editor, Font, LinearGradient, Row, Text

ROOT = Path(__file__).parent
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

# Portrait index (left to right, top to bottom), member, hikes, kilometers.
members = [
    (0, "Nova Sterling", 32, 418),
    (1, "Kai Rivera", 38, 502),
    (2, "Mira Chen", 42, 548),
    (3, "Eli Park", 34, 443),
]
members.sort(key=lambda member: member[3], reverse=True)
best = members[0][3]

PAPER, MUTED, GOLD = "#fff9ec", "#a4c7bd", "#ffce74"
DARK = "#102e30"
sheet = Editor(ROOT / "assets" / "avatars.jpg")
side = sheet.image.width // 2


def portrait(index: int) -> Editor:
    """Crop one avatar without changing the original sheet."""
    x, y = (index % 2) * side, (index // 2) * side
    return sheet.copy().crop((x, y, x + side, y + side)).resize((76, 76)).circle_image()


def standing(rank: int, index: int, name: str, hikes: int, km: int) -> Editor:
    row = Editor(Canvas((1000, 112), color=DARK))
    accent = GOLD if rank == 1 else "#6bc5ac"
    row.text(
        (52, 56),
        f"{rank:02}",
        Font.montserrat("bold", 28),
        GOLD if rank == 1 else MUTED,
        anchor="lm",
    )
    info = Column(
        Text(name, Font.poppins("bold", 27), PAPER, max_width=295, overflow="ellipsis"),
        Text(f"{hikes} hikes", Font.poppins(size=20), MUTED),
        gap=10,
    )
    row.paste(Row(portrait(index), info, gap=24, align="center"), (126, 18))
    row.rounded_bar((550, 50), 230, 12, percentage=100, fill="#29484a")
    row.rounded_bar((550, 50), 230, 12, percentage=100 * km / best, fill=accent)
    row.text((948, 56), f"{km} km", Font.montserrat("bold", 28), PAPER, anchor="rm")
    return row


header = Editor(Canvas((1000, 174), color=DARK))
landscape = Editor(ROOT / "assets" / "lookout.jpg").resize((760, 254))
header.paste(landscape, (240, -19))
fade = LinearGradient([(16, 46, 48, 255), (16, 46, 48, 255), (16, 46, 48, 0)])
header.paste(Canvas((830, 174), color=fade), (0, 0))
header.text((52, 40), "SUMMIT CLUB   /   JULY", Font.montserrat("bold", 20), GOLD)
header.text((49, 81), "Trail standings", Font.montserrat("bold", 52), PAPER)

# The column height follows the number of members. Its background fills the gaps.
rows = [standing(rank, *member) for rank, member in enumerate(members, start=1)]
board = Column(header, *rows, gap=1, color="#2a4949")
Editor(board).save(OUT / "leaderboard.png")
print("saved", OUT / "leaderboard.png", board.size)
