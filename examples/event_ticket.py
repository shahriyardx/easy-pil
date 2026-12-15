"""A gig ticket with a radial print, perforations and a numbered stub."""

from math import cos, sin, tau
from pathlib import Path

from easy_pil import Canvas, Column, Editor, Font, Text

OUT = Path(__file__).parent / "outputs"
OUT.mkdir(exist_ok=True)

ARTIST = "Luna Vale"
SERIAL = 482
INK, PAPER, LIME = "#242161", "#efe8ff", "#deff73"
ticket = Editor(Canvas((1120, 470), color=PAPER))
ticket.rectangle((0, 0), 832, 470, fill=INK)

# A rotating stack of ellipses forms a printed rosette beside the artist.
rosette = Editor(Canvas((520, 520), color=INK))
for index in range(18):
    angle = index * tau / 36
    points = []
    for step in range(96):
        phase = step * tau / 96
        x, y = 244 * cos(phase), 84 * sin(phase)
        points.append(
            (
                round(260 + x * cos(angle) - y * sin(angle)),
                round(260 + x * sin(angle) + y * cos(angle)),
            )
        )
    for start, end in zip(points, points[1:] + points[:1], strict=True):
        rosette.line(start, end, width=3, fill=LIME)
ticket.paste(rosette.resize((260, 260)), (554, 57))

ticket.text((54, 55), "NIGHT DRIVE TOUR", Font.montserrat("bold", 24), LIME)
title = Text(
    ARTIST,
    Font.montserrat("bold", 88),
    PAPER,
    max_width=486,
    overflow="shrink",
    min_size=38,
)
venue = Text("Harbor Hall, Seattle", Font.poppins(size=32), PAPER)
ticket.paste(Column(title, venue, gap=26), (48, 134))
ticket.line((54, 331), (778, 331), width=2, fill="#716fa4")
ticket.text((54, 378), "18 JUL 2026", Font.montserrat("bold", 29), PAPER)
ticket.text((778, 378), "Doors  7:30 PM", Font.poppins(size=27), PAPER, align="right")

# The stub uses the same ink on a light background.
for y in range(32, 442, 18):
    ticket.line((832, y), (832, y + 8), width=3, fill="#9185b9")
ticket.text((976, 58), "ADMIT ONE", Font.montserrat("bold", 24), INK, align="center")
ticket.text((976, 138), "B12", Font.montserrat("bold", 90), INK, align="center")
ticket.text((976, 230), "Balcony", Font.poppins(size=26), INK, align="center")
ticket.line((874, 331), (1078, 331), width=2, fill="#b5a9d8")
ticket.text(
    (976, 379), f"No. {SERIAL:05}", Font.montserrat("bold", 26), INK, align="center"
)

ticket.rounded_corners(26, offset=0)
for edge in (0, 470):
    ticket.ellipse((810, edge - 22), 44, 44, fill=(0, 0, 0, 0))

ticket.save(OUT / "event_ticket.png")
print("saved", OUT / "event_ticket.png", ticket.image.size)
