"""Plot a 24-hour Bitcoin price series from fixed, evenly spaced samples."""

from itertools import pairwise
from pathlib import Path

from easy_pil import Canvas, Editor, Font, LinearGradient, Row, Text

OUT = Path(__file__).parent / "outputs"
OUT.mkdir(exist_ok=True)

prices = [
    61200,
    61050,
    61380,
    61600,
    61420,
    61780,
    62050,
    61900,
    62240,
    62600,
    62430,
    62180,
    62520,
    62980,
    63220,
    62950,
    62640,
    62380,
    62760,
    63150,
    63460,
    63180,
    62880,
    63320,
    63700,
    64010,
    63640,
    63360,
    63780,
    64180,
    64520,
    64260,
    63940,
    64260,
    64560,
    64380,
    64120,
    64460,
    64340,
    64182.50,
]
change = prices[-1] - prices[0]
accent = "#54e8b5" if change >= 0 else "#ff7977"
muted = "#a1acba"
card = Editor(Canvas((1120, 630), color="#10171e"))

# Draw the coin with a letter and two strokes so it works with the bundled font.
coin = Editor(Canvas((64, 64), color="#ff9817")).circle_image()
for x in (27, 36):
    coin.line((x, 12), (x, 52), width=3, fill="white")
coin.text((32, 32), "B", Font.montserrat("bold", 43), "white", anchor="mm")
pair = Row(
    coin,
    Text("Bitcoin", Font.montserrat("bold", 34), "white"),
    Text("BTC / USD", Font.poppins(size=23), muted),
    gap=18,
    align="center",
)
card.paste(pair, (56, 46))
card.text((54, 150), f"${prices[-1]:,.2f}", Font.montserrat("bold", 68), "white")
card.text(
    (1062, 156),
    f"{change / prices[0]:+.2%}",
    Font.montserrat("bold", 37),
    accent,
    align="right",
)
card.text((1062, 207), "Past 24 hours", Font.poppins(size=20), muted, align="right")

# Convert data to plot coordinates, leaving room for the price scale.
left, right, top, bottom = 56, 929, 285, 535
low = int(min(prices) // 1000) * 1000
high = int(max(prices) // 1000 + 1) * 1000
points = []
for i, price in enumerate(prices):
    x = left + (right - left) * i / (len(prices) - 1)
    y = bottom - (bottom - top) * (price - low) / (high - low)
    points.append((round(x), round(y)))

for step in range(5):
    y = top + (bottom - top) * step / 4
    value = high - (high - low) * step / 4
    card.line((left, y), (right, y), fill="#29333f")
    card.text((1062, y), f"${value:,.0f}", Font.poppins(size=20), muted, anchor="rm")

# Close the price line along the bottom to make a filled area.
area = LinearGradient([accent, "#10171e"], direction="vertical")
layer = Editor(Canvas(card.image.size))
layer.polygon([*points, (right, bottom), (left, bottom)], fill=area)
card.paste(layer, (0, 0), opacity=0.28)
for start, end in pairwise(points):
    card.line(start, end, width=5, fill=accent)
x, y = points[-1]
card.ellipse((x - 10, y - 10), 20, 20, fill=accent, outline="#10171e", stroke_width=3)

for step, label in enumerate(["24h ago", "18h", "12h", "6h", "Now"]):
    x = left + (right - left) * step / 4
    card.text(
        (x, 565),
        label,
        Font.poppins(size=20),
        muted,
        align="left" if step == 0 else "center",
    )

card.save(OUT / "crypto_ticker.png")
print("saved", OUT / "crypto_ticker.png", card.image.size)
