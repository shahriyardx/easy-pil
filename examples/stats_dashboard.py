"""A weekly activity report. The bars and progress ring share one dataset."""

from pathlib import Path

from easy_pil import Canvas, Editor, Font, Row, Text

OUT = Path(__file__).parent / "outputs"
OUT.mkdir(exist_ok=True)

minutes = {"Mon": 42, "Tue": 68, "Wed": 34, "Thu": 56, "Fri": 25, "Sat": 88, "Sun": 59}
goal = 420
total = sum(minutes.values())
peak = max(minutes.values())
progress = total / goal

INK, BLUE, MUTED = "#192143", "#4a4deb", "#60688a"
LIGHT = "#e6e8ff"
card = Editor(Canvas((1120, 630), color="#f8f9ff"))
card.text((54, 52), "Weekly activity", Font.montserrat("bold", 47), INK)
card.text((1064, 64), "6 – 12 July 2026", Font.poppins(size=24), MUTED, align="right")
card.line((56, 134), (1064, 134), width=2, fill="#e1e4f4")

summary = Row(
    Text(f"{total // 60}h {total % 60:02}m", Font.montserrat("bold", 56), INK),
    Text("active time", Font.poppins(size=24), MUTED),
    align="end",
    gap=18,
)
card.paste(summary, (56, 179))

# Scale from zero and print each value above its bar.
for i, (day, value) in enumerate(minutes.items()):
    center = 95 + 94 * i
    height = round(184 * value / max(peak, 1))
    top = 511 - height
    color = BLUE if value == peak else "#afb8fc"
    if height:
        card.rectangle((center - 29, top), 58, height, fill=color, radius=10)
    card.text(
        (center, top - 35), str(value), Font.poppins("bold", 21), INK, align="center"
    )
    card.text((center, 536), day, Font.poppins(size=21), MUTED, align="center")

panel = Editor(Canvas((318, 408), color=LIGHT))
panel.text((159, 37), "Weekly goal", Font.montserrat("bold", 26), INK, align="center")
panel.ellipse((51, 99), 216, 216, outline="white", stroke_width=20)
panel.arc((51, 99), 216, 216, 0, min(progress, 1) * 360, fill=BLUE, stroke_width=20)
panel.text((159, 207), f"{progress:.0%}", Font.montserrat("bold", 48), INK, anchor="mm")
panel.text(
    (159, 351), f"{total} of {goal} min", Font.poppins(size=23), INK, align="center"
)
card.paste(panel.rounded_corners(28, offset=0), (746, 169))

card.save(OUT / "stats_dashboard.png")
print("saved", OUT / "stats_dashboard.png", card.image.size)
