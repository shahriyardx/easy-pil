"""Make a now-playing card from album artwork and a list of audio levels."""

from pathlib import Path

from easy_pil import Canvas, Column, Editor, Font, LinearGradient, Text

ROOT = Path(__file__).parent
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

TITLE, ARTIST = "Night Drive", "Luna Vale"
ELAPSED, DURATION = 107, 252  # seconds
PINK = "#ff96b3"
# Replace these sample peaks with your own normalized audio levels.
PEAKS = [
    14,
    24,
    45,
    32,
    60,
    78,
    42,
    58,
    21,
    32,
    66,
    54,
    81,
    44,
    28,
    55,
    33,
    29,
    64,
    84,
    54,
    34,
    45,
    18,
    29,
    40,
    58,
    79,
    67,
    23,
    48,
    68,
    43,
    19,
    27,
    52,
    34,
    66,
    76,
    43,
    55,
    31,
    12,
    29,
    45,
    37,
    22,
    13,
]


def timestamp(seconds: int) -> str:
    return f"{seconds // 60}:{seconds % 60:02d}"


# Blur a copy of the cover so the card picks up its colors.
cover = Editor(ROOT / "assets" / "night-drive.jpg")
background = cover.copy().resize((1120, 480)).blur("gaussian", 96)
card = Editor(Canvas((1120, 480), color="#100e20"))
card.paste(background, (0, 0), opacity=0.36)

# Draw the record before its sleeve. Alternating bands suggest vinyl grooves.
vinyl = Editor(
    Canvas(
        (336, 336),
        color=LinearGradient(
            ["#090811", "#322d46", "#080713", "#212035", "#080710"],
            direction="diagonal",
        ),
    )
)
for inset in range(6, 108, 5):
    diameter = 336 - 2 * inset
    vinyl.ellipse((inset, inset), diameter, diameter, outline="#100f1b", stroke_width=2)
vinyl.ellipse((110, 110), 116, 116, fill=PINK)
vinyl.ellipse((163, 163), 10, 10, fill="#100e20")
card.paste(vinyl.circle_image(), (217, 72))
card.paste(cover.resize((336, 336)).rounded_corners(10, offset=0), (48, 72))

left = 598
track = Column(
    Text("NOW PLAYING", Font.montserrat("bold", 19), PINK),
    Text(
        TITLE,
        Font.montserrat("bold", 66),
        "white",
        max_width=466,
        overflow="shrink",
        min_size=34,
    ),
    Text(ARTIST, Font.poppins(size=30), "#e4d6eb"),
    gap=22,
)
card.paste(track, (left, 87))

# Color the played part of the waveform using the playback position.
for index, height in enumerate(PEAKS):
    color = PINK if index / len(PEAKS) < ELAPSED / DURATION else "#86748c"
    card.rectangle(
        (left + index * 10, 313 - height // 2), 5, height, fill=color, radius=3
    )

time_font = Font.poppins(size=21)
card.text((left, 378), timestamp(ELAPSED), time_font, PINK)
card.text((left + 475, 378), timestamp(DURATION), time_font, "#e4d6eb", align="right")

card.save(OUT / "music_card.png")
print("saved", OUT / "music_card.png", card.image.size)
