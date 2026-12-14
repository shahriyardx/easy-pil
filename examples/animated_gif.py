"""Animated "level up" card with GifEditor.

Draws each frame with Editor: a ring that spins around the avatar, a shine that
sweeps across the full XP bar, twinkling stars and a pulsing level number.
Every motion repeats a whole number of times per loop, so the last frame leads
straight into the first and the GIF loops with no visible restart. The frames
are saved as a GIF in memory, then ``GifEditor`` adds a border and a label to
EVERY frame with one call each.
GIFs hold 256 colors per frame, so the design uses flat colors and sharp shapes.
Fully self-contained — no external assets.
"""

import math
from io import BytesIO
from pathlib import Path

from PIL import Image

from easy_pil import Editor, Font, GifEditor
from easy_pil.canvas import Canvas

OUT = Path(__file__).parent / "outputs"
OUT.mkdir(exist_ok=True)

W, H = 960, 320
FRAMES = 48  # one full loop
DURATION = 40  # ms per frame

BG = "#0d0d12"
PANEL = "#16161f"
TRACK = "#262634"
ACCENT = "#a78bfa"
ACCENT_DARK = "#7c3aed"
GOLD = "#fde68a"
SHINE = "#fffbeb"
TEXT = "#f4f4f5"
MUTED = "#8b8b9e"

XP_GOAL = 5000
AV_CX, AV_CY, AV_R = 150, 160, 78
BAR_X, BAR_Y, BAR_W, BAR_H = 290, 196, 420, 22
STARS = [
    (262, 62, 0.0),
    (808, 54, 1.7),
    (690, 276, 3.1),
    (612, 40, 4.4),
    (70, 52, 2.3),
    (226, 270, 5.2),
]


def wave(i: int, cycles: int, phase: float = 0.0) -> float:
    """Return 0..1 that repeats ``cycles`` times per loop, so frame FRAMES == frame 0."""
    return 0.5 + 0.5 * math.sin(2 * math.pi * cycles * i / FRAMES + phase)


def draw_frame(i: int) -> Image.Image:
    card = Editor(Canvas((W, H), color=BG))
    card.rectangle((16, 16), W - 32, H - 32, fill=PANEL, radius=22)

    # Avatar: a track ring, an arc that turns once per loop, and a flat disc.
    ring = AV_R + 16
    box = (AV_CX - ring, AV_CY - ring)
    card.ellipse(box, ring * 2, ring * 2, outline=TRACK, stroke_width=8)
    start = 360 * i / FRAMES
    card.arc(box, ring * 2, ring * 2, start, start + 110, color=ACCENT, stroke_width=8)
    card.ellipse((AV_CX - AV_R, AV_CY - AV_R), AV_R * 2, AV_R * 2, fill=ACCENT_DARK)
    card.text(
        (AV_CX, AV_CY), "EP", Font.montserrat("bold", 54), color=TEXT, anchor="mm"
    )

    # Title and name.
    card.text((BAR_X, 70), "LEVEL UP!", Font.montserrat("bold", 46), color=GOLD)
    card.text((BAR_X, 130), "player_one", Font.poppins("regular", 26), color=MUTED)

    # Full XP bar with a shine that crosses it once per loop. The shine starts
    # and ends off the bar, so frame 0 and the last frame match.
    card.rectangle((BAR_X, BAR_Y), BAR_W, BAR_H, fill=GOLD, radius=BAR_H // 2)
    band = 60
    left, right = BAR_X + BAR_H // 2, BAR_X + BAR_W - BAR_H // 2
    x = left - band + (right - left + band + 240) * i / FRAMES
    x0, x1 = max(left, x), min(right, x + band)
    if x1 > x0:
        card.rectangle((x0, BAR_Y + 4), x1 - x0, BAR_H - 8, fill=SHINE, radius=4)
    card.text(
        (BAR_X, BAR_Y + 40),
        f"{XP_GOAL:,} / {XP_GOAL:,} XP",
        Font.poppins("regular", 22),
        color=MUTED,
    )

    # Level number: a gentle pulse, twice per loop.
    size = 96 + round(10 * wave(i, 2))
    card.text(
        (W - 70, 100), "LEVEL", Font.poppins("bold", 20), color=MUTED, anchor="rs"
    )
    card.text(
        (W - 70, 200), "42", Font.montserrat("bold", size), color=GOLD, anchor="rs"
    )

    # Stars twinkle twice per loop, each at its own phase.
    for x, y, phase in STARS:
        r = 12 * (2 * wave(i, 2, phase) - 1)
        if r > 2:
            card.star((x, y), 4, r, r * 0.35, fill=GOLD)

    return card.image.convert("RGB")


def build_source() -> BytesIO:
    """Draw every frame and save them as an in-memory GIF."""
    frames = [draw_frame(i) for i in range(FRAMES)]
    buf = BytesIO()
    frames[0].save(
        buf, "GIF", save_all=True, append_images=frames[1:], duration=DURATION, loop=0
    )
    buf.seek(0)
    return buf


# 1) Draw the animation.
source = build_source()

# 2) Load it with GifEditor. Each call is stored and runs on every frame at save.
gif = GifEditor(source)
gif.add_border(3, ACCENT_DARK)
gif.text(
    (W - 40, H - 36),
    "made with easy-pil",
    Font.poppins("regular", 16),
    color=MUTED,
    anchor="rs",
)
gif.save(OUT / "animated_gif.gif")

# 3) Also save the first frame as a PNG for viewers that do not animate GIFs.
with Image.open(OUT / "animated_gif.gif") as im:
    im.convert("RGBA").save(OUT / "animated_gif_preview.png")

print("saved", OUT / "animated_gif.gif", f"({FRAMES} frames)")
