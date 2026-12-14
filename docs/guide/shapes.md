# Shapes

Every shape method takes a `fill` (a color or a [gradient](/guide/colors-and-gradients)) and most take an `outline` and `stroke_width`. `color` is an older name for `fill`.

## Rectangles, ellipses and lines

```python
from easy_pil import Canvas, Editor

editor = Editor(Canvas((600, 260), color="white"))
editor.rectangle((20, 20), 180, 100, fill="black")
editor.rectangle((220, 20), 180, 100, outline="black", stroke_width=3, radius=16)
editor.ellipse((420, 20), 160, 100, fill="gray")
editor.line((20, 180), (580, 180), width=4, fill="black")
editor.save("basic-shapes.png")
```

`position` is the top-left corner. `radius` rounds the corners of a rectangle.

## Polygons, triangles and stars

```python
from easy_pil import Canvas, Editor

editor = Editor(Canvas((640, 220), color="white"))
editor.polygon([(20, 200), (100, 20), (180, 200)], fill="black")
editor.triangle((200, 20), 160, 180, outline="black", stroke_width=3)
editor.regular_polygon((450, 110), sides=6, radius=90, fill="gray")
editor.star((570, 110), points=5, outer_radius=60, inner_radius=25, fill="black")
editor.save("polygons.png")
```

`regular_polygon` and `star` take a center point. `rotation` turns them, in degrees.

## Squircles

A squircle is between a square and a circle, like an app icon.

```python
from easy_pil import Canvas, Editor

editor = Editor(Canvas((300, 300), color="white"))
editor.squircle((50, 50), 200, 200, radius_ratio=0.45, fill="black")
editor.save("squircle.png")
```

## Arcs and donuts

```python
from easy_pil import Canvas, Editor

editor = Editor(Canvas((440, 220), color="white"))
editor.arc((20, 20), 180, 180, start=0, rotation=270, fill="black", stroke_width=14)
editor.donut((330, 110), inner_radius=50, outer_radius=90, fill="gray")
editor.save("arcs.png")
```

`arc` draws from `start` to `rotation` degrees, clockwise, where 0 is the top. `donut` takes a center point.

## Progress bars

[`bar`](/api/editor#bar) and [`rounded_bar`](/api/editor#rounded-bar) draw a track filled to a percentage.

```python
from easy_pil import Canvas, Editor, Font

editor = Editor(Canvas((520, 200), color="white"))
editor.rectangle((20, 30), 480, 30, fill="#e4e0d6", radius=15)
editor.bar((20, 30), max_width=480, height=30, percentage=65, fill="black", radius=15)
editor.bar(
    (20, 100),
    max_width=480,
    height=40,
    percentage=40,
    fill="black",
    segments=10,
    show_percentage=True,
    text_font=Font.poppins("bold", size=18),
)
editor.save("bars.png")
```

`segments` splits the bar into blocks. `show_percentage` writes the number on the bar.

## Speech bubbles

```python
from easy_pil import Canvas, Editor, Font

editor = Editor(Canvas((420, 220), color="white"))
editor.speech_bubble((20, 20), 380, 140, tail="bottom-left", radius=18, fill="black")
editor.text((50, 70), "Hello there!", font=Font.poppins("bold", size=36), color="white")
editor.save("bubble.png")
```

`tail` is one of `"bottom-left"`, `"bottom-right"`, `"bottom"`, `"top-left"`, `"top-right"`, `"top"`, `"left"` or `"right"`.

## Patterns and borders

[`pattern`](/api/editor#pattern) tiles an image across the Editor. [`add_border`](/api/editor#add-border) adds a frame around the image and makes it larger.

```python
from easy_pil import Canvas, Editor

tile = Editor(Canvas((40, 40), color="white")).ellipse((14, 14), 12, 12, fill="black")

editor = Editor(Canvas((400, 240)))
editor.pattern(tile, spacing=(4, 4))
editor.add_border(width=8, color="black")
editor.save("pattern.png")
```
