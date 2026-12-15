"""Loop an illustrated level-up badge, then label every frame with GifEditor."""

from io import BytesIO
from math import sin, tau
from pathlib import Path

from PIL import Image

from easy_pil import Canvas, Editor, Font, GifEditor

ROOT = Path(__file__).parent
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

FRAMES = 40
DURATION = 50  # milliseconds per frame
INK, MINT, GOLD = "#102e30", "#89e0be", "#ffce74"

# Render the static parts once. Use a small palette for the GIF.
sheet = Editor(ROOT / "assets" / "avatars.jpg")
side = sheet.image.width // 2
fox = sheet.crop((0, 0, side, side)).resize((170, 170)).circle_image()
base = Editor(Canvas((900, 320), color=INK))
base.paste(fox, (74, 75))
base.ellipse((60, 61), 198, 198, outline="#2c5350", stroke_width=6)
base.text((320, 62), "SUMMIT CLUB", Font.montserrat("bold", 20), MINT)
base.text((315, 108), "Level 48", Font.montserrat("bold", 76), "#fff9ec")
base.rounded_bar((320, 207), 520, 14, percentage=100, fill=GOLD)


def frame(index: int) -> Image.Image:
    """One revolution and two star pulses per loop."""
    card = base.copy()
    phase = index / FRAMES
    angle = 360 * phase
    for start in (angle, angle + 180):
        card.arc((60, 61), 198, 198, start, start + 82, fill=GOLD, stroke_width=6)
    for x, y, offset in [(755, 118, 0), (807, 84, 1), (812, 158, 2)]:
        radius = 17 + 10 * sin(2 * tau * phase + offset)
        card.star((x, y), 4, radius, radius / 3, fill=GOLD)

    # Move a highlight along the track. It starts and ends outside the bar.
    left = round(240 + phase * 620)
    start, end = max(left, 328), min(left + 72, 832)
    if end > start:
        card.line((start, 214), (end, 214), width=6, fill="#fff9ec")
    return card.image.convert("RGB")


frames = [frame(i) for i in range(FRAMES)]
source = BytesIO()
frames[0].save(
    source, "GIF", save_all=True, append_images=frames[1:], duration=DURATION, loop=0
)
source.seek(0)

# GifEditor replays this text operation on every frame during save.
output = OUT / "animated_gif.gif"
with GifEditor(source) as animation:
    animation.text((320, 243), "Nova Sterling", Font.poppins(size=24), MINT)
    animation.save(output)

with Image.open(output) as gif:
    gif.convert("RGBA").save(OUT / "animated_gif_preview.png")
print("saved", output, f"({FRAMES} frames)")
