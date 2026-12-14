# Colors and gradients

## Colors

Anywhere easy-pil takes a color, you can pass:

| Form | Example |
| --- | --- |
| Color name | `"black"`, `"white"`, `"gray"` |
| Hex string | `"#121211"`, `"#e4e1d9"`, `"#00000080"` (with alpha) |
| RGB tuple | `(18, 18, 17)` |
| RGBA tuple | `(18, 18, 17, 128)` |

[`to_rgb`](/api/color#to-rgb) and [`to_rgba`](/api/color#to-rgba) turn any of these into a tuple:

```python
from easy_pil import to_rgb, to_rgba

print(to_rgb("#e4e1d9"))
print(to_rgba("white", alpha=128))
```

## Linear gradients

[`LinearGradient`](/api/gradients#lineargradient) blends a list of colors. `direction` is `"horizontal"` (default), `"vertical"` or `"diagonal"`.

```python
from easy_pil import Canvas, Editor, LinearGradient

gradient = LinearGradient(["#121211", "#e4e1d9"], direction="diagonal")
Editor(Canvas((600, 200), color=gradient)).save("linear.png")
```

## Radial gradients

[`RadialGradient`](/api/gradients#radialgradient) blends from a center point outwards. `center` is relative: `(0.5, 0.5)` is the middle.

```python
from easy_pil import Canvas, Editor, RadialGradient

gradient = RadialGradient(["#e4e1d9", "#121211"], center=(0.3, 0.4))
Editor(Canvas((400, 400), color=gradient)).save("radial.png")
```

## Where you can use gradients

A gradient works as a `Canvas` color, as the `fill` of any shape, and as the fill of [`gradient_text`](/api/editor#gradient-text).

```python
from easy_pil import Canvas, Editor, Font, LinearGradient

gray = LinearGradient(["#ffffff", "#6f6c66"], direction="vertical")

editor = Editor(Canvas((600, 240), color="#121211"))
editor.rectangle((20, 20), 260, 200, fill=gray, radius=16)
editor.star((440, 120), points=5, outer_radius=100, inner_radius=40, fill=gray)
editor.save("gradient-fills.png")

title = Editor(Canvas((600, 140), color="#121211"))
title.gradient_text((20, 20), "Gradient", Font.montserrat("bold", size=80), gray)
title.save("gradient-title.png")
```
