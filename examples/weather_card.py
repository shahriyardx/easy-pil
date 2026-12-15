"""A five-day Kyoto forecast with a painted skyline and local weather icons."""

from pathlib import Path

from easy_pil import Canvas, Editor, Font, LinearGradient, Row, Text

ROOT = Path(__file__).parent
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

# Sample forecast in Celsius. Each row holds the day, conditions, high and low.
forecast = [
    ("Today", "partly", 30, 21),
    ("Tue", "sun", 32, 22),
    ("Wed", "cloud", 28, 20),
    ("Thu", "rain", 25, 19),
    ("Fri", "partly", 29, 20),
]
INK, MUTED = "#102d57", "#607798"


def weather_icon(condition: str) -> Editor:
    """Draw at twice the display resolution to smooth the curves."""
    icon = Editor(Canvas((160, 160)))
    if condition in ("sun", "partly"):
        sun = LinearGradient(["#ffdc53", "#ff930f"], direction="vertical")
        if condition == "sun":
            icon.ellipse((25, 25), 110, 110, fill=sun)
        else:
            icon.ellipse((61, 16), 86, 86, fill=sun)

    if condition != "sun":
        cloud = Editor(Canvas((160, 160)))
        cloud.ellipse((12, 70), 61, 61, fill="white")
        cloud.ellipse((41, 45), 84, 84, fill="white")
        cloud.ellipse((92, 76), 55, 55, fill="white")
        cloud.rectangle((41, 93), 79, 38, fill="white")
        # Use the cloud silhouette as a mask for a single, continuous gradient.
        tint = LinearGradient(["#d0edff", "#648fc9"], direction="vertical")
        shaded = Editor(Canvas((160, 160), color=tint)).mask(cloud)
        icon.paste(shaded, (0, -25 if condition == "rain" else 0))
    if condition == "rain":
        for x in (52, 84, 116):
            icon.line((x, 118), (x - 11, 141), width=9, fill="#287af0")
    return icon.resize((80, 80))


card = Editor(Canvas((1200, 648), color="#f7fbff"))
sky = Editor(ROOT / "assets" / "kyoto.jpg").resize((1200, 400))
card.paste(sky, (0, 0))
card.text((61, 46), "Kyoto, Japan", Font.montserrat("bold", 39), "white")
card.text((62, 102), "Monday, July 6", Font.poppins(size=24), "#e3f3ff")
card.text((54, 158), "28°C", Font.montserrat("bold", 126), "white")
card.text((62, 302), "Partly cloudy", Font.poppins(size=32), "white")

# Equal-width cells keep the symbols centered, even for a two-digit low.
days = []
for day, condition, high, low in forecast:
    cell = Editor(Canvas((224, 186)))
    cell.text((112, 3), day, Font.poppins("bold", 25), INK, align="center")
    cell.paste(weather_icon(condition), "center")
    temps = Row(
        Text(f"{high}°", Font.montserrat("bold", 30), INK),
        Text(f"{low}°", Font.montserrat(size=30), MUTED),
        gap=16,
        align="center",
    )
    cell.paste(temps, "bottom")
    days.append(cell)

card.paste(Row(*days), (40, 430))
card.save(OUT / "weather_card.png")
print("saved", OUT / "weather_card.png", card.image.size)
