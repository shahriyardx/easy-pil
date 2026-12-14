"""Animated "level up" card with GifEditor.

Draws each frame with Editor: an XP bar that fills while the number counts up,
a ring that spins around the avatar, twinkling stars and a level number that
pops when the bar is full. The frames are saved as a GIF in memory, then
``GifEditor`` adds a border and a label to EVERY frame with one call each.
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
FILL_FRAMES = 30  # bar fills over these frames
HOLD_FRAMES = 24  # then the card holds on "level up"
DURATION = 40  # ms per frame

BG = "#0d0d12"
PANEL = "#16161f"
TRACK = "#262634"
ACCENT = "#a78bfa"
ACCENT_DARK = "#7c3aed"
GOLD = "#fde68a"
TEXT = "#f4f4f5"
MUTED = "#8b8b9e"

XP_START, XP_GOAL = 3100, 5000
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


def ease_out(t: float) -> float:
    return 1 - (1 - t) ** 3


def draw_frame(i: int) -> Image.Image:
    t = ease_out(min(i / (FILL_FRAMES - 1), 1))
    full = i >= FILL_FRAMES
    xp = round(XP_START + (XP_GOAL - XP_START) * t)

    card = Editor(Canvas((W, H), color=BG))
    card.rectangle((16, 16), W - 32, H - 32, fill=PANEL, radius=22)

    # Avatar: a track ring, a spinning arc, and a flat disc with initials.
    ring = AV_R + 16
    box = (AV_CX - ring, AV_CY - ring)
    card.ellipse(box, ring * 2, ring * 2, outline=TRACK, stroke_width=8)
    start = (i * 12) % 360
    card.arc(box, ring * 2, ring * 2, start, start + 110, color=ACCENT, stroke_width=8)
    card.ellipse((AV_CX - AV_R, AV_CY - AV_R), AV_R * 2, AV_R * 2, fill=ACCENT_DARK)
    card.text(
        (AV_CX, AV_CY), "EP", Font.montserrat("bold", 54), color=TEXT, anchor="mm"
    )

    # Title and name.
    title = "LEVEL UP!" if full else "Almost there…"
    card.text(
        (BAR_X, 70), title, Font.montserrat("bold", 46), color=GOLD if full else TEXT
    )
    card.text((BAR_X, 130), "player_one", Font.poppins("regular", 26), color=MUTED)

    # XP bar.
    card.rectangle((BAR_X, BAR_Y), BAR_W, BAR_H, fill=TRACK, radius=BAR_H // 2)
    filled = max(BAR_H, BAR_W * xp / XP_GOAL)
    card.rectangle(
        (BAR_X, BAR_Y), filled, BAR_H, fill=GOLD if full else ACCENT, radius=BAR_H // 2
    )
    card.text(
        (BAR_X, BAR_Y + 40),
        f"{xp:,} / {XP_GOAL:,} XP",
        Font.poppins("regular", 22),
        color=MUTED,
    )

    # Level number: pops for a few frames when the bar is full.
    pop = [124, 112, 104] if full else []
    size = pop[i - FILL_FRAMES] if 0 <= i - FILL_FRAMES < len(pop) else 96
    card.text(
        (W - 70, 100), "LEVEL", Font.poppins("bold", 20), color=MUTED, anchor="rs"
    )
    level = "42" if full else "41"
    card.text(
        (W - 70, 200),
        level,
        Font.montserrat("bold", size),
        color=GOLD if full else TEXT,
        anchor="rs",
    )

    # Twinkling stars.
    for x, y, phase in STARS:
        r = 11 * max(0.0, math.sin(i * 0.35 + phase))
        if r > 2:
            card.star((x, y), 4, r, r * 0.35, fill=GOLD)

    return card.image.convert("RGB")


def build_source() -> BytesIO:
    """Draw every frame and save them as an in-memory GIF."""
    frames = [draw_frame(i) for i in range(FILL_FRAMES + HOLD_FRAMES)]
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

# 3) Also save the last frame as a PNG for viewers that do not animate GIFs.
with Image.open(OUT / "animated_gif.gif") as im:
    im.seek(getattr(im, "n_frames", 1) - 1)
    im.convert("RGBA").save(OUT / "animated_gif_preview.png")

print("saved", OUT / "animated_gif.gif", f"({FILL_FRAMES + HOLD_FRAMES} frames)")
